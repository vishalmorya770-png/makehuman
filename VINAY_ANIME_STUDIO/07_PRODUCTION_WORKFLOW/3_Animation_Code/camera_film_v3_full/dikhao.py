"""sprites ki sheet: python3 dikhao.py out.jpg naam.."""
import cv2,numpy as np,glob,os,sys
F=[f'sp/{n}.png' for n in sys.argv[2:]] or sorted(glob.glob('sp/*.png'));T=[]
for f in F:
    q=cv2.imread(f,-1).astype(np.float32);h,w=q.shape[:2];z=min(230/w,230/h);q=cv2.resize(q,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);c=np.full((260,240,3),150,np.float32);y,x=230-q.shape[0],(240-q.shape[1])//2;a=q[...,3:]/255;r=c[y:y+q.shape[0],x:x+q.shape[1]];r[:]=r*(1-a)+q[...,:3];c=np.ascontiguousarray(c.astype(np.uint8));cv2.putText(c,os.path.basename(f)[:-4]+f' {w}x{h}',(3,252),0,.45,(0,0,0),1);T.append(c)
while len(T)%8:T.append(np.full((260,240,3),150,np.uint8))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[i:i+8]) for i in range(0,len(T),8)]))
