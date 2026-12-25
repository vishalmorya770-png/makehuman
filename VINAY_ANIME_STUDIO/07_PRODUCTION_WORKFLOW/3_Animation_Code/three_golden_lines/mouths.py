"""Places the approved mouth shapes on Tavish's close-up face texture. Writes mouths.npz."""
import cv2,numpy as np,os
P='/mnt/project-files/character01-tavish/animation_test01/source/';S=os.path.dirname(os.path.abspath(__file__))+'/'
T=np.load(P+'facetex.npy',mmap_mode='r');base=np.array(T[0]);h,w=base.shape[:2]
g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(0,0),2).astype(np.float32)
n4=cv2.imread(P+'neutral.4x.png');k=1.38;a=1/k
# where the enlarged portrait crop sits on the master face, refined by image alignment
A=np.float32([[a,0,((100-59)/k+400-240)*4+672-1480],[0,a,((130-19)/k+5)*4-280]])
m=np.zeros((h,w),np.uint8);m[330:540,170:360]=255
cc,A=cv2.findTransformECC(g(n4),g(base),A,cv2.MOTION_AFFINE,(3,300,1e-7),m,5);print('alignment',round(cc,4))
W=cv2.invertAffineTransform(A)
warp=lambda im:cv2.warpAffine(im,W,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
q=[(172,254),(248,254),(246,268),(228,287),(222,291),(198,291),(192,287),(174,268)]
mk=np.zeros(n4.shape[:2],np.uint8);cv2.fillPoly(mk,[(np.float32(q)-[100,130]).__mul__(4).astype(np.int32)],255)
mask=cv2.GaussianBlur(warp(mk),(0,0),5)/255
n=warp(n4);r=np.s_[350:420,110:200];out={}
for s in('aa','ee','oh','oo'):
    v=warp(cv2.imread(S+f'mouth_{s}.4x.png'));out[s]=np.clip(v+base[r].mean((0,1))-n[r].mean((0,1)),0,255).astype(np.uint8)
np.savez_compressed(S+'mouths.npz',mask=(mask*255).astype(np.uint8),**out)
