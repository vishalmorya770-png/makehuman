"""THE SNAKE MASTER: everything that crawls, rises and bows. Used by shots.py of this film only (the locked kit is not changed).
A surface says where a point of the floor / wall / escalator is in the painted place; a Crowd is many snakes that crawl on it.
Every part of a body follows the path of its own head, as real snakes do."""
from recipes import *
import copy,core as _core
def _clean(q):
    """where a cut-out picture is see-through there must be no colour left (else white dots and lines stand beside the black outline)"""
    if q is not None and q.ndim==3 and q.shape[2]==4:q=q.copy();q[...,:3]=np.minimum(q[...,:3],q[...,3:]);
    return q
if not hasattr(_core,'_read0'):_core._read0=_core._read
_core._read=_read=lambda *a,**k:_clean(_core._read0(*a,**k))
S.clear()
def near(view,a,b):
    """how much bigger a thing is drawn at this place because the camera has come nearer (kamra.py)"""
    f=getattr(view,'s',None);return f(a,b) if f else 1.
for _k in list(LIT):LIT[_k]=(LIT[_k][0],LIT[_k][1],min(LIT[_k][2],.14),LIT[_k][3])   # no light line beside the black outline, in no place
# ---------- textures: the painted straight snakes ----------
KIND=dict(kala=(80,.21),ajgar=(108,.10),sona=(91,.09),hara=(85,.09))   # half width of the body in the picture, part of the picture that is head and hood
def _tint(q,mul,sat=1.):
    a=q[...,3:].astype(f32)/255;c=q[...,:3].astype(f32);g=c.mean(2,keepdims=True);c=np.clip((g+(c-g)*sat)*f32(mul),0,255*a);return np.dstack([c,q[...,3]]).astype(np.uint8)
LOOKS=dict(kala=('kala',(1.06,1.02,1.),1.),ajgar=('ajgar',(1,1,1),1.),sona=('sona',(1,1,1),1.),hara=('hara',(1.05,1.25,1.05),1.1),bhura=('sona',(.72,.62,.72),.8),laal=('sona',(.62,.50,.66),.85),slaeti=('hara',(1.42,1.40,1.50),.0),jaitun=('ajgar',(.72,1.0,.86),.7))
MEAN=dict(kala=(58,54,52),ajgar=(66,104,142),sona=(62,120,172),hara=(62,96,58),bhura=(50,78,118),laal=(42,62,112),slaeti=(112,112,108),jaitun=(56,112,112))   # colours of the far away ones
def _strip(n):
    b,m,sa=LOOKS[n];q=_read(FILM/'art/saanp'/(b+'.webp'))
    if b=='kala':   # while it crawls the hood is folded
        A=q[...,3]>90;hw=cv2.GaussianBlur(f32(A.sum(0)/2)[None],(0,0),12)[0];x=np.arange(q.shape[1]);k=np.where((x>.80*len(x))&(hw>76),hw/76,1).astype(f32);k=cv2.GaussianBlur(k[None],(0,0),16)[0];yy=np.arange(q.shape[0],dtype=f32)[:,None]-q.shape[0]/2;q=cv2.remap(q,np.repeat(f32(x)[None],q.shape[0],0),(yy*k[None]+q.shape[0]/2).astype(f32),cv2.INTER_LINEAR)
    return pyr(_tint(q,m,sa) if n!=b or m!=(1,1,1) else q,5)
STRIP=Lazy(_strip,9)
MIX=('kala','ajgar','sona','bhura','kala','slaeti','hara','sona','jaitun','laal')
# ---------- surfaces ----------
class Surf:
    """p(X,Z) -> parts of the place a,b and k = how wide one unit is (parts of the place width)"""
    def __init__(s,H_,size=1.):s.H=np.asarray(H_,float);s.size=size
    def p(s,X,Z):
        X,Z=np.asarray(X,float),np.asarray(Z,float);h=s.H;w=h[2,0]*X+h[2,1]*Z+h[2,2];a=(h[0,0]*X+h[0,1]*Z+h[0,2])/w;b=(h[1,0]*X+h[1,1]*Z+h[1,2])/w;k=np.hypot((h[0,0]-a*h[2,0])/w,(h[1,0]-b*h[2,0])/w*9/16);k=np.where(w<=1e-3,99,k);return a,b,k*s.size
def onfloor(sf,ab):
    """parts of the picture -> X,Z on the surface"""
    q=np.c_[np.asarray(ab,float),np.ones(len(ab))]@np.linalg.inv(sf.H).T;return q[:,:2]/q[:,2:]
def floor(yh,x0=.5,f=.9):
    """a flat floor with the horizon at yh; X to the right, Z away from the camera (Z=f is the bottom edge)"""
    return Surf([[f,x0,0],[0,yh,f*(1-yh)],[0,1,0]])
def quad(bl,br,tr,tl,w=1.,l=1.,size=1.):
    """a plane given by its four corners in the picture: X 0..w from left to right, Z 0..l from the bottom to the top"""
    M=cv2.getPerspectiveTransform(f32([[0,0],[w,0],[w,l],[0,l]]),f32([bl,br,tr,tl]));return Surf(M,size)
def flat(k=1.,x0=0.,y0=0.):
    """seen straight from above, or a wall seen straight: X,Z are parts of the picture width"""
    return Surf([[k,0,x0],[0,k*16/9,y0],[0,0,1]])
def sulajh(P,hw):
    """a snake that points at the camera is seen very short: its bends would fold into each other. They are flattened there, long bends stay as they are"""
    d=np.hypot(*np.diff(P,axis=0).T);s_=np.r_[0,np.cumsum(d)];L=float(s_[-1])
    if L<4:return P,hw
    n=max(48,min(240,int(L/2)));q=np.linspace(0,L,n);C=np.stack([np.interp(q,s_,P[:,0]),np.interp(q,s_,P[:,1])],1);R=np.interp(q,s_,hw);g=1.25*float(hw.max())/(L/(n-1));e=min(n-1,int(3*g)+1)
    if e<2:return C,R
    Q=np.concatenate([2*C[0]-C[1:e+1][::-1],C,2*C[-1]-C[n-e-1:n-1][::-1]]);k=np.arange(-e,e+1);w=np.exp(-.5*(k/g)**2);w/=w.sum();return np.stack([np.convolve(Q[:,c],w,'valid') for c in(0,1)],1),R
