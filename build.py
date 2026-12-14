from pathlib import Path
from PIL import Image,ImageDraw
root=Path(__file__).parent
im=Image.new('RGBA',(256,256));d=ImageDraw.Draw(im)
d.rounded_rectangle((4,4,252,252),58,fill='#ff884b')
for i,h in enumerate([52,109,170,91,42]):
 x=48+40*i
 d.rounded_rectangle((x-10,128-h//2,x+10,128+h//2),10,fill='#1d1510')
im.save(root/'orpheus.ico',sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])
s=(root/'player.html').read_text(encoding='utf8')
s=s.replace("const song=__SONG__;", """(async()=>{
const id=window.frameElement.dataset.track;
if(!/^(lesson[0-9]+|[a-f0-9]{24})$/.test(id))throw Error();
const lesson=id.startsWith('lesson');
const song=await (await fetch((lesson?'practice/':'music/')+id+'.json')).json();
if(lesson){
 document.querySelectorAll('nav button').forEach((el,i)=>el.textContent=['Batterie + clic','Batterie','Métronome'][i]);
 document.getElementById('guide').textContent='Quatre mesures en boucle   ·   Espace pour lire ou mettre en pause';
}""")
s=s.replace('a.preload=',"a.loop=lesson; a.preload=").replace("window.onresize=layout;","window.onresize=layout;window.focus();")
s=s.replace('</script>',"""})().catch(err=>{document.getElementById('error').textContent='Lecture impossible. Vérifie le fichier importé.'});
</script>""")
(root/'ui/player.html').write_text(s,encoding='utf8')

