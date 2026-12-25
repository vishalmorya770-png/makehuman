"""poori film ka saaman: chalna, daudna, photo, nishaan, chaabi, baarish"""
from shots import *
import shots as SH_
f32=np.float32
def poly(shape,p):m=np.zeros(shape,np.uint8);cv2.fillPoly(m,[np.int32(p)],255);return cv2.GaussianBlur(m,(0,0),1.2).astype(f32)/255
def cutp(n,m):q=S[n][0].astype(f32)*m[...,None];return q
def over(a,b):return a+b*(1-a[...,3:]/255)
PUP={}
def thigh(n,sh_,pts,k=.80):
    m=poly(sh_,pts);q=cutp(n,m);q[...,:3]*=k;L=np.zeros(sh_,np.uint8);cv2.polylines(L,[np.int32(pts)],True,255,7,cv2.LINE_AA);l=(L.astype(f32)/255*m)[...,None]*(q[...,3:]/255);q[...,:3]=q[...,:3]*(1-l)+f32([24,22,26])*l;return q
def kap(n,lo=0,hot=False):
    q=S[n][0].astype(f32);b,r=q[...,0],q[...,2]
    return ((r>=b-4)|(q[...,3]<40)).astype(f32) if not hot else 1-((np.abs(r-b)>46)|(q[...,:3].min(2)>150)).astype(f32)*(np.mgrid[:q.shape[0],:q.shape[1]][0]<1420)
def mkpup():
    # chalna: (dhad, aage ka pair, peeche ka pair, koolha)
    P=S['chalS'][0];h,w=P.shape[:2];yy,xx=np.mgrid[:h,:w];L=poly((h,w),[(365,1440),(372,1500),(520,1775),(560,1830),(600,2100),(640,2300),(640,h),(w,h),(w,1300),(365,1300)]);up=1-s(1478,1492,yy)*(xx>375)-s(1505,1512,yy)*(xx<=375);up=np.clip(up,0,1)
    hand=(((yy>1300)&(yy<1500)&(xx>800))|((xx<268)&(yy<1610)&(yy>1300))).astype(f32);body=cutp('chalS',np.maximum(up,hand).astype(f32));f_=cutp('chalS',(L*(yy>1330)*(1-hand)).astype(f32));b_=cutp('chalS',(poly((h,w),[(0,1470),(372,1470),(522,1778),(430,1900),(400,2100),(420,h),(0,h)])*(1-hand)).astype(f32));b_=over(b_,thigh('chalS',(h,w),[(440,1335),(680,1335),(668,1500),(560,1790),(420,1880),(330,1770),(372,1480)]))
    PUP['chalS']=([pyr(np.clip(q,0,255).astype(np.uint8)) for q in(body,f_,b_)],(560,1360),(.60,.62))
    P=S['daud'][0];h,w=P.shape[:2];yy,xx=np.mgrid[:h,:w];L=poly((h,w),[(640,1200),(655,1310),(720,1390),(843,1515),(900,1700),(900,h),(w,h),(w,1150),(640,1150)]);up=np.clip(1-s(1262,1276,yy)*(xx>735)-s(1318,1326,yy)*(xx<=735),0,1)*(1-(yy>1262)*(xx>735));up=np.where((xx<735)&(yy>1230)&(xx>640),up*s(1335,1315,yy) if 0 else up,up)
    body=cutp('daud',np.clip(up,0,1).astype(f32));f_=cutp('daud',(L*(yy>1190)*kap('daud')).astype(f32));b_=over(cutp('daud',((1-L)*(yy>1322)).astype(f32)),thigh('daud',(h,w),[(690,1240),(905,1240),(890,1480),(770,1640),(640,1560),(650,1330)]));PUP['daud']=([pyr(np.clip(q,0,255).astype(np.uint8)) for q in(body,f_,b_)],(800,1230),(1.05,.95))
    P=S['aaravD'][0];h,w=P.shape[:2];yy,xx=np.mgrid[:h,:w];L=poly((h,w),[(540,1200),(555,1345),(800,1480),(620,1900),(520,h),(w,h),(w,1150),(540,1150)]);body=cutp('aaravD',(1-s(1205,1222,yy)).astype(f32));f_=cutp('aaravD',(L*(yy>1140)*kap('aaravD',hot=True)).astype(f32));b_=over(cutp('aaravD',((1-L)*(yy>1190)).astype(f32)),thigh('aaravD',(h,w),[(590,1190),(860,1190),(830,1440),(700,1590),(540,1400)],.9));PUP['aaravD']=([pyr(np.clip(q,0,255).astype(np.uint8)) for q in(body,f_,b_)],(760,1220),(1.0,.95))
