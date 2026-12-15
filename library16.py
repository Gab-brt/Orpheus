"""Gestion locale des analyses, archives privées et diagnostics."""
from pathlib import Path
import json,re,subprocess,os,time,hashlib,zipfile,tempfile,shutil,base64,urllib.request,sys
root=Path(__file__).resolve().parent
test='--test' in sys.argv
def load(p,default=None):return json.loads(p.read_bytes()) if p.is_file() else default
def write(p,obj):
    p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix(p.suffix+'.saving')
    tmp.write_text(json.dumps(obj,allow_nan=False),encoding='utf8')
    tmp.replace(p)
settings=root/('test-settings.json' if test else 'settings.json')
cfg={'quality':'studio','gpu':True,'memory':4608,'speed':100,'volume':85,'autoBackup':False,**load(settings,{})}
music=Path(cfg.get('music',root/'ui'/'music'))
archives=Path(cfg.get('archives',root/('test-backups' if test else 'backups')))
scores=root/('test-partitions' if test else 'partitions')
prefs=root/('test-progress.json' if test else 'progression.json')
pending=root/('test-candidates' if test else 'candidates')
stats=root/('test-stats.json' if test else 'stats.json')
no_window=getattr(subprocess,'CREATE_NO_WINDOW',0)
python=root/'runtime/python.exe'
if not python.exists():python=Path(sys.executable)
models={
 'htdemucs_ft_drums.onnx':('https://huggingface.co/StemSplitio/htdemucs-ft-onnx/resolve/main/htdemucs_ft_drums.onnx','f76b68af36066e38885b369299b5032a861038f9b49da5aa6cf1c31cfa69cf27'),
 'hdemucs_high_trained.pt':('https://download.pytorch.org/torchaudio/models/hdemucs_high_trained.pt','a004b2790d73ffeaa535db458a1a79b539dfdbafbccc31f275d07e632ebd7816'),
 'oaf_drums.onnx':('https://huggingface.co/thebluescreen/oaf-drums-onnx/resolve/main/oaf_drums.onnx','23d4b05ce7e9715bdb4396823d68bc886e8a958fa9f6266c0f7132b78098b521'),
 'adtof_frame_rnn.onnx':('https://huggingface.co/thebluescreen/adtof-drums-onnx/resolve/main/adtof_frame_rnn.onnx','189ca3c2bc7339a5f0fdc0bb11069d4bcc4fafabd142e945228c368c379b6227')}
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def verify(repair=False):
    result={}
    for name,(url,key) in models.items():
        p=root/'models'/name
        ok=p.is_file() and digest(p)==key
        if not ok and repair:
            with tempfile.TemporaryDirectory(dir=root) as folder:
                dest=Path(folder)/name
                urllib.request.urlretrieve(url,dest)
                if digest(dest)!=key:raise ValueError('Empreinte invalide · '+name)
                dest.replace(p);ok=True
        result[name]=ok
    return result
def device():
    try:
        row=subprocess.check_output(['nvidia-smi','--query-gpu=name,memory.total,memory.used,utilization.gpu','--format=csv,noheader,nounits'],timeout=5,creationflags=no_window,stderr=subprocess.DEVNULL).decode().splitlines()[0].split(', ')
        return dict(name=row[0],total=int(row[1]),used=int(row[2]),usage=row[3])
    except Exception:return {}
def benchmark():
    mode='gpu' if cfg['gpu'] and (root/'gpu/torch').exists() and device() else 'cpu'
    script="""import sys,os,time
sys.path.insert(0,os.getcwd())
import studio
use=studio.configure()
import torch,onnxruntime as ort
if use and 'CUDAExecutionProvider' not in ort.get_available_providers():raise RuntimeError('ONNX CUDA absent')
dev='cuda' if use else 'cpu'
torch.set_num_threads(4)
a=torch.randn(1536,1536,device=dev)
(a@a).sum().item()
t=time.perf_counter()
for i in range(20):b=a@a
b.sum().item()
print(round((time.perf_counter()-t)*1000,2))"""
    proc=subprocess.run([str(python),'-X','utf8','-c',script],cwd=root,env=dict(os.environ,ORPHEUS_DEVICE=mode),capture_output=True,encoding='utf8',timeout=150,creationflags=no_window)
    if proc.returncode:raise ValueError('Test interrompu · '+proc.stderr[-180:])
    return dict(mode=mode,ms=proc.stdout.splitlines()[-1])
