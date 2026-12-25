import cv2,numpy as np,os,sys
sys.path.insert(0,'/home/user/film'); from auto import *; import prep
a=Pic(78); a.src=78; b=Pic(73); b.src=73
q=cv2.resize(np.load('c/78_m.npz')['p'].astype(f32)/255,(W,H)); X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H)
h=((q>.1)&(X<.535)&~((X>.50)&(Y>.55))).astype(np.uint8); h=cv2.dilate(h,np.ones((31,31),np.uint8)); h[int(.75*H):int(.99*H),int(.50*W):int(.60*W)]=1; h[int(.70*H):int(.82*H),int(.50*W):int(.545*W)]=1; h[int(.37*H):int(.66*H),int(.43*W):int(.538*W)]=1
fr=((q>.5)&(X>.51)&(Y<.77)).astype(np.uint8); 
bg=prep.lama(a.im,h.astype(f32))
m=fgmask(b,'S'); cam=M.sam(b,'cam75',[(.415,.36),(.44,.33),(.435,.40)],[(.5,.3),(.40,.30),(.36,.35)],(.38,.28,.48,.45)); m=np.clip(np.maximum(m,cam),0,1); m=cv2.GaussianBlur(m,(0,0),1.)
k=1.22; tx=.215*W-.30*W*k; ty=.10*H-.13*H*k; A=f32([[k,0,tx],[0,k,ty]]); f=cv2.warpAffine(b.im,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); mm=cv2.warpAffine(m,A,(W,H))
o=bg*(1-mm[...,None])+f*mm[...,None]; cv2.imwrite('u/1075.jpg',np.clip(o,0,255).astype(np.uint8),[1,96]); cv2.imwrite('log/m1075.png',(mm*255).astype(np.uint8)); cv2.imwrite('a.jpg',cv2.resize(o.astype(np.uint8),(1280,720)))