mkpup()
def CHAAL(name,X,Y,h,x2=None,y2=None,h2=None,hz=.95,flip=False,shadow=.5,dark=0.,lit=None,a=1.,mb=0,refl=0.,ph0=0.,amp=1.,v=True,stop=None,rimx=1.):
    """chalna / daudna: pair koolhe se ghoomte hain. hz: do kadam ka ek chakkar"""
    def f(im,t,u,T_,key,view=None):
        (B,Fr,Bk),(hx,hy),(Af,Ab)=PUP[name];sh_,sw=B[0].shape[:2];q=t if stop is None else min(t,stop);e=u if stop is None else min(1.,t/stop);X_=val(X,t)+((x2-X)*e if x2 is not None else 0);Y_=Y+((y2-Y)*e if y2 is not None else 0);hh=h+((h2-h)*e if h2 is not None else 0)
        if v:px,py=view.p(X_,Y_);Hh=hh*H/view.w
        else:px,py,Hh=X_*W,Y_*H,hh*H
        z=Hh/sh_;ph=2*pi*hz*q+ph0;c=(1-cos(ph))/2*amp;vl=sin(ph);bob=(.5-.5*cos(2*ph))*Hh*.016*amp;py-=bob
        if stop is not None and t>stop:c=c*max(.35,1-(t-stop)*5)
        x0,x1,y0,y1=region(px-sw*z/2-.15*Hh,py-sh_*z,z,sh_,int(sw+.3*Hh/z),30);aa=val(a,t)
        if x1<=x0 or y1<=y0 or aa<=0:return im
        l=int(np.clip(np.floor(np.log2(1/max(z,1e-6))+.35),0,len(B)-1));k=2**l;fl=-1 if flip else 1;cc=np.zeros((y1-y0,x1-x0,4),f32)
        def put(P,th,sc=1.):
            c_,s_=cos(th),sin(th);A=np.array([[c_,-s_*sc],[s_,c_*sc]]);A[0]*=1;o=np.array([hx,hy])-A@np.array([hx,hy]);M=np.array([[A[0,0]*k,A[0,1]*k,o[0]],[A[1,0]*k,A[1,1]*k,o[1]]]);M=np.array([[fl*z,0,px-fl*z*sw/2-x0],[0,z,py-z*sh_-y0]])@np.vstack([M,[0,0,1]]);return cv2.warpAffine(P[l],f32(M),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR).astype(f32)
        cc=put(Bk,-Ab*c,1-.09*max(0,vl)*amp);cc=over(put(Fr,Af*c,1-.09*max(0,-vl)*amp),cc);cc=over(put(B,.012*sin(2*ph)),cc)
        if mb:cc=cv2.blur(cc,(mb|1,1))
        if refl:
            r=cc[::-1];n=int(min(H,py+Hh*.5)-py)
            if n>4:
                y_=int(py);seg=r[max(0,(y1-y_)):][:min(n,H-y_)];m=min(len(seg),H-y_)
                if m>2 and y_>=0:fd=(np.clip(1-np.arange(m)/(Hh*.5),0,1)*refl)[:,None,None];q_=cv2.blur(seg[:m],(5,13))*fd;im[y_:y_+m,x0:x1]=im[y_:y_+m,x0:x1]*(1-q_[...,3:]/255)+q_[...,:3]*f32(LIT[lit or key][0])*.6
        if shadow:wd=sw*z*.45;g=np.exp(-(((U+W/2-px)/wd)**2+((V+H/2-py-bob)/(Hh*.022+4))**2)*1.6);im*=(1-shadow*aa*g)[...,None]
        return paste(im,cc,z,(x0,x1,y0,y1),lit or key,t,aa,val(dark,t),rimx)
    f.view=True;return f
def QADAM(cx,hip,foot,hz=.95,A=95,sway=9):
    """saamne ya peeth se chalna: baari baari pair uthte hain"""
    def w(x,y,t):
        ph=2*pi*hz*t;L=np.where(x<cx,max(0.,sin(ph)),max(0.,-sin(ph)))*s(hip,foot,y);x=x+sway*sin(ph)*(1-s(hip,foot,y));return x,y+A*L-A*.22*abs(sin(ph))*(1-s(hip,foot,y))
    return w
