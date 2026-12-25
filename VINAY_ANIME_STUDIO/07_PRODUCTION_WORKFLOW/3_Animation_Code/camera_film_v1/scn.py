"""Ek shot = layers + camera + hawa/roshni. Har shot apna hilna-dulna yahan jodta hai"""
from eng import *
import masks as M
NIGHT=(128,112,88); WARM=(120,190,245); TEAL=(205,190,60)
class Scene:
    def __init__(s,n,dur,fg=None,cam=(Cam(),Cam()),parts=(),bgz=(.30,1.),fgz=None,blur=None,lamps=(),fog=(.30,NIGHT),fogf=.16,dust=40,flick=.05,handheld=.0016,eas=ease,seed=0,vig=1.):
        """parts: [(naam,mask)] sabse door wale se sabse paas; naam 'fg' poora kirdaar"""
        s.p=Pic(n); s.dur=dur; s.cam=cam; s.lamps=lamps; s.fogc=fog; s.fogf=fogf; s.flick=flick; s.hh=handheld; s.blur=blur or (0,0,0,0); s.ez=eas; s.seed=seed; s.vig=vig; s.t0=0
        s.dust=Dust(dust,seed+2) if dust else None; ms=list(parts); s.L={}; s.order=[]
        ly=s.p.split(ms[::-1]) if ms else [np.dstack([s.p.im,np.full((H,W),255,np.uint8)])]
        allm=np.zeros((H,W),f32)
        for _,m in ms: allm=np.maximum(allm,m)
        s.L['bg']=Layer(ly[0][...,:3].copy(),zmap(s.p.d,cv2.dilate(allm,np.ones((21,21),np.uint8))<.05 if ms else None,*bgz)); s.order=['bg']
        for (k,m),t in zip(ms,ly[1:]):
            z=zmap(s.p.d,m>.6,*(fgz or bgz)); s.L[k]=Layer(t,z,Def()); s.order.append(k)
        s.F=s.p.faces; s.pre=[]; s.mid={}; s.post=[]; s.grade=lambda k,t:None
    def camera(s,t):
        c=lerp(s.cam[0],s.cam[1],s.ez(t/s.dur)); c=shake(c,t+s.seed*3.1,s.hh) if s.hh else c; return s.keep(c)
    def keep(s,c):
        """camera tasveer ke bahar na jaaye"""
        c=Cam(**c.__dict__); Z=s.L['bg'].Z; m=4.
        for _ in range(3):
            x,y=view(c,Z); a,b,p,q=x.min()-m,W-m-x.max(),y.min()-m,H-m-y.max(); zm=Z if np.isscalar(Z) else float(np.median(Z))
            if min(a,b,p,q)>=0: break
            if a+b<0 or p+q<0: c.f*=1+max(-(a+b)/W,-(p+q)/H)+.002
            if a<0 or b<0: c.cx+=(max(0,-a)-max(0,-b))/W
            if p<0 or q<0: c.cy+=(max(0,-p)-max(0,-q))/H
        return c
    def lampf(s,t,i): 
        x=1+s.flick*(noise1(t*3.1+i*7,i)+.5*noise1(t*11+i,i*2)); return x
    def __call__(s,t,k):
        c=s.camera(t); u=ease(t/s.dur); b=s.blur; out=None
        for i,nm in enumerate(s.order):
            L=s.L[nm]; bl=(b[0]+(b[1]-b[0])*u) if nm=='bg' else (b[2]+(b[3]-b[2])*u); out=L.draw(out,c,t,bl,s.grade(nm,t))
            if nm=='bg':
                for j,(x,y,r,a) in enumerate(s.lamps):
                    X,Y=proj(c,s.zat(x,y),x,y); f=s.lampf(t,j); out=add_glow(out,X,Y,r*c.f,WARM,a*f); out=add_glow(out,X,Y+r*.9,r*2.4*c.f,WARM,a*.22*f)
                if s.fogc: out=fog(out,t+s.seed*11,s.fogc[1],s.fogc[0],sp=13,ox=-c.tx*500,y0=.42)
            for fn in s.mid.get(nm,()): out=fn(out,t,c)
        if s.fogf: out=fog(out,t*1.25+40+s.seed*17,NIGHT,s.fogf,sp=26,ox=-c.tx*1500,y0=.72,dens=(.5,.95),sc=(.7,1.5))
        for fn in s.post: out=fn(out,t,c)
        if s.dust: out=s.dust.draw(out,t,c)
        return finish(out,k,vig=s.vig)
    def zat(s,x,y): Z=s.L['bg'].Z; return float(Z[int(np.clip(y/G,0,Z.shape[0]-1)),int(np.clip(x/G,0,Z.shape[1]-1))])
def leaf(seed,t0,dur,y0=.55,y1=.86,size=9,col=(40,58,88)):
    """hawa mein udta patta"""
    def f(out,t,c):
        u=(t-t0)/dur
        if not 0<u<1: return out
        x=W*(-.05+1.12*u); y=H*(y0+(y1-y0)*u+.035*sin(u*17+seed)+.02*sin(u*31)); a=t*7+seed; w=size*(.35+.65*abs(cos(t*5.3+seed))); q=np.array([[-1.4,0],[-.5,-.5],[.6,-.42],[1.5,0],[.6,.42],[-.5,.5]])*[size,w]; R_=np.array([[cos(a),-sin(a)],[sin(a),cos(a)]]); pts=((q@R_.T+[x,y])*16).astype(np.int32)
        lay=out.copy(); cv2.fillPoly(lay,[pts],col,cv2.LINE_AA,4); cv2.line(lay,tuple(pts[0]),tuple(pts[3]),(20,28,40),1,cv2.LINE_AA,4); return lay
    return f
def moths(x,y,n=5,seed=1,r=46):
    q=np.random.default_rng(seed).random((n,4))
    def f(out,t,c):
        X,Y=x,y
        for a,b,d,e in q:
            px=X+r*(.5+a)*sin(t*(2.1+3*b)+9*d)+12*sin(t*9*(.6+e)); py=Y+22+r*.6*(.5+b)*cos(t*(2.7+2*a)+5*e); k=.35+.5*abs(sin(t*19*(.7+a)+e)); lay=(int(px),int(py)); 
            if 3<lay[0]<W-3 and 3<lay[1]<H-3: cv2.circle(out,lay,2,tuple(float(v)*k for v in(170,215,245)),-1,cv2.LINE_AA)
        return out
    return f
