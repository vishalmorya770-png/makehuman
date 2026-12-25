import sys,pathlib,json,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
# usage: focus.py out.jpg line:shot:frac ...
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=__import__('os').environ.get('CHROME_PATH') or None,args=['--allow-file-access-from-files']); pg=b.new_page()
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(pathlib.Path('page.html').resolve().as_uri())
    pg.evaluate("async()=>{await document.fonts.load('800 70px Mukta','क ONE ₹');await document.fonts.ready}")
    if errs: raise SystemExit(errs)
    items=sys.argv[2:]; C=4; W,H=480,270
    im=Image.new('RGB',(W*C,H*((len(items)+C-1)//C)),'black'); d=ImageDraw.Draw(im)
    for k,it in enumerate(items):
        l,s,f=it.split(':')
        t=pg.evaluate("([l,s,f])=>{const a=SHOTS.filter(x=>x.line===l)[s];return a.a+(a.b-a.a)*f}",[int(l),int(s),float(f)])
        u=pg.evaluate("t=>{render(t);return cv.toDataURL('image/jpeg',.9)}",t)
        x,y=(k%C)*W,(k//C)*H
        tile=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))); tile.thumbnail((W,H)); im.paste(tile,(x,y))
        d.rectangle([x,y,x+50,y+14],fill='black'); d.text((x+3,y+2),f'{l}.{s}',fill='white'); d.rectangle([x,y,x+W-1,y+H-1],outline='white')
    im.save(sys.argv[1],quality=87)
