"""python3 jaanch.py OUT bhaag a b [fracs]: shot ki jhalak"""
import sys,importlib;from multiprocessing import Pool
import eng as E_;from eng import *
E_.MOUTH
M=importlib.import_module(sys.argv[2]);S1=getattr(M,sys.argv[2].replace('bhaag','S'));S1.sort(key=lambda q:q[0]);o=sys.argv[1];SEL=[int(x) for x in sys.argv[3].split(',')] if ',' in sys.argv[3] else list(range(int(sys.argv[3]),min(int(sys.argv[4]),len(S1))));fr=[float(x) for x in sys.argv[5:]] or [.25,.8]
def one(q):
    i,x=q;t0=S1[i][0];t1=S1[i+1][0] if i+1<len(S1) else t0+3;t=(t1-t0)*x
    try:im=np.clip(S1[i][1](t,x,t0+t),0,255).astype(np.uint8)
    except Exception as e:
        import traceback;print(i,t0,repr(e),traceback.format_exc()[-700:],flush=True);im=np.zeros((H,W,3),np.uint8)
    im=cv2.resize(im,(384,216),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{i} {t0:.1f}+{t:.2f}/{t1-t0:.2f}',(5,15),0,.42,(0,255,255),2);return im
if __name__=='__main__':
    J=[(i,x) for i in SEL for x in fr]
    with Pool(4) as p:L=p.map(one,J,chunksize=1)
    while len(L)%5:L.append(L[0]*0)
    cv2.imwrite(o,np.vstack([np.hstack(L[i:i+5]) for i in range(0,len(L),5)]),[1,88])
