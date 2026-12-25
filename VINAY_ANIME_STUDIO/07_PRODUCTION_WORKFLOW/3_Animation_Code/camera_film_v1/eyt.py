import cv2,numpy as np,sys
from auto import *
o=[]
for g in map(int,sys.argv[1].split(',')):
    p=Pic(g)
    if not p.faces: continue
    F=max(p.faces,key=lambda f:f.sz)
    row=[]
    for e in F.eyes:
        if e is None: continue
        for m in (None,(-.35*.5,.3*.5),(.35*.5,-.3*.5)):
            t=p.im.copy(); 
            if m: iris(t,e,m[0]*e['w']*2,m[1]*e['h']*2)
            elif isinstance(e['dt'],tuple):
                for z,cl in((e['dt'][3],(0,255,0)),(e['dt'][1],(0,0,255))): c,_=cv2.findContours(z.astype(np.uint8),0,2); cv2.drawContours(t,c,-1,cl,1,offset=(e['dx0'],e['dy0']))
            w=e['w']; x0=int(max(0,e['c'][0]-w*.7)); y0=int(max(0,e['c'][1]-w*.5)); row.append(cv2.resize(t[y0:y0+int(w),x0:x0+int(w*1.4)],(320,230)))
    while len(row)<6: row.append(np.zeros((230,320,3),np.uint8))
    r=np.hstack(row[:6]); cv2.putText(r,str(g),(5,22),0,.7,(0,0,255),2); o.append(r)
cv2.imwrite('b.jpg',np.vstack(o))
