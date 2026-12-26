"""takes the small star out of the corner of a painted place: the star is a see-through white, so the painting under it can be computed back; only that patch is enlarged again"""
import sys,glob,cv2,numpy as np,os
sys.path.insert(0,'/home/user/sm/kit/kaala-chashma-film/engine');import art
f32=np.float32;X0,X1,Y0,Y1=1192,1304,584,700
sp=cv2.imread(glob.glob('/home/user/sm/png/SP1_*.png')[0]).astype(f32)[Y0:Y1,X0:X1];A=sp.min(2);A=np.clip(A-np.median(A),0,None)/255;A[A<.012]=0
print('star peak',A.max())
def clean(im):
    c=im[Y0:Y1,X0:X1].astype(f32);best=None;m=cv2.dilate((A>.02).astype('u1'),np.ones((5,5)))>0
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            B=cv2.warpAffine(A,f32([[1,0,dx],[0,1,dy]]),(X1-X0,Y1-Y0))
            for k in np.arange(0,1.5,.04):
                a=(B*k)[...,None];u=((c-255*a)/(1-a)).astype(f32);e=float(np.abs(cv2.Laplacian(cv2.GaussianBlur(u.mean(2),(0,0),1.2),cv2.CV_32F))[m].mean())+float(np.clip(-u,0,None).mean())
                if best is None or e<best[0]:best=(e,k,dx,dy,u)
    o=im.copy();o[Y0:Y1,X0:X1]=np.clip(best[4],0,255);return o,best[:4]
T=[]
for n in sys.argv[1:]:
    im=cv2.imread(glob.glob(f'/home/user/sm/png/{n}_*.png')[0]);o,b=clean(im);print(n,b);cv2.imwrite(f'/tmp/w/cl_{n}.png',o);T.append(np.hstack([cv2.resize(q[Y0-20:Y1+20,X0-40:X1+40],None,fx=1.6,fy=1.6) for q in(im,o)]))
T+=[np.zeros_like(T[0])]*(-len(T)%4);cv2.imwrite('/tmp/w/st.jpg',np.vstack([np.hstack(T[i:i+4]) for i in range(0,len(T),4)]))
