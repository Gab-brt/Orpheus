"""Travailleur local. Ne jamais exécuter le HTML fourni."""
from pathlib import Path
import math, json, hashlib, base64, sys, os, traceback
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
if __name__=='__main__':sys.argv[1]=str(Path(sys.argv[1]).resolve())
os.chdir(root/'models')
os.environ['NUMBA_CACHE_DIR']=str(root/'cache')
store=root/'ui'/'music'
store.mkdir(parents=True,exist_ok=True)

def validate(d):
    n=d['duration']
    if not 0<n<=601: raise ValueError('Durée invalide')
    times=d['beats']
    if len(times)<5 or len(times)>10000 or len(times)%4!=1 or not all(math.isfinite(x) for x in times) or any(b<=a for a,b in zip(times,times[1:])):
        raise ValueError('Grille de temps incorrecte')
    if len(d['hits'])>50000 or any(not 0<=t<=n+.05 or k not in ('kick','snare','hat','ride','tom','tom1','tom2','tom3','crash','bell','clave') for t,k in d['hits']):
        raise ValueError('Frappes invalides')
    if any(not 0<=a<=b<=n+1 for a,b in d.get('pedal',[])):raise ValueError('Pédale incorrecte')
    if len(d['audio']) not in [2,3]:raise ValueError('Pistes absentes')
    for s in d['audio']:
        if len(base64.b64decode(s,validate=True))<100:raise ValueError('Piste vide')
    if not isinstance(d['title'],str):raise ValueError('Titre invalide')

def save(d):
    validate(d)
    if len(d['audio'])!=3: raise ValueError('Conversion nécessaire')
    pedal=d.get('pedal',[])
    key=hashlib.sha256(d['audio'][1].encode()).hexdigest()[:24]
    meta={'id':key,'title':d['title'][:240],'duration':d['duration'],'bpm':round(60*(len(d['beats'])-1)/(d['beats'][-1]-d['beats'][0]))}
    if (store/(key+'.info')).exists() and (store/(key+'.json')).exists():
        print('DUP',flush=True)
        return
    d={k:d[k] for k in ['duration','title','hits','audio','beats']}
    d['pedal']=pedal
    d['label']='Analyse détaillée' if len(sys.argv)>3 and sys.argv[3]=='detail' and Path(sys.argv[1]).suffix.lower() not in ('.html','.htm') else 'Session'
    for suffix,data in [('.json',d),('.info',meta)]:
        path=store/(key+suffix)
        tmp=path.with_suffix('.partial')
        tmp.write_text(json.dumps(data,ensure_ascii=True,allow_nan=False),encoding='utf8')
        tmp.replace(path)
    print('OK',flush=True)

def main(path):
    if path.suffix.lower() in ['.html','.htm']:
        if path.stat().st_size>100_000_000:raise ValueError('Fichier trop volumineux')
        print('SESSION',flush=True)
        d=json.JSONDecoder().raw_decode(path.read_text(encoding='utf-8-sig').split('const song=',1)[1])[0]
        validate(d)
        if len(d['audio'])==2:
            import engine,tempfile
            with tempfile.TemporaryDirectory() as folder:
                dest=Path(folder)/'upgraded.html'
                engine.upgrade(path,dest)
                d=json.JSONDecoder().raw_decode(dest.read_text(encoding='utf8').split('const song=',1)[1])[0]
        save(d)
    elif path.suffix.lower() in ['.mp3','.m4a','.wav','.flac','.ogg','.aac']:
        import engine
        x=engine.decode(path)
        detail=len(sys.argv)>3 and sys.argv[3]=='detail'
        drums=engine.separate_detail(x) if detail else engine.separate(x)
        print('TRANSCRIPTION',flush=True)
        hits=engine.transcribe(drums,x)
        if detail:hits=engine.refine_attacks(drums,hits)
        print('TEMPO',flush=True)
        beats=engine.beat_grid(drums,hits)
        print('ENCODAGE',flush=True)
        def output(d,out):
            save(d)
        engine.write_player=output
        engine.export(sys.argv[2] if len(sys.argv)>2 else path.stem,x,drums,hits,beats,None)
    else: raise ValueError('Format inconnu')

if __name__=='__main__':
    try:main(Path(sys.argv[1]).resolve())
    except Exception as exc:
        traceback.print_exc()
        print('FAIL '+(str(exc)[:155] if isinstance(exc,ValueError) else 'Vérifie le format et la durée du fichier.'),flush=True)
        sys.exit(1)
