"""python3 patti.py OUT n i,j,k : har shot ki n jhalak ek line mein (poori film ke kram se)"""
import sys;from multiprocessing import Pool
from eng import *
import eng as E_,kahani
S_=kahani.SHOTS;o=sys.argv[1];n=int(sys.argv[2]);I=[]
for x in sys.argv[3].split(','):
    if ':' in x:a,b=x.split(':');I+=range(int(a),int(b))
    elif '.' in x:I.append(int(np.searchsorted(E_.STA,float(x)+.02,side='right'))-1)
    else:I.append(int(x))
def one(q):
    i,k=q;a,b=S_[i][:2];t=a+(b-a)*(k+.5)/n;im=cv2.resize(frame(int(t*FPS)),(384,216),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{i} {t:.2f}',(5,15),0,.45,(0,255,255),2);return im
if __name__=='__main__':
    with Pool(4) as p:L=p.map(one,[(i,k) for i in I for k in range(n)],chunksize=1)
    cv2.imwrite(o,np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]),[1,86])
