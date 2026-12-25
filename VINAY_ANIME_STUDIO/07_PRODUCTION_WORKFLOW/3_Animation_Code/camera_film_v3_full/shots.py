"""Shuruaat ke saare shot. (shuru, ant, shot, cut)"""
from eng import *
import eng as E_
pz=np.load(D+'photo.npz');PH={k:pz[k].astype(f32) for k in pz.files};CW,CH=1660,1460
_pap=np.zeros((CH,CW,3),f32)+f32([214,228,234]);_r=np.random.default_rng(2);_pap+=cv2.GaussianBlur(_r.normal(0,26,(CH,CW)).astype(f32),(0,0),6)[...,None]*1.2;_pap*=(1.02-.10*(np.mgrid[:CH,:CW][0]/CH))[...,None]
_ag=wrap(MIST2,np.mgrid[:1040,:1500][1]*.5,np.mgrid[:1040,:1500][0]*.5)
def ink(st,size,fn='Kalam-Bold.ttf'):return txt(st,size,(22,16,30),ew=0,fn=fn)[...,3]/255
INK={};NOI=wrap(MIST2,np.mgrid[:400,:1700][1]*1.1,np.mgrid[:400,:1700][0]*1.1)
def write(C,st,size,cx,cy,p,seepage=1.):
    """syahi apne aap ubharti hai, baayein se daayein"""
    if p<=0:return
    if (st,size) not in INK:INK[st,size]=ink(st,size)
    a=INK[st,size];h,w=a.shape;x=np.arange(w)[None]/w;n=NOI[:h,:w];g=s(-.05,.22,p*1.25-x-.10*n)
    if p<1:a=a*g+.55*cv2.GaussianBlur(a*g*(1-g),(0,0),5)*3
    x0,y0=int(cx-w/2),int(cy-h*.62);a=a[:CH-y0];h=a.shape[0];C[y0:y0+h,x0:x0+w]*=(1-.90*np.clip(a,0,1))[...,None];C[y0:y0+h,x0:x0+w]+=np.clip(a,0,1)[...,None]*f32([20,10,12])*.6
def card(dev=1.,mode=2.,n1=0.,n2=0.):
    """photo. dev: dhulna 0..1, mode: 0 khud, 1 parchhai, 2 kaala chashma"""
    C=_pap.copy();p=PH['me'] if mode<=0 else PH['me']*(1-mode)+PH['shape']*mode if mode<1 else PH['shape']*(2-mode)+PH['two']*(mode-1) if mode<2 else PH['two']
    if dev<1:k=s(-.25,.35,dev*1.35-.25-.55*_ag)[...,None];p=(f32([58,62,60])*(1-.35*dev)+p*0)*(1-k)+p*k*(.5+.5*dev)
    C[80:1120,80:1580]=p;cv2.rectangle(C,(78,78),(1582,1122),(120,130,136),3)
    write(C,'आरव',190,1065,1236,n1);write(C,'उसे तुम्हें देखने मत देना।',120,830,1385,n2);return C
def flat(C,L,M,shade=1.,gl=None):
    q=cv2.warpAffine(np.dstack([C,np.full(C.shape[:2],255,f32)]),M,(W,H),flags=cv2.INTER_AREA if abs(M[0,0])<.6 else cv2.INTER_LINEAR);a=q[...,3:]/255;return L*(1-a)+q[...,:3]*shade