QP=lambda hz=.95:QADAM(710,2550,4300,hz,170,14);QC=lambda hz=.95:QADAM(470,1500,2600,hz);QA=lambda hz=.95:QADAM(440,1450,2650,hz)
# ---------- parda: counter ke peeche ----------
def OCC(y0,soft_=2.):
    def f(im,t,u,T_,key,v):
        _,y=v.p(0,y0);m=np.clip((V+H/2-y)/soft_+.5,0,1)[...,None];return im*(1-m)+BGIM[0]*m
    f.view=True;f.occ=True;return f
BGIM=[None]
def sc(bg,c0=None,c1=None,*items,blur=0,dim=1.,lit=None,lamp=None,flip=False):
    """sh jaisa, par asli bg yaad rakhta hai"""
    def f(t,u,T_):
        im,v=place(bg,t,u,c0,c1,blur,dim,lamp,flip);f.v=v
        if any(getattr(i,'occ',0) for i in items):BGIM[0]=im.copy()
        k=lit or bg
        for i in items:im=i(im,t,u,T_,k,v) if getattr(i,'view',0) else i(im,t,u,T_,k)
        return im
    f.key=lit or bg;return f
# ---------- photo ----------
PIX={}
def shotpic(f,t=.6,u=.5,cx=.5,sat=.62,mul=(.95,1.02,1.10),con=1.):
    q=f(t,u,0.).astype(f32);w=int(H*1500/1040);x0=int(np.clip(cx*W-w/2,0,W-w));q=cv2.resize(q[:,x0:x0+w],(1500,1040),interpolation=cv2.INTER_AREA);g=q.mean(2,keepdims=True);q=(g+(q-g)*sat);q=(q-90)*con+90;return np.clip(q*f32(mul),0,255)
def CF(pic,dev=1.,lines=(),col=None,note=None,wl=()):
    """photo ka card. pic: naam, ya f(t)->[(naam,hissa)]. lines: (likhavat,size,x,y,kitna)"""
    def f(t):
        C=_pap.copy();L=pic(t) if callable(pic) else [(pic,1.)];p=0
        for n,w in L:
            if w>0:p=p+(PH[n] if n in PH else PIX[n]).astype(f32)*w
        d=val(dev,t)
        if d<1:k=s(-.25,.35,d*1.35-.25-.55*_ag)[...,None];p=(f32([58,62,60])*(1-.35*d))*(1-k)+p*k*(.5+.5*d)
        C[80:1120,80:1580]=p;cv2.rectangle(C,(78,78),(1582,1122),(120,130,136),3)
        for st,sz,x,y,p_ in lines:write(C,st,sz,x,y,val(p_,t))
        for st,sz,x,y,p_ in wl:
            q=np.zeros_like(C)+255.;write(q,st,sz,x,y,val(p_,t));m=(1-q.mean(2,keepdims=True)/255)*1.1;C=C*(1-np.clip(m,0,1))+f32([225,232,235])*np.clip(m,0,1)
        return C
    return f
