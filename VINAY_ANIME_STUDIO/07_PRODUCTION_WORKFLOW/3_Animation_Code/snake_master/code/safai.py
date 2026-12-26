"""takes away what is left of the white paper around the cut-out people: light pieces that touch the empty outside (real white clothes have a dark line around them)"""
import cv2,numpy as np,sys;from scipy import ndimage as nd
O='/home/user/sm/art/sprites_orig/';D='/home/user/sm/F/art/sprites/';o=[]
for n in sys.argv[1:]:
    i=cv2.imread(O+n+'.webp',-1);h,w=i.shape[:2];tot=0
    i=np.pad(i,((8,8),(8,8),(0,0)))
    for it in range(2):
        c=i[...,:3].astype(int);a=i[...,3];li=(c.min(2)>128)&(c.max(2)-c.min(2)<30)&(a>30);out=cv2.dilate((a<40).astype('u1'),np.ones((5,5)))>0;lb,k=nd.label(li);kill=np.zeros(a.shape,bool)
        if not k:break
        ar=np.bincount(lb.ravel(),minlength=k+1);tc=np.bincount(lb[out],minlength=k+1);er=np.bincount(lb[li&~(cv2.erode(li.astype('u1'),np.ones((3,3)))>0)],minlength=k+1)
        for j in range(1,k+1):
            if ar[j]<6:kill|=(lb==j) if tc[j] and ar[j]>2 and k<400 else False;continue
            if tc[j]>.10*er[j] and tc[j]>4 and ar[j]<.03*h*w:kill|=lb==j;tot+=ar[j]
        k2=cv2.dilate(kill.astype('u1'),np.ones((7,7)))>0;kill|=k2&(c.min(2)>88)&(c.max(2)-c.min(2)<34);al=a.astype(np.float32);al[kill]=0;sm=cv2.GaussianBlur(al,(0,0),1.);ne=cv2.dilate(kill.astype('u1'),np.ones((5,5)))>0;i[...,3]=np.where(ne,np.minimum(al,sm),al).astype('u1')
    # the soft edge itself: no light colour of the paper may shine through beside the black line
    a=i[...,3];c=i[...,:3];solid=np.where(a[...,None]>235,c,255).astype('u1');near=cv2.dilate((a<60).astype('u1'),np.ones((9,9)))>0;dk=cv2.erode(solid,np.ones((9,9)));lum=c.astype(int);lt=(lum.min(2)>70)&(lum.max(2)-lum.min(2)<46)
    e1=cv2.dilate((a<60).astype('u1'),np.ones((5,5)))>0;f1=(a>0)&(((a<250)&near)|(e1&lt));c[f1]=np.minimum(c[f1],np.minimum(dk[f1],60));i[...,:3]=c
    al=a.astype(np.float32);i[...,3]=np.where(al<40,0,al).astype('u1')
    i=i[8:-8,8:-8];cv2.imwrite(D+n+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,95]);print(n,tot,end='; ')
    f=lambda q:(lambda A:(q[...,:3]*A+np.array([70,30,10])*(1-A)).astype('u1'))(q[...,3:]/255.);z=560/h;b=cv2.imread(O+n+'.webp',-1)
    x=np.hstack([cv2.resize(f(q),(int(w*z),560),interpolation=cv2.INTER_AREA) for q in(b,i)]);x=cv2.resize(x,(470,560)) if x.shape[1]>470 else np.pad(x,((0,0),(0,470-x.shape[1]),(0,0)));o.append(x)
while len(o)%4:o.append(o[-1]*0)
cv2.imwrite('/tmp/w/y.jpg',np.vstack([np.hstack(o[j:j+4]) for j in range(0,len(o),4)]))
