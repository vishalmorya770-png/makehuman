import cv2,numpy as np,eng,prep,os
from eng import ss,W,H
f32=np.float32
def clean(m,k=0):
    """sabse bada hissa, chhed band"""
    b=(m>.5).astype(np.uint8); n,L,st,_=cv2.connectedComponentsWithStats(b); 
    if n>1:
        keep=np.isin(L,[i for i in range(1,n) if st[i,4]>st[1:,4].max()*.12]).astype(np.uint8); m=m*cv2.dilate(keep,np.ones((5,5),np.uint8))
    c,_=cv2.findContours(255-(m>.5).astype(np.uint8)*255,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    for q in c:
        if cv2.contourArea(q)<4000 and cv2.contourArea(q)>0:
            x,y,w,h=cv2.boundingRect(q)
            if x>2 and y>2 and x+w<W-2 and y+h<H-2: t=np.zeros((H,W),np.uint8); cv2.drawContours(t,[q],-1,1,-1); m=np.maximum(m,t.astype(f32))
    return m
def person(p,dthr=None,soft=.05,join=False):
    def f():
        P=prep.person(p.im); D=None if dthr is None else ss(dthr-soft,dthr+soft,p.d)
        m=P if D is None else (np.maximum(P,D) if join else (D if P.mean()>.75 else P*D)); return clean(m)
    return p.part('fg',f)
def snap(p,m,r=8):
    """mask ka kinara tasveer ki kaali lakeer se milana (guided filter)"""
    g=cv2.cvtColor(p.im,cv2.COLOR_BGR2GRAY).astype(f32)/255; k=(2*r+1,)*2; mI=cv2.blur(g,k); mp=cv2.blur(m,k); c=cv2.blur(g*m,k)-mI*mp; v=cv2.blur(g*g,k)-mI*mI; a=c/(v+8e-4); b=mp-a*mI; return np.clip(cv2.blur(a,k)*g+cv2.blur(b,k),0,1)
def sam(p,name,pos,neg=(),box=None,which=None): return p.part(name,lambda:clean(p.sam()(pos,neg,box,which)[0]))
def dcut(p,name,box,thr=.07,q=18,grow=0):
    """zameen/mez se uthi cheez: har row mein zameen ki gehraai se kitna paas"""
    def f():
        x0,y0,x1,y1=[int(v) for v in(box[0]*W,box[1]*H,box[2]*W,box[3]*H)]; d=cv2.GaussianBlur(p.d,(0,0),1.5); g=np.percentile(d,q,axis=1).astype(f32); g=cv2.GaussianBlur(g[:,None],(1,81),0)[:,0]; m=ss(thr-.025,thr+.025,d-g[:,None]); o=np.zeros((H,W),f32); o[y0:y1,x0:x1]=m[y0:y1,x0:x1]; o=clean(o); o=cv2.morphologyEx(o,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); return np.clip((snap(p,o,6)-.5)*3+.5,0,1)
    return p.part(name,f)
def uni(p,name,*ms):
    def f(): m=np.max([a(p) if callable(a) else a for a in ms],0); return clean(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((17,17),np.uint8)))
    return p.part(name,f)
def poly(p,name,pts,soft=1.):
    def f(): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([[x*W,y*H] for x,y in pts])],255,cv2.LINE_AA); return cv2.GaussianBlur(m.astype(f32)/255,(0,0),soft)
    return p.part(name,f)
