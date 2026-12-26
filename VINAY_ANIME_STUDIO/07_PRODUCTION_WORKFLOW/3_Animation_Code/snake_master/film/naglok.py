"""THE SNAKE MASTER: rain, light, dark fire, chains, stone discs, falling rock and the serpent of light. Used by shots.py of this film only."""
from kamra import *
import copy,sfx as _S
rng_=lambda k:np.random.default_rng(k)
BOX.update(R3=Box(.51,.55,.51,.49,.55,.45,.12),R4=Box(.5,.61,.5,.5,.61,.39,.08),R5=Box(.5,.55,.5,.5,.55,.45,.25),N1=Box(.58,.45,.75,.75,.75,.55,.32),N2=Box(.5,.52,.5,.5,.52,.48,.20),N3=Box(.42,.45,.42,.58,.45,.55,.06),
    N4=Box(.5,.55,.5,.5,.55,.45,.10),N5=Box(.5,.60,.5,.5,.60,.40,.04),N6=Box(.5,.42,.5,.5,.42,.58,.25),N7=Box(.5,.50,.5,.5,.5,.5,.30),N8=Box(.5,.60,.5,.5,.60,.40,.15),N9=Box(.5,.55,.5,.5,.55,.45,.05),K1=Box(.5,.60,.5,.5,.60,.40,.08),P1=Box(.5,.60,.5,.5,.60,.40,.10))
# ---------- sounds ----------
def thunderroll(x=4.,seed=2):
    t=_S.T(x);r=rng_(seed);n=np.stack([_S.lp(r.standard_normal(int(x*_S.SR)),180) for _ in(0,1)]);return _S.nm(n*np.exp(-t*.9)*(.4+.6*_S.slow(x,6,.1,seed))*np.minimum(1,t/.02))
def river(x):r=rng_(7);return _S.nm(np.stack([_S.bp(r.standard_normal(int(x*_S.SR)),500,3800)*_S.slow(x,5,.45,31+i)+.5*_S.bp(r.standard_normal(int(x*_S.SR)),180,700) for i in(0,1)]))
def firebed(x):r=rng_(8);n=int(x*_S.SR);return _S.nm(np.stack([_S.lp(r.standard_normal(n),320)*1.6*_S.slow(x,4,.4,41+i)+_S.bp((r.random(n)>.9994)*r.standard_normal(n)*9,900,6000) for i in(0,1)]))
def gas(x):r=rng_(9);return _S.nm(np.stack([_S.bp(r.standard_normal(int(x*_S.SR)),2600,8500)*_S.slow(x,2,.3,51+i) for i in(0,1)]))
def roar(x=2.6,f=62,seed=3):
    """a great roar: many throats"""
    t=_S.T(x);e=np.minimum(1,t/.18)*np.clip((x-t)/(x*.55),0,1)**1.2;f_=f*(1+.5*np.sin(np.pi*np.clip(t/x,0,1)**.6));ph=np.cumsum(f_)/_S.SR;v=sum(np.sin(6.283*ph*k+.9*np.sin(6.283*23*t))/k**.75 for k in range(1,16));r=rng_(seed);n=_S.bp(r.standard_normal(len(t)),180,2600);return _S.nm(np.tanh(2.2*_S.bp(v,60,2200)/5)*e*(.7+.3*_S.slow(x,30,.2,seed))+n*e*.9)
def chainrattle(x=1.1,seed=4):
    r=rng_(seed);n=int(x*_S.SR);y=np.zeros(n+_S.SR)
    for a in np.sort(r.uniform(0,x,int(16*x))):
        l=int(.35*_S.SR);t=np.arange(l)/_S.SR;f=r.uniform(1500,4200);k=sum(np.sin(6.283*f*m*t)*np.exp(-t*d) for m,d in((1,22),(1.47,30),(2.13,40)));i=int(a*_S.SR);y[i:i+l]+=k*r.uniform(.3,1)
    return _S.nm(y[:n]+.4*_S.bp(r.standard_normal(n),400,2500)*_S.slow(x,18,.0,seed))
def stonegrind(x=1.6,seed=5):r=rng_(seed);n=int(x*_S.SR);t=_S.T(x);return _S.nm((_S.bp(r.standard_normal(n),70,900)*_S.slow(x,34,.1,seed)+.6*_S.lp(r.standard_normal(n),90)*3)*np.minimum(1,np.minimum(t/.1,(x-t)/.2)))
def crumble(x=1.8,seed=6):
    r=rng_(seed);n=int(x*_S.SR);y=np.zeros(n+_S.SR)
    for a in r.uniform(0,x*.9,int(26*x))**1.2:
        l=int(.25*_S.SR);t=np.arange(l)/_S.SR;i=int(min(a,x*.95)*_S.SR);y[i:i+l]+=(np.sin(6.283*r.uniform(70,300)*t)*np.exp(-t*30)+.6*r.standard_normal(l)*np.exp(-t*50))*r.uniform(.2,1)
    return _S.nm(_S.lp(y[:n],5200))
def blast(x=2.6):t=_S.T(x);r=rng_(11);return _S.nm(np.tanh(3*np.sin(6.283*(46*t+30*np.exp(-t*9)*.1))*np.exp(-t*1.7))+.9*_S.lp(r.standard_normal(len(t)),900)*np.exp(-t*3.4)*2+.3*_S.bp(r.standard_normal(len(t)),900,6000)*np.exp(-t*7))
def lightrise(x=2.2):t=_S.T(x);k=t/x;return _S.nm(sum(a*np.sin(6.283*(f*t+f*.12*t*t/x))*k**.8*np.clip((x-t)/.5,0,1) for f,a in((220,1),(330,.7),(440,.6),(660,.4),(880,.25)))+.15*_S.bp(_S.wn(x),3000,9000)*k**2*np.clip((x-t)/.4,0,1))
_S.AMB.update(baarish=[(_S.rain,.085),(lambda x:_S.wind(x,5,100,500),.05)],mandir=[(lambda x:_S.rumble(x,36),.022),(lambda x:_S._every(x,lambda:_S.drop(760),5.1,1.7),.035),(lambda x:_S.wind(x,8,120,420),.02)],
    naglok=[(river,.030),(_S.tealhum,.022),(lambda x:_S._every(x,lambda:_S.drop(1150),6.3,2.1),.02)],tabahi=[(firebed,.055),(lambda x:_S.rumble(x,34),.050),(lambda x:_S.wind(x,6,90,380),.035)],gufa=[(lambda x:_S.wind(x,4,110,420),.040),(lambda x:_S._every(x,lambda:_S.drop(900),4.3,1.1),.035)],
    khaai=[(lambda x:_S.wind(x,12,140,900),.075),(lambda x:_S.rumble(x,30),.020)],zehar=[(gas,.030),(lambda x:_S.rumble(x,40),.030)],vedi=[(_S.tealhum,.045),(lambda x:_S.rumble(x,50),.018)],andhera=[(lambda x:_S.rumble(x,29),.055),(lambda x:_S.wind(x,13,80,260),.030)],
    gaon=[(_S.crickets,.018),(lambda x:_S.wind(x,14,140,520),.035)],jung=[(lambda x:_S.rumble(x,38),.070),(firebed,.040),(lambda x:_S.wind(x,16,120,700),.040)])
