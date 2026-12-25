"""aur asar: chhaya, boondein, dhool, girti cheezein"""
from auto import *
def dap(a=.16,sc=3.2,sp=9.,col=(.80,.86,.92),y0=0.,seed=0,scr=True):
    """hilti hui pattiyon ki chhaya"""
    def f(o,t,c):
        n=scroll(FOG,.52*3.2/sc,.75*3.2/sc,t*sp+seed*77+18*sin(t*1.3),40+seed*31+10*sin(t*1.9)); m=ss(.46,.62,n)*a; m*=ss(y0-.05,y0+.15,np.arange(H//4,dtype=f32)/(H//4))[:,None]; m=cv2.resize(cv2.GaussianBlur(m,(0,0),1.5),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return o*(1-m)+o*f32(col)*.55*m
    return f
def drops(x,y,t0,n=26,sp=900,g=1900,r=7,seed=2,dirn=-pi/2,spread=1.3,col=(235,228,215),slow=1.,z=1.2,life=1.2):
    """boondein/kan uchhalna"""
    q=np.random.default_rng(seed); A=dirn+q.normal(0,spread*.5,n); V=sp*q.uniform(.35,1.,n); RR=r*q.uniform(.35,1.,n)
    def f(o,t,c):
        u=(t-t0)*slow
        if not 0<u<life: return o
        o=np.ascontiguousarray(np.clip(o,0,255).astype(f32)); k=1-ss(.7*life,life,u)
        for a,v,rr in zip(A,V,RR):
            px=x*W+cos(a)*v*u; py=y*H+sin(a)*v*u+.5*g*u*u; X,Y=proj(c,z,px,py)
            if 0<X<W and 0<Y<H: cv2.circle(o,(int(X*16),int(Y*16)),int(rr*16),tuple(float(v_)*(.75+.25*k) for v_ in col),-1,cv2.LINE_AA,4); cv2.circle(o,(int((X-rr*.3)*16),int((Y-rr*.3)*16)),int(rr*5),(255,255,255),-1,cv2.LINE_AA,4)
        return o
    return f
def fall(x0,x1,y0,t0,n=40,sp=150,r=2.4,seed=5,col=(150,175,195),a=.8,life=3.,z=1.2,spr=30):
    """dhool ya jung jhadna"""
    q=np.random.default_rng(seed); P_=q.random((n,5))
    def f(o,t,c):
        if t<t0: return o
        o=np.ascontiguousarray(o.astype(f32)); lay=np.zeros((H,W),np.uint8)
        for p in P_:
            u=t-t0-p[0]*.7
            if not 0<u<life: continue
            px=(x0+(x1-x0)*p[1])*W+spr*(p[2]-.5)*u*2+6*sin(u*5+p[3]*9); py=y0*H+sp*(.5+p[4])*u+190*u*u*(.3+p[2]); X,Y=proj(c,z,px,py)
            if 0<X<W and 0<Y<H: cv2.circle(lay,(int(X*16),int(Y*16)),int((.6+p[3])*r*16),int(255*a*(1-ss(.6*life,life,u))),-1,cv2.LINE_AA,4)
        m=lay.astype(f32)[...,None]/255; return o*(1-m)+f32(col)*m
    return f
def puff(x,y,t0,r=.16,col=(150,170,185),a=.5,life=1.6,z=1.2,up=.05):
    """dhool ka gubbar"""
    def f(o,t,c):
        u=(t-t0)/life
        if not 0<u<1: return o
        X,Y=proj(c,z,x*W,(y-up*u)*H); X/=4; Y/=4; xx,yy=np.meshgrid(np.arange(W//4,dtype=f32),np.arange(H//4,dtype=f32)); R_=r*W/4*(.35+.9*(1-(1-u)**2)); n=scroll(FOG,1.4,1.4,t*20,-t*12); d=np.sqrt(((xx-X)/R_)**2+((yy-Y)/(R_*.62))**2)+.55*(n-.5); m=(1-ss(.35,1.,d))*a*(1-u)**1.2*ss(0,.12,u); m=cv2.resize(m.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return o*(1-m)+f32(col)*m
    return f
def beam(x0,y0,x1,y1,w0=.03,w1=.14,col=(120,180,220),a=.13):
    """roshni ki dhaar mein dhool"""
    def f(o,t,c):
        q=8; X,Y=np.meshgrid(np.arange(W//q,dtype=f32)*q/W,np.arange(H//q,dtype=f32)*q/H); dx,dy=x1-x0,y1-y0; L=dx*dx+dy*dy; u=((X-x0)*dx+(Y-y0)*dy)/L; v=np.abs((X-x0)*dy-(Y-y0)*dx)/L**.5; w=w0+(w1-w0)*u; m=(1-ss(.6,1.,v/w))*ss(-.02,.08,u)*(1-ss(.6,1.05,u))*a*(.85+.15*noise1(t*1.3)); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return o+f32(col)*m
    return f
def lines_(x,y,t0,t1,n=26,seed=3,a=.35,r0=.30):
    """speed lines"""
    q=np.random.default_rng(seed); A=q.uniform(0,2*pi,n); B=q.uniform(.75,1.35,n)
    def f(o,t,c):
        if not t0<t<t1: return o
        lay=np.zeros((H//2,W//2),np.uint8); j=int(t*12)
        for i,(p,b) in enumerate(zip(A,B)):
            p=p+j*.37; r=r0*b*W/2; w=.008+.006*((i+j)%3); c0=np.array([x*W/2,y*H/2]); d0=np.array([cos(p),sin(p)*.7]); e=np.array([-sin(p),cos(p)*.7]); cv2.fillPoly(lay,[np.int32([c0+d0*r,c0+d0*W+e*w*W,c0+d0*W-e*w*W])],255,cv2.LINE_AA)
        m=cv2.resize(lay,(W,H)).astype(f32)[...,None]/255*a*sin(pi*seg(t,t0,t1))**.5; return o*(1-m)+f32([250,248,240])*m
    return f
def zoomjolt(s,t0,k=.10,r=.02):
    """ek jhatka"""
    oc=s.camera
    def cam(t): c=oc(t); q=t-t0; c.f*=1+k*ease(seg(t,t0-.04,t0+.12)); c.ty+=.010*spring(q,7,7) if q>0 else 0; c.r+=r*.3*spring(q,6,7) if q>0 else 0; return s.keep(c)
    s.camera=cam; return s
def layfade(s,nm,fn):
    """kisi layer ki paardarshita"""
    L=s.L[nm]; al=L.tex[...,3].copy() if L.tex.shape[2]==4 else None; old=L.paint
    def pt(tx,t):
        if old: old(tx,t)
        tx[...,3]=(al*float(np.clip(fn(t),0,1))).astype(np.uint8)
    L.paint=pt
def blob(im,q,col): return im
def shard_quad(p,quad): return cv2.getPerspectiveTransform(f32(quad),f32([[0,0],[1,0],[1,1],[0,1]]))
def inphoto(s,quad,fn,lay='bg'):
    """photo ke andar hi kuch badalna. quad: 4 kone (hisse), fn(img[h,w,3] float, u,v grid, t)->img"""
    q=f32(quad)*[W,H]; x0,y0=np.floor(q.min(0)).astype(int); x1,y1=np.ceil(q.max(0)).astype(int); x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1); P_=cv2.getPerspectiveTransform(q.astype(f32),f32([[0,0],[1,0],[1,1],[0,1]])); X,Y=np.meshgrid(np.arange(x0,x1,dtype=f32),np.arange(y0,y1,dtype=f32)); w=P_[2,0]*X+P_[2,1]*Y+P_[2,2]; U=((P_[0,0]*X+P_[0,1]*Y+P_[0,2])/w).astype(f32); V=((P_[1,0]*X+P_[1,1]*Y+P_[1,2])/w).astype(f32); m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillConvexPoly(m,np.int32(q-[x0,y0]),255,cv2.LINE_AA); m=cv2.GaussianBlur(m.astype(f32)/255,(0,0),1.)[...,None]; L=s.L[lay]; old=L.paint; src=L.tex[y0:y1,x0:x1,:3].copy()
    def pt(tx,t):
        if old: old(tx,t)
        a=tx[y0:y1,x0:x1,:3].astype(f32); b=fn(a,U,V,t,X,Y,x0,y0); tx[y0:y1,x0:x1,:3]=np.clip(a*(1-m)+b*m,0,255).astype(np.uint8)
    L.paint=pt
def develop(t0,t1,col=(34,30,16),wob=0.):
    """photo ka dheere-dheere ubharna"""
    def f(a,U,V,t,X,Y,x0,y0):
        k=ease(seg(t,t0,t1)); n=cv2.resize(FOG,(a.shape[1],a.shape[0])); m=np.clip((k*1.6-n*.6)/.45,0,1)[...,None]; g=a.mean(2,keepdims=True); b=g*(1-m*.6)+a*m*.6 if k<.8 else g*(1-(.48+(k-.8)*2.6))+a*(.48+(k-.8)*2.6); return f32(col)*(1-m)+b*m
    return f
def ripple(amp=7,t0=0,t1=99,sp=1.):
    def f(a,U,V,t,X,Y,x0,y0):
        k=amp*ss(t0,t0+.4,t)*(1-ss(t1-.5,t1,t)); r=np.sqrt((U-.5)**2+(V-.5)**2); w=k*np.sin(r*26-t*7*sp)*(1-ss(.35,.72,r)); return cv2.remap(a,(X-x0+w*(U-.5)*3).astype(f32),(Y-y0+w*(V-.5)*3).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return f
def eyesglow(s,pts,fn,r=16,col=(235,235,225),z=None):
    """parchhai ki aankhein"""
    def f(o,t,c):
        k=fn(t)
        for x,y in pts: X,Y=proj(c,z or s.zat(x*W,y*H),x*W,y*H); o=add_glow(o,X,Y,r*c.f,col,.5*k); o=add_glow(o,X,Y,r*3.2*c.f,col,.16*k)
        return o
    s.post.append(f)
def wetfloor(y0=.55,a=.10):
    def f(o,t,c):
        n=scroll(FOG2,2.6,7.,t*30,t*8); m=(ss(.58,.75,n)*a*ss(y0,y0+.2,np.arange(H//4,dtype=f32)/(H//4))[:,None]); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return o+m*f32([235,225,210])
    return f
def Rl(x,y,r,a,ry=None):
    """ek gol jagah ko ghumana (chaabi, kalai)"""
    px,py=K(x,y); ry=ry or r
    def f(X,Y,t): w=1-ss(.45,1.,np.sqrt(((X-px)/r)**2+((Y-py)/ry)**2)); return rot_about(X,Y,px,py,a(t),w)
    return f
def Sc(x,y,rx,ry,k,oy=0.):
    """ek jagah ko bada/chhota karna. k(t) = 1 + ..."""
    px,py=K(x,y)
    def f(X,Y,t): w=1-ss(.55,1.,np.sqrt(((X-px)/(rx*W))**2+((Y-py)/(ry*H))**2)); q=1/k(t)-1; return w*(X-px)*q,w*(Y-py-oy*H)*q
    return f
def sky(y0,y1,sp=9.,bob=2.):
    """badal sarakna: y0 ke upar poora, y1 tak khatam"""
    return lambda X,Y,t:((1-ss(y0*H,y1*H,Y))*sp*(t-2.)*-1,(1-ss(y0*H,y1*H,Y))*bob*np.sin(t*.5+X*.003))
def birds(x,y,t0=0.,n=7,sp=(95,-14),size=11,col=(60,50,48),seed=4,z=.4):
    q=np.random.default_rng(seed); P_=q.normal(0,1,(n,2))*[70,30]; ph=q.random(n)*6
    def f(o,t,c):
        o=np.ascontiguousarray(np.clip(o,0,255).astype(np.uint8)); u=t-t0
        for (a,b),p in zip(P_,ph):
            X,Y=proj(c,z,x*W+a+sp[0]*u,y*H+b+sp[1]*u+6*sin(u*1.3+p)); w=sin(u*11+p)*.7+.15; s_=size*(.75+.4*(p%1)); pts=np.float32([[-s_,-s_*w],[-s_*.45,-s_*w*.35-1.5],[0,1.5],[s_*.45,-s_*w*.35-1.5],[s_,-s_*w]])+[X,Y]; cv2.polylines(o,[np.int32(pts*16)],False,col,2,cv2.LINE_AA,4)
        return o.astype(f32)
    return f
def sunrise(s,nm,x0,x1,yt,yh,t0,t1,slope=0.):
    """kaanch mein lakeer ke upar sooraj ka ugna. hisse mein; yh = lakeer"""
    a,b,c_,d_=int(yt*H),int(yh*H),int(x0*W),int(x1*W); L=s.L[nm]; src=L.tex[a:b,c_:d_,:3].copy(); h=b-a
    def pt(tx,t):
        k=ease(seg(t,t0,t1)); off=int(round((1-k)*h))
        if off<=0: return
        q=src.copy(); q[off:]=src[:h-off]; q[:off]=src[:1]; X=np.arange(d_-c_); e=(ss(0,12,X)*(1-ss(d_-c_-12,d_-c_,X)))[None,:,None]; g=np.linspace(0,1,h)[:,None,None]; tx[a:b,c_:d_,:3]=(tx[a:b,c_:d_,:3]*(1-e)+q*e).astype(np.uint8)
    paint_(s,nm,pt)
def paint_(s,nm,fn):
    old=s.L[nm].paint
    def f(tx,t):
        if old: old(tx,t)
        fn(tx,t)
    s.L[nm].paint=f
def lightdim(s,t0,t1,col=(1.05,1.,.86),k=.8):
    """lamp ka peela dabna"""
    c1=f32(col)*k; s.post.append(lambda o,t,c:o*(1-(1-c1)*ease(seg(t,t0,t1))))
def campath(s,pts,eas=ease):
    """camera kai jagah rukta hua: [(t,Cam)]"""
    def cam(t):
        i=max(j for j,(a,_) in enumerate(pts) if t>=a-1e-6) if t>=pts[0][0] else 0
        if i+1>=len(pts): c=Cam(**pts[-1][1].__dict__)
        else: a,p=pts[i]; b,q=pts[i+1]; c=lerp(p,q,eas(seg(t,a,b)))
        return s.keep(shake(c,t+s.seed*3.1,s.hh))
    s.camera=cam; return s
def sprite(n,mask=None,flip=False,x0=0,y0=0,x1=1,y1=1):
    p=Pic(n); f=f'/home/user/film/c/{n}_m.npz'; m=mask(p) if mask else cv2.resize(np.load(f)['p'].astype(f32)/255,(W,H)); o=np.dstack([p.im.astype(f32),cv2.GaussianBlur(m.astype(f32),(0,0),1.)*255]); o=o[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]
    return o[:,::-1] if flip else o
def put(s,nm,sp,fn,mask=None,grade=None):
    """sprite ko layer ke texture mein milana. fn(t)->(x,y,scale,alpha); x,y pixel upar-baayan"""
    h,w=sp.shape[:2]; al=sp[...,3:]/255; col=sp[...,:3] if grade is None else grade(sp[...,:3]); pm=np.dstack([col*al,al]).astype(f32)
    def pt(tx,t):
        x,y,k,a=fn(t)
        if a<=.003: return
        A=f32([[k,0,x],[0,k,y]]); q=cv2.warpAffine(pm,A,(W,H),flags=cv2.INTER_LINEAR); m=q[...,3:]*a; 
        if mask is not None: m=m*mask[...,None]; q3=q[...,:3]*a*mask[...,None]
        else: q3=q[...,:3]*a
        tx[...,:3]=np.clip(tx[...,:3]*(1-m)+q3,0,255).astype(np.uint8)
    paint_(s,nm,pt)
def tealsun(s,nm,x,y,r,t0,t1,a=.95,ln=3.2,tilt=0.,rays=False,hold=None):
    """kaanch mein teal ugta sooraj: pehle lakeer, phir aadha gola"""
    S_=4; w=int(r*ln*1.15); h=int(r*1.35); q=np.zeros((2*h*S_,2*w*S_),np.uint8); cx,cy=w*S_,int(h*1.5*S_); L0=np.zeros_like(q); cv2.line(L0,(int(cx-r*ln*S_),cy),(int(cx+r*ln*S_),cy),255,max(2,int(r*.09*S_)),cv2.LINE_AA); L0=cv2.resize(L0,(2*w,2*h),interpolation=cv2.INTER_AREA).astype(f32)/255; X=np.abs(np.arange(2*w)-w)/(r*ln); L0*=(1-ss(.35,1.,X))[None]; D=np.zeros_like(q); cv2.circle(D,(cx,cy),int(r*S_),255,-1,cv2.LINE_AA); D=cv2.resize(D,(2*w,2*h),interpolation=cv2.INTER_AREA).astype(f32)/255; hy=int(h*1.5); x0,y0=int(x*W-w),int(y*H-hy); L=s.L[nm]; al=L.tex[y0:y0+2*h,x0:x0+2*w,3:].astype(f32)/255 if L.tex.shape[2]==4 else 1.
    def pt(tx,t):
        k=ease(seg(t,t0,t0+(t1-t0)*.45)); u=ease(seg(t,t0+(t1-t0)*.35,t1)); g=(hold(t) if hold else 1.)*a
        if k<=0: return
        off=int((1-u)*r*1.05); d=np.zeros_like(D); d[off:]=D[:D.shape[0]-off] if off else D; d[hy:]=0; Xm=(X<=k*1.02)[None]; m=np.clip(np.maximum(L0*Xm,d*(u>0)),0,1); gl=cv2.GaussianBlur(m,(0,0),max(2.,r*.35)); p=tx[y0:y0+2*h,x0:x0+2*w,:3].astype(f32); A=(m*g)[...,None]*al; p=p*(1-A)+f32([205,212,120])*A+(gl*.55*g)[...,None]*al*f32([150,140,50]); tx[y0:y0+2*h,x0:x0+2*w,:3]=np.clip(p,0,255).astype(np.uint8)
    paint_(s,nm,pt)
def twinkle(s,x0,y0,x1,y1,n=16,seed=3,a=.55,r=13,thr=150):
    """door sheher ki battiyon ka timtimana"""
    im=s.p.im.astype(f32); g=cv2.GaussianBlur(im.max(2),(0,0),2.); A,B,C,D=int(y0*H),int(y1*H),int(x0*W),int(x1*W); q=g[A:B,C:D]; mx=(q==cv2.dilate(q,np.ones((25,25))))&(q>thr); ys,xs=np.where(mx); R_=np.random.default_rng(seed)
    if not len(ys): return lambda o,t,c:o
    i=R_.permutation(len(ys))[:n]; P_=[(xs[j]+C,ys[j]+A,R_.random()*9,R_.uniform(.8,2.6),np.clip(im[ys[j]+A,xs[j]+C]*1.05+20,0,255)) for j in i]; Z_=[s.zat(p[0],p[1]) for p in P_]
    def f(o,t,c):
        for (x,y,ph,w,col),z in zip(P_,Z_):
            X,Y=proj(c,z,x,y)
            if 0<X<W and 0<Y<H: k=.5+.5*sin(t*w*2+ph); o=add_glow(o,X,Y,r*c.f,col,a*k*k)
        return o
    return f
def darkfog(cx,cy,rx,ry,a=.8,col=(10,8,6),sp=16,grow=None):
    """ghana hota andhera"""
    X,Y=np.meshgrid(np.arange(W//4,dtype=f32)/(W//4),np.arange(H//4,dtype=f32)/(H//4))
    def f(o,t,c):
        u,v=proj(c,.5,cx*W,cy*H); k=grow(t) if grow else 1.; d_=np.sqrt(((X-u/W)/(rx*c.f*k+1e-3))**2+((Y-v/H)/(ry*c.f*k+1e-3))**2); n=scroll(FOG,1.4,1.4,t*sp,-t*sp*.5); m=np.clip((1-ss(.25,1.,d_+.55*(n-.5)))*a,0,1); m=cv2.resize(m.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return o*(1-m)+f32(col)*m
    return f
class Card:
    """kaala parda: bina tasveer wale shot. fn(t)->float img"""
    def __init__(s,fn,grain=True): s.fn=fn; s.F=[]; s.g=grain; s.r=np.random.default_rng(5).normal(0,1.5,(H//2+40,W//2+40)).astype(f32)
    def __call__(s,t,k):
        o=s.fn(t)
        if s.g: a,b=(k*37)%40,(k*23)%40; o=o+cv2.resize(s.r[a:a+H//2,b:b+W//2],(W,H),interpolation=cv2.INTER_LINEAR)[...,None]
        return np.clip(o,0,255).astype(np.uint8)
def textmask(tx,size,y,track=0.,x=None,font='mukta6'):
    from PIL import Image,ImageDraw,ImageFont
    F=ImageFont.truetype(f'/home/user/film/font/{font}.ttf',size); im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); w=sum(F.getlength(c)+track for c in tx)-track; X=(W-w)/2 if x is None else x
    for c in tx: d.text((X,y),c,font=F,fill=255,anchor='lm'); X+=F.getlength(c)+track
    return np.asarray(im).astype(f32)/255