from shots import _pap,_ag
def PIC(cf,pts,shade=1.,sd=.45,a=1.,vis=None,dark=0.):
    """photo mez ya farsh par: chaar kone tasveer (v) mein"""
    def f(im,t,u,T_,key,v):
        C=cf(t);q=vis(t) if vis else 1.
        if q<=.01:return im
        P=f32([v.p(*p) for p in(pts(t) if callable(pts) else pts)]);n=int(C.shape[0]*(1-q)) ;C=C[n:];h,w=C.shape[:2];M=cv2.getPerspectiveTransform(f32([[0,0],[w,0],[w,h],[0,h]]),P);sz=np.hypot(*(P[1]-P[0]))/w
        if sz<.45:C=cv2.GaussianBlur(C,(0,0),.35/sz)
        g=cv2.warpPerspective(np.full((h,w),255,np.uint8),M,(W,H));g_=cv2.resize(cv2.GaussianBlur(cv2.resize(g,(W//4,H//4)),(0,0),2.5),(W,H)).astype(f32)/255;d=int(max(3,sz*24));im=im*(1-sd*np.roll(g_,(d,d//2),(0,1)))[...,None];q_=cv2.warpPerspective(C,M,(W,H),flags=cv2.INTER_LINEAR);m=(g.astype(f32)/255*val(a,t))[...,None];return im*(1-m)+q_*f32(LIT[key][0])*1.02*shade*(1-val(dark,t))*m
    f.view=True;return f
# ---------- chaabi aur dial ----------
def _dial():
    P=S['camB'][0].copy();cx,cy=630,654;r=P[::-1,::-1];h,w=P.shape[:2];yy,xx=np.mgrid[:h,:w];m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.array([(630,488),(606,620),(596,654),(630,690),(664,654),(654,620)],np.int32)],255);m=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),2).astype(f32)[...,None]/255;X_=(2*cx-xx).astype(f32);Y_=(2*cy-yy).astype(f32);q=cv2.remap(P,X_,Y_,cv2.INTER_LINEAR);d=cv2.medianBlur(q,31);d=np.where((np.hypot(xx-cx,yy-cy)<44)[...,None],cv2.GaussianBlur(P[560:561,560:561].repeat(h,0).repeat(w,1),(0,0),1),d);S['camB0']=pyr(np.clip(P*(1-m)+d*m,0,255).astype(np.uint8))
_dial()
def CAMB(X=.5,Y=.9,h=.7,h2=None,ang=0.,turn_=0.,lit=None,v=False,shadow=.6,x2=None,y2=None,glow=0.,dark=0.,rot=0.):
    """camera ki peeth: ang sui ka kon, turn_ chaabi ka ghumav"""
    def wp(x,y,t):
        th=val(turn_,t);c=cos(th);c=c if abs(c)>.07 else .07*(1 if c>=0 else -1);m=x>1213;return x,np.where(m,663+(y-663)/c,y)
    o=O('camB0',X,Y,h,x2=x2,y2=y2,h2=h2,breathe=0,warp=wp,lit=lit,v=v,shadow=shadow,dark=dark)
    def f(im,t,u,T_,key,view=None):
        im=o(im,t,u,T_,key,view);e=ease(u);xx=X+((x2-X)*e if x2 is not None else 0);yy=Y+((y2-Y)*e if y2 is not None else 0);hh=h+((h2-h)*e if h2 is not None else 0)
        if v:px,py=view.p(xx,yy);z=hh*H/view.w/1136
        else:px,py,z=xx*W,yy*H,hh*H/1136
        cx,cy=px+(630-714)*z,py+(654-1136)*z;a=val(ang,t);k=16;L=np.zeros((H,W),np.uint8);c,s_=sin(a),-cos(a);n=(-s_,c);p=[(cx+c*145*z,cy+s_*145*z),(cx+n[0]*12*z,cy+n[1]*12*z),(cx-c*26*z,cy-s_*26*z),(cx-n[0]*12*z,cy-n[1]*12*z)];cv2.fillPoly(L,[np.int32(np.array(p)*k)],255,cv2.LINE_AA,4);cv2.circle(L,(int(cx*k),int(cy*k)),int(24*z*k),255,-1,cv2.LINE_AA,4)
        sd=cv2.warpAffine(cv2.GaussianBlur(L,(0,0),max(.6,5*z)),f32([[1,0,7*z],[0,1,9*z]]),(W,H)).astype(f32)[...,None]/255;im=im*(1-.4*sd);m=L.astype(f32)[...,None]/255;im=im*(1-m)+f32([30,30,36])*(1-val(dark,t))*m;L[:]=0;cv2.circle(L,(int(cx*k),int(cy*k)),int(9*z*k),255,-1,cv2.LINE_AA,4);m=L.astype(f32)[...,None]/255;im=im*(1-m)+f32([150,155,160])*(1-val(dark,t))*m
        g=val(glow,t)
        if g:d=np.hypot(U+W/2-cx,V+H/2-cy);im+=((np.exp(-((d-172*z)/(10*z))**2)+.35*np.exp(-(d/(260*z))**2))*g)[...,None]*f32([190,170,30])
        return im
    f.view=True;return f
