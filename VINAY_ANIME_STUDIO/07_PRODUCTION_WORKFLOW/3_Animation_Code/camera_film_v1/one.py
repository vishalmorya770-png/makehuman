import sys,cv2,numpy as np
from auto import *
import plan
# one.py g t0,t1.. x0,y0,x1,y1 out
g=int(sys.argv[1]); s,d=plan.build(g); o=[]; b=[float(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else [0,0,1,1]
for t in sys.argv[2].split(','):
    t=float(t); f=s(t,int(t*24)); f=f[int(b[1]*H):int(b[3]*H),int(b[0]*W):int(b[2]*W)]; o.append(cv2.resize(f,(800,int(800*f.shape[0]/f.shape[1]))))
cv2.imwrite(sys.argv[4] if len(sys.argv)>4 else 'a.jpg',np.vstack(o))
