import cv2,sys,numpy as np
# zs.py g lo..: ek shot ke poore frame
import plan; from auto import smear
g=int(sys.argv[1]); ts=[float(x) for x in sys.argv[2].split(',')]; s,d=plan.build(g); o=[]
for t in ts: f=s(t,int(t*24)); f=smear(f,s.whip(t)) if hasattr(s,'whip') else f; o.append(cv2.resize(f,(960,540),interpolation=cv2.INTER_AREA))
cv2.imwrite(sys.argv[3],np.vstack(o) if len(o)<3 else np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o)//2*2,2)]))