def _haathK():
    """haath, bina chaand ke tukde ke"""
    P=S['chabiH'][0].copy();h,w=P.shape[:2];yy,xx=np.mgrid[:h,:w];f=P[...,:3].astype(f32);sat=f.max(2)-f.min(2);m=((sat<34)&(P[...,3]>0)&(xx<265)&(yy>90)&(yy<520)).astype(np.uint8);m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15))),np.ones((11,11)));k,L,S_,_=cv2.connectedComponentsWithStats(m);m=np.isin(L,[i for i in range(1,k) if S_[i,4]>900]);P[m]=0;k,L,S_,_=cv2.connectedComponentsWithStats((P[...,3]>60).astype(np.uint8));P[L!=1+np.argmax(S_[1:,4])]=0;a=cv2.GaussianBlur(cv2.erode((P[...,3]>128).astype(np.uint8)*255,np.ones((3,3))),(0,0),1.2);S['haathK']=pyr((P.astype(f32)*(a/255.)[...,None]).astype(np.uint8))
_haathK()
# ---------- nishaan ----------
def _se(cx,cy,a,b,n=4,k=60):t=np.linspace(0,2*pi,k);return np.stack([cx+a*np.sign(cos(t))*np.abs(cos(t))**(2/n),cy+b*np.sign(sin(t))*np.abs(sin(t))**(2/n)],1)
def _arc(cx,cy,r,a0,a1,k=40):t=np.linspace(a0,a1,k);return np.stack([cx+r*cos(t),cy+r*sin(t)],1)
def _ic():
    I_={};arch=np.vstack([[(-.62,.55)],[(-.62,-.08)],_arc(0,-.08,.62,pi,2*pi)*[1,1]*1.0,[(.62,.55)],[(-.62,.55)]]);arch[:,1]=np.where(arch[:,1]<-.08,-.08+(arch[:,1]+.08)*.82,arch[:,1]);L=[arch,_arc(0,.13,.30,0,2*pi),_arc(0,.13,.18,0,2*pi)]
    for k in range(9):a=pi+pi*(k+.5)/9;L.append(np.array([(.36*cos(a),.13+.36*sin(a)),(.52*cos(a),.13+.52*sin(a)*.98)]))
    I_['cam']=L+[np.array([(-.62,.2),(-.78,.2)]),_arc(-.86,.2,.12,-1.3,1.3)*[-1,1]*1.+[-1.72,0] if 0 else _arc(-.80,.2,.13,pi*.55,pi*1.45)]
    I_['chashma']=[_se(-.40,.05,.31,.23),_se(.40,.05,.31,.23),np.array([(-.10,-.02),(0,-.08),(.10,-.02)]),np.array([(-.70,-.08),(-.80,-.20),(-.74,-.40)]),np.array([(.70,-.08),(.80,-.20),(.74,-.40)])]
    I_['suraj']=[_arc(0,.22,.34,pi,2*pi),np.array([(-.80,.22),(.80,.22)])]+[np.array([(.45*cos(a),.22+.45*sin(a)),(.72*cos(a),.22+.72*sin(a))]) for a in [pi+pi*(k+.5)/9 for k in range(9)]]
    I_['teesra']=[_arc(.05,.0,.62,-.9,.9),_arc(-.05,.05,.40,.3,2.0),np.array([(.10,-.62),(.22,-.30),(.05,-.05)]),np.array([(-.10,.55),(.30,.30),(.62,.42)]),_arc(.1,-.1,.80,2.2,4.4)]
    return I_
ICON=_ic()
def icon(im,kind,x,y,r,p=1.,col=(225,215,110),glow_=(175,150,25),wd=.055,hide=None,engr=True,T_=0.):
    """patthar par khuda, bheetar se halka chamakta nishaan. p: kitna jaga"""
    x0,x1,y0,y1=int(max(0,x-r*1.6)),int(min(W,x+r*1.6)),int(max(0,y-r*1.6)),int(min(H,y+r*1.6))
    if x1-x0<4 or y1-y0<4:return im
    L=np.zeros((y1-y0,x1-x0),np.uint8);k=16
    for q in ICON[kind]:cv2.polylines(L,[np.int32((q*r*.92+[x-x0,y-y0])*k)],False,255,max(1,int(r*wd)),cv2.LINE_AA,4)
    L=L.astype(f32)/255
    if hide is not None:X_=(U[y0:y1,x0:x1]+W/2-x)/r;Y_=(V[y0:y1,x0:x1]+H/2-y)/r;n=wrap(MIST2,X_*60+90,Y_*60+30);L=L*np.clip(hide(X_,Y_,n),0,1)
    R_=im[y0:y1,x0:x1]
    if engr:R_*=(1-.55*L)[...,None];sh_=np.roll(L,(2,2),(0,1))*(1-L);R_+=sh_[...,None]*16
    if p>0:g=cv2.GaussianBlur(L,(0,0),max(1.5,r*.05));g2=cv2.resize(cv2.GaussianBlur(cv2.resize(L,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),max(1.,r*.055)),(x1-x0,y1-y0));pu=.88+.12*sin(T_*3.1);R_+=((L*.85)[...,None]*f32(col)+(g*.75+g2*.9)[...,None]*f32(glow_))*p*pu
    return im