# ---------- one snake, close enough to see its scales ----------
def body(im,P,hw,look,lit=(1,1,1),sh_=.42,a=1.,gloss=.30,fs=1.,up=(-.35,-.94)):
    """fs: how much the head is seen shortened. P: middle line in screen points from the head to the tail, hw: half width of the body there"""
    kb,hd=KIND[LOOKS[look][0]];m=float(hw.max())*1.5+3;x0,y0=P.min(0)-m;x1,y1=P.max(0)+m*1.3;x0,y0,x1,y1=int(max(0,x0)),int(max(0,y0)),int(min(W,x1)),int(min(H,y1))
    if x1-x0<3 or y1-y0<3:return im
    d=np.hypot(*np.diff(P,axis=0).T);s_=np.r_[0,np.cumsum(d)];n=int(s_[-1]/.7)+2;q=np.linspace(0,s_[-1],n);C=np.stack([np.interp(q,s_,P[:,0]),np.interp(q,s_,P[:,1])],1);R_=np.interp(q,s_,hw)
    e=int(m)+2;X0,Y0=x0-e,y0-e;w,h=x1-x0+2*e,y1-y0+2*e;ix=np.round(C-[X0,Y0]).astype(int);ok=(ix[:,0]>=0)&(ix[:,0]<w)&(ix[:,1]>=0)&(ix[:,1]<h)
    if not ok.any():return im
    M=np.ones((h,w),np.uint8);j=np.nonzero(ok)[0][::-1];M[ix[j,1],ix[j,0]]=0;id_=np.zeros((h,w),np.int32);id_[ix[j,1],ix[j,0]]=j
    D,L=cv2.distanceTransformWithLabels(M,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);z=M==0;tab=np.zeros(int(L.max())+1,np.int32);tab[L[z]]=id_[z];D=D[e:h-e,e:w-e];Ix=tab[L[e:h-e,e:w-e]];Rx=R_[Ix]
    if sh_:   # the shadow it throws on the floor
        g=np.clip(1.25-D/np.maximum(Rx,1),0,1)*(s_[-1]*.985>q[Ix]);o=float(hw.max());g=cv2.warpAffine(cv2.GaussianBlur(g.astype(f32),(0,0),max(.8,o*.28)),f32([[1,0,o*.34],[0,1,o*.55]]),(g.shape[1],g.shape[0]));im[y0:y1,x0:x1]*=(1-sh_*a*np.clip(g*1.35,0,1))[...,None]
    yy,xx=np.nonzero(D<m-2)
    if not len(yy):return im
    i=Ix[yy,xx];T_=np.gradient(C,axis=0);k=max(3,int(hw.max()*.8))|1;T_=np.stack([np.convolve(np.pad(T_[:,c],k//2,'edge'),np.ones(k)/k,'valid') for c in(0,1)],1);T_/=np.hypot(*T_.T)[:,None]+1e-6
    px,py=xx+x0-C[i,0],yy+y0-C[i,1];t=T_[i];al=px*t[:,0]+py*t[:,1];ac=-px*t[:,1]+py*t[:,0];mid=(i>2)&(i<n-3);ac=np.where(mid,np.where(ac<0,-1,1)*np.hypot(px,py),ac);S_=q[i]+np.where(mid,np.clip(al,-1.,1.),al);r=R_[i];Lh=STRIP[look][0].shape;zt=r/kb
    hp=hd*Lh[1]*float(R_[:max(2,n//12)].mean())/kb*fs;hp=min(hp,s_[-1]*.45);tx=np.where(S_<hp,Lh[1]*(1-hd*S_/hp),Lh[1]*(1-hd)*(1-(S_-hp)/(s_[-1]-hp)));ty=Lh[0]/2+ac/np.maximum(zt,1e-3)
    z_=float(np.median(zt));l=int(np.clip(np.floor(np.log2(1/max(z_,1e-6))+.35),0,5));kk=2**l;N_=len(tx);w_=2048;pad=(-N_)%w_;f=lambda v:np.pad(v,(0,pad),constant_values=-99).reshape(-1,w_).astype(f32)
    c=cv2.remap(STRIP[look][l],f((tx+.5)/kk-.5),f((ty+.5)/kk-.5),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT).reshape(-1,4)[:N_].astype(f32)
    v=ac/np.maximum(r,1);nx,ny=-t[:,1]*v,t[:,0]*v;li=np.clip(nx*up[0]+ny*up[1],-1.2,1.2);sd=.86+.26*li-.16*np.clip(np.abs(v)-.35,0,1)
    c[:,:3]*=sd[:,None]*f32(lit);gl=np.exp(-((li-.46)/.17)**2)*(np.abs(v)<.95)*(.72+.28*np.sin(S_/np.maximum(r,1)*2.3))
    A=c[:,3:]/255*a;c[:,:3]+=(gl*gloss)[:,None]*f32([215,205,190])*A;o=im[y0:y1,x0:x1];o[yy,xx]=o[yy,xx]*(1-A)+c[:,:3]*a;return im
def far(Lc,Ls,P,hw,look,lit):
    """a snake far away: a few smooth strokes"""
    c=np.array(MEAN[look],float)*np.array(lit);n=len(P);q=np.int32(P*16);w=float(hw[:n//2].mean())*2;st=lambda L,a,b,col,wd,dx=0.,dy=0.:cv2.polylines(L,[q[int(a*n):max(int(a*n)+2,int(b*n))]+np.int32([dx*16,dy*16])],False,col,max(1,int(round(wd))),cv2.LINE_AA,4)
    st(Ls,0,.9,150,w*1.1,w*.4,w*.6);dk=tuple(float(v) for v in c*.38)+(255,);md=tuple(float(v) for v in np.minimum(c,255))+(255,);hi=tuple(float(v) for v in np.minimum(c*1.45+16,255))+(255,)
    if w<2.3:st(Lc,0,.62,md if w<1.4 else dk,w);st(Lc,.6,1,dk,max(1,w*.6));return
    st(Lc,.82,1,dk,w*.45+1);st(Lc,.58,.85,dk,w*.8+1);st(Lc,0,.6,dk,w+1.6);st(Lc,.82,.98,md,w*.3);st(Lc,.58,.84,md,w*.62);st(Lc,0,.6,md,w)
    if look in('ajgar','jaitun') and w>3:
        for k in range(2,int(n*.8),3):cv2.line(Lc,tuple(int(v) for v in q[k]),tuple(int(v) for v in q[k+1]),tuple(float(v) for v in c*.52)+(255,),max(1,int(w*.62)),cv2.LINE_AA,4)
    if w>3.4:st(Lc,.02,.62,hi,w*.22,-w*.13,-w*.2)
    d=P[0]-P[1];an=np.degrees(np.arctan2(d[1],d[0]));cv2.ellipse(Lc,(int(P[0,0]*16),int(P[0,1]*16)),(int(w*1.05*16),int(w*.72*16)),an,0,360,dk,-1,cv2.LINE_AA,4);cv2.ellipse(Lc,(int(P[0,0]*16),int(P[0,1]*16)),(int(w*.86*16),int(w*.52*16)),an,0,360,md,-1,cv2.LINE_AA,4)
class Crowd:
    """many snakes. start: (n,2) places X,Z on the surface; to: a point they go to (or angle=...); emerge: they come out at the start point (from a gap)"""
    def __init__(s,seed_,start,to=None,angle=None,spread=.35,length=(.22,.36),thick=.027,speed=(.16,.26),wave=(.085,.12),lam=(.34,.46),looks=MIX,delay=(0.,0.),emerge=False,ahead=0.,bend=.8,n=64,fan=None):
        r=np.random.default_rng(seed_);A=np.asarray(start,float);m=len(A);u=lambda q:r.uniform(q[0],q[1],m);s.S=A;s.len=u(length);s.w=s.len*thick*r.uniform(.85,1.2,m);s.v=u(speed);th=np.arctan2(to[1]-A[:,1],to[0]-A[:,0]) if to is not None else np.full(m,float(angle or 0.));s.th=th+r.normal(0,spread,m)+(r.uniform(*fan,m)*np.where(A[:,0]>r.normal(0,.35,m),-1,1) if fan else 0.);s.cv=r.normal(0,bend,m);s.a=s.len*u(wave);s.lam=s.len*u(lam);s.ph=r.random(m)*6.283;s.dl=u(delay);s.look=[looks[int(k)] for k in r.integers(0,len(looks),m)];s.em=emerge;s.ahead=ahead;s.n=n;s.j=r.random(m);s.m=m
    def travel(s,t,stop=None):
        """how far each head has come after t seconds; stop = the second when all of them freeze"""
        q=np.maximum(t-s.dl,0)
        if stop is not None:b=stop+s.j*.16-s.dl;e=.22;q=np.where(q<b,q,np.maximum(b,0)+e*(1-np.exp(-np.maximum(q-b,0)/e))*(b>0))
        return s.v*q+s.ahead
    def paths(s,t,stop=None,n=None):
        n=n or s.n;L=s.travel(t,stop)[:,None];d=np.linspace(0,1,n)[None]*s.len[:,None];l=L-d;hid=l<0 if s.em else np.zeros_like(l,bool);l=np.maximum(l,0) if s.em else l
        c=s.cv[:,None];th=s.th[:,None];cl=c*l;small=np.abs(c)<1e-3;c_=np.where(small,1,c);bx=np.where(small,l*np.cos(th),(np.sin(th+cl)-np.sin(th))/c_);bz=np.where(small,l*np.sin(th),(np.cos(th)-np.cos(th+cl))/c_)
        k=d/s.len[:,None];am=s.a[:,None]*(.38+.62*np.clip(k/.22,0,1))*(1-.25*k);y=am*np.sin(6.2832*l/s.lam[:,None]+s.ph[:,None])*(np.clip(l/(s.len[:,None]*.12),0,1) if s.em else 1);return s.S[:,:1]+bx-np.sin(th+cl)*y,s.S[:,1:]+bz+np.cos(th+cl)*y,hid
def taper(n):
    k=np.linspace(0,1,n);return np.clip(.80+.55*k,0,1)*np.clip((1.02-k)/.5,0.06,1)**.75
def SNAKES(c,surf,t0=0.,stop=None,zr=None,sh_=.42,a=1.,gloss=.30,size=1.,clip=None,step=None,lit=None,big=3.4,tongue=True,up=(-.35,-.94)):
    """the crowd c on the surface surf. t0: second of the crowd's life at which this shot begins; stop: life second of the freeze; zr=(z0,z1): only those whose head is between these depths; clip: polygon in place parts, drawn only inside"""
    def f(im,t,u,T_,key,view=None):
        X,Z,hid=c.paths(t0+t,stop);A,B,K=surf.p(X,Z);K=K*near(view,A,B);w=W/view.w;px,py=view.p(A,B);hid=hid|(K>2.3);K=np.minimum(K,2.3);px=np.where(hid,W/2,px);py=np.where(hid,H/2,py);hw=c.w[:,None]*K*w*taper(c.n)[None]*size
        if step:py=py-np.abs(np.sin(Z/step*pi))*K*w*step*.16
        kl=f32(lit or LIT[key][0]);base_=im if clip is None else im.copy();hi_,lo_=np.where(hid,-1e9,1),np.where(hid,1e9,1);vis=((px+(hi_-1)).max(1)>-40)&((px+(lo_-1)).min(1)<W+40)&((py+(hi_-1)).max(1)>-40)&((py+(lo_-1)).min(1)<H+40)&((~hid).sum(1)>5)
        if zr:vis&=(Z[:,0]>=zr[0])&(Z[:,0]<zr[1])
        ks=K[:,0]*w;od=[i for i in np.argsort(ks+py[:,0]*1e-6) if vis[i]];hm=np.where(hid,0,hw).max(1);sm=[i for i in od if hm[i]<big];bg=[i for i in od if hm[i]>=big]
        if sm:
            Lc=np.zeros((H,W,4),np.uint8);Ls=np.zeros((H,W),np.uint8)
            for i in sm:v=~hid[i];P=np.stack([px[i][v],py[i][v]],1);far(Lc,Ls,P[::2] if len(P)>40 else P,hw[i][v],c.look[i],kl)
            y0,y1=np.nonzero(Ls.max(1)|Lc[...,3].max(1))[0][[0,-1]] if (Ls.any() or Lc.any()) else (0,0);y1+=1;q=Lc[y0:y1].astype(f32);im[y0:y1]*=1-(cv2.GaussianBlur(Ls[y0:y1],(0,0),1.2).astype(f32)/255*sh_*a)[...,None];im[y0:y1]=im[y0:y1]*(1-q[...,3:]/255*a)+q[...,:3]*a
        for i in bg:
            v=~hid[i];P=np.stack([px[i][v],py[i][v]],1);P0=P;P,hb=sulajh(P,np.maximum(hw[i][v],.8));j=max(3,c.n//9);fs=float(np.clip(np.hypot(*(P0[0]-P0[min(j,len(P0)-1)]))/(c.len[i]*j/(c.n-1)*K[i,0]*w*size+1e-6),.42,1.05))
            if tongue and hm[i]>5:
                q=(t0+t)*1.1+c.j[i]*9
                if q%1<.16:
                    d=P[0]-P[min(3,len(P)-1)];d=d/(np.hypot(*d)+1e-6);l=hm[i]*2.2*sin((q%1)/.16*pi);e=np.array([-d[1],d[0]]);h0=P[0]-d*hm[i]*.7;wob=e*l*.18*sin(q*60);m1=h0+d*(l*.65+hm[i]*.7)+wob*.5
                    for sg in(-1,1):cv2.polylines(im,[np.int32(np.array([h0,m1,h0+d*(l+hm[i]*.7)+e*l*.22*sg+wob])*16)],False,(40,30,120),max(1,int(hm[i]*.13)),cv2.LINE_8,4)
            im=body(im,P,hb,c.look[i],kl,sh_,a,gloss,fs,up=up)
        if clip is not None:
            M=np.zeros((H,W),np.uint8);cv2.fillPoly(M,[np.int32([[v*16 for v in view.p(*q)] for q in clip])],255,cv2.LINE_AA,4);m=(M.astype(f32)/255)[...,None];im=base_*(1-m)+im*m
        return im
    f.view=True;f.fx='SNAKES';return f
# ---------- raised snakes: they rise, sway and bow ----------
NECK=dict(ph_kala=.78,ph_bhura=.80,ph_kala2=.79,ph_sona=.80,pp_kala=.775,pp_sona=.775,pp_ajgar=.66)   # where the neck leaves the coil, part of the height from the top
TINTS=dict(kaala=((.40,.36,.36),.10),bhura=((.70,.62,.70),.75),laal=((.56,.46,.60),.8),jbhura=((.95,1.12,1.32),1.3),dhool=((1.0,.92,.88),.45))
SWAP=dict(ph_kala=('jh_kala',False,.465,.72),ph_bhura=('jh_kala@jbhura',False,.47,.72),ph_sona=('jh_sona',True,.55,.838),ph_kala2=('jh_sona@kaala',True,.55,.838))   # the painted bow of each
def _sprite(n):
    if '@' not in n:return S[n]
    b,c=n.split('@');return pyr(_tint(S[b][0],*TINTS[c]),4)
SP=Lazy(_sprite,16);_ST={}
def stamp(n,h,q=1.,sway=0.,flip=False,k=(1,1,1),sh_=.45,cache=True):
    """a raised snake h pixels high (when upright), q: how far the neck is up (1 = all the way, .1 = in its coil). Gives a premultiplied picture and the foot point"""
    if cache:h=int(round(20*1.05**round(np.log(max(h,8)/20)/np.log(1.05))));q=round(q*24)/24;sway=round(sway*6)/6;ky=(n,h,q,sway,flip,k)
    else:ky=None
    if ky in _ST:return _ST[ky]
    P=SP[n];sh,sw=P[0].shape[:2];z=h/sh;c=NECK.get(n.split('@')[0]);w=int(sw*z)+8;pd=int(h*.10)+2;top=(1-c)*h+c*h*max(q,.02) if c else h;ho=int(top+h*.03)+pd+4;xx,yy=np.meshgrid(np.arange(-pd,w+pd,dtype=f32),np.arange(ho,dtype=f32));foot=ho-int(h*.03)-3;yb=foot-yy
    ys=(np.where(yb<(1-c)*h,yb,(1-c)*h+(yb-(1-c)*h)/max(q,.02)) if c else yb);g=np.clip((yb/h-.2)/.8,0,1);xs=xx-4-sway*h*.07*g**1.5
    if flip:xs=sw*z-xs
    o=tex(P,xs/z,sh-ys/z,z).astype(f32);sd=np.exp(-(((xx-w/2)/(w*.50))**2+((yy-foot+h*.035)/(h*.055))**2)**2)*sh_*255;A=o[...,3:]/255;o[...,:3]*=f32(k)*(1.04-.30*np.clip(1-yb/h/.5,0,1))[...,None];o[...,3]=np.maximum(o[...,3],0)+sd*(1-A[...,0]);o=np.clip(o,0,255)
    v=(o.astype(np.uint8) if cache else o,w/2+pd,foot)
    if cache:
        if len(_ST)>1500:
            for k_ in list(_ST)[:500]:_ST.pop(k_)
        _ST[ky]=v
    return v
def put(im,q,x,y,a=1.):
    """a small premultiplied picture with its left top corner at x,y"""
    x,y=int(round(x)),int(round(y));h,w=q.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return im
    c=q[y0-y:y1-y,x0-x:x1-x].astype(f32);r=im[y0:y1,x0:x1];im[y0:y1,x0:x1]=r*(1-c[...,3:]/255*a)+c[...,:3]*a;return im
FRONT=('ph_kala','ph_bhura','ph_kala2','ph_sona','ph_kala','ph_bhura');BACK=('pp_kala','pp_sona','pp_kala','pp_ajgar','pp_sona@bhura','pp_kala','pp_sona@laal')
class Flock:
    """raised snakes standing on a surface"""
    def __init__(s,seed_,pos,names=FRONT,h=(.10,.14),flip=.5):
        r=np.random.default_rng(seed_);s.P=np.asarray(pos,float);m=len(s.P);s.name=[names[int(k)] for k in r.integers(0,len(names),m)];s.h=r.uniform(*h,m);s.flip=r.random(m)<flip;s.j=r.random(m);s.ph=r.random(m)*6.283
def COBRAS(c,surf,rise=None,bow=None,wave=(0.,1.,.6),t0=0.,zr=None,size=1.,a=1.,glow=None,fit=None):
    """rise: second at which they begin to come up (None = they are up). bow: second of the first bow; wave=(X,Z,seconds per unit): the bowing spreads from that point"""
    def f(im,t,u,T_,key,view=None):
        t=t+t0;A,B,K=surf.p(c.P[:,0],c.P[:,1]);K=K*near(view,A,B);w=W/view.w;px,py=view.p(A,B);px,py=np.broadcast_to(px,A.shape),np.broadcast_to(py,A.shape);hh=c.h*K*w*size;kl=tuple(round(float(v),2) for v in LIT[key][0])
        for i in np.argsort(py):
            if zr and not zr[0]<=c.P[i,1]<zr[1]:continue
            h=float(hh[i])
            if h<5 or px[i]<-h or px[i]>W+h or py[i]<0 or py[i]>H+h*1.2:continue
            q=1+.012*sin(t*1.7+c.ph[i]);al=a;sway=.5*sin(t*1.25+c.ph[i])
            if rise is not None:
                b=t-rise-c.j[i]*.55
                if b<=0:continue
                q*=.03+.97*float(back_(b/.62,1.5));al=a*min(1.,b/.10)
            n=c.name[i];fl=bool(c.flip[i]);k2=0.
            if bow is not None:
                b=t-bow-np.hypot(c.P[i,0]-wave[0],c.P[i,1]-wave[1])*wave[2]-c.j[i]*.12;e=float(np.clip(b/.62,0,1));e=e*e*(3-2*e);an=.05*sin(pi*np.clip((b+.22)/.30,0,1));rec=.05*np.exp(-max(b-.62,0)*5)*sin(max(b-.62,0)*13);sway*=1-e
                g=SWAP.get(n);q0=((g[2]-(1-NECK[n]))/NECK[n]) if g else .52;q=q*(1-e)+e*(q0+rec)+an;k2=float(np.clip((e-.86)/.04,0,1)) if g else 0.
            big=h>420
            if k2<1:p,fx_,fy_=stamp(n,h,q,sway,fl,kl,cache=not big);im=put(im,p,px[i]-fx_,py[i]-fy_,al)
            if k2>0:nm,fl2,_,sc=g;h2=h*sc*SP[nm][0].shape[0]/SP[n][0].shape[0];p,fx_,fy_=stamp(nm,h2,1.,0.,fl!=fl2,kl,cache=not big);im=put(im,p,px[i]-fx_,py[i]-fy_,al*k2)
        return im
    f.view=True;f.fx='COBRAS';return f
def COVER(*polys,soft_=.8,a=1.):
    """what stands in front of the snakes: these parts of the painted place come back on top (a=.4: glass)"""
    def f(im,t,u,T_,key,view=None):
        M=np.zeros((H,W),np.uint8)
        for q in polys:cv2.fillPoly(M,[np.int32([[v*16 for v in view.p(*p)] for p in q])],255,cv2.LINE_AA,4)
        m=(cv2.GaussianBlur(M,(0,0),soft_).astype(f32)/255*a)[...,None];return im*(1-m)+f.bg*m
    f.view=True;f.needbg=1;return f
def scatter(seed_,n,x,z,keep=None,gap=.0):
    """n places on a floor, near ones not closer than gap"""
    r=np.random.default_rng(seed_);o=[];k=0
    while len(o)<n and k<n*60:
        k+=1;p=(r.uniform(*x),1/r.uniform(1/z[1],1/z[0]) if r.random()<.5 else r.uniform(*z))
        if keep and not keep(*p):continue
        if gap and any((p[0]-q[0])**2+((p[1]-q[1])*.6)**2<gap*gap for q in o[-400:]):continue
        o.append(p)
    return np.array(o)
# ---------- people who run: both legs really swing, bend and pass each other ----------
RIG=dict(   # hip, knee, ankle of the front leg; its outline; the line under which the painted legs are taken away
p_babu=dict(hip=(752,900),knee=(1025,1275),ank=(1130,1740),leg=[(590,800),(905,840),(905,900),(1110,1225),(1210,1690),(1457,1690),(1457,1900),(1080,1900),(1040,1760),(985,1510),(915,1320),(752,1138),(600,985)],top=[(0,1000),(560,900),(610,845),(700,850),(905,862),(960,845),(1457,900)]),
p_ladki=dict(hip=(615,850),knee=(850,1185),ank=(950,1520),leg=[(430,760),(760,810),(770,880),(915,1130),(985,1480),(1189,1500),(1189,1697),(900,1697),(885,1520),(785,1225),(622,985),(540,950),(480,880),(455,800)],top=[(0,1000),(380,800),(470,758),(560,800),(660,820),(745,818),(800,760),(1189,800)]),
p_papa=dict(hip=(655,965),knee=(935,1310),ank=(1060,1760),leg=[(478,890),(800,925),(835,990),(995,1240),(1060,1600),(1110,1720),(1313,1715),(1313,1916),(1000,1916),(960,1780),(845,1385),(700,1235),(525,1060),(478,960)],top=[(0,1000),(440,890),(480,898),(560,922),(700,935),(790,950),(830,1040),(900,1060),(1010,1050),(1060,1000),(1313,1000)]),
p_kurta=dict(hip=(735,960),knee=(930,1370),ank=(1055,1700),leg=[(855,1330),(1005,1300),(1090,1660),(1343,1690),(1343,1852),(1000,1852),(990,1720),(880,1480)],top=[(0,1150),(210,1160),(330,1120),(500,1160),(575,1090),(680,1180),(712,1372),(860,1372),(985,1335),(1060,1290),(1343,1100)],thigh=(30,22,24)),
raj=dict(pic='raj_w2',topn='raj_w1',off=(212,-8),hip=(655,1400),knee=(860,1960),ank=(1030,2420),leg=[(500,1330),(800,1330),(835,1500),(965,1890),(965,2020),(1030,2300),(1130,2400),(1370,2360),(1370,2640),(1000,2640),(935,2480),(855,2250),(770,2000),(720,1810),(655,1740),(560,1640),(490,1500)],top=[(0,1430),(200,1425),(335,1432),(310,1500),(310,1665),(470,1665),(470,1500),(490,1440),(545,1425),(562,1352),(608,1362),(625,1430),(640,1480),(600,1600),(746,1620)],walk=1))
RIG['raj_daud']=dict(pic='raj_r1',hip=(800,1400),knee=(1090,1830),ank=(1235,2420),leg=[(590,1255),(990,1290),(975,1420),(1010,1505),(1105,1650),(1180,1770),(1192,1900),(1255,2100),(1325,2235),(1345,2320),(1385,2338),(1599,2325),(1599,2595),(1200,2595),(1195,2480),(1170,2400),(1135,2330),(1075,2180),(1003,2010),(985,1900),(968,1850),(805,1692),(640,1505),(588,1400)],top=[(0,1300),(430,1300),(480,1330),(560,1392),(588,1374),(640,1264),(700,1264),(790,1287),(850,1322),(920,1337),(996,1320),(1004,1286),(1036,1370),(1040,1435),(1110,1385),(1142,1290),(1150,1150),(1599,1150)])
_RP=[0,.15,.35,.5,.65,.8,.92,1.];_TH=[30,10,-22,-16,16,44,42,30];_KN=[14,34,16,74,104,78,30,14]
_WP=[0,.12,.3,.5,.62,.75,.88,1.];_WT=[22,13,-3,-19,-13,9,23,22];_WK=[3,15,7,12,42,60,28,3]
def gait(p,walk=False):
    P_,A_,B_=(_WP,_WT,_WK) if walk else (_RP,_TH,_KN);p=p%1;q=np.r_[np.array(P_)-1,P_[1:],np.array(P_[1:])+1];f=lambda v:np.interp(np.linspace(p-.05,p+.05,5),q,np.r_[v,v[1:],v[1:]]).mean();return np.radians(f(A_)),np.radians(f(B_))
def _rig(n):
    r=RIG[n];q=S[r.get('pic',n)][0];h,w=q.shape[:2];poly=lambda p:cv2.GaussianBlur(cv2.fillPoly(np.zeros((h,w),np.uint8),[np.int32(p)],255,cv2.LINE_AA),(0,0),1.2)[...,None].astype(f32)/255
    leg=(q*poly(r['leg']));
    if 'thigh' in r:
        a=np.array(r['hip'],float);b=np.array(r['knee'],float);d=(b-a)/np.hypot(*(b-a));nn=np.array([-d[1],d[0]]);p=[a+nn*120,b+nn*66+d*60,b-nn*66+d*60,a-nn*120];m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.int32(p)],255,cv2.LINE_AA);m=(m[...,None].astype(f32)/255)*(1-leg[...,3:]/255);leg=leg+np.dstack([np.zeros((h,w,3),f32)+f32(r['thigh']),np.full((h,w),255,f32)])*m
    if 'topn' in r:q=S[r['topn']][0];h,w=q.shape[:2]
    top=q*poly(list(r['top'])+[(w,0),(0,0)]);return pyr(np.clip(leg,0,255).astype(np.uint8),3),pyr(np.clip(top,0,255).astype(np.uint8),3)
RG=Lazy(_rig,6)
def RUNNER(name,X=.5,Y=.95,h=.6,x2=None,y2=None,h2=None,sp_=1.9,ph=0.,t1=99.,flip=False,v=False,mb=0,dark=0.,a=1.,shadow=.45,lean=.03,lit=None,tilt=0.):
    """a running person. X middle, Y the floor under them, h height. sp_: full cycles per second"""
    R_=RIG[name];hp,kn,an=[np.array(R_[k],float) for k in('hip','knee','ank')];th0=np.arctan2(*(kn-hp));sh0=np.arctan2(*(an-kn));l1=np.hypot(*(kn-hp));l2=np.hypot(*(an-kn))
    def f(im,t,u,T_,key,view=None):
        if t>=t1:return im
        G,TP=RG[name];sh_,sw=G[0].shape[:2];wk=R_.get('walk');e=u;xx=val(X,t)+((x2-val(X,t))*e if x2 is not None else 0);yy=val(Y,t)+((y2-val(Y,t))*e if y2 is not None else 0);hh=val(h,t)+((h2-val(h,t))*e if h2 is not None else 0)
        if v:px,py=view.p(xx,yy);Hh=hh*H/view.w*float(near(view,xx,yy))
        else:px,py,Hh=xx*W,yy*H,hh*H
        z=Hh/sh_;fl=-1 if flip else 1;p=t*sp_+ph;po=[gait(p,wk),gait(p+.5,wk)];foot=[l1*cos(a_)+l2*cos(a_-b_) for a_,b_ in po];low=max(foot)+(sh_-an[1])*.86;bob=(sh_-hp[1])-low;up=abs(sin(2*pi*(p-.13)))*.022*sh_;oy=bob+(up if not wk else 0.);ro=(lean+.02*sin(4*pi*p) if not wk else .012*sin(4*pi*p))+tilt
        m=int(.45*Hh)+40;x0,x1=int(np.clip(px-sw*z/2-m*.4,0,W)),int(np.clip(px+sw*z/2+m*.4,0,W));y0,y1=int(np.clip(py-Hh*1.1-20,0,H)),int(np.clip(py+Hh*.06+6,0,H))
        if x1-x0<4 or y1-y0<4:return im
        if shadow:wd=sw*z*.40;yb0,yb1=int(np.clip(py-Hh*.06-8,0,H)),int(np.clip(py+Hh*.06+8,0,H));Q=np.exp(-(((U[yb0:yb1]+W/2-px)/wd)**2+((V[yb0:yb1]+H/2-py)/(Hh*.02+4))**2)*1.6);im[yb0:yb1]*=(1-shadow*a*Q)[...,None]
        x=fl*(U[y0:y1,x0:x1]+W/2-px)/z;y=(V[y0:y1,x0:x1]+H/2-py)/z;gx,gy=x+sw/2,y+sh_+oy   # in the picture's own points, moved with the bob
        out=np.zeros(x.shape+(4,),f32)
        def over(c,k=1.):nonlocal out;c[...,:3]*=k;out=c+out*(1-c[...,3:]/255)
        def leg(a_,b_,k):
            s_=a_-b_;K=hp+l1*np.array([sin(a_),cos(a_)]);dh=-np.array([sin(a_),cos(a_)]);da=np.array([sin(s_),cos(s_)]);bp=da-dh;bp/=np.hypot(*bp)+1e-6;w=s(-70,70,(gx-K[0])*bp[0]+(gy-K[1])*bp[1])
            def back(cx,cy,ox,oy_,r):c,q=cos(r),sin(r);dx,dy=gx-cx,gy-cy;return ox+dx*c-dy*q,oy_+dx*q+dy*c
            tx,ty=back(hp[0],hp[1],hp[0],hp[1],a_-th0);sx_,sy_=back(K[0],K[1],kn[0],kn[1],s_-sh0);over(tex(G,tx*(1-w)+sx_*w,ty*(1-w)+sy_*w,z).astype(f32),k)
        leg(*po[1],.70);leg(*po[0],1.);c,q=cos(ro),sin(ro);dx,dy=gx-hp[0],gy-hp[1];w=s(hp[1]+260,hp[1]-60,gy);tx,ty=hp[0]+dx*c+dy*q,hp[1]-dx*q+dy*c
        if 'thigh' in R_:tx=tx+s(1000,1350,gy)*22*sin(4*pi*p+1);ty=ty-s(1000,1350,gy)*14*sin(4*pi*p)
        if 'off' in R_:tx=tx-R_['off'][0];ty=ty-R_['off'][1]
        over(tex(TP,tx,ty,z).astype(f32));out=np.ascontiguousarray(out)
        if mb:out=cv2.blur(out,(int(mb)|1,1))
        return paste(im,out,z,(x0,x1,y0,y1),lit or key,t,a,dark)
    f.view=True;f.actor=name;return f
# ---------- the Nagmani ----------
LIT['mani']=((1.10,.98,.88),(255,120,20),.42,1);LIT['maniR']=((1.10,.98,.88),(255,120,20),.42,-1)
_SP=np.random.default_rng(8).random((34,5))
def glowmap(x,y,r,q=8):
    X=(U[::q,::q]+W/2-x)/r;Y=(V[::q,::q]+H/2-y)/r;return X,Y,np.hypot(X,Y)
def SHINE(x,y,r,v=1.,rays=1.,sparks=1.,t0=0.):
    """the blue and golden light of the stone. x,y,r in screen points (numbers or functions of t)"""
    def g(im,t):
        x_,y_,r_,v_=val(x,t),val(y,t),val(r,t),val(v,t)
        if v_<=0:return im
        X,Y,R_=glowmap(x_,y_,r_);a=np.arctan2(Y,X);pu=1+.08*sin(t*5.3)+.04*sin(t*11.7);b=np.exp(-(R_/3.2)**2)*.40+np.exp(-(R_/7.5)**2)*.22;g_=np.exp(-(R_/2.0)**2)*.42
        ry=(np.clip(sin(a*7+t*.55)*.5+sin(a*11-t*.8+1)*.5,0,1)**2)*np.exp(-(R_/8.)**2)*s(.6,1.6,R_)*rays;L=(b*pu)[...,None]*f32([255,150,50])+(g_*pu)[...,None]*f32([70,175,255])+ry[...,None]*f32([210,190,130])*.5
        im=im+cv2.resize((L*v_).astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)
        if sparks:
            P=np.zeros((H,W),f32)
            for a_,b_,c,d,e in _SP:q=(t*(.25+.35*c)+d)%1;an=a_*6.283+t*(.5+b_)*(1 if e>.5 else -1);rd=r_*(.9+3.6*q);dot(P,x_+cos(an)*rd,y_+sin(an)*rd*.8-r_*1.2*q,1.4+2.2*e,sin(pi*q)*(.6+.4*sin(t*13+e*9))*sparks)
            im=im+P[...,None]*f32([190,215,255])*v_
        return im
    return g
def GEM(X=.5,Y=.5,h=.3,v=1.,rot=0.,rays=1.,sparks=1.,name='nagmani',shine=1.,halo=None):
    """the stone itself. X,Y middle, h height (parts of the screen; numbers or functions of t)"""
    def f(im,t,u,T_,key):
        P=S[name];sh_,sw=P[0].shape[:2];h_=val(h,t);x_,y_=val(X,t)*W,(val(Y,t)+(.006*sin(t*2.1) if h_>.2 else .02*h_*sin(t*2.1)))*H;hr=(halo or h_*.42)*H;z=h_*H/sh_;v_=val(v,t);r=val(rot,t)+.03*sin(t*1.3);c,q=cos(r),sin(r);im=SHINE(x_,y_,hr,v_*shine,rays,0)(im,t) if shine else im;im=layer(im,P,z,x_-(c*sw/2-q*sh_/2)*z,y_-(q*sw/2+c*sh_/2)*z,r,1.,(1.22,1.10,1.0));X_,Y_,R_=glowmap(x_,y_+h_*H*.02,max(h_*H*.27,9),4)
        k=(np.exp(-R_**2)*(.34+.2*sin(t*4.7)))[...,None]*f32([90,190,255])*v_;return SHINE(x_,y_,hr,v_*.13,0,sparks*5)(im+cv2.resize(k.astype(f32),(W,H)),t)
    f.fx='GEM';return f
RAJPALM=dict(raj_hath=(112,800),raj_guru=(1085,610),raj_anjuli=(425,880),haath_mani=(815,212))
# The stone is always the same size: 7.5 cm high. Raj is 168 cm tall; the painted hand (haath_mani) shows 21 cm.
GEMK=dict(haath_mani=.357)
def gemk(name):return GEMK.get(name,.0447)
def RAJMANI(name='raj_hath',X=.5,Y=.95,h=.6,v=1.,vw=False,halo=None,flip=False,lit='mani',rays=1.,sparks=1.,shadow=.4,palm=None,dark=0.,part=None,**k):
    """Raj with the shining stone on his open hand. halo: size of the light around it, part of the picture height"""
    gem=gemk(name);hl=halo or (.17 if name=='haath_mani' else .040);o=O(name,X,Y,h,v=vw,flip=flip,lit=lit,shadow=shadow,dark=dark,**k);pm=palm or RAJPALM[name]
    def f(im,t,u,T_,key,view=None):
        if vw:
            view=copy.copy(view);view.w=view.w/float(near(view,val(X,t),val(Y,t)));px,py=view.p(val(X,t),val(Y,t));Hh=val(h,t)*H/view.w
        else:px,py,Hh=val(X,t)*W,val(Y,t)*H,val(h,t)*H
        sh_,sw=S[name][0].shape[:2];z=Hh/sh_;gx=px+(pm[0]-sw/2)*z*(-1 if flip else 1);gy=py+(pm[1]-sh_)*z-gem*Hh*.44;v_=val(v,t)
        if part!='mani':im=SHINE(gx,gy,hl*Hh,v_*.8,rays,0)(im,t);im=o(im,t,u,T_,key,view)
        if part=='raj':return im
        return GEM(gx/W,gy/H,gem*Hh/H,v_,rays=0.,sparks=sparks,shine=0.,halo=hl*Hh/H)(im,t,u,T_,key)
    f.view=True;f.actor=name;f.fx='GEM';return f
def LIGHTUP(X,Y,r=.5,v=1.,col=(.62,.36,.10),gold=.45):
    """the light of the stone falls on what is already in the picture (it brightens, it does not fog)"""
    def f(im,t,u,T_,key):
        _,_,R_=glowmap(val(X,t)*W,val(Y,t)*H,val(r,t)*W);k=np.exp(-R_**2)*val(v,t)*(1+.07*sin(t*5.3));k2=np.exp(-(R_*2.2)**2)*val(v,t)*gold;m=1+k[...,None]*f32(col)+k2[...,None]*f32([.2,.6,1.]);return im*cv2.resize(m.astype(f32),(W,H))
    f.fx='LIGHTUP';return f
# ---------- frightened eyes ----------
_EY=[((0,0),((172,205,56,36),(513,207,56,36))),((690,0),((873,198,48,32),(1194,198,48,32))),((0,387),((189,607,50,38),(493,607,50,38)))]
def _eyes(k):
    q=cv2.imread(str(FILM/'art/PE6.png'));k_=q.shape[1]/1376;(x,y),e=_EY[k];x0,y0=(x+3 if x else 0),(y+3 if y else 0);x1,y1=(1376 if x else 684),(768 if y else 379);return pyr(q[int(y0*k_):int(y1*k_),int(x0*k_):int(x1*k_)],2),[((a-x0)*k_,(b-y0)*k_,c*k_,d*k_) for a,b,c,d in e]
EYP=Lazy(_eyes,3)
def EYES(k=0,z0=1.0,z1=1.12,cy=.5,tremble=1.,cx=.5,wide=None,look=0.):
    """a pair of eyes fills the picture: the pupils tremble, the lids open wider"""
    def f(t,u,T_):
        P,E=EYP[k];h,w=P[0].shape[:2];e=ease(u);z=W/w*(z0+(z1-z0)*e);X=(U+1.6*sin(t*31)*tremble)/z+w*cx;Y=(V+1.3*sin(t*27+1)*tremble)/z+h*cy;q=k*1.3;lk=val(look,t)
        kk=val(wide,t) if wide else 1.-.10*np.exp(-t*7);dx=(5.5*sin(t*37+q)+3.*sin(t*61+q))*tremble+lk;dy=(3.*sin(t*43+q))*tremble
        for a,b,c,d in E:Y=vs(X,Y,a,b,c*1.25,d*1.25,d*3.1,kk)
        X,Y=irises(X,Y,[(a,b,c*.9,d*1.1) for a,b,c,d in E],dx,dy);l=0 if z>.75 else 1;m=2**l;im=cv2.remap(P[l],((X+.5)/m-.5).astype(f32),((Y+.5)/m-.5).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(f32)
        return im*(1.10+.04*sin(t*9))
    f.key='dark';f.actor='aankhen';f.items=();return f
def STRIPS(ks=(0,1,2),at=(0.,.22,.44),tilt=.05,cuts=None):
    """three pairs of eyes slam in, one above the other, white lines between"""
    F_=[EYES(k,1.0,1.1,cy=(.53,.52,.56)[k]) for k in ks]
    def f(t,u,T_):
        im=np.zeros((H,W,3),f32)+f32([30,18,14]);n=len(ks)
        for j,(g,a) in enumerate(zip(F_,at)):
            if t<a:continue
            o=float(back_((t-a)/.17,1.1));sx=(1-o)*W*(1 if j%2 else -1);c=(j+.5)/n*H-H/2;d=V-c-U*tilt*(1 if j%2 else -1)*.6;hb=H/n/2+(26 if n>1 else 0);m=np.clip(hb-np.abs(d),0,1);q=g(t-a+.05,u,T_);M=f32([[1,0,sx],[0,1,c]]);q=cv2.warpAffine(q,M,(W,H),borderMode=cv2.BORDER_REFLECT);m=cv2.warpAffine(m,f32([[1,0,sx],[0,1,0]]),(W,H));im=im*(1-m[...,None])+q*m[...,None];e=np.clip(6-np.abs(np.abs(d)-hb),0,1)*(np.abs(U-sx)<W/2);im=im+(f32([255,252,248])-im)*e[...,None]
        return im
    f.key='dark';f.actor='aankhen';f.items=();f.snd=tuple((a+.01,'thunk',.22,0) for a in at);return f
# ---------- a camera that is told where to be at every moment ----------
def shc(bg,cam,*items,blur=0,dim=1.,lit=None,lamp=None,flip=False):
    """like sh(), but cam(t) gives (middle x, middle y, width), so that the camera can stop, wait or fall"""
    def f(t,u,T_):
        c=cam(t);im,v=place(bg,t,u,c,c,blur,dim,lamp,flip);key=lit or bg;keep=im.copy() if any(getattr(i,'needbg',0) for i in items) else None
        for i in items:
            if getattr(i,'needbg',0):i.bg=keep
            im=i(im,t,u,T_,key,v) if getattr(i,'view',0) else i(im,t,u,T_,key)
        return im
    f.bg=bg;f.items=items;f.key=lit or bg;f.snd=[q for i in items for q in getattr(i,'snd',())];return f
def go(*pts):
    """camera way: (second, x, y, width), softly from one to the next"""
    T0=[p[0] for p in pts]
    def cam(t):
        i=int(np.clip(np.searchsorted(T0,t)-1,0,len(pts)-2)) if len(pts)>1 else 0
        if len(pts)<2:return pts[0][1:]
        a,b=pts[i],pts[i+1];e=float(s(a[0],b[0],t));return tuple(p+(q-p)*e for p,q in zip(a[1:],b[1:]))
    return cam
# ---------- small life ----------
def TRAFFIC(*roads,n=60,v=1.,seed_=2):
    """lights of cars on far roads. road = [(x,y,size),...] in parts of the place"""
    r=np.random.default_rng(seed_).random((n,4))
    def f(im,t,u,T_,key,view=None):
        L=np.zeros((H,W,3),f32)
        for i,(a,b,c,d) in enumerate(r):
            R_=np.array(roads[i%len(roads)],float);k=np.linspace(0,1,len(R_));back=b<.5;q=(a+t*(.035+.03*c)*v)%1;q=1-q if back else q;x,y,z=[np.interp(q,k,R_[:,j]) for j in range(3)];x+=(.006 if back else -.006)*z;px,py=view.p(x,y);rd=max(1.2,z*3.2/view.w*.5)
            for ch,w_ in enumerate((f32([60,60,255]) if back else f32([170,225,255]))/255):pass
            q=np.zeros((1,)) ;n_=int(rd*3+2);X,Y=int(px),int(py)
            if not(n_<X<W-n_ and n_<Y<H-n_):continue
            yy,xx=np.mgrid[Y-n_:Y+n_+1,X-n_:X+n_+1];g=np.exp(-((xx-px)**2+(yy-py)**2)/(2*(rd*.6)**2)).astype(f32);L[Y-n_:Y+n_+1,X-n_:X+n_+1]+=g[...,None]*(f32([60,60,255]) if back else f32([170,225,255]))
        return im+L*.9
    f.view=True;f.fx='TRAFFIC';return f
def BIRDS(X=.2,Y=.25,vx=.12,n=9,size=.012,col=(26,20,20)):
    """a flock far away"""
    r=np.random.default_rng(4).random((n,3))
    def f(im,t,u,T_,key):
        L=np.zeros((H,W),np.uint8)
        for a,b,c in r:
            x=(X+a*.16+vx*t*(1+.1*c))*W;y=(Y+b*.09-.01*t+.004*sin(t*2+a*9))*H;w=size*W*(.7+.6*c);k=sin(t*9+c*9)*.55+.1
            for sg in(-1,1):cv2.polylines(L,[np.int32(np.array([(x,y),(x+sg*w*.5,y-w*.42*k-w*.1),(x+sg*w,y+w*.25*k)])*16)],False,255,max(2,int(w*.13)),cv2.LINE_AA,4)
        m=(L.astype(f32)/255)[...,None];return im*(1-m)+f32(col)*m
    f.fx='BIRDS';return f
_CLO=((176,120,74),(66,60,168),(92,150,96),(60,170,215),(150,150,150),(130,80,140),(80,60,50),(200,205,210))
def SHOPPERS(pos,seed_=1,size=.0085,v=.012,flee=None,clip=None,way=None):
    """people seen from straight above (M6): shoulders, head, swinging arms. pos: parts of the place; flee: second at which they run apart"""
    r=np.random.default_rng(seed_);n=len(pos);A=r.random(n)*6.283;C=r.integers(0,len(_CLO),n);ph=r.random(n)*6.283
    def f(im,t,u,T_,key,view=None):
        L=np.zeros((H,W,4),np.uint8);Q=np.zeros((H,W),np.uint8)
        for i,(x,y) in enumerate(pos):
            an=A[i]+.25*sin(t*.7+ph[i]);d=v*(t+3);k=1.
            if flee is not None and t>flee:dx,dy=x-.5,(y-.8)*9/16;an=(np.arctan2(dy,dx) if way is None else way+(x-.5)*-2.6)+.3*sin(ph[i]);d=v*(flee+3)+.10*(t-flee);k=2.6
            x_=x+cos(an)*d;y_=y+sin(an)*d*16/9;px,py=view.p(x_,y_);z=size*W/view.w*float(near(view,x_,y_));an+=getattr(view,'ang',0.);c,q=cos(an),sin(an);to=lambda f_,s_:(int((px+(c*f_-q*s_)*z)*16),int((py+(q*f_+c*s_)*z)*16));st=sin(t*7*k+ph[i]);col=_CLO[C[i]];dg=np.degrees(an)
            cv2.ellipse(Q,to(-.1,.0),(int(z*.75*16),int(z*1.05*16)),dg,0,360,120,-1,cv2.LINE_AA,4)
            for sg in(-1,1):cv2.ellipse(L,to(.32*st*sg,.30*sg),(int(z*.32*16),int(z*.17*16)),dg,0,360,(44,38,40,255),-1,cv2.LINE_AA,4)
            for sg in(-1,1):cv2.line(L,to(0,.72*sg),to(-.45*st*sg,.86*sg),(100,140,190,255),max(1,int(z*.26)),cv2.LINE_AA,4)
            cv2.ellipse(L,to(0,0),(int(z*.40*16),int(z*.84*16)),dg,0,360,(20,16,18,255),-1,cv2.LINE_AA,4);cv2.ellipse(L,to(0,0),(int(z*.31*16),int(z*.75*16)),dg,0,360,tuple(int(v_) for v_ in col)+(255,),-1,cv2.LINE_AA,4);cv2.circle(L,to(.05,0),int(z*.38*16),(24,20,22,255),-1,cv2.LINE_AA,4);cv2.circle(L,to(.10,-.04),int(z*.22*16),(52,44,44,255),-1,cv2.LINE_AA,4)
        im=im*(1-cv2.GaussianBlur(cv2.warpAffine(Q,f32([[1,0,5],[0,1,8]]),(W,H)),(0,0),3).astype(f32)[...,None]/255);q=L.astype(f32);return im*(1-q[...,3:]/255)+q[...,:3]*f32(LIT[key][0])
    f.view=True;f.fx='SHOPPERS';return f
def CRAWLER(name,X,Y,h,h2=None,x2=None,y2=None,amp=.10,sp_=1.2,lam=1.15,shadow=.5,lit=None,dark=0.,a=1.,stop=None,blur=0.,sq=.5,hd=.27):
    """a painted snake that comes straight at the camera (sm_...): the bends run down its body while it grows. sq: how flat the floor is seen (1 = from above)"""
    def f(im,t,u,T_,key):
        P=S[name];sh_,sw=P[0].shape[:2];tt=min(t,stop+.25*(1-np.exp(-max(t-stop,0)/.25))) if stop is not None and t>stop else t;e=tt/max(t,1e-6)*u if stop is not None else u;h_=h+((h2-h)*e if h2 else 0);x_=(X+((x2-X)*e if x2 is not None else 0))*W;y_=(Y+((y2-Y)*e if y2 is not None else 0))*H;z=h_*H/sh_;x0,x1,y0,y1=region(x_-sw*z/2-60,y_-sh_*z,z,sh_,sw+120/z,90)
        if x1<=x0 or y1<=y0:return im
        x=(U[y0:y1,x0:x1]+W/2-x_)/z;y=(V[y0:y1,x0:x1]+H/2-y_)/z+sh_;yh_=sh_*(1-hd);y=np.where(y<yh_,yh_-(yh_-y)/sq,y);k=y/sh_;g=(1-s(.70,.97,k))*(.25+.75*k)+.10;x=x-amp*sw*g*sin(6.283*(k*lam*2.1-tt*sp_));x=x-.02*sw*sin(tt*3.1)*s(.7,1,k);cc=tex(P,x+sw/2,y,z).astype(f32)
        if shadow:m=cv2.GaussianBlur(cv2.warpAffine(cc[...,3],f32([[1,0,22*z*2],[0,1,16*z*2]]),(cc.shape[1],cc.shape[0])),(0,0),max(2,18*z))/255*shadow;im[y0:y1,x0:x1]*=(1-m)[...,None]
        if blur:cc=cv2.GaussianBlur(cc,(0,0),blur)
        return paste(im,cc,z,(x0,x1,y0,y1),lit or key,t,a,dark)
    f.fx='CRAWLER';f.actor=name;return f
def THROWN(name,way,h=.4,spin=2.,floor_y=.86,squash=.12,at=0.,lit=None,rest=.25):
    """a thing that falls: way=(x0,y0,vx,vy) in screen parts per second, gravity, hits the floor, jumps once, lies still"""
    g=3.4
    def f(im,t,u,T_,key):
        q=t-at
        if q<0:return im
        x0,y0,vx,vy=way;tf=(-vy+np.sqrt(vy*vy+2*g*(floor_y-y0)))/g;vb=(vy+g*tf)*rest;t2=2*vb/g
        if q<tf:x,y,r,k=x0+vx*q,y0+vy*q+g*q*q/2,spin*(q-tf),0.
        elif q<tf+t2:p=q-tf;x,y,r,k=x0+vx*tf+vx*.5*p,floor_y-vb*p+g*p*p/2,-spin*.12*sin(pi*p/t2),np.exp(-p*16)
        else:p=q-tf-t2;x,y,r,k=x0+vx*tf+vx*.5*t2+vx*.08*(1-np.exp(-p*8)),floor_y,0.,.5*np.exp(-p*14)*cos(p*30)
        P=S[name];sh_,sw=P[0].shape[:2];z=h*H/sh_;px,py=x*W,y*H;wd=sw*z*.5;hh_=max(0.,floor_y-y);im=im*(1-.45*np.exp(-hh_*5)*np.exp(-(((U+W/2-px)/wd)**2+((V+H/2-floor_y*H)/(h*H*.07))**2)))[...,None];c,q_=cos(r),sin(r);X=U+W/2-px;Y=V+H/2-(py-h*H*.45);x_=(X*c+Y*q_)/z*(1-squash*k)+sw/2;y_=(-X*q_+Y*c)/z*(1+squash*1.3*k)+sh_*.55;x0_,x1_,y0_,y1_=[int(v) for v in(np.clip(px-sw*z,0,W),np.clip(px+sw*z,0,W),np.clip(py-h*H*1.4,0,H),np.clip(py+h*H*.7,0,H))]
        if x1_<=x0_ or y1_<=y0_:return im
        return paste(im,tex(P,x_[y0_:y1_,x0_:x1_],y_[y0_:y1_,x0_:x1_],z).astype(f32),z,(x0_,x1_,y0_,y1_),lit or key,t)
    f.actor=name;return f
# ---------- own sounds ----------
import sfx as _S
_T,_wn,_bp,_lp,_nm,_slow,_SR=_S.T,_S.wn,_S.bp,_S.lp,_S.nm,_S.slow,_S.SR
def hiss(x=1.1,seed_=1):
    """one snake"""
    t=_T(x)/x;return _nm(_bp(_wn(x),3200,9500)*np.sin(pi*t**.55)**1.3*(.75+.25*np.sin(6.283*38*_T(x)))*_slow(x,20,.55,seed_)+.25*_bp(_wn(x),1100,3000)*np.sin(pi*t)**2)
def hissbed(x,seed_=5):
    """very many of them, near and far"""
    n=int(x*_SR);y=np.zeros((2,n+2*_SR));r=np.random.default_rng(seed_)
    for k in range(int(x*4.5)+2):q=hiss(r.uniform(.6,1.5),k);i=int(r.uniform(-.3,x)*_SR);i=max(i,0);p=r.random();g=r.uniform(.15,1)**1.6;y[0,i:i+len(q)]+=q[:y.shape[1]-i]*g*(1-p);y[1,i:i+len(q)]+=q[:y.shape[1]-i]*g*p
    return _nm(y[:,:n])
def slither(x,seed_=6):
    """scales over a smooth floor"""
    r=np.random.default_rng(seed_);y=np.stack([_bp(r.standard_normal(int(x*_SR)),700,4200)*(_slow(x,7,.1,seed_+i)*.6+_slow(x,23,0,seed_+9+i)**2*.7) for i in(0,1)]);return _nm(y+.4*np.stack([_lp(r.standard_normal(int(x*_SR)),240)*_slow(x,3,.3,seed_+20+i)*2 for i in(0,1)]))
def scream(f0=620,x=.8,seed_=0):
    """a far, frightened cry (no words)"""
    t=_T(x);f=f0*(1+.32*np.sin(pi*np.clip(t/x,0,1)**.6))*(1+.018*np.sin(6.283*6.5*t));ph=np.cumsum(f)/_SR;v=sum(np.sin(6.283*ph*k)/k**1.1 for k in range(1,9));return _nm(_bp(v+.25*_wn(x),500,3300,1)*np.sin(pi*np.clip(t/x,0,1)**.7)**.9)
def panic(x,seed_=3):
    """a crowd runs: many feet, shouting far away, echo of the hall"""
    n=int(x*_SR);r=np.random.default_rng(seed_);y=np.zeros((2,n+3*_SR));c=_S.crowd(x,seed_,420,2300);y[:,:n]+=c*.9
    for k in range(int(x*11)):q=_S.step();i=int(r.uniform(0,x)*_SR);p=r.random();g=r.uniform(.08,.45);y[0,i:i+len(q)]+=q*g*(1-p);y[1,i:i+len(q)]+=q*g*p
    for k in range(int(x*1.2)+1):q=scream(r.uniform(430,900),r.uniform(.4,.9),k);i=int(r.uniform(0,x)*_SR);p=r.random();g=r.uniform(.08,.26);y[0,i:i+len(q)]+=q*g*(1-p);y[1,i:i+len(q)]+=q*g*p
    return _nm(_S.rev(y[:,:n],'hall',.35))
def magic(x=3.2):
    """the voice of the stone: glass, a deep warm tone, light that rises"""
    t=_T(x);b=sum(a*np.sin(6.283*f*t+1.3*np.sin(6.283*.7*t+f))*np.exp(-t*d) for f,a,d in((196,1,.8),(293.7,.7,.9),(392,.5,1.),(587.3,.35,1.2),(98,.9,.7)));g=sum(a*np.sin(6.283*f*t)*np.exp(-np.maximum(t-s_,0)*3.2)*(t>s_)*np.minimum(1,np.maximum(t-s_,0)/.01) for f,a,s_ in((1174.7,.30,.0),(1568,.26,.16),(1760,.24,.32),(2349,.2,.5),(3136,.15,.72)));return _nm(_S.rev((b*np.minimum(1,t/.25)+g+.06*_bp(_wn(x),5000,11000)*np.exp(-t*1.3)),'hall',.5))
def shimmer(x):t=_T(x);return _nm(sum(a*np.sin(6.283*f*t+.8*np.sin(6.283*.5*t+f))*_slow(x,1.2,.4,int(f)) for f,a in((196,1.),(293.7,.6),(587.3,.25),(1174.7,.10))))
def bowsound(x=1.6):
    """thousands of bodies go down together: soft, heavy"""
    t=_T(x)/x;return _nm(slither(x,12)[0]*np.sin(pi*t**.7)**1.5*.8+_lp(_wn(x),140)*4*np.sin(pi*t)**2)
H1,H2,H3=(lambda:hiss(.9,1)),(lambda:hiss(1.3,2)),(lambda:hiss(.6,3))
_S.AMB.update(mall=[(lambda x:_S.hum(x,120),.010),(lambda x:_S.crowd(x,5,260,1100),.030)],mall_dar=[(hissbed,.13),(slither,.095),(panic,.15),(lambda x:_S.rumble(x,41),.070)],mall_saanp=[(hissbed,.155),(slither,.13),(lambda x:_S.rumble(x,38),.055)],chup=[],mani=[(shimmer,.030)],shaam=[(lambda x:_S.wind(x,4,120,520),.060),(_S.traffic,.030)],jhaadi=[(lambda x:_S.wind(x,12,200,900),.035),(lambda x:_S.birds(x,6,.8),.030)])
def amb(key,f):f.amb=key;return f
def SHINEBACK(X,Y,r=60,v=1.):
    """the stone shines from in front of him: light around his dark outline"""
    def f(im,t,u,T_,key):return SHINE(X*W,Y*H,r,v,1.2,.8)(im,t)
    f.fx='SHINEBACK';return f
def FLY(X,Y,vx=.10,n=3,col=(40,120,235)):
    """butterflies"""
    r=np.random.default_rng(6).random((n,3))
    def f(im,t,u,T_,key):
        L=np.zeros((H,W,4),np.uint8)
        for a,b,c in r:
            x=(X+a*.3+vx*t+.012*sin(t*3+a*9))*W;y=(Y+b*.25+.02*sin(t*4.3+c*9))*H;w=W*.008*(.8+c);k=abs(sin(t*17+a*6))*.8+.2
            for sg in(-1,1):cv2.ellipse(L,(int((x+sg*w*.55*k)*16),int((y-w*.2)*16)),(int(w*.62*k*16),int(w*.72*16)),sg*24,0,360,(20,24,40,255),-1,cv2.LINE_AA,4);cv2.ellipse(L,(int((x+sg*w*.55*k)*16),int((y-w*.2)*16)),(int(w*.46*k*16),int(w*.55*16)),sg*24,0,360,tuple(int(q) for q in col)+(255,),-1,cv2.LINE_AA,4)
            cv2.line(L,(int(x*16),int((y-w*.6)*16)),(int(x*16),int((y+w*.55)*16)),(20,20,30,255),max(1,int(w*.16)),cv2.LINE_AA,4)
        q=L.astype(f32);return im*(1-q[...,3:]/255)+q[...,:3]
    f.fx='FLY';return f
_S.AMB['mall_ruka']=[(lambda x:_S.rumble(x,34),.05)]
def APPEAR(item,at=0.,until=99.):
    """an item that is there only between these seconds"""
    def f(im,t,u,T_,key,view=None):
        if not at<=t<until:return im
        return item(im,t,u,T_,key,view) if getattr(item,'view',0) else item(im,t,u,T_,key)
    f.view=True;f.actor=getattr(item,'actor','');return f
_LF=np.random.default_rng(12).random((14,5))
def LEAVES(X,Y,v=1.):
    """leaves fall from a shaken bush"""
    def f(im,t,u,T_,key):
        L=np.zeros((H,W,4),np.uint8)
        for a,b,c,d,e in _LF:
            q=t-b*1.2
            if q<0:continue
            x=(X+(a-.5)*.42+.03*sin(q*3+e*6))*W;y=(Y-.12+c*.2+.10*q+.10*q*q)*H;an=e*6+q*3*(d-.5)*4;w=W*(.007+.006*d);k=abs(cos(q*4+e*6))*.7+.3;cv2.ellipse(L,(int(x*16),int(y*16)),(int(w*16),int(w*.45*k*16)),np.degrees(an),0,360,(16,40,24,255),-1,cv2.LINE_AA,4);cv2.ellipse(L,(int(x*16),int(y*16)),(int(w*.78*16),int(w*.30*k*16)),np.degrees(an),0,360,(52+20*int(e>.5),134,96+60*int(e>.6),255),-1,cv2.LINE_AA,4)
        q=L.astype(f32);return im*(1-q[...,3:]/255)+q[...,:3]
    f.fx='LEAVES';return f
def MANIEYE(name='mani_face',X=.5,Y=.62,h=1.9,h2=2.15,look=0.):
    """Mani's face so close that the wet eyes fill the picture; they blink once"""
    def f(im,t,u,T_,key):
        e=ease(u);h_=h+(h2-h)*e;P=S[name];sh_,sw=P[0].shape[:2]
        def wob(x,y,t_):return x+3*sin(t_*2.1),y+5*sin(t_*2.6)+2*sin(t_*31)*(y>0)
        return O(name,X,Y+h_*.5,h_,shadow=0,breathe=0,warp=wob)(im,t,u,T_,key)
    f.actor=name;return f
_S.AMB['gali']=[(_S.traffic,.035),(lambda x:_S.birds(x,2,.6),.024),(lambda x:_S.crowd(x,8,300,1300),.012)]
def TURN(a,b,at):
    """the face changes at this second: item a before, item b after"""
    def f(im,t,*k,**q):return (a if t<at else b)(im,t,*k,**q)
    f.actor=a.actor;return f
