"""Travailleur local. Ne jamais exécuter le HTML fourni."""
from pathlib import Path
import math, json, hashlib, base64, sys, os, traceback
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
if __name__=='__main__':sys.argv[1]=str(Path(sys.argv[1]).resolve())
os.chdir(root/'models')
os.environ['NUMBA_CACHE_DIR']=str(root/'cache')
store=Path(os.environ.get('ORPHEUS_STORE',root/'ui'/'music'))
quality=sys.argv[3] if len(sys.argv)>3 else 'standard'
target=os.getenv('ORPHEUS_TARGET')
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

def save(d,extra=None):
    validate(d)
    if len(d['audio'])!=3: raise ValueError('Conversion nécessaire')
    pedal=d.get('pedal',[])
    key=target or hashlib.sha256(d['audio'][1].encode()).hexdigest()[:24]
    meta={'id':key,'title':d['title'][:240],'duration':d['duration'],'bpm':round(60*(len(d['beats'])-1)/(d['beats'][-1]-d['beats'][0]))}
    if not target and (store/(key+'.info')).exists() and (store/(key+'.json')).exists():
        print('DUP',flush=True)
        return
    d={k:d[k] for k in ['duration','title','hits','audio','beats']}
    d['pedal']=pedal
    d['label']='Analyse détaillée' if len(sys.argv)>3 and sys.argv[3]=='detail' and Path(sys.argv[1]).suffix.lower() not in ('.html','.htm') else 'Session'
    if extra:extra(d)
    if quality=='studio' and extra:d['label']='Studio'
    if target:
        old=json.loads(Path(os.environ['ORPHEUS_OLD']).read_bytes())
        if abs(old['duration']-d['duration'])>.5:raise ValueError('Durées incompatibles. Choisis la même version du morceau.')
        if os.getenv('ORPHEUS_REUSE')=='1':d['audio']=old['audio']
        if os.getenv('ORPHEUS_GRID')=='1':d['beats']=old['beats']
        if os.getenv('ORPHEUS_NOTES')=='1':
            for field in ('hits','pedal','confidence','feel','label'):
                d.pop(field,None)
                if field in old:d[field]=old[field]
        d['resetReview']=os.getenv('ORPHEUS_NOTES')!='1'
        d['resetSections']=os.getenv('ORPHEUS_SECTIONS')=='1'
        if not d['resetSections']:d['sections']=old.get('sections',[])
        meta['bpm']=round(60*(len(d['beats'])-1)/(d['beats'][-1]-d['beats'][0]))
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
        import studio
        studio.configure()
        import engine
        x=engine.decode(path)
        if target and abs(json.loads(Path(os.environ['ORPHEUS_OLD']).read_bytes())['duration']-x.shape[1]/engine.SR)>.5:
            raise ValueError('Durées incompatibles. Choisis la même version du morceau.')
        detail=len(sys.argv)>3 and sys.argv[3]=='detail'
        if os.getenv('ORPHEUS_REUSE')=='1':
            import tempfile
            with tempfile.TemporaryDirectory(dir=root) as folder:
                tmp=Path(folder)/'drums.mp3'
                tmp.write_bytes(base64.b64decode(json.loads(Path(os.environ['ORPHEUS_OLD']).read_bytes())['audio'][1]))
                drums=engine.decode(tmp)
                size=min(drums.shape[1],x.shape[1])
                drums=drums[:,:size];x=x[:,:size]
        else:
            drums=engine.separate_detail(x) if detail or quality=='studio' else engine.separate(x)
        print('TRANSCRIPTION',flush=True)
        if os.getenv('ORPHEUS_NOTES')=='1':
            hits=[h[:2] for h in json.loads(Path(os.environ['ORPHEUS_OLD']).read_bytes())['hits']]
        elif quality=='studio':hits,confidence=studio.consensus(engine,drums,x)
        else:
            hits=engine.transcribe(drums,x)
            if detail:hits=engine.refine_attacks(drums,hits)
        print('TEMPO',flush=True)
        if os.getenv('ORPHEUS_GRID')=='1':beats=json.loads(Path(os.environ['ORPHEUS_OLD']).read_bytes())['beats']
        else:beats=studio.tempo(engine,drums,hits) if quality=='studio' else engine.beat_grid(drums,hits)
        print('ENCODAGE',flush=True)
        def output(d,out):
            def extra(obj):
                if quality=='studio' and os.getenv('ORPHEUS_NOTES')!='1':studio.enrich(drums,obj,confidence)
                old=json.loads(Path(os.environ['ORPHEUS_OLD']).read_bytes()) if target else {}
                grid=old['beats'] if os.getenv('ORPHEUS_GRID')=='1' else beats
                notes=old['hits'] if os.getenv('ORPHEUS_NOTES')=='1' else obj['hits']
                obj['sections']=studio.structure(x,grid,notes)
                if quality=='studio' and os.getenv('ORPHEUS_NOTES')!='1':studio.swing(obj,grid)
                if target and os.getenv('ORPHEUS_SOURCE')!='1':
                    obj['audio'][2]=json.loads(Path(os.environ['ORPHEUS_OLD']).read_bytes())['audio'][2]
            save(d,extra)
        engine.write_player=output
        if os.getenv('ORPHEUS_REUSE')=='1':
            hdr=json.loads(Path(os.environ['ORPHEUS_OLD']).read_bytes())
            if abs(hdr['duration']-x.shape[1]/engine.SR)>.5:raise ValueError('Durées incompatibles.')
            notes,pedal=engine.hd3(drums,hits)
            output(dict(title=hdr['title'],duration=hdr['duration'],audio=hdr['audio'],hits=notes,beats=beats,pedal=pedal),None)
            return
        engine.export(sys.argv[2] if len(sys.argv)>2 else path.stem,x,drums,hits,beats,None)
    else: raise ValueError('Format inconnu')

if __name__=='__main__':
    try:main(Path(sys.argv[1]).resolve())
    except Exception as exc:
        traceback.print_exc()
        print('FAIL '+(str(exc)[:155] if isinstance(exc,ValueError) else 'Vérifie le format et la durée du fichier.'),flush=True)
        sys.exit(1)
