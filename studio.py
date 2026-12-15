"""Calcul local. L'environnement GPU est choisi avant tout import de torch."""
import os,sys,json,time,math,base64,tempfile
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
def configure():
    use=os.environ.get('ORPHEUS_DEVICE')=='gpu'
    if use:
        sys.path.insert(0,str(ROOT/'gpu'))
    import torch
    if use:
        if not torch.cuda.is_available():raise RuntimeError('CUDA indisponible')
        limit=int(os.getenv('ORPHEUS_MB',4608))*1048576
        torch.cuda.set_per_process_memory_fraction(min(1.,limit/torch.cuda.get_device_properties(0).total_memory))
        torch.ones(8,device='cuda').sum().item()
        torch.backends.cudnn.benchmark=False
        print('CUDA · '+torch.cuda.get_device_name(),flush=True)
    else:os.environ['CUDA_VISIBLE_DEVICES']='-1'
    return use

def run_detail(engine,x):
    return engine.separate_detail(x)

def consensus(engine,drums,x):
    # Même référentiel temporel pour les trois passes. La deuxième change le
    # contexte des fenêtres, la troisième utilise un autre séparateur.
    sr=engine.SR
    print('TRANSCRIPTION',flush=True)
    def pass_hits(d,m):
        h=engine.transcribe(d,m)
        return engine.refine_attacks(d,h)
    first=pass_hits(drums,x)
    delay=sr//3
    def pad(a):return np.pad(a,((0,0),(delay,0)))
    second=[[t-delay/sr,k] for t,k in pass_hits(pad(drums),pad(.7*x+.3*drums)) if t>=delay/sr]
    print('CROSS',flush=True)
    alt=engine.separate(x)
    third=pass_hits(alt,x)
    events=sorted((t,k,p) for p,hits in enumerate((first,second,third)) for t,k in hits)
    groups=[]
    metal=('ride','bell','crash')
    for t,k,p in events:
        for g in reversed(groups):
            if t-g[0][0]>.032:break
            if (k==g[0][1] or k in metal and g[0][1] in metal) and all(v[2]!=p for v in g):
                g.append((t,k,p));break
        else:
            groups.append([(t,k,p)]);continue
        if t-g[0][0]>.032:groups.append([(t,k,p)])
    y=drums.mean(0)
    out=[]
    for group in groups:
        t=round(float(np.median([a for a,_,_ in group])),5)
        keys=[k for _,k,_ in group]
        k=max(keys,key=keys.count)
        i=int(t*sr)
        a=y[i:i+900]
        if len(a)<20:continue
        energy=np.sqrt(np.mean(a*a))
        # Une hypothèse isolée sans appui de la passe principale est écartée.
        if len(group)==1 and (group[0][2]!=0 or energy<.0004):continue
        score=[0,32,68,94][len(group)]-12*(len(set(keys))-1)
        if max(z[0] for z in group)-min(z[0] for z in group)>.018:score-=10
        out.append((t,k,max(5,score)))
    out.sort()
    return [[t,k] for t,k,_ in out],[v for _,_,v in out]

def tempo(engine,d,hits):
    # Choix entre pulsation estimée, demi-tempo et double tempo.
    from scipy.ndimage import median_filter
    raw=np.array(engine.beat_grid(d,hits))
    if len(raw)<5:return raw.tolist()
    candidates=[raw,raw[::2],raw[1::2],np.interp(np.arange(0,len(raw)-1,.5),np.arange(len(raw)),raw)]
    points=[(t,k) for t,k in hits if k in ('kick','snare','crash')]
    ts=np.array([t for t,k in points])
    best=(-1e9,raw)
    for cand in candidates:
        if len(cand)<4:continue
        bpm=60/np.median(np.diff(cand))
        if not 54<=bpm<=195:continue
        idx=np.clip(np.searchsorted(cand,ts),1,len(cand)-1)
        idx-=np.abs(cand[idx-1]-ts)<np.abs(cand[idx]-ts)
        good=abs(ts-cand[idx])<.075
        for phase in range(4):
            score=sum({'kick':[2,0,1,0],'snare':[-1,3,-1,3],'crash':[4,0,0,0]}[k][(n+phase)%4] for n,ok,(_,k) in zip(idx,good,points) if ok)
            score-=len(points)*.2*abs(math.log(bpm/108))
            if score>best[0]:
                best=score,np.r_[cand[0]-np.arange(phase,0,-1)*np.median(np.diff(cand)),cand]
    grid=best[1].copy()
    # Lissage local des écarts sans annuler les variations du batteur.
    if len(ts):
        delta=[]
        for t in grid:
            j=abs(ts-t).argmin()
            delta.append(ts[j]-t if abs(ts[j]-t)<.066 else 0)
        grid+=.55*median_filter(delta,3)+.25*np.array(delta)
    while grid[0]>.0001:grid=np.r_[grid[0]-np.arange(4,0,-1)*np.median(np.diff(grid[:9])),grid]
    while len(grid)>5 and grid[4]<=0:grid=grid[4:]
    while grid[-1]<d.shape[1]/engine.SR or len(grid)%4!=1:grid=np.append(grid,grid[-1]+np.median(np.diff(grid[-9:])))
    return np.round(grid,5).tolist()

