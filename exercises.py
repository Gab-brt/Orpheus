"""Construire les exercices prédéfinis à partir du pack WAV Big Rusty CC0."""
from pathlib import Path
import numpy as np,zipfile,io,json,base64,soundfile as sf,subprocess,imageio_ffmpeg,tempfile
from scipy.signal import resample_poly
folder=Path(__file__).parent/'ui'/'practice'
folder.mkdir(exist_ok=True)
z=zipfile.ZipFile('kit.zip')
samples={}
for k,id in zip(['kick','snare','hat','tom1','tom2','tom3','crash','ride'],['Kick','Snare','Closed Hat','Tom 14','Tom 15','Floor Tom 22','Crash','Ride']):
    p=next(x for x in z.namelist() if x.endswith(' - '+id+' (hard).wav'))
    a,sr=sf.read(io.BytesIO(z.read(p)),always_2d=True)
    a=resample_poly(a.mean(1),147,160)
    samples[k]=a/np.max(abs(a))*dict(kick=.4,snare=.39,hat=.19,crash=.29,ride=.23).get(k,.38)
Q='048c'
E='02468ace'
S='0123456789abcdef'
def bar(h='',k='',s='',a='',b='',c='',r='',x=''):
    return [(int(n,16),key) for key,seq in zip(samples,[k,s,h,a,b,c,x,r]) for n in seq]
items=[]
def add(title,tip,bpm,*bars):
    idx=len(items)+1
    assert len(bars) in (1,2,4)
    seq=bars*(4//len(bars))
    sec=60/bpm
    hits=sorted([[round((i*4+j/4)*sec,5),k] for i,m in enumerate(seq) for j,k in m])
    assert len(set(map(tuple,hits)))==len(hits)
    for t,_ in hits:assert len([1 for v,k in hits if t==v and k!='kick'])<=2,title
    length=round(44100*16*sec)
    kit=np.zeros(length)
    click=kit.copy()
    for t,k in hits:
        i=round(t*44100)
        a=samples[k][:length-i]
        kit[i:i+len(a)]+=a
    for j in range(16):
        i=round(j*sec*44100)
        t=np.arange(2000)/44100
        click[i:i+2000]=.23*np.sin(2*np.pi*t*(1400 if j%4==0 else 940))*np.exp(-85*t)
    def mp3(y):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'out.mp3'
            subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-f','f32le','-ar','44100','-ac','1','-i','-','-b:a','112k',str(p)],input=y.astype('<f4').tobytes(),check=True)
            return base64.b64encode(p.read_bytes()).decode()
    key='lesson'+str(idx)
    meta=dict(id=key,title=title,tip=tip,bpm=bpm,duration=16*sec,level=1+(idx-1)//4)
    items.append(meta)
    obj=dict(**meta,hits=hits,pedal=[[0,16*sec]] if any(k=='hat' for _,k in hits) else [],beats=[j*sec for j in range(17)],label='Exercice '+str(idx),audio=[mp3(click),mp3(kit),mp3(kit+click)])
    (folder/(key+'.json')).write_text(json.dumps(obj),encoding='utf8')
beat=bar(E,'08','4c')
fill=bar('02468a','08','4c','d','e','f')
add('Garder la pulsation','Sur la caisse claire, alterne droite et gauche. Compte 1, 2, 3, 4 à voix haute.',60,bar(s=Q))
add('Doubler les frappes','Passe des noires aux croches sans accélérer le décompte. Alterne les mains.',62,bar(s=Q),bar(s=E))
add('Main et pied','Ferme le charleston. Fais coïncider le pied droit avec chaque frappe de la main droite.',66,bar(Q,Q))
add('Le premier rythme','Garde les noires à droite. Joue la grosse caisse sur 1 et 3, la caisse claire sur 2 et 4.',70,bar(Q,'08','4c'))
add('Rock en croches','Compte 1 et 2 et 3 et 4 et. Garde la main droite régulière entre les coups de caisse claire.',72,beat)
add('Deux coups de pied','Ajoute la grosse caisse sur le « et » du troisième temps. Garde le charleston stable.',76,bar(E,'08a','4c'))
add('Changer de cymbale','Joue deux mesures sur le charleston puis deux sur la ride, sans déplacer la caisse claire.',80,beat,beat,bar(k='08',s='4c',r=E),bar(k='08',s='4c',r=E))
add('Le premier break','La quatrième mesure finit par quatre doubles croches. Pars de la caisse claire et descends les trois toms.',76,beat,beat,beat,fill)
add('Le pied à contretemps','Place le deuxième coup de grosse caisse entre 2 et 3. Le charleston continue en croches.',80,bar(E,'068','4c'))
add('Retour sur la crash','Remplace la première croche par une crash à chaque reprise. Reviens immédiatement sur le charleston.',82,bar('2468ace','08','4c',x='0'),beat,beat,fill)
add('Les trois toms','Quatre groupes de quatre coups, en commençant par la caisse claire. Laisse les poignets souples.',74,bar(s='0123',a='4567',b='89ab',c='cdef'))
add('Rock en mouvement','Alterne les deux motifs de grosse caisse. Cherche les points où le pied rejoint le charleston.',90,bar(E,'028','4c'),bar(E,'068a','4c'))
add('Décaler le pied','La deuxième grosse caisse tombe juste avant le deuxième temps. Ne déplace pas la caisse claire.',78,bar(E,'038','4c'))
add('Doubles croches au charleston','Alterne les mains sur le charleston. Déplace la main droite sur la caisse claire aux temps 2 et 4.',82,bar('012356789abdef','08','4c'))
add('Paradiddle sur deux pads','Joue D G D D puis G D G G. Main droite sur le tom 1, gauche sur la caisse claire.',84,bar(s='14579cdf',a='02368abe'))
add('Fin de phrase','Garde le rythme pendant trois mesures. Sur les temps 3 et 4 de la dernière, descends par paires de coups.',96,beat,bar(E,'028a','4c'),beat,bar('0246','0','489','ab','cd','ef'))
add('Indépendance sur la ride','La ride marque les croches. Place les doubles de grosse caisse juste avant les temps 2 et 4.',94,bar(k='038b',s='4c',r=E))
add('Caisse claire déplacée','Alterne un rythme droit et une mesure où la deuxième caisse claire arrive une double croche en avance.',98,beat,bar(E,'08','4b'))
add('Paradiddle et grosse caisse','Garde D G D D puis G D G G sur deux pads. Ajoute la grosse caisse sur chaque temps.',96,bar(k=Q,s='14579cdf',a='02368abe'))
add('Quatre mesures de concert','Anticipe la crash de reprise, passe sur la ride puis joue le break en doubles croches. Enchaîne trois tours.',108,bar('2468ace','068','4c',x='0'),bar(E,'038a','4c'),bar(k='068b',s='4c',r=E),bar('0246','02','489','ab','cd','ef'))
(folder/'index.json').write_text(json.dumps(items),encoding='utf8')
