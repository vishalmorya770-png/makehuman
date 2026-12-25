import cv2,numpy as np,sys
def crop(n,x0,y0,s,px=480):
    q=cv2.imread(f'sp/{n}.png',-1).astype(np.float32);h,w=q.shape[:2];P=np.zeros((s,s,4),np.float32);a,b=max(0,x0),max(0,y0);c=q[b:min(h,y0+s),a:min(w,x0+s)];P[b-y0:b-y0+c.shape[0],a-x0:a-x0+c.shape[1]]=c
    i=P[...,:3]+150*(1-P[...,3:]/255);i=cv2.resize(i,(px,px),interpolation=cv2.INTER_AREA).astype(np.uint8);z=px/s
    for g in range(0,6000,100):
        for ax in(0,1):
            o=x0 if ax==0 else y0;p=int((g-o)*z)
            if 0<=p<px:
                L=14 if g%500 else 30
                if ax==0:cv2.line(i,(p,0),(p,L),(0,0,255),1);cv2.putText(i,str(g//100),(p+1,12),0,.32,(255,0,0),1)
                else:cv2.line(i,(0,p),(L,p),(0,0,255),1);cv2.putText(i,str(g//100),(1,p-1),0,.32,(255,0,0),1)
    ov=i.copy()
    for g in range(0,6000,100):
        p=int((g-x0)*z);r=int((g-y0)*z)
        if 0<=p<px:cv2.line(ov,(p,0),(p,px),(0,0,255),1)
        if 0<=r<px:cv2.line(ov,(0,r),(px,r),(0,0,255),1)
    i=cv2.addWeighted(i,.72,ov,.28,0);cv2.putText(i,n,(20,px-8),0,.55,(0,255,255),2);return i
A=[a.split(',') for a in sys.argv[2:]];ims=[crop(a[0],int(a[1]),int(a[2]),int(a[3])) for a in A]
while len(ims)%4:ims.append(ims[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]),[1,90])