def status():
    history=load(stats,[])
    import ctypes
    buf=ctypes.create_string_buffer(64)
    buf[0]=64
    ram=0
    if os.name=='nt' and ctypes.windll.kernel32.GlobalMemoryStatusEx(buf):ram=int.from_bytes(buf[16:24],'little')//1048576
    return dict(config=cfg,device=device(),ram=ram,installed=(root/'gpu/torch').is_dir(),history=history,
        models={n:(root/'models'/n).stat().st_size if (root/'models'/n).exists() else 0 for n in models},
        space=sum(p.stat().st_size for p in music.glob('*') if p.is_file()),music=str(music),archives=str(archives),
        copies=[p.name for p in sorted(archives.glob('Orpheus-*.zip'),reverse=True)])
def config(data):
    global archives,music
    for k in ['quality','memory','speed','volume','gpu','autoBackup']:
        if k not in data:continue
        v=data[k]
        if k=='quality' and v not in ('standard','detail','studio'):raise ValueError()
        if k in ['memory','volume','speed'] and not (isinstance(v,int) and {'memory':2048,'speed':25,'volume':0}[k]<=v<={'memory':7168,'speed':100,'volume':100}[k]):raise ValueError()
    changes={k:data[k] for k in ['quality','memory','speed','volume','gpu','autoBackup'] if k in data}
    for key,current in [('archives',archives),('music',music)]:
        if data.get(key) and data[key]!=str(current):
            dest=Path(data[key])
            if not dest.is_absolute() or not re.fullmatch('[a-zA-Z]:',dest.drive) or not dest.parent.is_dir():raise ValueError('Indique un sous-dossier local avec un parent existant.')
            dest=dest.resolve()
            if key=='music':
                if dest.exists() or dest.is_relative_to(music):raise ValueError('Choisis un nouveau dossier pour copier la bibliothèque.')
                dest.mkdir()
                for n,p in files():
                    if n.startswith('music/'):shutil.copy2(p,dest/p.name)
            else:dest.mkdir(exist_ok=True)
            changes[key]=str(dest)
    write(settings,{**cfg,**changes});cfg.update(changes)
    archives=Path(cfg.get('archives',archives));music=Path(cfg.get('music',music))
def files():
    for folder,base,pat in [('music',music,r'[0-9a-f]{24}\.(json|info)'),('scores',scores,r'([0-9a-f]{24}|lesson\d+)\.json')]:
        for p in base.glob('*'):
            if re.fullmatch(pat,p.name) and not p.is_symlink():yield folder+'/'+p.name,p
    if prefs.exists():yield 'progression.json',prefs
def backup():
    archives.mkdir(exist_ok=True,parents=True)
    dest=archives/(time.strftime('Orpheus-%Y%m%d-%H%M%S-')+str(time.time_ns()%1000000)+'.zip')
    tmp=dest.with_suffix('.partial')
    try:
        hashes={}
        with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=1) as z:
            for n,p in files():
                hashes[n]=digest(p);z.write(p,n)
            c=json.dumps({k:v for k,v in cfg.items() if k not in ('music','archives')}).encode()
            z.writestr('settings.json',c);hashes['settings.json']=hashlib.sha256(c).hexdigest()
            z.writestr('manifest.json',json.dumps(hashes))
        with zipfile.ZipFile(tmp) as z:
            if z.testzip():raise ValueError('Archive incomplète.')
        tmp.replace(dest)
        return dest.name
    finally:tmp.unlink(missing_ok=True)
def restore(name):
    if not re.fullmatch(r'Orpheus-[0-9-]+\.zip',name):raise ValueError('Archive inconnue.')
    with tempfile.TemporaryDirectory(dir=root) as folder,zipfile.ZipFile(archives/name) as z:
        manifest=json.loads(z.read('manifest.json'))
        if set(z.namelist())!=set(manifest)|{'manifest.json'}:raise ValueError('Archive incomplète.')
        prepared={}
        for n,key in manifest.items():
            if not re.fullmatch(r'(music/[a-f0-9]{24}\.(info|json)|scores/([a-f0-9]{24}|lesson\d+)\.json|progression.json|settings.json)',n):raise ValueError('Entrée invalide.')
            if z.getinfo(n).file_size>200000000:raise ValueError('Fichier trop volumineux.')
            raw=z.read(n)
            if hashlib.sha256(raw).hexdigest()!=key:raise ValueError('Empreinte incorrecte.')
            obj=json.loads(raw)
            if n.startswith('music/') and n.endswith('.info') and obj.get('id')!=Path(n).stem:raise ValueError('Identifiant invalide.')
            if n=='settings.json':
                obj={k:v for k,v in obj.items() if k in ['quality','gpu','memory','speed','volume','autoBackup']}
                raw=json.dumps({**cfg,**obj}).encode()
            p=Path(folder)/n;p.parent.mkdir(exist_ok=True);p.write_bytes(raw)
            prepared[n]=p
        if 'settings.json' not in prepared:raise ValueError('Paramètres manquants.')
        for n in prepared:
            if n.startswith('music/') and n.rsplit('.',1)[0]+('.json' if n.endswith('.info') else '.info') not in prepared:
                raise ValueError('Piste ou description absente de la sauvegarde.')
        previous=backup()
        prior=dict(files());prior['settings.json']=settings
        targets={n:prior.get(n, (music if n.startswith('music/') else scores)/Path(n).name) for n in set(prepared)|set(prior)}
        targets['progression.json']=prefs
        old={}
        try:
            for n,dest in targets.items():
                dest.parent.mkdir(exist_ok=True)
                if dest.exists():
                    rollback=dest.with_suffix(dest.suffix+'.rollback')
                    dest.replace(rollback);old[dest]=rollback
                else:old[dest]=None
                if n in prepared:shutil.copyfile(prepared[n],dest)
        except Exception:
            for dest,p in old.items():
                if p:p.replace(dest)
                else:dest.unlink(missing_ok=True)
            raise
        cfg.update(load(settings))
        for p in old.values():
            if p:p.unlink(missing_ok=True)
        for f in pending.glob('*.json'):f.unlink()
        return previous
