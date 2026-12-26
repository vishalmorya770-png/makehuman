"""third cleaning: white paper still seen in small closed gaps (between fingers, inside coils, between arm and shirt).
places are named one by one, x and y as parts of width and height; saved with PIL exact so the empty part stays black"""
import json,sys,cv2,numpy as np;from PIL import Image;from scipy import ndimage as nd
D='/home/user/sm/F/art/sprites/'
# name: indexes in the candidate list are turned into places by the caller; r = how near a patch must be
H=json.load(open('/home/user/sm/F/art/safai3.json'))
for n,L in H.items():
    a=np.array(Image.open(D+n+'.webp').convert('RGBA'));h,w=a.shape[:2];c=a[...,:3].astype(int);al=a[...,3];S=max(h,w)
    li=(c.min(2)>150)&(c.max(2)-c.min(2)<26)&(al>100);lb,k=nd.label(li);kill=np.zeros((h,w),bool);m=0
    for x,y in L:
        cx,cy=int(x*w),int(y*h);r=max(3,int(S*.006));q=lb[max(0,cy-r):cy+r+1,max(0,cx-r):cx+r+1];j=np.bincount(q[q>0].ravel()) if (q>0).any() else None
        if j is None: print('  nothing at',n,x,y);continue
        j=j.argmax();z=lb==j;kill|=z;m+=1
        if z.sum()>S*S*.012: print('  BIG',n,x,y,int(z.sum()))
    # the soft grey edge between the paper and the ink line goes too
    near=cv2.dilate(kill.astype('u1'),np.ones((9,9)))>0;soft=near&(c.min(2)>70)&(c.max(2)-c.min(2)<40);kill|=soft
    f=al.astype(np.float32);f[kill]=0;sm=cv2.GaussianBlur(f,(0,0),1.);ne=cv2.dilate(kill.astype('u1'),np.ones((5,5)))>0;na=np.where(ne,np.minimum(f,sm),f)
    e=ne&(na>0)&(c.min(2)>60)&(c.max(2)-c.min(2)<46);rgb=a[...,:3].astype(np.float32);rgb[e]=np.minimum(rgb[e],36)
    rgb=np.minimum(rgb,na[...,None]);rgb[na<1]=0
    Image.fromarray(np.dstack([rgb,na]).clip(0,255).astype('u1'),'RGBA').save(D+n+'.webp',quality=95,method=4,exact=True);print(n,m)
