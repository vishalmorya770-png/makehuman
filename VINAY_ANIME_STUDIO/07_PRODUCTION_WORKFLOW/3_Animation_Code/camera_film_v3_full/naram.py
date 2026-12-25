"""kaanch aur parchhai: adha-paardarshi kinaare"""
import cv2,numpy as np
f32=np.float32
def sv(n,rgb,a):a=np.clip(a,0,1);q=np.dstack([np.clip(rgb,0,255)*a[...,None],a*255]);cv2.imwrite(f'sp/{n}.png',q.astype(np.uint8));print(n,a.shape,flush=True)
im=cv2.imread('u/S8.png').astype(f32);bg=f32([223,221,216])
for n,(x,y,w,h,K_) in dict(gilas=(664,329,643,974,5),toota=(1960,465,1456,845,9)).items():
    q=im[y-12:y+h+12,x-12:x+w+12];d=np.abs(cv2.GaussianBlur(q,(0,0),1.)-bg).max(2);m=(d>7).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((K_,K_)));k,L,S,_=cv2.connectedComponentsWithStats(1-m);out=np.isin(L,[i for i in range(1,k) if S[i,0]==0 or S[i,1]==0 or S[i,0]+S[i,2]==m.shape[1] or S[i,1]+S[i,3]==m.shape[0]]);k,L2,S2,_=cv2.connectedComponentsWithStats((~out).astype(np.uint8));keep=np.isin(L2,[i for i in range(1,k) if S2[i,4]>1500])
    ins=cv2.GaussianBlur(cv2.erode(keep.astype(np.uint8)*255,np.ones((5,5))),(0,0),1.5)/255.;lum=q.mean(2);dark=np.clip((205-lum)/120,0,1);lite=np.clip((lum-226)/20,0,1);blue=np.clip((q[...,0]-q[...,2]-12)/40,0,1);a=ins*np.clip(.26+.74*dark+.6*lite+.42*blue,0,1);sv(n,q,a)
im=cv2.imread('u/S10.png').astype(f32);H=im.shape[0];lum=im.mean(2);bgl=float(np.median(lum[:40]));d=np.clip((bgl-6-lum)/(bgl-70),0,1);m=(d>.12).astype(np.uint8);m=cv2.dilate(m,np.ones((9,9)));k,L,S,_=cv2.connectedComponentsWithStats(m);B=sorted([tuple(int(v) for v in S[i]) for i in range(1,k) if S[i,4]>300000]);print(B)
for n,(x,y,w,h,_) in zip(('chhaya','chhayaP','chhayaH'),B):
    a=d[y:y+h,x:x+w].copy();c=im[y:y+h,x:x+w];core=lum[y:y+h,x:x+w]<95;core=cv2.morphologyEx(core.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((23,23)));k,L,S,_=cv2.connectedComponentsWithStats(core);core=(L==1+np.argmax(S[1:,4]));cc=cv2.GaussianBlur(core.astype(f32),(0,0),2.);a=np.maximum(a**.9*.85,cc);o=np.isin(cv2.connectedComponentsWithStats((a>.08).astype(np.uint8))[1],[1+np.argmax(cv2.connectedComponentsWithStats((a>.08).astype(np.uint8))[2][1:,4])]);a=a*cv2.GaussianBlur(o.astype(f32),(0,0),3)
    g=np.clip(c.mean(2,keepdims=True)*.55-4,0,60)*np.where(core,1,0)[...,None];sv(n,g*f32([1.05,.95,.95]),a)