def KAMP(a):
    """the ground shakes; a(t): how much, in screen points"""
    def f(im,t,u,T_,key):
        q=val(a,t)
        if abs(q)<.3:return im
        k=1+abs(q)*.0022;return cv2.warpAffine(im.astype(f32),f32([[k,0,-W*(k-1)/2+q*sin(T_*83)],[0,k,-H*(k-1)/2+q*sin(T_*97+1)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    f.fx='SHAKE';return f
DHAK=lambda at,a=12,k=6.:KAMP(lambda t:a*np.exp(-(t-at)*k) if t>=at else 0.)
# ---------- weather ----------
def RAIN(v=1.,slant=.10,n=230):
    R=rng_(9).random((n,4))
    def f(im,t,u,T_,key):
        L=np.zeros((H,W),np.uint8)
        for a,b,c,d in R:
            y=((b+t*(1.7+1.5*c))%1.2-.12)*H;x=(a*1.25)*W-slant*y;l=H*(.05+.10*c);cv2.line(L,(int(x*16),int(y*16)),(int((x-slant*l)*16),int((y+l)*16)),int(60+120*c*d),1+int(c>.75),cv2.LINE_AA,4)
        return im+cv2.GaussianBlur(L,(0,0),.8)[...,None].astype(f32)/255*f32([215,198,180])*.55*val(v,t)
    f.fx='RAIN';return f
def SPLASH(y0=.80,y1=1.1,n=46,x0=.02,x1=.98,v=1.):
    """drops on wet ground: small rings (places in parts of the painted place)"""
    R=rng_(19).random((n,4))
    def f(im,t,u,T_,key,view=None):
        L=np.zeros((H,W),np.uint8)
        for i,(a,b,c,d) in enumerate(R):
            q=t*(1.5+c)+d;k=q%1;m=rng_(1000*i+int(q)).random(2);x_=x0+(x1-x0)*m[0];y_=y0+(y1-y0)*m[1]**.8;px,py=view.p(x_,y_);r=W/view.w*(.004+.010*(y_-y0)/(y1-y0))*k**.6
            if 0<px<W and 0<py<H:cv2.ellipse(L,(int(px*16),int(py*16)),(int(r*16),int(r*.30*16)),0,0,360,int(190*(1-k)),1+int(r>14),cv2.LINE_AA,4)
        return im+L[...,None].astype(f32)/255*f32([210,190,165])*.7*val(v,t)
    f.view=True;f.fx='RAIN';return f
def BIJLI(*ats,v=1.,bolt=None,seed_=4):
    """lightning: the whole place is lit for a moment; bolt=((x0,y0),(x1,y1)): it is seen in the sky"""
    def f(im,t,u,T_,key,view=None):
        k=0.
        for a in ats:
            b=t-a
            if b>=0:k=max(k,np.exp(-b*7)*(1 if b<.06 or b>.11 else .35)+.55*np.exp(-max(0,b-.16)*9)*(b>.16))
        if k<.01:return im
        k*=v;im=im*(1+f32([1.5,1.25,1.05])*k)+f32([46,34,24])*k
        if bolt:
            i=int(np.argmin([abs(t-a) if t>=a else 99 for a in ats]));r=rng_(seed_+i);p0,p1=np.array(view.p(*bolt[0]),float),np.array(view.p(*bolt[1]),float);L=np.zeros((H,W),np.uint8)
            def zig(a,b,amp,d,w):
                P=[a,b]
                for _ in range(d):P=[q for p_,n_ in zip(P[:-1],P[1:]) for q in(p_,(p_+n_)/2+r.normal(0,amp,2))]+[P[-1]];amp*=.55
                cv2.polylines(L,[np.int32(np.array(P)*16)],False,255,w,cv2.LINE_AA,4);return P
            P=zig(p0,p1,np.hypot(*(p1-p0))*.10,5,3)
            for j in r.integers(4,len(P)-4,4):zig(P[j],P[j]+(p1-p0)*r.uniform(.15,.35)+r.normal(0,90,2),30,4,1)
            g=L.astype(f32)/255;im=im+((cv2.GaussianBlur(g,(0,0),1.2)*230)[...,None]*f32([1,1,1])+(cv2.GaussianBlur(g,(0,0),16)*620)[...,None]*f32([1,.72,.55]))*min(1,k*1.4)
        return im
    f.view=True;f.fx='BIJLI';return f
def BUND(n=34,seed_=3,col=(210,200,185)):
    """dust that lies in the air of old rooms, slow and golden-grey, near the eye it is big and soft"""
    R=rng_(seed_).random((n,5))
    def f(im,t,u,T_,key):
        L=np.zeros((H,W),f32)
        for a,b,c,d,e in R:dot(L,((a+t*.012*(c-.3))%1)*W,((b-t*.010*(.5+d))%1)*H,1.5+6*e**4,(.25+.5*d)*(.6+.4*sin(t*1.3+a*9))/(1+4*e**4))
        return im+L[...,None]*f32(col)
    f.fx='BUND';return f
# ---------- carved signs begin to glow ----------
def NISHAN(regions,v=1.,col=(255,190,80),gold=(110,205,255),dur=.35,soft_=1.):
    """regions=[(second, polygon in place parts), ...]: there the carved lines of the painting begin to shine"""
    def f(im,t,u,T_,key,view=None):
        M=np.zeros((H//2,W//2),f32)
        for a,p in regions:
            b=t-a
            if b<=0:continue
            m=np.zeros((H//2,W//2),np.uint8);cv2.fillPoly(m,[np.int32(np.clip([[c*8 for c in view.p(*q)] for q in p],-60000,60000))],255,cv2.LINE_AA,4);k=min(1,b/dur);M=np.maximum(M,cv2.GaussianBlur(m,(0,0),24).astype(f32)/255*(k*(1+.9*np.exp(-b*5))))
        if M.max()<.01:return im
        M=cv2.resize(M,(W,H));g=im.mean(2);wd=max(3.,5./view.w*.35);d=np.clip((cv2.GaussianBlur(g,(0,0),wd)-g)/(6+.18*cv2.GaussianBlur(g,(0,0),wd*2)),0,1.6)*M;d2=cv2.GaussianBlur(cv2.resize(d,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),7);d2=cv2.resize(d2,(W,H))
        k=val(v,t)*(1+.08*sin(t*5));return im*(1+.5*M[...,None]*k*f32([1.,.7,.4]))+(d[...,None]*f32(gold)*.62+d2[...,None]*f32(col)*.62)*k*soft_
    f.view=True;f.fx='NISHAN';return f
# ---------- the stone in the place ----------
def VGEM(a,b,h,v=1.,name='nagmani',lift=0.,**k):
    """the stone at a point of the painted place; h: its height, parts of the place height"""
    def f(im,t,u,T_,key,view=None):
        px,py=view.p(val(a,t),val(b,t)+val(lift,t));hh=val(h,t)/view.w*float(near(view,val(a,t),val(b,t)));dull=name=='nagmani_bujhi';return GEM(px/W,py/H,hh,0. if dull else val(v,t),name=name,shine=0. if dull else 1.,sparks=0. if dull else 1.,**k)(im,t,u,T_,key)
    f.view=True;f.fx='GEM';return f
# ---------- the serpent of light ----------
_RS=[]
def _rosh():
    if not _RS:
        import glob;q=cv2.imread(str(FILM/'art/roshni.webp')).astype(f32);h,w=q.shape[:2];yy=np.arange(h)[:,None]/h;q=np.clip(q-f32([16,9,7]),0,None)*1.06;q*=(1-s(.72,.99,yy))[...,None];_RS.append(q);b=(cv2.GaussianBlur(q.max(2),(0,0),9)>34).astype(np.uint8);c=max(cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea);b[:]=0;cv2.fillPoly(b,[c],255);_RS.append(cv2.GaussianBlur(b,(0,0),16).astype(f32)/255*(1-s(.70,.97,yy)));_RS.append(cv2.resize(cv2.GaussianBlur(cv2.resize(q,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),12),(w,h)))
    return _RS
def NAGDEVTA(X=.5,Y=.5,h=1.,v=1.,at=0.,rise=.9,sway=1.,roar_=None,veil=.74,rot=0.):
    """the giant serpent of light; X,Y the middle of its hood, h the height of the whole picture of it (parts of the screen). roar_(t) 0..1: it rears up"""
    def f(im,t,u,T_,key):
        b=t-at
        if b<=0:return im
        q,bd,g=_rosh();qh,qw=q.shape[:2];e=1-(1-float(np.clip(b/max(rise,.01),0,1)))**3;R=val(roar_,t) if roar_ else 0.;hh=val(h,t)*H*(1+.10*R);z=hh/qh;r=val(rot,t);c,s_=cos(r),sin(r);x0,y0=val(X,t)*W,(val(Y,t)+(1-e)*.45*val(h,t))*H;uu=U+W/2-x0;vv=V+H/2-y0;xs=(uu*c+vv*s_)/z;ys=(-uu*s_+vv*c)/z;k=np.clip(ys/qh+.5,0,1)
        xs=xs+sway*qw*(.012*sin(t*1.5+k*2.6)*(1.2-k)+.006*sin(t*2.7+k*6));ys=ys+sway*qh*.008*sin(t*1.9)
        if R:ys=ys-R*qh*.05*np.exp(-((k-.33)/.12)**2)*0+R*qh*.03*np.clip(k-.30,0,.2)/.2
        xs=(xs+qw/2).astype(f32);ys=(ys+qh/2).astype(f32);a=cv2.remap(q,xs,ys,cv2.INTER_LINEAR);gl=cv2.remap(g,xs[::4,::4],ys[::4,::4],cv2.INTER_LINEAR);gl=cv2.resize(gl,(W,H));n=wrap(MIST,U*.45,V*.45+t*130)[...,None];m=cv2.resize(cv2.remap(bd,xs[::4,::4],ys[::4,::4],cv2.INTER_LINEAR),(W,H))[...,None];k_=val(v,t)*e*(1+.05*sin(t*6.3))
        return im*(1-veil*m*min(1,k_))+m*f32([64,26,8])*k_+(a*(.74+.30*n)+gl*(.17+.20*R))*k_
    f.fx='NAGDEVTA';f.actor='roshni';return f
def _coil(X,Y,R,h,turns,t,n=260,ry=.24,ph=0.,spin=.9):
    k=np.linspace(0,1,n);a=ph+k*turns*2*pi+t*spin;r=R*(1-.25*k);return X*W+cos(a)*r*W,Y*H-k*h*H+sin(a)*r*W*ry,sin(a),k
def LAPET(X,Y,R=.16,h=.5,turns=2.2,grow=1.,part='back',v=1.,wd=.030,ph=0.,ry=.24,col=(255,170,60),gold=(120,215,255),spin=.9):
    """a snake of light goes round somebody. part 'back': the half behind him (put it before the figure), 'front': the half in front"""
    def f(im,t,u,T_,key):
        g=float(np.clip(val(grow,t),0,1));v_=val(v,t)
        if g<=.01 or v_<=0:return im
        x,y,d,k=_coil(val(X,t),val(Y,t),val(R,t),val(h,t),turns,t,ry=ry,ph=ph,spin=spin);A=np.zeros((H//2,W//2),f32);B=A.copy();C=A.copy()
        for i in range(int(len(k)*g)-1):
            fr=d[i]>0
            if (part=='front')!=fr:continue
            tp=min(1,(len(k)*g-i)/26.)*min(1,(i+6)/40.);w=wd*W*(.55+.45*tp)*(1.12 if fr else .82)*.5;p,q=(int(x[i]*8),int(y[i]*8)),(int(x[i+1]*8),int(y[i+1]*8));cv2.line(A,p,q,.85 if fr else .5,max(1,int(w)),cv2.LINE_AA,4);cv2.line(B,p,q,1. if fr else .6,max(1,int(w*.30)),cv2.LINE_AA,4)
            if i%5==0:nx,ny=-(y[i+1]-y[i]),x[i+1]-x[i];l=np.hypot(nx,ny)+1e-6;c=np.array([x[i],y[i]])/2;o=np.array([nx,ny])/l*w*.46;cv2.line(C,tuple(np.int32((c-o)*16)),tuple(np.int32((c+o)*16)),.8,1,cv2.LINE_AA,4)
        G=cv2.GaussianBlur(A,(0,0),16);A=cv2.GaussianBlur(A,(0,0),1.6);B=cv2.GaussianBlur(B,(0,0),2.);up=lambda q:cv2.resize(q,(W,H))[...,None];ed=np.clip(A-cv2.GaussianBlur(A,(0,0),3),0,1)
        return im*(1-.45*up(A)*min(1,v_))+(up(A)*f32(col)*.55+up(ed)*f32((255,225,150))*1.1+up(B)*f32(gold)*.75+up(C)*f32((255,220,140))*.35+up(G)*f32(col)*.75)*v_
    f.fx='LAPET';f.actor='roshni';return f
def DHARA(src,to,at=0.,dur=1.2,n=60,v=1.,bend=.25,col=(255,175,70),gold=(120,210,255),wd=3.,seed_=6,loop=False,tail=.22,spread=.02):
    """streams of light run from the points src to the point to (parts of the screen; to may be f(t))"""
    r=rng_(seed_);S_=np.array([src[int(k)] for k in r.integers(0,len(src),n)],float)+r.normal(0,spread,(n,2));Q=r.random((n,4))
    def f(im,t,u,T_,key):
        v_=val(v,t)
        if t<at or v_<=0:return im
        tt=to(t) if callable(to) else to;L=np.zeros((H//2,W//2),f32);G=L.copy();e=np.array(tt)*[W/2,H/2]
        for (sx,sy),(a,b,c,d) in zip(S_,Q):
            q=(t-at-a*dur*.8)/(dur*(.6+.5*b))
            if loop:q=q%1.25 if q>0 else -1
            if q<=0 or q>=1+tail:continue
            p0=np.array([sx*W/2,sy*H/2]);m=(p0+e)/2+np.array([-(e-p0)[1],(e-p0)[0]])*bend*(c*2-1);k=np.clip(np.linspace(q-tail,q,14),0,1)[:,None];P=(1-k)**2*p0+2*k*(1-k)*m+k*k*e;I=G if d>.6 else L
            for i in range(13):cv2.line(I,tuple(np.int32(P[i]*16)),tuple(np.int32(P[i+1]*16)),float((i+1)/13),max(1,int(wd*(.4+.6*i/13)*(.6+.8*b)/1.6)),cv2.LINE_AA,4)
        g=cv2.GaussianBlur(L+G,(0,0),9);up=lambda q:cv2.resize(q,(W,H))[...,None];return im+(up(cv2.GaussianBlur(L,(0,0),.8))*f32(col)*.95+up(cv2.GaussianBlur(G,(0,0),.8))*f32(gold)*.9+up(g)*f32(col)*1.3)*v_
    f.fx='DHARA';return f
def KIRAN(X,Y0,Y1,w=.05,v=1.,col=(255,170,70),gold=(150,220,255),grow=None):
    """a pillar of light from Y0 (below) up to Y1"""
    def f(im,t,u,T_,key):
        v_=val(v,t)
        if v_<=.01:return im
        x=(U+W/2-val(X,t)*W)/(val(w,t)*W);y=(V+H/2)/H;a,b=val(Y0,t),val(Y1,t);g=1. if grow is None else float(np.clip(val(grow,t),0,1));b_=a+(b-a)*g;my=np.clip((a-y)/.02+.5,0,1)*np.clip((y-b_)/.05+.5,0,1);n=wrap(MIST2,U*1.7,V*.22+t*560);core=np.exp(-(x*2.4)**2);wide=np.exp(-x*x*.55)*(.45+.8*n);return im+((core*my)[...,None]*f32([255,250,240])*.85+(wide*my)[...,None]*f32(col)*.75+(np.exp(-(np.abs(x)-.8)**2*9)*my*n)[...,None]*f32(gold)*.6)*v_
    f.fx='KIRAN';return f
def LEHAR(X,Y,at=0.,v=1.,sp_=1.5,col=(255,215,160),w=.05,sq=1.,warp_=26):
    """a wave of force runs outwards; the picture bends at its edge"""
    def f(im,t,u,T_,key):
        b=t-at
        if b<=0 or b>1.4/sp_+.5:return im
        x,y=U+W/2-val(X,t)*W,(V+H/2-val(Y,t)*H)/sq;d=np.hypot(x,y)/W;r=b*sp_*(1.1-.25*b);k=np.exp(-((d-r)/w)**2)*max(0.,1-b*sp_/1.5)*val(v,t);dx=(x/(d*W+1e-3)*k*warp_).astype(f32);dy=(y/(d*W+1e-3)*k*warp_).astype(f32);im=cv2.remap(im.astype(f32),(U+W/2-.5-dx).astype(f32),(V+H/2-.5-dy).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return im+k[...,None]*f32(col)*.45
    f.fx='LEHAR';return f
def TAKKAR(X,Y,at=0.,v=1.,col=(255,220,170),seed_=5,r=.5):
    """the moment of a hit: white star, splinters of light"""
    R=rng_(seed_).random((40,4))
    def f(im,t,u,T_,key):
        b=t-at
        if b<0 or b>.9:return im
        x_,y_=val(X,t)*W,val(Y,t)*H;L=np.zeros((H,W),np.uint8);k=np.exp(-b*7);g=np.exp(-(((U+W/2-x_)**2+(V+H/2-y_)**2)/(2*(W*.10*r*2)**2)))
        for a,b_,c,d in R:
            an=a*6.283;q0=W*r*(.04+.5*b_*(1-np.exp(-b*8)));q1=q0+W*r*(.05+.28*c)*np.exp(-b*5);cv2.line(L,(int((x_+cos(an)*q0)*16),int((y_+sin(an)*q0)*16)),(int((x_+cos(an)*q1)*16),int((y_+sin(an)*q1)*16)),255,1+int(4*d*np.exp(-b*4)),cv2.LINE_AA,4)
        return im+((g*k*1.1)[...,None]*f32(col)+(cv2.GaussianBlur(L,(0,0),1.).astype(f32)/255*min(1,k*2.2))[...,None]*f32([240,240,255])+(cv2.GaussianBlur(L,(0,0),9).astype(f32)/255*k*2)[...,None]*f32(col))*v
    f.fx='TAKKAR';return f
# ---------- dark power ----------
def KAALAAG(name,X,Y,h,v=1.,flip=False,up=.10,col=(235,70,150),rot=0.):
    """dark fire that rises from the outline of a figure (same numbers as the figure; put it before the figure)"""
    def f(im,t,u,T_,key):
        P=S[name];sh_,sw=P[0].shape[:2];q=4;z=val(h,t)*H/sh_;X_,Y_=val(X,t)*W,val(Y,t)*H;uu=U[::q,::q]+W/2-X_;vv=V[::q,::q]+H/2-Y_;A=np.zeros(uu.shape,f32);n1=wrap(MIST,U[::q,::q]*1.5,V[::q,::q]*.8+t*420);n2=wrap(MIST2,U[::q,::q]*2.2+90,V[::q,::q]*.9+t*640);v_=val(v,t)
        for i in range(7):
            k=i/6;dy=k*up*H*(.6+1.1*n1);dx=(n2-.5)*k*70;x=(uu+dx)/z;y=(vv+dy)/z
            if flip:x=-x
            c=tex(P,x+sw/2,y+sh_,z*q)[...,3].astype(f32)/255;A=np.maximum(A,c*(1-k*.80))
        A=cv2.GaussianBlur(A,(0,0),3.);fl=np.clip(A*1.5-.55*n2-.10,0,1);rim=np.clip(fl-cv2.GaussianBlur(fl,(0,0),5)*.55,0,1);up_=lambda q_:cv2.resize(q_,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]
        im=im*(1-.72*up_(np.clip(fl*1.2,0,1))*min(1,v_));return im+(up_(rim)*f32(col)*.80+up_(cv2.GaussianBlur(fl,(0,0),16))*f32(col)*.35)*v_
    f.fx='KAALAAG';return f
def BOLT(p0,p1,at=0.,dur=.6,v=1.,col=(235,80,160),n=5,wd=5,seed_=8,amp=.05):
    """dark lightning from p0 to p1 (parts of the screen, numbers or f(t))"""
    def f(im,t,u,T_,key):
        b=t-at
        if b<0 or b>dur:return im
        k=1-(b/dur)**2;a=np.array(p0(t) if callable(p0) else p0)*[W,H];e=np.array(p1(t) if callable(p1) else p1)*[W,H];g=min(1,b/.10);L=np.zeros((H,W),np.uint8);r=rng_(seed_+int(t*14))
        for j in range(n):
            P=[a,a+(e-a)*g];am=np.hypot(*(e-a))*amp*(1+j*.35)
            for _ in range(5):P=[q for p_,n_ in zip(P[:-1],P[1:]) for q in(p_,(p_+n_)/2+r.normal(0,am,2))]+[P[-1]];am*=.55
            cv2.polylines(L,[np.int32(np.array(P)*16)],False,255 if j<2 else 150,max(1,wd-j),cv2.LINE_AA,4)
        g_=L.astype(f32)/255;return im*(1-.45*cv2.GaussianBlur(g_,(0,0),14)[...,None]*3*k).clip(0)+((cv2.GaussianBlur(g_,(0,0),1.)*k)[...,None]*f32([255,215,235])+(cv2.GaussianBlur(g_,(0,0),12)*3.2*k)[...,None]*f32(col))*v
    f.fx='BOLT';return f
def AANKHEN(X=.5,Y=.45,gap=.10,size=.045,v=1.,col=(40,40,255),open_=0.,slant=.35):
    """two glowing eyes in the dark; open_: second at which they open"""
    def f(im,t,u,T_,key):
        k=float(back_(np.clip((t-open_)/.28,0,1),1.3));v_=val(v,t)*(k>0)
        bl=1-.95*max(hits(t,open_+1.35,1.,.10),0)
        if v_<=0:return im
        L=np.zeros((H,W),f32);D=L.copy();x0,y0=val(X,t)*W,val(Y,t)*H;sz=val(size,t)*W;gp=val(gap,t)*W
        for sg in(-1,1):
            x=(U+W/2-x0-sg*gp)/sz*sg;y=(V+H/2-y0)/sz-slant*x*-.55;e=np.clip(1-(x*x+(y/(.42*max(.02,k*bl)*(1-.35*np.clip(-x,-1,1))))**2),0,1);L=np.maximum(L,np.clip(e*6,0,1));D=np.maximum(D,np.clip(1.2-np.hypot(x/.14,y/.34),0,1)*np.clip(e*6,0,1))
        g=cv2.GaussianBlur(cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),sz/7);g=cv2.resize(g,(W,H));fl=1+.12*sin(t*9);return im+(g[...,None]*f32(col)*1.25*fl+L[...,None]*f32([90,150,255])*(1-.85*D[...,None]))*v_
    f.fx='AANKHEN';f.actor='aankhen';return f
# ---------- chains ----------
_CH=[]
def _links():
    if not _CH:
        q=S['zanjeer'][0];p=q[...,3].astype(f32)[:,300:-300];c=p.sum(0)-p.sum(0).mean();a=np.correlate(c,c,'full')[len(c)-1:];d=400+int(np.argmax(a[400:1400]));_CH.append((q,d))
    return _CH[0]
def _curve(P,n=200):
    P=np.array(P,float);k=np.linspace(0,1,n)[:,None]
    if len(P)==2:q=P[0]+(P[1]-P[0])*k
    elif len(P)==3:q=(1-k)**2*P[0]+2*k*(1-k)*P[1]+k*k*P[2]
    else:q=(1-k)**3*P[0]+3*k*(1-k)**2*P[1]+3*k*k*(1-k)*P[2]+k**3*P[3]
    return q
def ZANJEER(pts,h=.05,grow=1.,snap=None,glow=.5,lit=(1.25,1.12,1.2),seed_=7,trem=1.,dark=0.):
    """the dark chain along a bent line; pts: 2 to 4 points (parts of the screen) or f(t). grow 0..1: how much of it is already there. snap: second at which it breaks: the links fly apart and become dust of light"""
    R=rng_(seed_).random((80,5))
    def f(im,t,u,T_,key):
        q,d=_links();hh=q.shape[0];P=_curve(pts(t) if callable(pts) else pts)*[W,H];seg=np.hypot(*np.diff(P,axis=0).T);L_=np.r_[0,np.cumsum(seg)];z=val(h,t)*H/hh;step_=d*z;g=float(np.clip(val(grow,t),0,1));b=t-snap if snap is not None else -1;n=int(L_[-1]*g/step_)+1;C=np.zeros((H,W,4),f32);Dt=np.zeros((H,W),f32)
        for i in range(n):
            c=(i+.5)*step_
            if c>L_[-1]*g+step_*.3:break
            x=np.interp(c,L_,P[:,0]);y=np.interp(c,L_,P[:,1]);x2=np.interp(min(c+step_*.4,L_[-1]),L_,P[:,0]);y2=np.interp(min(c+step_*.4,L_[-1]),L_,P[:,1]);x1=np.interp(max(c-step_*.4,0),L_,P[:,0]);y1=np.interp(max(c-step_*.4,0),L_,P[:,1]);an=np.arctan2(y2-y1,x2-x1);y+=trem*2*sin(t*37+i*1.7);a=1.
            if b>0:r=R[i%80];x+=(r[0]-.5)*W*.55*b*(1-.3*b);y+=((r[1]-.62)*W*.55*b+H*.9*b*b);an+=(r[2]-.5)*16*b;a=max(0.,1-b/(.45+.5*r[3]));
            if b>0:
                for j in range(5):k=R[(i*5+j)%80];dot(Dt,x+(k[0]-.5)*step_*2*b*4,y+(k[1]-.5)*step_*2*b*4,1.5+2.5*k[2],max(0,1-b/1.1))
            if a<=0 or not(-step_<x<W+step_ and -step_<y<H+step_):continue
            m=int(step_*.62+hh*z*.6)+4;X0,X1,Y0,Y1=int(max(0,x-m)),int(min(W,x+m)),int(max(0,y-m)),int(min(H,y+m))
            if X1-X0<2 or Y1-Y0<2:continue
            co,si=cos(an)*z,sin(an)*z;s0=300+(i%7)*d;til=S['zanjeer'][0][:,s0-6:s0+d+6]
            if z<.5:til=cv2.resize(til,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);co*=2;si*=2
            th,tw=til.shape[:2];M=f32([[co,-si,x-X0-(co*tw/2-si*th/2)],[si,co,y-Y0-(si*tw/2+co*th/2)]]);T=cv2.warpAffine(til,M,(X1-X0,Y1-Y0),flags=cv2.INTER_AREA if z<.5 else cv2.INTER_LINEAR).astype(f32)*a;o=C[Y0:Y1,X0:X1];C[Y0:Y1,X0:X1]=o*(1-T[...,3:]/255)+T
        A=C[...,3]/255;gl=cv2.resize(cv2.GaussianBlur(cv2.resize(A,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),6),(W,H));gv=val(glow,t)*(1+.25*sin(t*8));im=im*(1-A[...,None])+C[...,:3]*f32(lit)*(1-dark);im=im+(gl*(1-A*.55))[...,None]*f32([220,60,140])*gv
        return im+Dt[...,None]*f32([255,190,110]) if b>0 else im
    f.fx='ZANJEER';f.actor='zanjeer';return f
# ---------- stone ----------
def CHAKRA(k,a,b,d,ang=0.,glow=0.,at=None,lift=0.,shade=(.62,.80,.62),v=True):
    """the stone disc k (1..3) in the wall. a,b its middle, d its width in parts of the place (v=False: of the screen); ang(t) in radians; glow(t): its signs shine"""
    def f(im,t,u,T_,key,view=None):
        P=S[f'ch{k}'];sh_,sw=P[0].shape[:2]
        if v:x,y=view.p(val(a,t),val(b,t));D=val(d,t)*W/view.w
        else:x,y,D=val(a,t)*W,val(b,t)*H,val(d,t)*W
        z=D/sw;m=int(D*.56)+6;X0,X1,Y0,Y1=int(np.clip(x-m,0,W)),int(np.clip(x+m,0,W)),int(np.clip(y-m,0,H)),int(np.clip(y+m,0,H))
        if X1-X0<4 or Y1-Y0<4:return im
        r=val(ang,t);c,s_=cos(r),sin(r);uu=U[Y0:Y1,X0:X1]+W/2-x;vv=V[Y0:Y1,X0:X1]+H/2-y;T=tex(P,(uu*c+vv*s_)/z+sw/2,(-uu*s_+vv*c)/z+sh_/2,z).astype(f32);A=T[...,3:]/255;sd=np.clip(1.06-.30*(vv/D+.5)-.10*(uu/D),.6,1.2)[...,None];o=im[Y0:Y1,X0:X1]*(1-.45*np.exp(-((np.hypot(uu,vv-D*.012)/D-.5)/.02)**2))[...,None];col=T[...,:3]*f32(shade)*sd;g=val(glow,t)
        if g>0:
            l=T[...,:3].mean(2);wd=max(2.,D*.006);e=np.clip((cv2.GaussianBlur(l,(0,0),wd)-l)/28,0,1.4)*A[...,0]*(np.hypot(uu,vv)<D*.47);col=col*(1+.35*g)+e[...,None]*f32([190,225,255])*.8*g+cv2.GaussianBlur(e,(0,0),wd*3)[...,None]*f32([255,190,90])*.9*g
        im[Y0:Y1,X0:X1]=o*(1-A)+col;return im
    f.view=True;f.fx='CHAKRA';f.actor=f'ch{k}';return f
def PATTHAR(n=14,at=0.,v=1.,seed_=3,size=1.,col=(44,40,44),lit=(128,118,122),g=1.5,x0=0.,x1=1.,near_=True,y0=-.15):
    """pieces of rock fall through the picture"""
    R=rng_(seed_).random((n,7))
    def f(im,t,u,T_,key):
        for i in np.argsort(R[:,4]):
            a,b,c,d,e,f_,g_=R[i];q=t-at-b*1.4
            if q<0:continue
            z=(.35+1.2*e**2.2)*size;x=(x0+(x1-x0)*a+(c-.5)*.10*q)*W;y=(y0+.25*q+g*q*q*.55*(.7+.6*e))*H;s_=H*.045*z
            if y>H+s_*2:continue
            m=8;ro=q*(d-.5)*7;an=np.arange(m)/m*6.283;rr=s_*(.70+.55*rng_(i*7+seed_).random(m));c_,q_=np.cos(ro),np.sin(ro);B=np.stack([np.cos(an)*rr,np.sin(an)*rr*.84],1);rot=lambda A_:np.stack([x+A_[...,0]*c_-A_[...,1]*q_,y+A_[...,0]*q_+A_[...,1]*c_],-1);P=rot(B);K=rot(B*.46+np.array([-.05,-.05])*s_);w=max(2,int(s_*.055))
            for j in range(m):
                k2=(j+1)%m;F1_=np.array([P[j],P[k2],K[k2],K[j]]);n_=F1_[:2].mean(0)-[x,y];n_=n_/(np.hypot(*n_)+1e-6);l_=float(np.clip(.52-.55*n_[1]-.25*n_[0],.12,1.05));cv2.fillPoly(im,[np.int32(F1_*16)],tuple(float(co+(li-co)*l_)*v for co,li in zip(col,lit)),cv2.LINE_AA,4)
            cv2.fillPoly(im,[np.int32(K*16)],tuple(float(co+(li-co)*.72)*v for co,li in zip(col,lit)),cv2.LINE_AA,4)
            if s_>16:cv2.polylines(im,[np.int32(K[:5]*16)],False,tuple(float(co*.62)*v for co in col),max(1,w//2),cv2.LINE_AA,4)
            cv2.polylines(im,[np.int32(P*16)],True,(20,14,12),w,cv2.LINE_AA,4)
        return im
    f.fx='PATTHAR';return f
def KAANTE(xs,at=0.,h=.5,y=1.02,dur=.16,col=(62,84,66),lit=(112,150,120)):
    """spikes of stone shoot out of the floor one after another"""
    R=rng_(31).random((len(xs),40));P8=lambda q:np.int32(np.array(q)*16)
    def f(im,t,u,T_,key):
        for i,(x,k) in enumerate(xs):
            b=t-at-i*.07
            if b<0:continue
            e=float(back_(np.clip(b/dur,0,1),1.4));hh=h*k*e*H;w=.043*k*W;x_=x*W;y_=y*H;r=R[i];lean=w*.35*(-1)**i;q=np.linspace(0,1,7);wd=w*(1-q)**.82;cx=x_+lean*q**1.4;L=np.stack([cx-wd*(1+.22*(r[:7]-.5)),y_-hh*q],1);Rr=np.stack([cx+wd*(1+.22*(r[7:14]-.5)),y_-hh*(q+.03*(r[14:21]-.5)*(q<.98))],1);M=np.stack([cx-wd*(.22+.30*(r[21:28]-.5)),y_-hh*q],1)
            for sg in(-1,1):   # broken floor stones at its foot
                for j in range(2):o=np.array([x_+sg*w*(.95+.45*j),y_-H*.012*(1-j)]);z=w*(.42-.14*j)*min(1,b/dur*1.5);an=np.arange(5)/5*6.283+r[28+j+(sg>0)*2]*6;pl=o+np.stack([np.cos(an)*z,np.sin(an)*z*.62],1);cv2.fillPoly(im,[P8(pl)],tuple(float(v)*.82 for v in col),cv2.LINE_AA,4);cv2.polylines(im,[P8(pl)],True,(18,22,16),3,cv2.LINE_AA,4)
            cv2.fillPoly(im,[P8(np.vstack([L,Rr[::-1]]))],tuple(map(float,col)),cv2.LINE_AA,4);cv2.fillPoly(im,[P8(np.vstack([L,M[::-1]]))],tuple(map(float,lit)),cv2.LINE_AA,4)
            cv2.fillPoly(im,[P8(np.vstack([(M+3*Rr)[:4]/4,Rr[:4][::-1]]))],tuple(float(v)*.72 for v in col),cv2.LINE_AA,4)
            for j in range(5):   # chipped edges and cracks
                v=.10+.16*j+.05*r[32+j%8];yy=y_-hh*v;ww=w*(1-v)**.82;c0=x_+lean*v**1.4;sg=1 if j%2 else -1;cv2.polylines(im,[P8([(c0+sg*ww*.95,yy),(c0+sg*ww*.45,yy-hh*.035),(c0+sg*ww*.12,yy-hh*.012)])],False,tuple(float(q_)*.45 for q_ in col),max(2,int(w*.045)),cv2.LINE_AA,4)
            cv2.polylines(im,[P8(np.vstack([L,Rr[::-1]]))],False,(18,22,16),max(3,int(w*.085)),cv2.LINE_AA,4);cv2.polylines(im,[P8(M)],False,(40,52,40),2,cv2.LINE_AA,4)
        return im
    f.fx='KAANTE';return f
def DARAR(cx,cy,at=0.,r=.35,n=9,seed_=4,v=1.,sp_=1.6,col=(255,215,150),core=(255,250,245),clip=None,sq=.7):
    """a crack runs over the shield (places in parts of the painted place)"""
    G=rng_(seed_);B=[]
    for i in range(n):
        a=i/n*6.283+G.normal(0,.18);p=[(cx,cy)];l=r*G.uniform(.55,1.);m=14
        for j in range(m):a+=G.normal(0,.26);p.append((p[-1][0]+cos(a)*l/m,p[-1][1]+sin(a)*l/m*16/9*sq))
        B.append((0.,p,1.))
        for j in G.integers(3,m-2,2):
            a2=a+G.choice([-1,1])*G.uniform(.5,1.);p2=[p[j]]
            for _ in range(7):a2+=G.normal(0,.3);p2.append((p2[-1][0]+cos(a2)*l/m*.8,p2[-1][1]+sin(a2)*l/m*.8*16/9*sq))
            B.append((j/m,p2,.6))
    def f(im,t,u,T_,key,view=None):
        b=(t-at)*sp_
        if b<=0:return im
        L=np.zeros((H,W),np.uint8)
        for d,p,w in B:
            k=np.clip(b-d,0,1)
            if k<=0:continue
            Q=np.array([[float(c) for c in view.p(*q)] for q in p]);n_=k*(len(Q)-1);i=int(n_);Q=np.vstack([Q[:i+1],Q[i]+(Q[min(i+1,len(Q)-1)]-Q[i])*(n_-i)]);cv2.polylines(L,[np.int32(np.clip(Q,-4000,4000)*16)],False,int(255*w),max(1,int(min(6.,2.0*w/view.w**.62))),cv2.LINE_AA,4)
        if clip:M=np.zeros((H,W),np.uint8);cv2.fillPoly(M,[np.int32([[float(c)*16 for c in view.p(*q)] for q in clip])],255,cv2.LINE_AA,4);L=(L.astype(np.uint16)*M//255).astype(np.uint8)
        g=L.astype(f32)/255;v_=val(v,t)*(1+.8*np.exp(-(t-at)*3.));return im+((cv2.GaussianBlur(g,(0,0),1.))[...,None]*f32(core)+(cv2.GaussianBlur(g,(0,0),11)*1.5*min(1.,view.w**.5*1.25))[...,None]*f32(col))*v_
    f.view=True;f.fx='DARAR';return f
GUMBAD=[(.525+.400*np.cos(a),.62-.492*np.sin(a)) for a in np.linspace(0,np.pi,50)]
# ---------- living bodies ----------
def lehra(name,amp=1.,sp_=1.6,top=.62):
    """a raised snake breathes and sways: the higher, the more"""
    h=S[name][0].shape[0]
    def g(x,y,t):
        k=np.clip(1-y/h/top,0,1)**1.4;return x-h*.022*amp*k*sin(t*sp_)-h*.006*amp*sin(t*sp_*1.7+y/h*5)*k,y+h*.006*amp*k*sin(t*sp_*1.3+1)
    return g
def rengna(name,amp=1.,sp_=7.,lam=.42,head=.16):
    """a snake lying across the picture crawls: waves run from the head (right) to the tail"""
    h,w=S[name][0].shape[:2]
    def g(x,y,t):
        k=np.clip((w*(1-head)-x)/(w*.35),0,1);return x+w*.004*amp*sin(t*sp_*.5),y+h*.055*amp*k*sin(x/w/lam*6.283+t*sp_)
    return g
def chaadar(name,amp=1.,sp_=3.2,y0=.34,wide=.10,cx=.5):
    """cloak and hair move in the wind"""
    h,w=S[name][0].shape[:2]
    def g(x,y,t):
        k=np.clip((y/h-y0)/(1-y0),0,1);d=np.clip((np.abs(x/w-cx)-wide)/.25,0,1);a=amp*h*.016*k*d;hr=np.clip((.13-y/h)/.13,0,1)*amp*h*.004;return x+a*(sin(t*sp_-y/h*7)+.4*sin(t*sp_*2.1-y/h*13))+hr*sin(t*sp_*1.7+y*.01),y+a*.35*sin(t*sp_*1.2+x/w*6)
    return g
def KAAL(name='kv_khada',X=.5,Y=.98,h=.9,v=1.,flip=False,amp=1.,x2=None,h2=None,y2=None,dark=0.,aag=.10,**k):
    """Kaalvyaghra with his dark fire"""
    q=lambda a,b:(a if b is None else (lambda t,a=a,b=b:val(a,t)))
    o=O(name,X,Y,h,x2=x2,y2=y2,h2=h2,flip=flip,warp=chaadar(name,amp) if name in('kv_khada','br_khada','kv_hamla') else k.pop('warp',None),dark=dark,**k)
    def f(im,t,u,T_,key):
        e=ease(u);m=lambda a,b:val(a,t)+((b-val(a,t))*e if b is not None else 0)
        if val(v,t)>0:im=KAALAAG(name,m(X,x2),m(Y,y2),m(h,h2),v,flip,aag)(im,t,u,T_,key)
        return o(im,t,u,T_,key)
    f.actor=name;f.fx='KAALAAG';return f
def FILMWAY(f1,at,f2):
    """hard change inside one shot"""
    def f(t,u,T_):return f1(t,u,T_) if t<at else f2(t-at,u,T_)
    for q in('bg','items','key','snd','actor','amb'):
        if hasattr(f1,q):setattr(f,q,getattr(f1,q))
    return f
def SAPNA(shot,v=1.):
    """a vision: seen as if through moving light"""
    def f(t,u,T_):
        im=shot(t,u,T_).astype(f32);r=np.hypot(U/W,V/H*.75);a=16*np.clip(r-.16,0,1)*val(v,t);im=cv2.remap(im,(U+W/2-.5+a*sin(V*.012+t*3)).astype(f32),(V+H/2-.5+a*.7*sin(U*.010+t*2.3)).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);g=im.mean(2,keepdims=True);im=(g+(im-g)*.80)*f32([1.16,1.02,.86]);n=wrap(MIST,U*.6+t*60,V*.6)[...,None];e=s(.24,.56,r)[...,None];return im*(1-.78*e)+e*f32([235,150,50])*(.30+.75*n)
    for q in('bg','items','key','snd','actor','amb'):
        if hasattr(shot,q):setattr(f,q,getattr(shot,q))
    f.fx='SAPNA';return f
def GEMDIVE(shot,X=.5,Y=.5,at=0.,d=.9,**k):
    """the camera goes into the stone and comes out in the next picture"""
    return IRIS(sh('R5',(.5,.4,.3),(.5,.4,.28),GEM(X,Y,.62,1.1,rays=.7),blur=12,dim=.35),shot,at,d,lambda t:X*W,lambda t:(Y+.02)*H,26)
def PADCHAAP(X=0.,v=1.):
    f=lambda im,t,u,T_,key:im;f.fx='';return f
def RAUSHAN(at=0.,d=.5,v=1.,col=(1.25,1.12,.98)):
    """light fills the whole place"""
    def f(im,t,u,T_,key):k=float(s(at,at+d,t))*v;fl=max(0.,1-abs(t-at-d*.4)/.30)*v;return im*(1+k*f32(col)*.75)+k*f32([26,14,6])+fl*f32([120,105,85])
    f.fx='RAUSHAN';return f
def CHINGARI(X=.5,Y=.6,n=50,v=1.,col=(255,190,100),spread=.25,rise=.35,seed_=12):
    """small lights go up"""
    R=rng_(seed_).random((n,5))
    def f(im,t,u,T_,key):
        L=np.zeros((H,W),f32);G=L.copy()
        for a,b,c,d,e in R:
            q=(t*(.25+.35*b)+c)%1;x=(val(X,t)+(a-.5)*2*spread+.02*sin(t*2+d*9))*W;y=(val(Y,t)+.12*(d-.5)-rise*q)*H;dot(G if e>.6 else L,x,y,1.6+3.4*d*(1-q*.5),sin(pi*q)*1.1)
        return im+(L[...,None]*f32(col)+G[...,None]*f32([130,215,255]))*val(v,t)
    f.fx='CHINGARI';return f
def NADI(v=1.,sp_=60):
    """the glowing water flows: light runs over everything that is turquoise and bright (put it first)"""
    def f(im,t,u,T_,key):
        m=np.clip((np.minimum(im[...,0],im[...,1])-im[...,2]-45)/60,0,1);n=wrap(MIST,U*.55-t*sp_*.5,V*1.5+t*sp_*1.5)*.65+wrap(MIST2,U*.35+t*sp_*.3,V*1.1+t*sp_*2.2)*.35;return im*(1+(m*(n*.95-.42)*v)[...,None])+(m*np.clip(n-.62,0,1)*1.5*v)[...,None]*f32([150,150,95])
    f.fx='NADI';return f
def KAVACH(cx=.525,cy=.62,rx=.405,ry=.50,v=1.,sp_=.45,hit=None):
    """light runs over the dome of N1 (middle, half width and half height of the dome in parts of the place)"""
    def f(im,t,u,T_,key,view=None):
        a,b=view.p(cx,cy);c,_=view.p(cx+rx,cy);_,d=view.p(cx,cy-ry);x=(U+W/2-a)/max(1,c-a);y=(V+H/2-b)/max(1,b-d);r=np.hypot(x,y);m=np.clip((1-r)/.02,0,1)*np.clip(-y*6+.6,0,1);ed=np.exp(-((r-.985)/.018)**2)*np.clip(-y*6+.6,0,1);p=((t*sp_)%1.6-.3);sw=np.exp(-((x*.6-y*.8-p*2+1)/.10)**2)+.6*np.exp(-((x*.6-y*.8-p*2+1.35)/.05)**2);n=wrap(MIST,U*.8+t*40,V*.8);k=val(v,t);return im+((m*sw*(.35+.5*n)*(.3+.7*r**3))[...,None]*f32([235,220,190])*.60+(ed*(.5+.5*n))[...,None]*f32([255,225,170])*.75)*k
    f.view=True;f.fx='KAVACH';return f

_S.AMB.update(kamra=[(_S.crickets,.012),(lambda x:_S.wind(x,15,140,420),.02)],raat_rasta=[(_S.crickets,.014),(lambda x:_S.wind(x,14,140,620),.045)])
BOX.update(G1=Box(.5,.52,.5,.5,.52,.48,.25))
_S.AMB['chot']=[(lambda x:_S.rumble(x,31),.045),(lambda x:_S.wind(x,18,90,320),.035)]
def DARWAZA(x0=.419,x1=.586,y0=.486,y1=.80,at=.2,d=1.1,col=(255,235,190)):
    """the stone door slides apart, light comes through (places in parts of the painted place)"""
    def f(im,t,u,T_,key,view=None):
        k=float(s(at,at+d,t))
        if k<=0:return im
        a,b=[int(float(v)) for v in view.p(x0,y0)];c,e=[int(float(v)) for v in view.p(x1,y1)];X0,X1,Y0,Y1=max(0,a),min(W,c),max(0,b),min(H,e)
        if X1-X0<8 or Y1-Y0<8:return im
        o=im[Y0:Y1,X0:X1].copy();h,w=o.shape[:2];m=w//2;sft=int(k*m*.94);yy=np.linspace(0,1,h)[:,None];xx=np.abs(np.linspace(-1,1,w))[None];L=(f32(col)[None,None]*(1.05-.25*yy*0-.18*xx)[...,None]).astype(f32);n=wrap(MIST,U[Y0:Y1,X0:X1]*.8+t*60,V[Y0:Y1,X0:X1]*.8);L=L*(.86+.25*n)[...,None];L=np.broadcast_to(L,o.shape).copy();L[:,:max(0,m-sft)]=o[:,sft:m];r=w-m;L[:,m+sft:]=o[:,m:w-sft];im[Y0:Y1,X0:X1]=L
        sh_=np.zeros((H,W),f32);sh_[Y0:Y1,X0+m-sft:X0+m+sft]=1;g=cv2.resize(cv2.GaussianBlur(cv2.resize(sh_,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),14),(W,H));return im+g[...,None]*f32(col)*.75
    f.view=True;f.fx='DARWAZA';return f
def PARIKSHA(k,st,bg,c0,c1,at,size=300):
    """the name of a trial in front of its stone disc"""
    f=sh(bg,c0,c1,RIM(.5,.46,.34,lambda t:.5*s(at,at+.3,t)),CHAKRA(k,.5,lambda t:.46-.9*(1-float(back_(np.clip(t/.34,0,1),1.1))),.48,ang=lambda t:-1.9*(1-s(.1,at+.15,t))+.05*t,glow=lambda t:.50*s(at-.1,at+.2,t),v=False),NAAM(st,.5,.46,size,at=at),CHINGARI(.5,.9,34,.8),KAMP(lambda t:7*np.exp(-abs(t-.32)*9)+9*np.exp(-max(0,t-at)*7)*(t>at)),blur=9,dim=.5);return f
def RAKH(v=.5,col=(150,150,165),n=60,seed_=21):
    """ash that sinks slowly"""
    R=rng_(seed_).random((n,5))
    def f(im,t,u,T_,key):
        L=np.zeros((H,W),f32)
        for a,b,c,d,e in R:dot(L,((a+.03*sin(t*.8+c*9)+t*.02*(d-.5))%1)*W,((b+t*(.05+.07*d))%1.1-.05)*H,1.2+3.4*e**2,(.25+.5*c)*v)
        return im+L[...,None]*f32(col)
    f.fx='RAKH';return f
def LAALI(v=.35,col=(30,30,150)):
    """red light of danger from the edges"""
    def f(im,t,u,T_,key):e=s(.20,.62,np.hypot(U/W,V/H*.75));return im*(1-.30*e[...,None])+e[...,None]*f32(col)*val(v,t)*(1+.25*sin(t*4.2))
    f.fx='LAALI';return f
def YAAD(im,t,u,T_,key):
    """an old memory: brown, pale"""
    g=im.mean(2,keepdims=True);im=(g+(im-g)*.30)*f32([.72,.93,1.14]);e=s(.26,.60,np.hypot(U/W,V/H*.8))[...,None];return im*(1-.6*e)
YAAD.fx='YAAD'

# ---------- scenes 11 to 15 ----------
def SDARAR(X,Y,at=0.,r=.25,n=9,seed_=4,v=1.,sp_=2.,col=(255,190,90),sq=1.,mask=None):
    """cracks in parts of the screen (on armour, stone); mask=(name,X,Y,h,flip): only on this figure"""
    g=DARAR(X,Y,at,r,n,seed_,v,sp_,col,sq=sq);V_=type('V',(),{})();V_.p=lambda a,b:(a*W,b*H);V_.w=.5
    def f(im,t,u,T_,key):
        if mask is None:return g(im,t,u,T_,key,V_)
        o=g(np.zeros_like(im),t,u,T_,key,V_);n_,x_,y_,h_=[val(q,t) if callable(q) else q for q in mask[:4]];P=S[n_];sh_,sw=P[0].shape[:2];z=h_*H/sh_;xs=(U+W/2-x_*W)/z*(-1 if len(mask)>4 and mask[4] else 1)+sw/2;ys=(V+H/2-y_*H)/z+sh_;a=tex(P,xs,ys,z)[...,3:].astype(f32)/255;return im+o*a
    f.fx='DARAR';return f
def BANDHAN(X,Y,w,h,n=4,at=0.,dur=.35,snap=None,th=.050,seed_=1,glow=.6):
    """n chains go round a body: middle X, from Y (lowest) up over the height h, half width w"""
    r=rng_(seed_);L=[]
    for i in range(n):
        k=(i+.5)/n;y=Y-h*k;sg=(-1)**i;w_=w*(1.12-.45*k);d=r.uniform(.02,.05)*sg;L.append(ZANJEER([(X-w_*sg,y-d),(X-w_*.4*sg,y+.05),(X+w_*.4*sg,y+.05),(X+w_*sg,y+d)],th,grow=(lambda t,a=at+i*.09:s(a,a+dur,t)),snap=None if snap is None else snap+i*.03,glow=glow,seed_=seed_*7+i))
    return L
def AADHA(f1,f2,x=.5,at=0.,tilt=.10,col=(255,140,220)):
    """two pictures, one line of light between them; it opens at the second `at`"""
    def f(t,u,T_):
        a=f1(t,u,T_).astype(f32);b=f2(t,u,T_).astype(f32);k=float(s(at,at+.22,t));xl=(1.15+(val(x,t)-1.15)*k)*W+tilt*(V)+7*sin(V*.05+t*31)*0;d=(U+W/2)-xl;m=np.clip(d/3+.5,0,1)[...,None];o=a*(1-m)+b*m;return o+(np.exp(-(d/5)**2))[...,None]*f32([255,245,255])*.9*(k>.02)+(np.exp(-(d/46)**2))[...,None]*f32(col)*.55*(k>.02)
    f.bg=getattr(f1,'bg',None);f.key=getattr(f1,'key','dark');f.items=();f.actor='aadha';f.snd=();return f
_MK=[]
def _mark(N=900):
    """the sign: a coiled cobra with an open hood. Blue body, golden lines; K: in which order it is drawn (0..1)"""
    if _MK:return _MK[0]
    L=np.zeros((N,N),np.uint8);G=L.copy();K=np.ones((N,N),f32);px=lambda x,y:(int((x*.5+.5)*N*16),int((y*.5+.5)*N*16));q=np.linspace(0,1,260);an=(-.35+q*3.70)*pi;x=np.cos(an)*(.80-.34*q);y=.66-.34*q+np.sin(an)*(.24-.07*q);e=np.array([x[-1],y[-1]]);k=np.linspace(0,1,110)[:,None];d=np.array([x[-1]-x[-2],y[-1]-y[-2]]);d/=np.hypot(*d);p1,p2,p3=e+d*.34,np.array([.26,.10]),np.array([.0,-.40]);B=(1-k)**3*e+3*k*(1-k)**2*p1+3*k*k*(1-k)*p2+k**3*p3;P=np.vstack([np.stack([x,y],1),B[1:]]);D=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];q=np.linspace(0,D[-1],420);P=np.stack([np.interp(q,D,P[:,0]),np.interp(q,D,P[:,1])],1);n=len(P)
    for i in range(n-1):
        t=i/n;w=N*(.016+.062*min(1,t*2.4));a,b=px(*P[i]),px(*P[i+1]);cv2.line(L,a,b,0,int(w+N*.034),cv2.LINE_AA,4);cv2.line(G,a,b,0,int(w+N*.034),cv2.LINE_AA,4);T_=[np.int32([px(*p) for p in P[max(0,i-14):i+2]])];cv2.polylines(L,T_,False,255,max(2,int(w)),cv2.LINE_AA,4);cv2.polylines(G,T_,False,255,max(2,int(w*.26)),cv2.LINE_AA,4);cv2.line(K,a,b,.80*t,int(w+N*.02),cv2.LINE_8,4)
    hy=np.linspace(-.84,-.12,60);hw=.46*np.sin(np.clip((hy+.84)/.72,0,1)**.74*pi)**.75+.05;H_=np.int32([px(a,b) for a,b in zip(np.r_[hw,-hw[::-1]],np.r_[hy,hy[::-1]])]);cv2.fillPoly(L,[H_],0,cv2.LINE_AA,4);cv2.polylines(L,[H_],True,0,int(N*.045),cv2.LINE_AA,4);cv2.polylines(G,[H_],True,0,int(N*.045),cv2.LINE_AA,4);cv2.fillPoly(L,[H_],255,cv2.LINE_AA,4);cv2.fillPoly(G,[H_],0,cv2.LINE_AA,4);cv2.fillPoly(K,[H_],.88,cv2.LINE_8,4)
    for sg in(-1,1):
        q=np.linspace(0,2*pi,40);sp_=lambda k:np.int32([px(sg*(.225+.075*k*np.cos(a)+.05*k*np.sin(a)),-.46+.125*k*np.sin(a)) for a in q]);cv2.fillPoly(L,[sp_(.55)],0,cv2.LINE_AA,4);cv2.polylines(G,[sp_(1.)],True,255,int(N*.013),cv2.LINE_AA,4)
    cv2.polylines(G,[np.int32([px(a*.88,b*.88-.055) for a,b in zip(np.r_[hw,-hw[::-1]],np.r_[hy,hy[::-1]])])],True,255,int(N*.008),cv2.LINE_AA,4)
    for yy,w_ in((-.52,.10),(-.44,.10),(-.36,.095),(-.28,.085),(-.20,.07)):cv2.ellipse(G,px(0,yy-.03),(int(w_*N*8),int(.035*N*8)),0,20,160,255,int(N*.011),cv2.LINE_AA,4)
    hd=np.int32([px(a,b) for a,b in((0,-1.),(.075,-.985),(.135,-.90),(.150,-.80),(.105,-.70),(.045,-.625),(0,-.61),(-.045,-.625),(-.105,-.70),(-.150,-.80),(-.135,-.90),(-.075,-.985))]);cv2.fillPoly(G,[hd],0,cv2.LINE_AA,4);cv2.polylines(G,[hd],True,0,int(N*.03),cv2.LINE_AA,4);cv2.polylines(L,[hd],True,0,int(N*.030),cv2.LINE_AA,4);cv2.fillPoly(L,[hd],255,cv2.LINE_AA,4);cv2.fillPoly(K,[hd],.96,cv2.LINE_8,4)
    for sg in(-1,1):e_=np.int32([px(sg*a,b) for a,b in((.045,-.765),(.105,-.80),(.115,-.835),(.070,-.815))]);cv2.fillPoly(L,[e_],0,cv2.LINE_AA,4);cv2.fillPoly(G,[e_],255,cv2.LINE_AA,4)
    _MK.append((L.astype(f32)/255,G.astype(f32)/255,cv2.GaussianBlur(K,(0,0),2)));return _MK[0]
def NISHAAN(X,Y,h,v=1.,draw=1.,rot=0.,skin=1.):
    """the blue and golden mark on the palm: it draws itself, then glows. X,Y its middle, h its height (parts of the picture height)"""
    def f(im,t,u,T_,key):
        d=float(np.clip(val(draw,t),0,1));v_=val(v,t)
        if d<=0:return im
        L,G,K=_mark();N=L.shape[0];z=val(h,t)*H/N;r=val(rot,t);c,q=cos(r)*z,sin(r)*z;M=f32([[c,-q,val(X,t)*W-(c-q)*N/2],[q,c,val(Y,t)*H-(q+c)*N/2]]);fl=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR
        if z<.6:k=.5;L,G,K=[cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) for a in(L,G,K)];M[:,:2]/=k
        w=lambda a,b=0:cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=b)
        L,G=w(L),w(G)
        if d<1:R=np.clip((d*1.02-w(K,1.))/.03,0,1);ed=np.exp(-((d-w(K,1.))/.03)**2)*L;L,G=L*R,G*R
        g=cv2.resize(cv2.GaussianBlur(cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9),(W,H));k=v_*(1+.12*sin(t*4.4));m=np.maximum(L,G)*min(1.,v_*2);im=im+(g[...,None]*f32([255,165,60])*.62)*k;c_=(np.clip(L-G,0,1)[...,None]*f32([250,150,30])*.88+G[...,None]*f32([70,200,255]))*min(1.15,.45+.62*k);im=im*(1-m[...,None])+m[...,None]*c_
        if d<1:im=im+ed[...,None]*f32([255,240,210])*.9
        return im
    f.fx='NISHAAN';return f
def RAJUPAR(a,b,size,v=1.):
    """Raj seen from straight above: black hair, red shirt, open hand with the shining mark (place parts)"""
    def f(im,t,u,T_,key,view=None):
        x,y=[float(q) for q in view.p(a,b)];z=val(size,t)*W/view.w;E=lambda cx,cy,rx,ry,an,c:cv2.ellipse(im,(int((x+cx*z)*16),int((y+cy*z)*16)),(max(1,int(rx*z*16)),max(1,int(ry*z*16))),an,0,360,c,-1,cv2.LINE_AA,4);sh_=np.exp(-(((U+W/2-x-z*.08)/(z*1.0))**2+((V+H/2-y-z*.10)/(z*.62))**2));im*=(1-.45*sh_)[...,None];o=(22,16,16);sw=.03*sin(t*1.4)
        for sg in(-1,1):E(sg*.66,.16+sw*sg,.30,.135,sg*24,o);E(sg*.66,.16+sw*sg,.27,.105,sg*24,(96,140,196));E(sg*.92,.30+sw*sg,.125,.10,sg*24,o);E(sg*.92,.30+sw*sg,.10,.075,sg*24,(110,156,212))
        E(0,0,.66,.34,0,o);E(0,0,.625,.305,0,(58,50,150));E(0,.02,.30,.28,0,(46,40,122));E(0,-.10,.10,.24,0,(226,228,232));E(0,-.02,.30,.31,0,o);E(0,-.02,.27,.28,0,(34,28,28))
        for k in range(9):an=k/9*6.283;cv2.line(im,(int((x+cos(an)*.05*z)*16),int((y-.02*z+sin(an)*.05*z)*16)),(int((x+cos(an+.35)*.25*z)*16),int((y-.02*z+sin(an+.35)*.25*z)*16)),(62,54,52),max(1,int(.022*z)),cv2.LINE_AA,4)
        return SHINE(x-.92*z,y+.30*z,max(4,.10*z),val(v,t),.8,1.)(im,t)
    f.view=True;f.fx='RAJ';f.actor='raj_upar';return f
def SHEERSHAK(at=0.):
    """the title card"""
    A_=TEXT('THE SNAKE MASTER',.5,.47,186,(92,214,255),at=at,ew=9);
    R=rng_(17).random((90,4))
    def f(im,t,u,T_,key):
        b=t-at
        if b<0:return im
        im=im+(np.exp(-(((U+W/2-W*.5)/(W*.36))**2+((V+H/2-H*.47)/(H*.20))**2))*(.7*np.exp(-b*4)+.22))[...,None]*f32([140,190,255]);z=A_(np.zeros((H,W,3),f32),t,u,T_,key);m=np.clip(z.max(2)/235,0,1);im=A_(im,t,u,T_,key);xx=(U+(V+H/2-H*.44)*.5)/W;p=(b*.85)%1.6-.75;im=im+(np.exp(-((xx-p)/.035)**2)*m)[...,None]*f32([190,225,240])*.8;P=np.zeros((H,W),f32)
        for q,w_,c,d in R:
            l=b/(.5+.7*c)
            if l<1:an=q*6.283;rd=W*(.10+.42*w_)*(1-(1-l)**2.5);dot(P,W*.5+cos(an)*rd,H*.46+sin(an)*rd*.45+H*.15*l*l,1.6+2.8*d,(1-l)*1.1)
        return im+P[...,None]*f32([150,215,255])
    f.fx='SHEERSHAK';f.actor='naam';f.snd=();return f
def SHARDS(X,Y,at=0.,n=22,seed_=5,col=(70,60,64),size=1.,v=1.,wide=.09):
    """pieces of black armour fly off"""
    R=rng_(seed_).random((n,6))
    def f(im,t,u,T_,key):
        b=t-at
        if b<=0:return im
        for a,c,d,e,g,h_ in R:
            an=a*6.283;sp_=(.18+.60*c)*v;x=(val(X,t)+(e-.5)*2*wide+cos(an)*sp_*b*(1-.18*b))*W;y=(val(Y,t)+(g-.5)*3.4*wide+sin(an)*sp_*b*.9-.10*b+.42*b*b)*H;s_=H*(.012+.045*d*d)*size;ro=b*9*(e-.5)+a*6;m=5;q=np.arange(m)/m*6.283+ro;rr=s_*(.6+.7*rng_(int(a*9999)).random(m));P=np.stack([x+np.cos(q)*rr,y+np.sin(q)*rr*.75],1)
            if y>H+s_ or x<-s_ or x>W+s_:continue
            k=.7+.9*g;cv2.fillPoly(im,[np.int32(P*16)],tuple(float(min(255,w*k)) for w in col),cv2.LINE_AA,4);cv2.polylines(im,[np.int32(P[:3]*16)],False,(200,150,190),max(1,int(s_*.07)),cv2.LINE_AA,4);cv2.polylines(im,[np.int32(P*16)],True,(16,10,12),max(1,int(s_*.07)),cv2.LINE_AA,4)
        return im
    f.fx='SHARDS';return f
def UTHAN(v=1.,n=40,seed_=9):
    """little stones and dust rise from the ground when the great force wakes"""
    R=rng_(seed_).random((n,5))
    def f(im,t,u,T_,key):
        k=val(v,t)
        if k<=.01:return im
        for a,b,c,d,e in R:
            q=(t*(.35+.4*b)+c)%1;x=a*W;y=(1.05-.75*q*k)*H;s_=H*(.004+.012*d*d);an=t*3*(e-.5)+a*6;P=np.array([(x+cos(an+j)*s_*(1 if j%2 else .7),y+sin(an+j)*s_) for j in(0,1.5,2.9,4.6)]);al=sin(pi*q)
            if al>.15:cv2.fillPoly(im,[np.int32(P*16)],(70,62,66),cv2.LINE_AA,4)
        return im
    f.fx='UTHAN';return f
