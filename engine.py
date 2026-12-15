"""Analyse d'un seul morceau. Exécuter depuis le dossier contenant hd.py et player.html."""
from pathlib import Path
import base64, json, hashlib, subprocess, urllib.request, tempfile
import numpy as np, os
import torch, onnxruntime as ort, imageio_ffmpeg
from hd import hdemucs_high

SR=44100
names=['kick','snare','tom','hat','ride','bell','crash','clave']
torch.set_num_threads(min(4,torch.get_num_threads()))

def weights(filename,url,digest):
    p=Path(filename)
    if not p.exists():
        print('Téléchargement de',filename,flush=True)
        with tempfile.TemporaryDirectory(dir='.') as tmp:
            part=Path(tmp)/'model'
            urllib.request.urlretrieve(url,part)
            if hashlib.sha256(part.read_bytes()).hexdigest()!=digest: raise ValueError('Téléchargement incomplet. Réessayer.')
            part.replace(p)
    with p.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=digest:

            raise ValueError('Modèle incomplet. Vérifier le fichier téléchargé ou lancer une nouvelle session.')
    return str(p)

def ff(*args, data=None):
    cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-nostdin','-v','error',*args]
    proc=subprocess.run(cmd,input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    if proc.returncode:
        raise ValueError('Conversion audio impossible. Essayer un WAV ou MP3 valide. '+proc.stderr.decode(errors='replace')[:240])
    return proc.stdout

def decode(path):
    raw=ff('-protocol_whitelist','file','-format_whitelist','mp3,wav,flac,ogg,aac,mov,mp4,m4a,3gp,3g2,mj2','-i',str(Path(path).resolve()),'-vn','-t','601','-ac','2','-ar',str(SR),'-f','f32le','-')
    x=np.frombuffer(raw,'<f4').reshape(-1,2).T.copy()
    if not 4*SR<=x.shape[1]<=600*SR:
        raise ValueError('Choisir un titre de 4 secondes à 10 minutes.')
    if not np.isfinite(x).all() or np.max(np.abs(x))<1e-5:
        raise ValueError('Signal silencieux ou invalide.')
    return x

@torch.inference_mode()
def separate(x):
    path=weights('hdemucs_high_trained.pt','https://download.pytorch.org/torchaudio/models/hdemucs_high_trained.pt',
                 'a004b2790d73ffeaa535db458a1a79b539dfdbafbccc31f275d07e632ebd7816')
    device='cuda' if os.getenv('ORPHEUS_DEVICE')=='gpu' and torch.cuda.is_available() else 'cpu'
    model=hdemucs_high(sources=['drums','bass','other','vocals'])
    model.load_state_dict(torch.load(path,map_location='cpu',weights_only=True))
    model.to(device).eval()
    ref=x.mean(0)
    scale=max(float(ref.std()),1e-6)
    signal=torch.from_numpy((x-ref.mean())/scale)
    # Fenêtres chevauchantes avec pondération triangulaire des raccords.
    length=x.shape[1]
    window=8*SR
    step=6*SR
    result=np.zeros_like(x)
    weight=np.zeros(length,np.float32)
    ramp=np.minimum(np.arange(window)+1,np.arange(window,0,-1)).astype(np.float32)
    for start in range(0,length,step):
        end=min(length,start+window)
        count=end-start
        print(f'Séparation ({device}) · {end/SR:.0f} / {length/SR:.0f} s',flush=True)
        frame=torch.nn.functional.pad(signal[:,start:end],(0,window-count))
        d=model(frame[None].to(device))[0,0,:,:count].cpu().numpy()
        result[:,start:end]+=d*ramp[:count]
        weight[start:end]+=ramp[:count]
        if end==length: break
    return result*(scale/weight)

def separate_detail(x):
    """HTDemucs FT, spécialiste batterie. Même durée, calcul borné par blocs."""
    file='htdemucs_ft_drums.onnx'
    path=weights(file,'https://huggingface.co/StemSplitio/htdemucs-ft-onnx/resolve/main/'+file,
                 'f76b68af36066e38885b369299b5032a861038f9b49da5aa6cf1c31cfa69cf27')
    opts=ort.SessionOptions()
    opts.intra_op_num_threads=4
    gpu=os.getenv('ORPHEUS_DEVICE')=='gpu'
    providers=['CPUExecutionProvider']
    if gpu:
        providers.insert(0,('CUDAExecutionProvider',{'gpu_mem_limit':int(os.getenv('ORPHEUS_MB','4500'))*1048576,'arena_extend_strategy':'kSameAsRequested','cudnn_conv_algo_search':'HEURISTIC'}))
    session=ort.InferenceSession(path,sess_options=opts,providers=providers)
    if gpu and 'CUDAExecutionProvider' not in session.get_providers():raise RuntimeError('CUDA ONNX indisponible')
    length=x.shape[1]
    win=343980
    step=win//2
    ramp=np.minimum(np.arange(win)+1,np.arange(win,0,-1)).astype(np.float32)
    result=np.zeros_like(x)
    weight=np.zeros(length,np.float32)
    for start in range(0,length,step):
        end=min(length,start+win)
        count=end-start
        frame=np.zeros((1,2,win),np.float32)
        frame[0,:,:count]=x[:,start:end]
        drum=session.run(['stems'],{'mix':frame})[0][0,0,:,:count]
        if not np.all(np.isfinite(drum)):raise ValueError('Signal non valide après séparation')
        result[:,start:end]+=drum*ramp[:count]
        weight[start:end]+=ramp[:count]
        print(f'Séparation détaillée · {end/SR:.0f} / {length/SR:.0f} s',flush=True)
        if end==length:break
    return result/weight

def refine_attacks(drums,hits):
    """Replacer une détection proche d'un front net, sans créer de nouvelle frappe."""
    mono=drums.mean(0)
    # Énergie toutes les ~1 ms, recherche bornée pour préserver les flams.
    block=44
    a=mono[:len(mono)//block*block].reshape(-1,block)
    energy=np.sqrt(np.mean(a*a,axis=1))
    diff=np.diff(energy,prepend=0)
    out=[]
    for t,k in hits:
        i=round(t*SR/block)
        start=max(0,i-15)
        local=diff[start:i+12]
        if len(local):
            j=start+int(local.argmax())
            floor=np.median(energy[max(0,j-10):j+1])
            if diff[j]>.5*floor+.002 and energy[j]>2*floor:
                t=round(j*block/SR,4)
        if t<drums.shape[1]/SR:out.append([t,k])
    return sorted(out)


def transcribe(drums,mix):
    from scipy.ndimage import uniform_filter1d
    opt=ort.SessionOptions()
    opt.intra_op_num_threads=2
    def predict(y,repo,file,digest):
        path=weights(file,'https://huggingface.co/thebluescreen/'+repo+'/resolve/main/'+file,digest)
        model=ort.InferenceSession(path,sess_options=opt,providers=['CPUExecutionProvider'])
        y=y.mean(0)
        y=y*(.95/max(1e-5,np.max(abs(y))))
        # Le pré-roll protège les attaques dès la première trame.
        count=(len(y)+440)//441
        y=np.pad(y,SR)
        chunks=[]
        for i in range(0,count,1500):
            p=model.run(None,{'waveform':y[None,i*441:(i+1700)*441]})[0][0]
            chunks.append(p[98:100+min(1500,count-i)] if i==0 else p[100:100+min(1500,count-i)])
        return np.vstack(chunks)
    isolated=predict(drums,'oaf-drums-onnx','oaf_drums.onnx',
        '23d4b05ce7e9715bdb4396823d68bc886e8a958fa9f6266c0f7132b78098b521')
    full=predict(mix,'adtof-drums-onnx','adtof_frame_rnn.onnx',
        '189ca3c2bc7339a5f0fdc0bb11069d4bcc4fafabd142e945228c368c379b6227')
    def peaks(v,threshold):
        pad=np.pad(v,1)
        return np.where((v>threshold)&(v>pad[:-2])&(v>=pad[2:]))[0]
    # Les cymbales du mix sont une seule classe. La piste isolée affine le choix.
    candidates=[]
    for j,k in enumerate(names):
        for i in peaks(isolated[:,j],.5):
            candidates.append((float(isolated[i,j]),int(i),k))
    for j,threshold in enumerate([.22,.24,.32,.22,.30]):
        v=full[:,j]
        avg=uniform_filter1d(v,12,origin=4,mode='constant')
        for i in peaks(v,threshold+avg):
            k=names[j]
            if j==4:
                close=isolated[max(0,i-4):i+5].max(0)
                if max(close[4:7])>.25:
                    k=names[4+np.argmax(close[4:7])]
                elif not np.any(full[max(0,i-70):max(0,i-5),4]>.35):
                    k='crash'
            if j==3 and v[i]<.5 and full[max(i-3,0):i+4,4].max()>.55: continue
            candidates.append((float(v[i]),int(i),k))
    taken=set()
    hits=[]
    for prob,i,k in sorted(candidates,reverse=True):
        group='metal' if k in ['crash','ride','bell'] else k
        if (group,i) in taken: continue
        taken.update((group,n) for n in range(i-4,i+5))
        hits.append([max(0.,(i-1)/100),k])
    return sorted(hits)


def beat_grid(drums,hits):
    import librosa
    # Temps variables, 4/4. Chercher la phase privilégiant la caisse claire sur 2 et 4.
    y=drums.mean(0)[::2]
    env=librosa.onset.onset_strength(y=y,sr=22050,hop_length=220)
    _,b=librosa.beat.beat_track(onset_envelope=env,sr=22050,hop_length=220,trim=False)
    b=b*220/22050
    if len(b)<3 or not hits:
        raise ValueError('Pas assez de pulsations ou de frappes détectées pour produire une partition.')
    dt=np.median(np.diff(b))
    t=np.array([h[0] for h in hits])
    pos=np.clip(b.searchsorted(t),1,len(b)-1)
    closest=np.where(t-b[pos-1]<b[pos]-t,pos-1,pos)
    delta=t-b[closest]
    near=np.abs(delta)<min(.09,dt*.22)
    if near.any(): b+=np.median(delta[near])
    bonus={'kick':[3,-1,2,-1],'snare':[-2,3,-2,3],'crash':[6,0,0,0]}
    def score(phase):
        return sum(bonus[k][(i+phase)%4] for i,ok,(_,k) in zip(closest,near,hits) if ok and k in bonus)
    phase=max(range(4),key=lambda p: score(p)+(4 if p==0 and b[0]<.07 else 0))
    while b[0]>.06 or phase:
        b=np.r_[b[0]-dt,b]
        phase=(phase-1)%4
    while b[-1]<drums.shape[1]/SR-.06 or len(b)%4!=1:
        b=np.r_[b,b[-1]+dt]
    return np.round(b,5).tolist()

def hd3(drums,hits):
    """Affiner les familles sans déplacer, ajouter ou retirer de frappe."""
    y=drums.mean(0)
    refined=[]
    pedal=[]
    for j,(t,k) in enumerate(hits):
        i=round(t*SR)
        if k=='tom':
            # Résonance après l'attaque. Réduire l'influence du coup précédent.
            a=y[i+650:i+5200]
            if len(a)>1800:
                def spectrum(z):
                    return abs(np.fft.rfft(z*np.hanning(len(z)),SR))[67:218]
                p=spectrum(a)
                if i>=len(a): p=np.maximum(0,p-.55*spectrum(y[i-len(a):i]))
                hz=p.argmax()+67
                k='tom1' if hz>=155 else 'tom2' if hz>=117 else 'tom3'
            else: k='tom2'
        if k=='hat':
            # Une extinction rapide des aigus suggère une pédale enfoncée.
            # Éviter les fenêtres recouvertes par un autre impact.
            def treble(z):
                return np.linalg.norm(np.fft.rfft(z*np.hanning(len(z)))[260:])
            if i+6210<=len(y) and not any(.035<tt-t<.142 for tt,_ in hits[j+1:j+10]):
                attack=treble(y[i:i+2200])
                if attack>.01 and treble(y[i+4010:i+6210])<.28*attack:
                    end=t+.32
                    for tt,other in hits[j+1:j+22]:
                        if tt>end: break
                        if other=='hat':
                            end=tt
                            break
                    pedal.append([t,end])
        refined.append([t,k])
    return refined,pedal

def write_player(payload,out):
    html=Path(__file__).with_name('player.html').read_text(encoding='utf8')
    Path(out).write_text(html.replace('__SONG__',json.dumps(payload,allow_nan=False).replace('<',r'\u003c')),encoding='utf8')

def upgrade(path,out):
    """Conversion hors ligne des fichiers V1. Aucun JavaScript du fichier n'est exécuté."""
    raw=Path(path).read_text(encoding='utf8').split('const song=',1)[1]
    obj=json.JSONDecoder().raw_decode(raw)[0]
    if len(obj['audio'])!=2: raise ValueError('Session V1 attendue')
    with tempfile.TemporaryDirectory() as tmp:
        paths=[Path(tmp)/name for name in ('band.mp3','kit.mp3','original.mp3')]
        for p,audio in zip(paths,obj['audio']):
            p.write_bytes(base64.b64decode(audio,validate=True))
        obj['hits'],obj['pedal']=hd3(decode(paths[1]),obj['hits'])
        ff('-f','mp3','-i',str(paths[0]),'-f','mp3','-i',str(paths[1]),'-filter_complex',
           'amix=inputs=2:normalize=0','-c:a','libmp3lame','-b:a','192k',str(paths[2]))
        obj['audio'].append(base64.b64encode(paths[2].read_bytes()).decode('ascii'))
    write_player(obj,out)

def export(title,x,d,hits,beats,out,description='Transcription IA'):
    # Un seul flux actif à la fois pour ralentir sans désynchroniser les pistes.
    gain=.94/max(.94,np.max(abs(x)),np.max(abs(d)),np.max(abs(x-d)))
    def encode(y):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'audio.mp3'
            ff('-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','192k',str(path),
               data=(y.T*gain).astype('<f4').tobytes())
            return base64.b64encode(path.read_bytes()).decode('ascii')
    hits,pedal=hd3(d,hits)
    payload=dict(title=title,hits=hits,pedal=pedal,beats=beats,duration=x.shape[1]/SR,label=description,
                 audio=[encode(x-d),encode(d),encode(x)])
    write_player(payload,out)

def analyse(path,out='Session.html',debug=False):
    x=decode(path)
    d=separate(x)
    print('Reconnaissance des frappes…',flush=True)
    hits=transcribe(d,x)
    if debug:
        np.save('est.npy',d)
        Path('hits.json').write_text(json.dumps(hits))
    print(len(hits),'frappes · Recherche des temps…',flush=True)
    beats=beat_grid(d,hits)
    if debug: Path('beats.json').write_text(json.dumps(beats))
    export(Path(path).stem,x,d,hits,beats,out)
    print('Session prête.',flush=True)

if __name__=='__main__':
    import sys
    if sys.argv[1].lower().endswith('.html'):
        upgrade(sys.argv[1],sys.argv[2])
    else:
        analyse(sys.argv[1],*sys.argv[2:])



