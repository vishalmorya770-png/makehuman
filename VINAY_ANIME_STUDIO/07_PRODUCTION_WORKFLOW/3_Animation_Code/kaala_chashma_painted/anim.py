"""Kaala Chashma, Tavish style: opening sample (0 to 22 s). python3 anim.py stills OUT f f f | movie OUT"""
import cv2,numpy as np,json,sys,subprocess
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);f32=np.float32
W,H,FPS=1920,1080,24;K='/tmp/k/';F3='/mnt/project-files/film03-kaala-chashma/'
END=22.0;N=int(END*FPS)
U,V=np.meshgrid(np.arange(W,dtype=f32)-W/2+.5,np.arange(H,dtype=f32)-H/2+.5)
s=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
sin,cos,pi=np.sin,np.cos,np.pi
Z=np.load(K+'art.npz');half=lambda i:cv2.resize(i,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
T={}
for k in Z.files:
    q=Z[k];T[k]=[q] if k in('road','sky') else [q,half(q)]
    if k in('front','back','shout','glasses'):T[k].append(half(T[k][1]));T[k].append(half(T[k][2]));T[k].append(half(T[k][3]))
TL=json.load(open(F3+'sound/timeline.json'));CAPS=[c for c in TL['caps'] if c[0]<END]
R=np.random.default_rng(5)
def noise(h,w,sc,seed):
    r=np.random.default_rng(seed);o=0
    for k,a in((1,1.),(2,.55),(4,.3)):
        q=cv2.GaussianBlur(np.tile(r.random((h,w)).astype(f32),(3,3)),(0,0),sc/k)[h:2*h,w:2*w];o=o+a*(q-q.mean())/q.std()
    o=(o-o.min())/(o.max()-o.min());return s(.35,.85,o).astype(f32)
MIST=noise(256,512,22,1);MIST2=noise(256,512,14,2)
def wrap(t,x,y):
    h,w=t.shape[:2];return cv2.remap(t,np.mod(x,w).astype(f32),np.mod(y,h).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def over(C,L):ia=255-L[...,3:].astype(np.uint16);return np.minimum(255,L+(C*ia+127)//255).astype(np.uint8)
def tex(P,X,Y,z):
    l=int(np.clip(np.floor(np.log2(1/max(z,1e-6))+.35),0,len(P)-1));k=2**l
    return cv2.remap(P[l],((X+.5)/k-.5).astype(f32),((Y+.5)/k-.5).astype(f32),cv2.INTER_LINEAR if z<.9 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
def grid(cx,cy,h,rot=0.,n=1):
    z=H/h;u,v=U[::n,::n],V[::n,::n];c,q=cos(rot),sin(rot);return (u*c+v*q)/z+cx,(-u*q+v*c)/z+cy,z
def vs(X,Y,cx,cy,w,h,O,k):
    """open or close an eye or a mouth: heights up to h become h*k, blending out to O"""
    m=1-s(w*.8,w*1.25,np.abs(X-cx));d=np.abs(Y-cy);kk=1+(k-1)*m
    r=np.where(d<h*kk,d/np.maximum(kk,.04),np.where(d<O,h+(d-h*kk)*(O-h)/np.maximum(O-h*kk,1),d));return cy+np.sign(Y-cy)*r
def irises(X,Y,eyes,dx,dy=0.):
    m=0
    for cx,cy,w,h in eyes:m=m+(1-s(w*.45,w,np.abs(X-cx)))*(1-s(h*.5,h,np.abs(Y-cy)))
    return X-dx*m,Y-dy*m
def hair(X,Y,cx,cy,t,wind,rad=330):
    r=np.hypot(X-cx,(Y-cy)*1.05);w=s(rad*.55,rad*1.15,r)*(1-s(cy+20,cy+170,Y));p=2*pi*1.15*t-.009*Y-.006*X
    return X-wind*w*(sin(p)+.45*sin(2.1*p+1)+.35),Y+wind*.45*w*sin(p+.8)
# ---------- worlds ----------
VPX,VPY=672.,480.
def road(t,k=1.,ox=0.,oy=0.,blur=0.,mist=1.,lamp=1.,dim=1.):
    """painted night road; k pushes the camera towards the vanishing point"""
    n=2 if blur>=3 else 1;u,v=U[::n,::n],V[::n,::n];s0=1072/1920;bx=655+u*s0+ox;by=331+v*s0+oy
    kk=k
    x=VPX+(bx-VPX)/kk;y=VPY+(by-VPY)/kk;im=cv2.remap(T['road'][0],(x*2+.5).astype(f32),(y*2+.5).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(f32)
    # flickering lamps
    g=0
    for i,(lx,ly,r) in enumerate(((383,125,60),(1012,124,60),(537,302,34),(832,302,34),(592,371,20),(775,371,20))):
        fl=1+.10*sin(t*13+i*2)+(-.75 if i==1 and (sin(t*7.1)+sin(t*17.3))>1.35 else 0);r2=(x-lx)**2+((y-ly))**2;g=g+(np.exp(-r2/(2*(r*.35)**2))*.45+np.exp(-r2/(2*(r*2.0)**2))*.16)*(fl*lamp-.55)
    im+=g[...,None]*f32([120,190,215]);r2=(x-860)**2+(y-132)**2;im+=(np.exp(-r2/(2*85**2))*.16*(1+.1*sin(t*.9)))[...,None]*f32([230,200,150])
    # puddles shimmer with the lamp light
    sh=wrap(MIST2,x*2.2+9*t,y*7-30*t)*s(500,560,y);im*=(1+.22*(sh-.4)*s(500,600,y))[...,None]
    m=wrap(MIST,x*.55-15*t,y*1.5+3*sin(t*.6))*np.exp(-((y-492)/52)**2)*.62+wrap(MIST2,x*.42+22*t,y*1.1+70)*np.exp(-((y-590)/75)**2)*.40
    a=np.clip(m*mist,0,.8)[...,None];im=im*(1-a)+f32([150,128,98])*a
    if n>1:im=cv2.resize(cv2.GaussianBlur(im,(0,0),blur/n),(W,H),interpolation=cv2.INTER_LINEAR)
    return im*dim
def strip_town(seed,w=2600,h=520):
    r=np.random.default_rng(seed);L=np.zeros((h,w,4),f32)
    for i in range(16):
        x=int(r.random()*w);bw,bh=r.integers(90,190),r.integers(130,330);c=f32([62,44,28])*r.uniform(.8,1.15)
        for o in(0,-w):
            cv2.rectangle(L,(x+o,h-int(bh)),(x+o+int(bw),h),(*c.tolist(),255),-1)
            for wy in range(h-int(bh)+18,h-60,30):
                for wx in range(12,int(bw)-16,26):
                    if (wx*7+wy*13+i*5)%11<3:cv2.rectangle(L,(x+o+wx,wy),(x+o+wx+11,wy+14),(95,165,205,255),-1)
    return L
def strip_trees(seed,w=2600,h=620,base=(46,44,20)):
    r=np.random.default_rng(seed);L=np.zeros((h,w,4),f32)
    for i in range(11):
        x=(i+r.uniform(-.25,.25))*w/11;th=r.uniform(260,520);y=h-th
        for o in(-w,0,w):cv2.line(L,(int(x+o),h),(int(x+o),int(y+60)),(26,24,20,255),int(16+th*.02))
        for j in range(150):
            a,q=r.random()*6.28,np.sqrt(r.random());px,py=x+cos(a)*q*th*.36,y+90+sin(a)*q*th*.27;lit=r.uniform(.55,1.)*(1.35-.6*(py-y)/th);c=[b*lit for b in base];rr=int(r.uniform(9,30))
            for o in(-w,0,w):cv2.ellipse(L,(int(px+o),int(py)),(rr,int(rr*.7)),r.uniform(0,180),0,360,(*c,255),-1,cv2.LINE_AA)
    for i in range(500):
        x=r.random()*w;hh=r.uniform(20,80);cv2.line(L,(int(x),h),(int(x+r.uniform(-14,14)),int(h-hh)),(34,46,22,255),4,cv2.LINE_AA)
    return L
def hb(L,k):return cv2.blur(np.tile(L,(1,3,1)),(k,1))[:,L.shape[1]:2*L.shape[1]]
TOWN=cv2.GaussianBlur(hb(strip_town(3),16),(0,0),2.2);TREES=cv2.GaussianBlur(hb(strip_trees(4),44),(0,0),1.5)
q=T['road'][0][1130:1500,560:2160].astype(f32);q=np.hstack([q,q[:,::-1]]);ROADS=cv2.resize(hb(q,120),(3200,420))
def side(t,sp=1.,near=1.,oy=0.,dim=1.):
    """the camera runs beside him: sky, town, trees and lamp posts slide past at different speeds"""
    h=H;im=T['sky'][0][30:30+H,int(8+(t*4)%50):int(8+(t*4)%50)+W].astype(f32)*f32([1.0,.95,.9]);g0=int(700+oy)
    def put(L,x,y0):
        w=L.shape[1];x=int(x)%w;q=L[:,x:x+W] if x+W<=w else np.hstack([L[:,x:],L[:,:x+W-w]])
        y1=min(H,y0+L.shape[0]);a0=max(0,y0);q=q[a0-y0:y1-y0];im[a0:y1]=im[a0:y1]*(1-q[...,3:]/255)+q[...,:3]
    put(TOWN,t*95*sp,g0-500);yy=V+H/2
    m=wrap(MIST,(U+t*130*sp)*.4,yy*.7)*np.exp(-((yy-g0+60)/130)**2)*.55;im[:]=im*(1-m[...,None])+f32([140,112,78])*m[...,None]
    put(TREES,t*620*sp,g0-596)
    # lamp posts whip past, each with a cone of light
    per=1500.;x0=-(t*1500*sp+500)%per-250;glow=np.zeros((H,W),f32);P=np.zeros((H,W,4),f32)
    for i in range(3):
        x=x0+i*per
        if -300<x<W+300:
            cv2.rectangle(P,(int(x),int(g0-640)),(int(x)+20,g0+18),(44,42,40,255),-1);cv2.line(P,(int(x)+10,int(g0-636)),(int(x)-120,int(g0-668)),(44,42,40,255),14);cv2.ellipse(P,(int(x)-140,int(g0-662)),(44,13),-8,0,360,(190,235,250,255),-1)
            lx=x-140;yy_=np.maximum(yy-(g0-660),0);X=U+W/2-lx;glow+=np.exp(-(X/(60+yy_*.42))**2)*np.exp(-yy_/700)*(yy>g0-660)*.30+np.exp(-(X**2+(yy-g0+660)**2)/(2*70**2))*.8
    P=cv2.blur(P,(int(54*sp)|1,1));im=im*(1-P[...,3:]/255)+P[...,:3]
    # pavement and wet road
    xs=int(t*1500*sp)%3200;q=np.hstack([ROADS[:,xs:],ROADS[:,:xs]])[:,:W];hh=H-g0
    if hh>0:
        q=cv2.resize(q,(W,max(hh,2)));im[g0:]=q[:hh]*1.05
        for a,b,c in((0,16,(92,86,78)),(16,40,(52,46,40))):im[g0+a:g0+b]=f32(c)*(1+.1*sin((np.arange(W)+t*1500*sp)*.02))[None,:,None]
        dx=(np.arange(W)+t*2100*sp)%900;d=(s(0,70,dx)*(1-s(330,400,dx)))[None,:,None];r=int(g0+hh*.86);im[r:r+14]=im[r:r+14]*(1-.6*d)+f32([170,165,150])*.6*d
    refl=glow.max(0,keepdims=True)*s(g0,g0+60,yy)*(1-s(g0+60,H+240,yy));im+=(glow*.8+refl*.55)[...,None]*f32([120,185,205])
    return im*dim,glow
# ---------- characters ----------
KP=np.array([0,.15,.35,.5,.65,.85,1.]);
def key(p,v):
    v=np.r_[v,v[0]];p=p%1;i=np.searchsorted(KP,p,side='right')-1;i=min(i,5);n=6;t=(p-KP[i])/(KP[i+1]-KP[i])
    a,b,c,d=v[(i-1)%n],v[i],v[i+1],v[(i+2)%n];return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
def runner(p,cx,cy,h,t,full=True):
    """side view run cycle. p: phase of the near leg. cx,cy: sprite point at screen centre, h: sprite pixels on screen height"""
    z=H/h;bob=-34*cos(4*pi*(p-.06));tl=np.radians(3.5*sin(4*pi*p)*.4+2)
    def M(*js):
        """joints: (pivot, extra turn in degrees, forward positive), outermost first"""
        A=np.eye(3)
        for (x,y),a in js:
            a=np.radians(a);c,q=cos(a),sin(a);A=A@np.array([[c,q,x-c*x-q*y],[-q,c,y+q*x-c*y],[0,0,1]])
        return A
    S=np.array([[z,0,W/2-cx*z],[0,z,H/2+(bob-cy)*z],[0,0,1]]);C=np.zeros((H,W,4),np.uint8);D=np.array([[2,0,.5],[0,2,.5],[0,0,1.]])
    def put(k,A,dark=1.):
        nonlocal C
        L=cv2.warpAffine(T[k][1],(S@A@D)[:2],(W,H),flags=cv2.INTER_AREA if z<.5 else cv2.INTER_LINEAR)
        if dark<1:L=L.copy();L[...,:3]=(L[...,:3]*dark).astype(np.uint8)
        C=over(C,L)
    hip,kn,an=(790,1290),(1150,1570),(1320,2070);sh,el=(735,520),(420,600);B=((800,1250),np.degrees(-tl))
    def leg(q,dark,dx=0):
        th=key(q,[34,6,-27,-14,34,54]);be=key(q,[14,34,20,86,106,42]);fo=key(q,[6,2,-34,-32,-18,4]);a=M((hip,th-52));sk=th-be;b=a@M((kn,(sk-19)-(th-52)))
        o=np.eye(3);o[0,2]=dx;put('r_foot',o@b@M((an,fo)),dark);put('r_thigh',o@a,dark);put('r_shin',o@b,dark)
    b=M(B)
    put('r_farm',b@M(((1250,730),-15+43*cos(2*pi*p)-28)),.72)
    if full:leg(p+.5,.66,-30)
    put('r_pelvis',np.eye(3))
    if full:leg(p,1.)
    # body with moving hair
    Ai=np.linalg.inv(S@b);X=Ai[0,0]*(U+W/2)+Ai[0,1]*(V+H/2)+Ai[0,2];Y=Ai[1,0]*(U+W/2)+Ai[1,1]*(V+H/2)+Ai[1,2]
    w=(1-s(150,360,Y))*s(1150,930,X) if False else (1-s(120,380,Y))*(1-s(930,1180,X));q=2*pi*2.3*t-.012*Y+.008*X;w=w+.35*(1-s(40,130,Y));X=X+w*(16*sin(q)+14);Y=Y-w*9*sin(q+1)
    X,Y=irises(X,Y,[(1210,265,32,30)],3*sin(t*21)*(sin(t*3)>0))
    C=over(C,tex(T['r_body'],X,Y,min(z,.49)))
    up=-25-45*cos(2*pi*p);el_=62+24*(1-cos(2*pi*p))/2;a=b@M((sh,up+75));fo=a@M((el,(up+el_+13)-(up+75)))
    put('r_fore',fo);put('r_upper',a);return C
def front(t,cx,cy,h,blink=0.,look=0.,run=None,wind=9,rot=0.,n=1):
    X,Y,z=grid(cx,cy,h,rot,n);b=.5-.5*cos(2*pi*t/2.6);Y=Y+13*b*(1-s(1300,2500,Y));X=X-(X-800)*.006*b*s(850,1300,Y)*(1-s(1700,2500,Y))
    if run is not None:  # seen from far away: each lower leg folds back in turn
        for sg in(-1,1):
            l=np.clip(sin(2*pi*run+(0 if sg>0 else pi)),0,1);m=(X-770)*sg>0;Y=np.where(m&(Y>2560),2560+(Y-2560)/(1-.42*l),Y);Y=np.where((np.abs(X-770)>420)&(Y>1000)&m,1000+(Y-1000)/(1-.38*(1-l)),Y)
    hd=1-s(700,980,Y);X=X-hd*(Y-900)*.010*sin(2*pi*t/4.1);X,Y=hair(X,Y,770,330,t,wind,300)
    X,Y=irises(X,Y,[(682,480,50,40),(886,480,50,40)],look)
    if blink>0:
        for cx_ in(682,886):Y=vs(X,Y,cx_,487,62,37,54,1-blink)
    return tex(T['front'],X,Y,z)
def back(t,cx,cy,h,look=0.,blink=0.,mouth=1.,rot=0.,wind=14,sweat=0.):
    X,Y,z=grid(cx,cy,h,rot);b=sin(2*pi*1.9*t);Y=Y+6*b*(1-s(700,1500,Y));hd=1-s(610,900,Y);X=X-hd*((Y-800)*.022*sin(2*pi*t/1.3)+3*sin(t*9))
    X=X+s(1500,2200,Y)*0;am=s(1050,1500,Y)*(s(1240,1420,X)+1-s(80,260,X)*1.);X=X-am*10*sin(2*pi*1.9*t+1);Y=Y-am*12*cos(2*pi*1.9*t)
    X,Y=hair(X,Y,790,300,t,wind,320);X,Y=irises(X,Y,[(682,402,38,34),(862,402,46,36)],look)
    if blink>0:
        for a,w in((688,40),(868,50)):Y=vs(X,Y,a,398,w,36,56,1-blink)
    Y=vs(X,Y,780,577,64,28,46,mouth);return tex(T['back'],X,Y,z)
def shout(t,cx,cy,h,look=0.,mouth=1.,blink=0.,rot=0.,sh=1.,pupil=0.):
    X,Y,z=grid(cx,cy,h,rot);X=X-sh*(2.6*sin(t*71)+2*sin(t*47+1))*(1-s(1000,1700,Y));Y=Y-sh*2*sin(t*59+2)*(1-s(1000,1700,Y))
    sd=np.sign(X-855);e=s(330,760,np.abs(X-855))*(1-s(900,1150,Y));Y=Y-e*10*sin(2*pi*1.4*t);X=X-sd*e*7*sin(2*pi*1.4*t+.6)
    r=np.hypot(X-850,(Y-250));w=(1-s(60,150,Y))*(1-s(150,230,np.abs(X-850)));q=2*pi*1.7*t-.01*X;X=X-w*13*sin(q);Y=Y+w*6*sin(q+1)
    X,Y=irises(X,Y,[(758,432,46,36),(954,432,46,36)],look)
    if blink>0:
        for a in(752,956):Y=vs(X,Y,a,434,54,38,58,1-blink)
    Y=vs(X,Y,855,620,86,44,70,mouth)
    return tex(T['shout'],X,Y,z)
def light(C,z,warm=0.,key_=(.84,.76,.68),rim=(225,190,120),side=1,edge=1.):
    """night light: cool body light, a moonlit rim on one side"""
    c=C[...,:3].astype(f32);A=C[...,3].astype(f32)/255;gr=c.mean(2,keepdims=True);c=(c*.86+gr*.14)*(f32(key_)*(1-np.asarray(warm)[...,None] if np.ndim(warm) else f32(key_)*(1-warm)))+(c*f32([.80,1.0,1.12]))*(np.asarray(warm)[...,None] if np.ndim(warm) else warm)
    c*=(1.02-.22*(V/H+.5))[...,None];wd=float(np.clip(12*z,3,16))
    def ed(dx,dy):
        q=cv2.warpAffine(A,f32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE);return (A*np.clip(1-cv2.GaussianBlur(q,(0,0),wd*.35),0,1))[...,None]
    return c+ed(-side*wd,wd*.6)*f32(rim)*.75*edge+ed(side*wd*.7,wd*.2)*f32([90,75,40])*.5*edge,A
def comp(im,C,z,**k):c,A=light(C,z,**k);return im*(1-A[...,None])+c,A
# ---------- effects ----------
DU=[(R.random()*1.2-.1,R.random(),R.uniform(.5,1.6),R.uniform(1.3,3.6),R.random()*6.28) for _ in range(44)]
def dot(L,x,y,r,v):
    n=int(r*3+2);xi,yi=int(x),int(y)
    if xi-n<0 or yi-n<0 or xi+n+1>W or yi+n+1>H:return
    yy,xx=np.mgrid[yi-n:yi+n+1,xi-n:xi+n+1];L[yi-n:yi+n+1,xi-n:xi+n+1]+=v*np.exp(-((xx-x)**2+(yy-y)**2)/(2*(r*.7)**2)).astype(f32)
def dust(im,t,vx=.03,col=(200,190,140),v=.4,up=.012):
    L=np.zeros((H,W),f32)
    for x,y,p,r,ph in DU:dot(L,((x+vx*p*t)%1.2-.1)*W,((y-up*p*t)%1.)*H+9*sin(t*1.4+ph),r*1.5,v*(.6+.4*sin(t*1.8+ph)))
    return im+L[...,None]*f32(col)
def speed(im,t,a=1.,cx=0.,cy=0.):
    """streaks rushing out from the centre"""
    r=np.random.default_rng(int(t*24)//2);L=np.zeros((H,W),np.uint8)
    for _ in range(46):
        an=r.random()*6.28;d=r.uniform(620,1000);l=r.uniform(200,500);p=[(W/2+cx+cos(an)*q*1.15,H/2+cy+sin(an)*q*.8) for q in(d,d+l)];cv2.line(L,*[tuple(int(v) for v in q) for q in p],int(r.uniform(60,190)),int(r.uniform(2,6)),cv2.LINE_AA)
    return im+(cv2.GaussianBlur(L,(0,0),1.8).astype(f32)/255*a)[...,None]*f32([215,205,180])
def zoomblur(im,a):
    q=im
    for k in(1,2,4):
        z=1+a*k/7;q=(q+cv2.warpAffine(q,f32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),borderMode=cv2.BORDER_REPLICATE))/2
    return q
def hits(t,b,a=.7,d=.12):return a*max(0.,1-abs(t-b)/d)
# ---------- shots ----------
def A1(t,d,e):  # a lonely road, someone runs towards us
    u=t/e;k=1.0+.13*s(-.6,1.4,u);im=road(t+3,k,mist=1.15);yf=552+42*u**1.3;ho=(yf-480)*1.13;s0=1072/1920/k*1.0
    px=W/2+((672-6-VPX)*k+VPX-655)/ (1072/1920);kk=k;py=H/2+((yf-480)*kk+480-331)/(1072/1920);hs=ho*kk/(1072/1920)*1.05
    sp=4300/hs*H;zz=H/sp;bob=abs(sin(2*pi*1.6*t))*hs*.03;C=front(t,770-(px-W/2)/zz,4400-(py-bob-H/2)/zz,sp,run=1.6*t,wind=0)
    c,A=light(C,.4,key_=(.60,.50,.44),rim=(200,205,170));A2=cv2.GaussianBlur(A,(0,0),1);sh=np.exp(-(((U+W/2-px)/(hs*.26))**2+((V+H/2-py)/(hs*.04))**2))*.55
    im=im*(1-sh[...,None]);im=im*(1-A2[...,None])+c;m=(wrap(MIST2,(U+t*60)*.35,V*.8)*np.exp(-((V+H/2-py+10)/60)**2)*.45)[...,None];im=im*(1-m)+f32([150,128,98])*m
    return dust(im,t)
def A2(t,d,e):  # full run cycle, camera beside him
    im,g=side(t+.2);p=1.55*t+.1;h=2860-160*t/e;cx=880-90*sin(t*1.1);C=runner(p,cx,1270,h,t);z=H/h;gy=(2255-1270)*z+H/2
    sw=.5+.5*cos(4*pi*(p-.06));sh=np.exp(-(((U+(cx-830)*z)/(300+60*sw))**2+((V+H/2-gy-14)/20)**2))*.6;im*=(1-sh)[...,None]
    im,_=comp(im,C,z,warm=np.clip(g*.9,0,.7));return dust(im,t,-1.1,v=.25)
def A3(t,d,e):  # closer
    im,g=side(t+1.7,1.15,oy=330);h=1500-130*t/e;p=1.55*(t+1.44)+.1;C=runner(p,960+12*sin(t*5),600,h,t);im=cv2.GaussianBlur(im,(0,0),2.2);im,_=comp(im,C,H/h,warm=np.clip(g*.9,0,.75));return dust(im,t,-1.3,v=.3)
def B1(t,d,e):  # fear on his face
    im=road(t+8,1.15-.05*t,ox=10*sin(t*4),oy=-60+5*sin(t*11),blur=7,mist=1.1);b=abs(sin(2*pi*1.5*t));h=1120-150*t/e
    C=back(t,770+14*sin(2*pi*.75*t),440+22*b,h,look=9*s(.35,.45,t)*(1-s(.95,1.03,t)),blink=hits(t,.4),mouth=.72+.28*abs(sin(t*6)));im,_=comp(im,C,H/h);return dust(im,t)
def B2(t,d,e):  # eyes
    im=road(t+8,1.2,blur=12);h=420-50*t/e;lk=7*np.sign(sin(t*9))*s(0,1,abs(sin(t*9))*4)+1.5*sin(t*60);C=shout(t,855+4*sin(t*9),405,h,look=lk,mouth=.9,blink=hits(t,.62,.9,.09),sh=.7)
    im,_=comp(im,C,H/h,edge=.6);y=np.abs(V)/H;return im*(1-.85*s(.32,.42,y))[...,None]
def C1(t,d,e):  # looks back
    b=abs(sin(2*pi*1.45*t));im=road(t+12,1.32-.16*t/e,ox=-14+16*sin(t*2),oy=6*b,blur=3.2);h=2350-260*t/e;C=back(t,800+26*sin(2*pi*.72*t),1010+46*b,h,look=-5,blink=hits(t,.95),mouth=.6+.4*s(1.2,1.5,t),rot=.018*sin(2*pi*.72*t));im,_=comp(im,C,H/h);return dust(im,t,.2)
def C2(t,d,e):  # the shout
    v=MOUTH[min(len(MOUTH)-1,int((8.98+t)*FPS))];im=road(t+14,1.1+.25*s(0,2.6,t),blur=6,dim=.85);h=1750-560*s(0,.5,t)-60*t/e;q=.4+.6*v
    C=shout(t,855,640-30*s(0,.5,t),h,mouth=.42+.72*v,blink=hits(t,1.45,.95,.13),sh=q*1.2,rot=.012*sin(t*3));im,_=comp(im,C,H/h);im=im+4*q;return speed(im,t,.55*v)
def D1(t,d,e):  # nobody there
    k=1.0+.15*s(-.3,1.2,t/e);im=road(t+20,k,mist=1.45,lamp=1-.35*s(.9,1.0,t)*(sin(t*40)>.2));L=np.zeros((H,W,4),np.uint8)
    for i in range(7):  # dry leaves blow across the empty road
        x=(R_[i,0]*1.4-.5+(.38+.25*R_[i,1])*t)*W;y=(.70+.22*R_[i,2]+.03*sin(t*4+i))*H;r=7+12*R_[i,2];a=t*(4+3*R_[i,1])+i;kq=abs(cos(a*1.3))*.5+.12;w=np.linspace(0,2*pi,20);q=np.stack([r*cos(w),r*kq*sin(w)],1);c,z=cos(a),sin(a);q=q@np.array([[c,z],[-z,c]])+[x,y];cv2.fillPoly(L,[np.int32(q*16)],(40,58,84,255),cv2.LINE_AA,4)
    L=cv2.blur(L,(9,1)).astype(f32);im=im*(1-L[...,3:]/255)+L[...,:3];return dust(im,t)
R_=np.random.default_rng(9).random((8,3))
def E1(t,d,e):  # Aarav alone in the road
    im=road(t+26,1.04+.05*t/e,blur=2.6,mist=1.2);h=3000-260*t/e;C=front(t,770,1330,h,blink=hits(t,.62,.96,.12),look=-3);im,_=comp(im,C,H/h);return dust(im,t)
def E2(t,d,e):  # a human shadow, which was never there
    im=road(t+28,1.08,ox=-6,blur=2.6,mist=1.2,dim=.9);h=2700-150*t/e;g=s(-.05,.08,t)*(1-s(.45,.8,t));cx=1330
    S=front(t,cx,1000,2150,wind=5);a=S[...,3].astype(f32)/255;w=wrap(MIST2,U*.9+30*sin(V*.02+t*5),V*.9+t*260);a=cv2.GaussianBlur(a*s(1.15*s(.28,.72,t)-.15,1.15*s(.28,.72,t)+.1,w+.02),(0,0),4)*g
    im=im*(1-.92*a[...,None])+f32([26,14,12])*(a*.9)[...,None];z=H/2150;L=np.zeros((H,W),f32)
    for ex in(682,886):dot(L,(ex-cx)*z+W/2,(480-1000)*z+H/2,17,1.);dot(L,(ex-cx)*z+W/2,(480-1000)*z+H/2,60,.35)
    im+=(L*g*(.8+.2*sin(t*30)))[...,None]*f32([70,60,255]);C=front(t+1.4,330,1330,h,blink=hits(t,.7,.96,.12),look=-9*s(.1,.2,t)*(1-s(.85,1.,t)));im,_=comp(im,C,H/h);return dust(im,t)
def E3(t,d,e):  # his own future looms over him
    im,g=side(t+5,.9,oy=140,dim=.62);h=1180-170*t/e;cx,cy=770+400*h/H+16*t,560;n=2;C=cv2.resize(front(t,cx,cy,h,blink=0,wind=16,n=n),(W,H));a=C[...,3].astype(f32)/255;c=C[...,:3].astype(f32);yy=V+H/2
    lum=(c.mean(2)/255)**1.1;tone=lum[...,None]*f32([235,205,95])+f32([42,26,6]);z=H/h;gz=560/3700;X,Y=((U)/z+cx-784)/gz+1968,((V)/z+cy-478)/gz+660;G=tex(T['glasses'],X,Y,z/gz)
    ga=G[...,3].astype(f32)/255;le=lens(X,Y);tone=tone*(1-ga[...,None])+G[...,:3].astype(f32)*f32([1.0,.9,.6])*.8;pul=.75+.25*sin(t*7);tone+=(le*pul)[...,None]*f32([190,170,40])*.85
    m=np.maximum(a,ga)*s(-.05,.35,t)*(1-s(600,860,yy))*(.92+.10*sin(t*5));ho=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//8,H//8)),(0,0),7),(W,H));im+=ho[...,None]*f32([110,90,20])*.5
    im=im*(1-m[...,None]*.94)+tone*m[...,None]*.94;gl=cv2.resize(cv2.GaussianBlur(cv2.resize(le,(W//8,H//8)),(0,0),9),(W,H));im+=(gl*pul*s(0,.4,t))[...,None]*f32([210,180,40])*.55
    h2=4300;p=1.6*t+.3;C=runner(p,-560-260*t,380,h2,t);im,_=comp(im,C,H/h2,rim=(230,215,110));return dust(im,t,-.9,(210,200,90))
def lens(X,Y):
    o=0
    for x in(1045,2903):o=o+np.clip(1.25-((np.abs(X-x)/640)**2.7+(np.abs(Y-745)/520)**2.7)*1.25,0,.25)*4
    return np.clip(o,0,1).astype(f32)
yy0=np.hypot(U,V);STAR=[(R.uniform(-1,1),R.uniform(-1,1),R.uniform(.2,1),R.random()*6.28) for _ in range(110)]
def space(t,k=1.):
    im=np.zeros((H,W,3),f32)+f32([30,16,8]);im+=np.exp(-(yy0/620)**2)[...,None]*f32([92,74,18])
    m=wrap(MIST,U*.35+t*14,V*.5-t*6);im+=(m*np.exp(-(yy0/800)**2))[...,None]*f32([70,50,14]);L=np.zeros((H,W),np.uint8)
    for r,n,sp in((430,60,.25),(560,12,-.16),(700,72,.10)):  # clock rings
        r*=k;cv2.circle(L,(W//2,H//2),int(r),70,2,cv2.LINE_AA)
        for i in range(n):
            a=i/n*2*pi+sp*t;l=34 if i%5==0 else 15;cv2.line(L,(int(W/2+cos(a)*r),int(H/2+sin(a)*r)),(int(W/2+cos(a)*(r-l)),int(H/2+sin(a)*(r-l))),150 if i%5==0 else 80,3 if i%5==0 else 2,cv2.LINE_AA)
    for a,l,wd in((-t*5.2,330,5),(-t*.9-1,230,9)):cv2.line(L,(W//2,H//2),(int(W/2+cos(a)*l*k),int(H/2+sin(a)*l*k)),90,wd,cv2.LINE_AA)
    L=L.astype(f32)/255;L=L+cv2.resize(cv2.GaussianBlur(cv2.resize(L,(W//4,H//4)),(0,0),4),(W,H))*1.6;im+=L[...,None]*f32([190,170,60])*.62
    P=np.zeros((H,W),f32)
    for x,y,p,ph in STAR:
        q=1+.12*t*p;dot(P,W/2+x*W*.62*q*k,H/2+y*H*.62*q*k,1.2+2*p,.75*(.6+.4*sin(t*3+ph)))
    return im+P[...,None]*f32([230,220,170])
def glasses(im,t,cx,cy,h,rot,inside=None):
    X,Y,z=grid(cx,cy,h,rot);sh=cv2.GaussianBlur(cv2.resize(tex(T['glasses'],X,Y-0,z)[...,3],(W//8,H//8)),(0,0),6).astype(f32)/255;im=im*(1-.55*cv2.resize(np.roll(sh,6,0),(W,H)))[...,None]
    G=tex(T['glasses'],X,Y,z);c,A=light(G,.7,key_=(1.05,.98,.86),rim=(235,220,120));le=lens(X,Y);im=im*(1-A[...,None])+c*1.05
    if inside is not None:v,a=inside;im=im*(1-(le*a)[...,None])+v*(le*a)[...,None]
    im+=(le*(.30+.12*sin(t*4)))[...,None]*f32([150,130,30]);g=np.exp(-(((X+.5*Y)-(-900+4600*((t*.62)%1.35)))/210)**2)*le;im+=(g*.62)[...,None]*f32([255,245,205])
    return im
def F1(t,d,e):  # the old black glasses
    im=space(t,1+.05*t);h=2780-330*s(0,2.4,t);return glasses(im,t,1968,720+34*sin(t*1.7),h,.045*sin(t*1.25))
def F2(t,d,e):  # inside the lens he is still running
    q=s(0,1.45,t);h=1750-760*q;cx=1968+(1045-1968)*s(-.6,.95,t);sc,g=side(t+9,.9,oy=120);C=runner(1.55*t,800-(1045-cx)*3700/h,1080,3700,t);sc,_=comp(sc,C,.4);sc=sc.mean(2,keepdims=True)*.45*f32([1.5,1.25,.55])+sc*.55
    return glasses(space(t+2.2,1.15+.3*q),t+2.2,cx,735,h,.03*sin(t+2),(sc*1.12,.90))
SH=[(0,1.67,A1,''),(1.67,3.113,A2,'whip'),(3.113,4.57,A3,'zoom'),(4.57,5.954,B1,'zoom'),(5.954,7.2,B2,'flash'),(7.2,8.98,C1,'whip'),(8.98,11.6,C2,'zoom'),(11.6,13.66,D1,'whip'),(13.66,15.051,E1,'black'),(15.051,16.316,E2,'glitch'),(16.316,18.34,E3,'glitch'),(18.34,20.554,F1,'flash'),(20.554,END,F2,'zoom')]
FONT=None
def caption(im,T_):
    global FONT
    c=next((c for c in CAPS if c[0]<=T_<c[1]),None)
    if not c:return im
    FONT=FONT or ImageFont.truetype(F3+'source/mukta.ttf',68,layout_engine=ImageFont.Layout.RAQM)
    try:FONT.set_variation_by_axes([800])
    except Exception:pass
    p=np.clip((T_-c[0])/.14,0,1);k=.86+.14*(1-(1-p)**3)+sin(p*pi)*.05;hi=False;parts=[]
    for q in c[2].split('*'):
        if q:parts.append((q,hi))
        hi=not hi
    tw=sum(FONT.getlength(q) for q,_ in parts);L=Image.new('RGBA',(int(tw)+60,150));dr=ImageDraw.Draw(L);x=30
    for fill in(0,1):
        x=30
        for q,h in parts:
            dr.text((x,105),q,font=FONT,anchor='ls',fill=((255,210,63,255) if h else (255,255,255,255)) if fill else (10,8,18,255),**({} if fill else dict(stroke_width=7,stroke_fill=(10,8,18,255))));x+=FONT.getlength(q)
    k*=min(1,1760/tw);a=np.array(L)[...,[2,1,0,3]];a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC).astype(f32);h,w=a.shape[:2];x0=(W-w)//2;y0=int(1012-105*k);h=min(h,H-y0);q=a[:h];r=im[y0:y0+h,x0:x0+w];im[y0:y0+h,x0:x0+w]=r*(1-q[...,3:]/255)+q[...,:3]*(q[...,3:]/255);return im
def frame(f):
    T_=f/FPS;i=next(i for i,q in enumerate(SH) if q[0]<=T_+1e-6<q[1]+1e-6 and T_+1e-6<q[1]);a,b,fn,tr=SH[i];t=T_-a;im=fn(t,0,b-a).astype(f32)
    nx=SH[i+1][3] if i+1<len(SH) else '';lf=(b-T_)*FPS;kf=t*FPS
    sx,sy=2.2*sin(T_*7.3)+1.4*sin(T_*13.1),1.8*sin(T_*6.1+1)
    if fn is C2:q=7*np.exp(-t*2.2)+3*MOUTH[min(len(MOUTH)-1,f)];sx+=q*sin(T_*83);sy+=q*sin(T_*97+1)
    im=cv2.warpAffine(im,f32([[1.012,0,sx-W*.006],[0,1.012,sy-H*.006]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    if tr=='whip' and kf<5:
        k=(1-kf/5)**2;im=cv2.warpAffine(im,f32([[1,0,k*500],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT);im=cv2.blur(im,(int(20+k*420)|1,1))
    if nx=='whip' and lf<=3:
        k=((4-lf)/3)**2 if lf>0 else 1;im=cv2.blur(cv2.warpAffine(im,f32([[1,0,-k*340],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT),(int(20+k*380)|1,1))
    if tr=='zoom' and kf<5:im=zoomblur(im,.42*(1-kf/5)**2)
    if nx=='zoom' and lf<=2.5:im=zoomblur(im,.10*(3.5-lf))
    if tr=='flash' and kf<8:k=(1-kf/8)**2;im=im+k*f32([235,225,200])*.95
    if tr=='black':im=im*s(-.02,.5,t)
    if nx=='black':im=im*s(0,.22,b-T_)
    if tr=='glitch' and kf<6 or nx=='glitch' and lf<=2:
        r=np.random.default_rng(f);k=1-kf/7 if kf<6 else .5;im=im.copy()
        for _ in range(9):y=r.integers(0,H-80);hh=r.integers(12,90);im[y:y+hh]=np.roll(im[y:y+hh],int(r.normal(0,110*k)),1)
        d=int(16*k)+2;im=np.dstack([np.roll(im[...,0],d,1),im[...,1],np.roll(im[...,2],-d,1)])
    sm=cv2.resize(im,(W//8,H//8),interpolation=cv2.INTER_AREA);im=im+cv2.resize(cv2.GaussianBlur(np.maximum(sm-150,0),(0,0),5),(W,H))*.35  # bloom
    im=im*(1-.42*np.clip(((U/W)**2*1.5+(V/H)**2*1.3)*1.9,0,1))[...,None];im=caption(im,T_)
    r=np.random.default_rng(f);im=im+cv2.resize(r.normal(0,1.5,(H//2,W//2)).astype(f32),(W,H))[...,None]
    im=im*s(0,.35,T_+.12)*s(0,.45,END-T_-.02);return np.clip(im+r.random((H,W,1),dtype=f32),0,255).astype(np.uint8)
raw=subprocess.run(['ffmpeg','-v','error','-i',F3+'sound/narration.mp3','-t','23','-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout;q=np.frombuffer(raw,f32);q=np.sqrt((q[:len(q)//1000*1000].reshape(-1,1000)**2).mean(1));MOUTH=np.convolve(np.clip(q/np.percentile(q,92),0,1),[.25,.5,.25],'same')
if __name__=='__main__':
    m,o=sys.argv[1:3]
    if m=='stills':
        fs=[int(float(x)*FPS) for x in sys.argv[3:]]
        with Pool(4) as p:ims=[cv2.resize(i,(960,540),interpolation=cv2.INTER_AREA) for i in p.imap(frame,fs)]
        while len(ims)%2:ims.append(ims[-1]*0)
        cv2.imwrite(o,np.vstack([np.hstack(ims[i:i+2]) for i in range(0,len(ims),2)]),[1,88])
    else:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',o],stdin=subprocess.PIPE)
        with Pool(4) as p:
            for i in p.imap(frame,range(int(sys.argv[3]) if len(sys.argv)>3 else 0,N),chunksize=2):ff.stdin.write(i.tobytes())
        ff.stdin.close();print('ffmpeg',ff.wait())