DISC=[(.261,.420,.092),(.500,.420,.092),(.7625,.420,.092)]
CHHUPA=lambda X_,Y_,n:s(.05,.55,X_*.55+Y_*.25+n*.8-.42)*(1-s(.55,.80,np.hypot(X_,Y_)*.55+n*.3))
def NISH(**p):
    """deewar ke nishaan. cam, chashma, teesra: 0..1 ya f(t)"""
    def f(im,t,u,T_,key,v):
        for n,(x,y,r) in zip(('cam','chashma','teesra'),DISC):
            if n in p:
                q=val(p[n],t);xx,yy=v.p(x,y);rr_=r/v.w*W;im=icon(im,n,xx,yy,rr_,q,hide=CHHUPA if n=='teesra' else None,T_=T_)
                if n=='teesra':d=np.hypot((U+W/2-xx+rr_*.35)/(rr_*1.05),(V+H/2-yy)/(rr_*1.1));im=im*(1-.72*np.exp(-d**4))[...,None]
        return im
    f.view=True;return f
# ---------- mausam aur hawa ----------
@fx
def RAIN(im,t,u,T_,v=.5,n=170,sl=.18,sp=2.4,col=(235,225,210)):
    r=np.random.default_rng(11);L=np.zeros((H,W),np.uint8);a=val(v,t)
    for _ in range(n):x,y,d=r.random()*1.3-.15,r.random(),r.uniform(.5,1.);y=(y+t*sp*d)%1.2-.1;l=70*d;cv2.line(L,(int((x-sl*(y)*.3)*W),int(y*H)),(int((x-sl*(y)*.3)*W-l*sl),int(y*H+l)),int(150*d),1+int(d*1.6),cv2.LINE_AA)
    return im*(1-.12*a)+(cv2.blur(L,(1,5)).astype(f32)/255*a)[...,None]*f32(col)
@fx
def HAWA(im,t,u,T_,v=.6,at=0.,d=1.6):
    """hawa ka jhonka: behti lakeerein aur patte"""
    q=(t-at)/d
    if q<0 or q>1.3:return im
    r=np.random.default_rng(7);L=np.zeros((H,W),np.uint8)
    for i in range(16):
        y=r.uniform(.08,.9);ph=r.random()*6;l=r.uniform(.2,.5);x0=1.25-q*2.4*r.uniform(.8,1.3)+r.uniform(-.3,.3);X_=np.linspace(x0,x0+l,24);Y_=y+.02*sin(X_*9+ph);cv2.polylines(L,[np.int32(np.stack([X_*W,Y_*H],1)*16)],False,int(r.uniform(70,170)),2,cv2.LINE_AA,4)
    im=im+(cv2.GaussianBlur(L,(0,0),1.2).astype(f32)/255*v*sin(pi*min(1,q/1.3)))[...,None]*f32([230,215,190]);return im
