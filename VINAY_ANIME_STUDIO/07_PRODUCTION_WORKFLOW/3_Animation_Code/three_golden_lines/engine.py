"""Shared drawing engine for "The Three Golden Lines".

Built from the approved tavish_scene01 look. A scene file describes each frame with a
Shot (camera, character clock, face, glow) and calls draw(); movie() renders in parallel.
Character positions use the 3520-pixel master canvas of the separated layers.
"""
import cv2,numpy as np,os,subprocess
from multiprocessing import Pool
cv2.setNumThreads(1)
S=os.path.dirname(os.path.abspath(__file__))+'/';C1='/mnt/project-files/character01-tavish/'
N=3520;W,H,FPS=1920,1080,24;f32=np.float32
ORD=['back_hair','trousers','sash','arm_right','arm_left','jacket_shirt','neck','ears','face','front_hair']
FX,FY=1480,280  # corner of the face texture on the master canvas
s=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def pre(im):
    a=im[...,3:].astype(np.uint16);o=im.copy();o[...,:3]=(im[...,:3]*a+127)//255;return o
def pyr(im):
    L=[im]
    for _ in range(2):L.append(cv2.resize(L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return L
TEX={};FACE=None;GLOW=None
def smooth(im,r=2.):
    """Round off the pixel steps on a layer's edge, which show in close-ups."""
    a=cv2.GaussianBlur(im[...,3].astype(f32)/255,(0,0),r);o=im.copy();o[...,3]=np.clip((a-.5)*1.7+.5,0,1)*255;return o
HEAD=('neck','ears','front_hair','back_hair')
def load():
    global FACE,GLOW,FT,MO,MM,FAR,FGL,WIN,MA,MB
    z=np.load(C1+'animation_test01/source/clean_layers.npz')
    for g in ORD:
        im=z[g];ys,xs=np.where(im[...,3]>3)
        b=[max(0,xs.min()//4*4-8),max(0,ys.min()//4*4-8),min(N,xs.max()//4*4+12),min(N,ys.max()//4*4+12)]
        if g=='face':FACE=(b,im[b[1]:b[3],b[0]:b[2]].copy())
        else:q=im[b[1]:b[3],b[0]:b[2]];TEX[g]=(b,pyr(pre(smooth(q) if g in HEAD else q)))
        if g=='neck':
            c=im[820:980,1810:1920];hsv=cv2.cvtColor(c[...,:3],cv2.COLOR_BGR2HSV);pm=np.zeros(c.shape[:2],np.uint8)
            for q in([(598,806),(657,789),(658,812),(600,826)],[(597,845),(658,827),(658,846),(598,861)],[(605,882),(658,864),(658,882),(607,897)]):
                cv2.fillPoly(pm,[np.array(q,np.int32)+[1240-1810,60-820]],1)
            m=((hsv[...,1]>105)&(hsv[...,0]>10)&(hsv[...,0]<30)&(hsv[...,2]>185)).astype(np.uint8)
            m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));k,lab,st,_=cv2.connectedComponentsWithStats(m)
            m=np.isin(lab,[i for i in range(1,k) if st[i,4]>250]).astype(np.uint8)*pm*255
            GLOW=np.zeros((N//2,N//2),np.uint8);GLOW[410:490,905:960]=cv2.resize(m,(55,80),interpolation=cv2.INTER_AREA)
    FT=np.load(C1+'animation_test01/source/facetex.npy')
    q=np.load(S+'mouths.npz');MM=q['mask'].astype(f32)/255;MO={k:q[k].astype(f32) for k in('aa','ee','oh','oo')}
    Z=np.load(C1+'animation_test02/source/tex.npz');FAR,WIN=Z['far'],Z['win'];FGL=cv2.GaussianBlur(Z['fg'],(0,0),1.6)
    global BODY,HAND
    q=np.load(S+'poses.npz');half=lambda i:[i,i,cv2.resize(i,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)]  # drawn at half size
    BODY={k:half(q[k]) for k in('collar','fists')}
    im=q['neck'];m=np.zeros((3520,3520),np.uint8);cv2.fillPoly(m,[np.int32(np.stack([1760+q['trace'][:,0]/2,780+q['trace'][:,1]/2],1)*16)],255,cv2.LINE_AA,4)
    m=cv2.resize(m,(1760,1760),interpolation=cv2.INTER_AREA);HAND=half((im*(m[...,None]/255.)).astype(np.uint8))
    q=np.load(C1+'animation_test02/source/mist.npz');MA,MB=q['a'],q['b']
U,VV=np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32))

# ---------- face ----------
EYES={'open':0,'half':1,'closed':2,**{f'brow{i}':2+i for i in range(1,13)}}  # brow12 is fully determined
LIP=465.  # height of the closed lips in the face texture
def face(eyes='open',mouth=None,amount=1.):
    """eyes: a key of EYES, or a ready face texture. mouth: aa, ee, oh, oo or None (closed). amount: how far the mouth is open."""
    t=eyes if isinstance(eyes,np.ndarray) else FT[EYES[eyes]]
    if mouth:
        a=max(.3,amount);M=f32([[1,0,0],[0,a,LIP*(1-a)]]);h,w=t.shape[:2]
        im=cv2.warpAffine(MO[mouth],M,(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);k=cv2.warpAffine(MM,M,(w,h))[...,None]
        t=np.clip(t*(1-k)+im*k,0,255).astype(np.uint8)
    b,im=FACE;q=im.copy();y,x=FY-b[1],FX-b[0]
    # the texture is slightly larger than the layer's box
    y0,x0=max(0,y),max(0,x);y1,x1=min(q.shape[0],y+t.shape[0]),min(q.shape[1],x+t.shape[1])
    q[y0:y1,x0:x1,:3]=t[y0-y:y1-y,x0-x:x1-x];return b,pyr(pre(q))

# ---------- body movement ----------
def disp(X,Y,t,g,c):
    b=.5-.5*np.cos(2*np.pi*t/2.9);w=1-s(1350,2330,Y);dx=(X-1760)*.0045*b*s(950,1300,Y)*(1-s(1700,2300,Y));dy=-15*b*w
    if g in('arm_right','arm_left'):
        sg=1 if g=='arm_left' else -1;px,py=(2230,1230) if sg>0 else (1290,1230);th=sg*-.006*np.sin(2*np.pi*(t-.4)/2.9)*s(1200,1700,Y)
        dx=dx-(Y-py)*th;dy=dy+(X-px)*th
    if g in('neck','ears','face','back_hair','front_hair'):
        wh=1-s(700,1040,Y) if g=='neck' else 1.
        th=.0085*np.sin(2*np.pi*(t+.3)/4.6)-.004+c.tilt
        dx=dx-(Y-960)*th*wh+(4*np.sin(2*np.pi*t/5)+c.head[0])*wh;dy=dy+(X-1750)*th*wh+c.head[1]*wh
    if c.tug and g in('jacket_shirt','body'):  # hands pulling the two collar edges
        for hx,sg in((1470,-1),(1991,1)):
            m=np.exp(-(((X-hx)/330)**2+((Y-1400)/430)**2));dx=dx+sg*c.tug*m;dy=dy-.55*abs(c.tug)*m
    if g=='face':dy=dy+c.jaw*s(690,800,Y)
    if 'hair' in g:
        r=np.hypot(X-1745,(Y-330)*.9);w1=s(255,480,r);w2=s(475,650,Y)*.75*(1-s(260,330,np.abs(X-1745)));w=np.maximum(w1,w2)
        gust=.55+.45*np.sin(2*np.pi*t/3.7-.6);p=2*np.pi*.62*t-.0052*(X-1300)-.0065*Y
        dx=dx+c.swing*w  # hair dragging behind a fast turn
        o=.62*np.sin(p)+.28*np.sin(1.9*p+1.1)+.35;dx=dx+25*c.wind*w*gust*o;dy=dy-7*c.wind*w*gust*np.sin(p+.8)
    if g=='sash':
        q=np.clip((Y-2330)/1000,0,1)**1.25*s(1890,2010,X);p=2*np.pi*.5*t-.0036*(Y-2300)
        dx=dx+c.wind*q*(62*np.sin(p)+20*np.sin(2.1*p+.5)+24);dy=dy-c.wind*q*10*np.cos(p)
    return dx,dy
def half_sample(P,x,y,z):
    i=2 if z<.35 else 1;k=2**i;return cv2.remap(P[i],((x+.5)/k-.5).astype(f32),((y+.5)/k-.5).astype(f32),cv2.INTER_LINEAR if z<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
def over(C,L):
    ia=255-L[...,3:].astype(np.uint16);return np.minimum(255,L+(C*ia+127)//255).astype(np.uint8)
def look(t,dx,dy=0.):
    """slide the irises of a face texture sideways"""
    h,w=t.shape[:2];y,x=np.mgrid[0:h,0:w].astype(f32);m=0
    for cx,cy in((152,253),(374,248)):m=m+(1-s(20,42,np.abs(x-cx)))*(1-s(20,36,np.abs(y-cy)))
    return cv2.remap(t,x-dx*m.astype(f32),y-dy*m.astype(f32),cv2.INTER_CUBIC)
def sample(P,b,mx,my,z):
    lod=np.clip(np.log2(1/z),0,1.999);l=int(lod);fr=lod-l
    def one(i):
        k=2**i;return cv2.remap(P[i],((mx-b[0]+.5)/k-.5).astype(f32),((my-b[1]+.5)/k-.5).astype(f32),cv2.INTER_LINEAR if i else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    a=one(l);return a if fr<.03 else cv2.addWeighted(a,1-fr,one(l+1),fr,0)

# ---------- painted world ----------
def wrap(tex,x,y):
    h,w=tex.shape;return cv2.remap(tex,np.mod(x,w).astype(f32),np.mod(y,h).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def world(t,k,pan=0.,soft=0.):
    """k: camera push. pan: sideways camera move in picture pixels. soft: lens blur for close-ups."""
    # a blurred world is drawn at half size, which looks the same and is faster
    n=2 if soft>=3 else 1;u,v=U[::n,::n],VV[::n,::n];hh,ww=u.shape
    s0=1067/1920;bx=638.5+(u-960)*s0+1.5*np.sin(t*.9);by=305+(v-540)*s0+np.sin(t*1.3+1);cx0,cy0=640.,335.
    d=.03+.05*s(230,330,by)+.10*s(330,560,by);z=1+d*k
    x=cx0+(bx-cx0)/z+pan*(.3+4*d);y=cy0+(by-cy0)/z
    drift=1.5*t*(1-s(150,250,y))*s(0,60,y+40);fx,fy=((x-drift)*2+.5).astype(f32),(y*2+.5).astype(f32)
    im=cv2.remap(FAR,fx,fy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(f32)
    wn=cv2.remap(WIN,fx,fy,cv2.INTER_LINEAR).astype(f32)/255
    fl=1+.35*np.sin(t*9+x*.09)*np.sin(t*5.3+y*.13);sm=cv2.resize(wn*fl,(W//4,H//4),interpolation=cv2.INTER_AREA)
    gw=cv2.resize(cv2.GaussianBlur(sm,(0,0),6),(ww,hh));im+=(gw*1.5+wn*.25*(fl-1))[...,None]*f32([60,140,235])
    m1=wrap(MA,x*1.1-26*t+300,y*2.1+4*np.sin(t*.7))*np.exp(-((y-430)/75)**2)
    m2=wrap(MB,x*.8+17*t,y*1.7+90)*np.exp(-((y-520)/55)**2);cen=np.exp(-((x-640)/230)**2)*s(250,380,y)
    a=np.clip(m1*(.34+.30*cen)+m2*.42+.16*cen,0,.75)[...,None];im=im*(1-a)+f32([172,140,160])*a
    zf=1+.30*k;x=cx0+(bx-cx0)/zf+pan;y=cy0+(by-cy0)/zf;sw=1.1*np.sin(t*2.1)*s(158,250,y)*(1-s(256,264,y))*s(140,158,x)*(1-s(216,226,x))
    F=cv2.remap(FGL,((x-sw)*2+.5).astype(f32),(y*2+.5).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(f32)
    im=im*(1-F[...,3:]/255)+F[...,:3]
    lf=1+.07*np.sin(t*11)+.05*np.sin(t*17.3+1);r2=(x-187-sw)**2+(y-230)**2
    im+=((np.exp(-r2/(2*13**2))*.55+np.exp(-r2/(2*55**2))*.30)*lf)[...,None]*f32([70,150,235])
    im*=(1+.22*np.exp(-r2/(2*120**2))*(lf-.4)*(F[...,3]/255))[...,None]
    m3=wrap(MB,x*.9-22*t+500,y*2.6)*np.exp(-((y-590)/28)**2);a=(m3*.20)[...,None];im=im*(1-a)+f32([160,136,158])*a
    if n>1:im=cv2.resize(cv2.GaussianBlur(im,(0,0),soft/n),(W,H),interpolation=cv2.INTER_LINEAR)
    return im
_r=np.random.default_rng(7)
DUST=[(_r.random()*1.2-.1,_r.random()*1.2-.1,_r.uniform(.4,1.6),_r.uniform(1.4,4.2),_r.random()*6.28) for _ in range(46)]
SPARK=[(_r.random()*1.4,_r.uniform(-30,40),_r.uniform(-20,30),_r.uniform(70,170),_r.random()*6.28,_r.uniform(1.6,3.4)) for _ in range(26)]
def dot(L,x,y,r,v):
    R=int(r*3+2);xi,yi=int(x),int(y)
    if xi-R<0 or yi-R<0 or xi+R+1>W or yi+R+1>H:return
    yy,xx=np.mgrid[yi-R:yi+R+1,xi-R:xi+R+1];L[yi-R:yi+R+1,xi-R:xi+R+1]+=v*np.exp(-((xx-x)**2+(yy-y)**2)/(2*(r*.7)**2)).astype(f32)

LEAF=[(_r.random()*1.3,_r.uniform(.05,.95),_r.uniform(.10,.20),_r.uniform(.4,1.5),_r.random()*6.28,_r.uniform(2.,4.2)) for _ in range(13)]
def leaves(im,t,cam,amount=1.):
    """dry leaves on the wind; they hang still when the world clock t stops"""
    L=np.zeros((H,W,4),np.uint8)
    for i,(x,y,v,p,ph,sp) in enumerate(LEAF):
        sx=(((x+v*t)%1.3-.15-.5)*(1+.25*p*(1900-cam[2])/1000)+.5)*W-(cam[0]-1755)*.10*p;sy=(y+.05*np.sin(t*1.6+ph)+.03*np.sin(t*3.1+ph*2))*H-(cam[1]-930)*.10*p
        r=9+10*p;a=np.degrees(t*sp+ph);k=abs(np.cos(t*sp*1.3+ph))*.42+.10;u=np.linspace(0,2*np.pi,22);q=np.stack([r*np.cos(u),r*k*np.sin(u)*(1-.35*np.cos(u))],1);ra=np.radians(a)
        q=q@np.array([[np.cos(ra),np.sin(ra)],[-np.sin(ra),np.cos(ra)]])+[sx,sy];cv2.fillPoly(L,[np.int32(q*16)],(38+10*(i%3),62+12*(i%4),118+14*(i%3),255),cv2.LINE_AA,4)
    if amount<=0:return im
    a=cv2.GaussianBlur(L,(0,0),1.1).astype(f32);return im*(1-a[...,3:]/255*amount)+a[...,:3]*amount
class Shot:
    """Everything one frame needs. t is the character and world clock; it may run backwards."""
    def __init__(c,t,cam,**k):
        c.t=t;c.cx,c.cy,c.h=cam;c.eyes,c.mouth,c.open='open',None,1.;c.jaw=0.;c.head=(0.,0.);c.tilt=0.;c.wind=1.;c.swing=0.;c.tug=0.
        c.body=None     # 'collar' or 'fists' to swap in those arms
        c.hand=None     # (right, down, turn) offset of the hand that touches the neck; (0,0,0) is the drawn pose
        c.front=None    # function(picture) that paints in front of him
        c.glow=0.;c.lines=(1.,1.,1.);c.push=1.;c.pan=0.;c.soft=0.;c.dim=1.;c.echo=()
        c.world_t=None  # separate world clock, so the world can stand still while he moves
        c.behind=None   # function(picture) that paints something between the world and him
        c.sprite=None   # function(camera shot) that replaces the front view with another view
        c.blur=0        # sideways motion blur in pixels
        c.__dict__.update(k)
def character(c):
    """Premultiplied picture of Tavish for this frame."""
    z=H/c.h;X=(U-W/2+.5)/z+c.cx;Y=(VV-H/2+.5)/z+c.cy;C=np.zeros((H,W,4),np.uint8);fc=face(c.eyes,c.mouth,c.open)
    for g in ORD:
        if c.body and g in('arm_right','arm_left'):continue
        b,P=fc if g=='face' else TEX[g];pad=100
        x0,x1=[int(np.clip((q-c.cx)*z+W/2,0,W)) for q in(b[0]-pad,b[2]+pad)];y0,y1=[int(np.clip((q-c.cy)*z+H/2,0,H)) for q in(b[1]-pad,b[3]+pad)]
        if x1<=x0 or y1<=y0:continue
        r=np.s_[y0:y1,x0:x1];xs,ys=X[r],Y[r];dx,dy=disp(xs,ys,c.t,g,c)
        L=sample(P,b,(xs-dx).astype(f32),(ys-dy).astype(f32),z);C[r]=over(C[r],L)
        if g=='jacket_shirt' and c.body:dx,dy=disp(X,Y,c.t,'body',c);C=over(C,half_sample(BODY[c.body],X-dx,Y-dy,z))
    c.occ=None
    if c.hand:
        dx,dy=disp(X,Y,c.t,'jacket_shirt',c);hx,hy,th=c.hand;x=X-dx-hx-2440;y=Y-dy-hy-1700;ca,sa=np.cos(th),np.sin(th)  # turns about the elbow
        L=half_sample(HAND,2440+ca*x+sa*y,1700-sa*x+ca*y,z);c.occ=L[...,3].astype(f32)/255
        sm=cv2.resize(c.occ,(W//4,H//4),interpolation=cv2.INTER_AREA);sh=cv2.warpAffine(cv2.GaussianBlur(sm,(0,0),5*z),f32([[1,0,-9*z],[0,1,8*z]]),(W//4,H//4));sh=cv2.resize(sh,(W,H))
        C[...,:3]=(C[...,:3]*(1-.38*sh)[...,None]).astype(np.uint8);C=over(C,L)
    return C,X,Y,z
def light(C,z):
    """Evening light on the character: cool on the left, sunset rim on the right."""
    c=C[...,:3].astype(f32);A=C[...,3].astype(f32)/255;side=(U/W)[...,None];low=(VV/H)[...,None]
    c*=f32([.93,.84,.86])*(1-side)+f32([.80,.86,.97])*side;c*=1.05-.22*low
    wd=min(16,max(3,9*z/.45))
    def edge(dx,dy):
        sh=cv2.warpAffine(A,f32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE);return (A*np.clip(1-cv2.GaussianBlur(sh,(0,0),wd*.35),0,1))[...,None]
    return c+edge(-wd,wd*.55)*f32([70,125,205])*.62+edge(wd*.8,0)*f32([55,95,150])*.33,A
def draw(c,seed=0):
    C,X,Y,z=c.sprite(c) if c.sprite else character(c)
    if c.blur>2:C=cv2.blur(C,(int(c.blur),1))
    tw=c.t if c.world_t is None else c.world_t;col,A=light(C,z);im=world(tw,c.push,c.pan,c.soft)*c.dim
    if c.behind:im=c.behind(im)
    for dx,dy,v,tint in c.echo:  # see-through copies behind him
        M=f32([[1,0,dx],[0,1,dy]]);a=cv2.warpAffine(A,M,(W,H))[...,None];e=cv2.warpAffine(col,M,(W,H));im=im*(1-a*v)+e*f32(tint)*v
    im=im*(1-A[...,None])+col;t=tw
    L=np.zeros((H,W),f32);q=1+.35*c.push
    for x,y,p,r,ph in DUST:
        dot(L,(((x+.024*p*t-.5)*q+.5)%1.2-.1)*W,((((y-.010*p*t)%1.2-.5)*q+.5)+.006*np.sin(t*1.3+ph))*H,r*(1+min(z,.9)*.6),.34*(.6+.4*np.sin(t*1.7+ph)))
    im+=L[...,None]*f32([110,170,235])
    t=c.t
    if c.glow>0 and not c.sprite:
        gl=c.glow*(1+.10*np.sin(2*np.pi*1.4*t));dx,dy=disp(X,Y,t,'neck',c)
        m=cv2.remap(GLOW,((X-dx+.5)/2-.5).astype(f32),((Y-dy+.5)/2-.5).astype(f32),cv2.INTER_LINEAR).astype(f32)/255
        if min(c.lines)<1:  # each gold line can have its own brightness, top to bottom
            v=(Y-dy)+.29*(X-dx-1838);m=m*np.where(v<896,c.lines[0],np.where(v<932,c.lines[1],c.lines[2])).astype(f32)
        if c.occ is not None:m=m*(1-c.occ)  # the hand hides the lines but catches their light
        k=z/.77;b1=cv2.GaussianBlur(m,(0,0),5*k);sm=cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA)
        b2=cv2.resize(cv2.GaussianBlur(sm,(0,0),7*k),(W,H));b3=cv2.resize(cv2.GaussianBlur(sm,(0,0),30*k),(W,H))
        im*=1-.13*min(1,gl);im+=col*(b3*5.5+b2*1.2)[...,None]*f32([.25,.75,1.25])*gl
        a=np.clip(m*gl*1.05,0,1)[...,None];im=im*(1-a)+f32([188,236,255])*a;im+=(b1*.85+b2*.75+b3*.9)[...,None]*f32([45,165,255])*gl
        P=np.zeros((H,W),f32)
        for t0,ox,oy,v,ph,r in SPARK:
            u=(t-t0)%1.5
            if u<1.3:dot(P,(1870+ox+26*np.sin(u*2.4+ph)-c.cx+u*30)*z+W/2,(895+oy-v*u*1.6-c.cy)*z+H/2,r*k,min(1,u*6)*max(0,1-u/1.3)*min(1,gl))
        im+=P[...,None]*f32([120,215,255])*1.1
    return c.front(im) if c.front else im
def finish(im,f):
    """Vignette, fine film grain and dithering. f keeps the grain different on every frame."""
    im=im*(1-.34*np.clip(((U/W-.5)**2*1.5+(VV/H-.5)**2*1.3)*1.9,0,1))[...,None];r=np.random.default_rng(f)
    im+=cv2.resize(r.normal(0,1.5,(H//2,W//2)).astype(f32),(W,H))[...,None];return np.clip(im+r.random((H,W,1),dtype=f32),0,255).astype(np.uint8)
def stills(frame,fs,out):
    with Pool(4) as p:
        for f,i in zip(fs,p.imap(frame,fs)):cv2.imwrite(f'{out}/s{f:04d}.jpg',i,[1,92])
def movie(frame,n,path):
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',path],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for i in p.imap(frame,range(n)):ff.stdin.write(i.tobytes())
    ff.stdin.close();ff.wait()
    if ff.returncode:raise SystemExit('ffmpeg failed')