def enrich(d,obj,confidence):
    # Attaques relatives par instrument, résonance des cymbales, registre des toms.
    y=d.mean(0)
    hits=obj['hits']
    powers=[]
    for t,k in hits:
        i=int(t*44100)
        powers.append(float(np.linalg.norm(y[i:i+1100])))
    norms={k:float(np.median([v for v,h in zip(powers,hits) if h[1]==k]))+.00001 for k in set(h[1] for h in hits)}
    for j,h in enumerate(hits):
        t,k=h;i=int(t*44100)
        ratio=powers[j]/norms[k]
        style='normal'
        if k=='snare' and ratio<.48:style='ghost'
        if k=='hat' and i+6600<len(y):
            if j+1==len(hits) or hits[j+1][0]-t>.14:
                def high(a):return np.linalg.norm(np.diff(a))
                tail=high(y[i+4200:i+6400])/(high(y[i:i+2200])+.00001)
                style='open' if tail>.47 else 'half' if tail>.26 else 'closed'
        if k.startswith('tom'):
            a=y[i+650:i+6200]
            if len(a)>3000:
                spec=np.abs(np.fft.rfft(a*np.hanning(len(a)),44100))
                hz=70+np.argmax(spec[70:218]+.25*spec[140:436:2])
                h[1]='tom1' if hz>=155 else 'tom2' if hz>=117 else 'tom3'
            confidence[j]=min(72,confidence[j])
        if k in ('ride','crash','bell'):confidence[j]=min(82,confidence[j])
        h.extend([style,'',int(np.clip(78*ratio,20,100))])
    obj['confidence']=confidence

def swing(obj,grid):
    # Seulement si les contretemps sont régulièrement proches du dernier triolet.
    stamps=np.array(grid)
    phases=np.interp([h[0] for h in obj['hits']],stamps,np.arange(len(stamps)))
    mid=phases%1
    swing=(mid>.59)&(mid<.73)
    straight=(mid>.42)&(mid<.56)
    if swing.sum()<8 or swing.sum()<straight.sum()*2:return
    obj['feel']='Swing probable'
    for h,ok in zip(obj['hits'],swing):
        if ok:h.append(3)

def structure(x,beats,hits):
    # Descripteurs par mesure, ruptures et rapprochement des motifs répétés.
    edges=np.clip(beats[::4],0,x.shape[1]/44100)
    if len(edges)<3:return [[0,'Début']]
    rows=[]
    for a,b in zip(edges,edges[1:]):
        z=x[0,int(a*44100):int(b*44100):4]
        z=z[:len(z)//1024*1024]
        spec=np.abs(np.fft.rfft(z.reshape(-1,1024),axis=1)).mean(0) if len(z) else np.zeros(513)
        vals=[math.log1p(np.mean(g)) for g in np.array_split(spec,12)]
        vals.extend(sum(a<=h[0]<b and h[1]==key for h in hits) for key in ['snare','kick','hat','ride','crash'])
        rows.append(vals)
    v=np.array(rows);v=(v-v.mean(0))/(v.std(0)+.3)
    diff=[np.linalg.norm(v[max(0,j-3):j].mean(0)-v[j:j+3].mean(0)) for j in range(1,len(v))]
    cuts=[0]
    for j in np.argsort(diff)[::-1]+1:
        if diff[j-1]<np.percentile(diff,70) or len(cuts)>=max(2,len(v)//7):break
        if min(abs(j-i) for i in cuts+[len(v)])>=min(4,len(v)//2):cuts.append(int(j))
    cuts.sort();cuts.append(len(v))
    vec=[v[i:j].mean(0) for i,j in zip(cuts,cuts[1:])]
    # Un seul groupe récurrent peut être le refrain. La répétition du
    # rythme de base ne suffit pas à identifier tous les couplets.
    groups=[]
    for n in range(1,len(vec)-1):
        if cuts[n+1]-cuts[n]<=4:continue
        candidates=[m for m in range(1,len(vec)-1) if abs(n-m)>1 and cuts[m+1]-cuts[m]>4
                    and abs((cuts[m+1]-cuts[m])-(cuts[n+1]-cuts[n]))<=3
                    and np.linalg.norm(vec[n]-vec[m])<1.6]
        if candidates:groups.append([n]+candidates)
    chorus=set(max(groups,key=lambda g:np.mean([vec[m][:12].mean()+.25*vec[m][12:].mean() for m in g])+.12*len(g),default=[]))
    result=[]
    for n,(i,j) in enumerate(zip(cuts,cuts[1:])):
        repeated=n in chorus
        label='Refrain' if repeated else 'Couplet'
        if n==0:label='Intro'
        elif n==len(vec)-1:label='Outro'
        elif j-i<=4:label='Break'
        elif not repeated and n>len(vec)*.6 and not any(r[1]=='Pont' for r in result):label='Pont'
        result.append([round(float(edges[i]),3),label])
    return result
