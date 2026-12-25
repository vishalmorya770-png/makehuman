import sys,pathlib
from PIL import Image,ImageDraw
d=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
fs=sorted(d.glob('*.jpg'))
C,R=5,6
for s in range(0,len(fs),C*R):
    im=Image.new('RGB',(C*384,R*216),'black'); dr=ImageDraw.Draw(im)
    for k,f in enumerate(fs[s:s+C*R]):
        t=Image.open(f); t.thumbnail((384,216)); x,y=(k%C)*384,(k//C)*216
        im.paste(t,(x,y)); dr.rectangle([x,y,x+40,y+16],fill='black'); dr.text((x+4,y+3),f.stem,fill='white')
        dr.rectangle([x,y,x+383,y+215],outline=(255,255,255))
    im.save(out/f'sheet{s//(C*R):02d}.jpg',quality=88)
print(len(fs))