def HPH(cx,cy,z,z1=None,dx=0.,dy=0.,rot=0.,trem=1.,bg=('N1',(.42,.84,.34)),key='N1',dim=.42,t0=0.,cf=None,br=1.,th=(0,0),**kw):
    """dono haathon mein photo. cx,cy: photo ka woh hissa (0..1) jo screen ke beech ho. z: photo ki chaudai / screen"""
    kw={k:(v if callable(v) else (lambda q:lambda t:q)(v)) for k,v in kw.items()}
    def f(t,u,T_):
        im,_=place(bg[0],t,u,bg[1],None,14,dim);e=ease(u);zz=(z+((z1 or z*1.06)-z)*e)*W/930;tr=val(trem,t);r=rot+.012*sin(t*1.7)+tr*.0035*sin(t*43);jx,jy=tr*(2.6*sin(t*61)+1.7*sin(t*39+1)),tr*(2.2*sin(t*53+2)+1.5*sin(t*47));c,s_=cos(r),sin(r)
        px,py=800+930*(cx+dx*e),335+818*(cy+dy*e);A=lambda x,y:((x-px)*c-(y-py)*s_,(x-px)*s_+(y-py)*c);o=A(0,0);ox,oy=W/2+jx+o[0]*zz,H/2+jy+o[1]*zz;k,rim,_,_=LIT[key]
        C=cf(t) if cf else card(**{a:b(t) for a,b in kw.items()});p=A(800,335);q=930/CW*zz;M=f32([[q*c,-q*s_,W/2+jx+p[0]*zz],[q*s_,q*c,H/2+jy+p[1]*zz]])
        im=layer(im,S['haathH'],zz,ox,oy,r,1.,k)
        shd=cv2.warpAffine(np.full((CH,CW),255,f32),M+f32([[0,0,14],[0,0,26]]),(W,H));im*=(1-.5*cv2.resize(cv2.GaussianBlur(cv2.resize(shd/255,(W//8,H//8)),(0,0),3),(W,H)))[...,None]
        im=flat(C,im,M,f32([.90,.93,.98])*br*(1.02-.16*(V/H+.5))[...,None]);g=np.exp(-(((U+V*.8)-(-2200+4200*((t*.23+.1)%1.6)))/160)**2)*cv2.warpAffine(np.full((CH,CW),1.,f32),M,(W,H));im+=g[...,None]*f32([34,32,28])
        ox+=th[0]*zz;oy+=th[1]*zz;im=layer(im,S['haathT'],zz,ox+4,oy+12,r,.35,(0,0,0),6.);return layer(im,S['haathT'],zz,ox,oy,r,1.,k)
    f.key=key;return f
# haath mein camera, chhed se photo nikalti hui
def CAMHAND(cx,cy,z,z1,out,bg=('N1',(.55,.46,.40)),dim=.55,key='N1',glow=0.,cf=None):
    def f(t,u,T_):
        im,_=place(bg[0],t,u,bg[1],None,13,dim);zz=(z+(z1-z)*ease(u))*W/2532;r=.008*sin(t*1.9);k,rim,_,_=LIT[key];px,py=cx,cy;p=out(t);jx=2.*sin(t*2.3)+(2.5*sin(t*90) if 0<p<1 else 0);jy=2*sin(t*1.7);ox,oy=W/2-px*zz+jx,H/2-py*zz+jy
        C=cf(t) if cf else card(dev=.12,mode=0.);w_=500;q=w_/CW;y0=996;ph=C.shape[0]*q;vis=p*ph*.86;P=np.zeros((S['haathC'][0].shape[0]+520,2532,4),f32)
        im=layer(im,S['haathC'],zz,ox,oy,r,1.,k)
        if p>0:
            c=cv2.resize(C,(w_,int(ph)),interpolation=cv2.INTER_AREA);n=int(vis);piece=c[int(ph)-n:]
            if n>2:
                y=y0*1.;q_=np.dstack([piece*f32([.92,.92,.95]),np.full(piece.shape[:2],255,f32)]);sdw=np.clip(np.arange(n)/60,0,1)[:,None,None]*.45+.55;q_[...,:3]*=sdw;x_=1279-w_/2
                im=layer(im,np.dstack([np.zeros_like(piece),np.full(piece.shape[:2],255,f32)]),zz,ox+(x_+10)*zz,oy+(y+16)*zz,r,.4,(0,0,0),7.);im=layer(im,q_,zz,ox+x_*zz,oy+y*zz,r,1.,(k[0]*1.1,k[1]*1.1,k[2]*1.1))
        if glow:g=np.exp(-(((U-(1279*zz+ox-W/2))/(330*zz))**2+((V-(y0*zz+oy-H/2))/(46*zz))**2));im+=(g*glow*(.7+.3*sin(t*9))*min(1,t*3))[...,None]*f32([190,170,40])
        return im
    f.key=key;return f
# peeche se camera uthana: kohni par ghoomta haath
def UTHANA(X=.36,Y=.40,h=.52,t0=.12,t1=1.05,a0=-.86,dh=.05):
    ex,ey=1640,1450
    def f(im,t,u,T_,key):
        z=h*(1+dh*ease(u))*H/860;p=np.clip((t-t0)/(t1-t0),0,1);p=p*p*(3-2*p);p=p+.045*sin(p*pi)*p;a=a0*(1-p)+.006*sin(t*2.1);lift=10*sin(p*pi)*0+(1-p)*18+5*sin(2*pi*t/2.9);ox,oy=X*W-760*z,Y*H-430*z+lift*z;k,rim,_,_=LIT[key];c,s_=cos(a),sin(a)
        x,y=ox+(ex-(ex*c-ey*s_))*z,oy+(ey-(ex*s_+ey*c))*z;box=(0,W,0,H);cc=np.zeros((H,W,4),f32);l=cv2.warpAffine(S['armC'][0],f32([[z*c,-z*s_,x],[z*s_,z*c,y]]),(W,H),flags=cv2.INTER_AREA if z<.6 else cv2.INTER_LINEAR).astype(f32)
        v=abs(a0)*(1 if t0<t<t1 else 0)
        if v:l=cv2.blur(l,(3,9))
        im=paste(im,l,z,box,key,t);uu,vv=(U+W/2-ox)/z,(V+H/2-oy)/z;xx,yy=hair(uu,vv,700,360,t,7,350);b=tex(S['bodyB'],xx,yy,z).astype(f32);return paste(im,b,z,box,key,t)
    return f
def FINDER(im,t,u,T_,key):
    """camera ki khidki se dikhta hua"""
    e=(np.abs(U)/(W*.40))**4+(np.abs(V+6)/(H*.40))**4;m=1-s(.86,1.02,e);im=im*(m*(1-.35*s(.2,.9,e)))[...,None]+f32([12,12,14])*(1-m)[...,None];l=np.exp(-((e-.94)/.05)**2);im+=l[...,None]*f32([60,64,70])*.7;L=np.zeros((H,W),np.uint8);q=26
    for sx in(-1,1):
        for sy in(-1,1):x,y=int(W/2+sx*W*.24),int(H/2+sy*H*.24);cv2.line(L,(x,y),(x-sx*60,y),255,2,cv2.LINE_AA);cv2.line(L,(x,y),(x,y-sy*60),255,2,cv2.LINE_AA)
    cv2.circle(L,(W//2,H//2),34,170,2,cv2.LINE_AA);return im+(L.astype(f32)/255*.5)[...,None]*f32([190,215,225])
def GLINT(name,X,Y,h,pts,v=1.,col=(255,245,225),dh=.05,dx=0.,dy=0.):
    """andhere mein sirf chashme ki chamak"""
    def f(im,t,u,T_,key):
        hh=I[name][2];cx=CX.get(name);e=ease(u);h_=val(h,t)*(1+dh*e);z=h_*H/hh;L=np.zeros((H,W),f32);vv=val(v,t)
        for lx,ly in pts:
            x,y=(val(X,t)+dx*e)*W+(lx-cx)*z,(val(Y,t)+dy*e)*H+(ly-hh/2)*z;q=(U+W/2-x)/z,(V+H/2-y)/z;d=np.abs(q[1]+q[0]*.55);L+=np.exp(-(d/7)**2)*np.exp(-((q[0])/44)**2)*1.1;L+=np.exp(-((q[0]/60)**2+(q[1]/42)**2))*.28
        return im+(np.clip(L,0,1.3)*vv*(.88+.12*sin(t*17)))[...,None]*f32(col)
    return f
def CLOCK(t,u,T_,w0=.150,w1=.118,mm=None,lampf=None):
    im,v=place('N2c',t,u,(.3755,.309,w0),(.3755,.309,w1),0,.96,lampf);a,b,r=CLK['N2'];x,y=v.p(a,b);R_=r/v.w*W;m=mm(t);return hands(im,x,y,R_,m//60,m%60)
CLOCK.key='N2'
def c1(t,u,T_):
    q=t-.98;mm=11*60+46+(0 if q<0 else float(back_(q/.16,3.)));im=CLOCK(t,u,T_,mm=lambda t:mm);return im*(1-.10*(sin(t*31)>.6)*(t<.5))
c1.key='N2'
PH2=sh('N1',(.52,.50,.62),(.52,.52,.52))
mist=lambda v=.4,**k:FOG(v,**k)
nd=DUST(.18,col=(150,175,205))
LAMPF=lambda t:1-.75*(sin(t*39)>.55)*(sin(t*7.3)>.1)
def turn(t,u,T_):
    """jhatke se peeche palatna"""
    q=t;pan=s(.16,.50,q);im,_=place('N1',t,u,(.62-.30*pan,.42,.50),None,5,.92,flip=pan>.5);v=np.exp(-((q-.33)/.10)**2);im=cv2.blur(im,(int(1+520*v)|1,1)) if v>.03 else im
    if q<.24:return F('shock',.5,.46,.60,shake=2.,sx=lambda t:1-.35*s(.14,.24,q),mb=lambda t:60*s(.12,.24,q),wind=12,blink=0.)(im,t,u,T_,'N1')
    if q<.36:return F('side2',.5,.46,.62,sx=lambda t:.45+.4*s(.24,.36,q),flip=True,mb=95,wind=26)(im,t,u,T_,'N1')
    p=float(back_((q-.36)/.26,2.2));return F('mud',lambda t:.60-.14*p,.44,.60,dh=.10,sx=lambda t:.60+.40*p,rot=lambda t:.10*(1-p)-.02,mb=lambda t:70*(1-s(.36,.50,q)),wind=lambda t:9+46*np.exp(-(q-.36)*3.2),blink=0.,look=lambda t:-9+15*s(.95,1.02,q)-13*s(1.32,1.38,q),shake=lambda t:1.2,lit='N1')(im,t,u,T_,'N1')
turn.key='N1'
def step(p0=.25,p1=.72,off=250):
    def w(x,y,t):
        p=np.clip((t-p0)/(p1-p0),0,1);e=p*p*(3-2*p);o=off*(1-e);l=120*sin(e*pi);xd=x-o*.9;m=s(1450,2350,y)*(1-s(540,760,x-o*.55))
        ln=(1-s(300,2000,y))*(16*(1-e));return x-o*m+ln,y+l*m*s(1900,2400,y)
    return w
def silsila(t,u,T_):
    """aane wale pal ki tasveerein camera ke chaaron taraf"""
    im=space(t+3,1.+.12*u)*.92;n=len(THUMB);z0=.62+.10*ease(u);it=[]
    for i in range(n):
        a=i/n*2*pi+t*.62+.5;d=sin(a);it.append((d,i,a))
    it.sort();cam=False
    def cam_(im):return O('cam3',.5,.5+.29*z0/.62+.012*sin(t*2),.58*z0/.62,shadow=0,breathe=0,lit='space',rot=.02*sin(t*1.1))(im,t,0,T_,'space',None)
    for d,i,a in it:
        if d>0 and not cam:im=cam_(im);cam=True
        sc=(.30+.13*d)*z0/.62;x=.5+.39*cos(a);y=.47+.15*d*.9+.02*sin(t*1.7+i);k=max(.12,abs(cos(a*.5+t*.8+i)));C=THUMB[i];h,w=C.shape[:2];q=sc*W*.62/w;r=.10*sin(t*1.3+i*2);c,s_=cos(r),sin(r);k=.35+.65*k;M=f32([[q*k*c,-q*s_,x*W-(w/2*q*k*c-h/2*q*s_)],[q*k*s_,q*c,y*H-(w/2*q*k*s_+h/2*q*c)]]);im=flat(C,im,M,(.55+.45*(d+1)/2)*f32([1.0,.98,.92]))
    return im if cam else cam_(im)
silsila.key='space'
def thumb(pic):
    C=cv2.resize(_pap,(830,730),interpolation=cv2.INTER_AREA).copy();C[40:560,40:790]=cv2.resize(pic,(750,520),interpolation=cv2.INTER_AREA);return C
def still(f,t=.5,u=.5):
    q=f(t,u,0.).astype(f32);q=q[:, 180:1740];g=q.mean(2,keepdims=True);return np.clip((q*.6+g*.4)*f32([.95,1.02,1.1]),0,255)
MOUTHSAVE=None
THUMB=[thumb(PH['two']),thumb(still(sh('N2',(.40,.55,.70),None,O('kadamC',.55,.97,.85,lit='N2')))),thumb(still(sh('N1d',(.5,.5,.8),None,O('peeth',.5,.98,.72,lit='off')))),thumb(still(sh('P2',(.45,.55,.7)))),thumb(still(sh('N3',(.5,.5,.7),None,O('cam3',.5,.73,.34,shadow=.6,lit='N3',breathe=0)))),thumb(still(sh('N1',(.62,.42,.5),None,F('dar',.5,.48,.75,lit='N1'),blur=5)))]
def ghumav(t,u,T_):
    """ghadi teen din peeche"""
    m=11*60+47-(t*t*900+t*160);d=.5+.5*cos(2*pi*(t/2.05*3));im=CLOCK(t,u,T_,.165,.135,lambda q:m%720,None);q=cv2.blur(im,(5,5));g=im.mean(2,keepdims=True);return (im*.6+g*.4)*(f32([1.35,.95,.70])*(1-d)*.62+f32([.80,1.0,1.18])*d*1.02)+0*q
ghumav.key='N2'
def gayab(t,u,T_):
    """dukaan dhundh mein ghul jaati hai"""
    im,v=place('P2',t,u,(.50,.54,.70),(.50,.54,.62),0,.78);im=TINT((1.10,.86,.72),.85)(im,t,u,T_,'P2');g=im.mean(2,keepdims=True);n=soft(wrap(MIST,U*.16+t*22,V*.24-t*12),12.)*.55+soft(wrap(MIST2,U*.10-t*16,V*.16+90),12.)*.45;im=soft(im,14*s(.1,1.2,t));x,y=v.p(.58,.60);d=np.hypot((U+W/2-x)/900,(V+H/2-y)/620);p=1.75*s(.0,1.35,t)-.25;m=s(-.34,.40,p-d*.45-n*.62);em=f32([96,72,56])*(.40+.85*n)[...,None]*(1.10-.40*np.clip(d,0,1.6))[...,None]
    im=im*(1-m[...,None])+em*m[...,None];r=np.exp(-((m-.5)/.25)**2);im=im+(r*.10)[...,None]*f32([110,140,180]);a=s(1.0,1.45,t)*(1-s(1.72,2.02,t))
    if a>0:im=soft(F('aarav',.5,.46,.40,dh=.10,dark=.94,rimx=.25,lit='off',a=.62*a,wind=3)(im,t,u,T_,'off'),2.);im=GLINT('aarav',.5,.46,.40,lens_of,.45*a,dh=.10)(im,t,u,T_,'off')
    return im
gayab.key='P2'
def GLOW(x,y,rx,ry,col,v=1.):
    return lambda im,t,u,T_,key:im+(np.exp(-(((U+W/2-x*W)/(rx*W))**2+((V+H/2-y*H)/(ry*H))**2))*val(v,t))[...,None]*f32(col)
TH=np.array([(-.62,-.02),(-.62,.62),(-.36,.62),(-.36,-.02)]),np.array([(-.26,.0),(-.02,-.14),(.10,-.42),(.10,-.66),(.24,-.72),(.36,-.60),(.36,-.36),(.27,-.10),(.62,-.10),(.72,.0),(.70,.12),(.62,.18),(.66,.28),(.58,.38),(.58,.48),(.48,.54),(.48,.62),(.38,.66),(-.06,.66),(-.26,.56)])
def LIKE(at=.75,X=.5,Y=.44,r=.235):
    def f(im,t,u,T_,key):
        q=t-at;p=np.clip((t+.02)/.20,0,1);k=.6+.4*float(back_(p,1.8));pr=1-.14*np.exp(-((q)/.05)**2)+.10*np.exp(-max(q,0)*7)*sin(max(q,0)*26)*(q>0);R_=r*H*k*pr;cx,cy=X*W,Y*H;d=np.hypot(U+W/2-cx,V+H/2-cy);on=s(-.01,.06,q);sd=np.exp(-(np.hypot(U+W/2-cx,V+H/2-cy-22)/(R_*1.08))**8)*.5;im=im*(1-sd)[...,None]
        c=(f32([92,84,78])*(1-on)+f32([235,132,38])*on)*(1.16-.32*((V+H/2-cy)/R_*.5+.5))[...,None];m=np.clip(R_-d+.5,0,1)[...,None];im=im*(1-m)+c*m;e=np.clip(5-np.abs(d-R_+6)+.5,0,1)[...,None];im=im*(1-e*.9)+f32([245,245,250])*e*.9;L=np.zeros((H,W),np.uint8);a=-.16*np.exp(-max(q,0)*6)*sin(max(q,0)*22)*(q>0)-.05;c_,s_=cos(a),sin(a)
        for g in TH:P=(g@np.array([[c_,s_],[-s_,c_]]))*R_*.80+[cx,cy];cv2.fillPoly(L,[np.int32(P*16)],255,cv2.LINE_AA,4);cv2.polylines(L,[np.int32(P*16)],True,255,int(R_*.055),cv2.LINE_AA,4)
        w=L.astype(f32)[...,None]/255;im=im*(1-w)+f32([252,252,255])*w
        if q>0:
            for j in range(2):rr_=R_*(1.05+(q-.06*j)*2.4);g=np.exp(-((d-rr_)/10)**2)*np.clip(1-q*1.4,0,1);im+=g[...,None]*f32([230,170,80])
            P=np.zeros((H,W),f32);z=np.random.default_rng(4).random((26,3))
            for a_,b_,c2 in z:l=R_*(1.1+(1.2+1.3*b_)*(1-np.exp(-q*3.4)));dot(P,cx+cos(a_*6.28)*l,cy+sin(a_*6.28)*l+q*q*160,4+7*c2,max(0,1-q*1.05))
            im+=P[...,None]*f32([90,205,255])*1.2
        return im
    return f
def jaag(t,u,T_):
    """camera jaagta hai"""
    im,_=place('N3',t,u,(.5,.50,.44),(.5,.52,.36),7,.70);k=s(.55,1.05,t)*(.86+.14*sin(t*19)*(t<1.3));A=dict(X=.5,Y=.90,h=.68,h2=.74,shadow=.6,breathe=0,lit='N3');im=O('cam3',**A)(im,t,u,T_,'N3',None);
    if k>0:im=O('cam3g',**{**A,'shadow':0},a=float(k))(im,t,u,T_,'N3',None);im=GLOW(.41,.63,.16,.24,(190,170,30),lambda t:.55*k)(im,t,u,T_,'N3')
    return DUST(.5,col=(110,180,240))(im,t,u,T_,'N3')
jaag.key='N3'
_am=np.dstack([S['aarav'][1][...,:3],S['aarav'][1][...,3]]).astype(f32)
def lens(t,u,T_,z0=1.05,z1=2.1,refl='aarav',teal=.6,key='N3',bg='N3',eo=1.,blackat=None):
    """lens ke andar jhaankna"""
    im,_=place(bg,t,u,(.5,.5,.3),None,14,.5);e=ease(u)**eo;z=z0*(z1/z0)**e;lx,ly=792,643;ox,oy=W/2-lx*z+3*sin(t*1.3),H/2-ly*z+3*sin(t*1.7);k=f32(LIT[key][0]);im=layer(im,S['camF'],z,ox,oy,0,1.,k);R_=196*z;cx,cy=ox+lx*z,oy+ly*z;d=np.hypot(U+W/2-cx,V+H/2-cy);m=np.clip((R_-d)/6+.5,0,1)
    if refl=='aarav':
        zz=R_*1.55/765*(1+.12*u);a=s(.35,1.0,t);q=_am;w=cv2.warpAffine(q,f32([[zz*2,0,cx-722*zz],[0,zz*2,cy-470*zz]]),(W,H));w=w*np.clip(1.15-d/R_,0,1)[...,None]*.9;g=w[...,:3].mean(2,keepdims=True);im=im*(1-(m*a)[...,None]*w[...,3:]/255*.9)+(g*f32([.95,.80,.35])*.62+w[...,:3]*.15)*(m*a)[...,None]
        gl=np.exp(-(((U+W/2-cx)+.6*(V+H/2-cy)-(-260+620*((t*.75)%1.3))*z)/(26*z))**2)*np.clip(1-np.abs(V+H/2-cy)/(58*zz*1.1),0,1);im+=(gl*m*a*.55)[...,None]*f32([255,245,215])
    elif refl:
        q=refl(t,u,T_);zz=R_*2.3/W;w=cv2.warpAffine(q,f32([[zz,0,cx-W/2*zz],[0,zz,cy-H/2*zz]]),(W,H));mm=(m*np.clip(1.25-d/R_,0,1)*.62)[...,None];im=im*(1-mm)+w*mm*1.1
    if teal:r=np.exp(-((d-R_*.92)/(16*z))**2)+.35*np.exp(-(d/(R_*1.5))**2);im+=(r*teal*(.8+.2*sin(t*7)))[...,None]*f32([190,170,30])
    return im
def ear(t,u,T_):
    """gardan ke paas kisi ki saans"""
    im,_=place('N1',t,u,(.60,.45,.36),(.62,.45,.33),15,.62);p=max(0.,sin(2*pi*(t-.12)/1.15));im=F('aaravS',.93,.10,1.45,dx=-.02,dh=.03,lit='N1m',dark=.93,rimx=.35,a=lambda t:.55*s(.1,.9,t),wind=3)(im,t,u,T_,'N1m');im=soft(im,9.)
    im=F('side',.02,.30,1.62,dx=-.012,dh=.05,wind=lambda t:5+13*p,blink=0.,look=6,pins=[(1500,1080,150,-9,5,.87,.3)],lit='N1m',nod=.3)(im,t,u,T_,'N1m');im=BREATH(.80,.50,-.20,.02,.10,1.15,110,380,.70)(im,t,u,T_,'N1');return BREATH(.80,.50,-.22,.03,.95,1.2,110,380,.70)(im,t,u,T_,'N1')
ear.key='N1m'
lens_of=[(612,462),(832,462)]
side_l=[(205,468)]
def LB(im,t,u,T_,key):return im
def andhera(t,u,T_):
    """batti gayi: bas chaand ki dhar"""
    im,_=place('N1d',t,u,(.60,.44,.62),(.60,.45,.56),7,1.15,lamp=0.);im=F('shock2',.40,.46,.54,dh=.05,lit='off',dark=.12,rimx=1.3,shake=.8,blink=lambda t:hits(t,.95,1.,.10),look=lambda t:-8+18*s(.45,.55,t)-12*s(1.25,1.32,t))(im,t,u,T_,'off');return BREATH(.43,.62,.07,-.02,.7,1.0,24,120,.35)(im,t,u,T_,'off')
andhera.key='off'
G_=lambda f:lambda im,t,u,T_,key:f(im,t,u,T_,key)
def aata(t,u,T_):
    """andhere mein kaala chashma paas aata hai"""
    im,_=place('N1d',t,u,(.60,.45,.56),(.60,.46,.52),8,1.05,lamp=0.);X=lambda t:.80-.115*s(.25,1.7,t);Y=lambda t:.50-.10*s(.25,1.7,t);h=lambda t:.30+.30*s(.25,1.7,t)
    im=F('aarav',X,Y,h,dh=0,lit='off',dark=.90,rimx=.75,a=lambda t:s(.05,.6,t))(im,t,u,T_,'off');im=GLINT('aarav',X,Y,h,lens_of,lambda t:s(.10,.45,t)*.9,dh=0)(im,t,u,T_,'off');return F('shock2',.37,.47,.56,dh=.03,lit='off',dark=.12,rimx=1.3,shake=1.,blink=0.,look=lambda t:7*s(.6,.8,t))(im,t,u,T_,'off')
aata.key='off'
def kaan(X,Y,h,X2,Y2,h2,t0=-9.,t1=-8.,x0=.22,dk=.36,dh=.04,talk=False,blur=10,dka=.08):
    """uske kaan ke paas"""
    def f(t,u,T_):
        im,_=place('N1d',t,u,(.50,.45,.50),None,blur,1.0,lamp=0.);XX=lambda t:X2+x0*(1-s(t0,t1,t));im=F('aaravS',XX,Y2,h2,dh=dh,lit='off',dark=dk,talk=talk,rimx=1.35,wind=5,nod=.5)(im,t,u,T_,'off');im=GLINT('aaravS',XX,Y2,h2,side_l,.75,dh=dh)(im,t,u,T_,'off')
        im=F('side',X,Y,h,dh=dh,lit='off',dark=dka,rimx=1.2,shake=1.3,blink=0.,look=lambda t:9*s(.5,.62,t)+1.2*sin(t*31),wind=6)(im,t,u,T_,'off')
        if talk:
            for k in range(3):im=BREATH(X2-(127*h2/745*H)/W-.012,Y2+(262*h2/745),-.07,-.01,.12+k*.62,.8,20,105,.30)(im,t,u,T_,'off')
        return im
    f.key='off';return f
def batti(t,u,T_):
    """saari battiyan: jhilmil aur phir ek saath band"""
    off=1.52;im,_=place('N1',t,u,(.40,.40,.74),(.40,.40,.66),0,1.,lambda t:(1-.8*(sin(t*43)>.3)*(sin(t*9.1+1)>-.1)*(t>.15))*(t<off)+0.);im=O('peeth',.44,.965,.50,lit='N1' if t<off else 'off',refl=.35,dark=0. if t<off else .45,breathe=5)(im,t,u,T_,'N1',None);return im*(1 if t<off else .95)
batti.key='N1'
DOOR=lambda im,t,u,T_,key:im
def paani(im,t,u,T_,key):return im
SHOTS_=[
(0,1.32,c1,''),
(1.32,2.52,sh('N1',(.50,.50,.99),(.50,.48,.88),mist(.55),nd),'fade'),
(2.52,4.02,sh('N1',(.46,.52,.80),(.46,.56,.58),O('peeth',.455,.80,.27,v=True,refl=.45,wind=6),mist(.42),nd),''),
(4.02,5.42,sh('N1',(.64,.40,.44),(.62,.40,.39),F('aageC',.5,.44,.56,dh=.09,look=lambda t:-9*s(.35,.42,t)+16*s(.95,1.02,t),blink=lambda t:hits(t,.68,1.)),BREATH(.50,.60,.06,-.03,.25,1.1,26,130,.4),nd,blur=6),'whip'),
(5.42,6.86,sh('N1',(.58,.46,.52),(.60,.46,.44),UTHANA(),mist(.3,y=.75),nd,blur=3.5),''),
(6.86,7.62,sh('N2',(.62,.42,.42),(.62,.42,.38),O('click',.5,2.02,1.92,y2=2.06,h2=2.02,shadow=0,wind=6,lit='N2'),SHOT(.60),blur=6),'zoom'),
(7.62,9.12,sh('N1',(.56,.47,.52),(.50,.48,.44),mist(.6),FINDER,nd,lamp=LAMPF),''),
(9.12,10.36,sh('N1',(.40,.50,.40),(.42,.50,.33),mist(.7,y=.66,sp=1.4),nd,blur=.0),'fade'),
(10.36,11.72,sh('N1',(.60,.45,.40),(.61,.45,.36),F('side',.42,.50,.80,dh=.06,look=lambda t:-6+17*s(.45,.53,t),blink=lambda t:hits(t,.28,1.),shake=.5),nd,blur=9),'zoom'),
(11.72,13.24,ear,''),
(13.24,14.34,CAMHAND(1266,760,.72,.76,lambda t:.10*(t>.55)+.10*s(.70,.80,t)+.12*s(.95,1.05,t)),'flash'),
(14.34,15.42,CAMHAND(1279,1090,1.15,1.22,lambda t:.32+.14*s(.05,.16,t)+.16*s(.30,.42,t)+.18*s(.55,.68,t)+.20*s(.80,.95,t),glow=.0),''),
(15.42,16.46,lambda t,u,T_:SHOT(.62)(lens(t,u,T_,.72,.92,PH2,0.,'N1','N1'),t,u,T_,''),'whip'),
(16.46,17.52,sh('N1',(.58,.46,.46),(.60,.46,.40),F('pichheC',.38,.42,.56,dh=.06,lit='N1'),mist(.4,y=.72),TINT((1.12,1.02,.92),.55),VIG(.6),blur=2),'glitch'),
(17.52,19.06,HPH(.40,.46,.62,.70,dev=lambda t:.10+.95*s(.05,1.05,t),mode=0.),'flash'),
(19.06,20.30,sh('N1',(.62,.42,.40),(.62,.42,.34),F('shock2',.5,.46,.62,dh=.16,look=lambda t:-3+7*s(.3,.38,t),looky=5,blink=lambda t:hits(t,.14,1.,.09),shake=lambda t:.4+1.4*s(.3,1.,t)),nd,blur=7),''),
(20.30,21.40,HPH(.56,.36,1.15,1.28,mode=lambda t:1.0*s(.05,1.0,t),trem=.7),'fade'),
(21.40,23.16,HPH(.55,.34,1.30,1.52,dx=.04,mode=lambda t:1.+1.*s(.0,.85,t),trem=1.2),'black'),
(23.16,24.46,sh('N1',(.44,.44,.42),(.44,.44,.38),F('aarav',.5,.47,.66,dh=.12,dark=lambda t:.55-.30*s(.1,.7,t),nod=.3,wind=5),GLINT('aarav',.5,.47,.66,lens_of,lambda t:1.15*np.exp(-((t-.62)/.16)**2)+.12,dh=.12),mist(.45,y=.80),VIG(.6),blur=8),'glitch'),
(24.46,25.52,sh('N1',(.44,.44,.38),(.44,.44,.37),F('aarav',.5,.47,.74,dh=.02,dark=.45,nod=.2,wind=5),CUTIN('shock',1.62,at=.03,cy=.44,look=0.,open_=lambda t:1.05+.10*sin(t*40),sweat=.6),blur=8),''),
(25.52,27.24,turn,'zoom'),
(27.24,29.80,sh('N1',(.52,.48,.86),(.52,.50,.66),mist(.55),nd,lamp=lambda t:1-.7*(sin(t*41)>.5)*(1.55<t<1.95)),'whip'),
(29.80,31.02,sh('N2',(.62,.42,.44),(.62,.42,.40),F('photoP',.5,.31,.50,dh=.10,looky=6,shake=.8,blink=lambda t:hits(t,.5,1.),pins=[(660,1330,170,6,8,6.1,0),(1110,1330,170,6,8,6.7,1.5)]),nd,blur=6),''),
(31.02,32.26,sh('N2',(.62,.42,.34),(.62,.42,.30),F('dar2',.5,.52,1.02,dh=.08,looky=8,look=lambda t:-4+8*s(.5,.7,t),shake=1.1,blink=lambda t:hits(t,.30,1.)),nd,blur=9),''),
(32.26,33.96,HPH(.56,.60,.80,.90,dy=.03,mode=2.,n1=lambda t:.30*s(.5,1.7,t)),'whip'),
(33.96,35.50,HPH(.635,.78,1.75,1.95,mode=2.,n1=lambda t:.30+.75*s(.05,1.35,t),trem=1.3),'fade'),
(35.50,36.10,HPH(.635,.79,2.3,2.4,mode=2.,n1=1.1,trem=2.),'zoom'),
(36.10,36.86,sh(blk(),None,None,F('aarav',.5,.50,.98,dh=.10,lit='dark',dark=.30,nod=.2,wind=4),GLINT('aarav',.5,.50,.98,lens_of,lambda t:1.2*np.exp(-((t-.30)/.13)**2)+.1,dh=.10),VIG(.7)),'glitch'),
(36.86,38.16,HPH(.50,.83,1.10,1.16,mode=2.,n1=1.1,n2=lambda t:.55*s(.15,1.3,t),trem=1.2),'flash'),
(38.16,39.16,sh('N2',(.62,.42,.30),(.62,.42,.27),F('photo',.5,.56,1.30,dh=.05,look=lambda t:-9+17*s(.05,.9,t),looky=6,shake=1.4,blink=0.),nd,blur=10),''),
(39.16,41.02,HPH(.50,.86,1.16,1.24,mode=2.,n1=1.1,n2=lambda t:.55+.6*s(.0,1.25,t),trem=1.5),''),
(41.02,42.18,sh('N2',(.62,.42,.34),(.62,.42,.29),F('dar',.5,.50,.92,dh=.12,shake=lambda t:1.2+1.6*t,blink=0.,look=lambda t:1.6*sin(t*37)),CUTIN('dar',2.7,at=.0,cy=.40,hh=330,tilt=.045,col=(46,18,34),bg='lines',look=lambda t:1.4*sin(t*41),sweat=.9,side_=-1,out=9.) if 0 else VIG(.55),blur=9),'zoom'),
(42.18,43.28,sh('N2',(.40,.712,.34),(.38,.712,.33),O('kadamC',.55,.90,3.3,shadow=.35,refl=.3,warp=step(.22,.66)),SHAKE(9,9.,.66),nd,blur=2.5),''),
(43.28,44.28,sh('N2',(.46,.50,.72),(.42,.50,.70),O('kadamC',.56,.925,.80,x2=.525,shadow=.55,refl=.35,warp=step(.10,.52,200)),mist(.3,y=.86),nd,blur=1.2),''),
(44.28,45.56,sh('N2',(.26,.24,.34),(.26,.24,.28),nd,lamp=lambda t:1-.85*(sin(t*47)>.25)*(sin(t*8.3)>-.2)*(t>.35)),'zoom'),
(45.56,47.76,batti,''),
(47.76,49.44,andhera,''),
(49.44,51.36,aata,'fade'),
(51.36,53.14,kaan(.31,.48,.80,.640,.311,.70,.10,1.15),'fade'),
(53.14,54.62,kaan(.27,.47,.92,.655,.285,.82,dk=.24,talk=True),'zoom'),
(54.62,56.22,kaan(.02,.44,1.50,.650,.17,1.28,dk=.16,talk=True,dh=.05,blur=14),''),
(56.22,57.72,sh('N1d',(.5,.45,.60),(.5,.45,.54),CUTIN('aarav',1.75,at=.24,cy=.45,hh=440,tilt=.05,col=(26,16,20),line=(110,110,150),bg='lines',fy=.62,side_=-1,sh=2.,zoom=.07),GLINT('aarav',.5,.45+(.5-.62)*1.75,1.75,lens_of,lambda t:.9*np.exp(-((t-.95)/.12)**2),dh=.10),blur=9,dim=.6,lamp=0.),'black'),
(57.72,61.52,silsila,'flash'),
(61.52,63.56,ghumav,'zoom'),
(63.56,65.16,sh('P2',(.42,.52,.80),(.50,.58,.56),TINT((1.10,.86,.72),.85),mist(.35,y=.82,col=(120,96,84)),DUST(.3,col=(110,170,220)),dim=.92),'zoom'),
(65.16,67.24,gayab,''),
(67.24,68.72,sh('P2',(.485,.70,.34),(.480,.70,.27),TINT((1.05,.88,.78),.9),GLOW(.53,.42,.10,.40,(70,150,230),lambda t:.35+.55*s(.2,1.4,t)),DUST(.6,col=(110,185,240)),VIG(.65)),'black'),
(68.72,70.30,sh(sp(4,1.,1.10,.75),None,None,LIKE(.86)),'zoom'),
(70.30,72.44,sh('N3',(.50,.50,.96),(.50,.56,.62),O('cam3',.505,.700,.235,v=True,dark=.30,breathe=0,shadow=.7),DUST(.7,col=(90,170,240))),'black'),
(72.44,74.02,jaag,''),
(74.02,END,lambda t,u,T_:lens(t,u,T_,.80,2.5,'aarav',.75,eo=1.4)*(1-s(1.28,1.34,t)),'zoom'),
]
E_.SHOTS=SHOTS_;E_.STA=np.array([q[0] for q in SHOTS_])
for a,b in zip(SHOTS_,SHOTS_[1:]):assert abs(a[1]-b[0])<1e-6,(a[:2],b[:2])
E_.CAPS=[tuple(c) for c in json.load(open(D+'caps.json'))] if os.path.exists(D+'caps.json') else []
