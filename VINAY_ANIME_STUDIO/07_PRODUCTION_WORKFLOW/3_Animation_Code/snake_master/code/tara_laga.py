"""puts the star-free patch into the big place"""
import sys,glob,cv2,numpy as np,os
sys.path.insert(0,'/home/user/sm/kit/kaala-chashma-film/engine');import art
for n in sys.argv[1:]:
    p=f'/home/user/sm/F/art/places/{n}.webp'
    if not os.path.exists(p) or os.path.exists(f'/tmp/w/laga_{n}'):continue
    big=cv2.imread(p);c=cv2.imread(f'/tmp/w/cl_{n}.png');h,w=c.shape[:2];x0,x1,y0,y1=1180,1316,572,712;q=art.upscale(c[y0-8:y1+8,x0-8:x1+8]);q=q[32:-32,32:-32]
    kx,ky=big.shape[1]/w,big.shape[0]/h;X0,X1,Y0,Y1=[int(round(v)) for v in(x0*kx,x1*kx,y0*ky,y1*ky)];q=cv2.resize(q,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA);m=np.zeros(q.shape[:2],np.float32);m[16:-16,16:-16]=1;m=cv2.GaussianBlur(m,(0,0),6)[...,None]
    big[Y0:Y1,X0:X1]=(big[Y0:Y1,X0:X1]*(1-m)+q*m).astype('u1');cv2.imwrite(p,big,[cv2.IMWRITE_WEBP_QUALITY,93]);open(f'/tmp/w/laga_{n}','w');print(n,big.shape)
