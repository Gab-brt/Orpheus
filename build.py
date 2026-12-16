"""Icône Windows multi-résolution, lyre et onde Orpheus."""
from pathlib import Path
from PIL import Image,ImageDraw
im=Image.new('RGBA',(1024,1024))
d=ImageDraw.Draw(im)
d.rounded_rectangle((8,8,1016,1016),220,fill='#111216')
orange='#ff793d'
def point(x,y):return round(x*8+96),round(y*8+96)
def dot(x,y,r):
 d.ellipse((*point(x-r,y-r),*point(x+r,y+r)),fill=orange)
def stroke(points,w):
 d.line([point(*p) for p in points],fill=orange,width=w*8,joint='curve')
 for p in points:dot(*p,w/2)
def curve(a,b,c,e):
 return [tuple((1-t)**3*x+3*t*(1-t)**2*y+3*t*t*(1-t)*z+t**3*q for x,y,z,q in zip(a,b,c,e)) for t in (i/60 for i in range(61))]
for flip in [False,True]:
 pts=curve((12,14),(17,-1),(31,12),(21,30))+curve((21,30),(-6,75),(9,96),(52,96))
 stroke([(104-x if flip else x,y) for x,y in pts],13)
 dot(92 if flip else 12,13,10)
stroke([(23,23),(81,23)],8)
for x,h in [(36,16),(52,38),(68,16)]:stroke([(x,57-h/2),(x,57+h/2)],9)
im.resize((256,256),Image.Resampling.LANCZOS).save(Path(__file__).with_name('orpheus.ico'),sizes=[(n,n) for n in (16,24,32,48,64,128,256)])
