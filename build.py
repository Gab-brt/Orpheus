from pathlib import Path
from PIL import Image,ImageDraw
root=Path(__file__).parent
im=Image.new('RGBA',(256,256));d=ImageDraw.Draw(im)
d.rounded_rectangle((4,4,252,252),58,fill='#ff884b')
for i,h in enumerate([52,109,170,91,42]):
 x=48+40*i
 d.rounded_rectangle((x-10,128-h//2,x+10,128+h//2),10,fill='#1d1510')
im.save(root/'orpheus.ico',sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])
# Le lecteur de bureau est maintenu directement dans ui/player.html.
