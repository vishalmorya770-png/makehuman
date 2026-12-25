import sys,cv2,time,numpy as np,s1
from eng import *
n=int(sys.argv[1]); ts=[float(x) for x in sys.argv[2].split(',')]; fn,d=s1.SH[n-1]; t0=time.time(); s=fn(d); t1=time.time(); o=[]
for t in ts:
    f=s(t,int(t*24)); 
    if hasattr(s,'whip'): f=smear(f,s.whip(t))
    o.append(f)
print(n,'banane mein',round(t1-t0,1),'frame',round((time.time()-t1)/len(ts),2)); k=2 if len(o)>1 else 1
o=[cv2.resize(f,(960,540),interpolation=cv2.INTER_AREA) for f in o]; o+=[np.zeros_like(o[0])]*(len(o)%2); cv2.imwrite(f'l{n}.jpg',np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]))
