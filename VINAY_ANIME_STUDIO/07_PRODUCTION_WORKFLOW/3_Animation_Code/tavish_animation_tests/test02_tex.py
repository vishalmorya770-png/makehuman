import cv2,numpy as np
S=cv2.imread('bg4.png');S=cv2.resize(S,(2688,1512),interpolation=cv2.INTER_AREA);m=cv2.imread('m.png',0)
a=cv2.GaussianBlur(cv2.resize(m,(2688,1512),interpolation=cv2.INTER_CUBIC),(0,0),1.6).astype(np.float32)/255;a=np.clip((a-.5)*2.2+.42,0,1)
# town and sky behind the terrace: fill only a rim, the rest is never seen
sm=cv2.resize(S,(1344,756),interpolation=cv2.INTER_AREA);h=cv2.dilate((m>0).astype(np.uint8),np.ones((7,7),np.uint8))
L=np.zeros_like(h);L[132:272,112:228]=h[132:272,112:228];L=cv2.dilate(cv2.morphologyEx(L,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)),np.ones((9,9),np.uint8));h=np.maximum(h,L)
rim=(h>0)&((cv2.erode(h,np.ones((71,71),np.uint8),borderValue=1)==0)|(L>0));f=cv2.inpaint(sm,rim.astype(np.uint8),5,cv2.INPAINT_TELEA);f=cv2.GaussianBlur(f,(0,0),2)
w=cv2.GaussianBlur(cv2.resize(h.astype(np.float32),(2688,1512)),(0,0),2)[...,None];far=(S*(1-w)+cv2.resize(f,(2688,1512))*w)
# rebuild sky and wooded hill behind the lantern from clean parts of the same painting
fr=cv2.resize(far.astype(np.float32),(1344,756),interpolation=cv2.INTER_AREA);yy,xx=np.mgrid[0:756,0:1344].astype(np.float32)
hi=cv2.resize(far.astype(np.float32),(2688,1512));Y,X=np.mgrid[0:1512,0:2688].astype(np.float32)/2
def don(dx,dy):return cv2.remap(hi,(X+dx)*2,(Y+dy)*2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
nz=cv2.resize(np.random.default_rng(3).random((1,150)).astype(np.float32),(2688,1),interpolation=cv2.INTER_CUBIC)[0]
ridge=np.interp(X[0],[0,60,125,215,265,300],[208,214,226,248,272,292])+(nz-.5)*9
hm=np.clip((Y-ridge[None])/2.2+.5,0,1)[...,None];patch=don(200,0)*(1-hm)+don(105,52)*hm
bm=np.clip(1.9-np.hypot((X-165)/118,(Y-205)/105)*1.35,0,1);bm=(bm*bm*(3-2*bm))[...,None]
far=(hi*(1-bm)+patch*bm);fs=far.astype(np.float32);B,G,R=[fs[...,i] for i in range(3)];y=np.arange(1512)[:,None]
win=((R>200)&(G>130)&(R-B>85)&(y>640)&(y<1125)).astype(np.float32)*(cv2.resize(m,(2688,1512))<20)
np.savez('/tmp/bg/tex.npz',far=cv2.GaussianBlur(far,(0,0),2.0).astype(np.uint8),fg=np.dstack([S*a[...,None],a*255]).astype(np.uint8),win=(cv2.GaussianBlur(win,(0,0),2)*255).astype(np.uint8))
r=np.random.default_rng(5)
def fbm(h,w,sy,sx,o=5):
    z=np.zeros((h,w),np.float32);am=1
    for i in range(o):
        n=r.random((sy*2**i,sx*2**i)).astype(np.float32);n=np.pad(n,3,mode='wrap');q=cv2.resize(n,None,fx=w/(sx*2**i),fy=h/(sy*2**i),interpolation=cv2.INTER_CUBIC)
        oy,ox=int(3*h/(sy*2**i)),int(3*w/(sx*2**i));z+=am*q[oy:oy+h,ox:ox+w];am*=.52
    z-=np.percentile(z,20);return np.clip(z/np.percentile(z,98),0,1)
np.savez('/tmp/bg/mist.npz',a=fbm(512,1024,4,4),b=fbm(512,1024,3,3))
