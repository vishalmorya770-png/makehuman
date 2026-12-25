import sys;from multiprocessing import Pool
from eng import *
import eng as E_,kahani
def safe(f):
    try:return frame(f)
    except Exception as e:
        import traceback;print('FRAME',f,f/FPS,repr(e),traceback.format_exc()[-500:],flush=True);return np.zeros((H,W,3),np.uint8)
m,o=sys.argv[1:3]
if m=='stills' or m=='sheet':
    n=3
    if m=='sheet':
        a,b=int(sys.argv[3]),int(sys.argv[4]);fr=[float(x) for x in sys.argv[5:]] or [.25,.8];fs=[];lb=[];n=4
        for i in range(a,min(b,len(E_.SHOTS))):
            q=E_.SHOTS[i]
            for x in fr:fs.append(int((q[0]+(q[1]-q[0])*x)*FPS));lb.append(f'{i} {fs[-1]/FPS:.2f}')
    else:lb=sys.argv[3:];fs=[int(float(x)*FPS+.01) for x in lb]
    w=1920//n
    with Pool(4) as p:ims=[cv2.resize(i,(w,w*9//16),interpolation=cv2.INTER_AREA) for i in p.imap(safe,fs)]
    for i,x in zip(ims,lb):cv2.putText(i,x,(6,20),0,.55,(0,255,255),2)
    while len(ims)%n:ims.append(ims[-1]*0)
    cv2.imwrite(o,np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]),[1,86])
else:
    f0,f1=int(sys.argv[3]),min(N,int(sys.argv[4]))
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','2','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',o],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for i in p.imap(safe,range(f0,f1),chunksize=2):ff.stdin.write(i.tobytes())
    ff.stdin.close();print(o,'ffmpeg',ff.wait(),flush=True)
