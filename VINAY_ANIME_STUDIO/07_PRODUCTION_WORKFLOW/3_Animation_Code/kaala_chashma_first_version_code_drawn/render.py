import sys,base64,pathlib,subprocess,time,numpy as np
from playwright.sync_api import sync_playwright
from common import AUDIO, FPS, HERE, CFG, duration
def mouth():
    duration()   # stops with a clear message if the voice file is missing
    a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',AUDIO,'-ac','1','-ar','30000','-f','f32le','-']),np.float32)
    n=30000//FPS; m=len(a)//n
    rms=np.sqrt(np.mean(a[:m*n].reshape(m,n)**2,axis=1)+1e-12)
    return [round(float(x),3) for x in np.clip(rms/np.percentile(rms,92),0,1)]
def page(p,errs):
    b=p.chromium.launch(executable_path=__import__('os').environ.get('CHROME_PATH') or None,args=['--allow-file-access-from-files']); pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto((HERE/'page.html').as_uri())
    pg.evaluate("async()=>{await document.fonts.load('800 70px Mukta','क ONE ₹');await document.fonts.ready}")
    pg.evaluate("m=>{MOUTH=m}",mouth())
    if errs: raise SystemExit(errs)
    return b,pg
def grab(pg,i): return base64.b64decode(pg.evaluate("i=>frameJPEG(i)",i).split(',')[1])
def main():
    errs=[]
    with sync_playwright() as p:
        b,pg=page(p,errs)
        if sys.argv[1]=='check':   # one mid-frame + one late frame of every shot, report errors with shot line
            shots=pg.evaluate("SHOTS.map(s=>[s.a,s.b,s.line])")
            import os
            fr=float(os.environ.get('FR','.66')); out=HERE/os.environ.get('CHK','chk'); out.mkdir(exist_ok=True); bad=[]
            sel=set(int(x) for x in sys.argv[2:])
            for k,(a,e,ln) in enumerate(shots):
                if sel and ln not in sel: continue
                try:
                    pg.evaluate("t=>render(t)",a+.05)
                    (out/f'{k:03d}.jpg').write_bytes(grab(pg,round((a+(e-a)*fr)*FPS)))
                except Exception as ex: bad.append((k,ln,str(ex).split('\n')[0]))
            print('shots',len(shots),'bad',len(bad))
            for x in bad[:25]: print(x)
            ds=[e-a for a,e,l in shots]; print('mean shot %.2f min %.2f max %.2f'%(sum(ds)/len(ds),min(ds),max(ds)))
        else:
            f0,f1,dst=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; t0=time.time()
            ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf',str(CFG['crf']),'-g','120','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',dst+'.tmp.mp4'],stdin=subprocess.PIPE)
            for i in range(f0,f1): ff.stdin.write(grab(pg,i))
            ff.stdin.close()
            if ff.wait()==0: pathlib.Path(dst+'.tmp.mp4').rename(dst)
            print(dst,f1-f0,'frames',round(time.time()-t0),'s',flush=True)
        b.close()
main()
