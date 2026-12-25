import cv2,numpy as np,sys,subprocess
from multiprocessing import Pool
cv2.setNumThreads(1)
N=3520;W,H=1920,1080;FPS=24;NF=120
ORD=['back_hair','trousers','sash','arm_right','arm_left','jacket_shirt','neck','ears','face','front_hair']
FX,FY=1480,280
s=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def pre(im):
    a=im[...,3:].astype(np.uint16);o=im.copy();o[...,:3]=(im[...,:3]*a+127)//255;return o
def pyr(im):
    L=[im]
    for _ in range(2):L.append(cv2.resize(L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return L
TEX={}
for g in ORD:
    im=np.load(f'/tmp/an/L_{g}.npy');ys,xs=np.where(im[...,3]>3)
    b=[max(0,xs.min()//4*4-8),max(0,ys.min()//4*4-8),min(N,xs.max()//4*4+12),min(N,ys.max()//4*4+12)]
    if g=='face':
        T=np.load('/tmp/an/facetex.npy');V=[]
        for t in T:
            q=im.copy();q[FY:FY+600,FX:FX+530,:3]=t;V.append(pyr(pre(q[b[1]:b[3],b[0]:b[2]])))
        TEX[g]=(b,V)
    else:TEX[g]=(b,[pyr(pre(im[b[1]:b[3],b[0]:b[2]]))])
    if g=='neck':
        c=im[820:980,1810:1920];hsv=cv2.cvtColor(c[...,:3],cv2.COLOR_BGR2HSV)
        pm=np.zeros(c.shape[:2],np.uint8)
        for q in([(598,806),(657,789),(658,812),(600,826)],[(597,845),(658,827),(658,846),(598,861)],[(605,882),(658,864),(658,882),(607,897)]):cv2.fillPoly(pm,[np.array(q,np.int32)+[1240-1810,60-820]],1)
        m=((hsv[...,1]>105)&(hsv[...,0]>10)&(hsv[...,0]<30)&(hsv[...,2]>185)).astype(np.uint8)
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));k,lab,st,_=cv2.connectedComponentsWithStats(m)
        m=np.isin(lab,[i for i in range(1,k) if st[i,4]>250]).astype(np.uint8)*pm*255
        G=np.zeros((N//2,N//2),np.uint8);G[410:490,905:960]=cv2.resize(m,(55,80),interpolation=cv2.INTER_AREA);GLOW=G
del im
rng=np.random.default_rng(7)
U,VV=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def ease(t):return t*t*t*(t*(6*t-15)+10)
def cam(t):
    e=.35*t/5+.65*ease(np.clip(t/5,0,1));h=3150*(1380/3150)**e
    f=(3150-h)/(3150-1380);return 1755+15*f,1450+(620-1450)*f,h
def blend(t):  # 0..1 breath
    return .5-.5*np.cos(2*np.pi*t/2.9)
def disp(X,Y,t,g):
    b=blend(t);w=1-s(1350,2330,Y);dx=(X-1760)*.0045*b*s(950,1300,Y)*(1-s(1700,2300,Y));dy=-15*b*w
    if g in('arm_right','arm_left'):
        sg=1 if g=='arm_left' else -1;px,py=(2230,1230) if sg>0 else (1290,1230);th=sg*-.006*np.sin(2*np.pi*(t-.4)/2.9)*s(1200,1700,Y)
        dx=dx-(Y-py)*th;dy=dy+(X-px)*th
    if g in('neck','ears','face','back_hair','front_hair'):
        wh=1-s(700,1040,Y) if g=='neck' else 1.
        th=.0085*np.sin(2*np.pi*(t+.3)/4.6)-.004;nod=9*s(2.0,2.6,t)
        dx=dx-(Y-960)*th*wh+4*np.sin(2*np.pi*t/5)*wh;dy=dy+(X-1750)*th*wh+nod*wh
    if 'hair' in g:
        r=np.hypot(X-1745,(Y-330)*.9);w1=s(255,480,r)
        w2=s(475,650,Y)*.75*(1-s(260,330,np.abs(X-1745)));w=np.maximum(w1,w2)
        gust=.55+.45*np.sin(2*np.pi*t/3.7-.6)
        p=2*np.pi*.62*t-.0052*(X-1300)-.0065*Y
        o=.62*np.sin(p)+.28*np.sin(1.9*p+1.1)+.35
        dx=dx+25*w*gust*o;dy=dy-7*w*gust*np.sin(p+.8)
    if g=='sash':
        q=np.clip((Y-2330)/1000,0,1)**1.25*s(1890,2010,X);p=2*np.pi*.5*t-.0036*(Y-2300)
        dx=dx+q*(62*np.sin(p)+20*np.sin(2.1*p+.5)+24);dy=dy-q*10*np.cos(p)
    return dx,dy
def variant(f):
    bl={26:1,27:2,28:2,29:1}
    if f in bl:return bl[f]
    if f<52:return 0
    return min(3+(f-52),14)
def sample(P,b,mx,my,z):
    lod=np.clip(np.log2(1/z),0,1.999);l=int(lod);fr=lod-l
    def one(i):
        k=2**i;f32=np.float32
        return cv2.remap(P[i],((mx-b[0]+.5)/k-.5).astype(f32),((my-b[1]+.5)/k-.5).astype(f32),cv2.INTER_LINEAR if i else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    a=one(l);return a if fr<.03 else cv2.addWeighted(a,1-fr,one(l+1),fr,0)
Z_=np.load('/tmp/bg/tex.npz');FAR,FG,WIN=Z_['far'],Z_['fg'],Z_['win'];M_=np.load('/tmp/bg/mist.npz');MA,MB=M_['a'],M_['b']
FG=pre(FG) if False else FG
FGL=cv2.GaussianBlur(FG,(0,0),1.6)
f32=np.float32
def wrap(tex,x,y):
    h,w=tex.shape;return cv2.remap(tex,np.mod(x,w).astype(f32),np.mod(y,h).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def scene(t,k):
    """painted world; k is the camera push from 0 to 1"""
    s0=1067/1920;bx=638.5+(U-960)*s0+1.5*np.sin(t*.9);by=305+(VV-540)*s0+1.0*np.sin(t*1.3+1)
    cx0,cy0=640.,335.
    # farther things grow less: sky, mountains, town
    d=.03+.05*s(230,330,by)+.10*s(330,560,by);z=1+d*k
    x=cx0+(bx-cx0)/z;y=cy0+(by-cy0)/z
    drift=7.5*t/5*(1-s(150,250,y))*s(0,60,y+40)
    fx,fy=((x-drift)*2+.5).astype(f32),(y*2+.5).astype(f32)
    im=cv2.remap(FAR,fx,fy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(f32)
    wn=cv2.remap(WIN,fx,fy,cv2.INTER_LINEAR).astype(f32)/255
    fl=1+.35*np.sin(t*9+x*.09)*np.sin(t*5.3+y*.13);sm=cv2.resize(wn*fl,(W//4,H//4),interpolation=cv2.INTER_AREA)
    gw=cv2.resize(cv2.GaussianBlur(sm,(0,0),6),(W,H));im+=(gw*1.5+wn*.25*(fl-1))[...,None]*f32([60,140,235])
    # mist sheets drifting through the valley at different speeds
    m1=wrap(MA,x*1.1-26*t+300,y*2.1+4*np.sin(t*.7))*np.exp(-((y-430)/75)**2)
    m2=wrap(MB,x*.8+17*t,y*1.7+90)*np.exp(-((y-520)/55)**2)
    cen=np.exp(-((x-640)/230)**2)*s(250,380,y)
    a=np.clip(m1*(.34+.30*cen)+m2*.42+.16*cen,0,.75)[...,None];im=im*(1-a)+f32([172,140,160])*a
    # terrace, lantern and pillars are nearest
    zf=1+.30*k;x=cx0+(bx-cx0)/zf;y=cy0+(by-cy0)/zf;sw=1.1*np.sin(t*2.1)*s(158,250,y)*(1-s(256,264,y))*s(140,158,x)*(1-s(216,226,x))
    F=cv2.remap(FGL,((x-sw)*2+.5).astype(f32),(y*2+.5).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(f32)
    im=im*(1-F[...,3:]/255)+F[...,:3]
    lf=1+.07*np.sin(t*11)+.05*np.sin(t*17.3+1);r2=(x-187-sw)**2+(y-230)**2
    im+=((np.exp(-r2/(2*13**2))*.55+np.exp(-r2/(2*55**2))*.30)*lf)[...,None]*f32([70,150,235])
    im*=(1+.22*np.exp(-r2/(2*120**2))*(lf-.4)*(F[...,3]/255))[...,None]
    m3=wrap(MB,x*.9-22*t+500,y*2.6)*np.exp(-((y-590)/28)**2);a=(m3*.20)[...,None];im=im*(1-a)+f32([160,136,158])*a
    return im
D=[(rng.random()*1.2-.1,rng.random()*1.2-.1,rng.uniform(.4,1.6),rng.uniform(1.4,4.2),rng.random()*6.28) for _ in range(46)]
E_=[(rng.uniform(3.5,4.7),rng.uniform(-30,40),rng.uniform(-20,30),rng.uniform(70,170),rng.random()*6.28,rng.uniform(1.6,3.4)) for _ in range(26)]
def dot(L,x,y,r,v):
    R=int(r*3+2);xi,yi=int(x),int(y)
    if xi-R<0 or yi-R<0 or xi+R+1>W or yi+R+1>H:return
    yy,xx=np.mgrid[yi-R:yi+R+1,xi-R:xi+R+1];L[yi-R:yi+R+1,xi-R:xi+R+1]+=v*np.exp(-((xx-x)**2+(yy-y)**2)/(2*(r*.7)**2)).astype(np.float32)
def frame(f):
    t=f/FPS;cx,cy,h=cam(t);z=H/h
    X=(U-W/2+.5)/z+cx;Y=(VV-H/2+.5)/z+cy
    C=np.zeros((H,W,4),np.uint8)
    for g in ORD:
        b,V=TEX[g];pad=90
        x0,x1=[int(np.clip((q-cx)*z+W/2,0,W)) for q in(b[0]-pad,b[2]+pad)];y0,y1=[int(np.clip((q-cy)*z+H/2,0,H)) for q in(b[1]-pad,b[3]+pad)]
        if x1<=x0 or y1<=y0:continue
        r=np.s_[y0:y1,x0:x1];xs,ys=X[r],Y[r];dx,dy=disp(xs,ys,t,g)
        L=sample(V[variant(f)] if g=='face' else V[0],b,(xs-dx).astype(np.float32),(ys-dy).astype(np.float32),z)
        ia=255-L[...,3:].astype(np.uint16);C[r]=np.minimum(255,L+(C[r]*ia+127)//255).astype(np.uint8)
    bg=scene(t,(3150-h)/1770)
    a=C[...,3:].astype(np.float32)/255;c=C[...,:3].astype(np.float32)
    # evening grade: cooler in shadow, warmer towards the sun side
    side=(U/W)[...,None];low=(VV/H)[...,None]
    c*=np.float32([.93,.84,.86])*(1-side)+np.float32([.80,.86,.97])*side;c*=1.05-.22*low
    A=a[...,0];wd=max(3,9*z/.45)
    sh=cv2.warpAffine(A,np.float32([[1,0,-wd],[0,1,wd*.55]]),(W,H),borderMode=cv2.BORDER_REPLICATE);rim=A*np.clip(1-cv2.GaussianBlur(sh,(0,0),wd*.35),0,1)
    c+=rim[...,None]*np.float32([70,125,205])*.62
    lr=A*np.clip(1-cv2.GaussianBlur(cv2.warpAffine(A,np.float32([[1,0,wd*.8],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REPLICATE),(0,0),wd*.35),0,1)
    c+=lr[...,None]*np.float32([55,95,150])*.33
    im=bg*(1-a)+c
    # dust in the air
    L=np.zeros((H,W),np.float32)
    for x,y,p,r,ph in D:
        dot(L,(((x+.012*p*t*2-.5)*(1+.35*p*(3150-h)/1770)+.5)%1.2-.1)*W,((y-.010*p*t-.5)*(1+.35*p*(3150-h)/1770)+.5+.006*np.sin(t*1.3+ph))*H,r*(1+z*.6),.34*(.6+.4*np.sin(t*1.7+ph)))
    im+=L[...,None]*np.float32([110,170,235])
    gl=float(s(3.45,4.15,t))
    if gl>0:
        gl*=1+.10*np.sin(2*np.pi*1.4*(t-3.5));dx,dy=disp(X,Y,t,'neck')
        m=cv2.remap(GLOW,((X-dx+.5)/2-.5).astype(np.float32),((Y-dy+.5)/2-.5).astype(np.float32),cv2.INTER_LINEAR).astype(np.float32)/255
        q=z/.77;b1=cv2.GaussianBlur(m,(0,0),5*q);sm=cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA)
        b2=cv2.resize(cv2.GaussianBlur(sm,(0,0),7*q),(W,H));b3=cv2.resize(cv2.GaussianBlur(sm,(0,0),30*q),(W,H))
        im*=1-.13*gl
        im+=(c*(b3*5.5+b2*1.2)[...,None]*np.float32([.25,.75,1.25])*gl)
        k=np.clip(m*gl*1.05,0,1)[...,None];im=im*(1-k)+np.float32([188,236,255])*k
        im+=(b1*.85+b2*.75+b3*.9)[...,None]*np.float32([45,165,255])*gl
        P=np.zeros((H,W),np.float32)
        for t0,ox,oy,v,ph,r in E_:
            u=t-t0
            if u>0:dot(P,(1870+ox+26*np.sin(u*2.4+ph)-cx+u*30)*z+W/2,(895+oy-v*u*1.6-cy)*z+H/2,r*q,min(1,u*6)*max(0,1-u/1.3))
        im+=P[...,None]*np.float32([120,215,255])*1.1
    vg=1-.34*np.clip(((U/W-.5)**2*1.5+(VV/H-.5)**2*1.3)*1.9,0,1);im*=vg[...,None]
    g_=np.random.default_rng(f).normal(0,1.5,(H//2,W//2)).astype(np.float32);im+=cv2.resize(g_,(W,H))[...,None]
    return np.clip(im+np.random.default_rng(f+999).random((H,W,1),dtype=np.float32),0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='stills':
        with Pool(4) as p:
            for f,i in zip(map(int,sys.argv[2:]),p.imap(frame,map(int,sys.argv[2:]))):cv2.imwrite(f'/tmp/bg/s{f:03d}.jpg',i,[1,92])
    else:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
        with Pool(4) as p:
            for i in p.imap(frame,range(NF)):ff.stdin.write(i.tobytes())
        ff.stdin.close();ff.wait()