def KAPDA(regs,f_=.55,amp=1.):
    """parda hilta hai. regs: (x,y,rx,ry,kitna)"""
    def f(im,t,u,T_,key,v):
        dx=0
        for i,(x,y,rx,ry,a) in enumerate(regs):px,py=v.p(x,y);ax,ay=rx/v.w*W,ry/v.w*W;g=np.exp(-(((U+W/2-px)/ax)**4+((V+H/2-py)/ay)**4));dx=dx+g*a/v.w*val(amp,t)*(sin(2*pi*f_*t+i*1.3-(V+H/2)*.006*v.w)+.4*sin(2*pi*f_*2.3*t+i))*np.clip(((V+H/2-py)/ay+1)/1.6,0,1.2)
        return cv2.remap(im,(U+W/2-.5+dx).astype(f32),(V+H/2-.5).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    f.view=True;return f
PARDA=KAPDA([(.335,.36,.075,.27,14),(.69,.36,.085,.27,16)]);PARDA1=KAPDA([(.295,.36,.042,.26,5),(.592,.36,.042,.26,5)],.32)
def _note():
    h,w=300,680;r=np.random.default_rng(3);q=np.zeros((h,w,3),f32)+f32([176,150,170]);yy,xx=np.mgrid[:h,:w];q+=(10*sin(xx*.05+yy*.03)+7*sin(yy*.11))[...,None];cv2.rectangle(q,(16,16),(w-17,h-17),(120,92,118),4);cv2.circle(q,(w//2+120,h//2),82,(132,104,130),-1);cv2.circle(q,(w//2+120,h//2),82,(96,70,96),5)
    for k in range(5):cv2.line(q,(60,80+k*34),(270-k*22,80+k*34),(118,90,116),7,cv2.LINE_AA)
    cv2.rectangle(q,(2,2),(w-3,h-3),(70,52,70),4);return np.dstack([np.clip(q,0,255),np.full((h,w),255,f32)]).astype(np.uint8)
S['note']=pyr(_note())
def NOTES(X,Y,h=.10,n=5,fall=None,dark=0.,a=1.):
    """mez par rakhe note"""
    L=[(.0,.0,.12),(.018,-.006,-.18),(-.022,.004,.30),(.010,.010,-.04),(-.006,-.004,.20)][:n]
    def f(im,t,u,T_,key,v):
        for i,(dx,dy,r) in enumerate(L):
            q=1. if fall is None else np.clip((t-fall-i*.06)/.22,0,1);
            if q<=0:continue
            px,py=v.p(X+dx,Y+dy-.05*(1-q)**2);z=h/v.w*H/300;c,s_=cos(r),sin(r);A=np.array([[z*c,-z*s_],[z*s_*.46,z*c*.46]]);o=np.array([px,py])-A@[340,150];M=np.hstack([A,o[:,None]]);sd=cv2.warpAffine(np.full((300,680),1.,f32),f32(M+[[0,0,4],[0,0,7]]),(W,H));im=im*(1-.35*cv2.blur(sd,(9,9)))[...,None];l=1 if z<.6 else 0;q_=cv2.warpAffine(S['note'][l],f32(M@np.diag([2**l,2**l,1.])),(W,H)).astype(f32);im=im*(1-q_[...,3:]/255*val(a,t))+q_[...,:3]*f32(LIT[key][0])*(1-val(dark,t))*val(a,t)
        return im
    f.view=True;return f
# ---------- do hisson wala parda ----------
def DOFAAD(A,B,tilt=.10,at=0.,k=.5,bar=7.,open2=None):
    def f(t,u,T_):
        a,b=A(t,u,T_),B(t,u,T_);p=np.clip((t-at)/.16,0,1);p=float(back_(p,1.2));q=0 if open2 is None else np.clip((t-open2)/.16,0,1);x=(k-.5)*W+(1-p)*W*.0;d=U-x+V*tilt;m=np.clip(d+.5,0,1)[...,None]
        if open2 is not None:b=b*float(back_(q,1.)) if q>0 else b*0
        im=a*(1-m)+b*m;e=np.clip(bar-np.abs(d)+.5,0,1)[...,None];return im+(f32([255,252,248])-im)*e
    f.key='dark';return f
def GHOST(name,X,Y,h,a,**k):
    """yaad: halka, tairta chehra"""
    g=F(name,X,Y,h,**k)
    def f(im,t,u,T_,key):q=g(im.copy(),t,u,T_,key);w=val(a,t);return im*(1-w)+soft(q,1.2)*w
    return f
@fx
def TARANG(im,t,u,T_,x=.5,y=.5,v=1.,at=0.,n=3,sp=.9,col=(200,190,150)):
    """awaaz ki gol lehrein"""
    d=np.hypot(U+W/2-x*W,V+H/2-y*H);L=0
    for i in range(n):
        q=(t-at-i*.28)
        if q>0:q=q%(n*.28+.3);L=L+np.exp(-((d-(60+q*sp*W*.7))/7)**2)*max(0,1-q/1.0)
    return im+(L*val(v,t)*.30)[...,None]*f32(col) if not np.isscalar(L) else im
def SEPIA(k=1.):return TINT((.78,.98,1.12),1-.85*k)
def ULTA(f):return f