def check_id(k):
    if not re.fullmatch('[a-f0-9]{24}',k) or not (music/(k+'.info')).exists():raise ValueError('Titre introuvable.')
def summary(k):
    check_id(k)
    def info(folder):
        d=load(folder/(k+'.json'))
        if not d:return None
        return dict(hits=len(d['hits']),bars=(len(d['beats'])-1)//4,bpm=round(60*(len(d['beats'])-1)/(d['beats'][-1]-d['beats'][0]),1),
          uncertain=sum(v<75 for v in d.get('confidence',[])) if 'confidence' in d else None,sections=len(d.get('sections',[])),mode=d.get('label'))
    return dict(old=info(music),new=info(pending),variants=list(load(scores/(k+'.json'),{}).get('versions',{})))
def accept(k):
    check_id(k)
    if not (pending/(k+'.json')).exists():raise ValueError('Aucune proposition.')
    name=backup()
    old=load(scores/(k+'.json'),{})
    changed={}
    try:
        for ext in ('.json','.info'):
            dest=music/(k+ext)
            new=dest.with_suffix(ext+'.next')
            shutil.copyfile(pending/(k+ext),new)
            prior=dest.with_suffix(ext+'.prior')
            dest.replace(prior);changed[dest]=prior
            new.replace(dest)
        if old:
            new=load(music/(k+'.json'))
            old['active']='base'
            if new.get('resetReview',True):old.pop('review',None)
            if new.get('resetSections',False):old.pop('sections',None)
            write(scores/(k+'.json'),old)
    except Exception:
        for dest,prior in changed.items():prior.replace(dest)
        raise
    for dest,prior in changed.items():
        prior.unlink(missing_ok=True)
        (pending/dest.name).unlink(missing_ok=True)
    return name
def run(file,title,quality,notify,k='',flags='',source=False):
    if quality not in ('studio','detail','standard'):raise ValueError('Mode inconnu.')
    env=dict(os.environ,ORPHEUS_STORE=str(pending if k else music))
    if k:
        check_id(k)
        env.update(ORPHEUS_TARGET=k,ORPHEUS_OLD=str(music/(k+'.json')),ORPHEUS_SOURCE=str(int(source)),ORPHEUS_REUSE=str(int('a' not in flags)),ORPHEUS_GRID=str(int('t' not in flags)),ORPHEUS_NOTES=str(int('n' not in flags)),ORPHEUS_SECTIONS=str(int('s' in flags)))
    gpu=device() if cfg['gpu'] and (root/'gpu/torch').exists() and file.suffix not in ('.html','.htm') else {}
    free=gpu.get('total',0)-gpu.get('used',0)
    env['ORPHEUS_MB']=str(min(cfg['memory'],max(2048,free-1000)))
    start=time.monotonic();fallback=False
    for mode in (['gpu','cpu'] if free>=3200 else ['cpu']):
        env['ORPHEUS_DEVICE']=mode
        last=''
        with open(root/'analysis.log','a' if fallback else 'w',encoding='utf8') as log:
            proc=subprocess.Popen([str(python),'-X','utf8','-u','import_song.py',str(file),title,quality],env=env,stdout=subprocess.PIPE,stderr=log,encoding='utf8',creationflags=no_window)
            for line in proc.stdout:
                last=line.strip();notify(last)
            code=proc.wait()
        if not code:break
        if mode=='gpu':fallback=True;notify('RETRY')
    row=dict(date=time.strftime('%d/%m %H:%M'),seconds=round(time.monotonic()-start,1),mode=mode,quality=quality,fallback=fallback,error=(last[:120] if last.startswith('FAIL') else 'Analyse interrompue') if code else '')
    write(stats,([row]+load(stats,[]))[:40])
    if code:raise ValueError(row['error'])
    return dict(duplicate=last=='DUP',**row)
