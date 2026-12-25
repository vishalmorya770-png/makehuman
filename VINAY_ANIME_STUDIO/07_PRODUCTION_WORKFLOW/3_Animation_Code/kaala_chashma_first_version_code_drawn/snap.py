import sys,pathlib,base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
# snap.py out.jpg cols js...
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME_PATH') or None,args=['--allow-file-access-from-files']);pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(pathlib.Path('testpage.html').resolve().as_uri());pg.evaluate("async()=>{await document.fonts.load('800 70px Mukta','क ONE ₹');await document.fonts.ready}")
    if errs: raise SystemExit(errs)
    C=int(sys.argv[2]);js=sys.argv[3:];W,H=640,360;im=Image.new('RGB',(W*C,H*((len(js)+C-1)//C)))
    for k,j in enumerate(js):
        try:u=pg.evaluate("j=>{flat();ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';ctx.fillStyle='#888';ctx.fillRect(0,0,W,H);const t=3.3,lt=.8,u=.5,d=2;eval(j);return cv.toDataURL('image/jpeg',.9)}",j)
        except Exception as e: print(j[:60],str(e)[:300]);continue
        x=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1])));x.thumbnail((W,H));im.paste(x,((k%C)*W,(k//C)*H))
    im.save(sys.argv[1],quality=88)
