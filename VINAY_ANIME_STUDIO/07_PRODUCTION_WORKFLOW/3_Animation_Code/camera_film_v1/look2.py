import sys,cv2,time,numpy as np,importlib
cv2.setNumThreads(2)
from auto import *
import plan
"""python3 look2.py 12,14 0.1,0.5,0.9 -> har shot ke frame (hisse mein samay)"""
gs=[int(x) for x in sys.argv[1].split(',')]; us=[float(x) for x in (sys.argv[2] if len(sys.argv)>2 else '.05,.5,.97').split(',')]; R=[]
for g in gs:
    t0=time.time(); o=[]
    try: s,d=plan.build(g)
    except Exception:
        import traceback; print(g,'FAIL',traceback.format_exc()[-700:],flush=True); continue
    t1=time.time()
    for u in us:
        t=u*d; f=s(t,int(t*24)); f=smear(f,s.whip(t)) if hasattr(s,'whip') else f; o.append(cv2.resize(f,(640,360),interpolation=cv2.INTER_AREA))
    cv2.putText(o[0],str(g),(6,30),0,1,(0,255,255),2); print(g,round(d,1),'bana',round(t1-t0,1),'frame',round((time.time()-t1)/len(us),2),flush=True); R.append(np.hstack(o))
if R: cv2.imwrite(sys.argv[3] if len(sys.argv)>3 else 'a.jpg',np.vstack(R))
