import cv2,numpy as np
own=np.load('own.npy');F=np.load('L_face.npy');H=F[...,:3]
X0,Y0,X1,Y1=1480,280,2010,880;h,w=Y1-Y0,X1-X0
base=H[Y0:Y1,X0:X1].copy()
g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(0,0),2).astype(np.float32)
k=1.38
# canvas = A*(u,v)
a=1/k;tx=((100-59)/k+400-240)*4+672-X0;ty=((130-19)/k+5)*4-Y0
A=np.float32([[a,0,tx],[0,a,ty]]);inv=cv2.invertAffineTransform(A)
n4=cv2.imread('neutral.4x.png');fm=(own[Y0:Y1,X0:X1]==8).astype(np.uint8)
fm[:60]=0
cc,W=cv2.findTransformECC(g(n4),g(base),A,cv2.MOTION_AFFINE,(3,300,1e-7),cv2.erode(fm,np.ones((9,9),np.uint8))*255,5)
W=cv2.invertAffineTransform(W);print('ecc',cc,inv,W)
fmask=fm.copy()
warp=lambda n:cv2.warpAffine(cv2.imread(n+'.4x.png'),W,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
V={n:warp(n) for n in('neutral','eyes_half','eyes_closed','determined')}
np.savez('faces_raw.npz',base=base,own=own[Y0:Y1,X0:X1],**V)
cv2.imwrite('f.png',np.vstack([np.hstack([base,V['neutral'],cv2.addWeighted(base,.5,V['neutral'],.5,0)]),np.hstack([V['eyes_half'],V['eyes_closed'],V['determined']])]))
