"""Aryan film engine: har tasveer ko parton mein todkar, gehraai ke saath camera, chehra, baal, haath, roshni aur dhundh hilata hai"""
import cv2,numpy as np,json,os,math,functools
from math import sin,cos,pi,exp
W,H,FPS=1920,1080,24; G=8; f32=np.float32
R=np.random.default_rng(7)
gx,gy=np.meshgrid((np.arange(W//G+1)*G).astype(f32),(np.arange(H//G+1)*G).astype(f32))
def full(a): # grid -> full size (kinare tak sahi)
    h,w=a.shape[:2]; M=f32([[G,0,0],[0,G,0]]); return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def ss(a,b,x): t=np.clip((x-a)/(b-a+1e-9),0,1); return t*t*(3-2*t)
def ease(u): u=min(1.,max(0.,u)); return u*u*(3-2*u)
def seg(t,a,b): return min(1.,max(0.,(t-a)/(b-a)))
def back(u,k=1.6): u=min(1.,max(0.,u))-1; return u*u*((k+1)*u+k)+1       # thoda aage jaakar rukna
def spring(t,f=2.2,d=4.): return exp(-d*t)*cos(2*pi*f*t) if t>=0 else 0.
def noise1(t,s=0.): return (sin(t*1.7+s)+.6*sin(t*2.9+s*2.1)+.35*sin(t*5.3+s*3.7))/1.95
def tile_noise(n,oct_=5,seed=1,base=3):
    r=np.random.default_rng(seed); o=np.zeros((n,n),f32); a=1.
    for k in range(oct_):
        m=base*2**k; g=r.random((m,m)).astype(f32); g=np.pad(g,2,'wrap'); q=cv2.resize(g,None,fx=n/m,fy=n/m,interpolation=cv2.INTER_CUBIC); p=int(2*n/m); o+=a*q[p:p+n,p:p+n]; a*=.55
    o-=o.min(); return o/o.max()
FOG=tile_noise(512,5,3); FOG2=tile_noise(512,5,8)
def scroll(N,sx,sy,ox,oy,w=W//4,h=H//4):
    """dohrane wala noise, quarter size"""
    x=(np.arange(w)*sx+ox)%512; y=(np.arange(h)*sy+oy)%512; X,Y=np.meshgrid(x.astype(f32),y.astype(f32)); return cv2.remap(N,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
VIG=(1-.34*np.clip((((gx/W-.5)/.62)**2+((gy/H-.5)/.60)**2)-.35,0,1.4)); VIG=full(VIG.astype(f32))[...,None]
GR=[R.normal(0,2.1,(H//2,W//2)).astype(f32) for _ in range(6)]
# ---------------------------------------------------------------- tasveer
UL=[33,246,161,160,159,158,157,173,133];LL=[33,7,163,144,145,153,154,155,133];UR=[263,466,388,387,386,385,384,398,362];LR=[263,249,390,373,374,380,381,382,362]
MOUT=[61,185,40,39,37,0,267,269,270,409,291,375,321,405,314,17,84,181,91,146];MIN=[78,191,80,81,82,13,312,311,310,415,308,324,318,402,317,14,87,178,88,95]
OVAL=[10,338,297,332,284,251,389,356,454,323,361,288,397,365,379,378,400,377,152,148,176,149,150,136,172,58,132,93,234,127,162,21,54,103,67,109]
LM=json.load(open('/home/user/film/lm.json'))
class Face:
    def __init__(s,p,img):
        s.p=p; o=p[OVAL]; s.c=o.mean(0); s.rx=np.ptp(o[:,0])/2; s.ry=np.ptp(o[:,1])/2; s.sz=(s.rx+s.ry)/2; s.chin=p[152]; s.top=p[10]
        a=p[263]-p[33]; s.roll=math.atan2(a[1],a[0]); s.yaw0=(p[1][0]-s.c[0])/max(1,s.rx)
        s.eyes=[s._eye(img,p[u],p[l],p[i] if len(p)>470 else p[u].mean(0)) for u,l,i in((UL,LL,468),(UR,LR,473))]
        m=p[MOUT]; s.mc=(p[13]+p[14])/2; s.mw=np.hypot(*(p[61]-p[291]))/2; s.mh=np.hypot(*(p[0]-p[17]))/2; s.mopen=np.hypot(*(p[13]-p[14]))
    def _eye(s,img,u,l,ic):
        """aankh ki asli aakriti: khaal se alag rang wala hissa"""
        c=(u[0]+u[-1])/2; w=np.hypot(*(u[0]-u[-1])); x0=int(max(0,c[0]-w*.95)); x1=int(min(W,c[0]+w*.95)); y0=int(max(0,c[1]-w*.62)); y1=int(min(H,c[1]+w*.62))
        if x1-x0<8 or y1-y0<8: return None
        q=img[y0:y1,x0:x1].astype(f32); X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1))
        e=((X-ic[0]*.4-c[0]*.6)/(w*.86))**2+((Y-c[1]-w*.05)/(w*.50))**2
        sk=np.median(np.concatenate([img[int(np.clip(c[1]+w*dy,0,H-1)),int(np.clip(c[0]+w*dx,0,W-1))][None] for dy in(.62,.7,.78) for dx in(-.25,-.1,.1,.25)]).astype(f32),0)
        d=np.abs(q-sk).max(2); m=((d>34)&(e<1)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
        n,L,st,_=cv2.connectedComponentsWithStats(m); 
        if n<2: return None
        iy=int(np.clip(ic[1]-y0,0,m.shape[0]-1)); ix=int(np.clip(ic[0]-x0,0,m.shape[1]-1)); j=L[iy,ix] or 1+int(np.argmax(st[1:,4])); m=(L==j).astype(np.uint8)
        m=cv2.dilate(m,np.ones((3,3),np.uint8),iterations=2); cols=np.where(m.any(0))[0]
        if len(cols)<6: return None
        top=np.array([np.argmax(m[:,k]) for k in cols],f32); bot=np.array([m.shape[0]-1-np.argmax(m[::-1,k]) for k in cols],f32)
        # chikna karna
        xx=(cols-cols.mean())/(np.ptp(cols)/2+1e-6); top=np.polyval(np.polyfit(xx,top,4),xx); bot=np.polyval(np.polyfit(xx,bot,4),xx)
        hh=float((bot-top).max()); 
        if hh<w*.12: return None
        # aankh ke khule hisse ka sahi mask: safed hisse ka hull (palak aur baal bahar)
        wn=q.min(2); r_=((X-ic[0])/(w*.75))**2+((Y-ic[1])/(w*.45))**2<1; wh=((wn>.74*np.percentile(wn[r_],96))&r_&(wn>np.percentile(sk,0)*1.18)).astype(np.uint8); wh=cv2.morphologyEx(wh,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,L,st,_=cv2.connectedComponentsWithStats(wh); dt=None
        if n>1:
            ks=[i for i in range(1,n) if st[i,4]>max(12,.10*st[1:,4].max())]; pt=cv2.findNonZero(np.isin(L,ks).astype(np.uint8)); hu=cv2.convexHull(pt); ar=cv2.contourArea(hu)
            if ar>.10*w*w*.5 and hu[:,0,0].min()<ic[0]-x0-w*.06 and hu[:,0,0].max()>ic[0]-x0+w*.06:
                z=np.zeros(wn.shape,np.uint8); cv2.fillConvexPoly(z,hu,1); dt=cv2.distanceTransform(np.pad(z,1),2,5)[1:-1,1:-1]
                W_=np.isin(L,ks).astype(np.uint8); W_=cv2.erode(W_,np.ones((3,3),np.uint8)); I=((z>0)&(cv2.dilate(W_,np.ones((3,3),np.uint8))==0)).astype(np.uint8); I=cv2.morphologyEx(I,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(max(3,int(w*.05)|1),)*2)); m_,l2,s2,_=cv2.connectedComponentsWithStats(I)
                if m_>1:
                    j=1+int(np.argmax([s2[i,4]*np.exp(-((s2[i,0]+s2[i,2]/2-ic[0]+x0)/(w*.2))**2) for i in range(1,m_)])); I=(l2==j).astype(np.uint8); hi=cv2.convexHull(cv2.findNonZero(I)); bw=s2[j,2]
                    if .16*w<bw<.72*w: I=np.zeros_like(I); cv2.fillConvexPoly(I,hi,1); dt=(dt,cv2.dilate(I,np.ones((3,3),np.uint8)).astype(f32),W_.astype(f32),z.astype(f32))
        return dict(dt=dt,dx0=x0,dy0=y0,x=cols+x0,top=top+y0,bot=bot+y0,h=hh,w=float(np.ptp(cols)),ic=ic,skin=sk,c=np.array([cols.mean()+x0,((top+bot)/2).mean()+y0]))
class Pic:
    """ek shot ki tasveer aur uske part"""
    def __init__(s,n,fg=.42,cache='/home/user/film/c/'):
        s.n=n; s.im=cv2.imread(f'/home/user/film/u/{n}.jpg'); s.im=cv2.resize(s.im,(W,H)) if s.im.shape[:2]!=(H,W) else s.im
        f=f'{cache}{n}.npz'
        if not os.path.exists(f):
            import prep; os.makedirs(cache,exist_ok=True); d=prep.depth(s.im); np.savez_compressed(f,d=(d*255).astype(np.uint8))
        s.d=np.load(f)['d'].astype(f32)/255
        s.faces=[Face(np.array(p,f32)[:,:2]*[W,H],s.im) for p in LM.get(str(n),[])]
    def mask_depth(s,t,soft=.06): return ss(t-soft,t+soft,s.d)
    def part(s,name,fn):
        """bana hua part disk se, warna fn se"""
        f=f'/home/user/film/c/{s.n}_{name}.png' if name in('hl','hr') or not getattr(s,'tg','') else f'/home/user/film/c/{s.n}-{s.tg}_{name}.png'
        if not os.path.exists(f): m=fn(); q=f[:-4]+f'.{os.getpid()}.tmp.png'; cv2.imwrite(q,(np.clip(m,0,1)*255).astype(np.uint8) if m.ndim==2 else m); os.replace(q,f)
        r=cv2.imread(f,-1); return r.astype(f32)/255 if r.ndim==2 else r
    def sam(s):
        import prep
        if not hasattr(s,'_sam'): s._sam=prep.Sam(s.im,s.n)
        return s._sam
    def split(s,masks):
        """masks: paas se door. Har mask ke peeche ki jagah bharkar layers deta hai: [bg,...,sabse paas]"""
        import prep; ly=[]; im=s.im; tag=[k for k,_ in masks]; cur=s.im
        for k,m in masks:
            m=np.clip(m,0,1); a=cv2.GaussianBlur(m,(0,0),1.1); ly.append(np.dstack([cur,(a*255).astype(np.uint8)]))
            hole=cv2.dilate((m>.04).astype(np.uint8),np.ones((25,25),np.uint8)).astype(f32); base=cur
            cur=s.part('fill_'+k,lambda:prep.lama(base,hole))
        ly.append(np.dstack([cur,np.full((H,W),255,np.uint8)])); return ly[::-1]
# ---------------------------------------------------------------- hilne ke niyam. Sab source pixel mein: x,y -> hatav
def rot_about(x,y,px,py,a,w=1.):
    c,s=cos(a),sin(a); X=x-px; Y=y-py; return w*(X*c+Y*s-X),w*(-X*s+Y*c-Y)   # ulta map
class Def:
    def __init__(s): s.f=[]
    def add(s,fn): s.f.append(fn); return s
    def __call__(s,x,y,t):
        dx=np.zeros_like(x);dy=np.zeros_like(y)
        for fn in s.f: a,b=fn(x+dx,y+dy,t); dx=dx+a;dy=dy+b
        return dx,dy
def breath(cy,amp=5.,per=3.2,ph=0.,top=None,cx=None,wide=500):
    """saans: chhati aur kandhe upar-neeche"""
    def f(x,y,t):
        b=.5-.5*cos(2*pi*(t/per)+ph); w=ss(cy-240,cy+60,y); dx=0*x if cx is None else (x-cx)*(-.008)*b*np.exp(-((y-cy)/260)**2); return dx,amp*b*w
    return f
def head(face,rot=lambda t:0.,yaw=lambda t:0.,pitch=lambda t:0.,neck=None,size=1.):
    """sir ghumana: gardan par ghoomna, aur chehre ki gehraai se mudna"""
    c=face.c; rx=face.rx*1.75*size; ry=face.ry*1.65*size; cy=c[1]-face.ry*.28; px,py=neck if neck is not None else (face.chin[0]*.5+c[0]*.5,face.chin[1]+face.ry*.35)
    def f(x,y,t):
        r=np.sqrt(((x-c[0])/rx)**2+((y-cy)/ry)**2); w=1-ss(.82,1.42,r); low=1-ss(face.chin[1]-face.ry*.12,face.chin[1]+face.ry*.75,y); w=w*low
        a,b=rot_about(x,y,px,py,rot(t),w); z=np.sqrt(np.clip(1-((x-c[0])/(face.rx*1.45))**2-((y-c[1])/(face.ry*1.5))**2,0,1)); return a-yaw(t)*face.rx*z*low,b-pitch(t)*face.ry*z*low
    return f
def hair(face,amp=7.,wind=1.,sp=1.6):
    """baal: jad par kam, sire par zyada"""
    c=face.c; 
    def f(x,y,t):
        X=(x-c[0])/face.rx; Y=(y-c[1])/face.ry; r=np.sqrt(X**2+Y**2); w=ss(.95,1.55,r)*(1-ss(1.95,2.5,r))*(1-ss(.35,1.0,Y))
        n=np.sin(t*sp*2.1+x*.012+y*.006)+.55*np.sin(t*sp*3.7+x*.021-y*.013+1.3)+.35*wind*np.sin(t*sp*.9); return -w*amp*n,-w*amp*.28*np.cos(t*sp*2.6+x*.015)
    return f
def pull(px,py,r,dx,dy,ry=None):
    """ek jagah ko naram khinchav (ungli, kandha, bhaunh, kapda)"""
    ry=ry or r
    def f(x,y,t): w=np.exp(-(((x-px)/r)**2+((y-py)/ry)**2)); return -w*(dx(t) if callable(dx) else dx),-w*(dy(t) if callable(dy) else dy)
    return f
def move(dx=lambda t:0.,dy=lambda t:0.,rot=None,piv=(0,0),sc=None):
    def f(x,y,t):
        a,b=(rot_about(x,y,piv[0],piv[1],rot(t)) if rot else (0*x,0*y))
        if sc: k=1/sc(t)-1; a=a+(x-piv[0])*k; b=b+(y-piv[1])*k
        return a-dx(t),b-dy(t)
    return f
def sway(mask_fn,amp=8.,sp=1.4,kx=.012,ky=.006):
    def f(x,y,t): w=mask_fn(x,y); n=np.sin(t*sp*2+x*kx+y*ky)+.5*np.sin(t*sp*3.3+x*kx*1.7+1); return -w*amp*n,-w*amp*.25*np.cos(t*sp*2.3+x*kx)
    return f
# ---------------------------------------------------------------- chehra (source tasveer par hi badla jata hai)
def blink_curve(t,times,d=.30):
    """0 khuli, 1 band"""
    v=0.
    for a in times:
        q=(t-a)/d
        if 0<q<1: v=max(v,ss(0,.34,q)*(1-ss(.46,1.,q)))
    return float(v)
def lids(tex,e,k):
    if e is None or k<.03: return
    x=e['x']; top=e['top']; bot=e['bot']; pad=int(e['h']*.35)+4; x0,x1=int(x[0]),int(x[-1])+1; y0=int(max(0,top.min()-pad)); y1=int(min(H,bot.max()+pad)); 
    if x1-x0<4: return
    Y=np.arange(y0,y1,dtype=f32)[:,None]; tp=top[None].astype(f32); bt=bot[None].astype(f32); xn=((x-x.mean())/(np.ptp(x)/2))[None].astype(f32); edge=np.clip((1.0-np.abs(xn))*8,0,1)
    close=bt-e['h']*.05*(1-xn**2); ln=tp+(close-tp)*k; q=tex[y0:y1,x0:x1,:3].astype(f32); base=e['skin']
    # upar ki khaal ka rang har column se, kaali lakeer aur baal hatakar
    rows=[np.clip((top-e['h']*v).astype(int),0,H-1) for v in(.16,.24,.32)]; c3=np.stack([tex[r,np.clip(x,0,W-1),:3].astype(f32) for r in rows]); w3=np.exp(-(np.abs(c3-base).max(2)/26)**2)[...,None]+1e-4; sk=((c3*w3).sum(0)+base*.35)/(w3.sum(0)+.35); sk=cv2.GaussianBlur(sk[None],(0,0),max(2.,e['w']*.12))
    d=e['h']*.09*min(1,k*3); m=np.clip(ln-Y+.5,0,1)*np.clip((Y-tp+d)/2.5+.5,0,1); full_=ss(.86,1.,k)*np.clip(bt+2.5-Y,0,1)*np.clip((Y-tp+d)/2.5+.5,0,1); m=np.maximum(m,full_)*edge; m=cv2.GaussianBlur(m,(0,0),.9)
    sh=(1-.12*np.clip(1-np.abs(ln-Y)/(e['h']*.45),0,1)-.05*np.clip(1-(Y-tp)/(e['h']*.3),0,1))[...,None]; q=q*(1-m[...,None])+sk*sh*m[...,None]
    th=max(2.4,e['h']*.085)*(.4+.6*(1-xn**2)); l=np.clip(th-np.abs(Y-ln)+.5,0,1)*edge; q=q*(1-l[...,None])+f32([26,20,30])*l[...,None]; tex[y0:y1,x0:x1,:3]=np.clip(q,0,255).astype(np.uint8)
def warp_patch(tex,cx,cy,rx,ry,fn):
    x0,x1=int(max(0,cx-rx)),int(min(W,cx+rx)); y0,y1=int(max(0,cy-ry)),int(min(H,cy+ry))
    if x1-x0<4 or y1-y0<4: return
    X,Y=np.meshgrid(np.arange(x0,x1,dtype=f32),np.arange(y0,y1,dtype=f32)); u=(X-cx)/rx; v=(Y-cy)/ry; dx,dy=fn(u,v); tex[y0:y1,x0:x1]=cv2.remap(tex[y0:y1,x0:x1],(X-x0+dx).astype(f32),(Y-y0+dy).astype(f32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def iris(tex,e,dx,dy):
    """putli ghumana: sirf palkon ke beech ka hissa hilta hai, palak nahi"""
    if e is None or abs(dx)+abs(dy)<.3: return
    if e.get('dt') is not None:
        w=e['w']; h=e['h']; dt=e['dt']; 
        if not isinstance(dt,tuple): return
        _,I,Wh,z=dt; hh,ww=z.shape; x0,y0=e['dx0'],e['dy0']; q0=tex[y0:y0+hh,x0:x0+ww]
        if q0.shape[:2]!=z.shape: return
        lm=(.065 if e.setdefault('tr',(np.where(I.any(1))[0][0]-np.where(z.any(1))[0][0])<max(2.5,.02*w)) else .11)*w; dx=float(np.clip(dx,-lm,lm)); dy=float(np.clip(dy,-.05*h,.018*h)); s_=max(2.,w*.07); q=q0[...,:3].astype(f32)
        if 'bw' not in e: e['bw']=cv2.GaussianBlur(Wh,(0,0),s_)+1e-3*cv2.GaussianBlur(Wh,(0,0),s_*3)+1e-6; e['ai']=cv2.GaussianBlur(I,(0,0),max(.7,w*.004)); e['ae']=cv2.GaussianBlur(cv2.dilate(I,np.ones((3,3),np.uint8),iterations=1+int(w*.008)),(0,0),max(.8,w*.006))*cv2.GaussianBlur(z,(0,0),.8); e['az']=cv2.GaussianBlur(cv2.dilate(z,np.ones((3,3),np.uint8)),(0,0),.8)
        fl=(cv2.GaussianBlur(q*Wh[...,None],(0,0),s_)+1e-3*cv2.GaussianBlur(q*Wh[...,None],(0,0),s_*3))/e['bw'][...,None]
        em=q+(fl-q)*e['ae'][...,None]; M=f32([[1,0,dx],[0,1,dy]]); qi=cv2.warpAffine(q,M,(ww,hh),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); ai=(cv2.warpAffine(e['ai'],M,(ww,hh),flags=cv2.INTER_LINEAR)*e['az'])[...,None]
        q0[...,:3]=np.clip(em+(qi-em)*ai,0,255).astype(np.uint8); return
    x,top,bot=e['x'],e['top'],e['bot']; h=e['h']; w=e['w']; lim=.12*w; dx=float(np.clip(dx,-lim,lim)); dy=float(np.clip(dy,-.10*h,.10*h)); ix,iy=e['ic']; r=max(h*.62,w*.30)
    x0,x1=int(max(0,x[0])),int(min(W,x[-1]+1)); y0,y1=int(max(0,top.min())),int(min(H,bot.max()+1))
    if x1-x0<6 or y1-y0<4: return
    X,Y=np.meshgrid(np.arange(x0,x1,dtype=np.float32),np.arange(y0,y1,dtype=np.float32)); tp=np.interp(X[0],x,top)[None]; bt=np.interp(X[0],x,bot)[None]; s_=max(2.,h*.16)
    if 'tl' not in e:
        g=tex[y0:y1,x0:x1,:3].astype(f32).mean(2); th=.5*np.percentile(g,82); n=x1-x0; tl=np.full(n,np.nan,f32)
        for i in range(n):
            a=int(max(0,tp[0,i]-y0)); c=np.where(g[a:,i]>th)[0]
            if len(c) and c[0]<h*.42: tl[i]=a+c[0]+y0
        ok=~np.isnan(tl); tl=np.interp(np.arange(n),np.where(ok)[0],tl[ok]) if ok.sum()>3 else tp[0].copy(); e['tl']=cv2.GaussianBlur(cv2.dilate(np.maximum(tl,tp[0]).astype(f32)[None],np.ones((1,2*max(2,int(w*.03))+1),np.uint8)),(0,0),max(1.,w*.015))
    tp=e['tl'] if e['tl'].shape==tp.shape else tp
    lidw=np.clip((Y-tp-h*.10)/s_,0,1)*np.clip((bt-Y-h*.03)/s_,0,1); u=(X-ix)/r; v=(Y-iy)/(h*.9); q=np.sqrt(u*u+v*v); f=(1-ss(.62,1.35,q))*lidw; ed=np.clip(np.minimum(X-x0,x1-1-X)/(w*.12),0,1); f=f*ed
    p=cv2.remap(tex[y0:y1,x0:x1],(X-x0-dx*f).astype(np.float32),(Y-y0-dy*f).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)[...,:3].astype(f32); o=tex[y0:y1,x0:x1,:3].astype(f32); k=ss(.72,.98,q)*(1-ss(h*.28,h*.5,Y-tp)); k=np.maximum(k,ss(1.,1.15,q)*(p.mean(2)<o.mean(2)-18))[...,None]; tex[y0:y1,x0:x1,:3]=np.clip(p*(1-k)+o*k,0,255).astype(np.uint8)
def mouth(tex,F,k):
    """k: 1 jaisa bana hai, 0 lagbhag band, 1.4 zyada khula"""
    if abs(k-1)<.02: return
    cx,cy=F.mc; r=F.mw*1.55; ry=max(F.mh*2.6,F.mopen*1.9)
    def f(u,v):
        w=(1-ss(.5,1.,np.abs(u)))*(1-ss(.55,1.,np.abs(v))); s_=1/np.clip(k,.18,2.)-1; return 0*u,v*ry*s_*w*np.exp(-(v*ry/(F.mopen*.75+3))**2*.5)
    warp_patch(tex,cx,cy,r,ry,f)
def brows(tex,F,up):
    for ids,sg in(([70,63,105,66,107],1),([336,296,334,293,300],-1)):
        c=F.p[ids].mean(0); w=np.ptp(F.p[ids][:,0]); warp_patch(tex,c[0],c[1],w*.95,w*.6,lambda u,v:(0*u,up*F.ry*(1-ss(.3,1.,np.sqrt(u*u+v*v)))))
# ---------------------------------------------------------------- camera
class Cam:
    """tx,ty tasveer ki chaudai ke hisse, tz aage badhna (0 se .5), f zoom"""
    def __init__(s,tx=0,ty=0,tz=0,f=1.04,r=0,cx=.5,cy=.5): s.__dict__.update(tx=tx,ty=ty,tz=tz,f=f,r=r,cx=cx,cy=cy)
def lerp(a,b,u): return Cam(**{k:a.__dict__[k]+(b.__dict__[k]-a.__dict__[k])*u for k in a.__dict__})
def shake(c,t,amp=.0022,sp=1.): c=Cam(**c.__dict__); c.tx+=amp*noise1(t*sp,1.); c.ty+=amp*.8*noise1(t*sp*1.1,4.); c.r+=amp*.5*noise1(t*sp*.8,9.); return c
def view(c,Zg):
    """screen grid -> source pixel. Zg: source grid par gehraai (Z)"""
    u=(gx/W-.5); v=(gy/W-.5*H/W); 
    if c.r: a,s_=cos(c.r),sin(c.r); u,v=u*a+v*s_,-u*s_+v*a
    ox=c.cx-.5; oy=(c.cy-.5)*H/W; x=u/c.f+ox; y=v/c.f+oy
    for _ in range(3):
        Z=cv2.remap(Zg,((x+.5)*W/G).astype(f32),((y+.5*H/W)*W/G).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) if not np.isscalar(Zg) else Zg
        x=(u*(Z-c.tz)/c.f+c.tx)/Z+ox*(1-0*Z); y=(v*(Z-c.tz)/c.f+c.ty)/Z+oy
    return (x+.5)*W,(y+.5*H/W)*W
def zmap(d,mask=None,lo=.28,hi=1.):
    """gehraai se Z; mask ke bahar sabse paas wali value phailai jaati hai"""
    q=cv2.resize(d,(W//G+1,H//G+1),interpolation=cv2.INTER_AREA)
    if mask is not None:
        m=cv2.resize(mask.astype(f32),(W//G+1,H//G+1),interpolation=cv2.INTER_AREA); m=(m>.5).astype(f32); a=q*m; b=m.copy()
        for _ in range(5): a=cv2.GaussianBlur(a,(0,0),4); b=cv2.GaussianBlur(b,(0,0),4); e=a/np.maximum(b,1e-5); a=np.where(m>0,q,e); b=np.ones_like(b)
        q=a
    q=cv2.GaussianBlur(q,(0,0),1.6); return (1/(lo+(hi-lo)*q)).astype(f32)
class Layer:
    def __init__(s,tex,Z,df=None,paint=None,alpha=None): s.tex=tex; s.Z=Z; s.df=df or Def(); s.paint=paint; s.alpha=alpha
    def draw(s,out,c,t,blur=0.,grade=None):
        x,y=view(c,s.Z); dx,dy=s.df(x,y,t); tx=s.tex
        if s.paint: tx=s.tex.copy(); s.paint(tx,t)
        X=full((x+dx).astype(f32));Y=full((y+dy).astype(f32)); solid=out is None
        q=cv2.remap(tx,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT if solid else cv2.BORDER_REPLICATE)
        if blur>.6:
            n=2 if blur<6 else 4; k=cv2.resize(q,(W//n,H//n),interpolation=cv2.INTER_AREA).astype(f32)
            if not solid: a=k[...,3:]/255; k[...,:3]*=a
            k=cv2.GaussianBlur(k,(0,0),blur/n); k=cv2.resize(k,(W,H),interpolation=cv2.INTER_LINEAR); rgb=k[...,:3]; a=k[...,3:]/255
            if grade is not None: rgb=rgb*grade
            return rgb if solid else out*(1-a)+rgb
        rgb=q[...,:3].astype(f32)
        if grade is not None: rgb=rgb*grade
        if solid: return rgb
        a=q[...,3:].astype(f32)/255
        if s.alpha: a=a*s.alpha(t)
        return out*(1-a)+rgb*a
def proj(c,Z,px,py):
    """source pixel -> screen (roshni lagane ke liye)"""
    x=px/W-.5; y=(py-H/2)/W; ox=c.cx-.5; oy=(c.cy-.5)*H/W; u=((x-ox)*Z-c.tx)*c.f/(Z-c.tz); v=((y-oy)*Z-c.ty)*c.f/(Z-c.tz); return (u+.5)*W,(v)*W+H/2
# ---------------------------------------------------------------- roshni aur hawa
def fog(out,t,col=(150,128,104),amt=.35,sp=14.,y0=.35,y1=1.,ox=0.,dens=(.42,.85),sc=(1.05,2.0)):
    a=scroll(FOG,sc[0],sc[1],t*sp+ox,t*sp*.12); b=scroll(FOG2,sc[0]*1.7,sc[1]*1.5,-t*sp*.7+90+ox,t*3); n=ss(dens[0],dens[1],a*.6+b*.5); yy=np.linspace(0,1,H//4,dtype=f32)[:,None]; n=n*ss(y0-.25,y1,yy)*amt; n=cv2.resize(n,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return out*(1-n)+f32(col)*n
def add_glow(out,x,y,r,col,a):
    """naram roshni jodna"""
    if a<=.004 or x<-r*3 or x>W+r*3: return out
    q=4; X=np.arange(W//q)*q-x; Y=np.arange(H//q)*q-y; g=np.exp(-(X[None]**2+Y[:,None]**2)/(2*r*r)).astype(f32)*a; g=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return out+g*f32(col)
class Dust:
    def __init__(s,n=70,seed=2,size=(1.2,3.4),col=(190,215,235),v=(10,-7),a=.5):
        r=np.random.default_rng(seed); s.p=r.random((n,2)); s.z=r.uniform(.4,1.6,n); s.ph=r.random(n)*9; s.sz=r.uniform(*size,n); s.col=f32(col); s.v=v; s.a=a
    def draw(s,out,t,c=None):
        b=np.zeros((H//2,W//2),f32); tx=(c.tx if c else 0); 
        for (x,y),z,ph,sz in zip(s.p,s.z,s.ph,s.sz):
            X=((x+(s.v[0]*z*t+14*sin(t*.7+ph))/W-tx*z*1.5)%1)*W/2; Y=((y+(s.v[1]*z*t+9*sin(t*.9+ph*2))/H)%1)*H/2; k=(.35+.65*(.5+.5*sin(t*1.3+ph*3)))*s.a; cv2.circle(b,(int(X*16),int(Y*16)),int(sz*z*8),k,-1,cv2.LINE_AA,4)
        b=cv2.GaussianBlur(b,(0,0),1.1); return out+cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*s.col*.55
def finish(out,k,bloom=.22,vig=1.,grain=True,fade=1.):
    s_=cv2.resize(out,(W//4,H//4),interpolation=cv2.INTER_AREA); b=np.clip(s_-150,0,None); b=cv2.GaussianBlur(b,(0,0),9)*.7+cv2.GaussianBlur(b,(0,0),26)*.6; out=out+cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)*bloom*2
    out=out*(1-(1-VIG)*vig)
    if grain: out=out+cv2.resize(GR[k%6][::-1 if k%2 else 1],(W,H),interpolation=cv2.INTER_LINEAR)[...,None]
    return np.clip(out*fade,0,255).astype(np.uint8)
def smear(im,L,ang=0.):
    """tez camera ki dhundhli lakeer"""
    L=int(L); 
    if L<3: return im
    n=2; q=cv2.resize(im,(W//n,H//n),interpolation=cv2.INTER_AREA); q=cv2.blur(q,(max(1,L//n),1)) if ang==0 else cv2.blur(q,(1,max(1,L//n))); return cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR)
def teal(im):
    """tasveer ki apni teal roshni (0..1)"""
    b,g,r=[im[...,i].astype(f32) for i in range(3)]; m=ss(16,60,np.minimum(b,g)-r)*ss(70,150,np.maximum(b,g)); return m
