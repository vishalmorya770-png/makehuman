"""poori film ke shot ek-ek karke. python3 ren.py <n> ; dobara chalane par bache hue shot hi banate hain"""
import os,sys,time,subprocess,glob
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('NT','1')
import cv2,numpy as np; cv2.setNumThreads(1)
from auto import *
import plan
OUT='/home/user/film/clips'; os.makedirs(OUT,exist_ok=True)
ORD=plan.ORD; T0=plan.T0; F0={g:round(T0[g]*24) for g in ORD}; END=round(plan.CU['T']*24)
def nf(g): i=ORD.index(g); return (F0[ORD[i+1]] if i+1<len(ORD) else END)-F0[g]
def enc(f): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-tune','animation','-crf','16','-g','48','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-video_track_timescale','24000',f],stdin=subprocess.PIPE)
def lk(g):
    try: os.close(os.open(f'{OUT}/{g}.lock',os.O_CREAT|os.O_EXCL)); return True
    except FileExistsError: return False
def one(g,s,d,t,k): f=s(min(t,d+1.2),k); return smear(f,s.whip(t)) if hasattr(s,'whip') else f
def run(g):
    out=f'{OUT}/{g}.mp4'
    if os.path.exists(out) or not lk(g): return
    t0=time.time()
    try:
        s,d=plan.build(g); n=nf(g); xf=plan.XF.get(g,0); i=ORD.index(g); pv=None
        if xf and i: pv=(plan.build(ORD[i-1]),nf(ORD[i-1]))
        p=enc(out+'.t.mp4'); tb=time.time()-t0; a=[]
        for k in range(n):
            t=k/24; f=one(g,s,d,t,k)
            if pv and t<xf: q=ease(t/xf); (ps,pd),pn=pv; h=one(ORD[i-1],ps,pd,(pn+k)/24,pn+k); f=(h.astype(f32)*(1-q)+f.astype(f32)*q).astype(np.uint8)
            if f.shape!=(1080,1920,3) or f.dtype!=np.uint8: f=np.clip(f,0,255).astype(np.uint8)
            p.stdin.write(f.tobytes())
            if k in(int(n*.15),int(n*.5),int(n*.85)): a.append(cv2.resize(f,(480,270),interpolation=cv2.INTER_AREA))
        p.stdin.close(); assert p.wait()==0; os.replace(out+'.t.mp4',out); cv2.imwrite(f'{OUT}/{g}.jpg',np.hstack(a),[1,85]); print(g,n,'bana',round(tb,1),'kul',round(time.time()-t0,1),time.strftime('%H:%M:%S'),flush=True)
    except Exception:
        import traceback; print(g,'FAIL',traceback.format_exc()[-900:],flush=True)
if __name__=='__main__':
    q=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else ORD
    for g in q: run(g)
