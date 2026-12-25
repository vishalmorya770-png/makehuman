"""Kaala Chashma, Tavish style, whole film: engine. Shots live in shots.py.
python3 film.py stills OUT t t t ... | python3 film.py seg OUT frame0 frame1"""
import sys,os
import anim as A
from anim import *
from anim import R_
SPR='/tmp/k/sp/';UP='/tmp/k/u/'
# ---------- pictures ----------
def pyr(q,n=4):
    P=[q]
    for _ in range(n):P.append(half(P[-1]))
    return P
S={}
for f in sorted(os.listdir(SPR)):
    if f.endswith('.png'):S[f[:-4]]=pyr(cv2.imread(SPR+f,-1))
for k in('front','back','shout'):S[k]=T[k]
BG={i:pyr(cv2.imread(f'{UP}P{i}.png'),2) for i in range(1,13)}
BH,BW=BG[1][0].shape[:2]
# face landmarks: eyes, mouth (x,y,half width,half height,kind) kind o=open mouth painted, l=closed line; head height
I=dict(glcalm=([(632,473),(852,469)],(744,672,62,18,'l'),792),glwow=([(659,464),(877,468)],(769,671,90,40,'o'),800),richfear=([(639,550),(852,548)],(749,739,54,20,'o'),835),glhands=([(639,550),(852,548)],(749,739,54,20,'o'),835),
laugh=([],(693,614,88,42,'o'),740),sit=([(496,391),(656,391)],(575,527,46,14,'l'),596),rich=([(516,475),(740,475)],(641,660,70,18,'l'),795),richcash=([(616,475),(840,475)],(732,678,84,32,'o'),795),
richdrive=([],None,760),angry=([(603,464),(821,464)],(711,675,75,56,'o'),790),phone=([(699,433),(890,440)],(778,618,55,16,'o'),730),old=([(620,407),(831,407)],(721,631,52,16,'l'),760),
oldgive=([(651,407),(860,407)],(752,631,52,16,'l'),760),oldeyes=([],(715,631,52,16,'l'),760),mom=([(643,444),(885,440)],(766,684,78,16,'o'),825),momcough=([(570,469),(821,466)],None,825),
mompray=([(612,436),(858,436)],(728,671,60,14,'n'),825),biz=([(609,383),(814,383)],(712,587,60,14,'l'),748),biztalk=([(709,381),(913,381)],(810,592,70,18,'o'),748),bizback=([],None,700),
doc=([(585,444),(827,444)],(708,651,90,24,'o'),790),doccry=([(583,460),(825,460)],(704,678,60,14,'n'),790),manshock=([(580,341),(743,337)],(666,513,52,28,'o'),627),kid=([(260,300),(406,299)],(337,413,60,32,'o'),492),
front=([(682,480),(886,480)],(784,690,60,16,'l'),850),back=([(682,402),(862,402)],(780,577,64,28,'o'),760),shout=([(758,432),(954,432)],(855,620,86,44,'o'),810),burnt=None)
CX=dict(richdrive=520,laugh=693,oldeyes=715,bizback=735,walkback=444,walkrich=444)
FULL={'front','kid','sit'}
if 'burnt' not in S:I['burnt']=I['back'];S['burnt']=S['back']
else:I['burnt']=json.load(open(SPR+'burnt.json'));I['burnt']=(I['burnt'][0],I['burnt'][1],I['burnt'][2])
S['kid']=[q.copy() for q in S['kid']]
for l,q in enumerate(S['kid']):   # his glasses get the same dark lenses
    m=np.zeros(q.shape[:2],np.uint8);k=2**l
    for x0,x1 in((165,268),(326,424)):
        r=np.int32([[x0,268],[x0+100-6 if x1-x0>100 else x1,262],[x1-4,340],[x1-20,352],[x0+18,352],[x0+4,338]])//k;cv2.fillPoly(m,[r],255)
    m=cv2.GaussianBlur(m,(0,0),max(.6,3/k)).astype(f32)[...,None]/255*.55*(q[...,3:]/255.);q[...,:3]=(q[...,:3]*(1-m)+m*f32([40,34,30])).astype(np.uint8)
# ---------- moving parts of the places ----------
def small(q):return cv2.resize(q,(BW//4,BH//4),interpolation=cv2.INTER_AREA)
def sway_mask(i):
    q=small(BG[i][0]).astype(f32);b,g,r=q[...,0],q[...,1],q[...,2];m=np.clip((g-np.maximum(b,r*.93)-6)/18,0,1);m[int(.70*BH//4):]=0
    if i==5:h,w=m.shape;m[int(h*.27):int(h*.62),int(w*.27):int(w*.76)]=np.maximum(m[int(h*.27):int(h*.62),int(w*.27):int(w*.76)],.8*(np.ptp(q,2)[int(h*.27):int(h*.62),int(w*.27):int(w*.76)]>38))
    if i==1:h,w=m.shape;m[:]=0;m[int(h*.26):int(h*.49),int(w*.24):int(w*.545)]=1;m*=np.clip((np.arange(h)[:,None]/h-.24)/.2,0,1)
    return cv2.GaussianBlur(m,(0,0),5)
SWAY={i:sway_mask(i) for i in(1,4,5,10,11)}
_d=np.clip(BG[8][0].astype(np.int16)-BG[7][0].astype(np.int16),0,255).astype(np.uint8);_o=BG[8][0].astype(np.int16)
FM=np.clip((_o[...,2]-_o[...,0]-95)/60.,0,1).astype(f32)*np.clip((_d[...,2]-25)/50.,0,1);FM=cv2.GaussianBlur(cv2.dilate(FM.astype(f32),np.ones((9,9))),(0,0),3)
FIRE=(_d*FM[...,None]).astype(np.uint8);FSW=cv2.GaussianBlur(small(FM),(0,0),6);FSW=np.clip(FSW*1.6,0,1)
def crop(x0,y0,x1,y1):
    q=FIRE[int(y0*BH):int(y1*BH),int(x0*BW):int(x1*BW)].copy();h,w=q.shape[:2];e=np.minimum(np.minimum(np.arange(w),np.arange(w)[::-1])[None]/(.08*w),np.minimum(np.arange(h),np.arange(h)[::-1])[:,None]/(.06*h));return (q*np.clip(e,0,1)[...,None]).astype(np.uint8)
FL=[crop(.655,.735,.79,.835) if False else crop(.32,.70,.45,.835),crop(.77,.79,.88,.85),crop(.0,.46,.13,.68),crop(.34,.88,.43,.965)]
LAMP={1:[(.66,.33,260,(120,170,235),.18)],2:[(.665,.44,300,(80,170,235),.16),(.42,.40,60,(100,190,240),.3),(.70,.36,70,(100,190,240),.3)],3:[(.23,.20,110,(80,170,235),.28),(.315,.26,120,(80,170,235),.28),(.635,.23,100,(80,170,235),.28),(.688,.30,90,(80,170,235),.24),(.80,.24,120,(80,170,235),.28)],
6:[(.21,.32,330,(170,150,60),.12)],7:[(.31,.44,130,(110,180,235),.16)],12:[(.37,.28,190,(80,170,240),.3)],9:[(.66,.09,60,(60,60,255),.5)],11:[(.22,.38,90,(90,180,245),.2),(.39,.43,90,(90,180,245),.2)]}
LIT={1:((.84,.90,.97),(130,185,240),.6,1),2:((.80,.76,.78),(110,180,235),.8,-1),3:((.64,.79,.93),(80,165,235),.9,1),4:((.98,.99,1.0),(235,245,245),.35,-1),5:((.92,.97,1.0),(200,235,250),.4,-1),6:((.92,.80,.68),(220,190,90),.9,-1),
7:((.76,.85,.93),(120,185,235),.7,-1),8:((.56,.74,1.03),(40,130,255),1.3,-1),9:((.72,.62,.58),(160,150,110),.6,1),10:((.96,.96,.95),(240,240,230),.5,1),11:((.74,.86,1.0),(100,180,255),.9,-1),12:((.58,.66,.76),(70,150,225),.9,-1),'road':((.84,.76,.68),(225,190,120),1.,1),'side':((.84,.76,.68),(225,190,120),1.,1),'space':((.95,.86,.70),(230,205,90),1.,1),'dark':((.80,.72,.66),(200,170,100),1.,1)}
STAR=(.885,.80,.945,.885)
ease=lambda u:u*u*(3-2*u)*.55+u*.45
class V:pass
def place(i,t,u,c0,c1=None,blur=0.,dim=1.):
    """camera over a painted place. c=(centre x, centre y, width) as parts of the picture"""
    c1=c1 or (c0[0],c0[1],c0[2]*.93);e=ease(u);x,y,w=[a+(b-a)*e for a,b in zip(c0,c1)];x+=.0016*sin(t*1.1+i);y+=.0013*sin(t*1.4+2)
    w=min(w,.995);x=np.clip(x,w/2,1-w/2);y=np.clip(y,w/2,1-w/2)
    if i<9 and w/2+x>STAR[0] and x-w/2<STAR[2] and y+w/2>STAR[1]-.004 and y-w/2<STAR[3]:
        if y+w/2-STAR[1]<x+w/2-STAR[0] and STAR[1]-.004-w>=0:y=STAR[1]-.004-w/2
        elif STAR[0]-w>=0:x=STAR[0]-w/2
        else:y=max(w/2,STAR[1]-.004-w/2)
    v=V();v.x,v.y,v.w=x,y,w;v.p=lambda a,b:((a-x)/w*W+W/2,(b-y)/w*(W*BH/BW)+H/2);v.k=W/(w*BW)
    n=2 if blur>=3 else 1;s0=1/v.k;X=U[::n,::n]*s0+x*BW;Y=V_[::n,::n]*s0+y*BH;l=1 if s0*n>1.6 else 0;l=2 if s0*n>3.2 else l;k=2**l
    if i in SWAY:
        m=cv2.remap(SWAY[i],(X/4).astype(f32),(Y/4).astype(f32),cv2.INTER_LINEAR);a={1:9,5:9}.get(i,7);X=X+m*(a*sin(t*1.5+X*.006+Y*.003)+a*.5*sin(t*2.7+X*.011));Y=Y+m*a*.35*sin(t*1.9+X*.008)
    if i==8:
        m=cv2.remap(FSW,(X/4).astype(f32),(Y/4).astype(f32),cv2.INTER_LINEAR);q=wrap(MIST2,X*.35,Y*.30+t*260);X=X+m*(18*sin(t*9+Y*.03+X*.01)*q+10*sin(t*15+Y*.05));Y=Y+m*(26*(q-.4)+9*sin(t*11+X*.03))
    im=cv2.remap(BG[i][l],((X+.5)/k-.5).astype(f32),((Y+.5)/k-.5).astype(f32),cv2.INTER_LINEAR if s0/k>.75 or n>1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(f32)
    for j,(a,b,r,col,g) in enumerate(LAMP.get(i,())):
        fl=(.5+.5*sin(t*(2.1+j*.7)+j*2))*.5+.5*(.5+.5*sin(t*11+j*3));im+=(np.exp(-((X-a*BW)**2+(Y-b*BH)**2)/(2*r*r*1.0))*g*(.25+.75*fl))[...,None]*f32(col)*.55
    if i==8:im*=1+.05*sin(t*13)+.04*sin(t*21+1)
    if n>1:im=cv2.resize(cv2.GaussianBlur(im,(0,0),blur/n),(W,H),interpolation=cv2.INTER_LINEAR)
    elif blur>0:im=cv2.GaussianBlur(im,(0,0),blur)
    return im*dim,v
V_=A.V
# ---------- figures ----------
def seed(n):return sum(ord(c)*(i+3) for i,c in enumerate(n))
def wink(t,n,T0):
    """natural blinks, different for every person and shot"""
    p=2.3+(seed(n)%7)*.17;q=(t+T0*.37+seed(n)*.31)%p;return max(0.,1-abs(q-p*.55)/.11)
def region(X0,Y0,z,h,w,m=60):
    """screen box that a sprite covers (keeps small figures cheap)"""
    x0=int(np.clip(X0-m,0,W));x1=int(np.clip(X0+w*z+m,0,W));y0=int(np.clip(Y0-m,0,H));y1=int(np.clip(Y0+h*z+m,0,H));return x0,x1,y0,y1
def mouthenv(T_):i=int(T_*FPS);return float(MOUTH[min(len(MOUTH)-1,i)])
SK={}
def skin(n,a,b,hh):
    """skin colour just around an eye (behind the lens for people with glasses)"""
    if (n,a) not in SK:
        P=S[n][0];q=[P[int(b+dy*hh),int(a+dx*hh)] for dy,dx in((.062,-.02),(.062,.02),(.066,0.),(.058,.045),(.058,-.045),(.07,.03),(.07,-.03))];SK[n,a]=np.median(np.array(q,f32)[:,:3],0)
    return SK[n,a]
LIDK=dict(old=(.062,.034),oldgive=(.062,.034),mom=(.078,.048),momcough=(.070,.044),mompray=(.074,.042),doc=(.078,.048),doccry=(.078,.048),biz=(.062,.036),biztalk=(.062,.036))
def eyelid(cc,x,y,a,b,hh,bk,col,z,k=None):
    """an upper lid with a lash line comes down over the eye"""
    w,h=k or (.068,.046);w*=hh;h*=hh;d=(x-a)/w;arc=np.clip(1-d*d,0,1);top=b-h*1.02*arc**.8;bot=b+h*.80*arc;ln=top*(1-bk)+bot*bk;sf=max(1.2/z,1.);e=np.clip((1.02-np.abs(d))*w/sf,0,1)
    m=np.clip((ln-y)/sf+.5,0,1)*np.clip((y-(top-.010*hh))/sf+.5,0,1)*e;th=.0075*hh*(.35+.65*arc);l=np.clip((th-np.abs(y-ln))/sf+.5,0,1)*np.clip((1.10-np.abs(d))*w/sf,0,1);A_=cc[...,3:]/255;m,l=m[...,None],l[...,None]
    sh_=1-.10*np.clip((ln-y)/(h*1.6),0,1)[...,None];cc[...,:3]=cc[...,:3]*(1-m)+f32(col)*sh_*A_*m;cc[...,:3]=cc[...,:3]*(1-l)+f32([34,24,30])*A_*l;return cc
def F(name,X=.5,Y=.42,h=.5,dx=0.,dy=0.,dh=.05,flip=False,rot=0.,look=0.,talk=False,open_=None,pins=(),shake=0.,wind=9.,blink=None,lit=None,a=1.,dark=0.,nod=1.,soot=0.,bob=0.,at=None,rimx=1.,still=False):
    """person seen close: head centre at X,Y (parts of the screen), head height h (part of the screen height)"""
    def f(im,t,u,T_,key):
        eyes,mo,hh=I[name];P=S[name];sh,sw=P[0].shape[:2];cx=np.mean([e[0] for e in eyes]) if eyes else CX.get(name,sw/2);cy=hh*.5
        H_=h*(1+dh*ease(u))*H;z=H_/hh;tt=t+seed(name)*.13;xs=(X+dx*ease(u))*W+(shake*sin(t*71)+shake*.7*sin(t*47+1) if shake else 0);ys=(Y+dy*ease(u))*H+(shake*sin(t*59+2) if shake else 0)+bob*H*abs(sin(2*pi*1.5*t))
        fx=(sw-cx) if flip else cx;x0,x1,y0,y1=region(xs-fx*z,ys-cy*z,z,sh,sw,60+int(abs(rot)*900))
        if x1<=x0 or y1<=y0:return im
        uu=A.U[y0:y1,x0:x1]+W/2-xs;vv=V_[y0:y1,x0:x1]+H/2-ys;r=rot+.006*nod*sin(tt*.9);c,s_=cos(r),sin(r);x=(uu*c+vv*s_)/z;y=(-uu*s_+vv*c)/z
        if flip:x=-x
        x=x+cx;y=y+cy;b=.5-.5*cos(2*pi*tt/2.9);j=hh/800
        y=y+11*j*b*s(hh*.95,hh*2.6,y);x=x-(x-cx)*.007*b*s(hh,hh*1.5,y)*(1-s(hh*2,hh*3,y));hd=1-s(hh*.88,hh*1.28,y)
        x=x-hd*(y-hh)*.012*nod*sin(2*pi*tt/3.7);y=y-hd*3.5*j*nod*sin(2*pi*tt/2.3+1)
        if talk:e=mouthenv(T_);y=y-hd*7*j*e*sin(t*7)
        for (px,py,pr,ax,ay,fr,ph) in pins:g=np.exp(-((x-px)**2+(y-py)**2)/(2*pr*pr));x=x-g*ax*sin(2*pi*fr*t+ph);y=y-g*ay*sin(2*pi*fr*t+ph+.9)
        if name in('old','oldgive','oldeyes'):g=np.exp(-(((x-cx)/150)**2+((y-880)/190)**2));x=x-g*7*sin(tt*1.6);y=y-g*3*sin(tt*2.1)
        elif wind and name not in('biz','biztalk','bizback'):x,y=hair(x,y,cx,hh*.42,tt,wind*j,hh*.40)
        o=None;lids=[]
        if eyes:
            ew,eh=.085*hh,.047*hh;lk=look(t) if callable(look) else look
            if lk:x,y=irises(x,y,[(a_,b_,ew*.62,eh*.9) for a_,b_ in eyes],lk*j)
            bk=wink(t,name,T_-t) if blink is None else (blink(t) if callable(blink) else blink)
            if bk>.02:
                lids=[(x,y,a_,b_,min(1.,bk*1.06)) for a_,b_ in eyes]
        if mo:
            mx,my,mw,mh,kd=mo;e=mouthenv(T_) if talk else 0.
            q=open_(e) if callable(open_) else open_ if open_ is not None else ((.42+.75*e) if talk else (1. if kd=='o' else 0.))
            if kd=='o' and q!=1.:y=vs(x,y,mx,my,mw,mh,mh*1.7,q)
            elif kd=='l' and q>.05:
                hh_=mh*1.25*q;e2=((x-mx)/(mw*.80))**2+((y-my-hh_*.75)/hh_)**2;o=np.clip((1.08-e2)*3.5,0,1)*s(my-3,my+4,y)
        C=tex(P,x,y,z);cc=C.astype(f32)
        for lx,ly,a_,b_,bk in lids:cc=eyelid(cc,lx,ly,a_,b_,hh,bk,max((skin(name,*e_,hh) for e_ in eyes),key=lambda q:q.sum()),z,LIDK.get(name))
        if o is not None:
            o=o[...,None]*(cc[...,3:]/255);ins=np.where((((x-mx)/(mw*.5))**2+((y-my-mh*1.9)/(mh*.8))**2<1)[...,None],f32([70,70,150]),f32([28,22,48]));cc[...,:3]=cc[...,:3]*(1-o)+ins*o
        if soot:
            m=wrap(MIST2,x*.35+40,y*.35)*soot;cc[...,:3]*=(1-.62*m*s(.25,.7,m))[...,None]
        return paste(im,cc,z,(x0,x1,y0,y1),lit or key,t,a,dark,rimx)
    return f
def paste(im,cc,z,box,key,t,a=1.,dark=0.,rimx=1.):
    x0,x1,y0,y1=box;k,rim,rs,side_=LIT[key];Aa=cc[...,3]/255;c=cc[...,:3];gr=c.mean(2,keepdims=True)
    if key==8:rs=rs*(1+.18*sin(t*17)+.12*sin(t*29))
    c=(c*.92+gr*.08)*f32(k);yy=(V_[y0:y1,:1]/H+.5)[...,None];c=c*(1.03-.20*yy);h,w=Aa.shape;wd=float(np.clip(11*z,2.2,15))
    def ed(ddx,ddy):q=cv2.warpAffine(Aa,f32([[1,0,ddx],[0,1,ddy]]),(w,h),borderMode=cv2.BORDER_REPLICATE);return (Aa*np.clip(1-cv2.GaussianBlur(q,(0,0),wd*.35),0,1))[...,None]
    c=c+ed(-side_*wd,wd*.6)*f32(rim)*.62*rs*rimx
    if dark:c=c*(1-dark)
    if a<1:c=c*a;Aa=Aa*a
    im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-Aa[...,None])+c;return im
ST=dict(man=(.50,[(.455,-9,9)]),family=(.76,[(.38,-1,.665),(.81,.665,9)]))
def O(name,X=.5,Y=.95,h=.6,x2=None,y2=None,h2=None,flip=False,rot=0.,walk=0.,wheel=0.,mb=0,shadow=.5,a=1.,dark=0.,lit=None,v=False,look=0.,lift=0.,rimx=1.,fall=None):
    """whole figure or thing: X = middle, Y = feet, h = height, all parts of the screen (or of the picture with v=True)"""
    def f(im,t,u,T_,key,view=None):
        P=S[name];sh,sw=P[0].shape[:2];e=u if walk or wheel or mb else ease(u);xx=X+((x2-X)*e if x2 is not None else 0);yy=Y+((y2-Y)*e if y2 is not None else 0);hh=h+((h2-h)*e if h2 is not None else 0)
        if v:px,py=view.p(xx,yy);Hh=hh*H/view.w
        else:px,py,Hh=xx*W,yy*H,hh*H
        r=rot
        if fall:r=rot+fall[1]*s(fall[0],fall[0]+.5,t)
        z=Hh/sh;bb=abs(sin(2*pi*walk*t))*Hh*.012 if walk else 0;py-=bb+lift*H
        m=60+int(abs(r)*Hh);x0,x1,y0,y1=region(px-sw*z/2,py-sh*z,z,sh,sw,m)
        if x1<=x0 or y1<=y0:return im
        if shadow and not r:
            wd=sw*z*(.42 if name!='lying' else .48);q=np.exp(-(((A.U+W/2-px)/wd)**2+((V_+H/2-py-bb)/(Hh*.022+4))**2)*1.6);im*=(1-shadow*q)[...,None]
        uu=A.U[y0:y1,x0:x1]+W/2-px;vv=V_[y0:y1,x0:x1]+H/2-py;c,s_=cos(r),sin(r);x=(uu*c+vv*s_)/z;y=(-uu*s_+vv*c)/z+sh
        if flip:x=-x
        x=x+sw/2;tt=t+seed(name)*.1
        if walk and name in ST:
            hy,L=ST[name];cc=.34+.66*abs(cos(2*pi*walk*t*.5+.3));m_=s((hy-.05)*sh,(hy+.16)*sh,y)
            for hx,l0,l1 in L:
                q=(x/sw>=l0)&(x/sw<l1);d=x-hx*sw;x=np.where(q,hx*sw+d*(1+(1/cc-1)*m_),x)
            up=s(.17*sh,.3*sh,y)*(1-s(.5*sh,.6*sh,y))*s(.16,.4,np.abs(x/sw-L[0][0])) if name=='man' else 0;x=x-up*30*sin(2*pi*walk*t*.5)
        elif walk and name in('walkback','walkrich'):
            for sg in(-1,1):l=np.clip(sg*sin(2*pi*walk*t),0,1);q=(x-444)*sg>0;y=np.where(q&(y>1900),1900+(y-1900)/(1-.10*l),y)
            x=x-10*sin(2*pi*walk*t)*(1-s(1200,2200,y))
        elif name=='car' or name=='bike':y=y+4*sin(t*23)*(1-s(.5*sh,.8*sh,y))*(1 if wheel or mb else 0)
        elif name not in('cash','broken','lying','bedman'):y=y+6*(.5-.5*cos(2*pi*tt/2.9))*(1-s(.5*sh,.75*sh,y))
        elif name in('lying','bedman'):y=y+5*sin(2*pi*tt/3)*np.exp(-((x-700)/500)**2)
        if name=='car' and wheel:
            for wx in(523,2102):
                dd=np.hypot(x-wx,y-621);q=dd<196;an=wheel*t;xx_=wx+(x-wx)*cos(an)+(y-621)*sin(an);yy_=621-(x-wx)*sin(an)+(y-621)*cos(an);x,y=np.where(q,xx_,x),np.where(q,yy_,y)
        if name in('front','kid') :
            n_=I[name];x,y=hair(x,y,np.mean([e_[0] for e_ in n_[0]]),n_[2]*.42,tt,8*n_[2]/800,n_[2]*.4);bk=wink(t,name,T_-t)
            if bk>.02:
                for a_,b_ in n_[0]:y=vs(x,y,a_,b_,.085*n_[2],.047*n_[2],.068*n_[2],1-.96*bk)
        C=tex(P,x,y,z)
        if mb:C=cv2.blur(C,(mb|1,1))
        return paste(im,C.astype(f32),z,(x0,x1,y0,y1),lit or key,t,a,dark,rimx)
    f.view=True;return f
def RUN(cx=880,cy=1270,h=2860,ph=0.,sp=1.55,x=0.,x2=0.):
    def f(im,t,u,T_,key):
        C=runner(sp*t+ph,cx-(x+(x2-x)*u)*W*h/H,cy,h,t);k,rim,rs,sd=LIT[key];im,_=comp(im,C,H/h,key_=k,rim=rim);return im
    return f
def GL(X=.5,Y=.5,w=.3,rot=0.,x2=None,y2=None,w2=None,rot2=None,a=1.,t0=0.,t1=None,glow=.25,sh=True,dark=0.,spin=0.,wob=.02):
    """the black glasses as a thing: middle X,Y and width as parts of the screen, moving between t0 and t1"""
    def f(im,t,u,T_,key):
        e=ease(u) if t1 is None else s(t0,t1,t);l=lambda p,q:p if q is None else p+(q-p)*e
        cx,cy,ww,rr=l(X,x2)*W,l(Y,y2)*H,l(w,w2)*W,l(rot,rot2)+spin*t+wob*sin(t*1.3);z=ww/3900;h_=H/z;gx,gy,_=0,0,0
        uu,vv=A.U+W/2-cx,V_+H/2-cy;c,s_=cos(rr),sin(rr);x=(uu*c+vv*s_)/z+1968;y=(-uu*s_+vv*c)/z+720;G=tex(T['glasses'],x,y,z).astype(f32);Aa=G[...,3:]/255*a
        if sh:q=cv2.resize(cv2.GaussianBlur(cv2.resize(Aa[...,0],(W//8,H//8)),(0,0),5),(W,H));im=im*(1-.45*np.roll(q,int(14+ww*.02),0))[...,None]
        k,rim,_,_=LIT[key];im=im*(1-Aa)+G[...,:3]*f32(k)*1.08*a*(1-dark);le=lens(x,y)*a;im+=(le*glow*(.8+.2*sin(t*5)))[...,None]*f32([165,140,40])
        g=np.exp(-(((x+.5*y)-(-900+5200*((t*.55+.2)%1.4)))/210)**2)*le;im+=(g*.5*(1-dark))[...,None]*f32([255,245,205]);return im
    return f
# ---------- effects: f(im,t,u,T_,key) ----------
def fx(g):
    def mk(*a,**k):return lambda im,t,u,T_,key:g(im,t,u,T_,*a,**k)
    return mk
@fx
def DUST(im,t,u,T_,v=.3,vx=.03,col=(200,210,220)):return dust(im,t,vx,col,v)
@fx
def EMB(im,t,u,T_,n=46,v=1.):
    L=np.zeros((H,W),f32);r=np.random.default_rng(3).random((n,5))
    for a,b,c,d,e in r:
        q=(b+t*(.16+.3*c))%1.15;dot(L,(a+.03*sin(t*2.2+e*6)+.05*q)*W,(1.06-q)*H,1.6+3.2*d,(.7+.5*sin(t*9+e*9))*(1-q*.75))
    return im+L[...,None]*f32([60,160,255])*1.5*v
@fx
def SMOKE(im,t,u,T_,v=.6,top=.5,col=(34,36,42)):
    m=wrap(MIST,A.U*.30+t*26,V_*.42+t*52)*.7+wrap(MIST2,A.U*.2-t*18,V_*.3+t*36)*.6;y=V_/H+.5;m=np.clip(m*(1-s(top-.3,top+.35,y))+.18*m,0,1)*v;return im*(1-m[...,None])+f32(col)*m[...,None]
@fx
def FLAMES(im,t,u,T_,items=((0,.12,1.02,.7),(2,.9,1.05,.6)),blur=3):
    """burning things close to the camera. item: which flame, x, foot y, height"""
    L=np.zeros((H,W,3),f32)
    for j,(k,x,y,h) in enumerate(items):
        q=FL[k];qh,qw=q.shape[:2];z=h*H/qh;uu=(A.U[::2,::2]+W/2-x*W)/z+qw/2;vv=(V_[::2,::2]+H/2-y*H)/z+qh;up=1-vv/qh;n=wrap(MIST2,uu*.6/z*2,vv*.5/z*2+t*300)
        uu=uu+up*qw*.10*(sin(t*8+j*2+up*5)*.6+(n-.5)*1.6);vv=vv+up*qh*.12*(sin(t*11+j)+(n-.4)*2);L[::2,::2]+=0;G=cv2.remap(q,uu.astype(f32),vv.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT).astype(f32)
        if j==0:Q=G*(1+.2*sin(t*14+j))
        else:Q=Q+G*(1+.2*sin(t*14+j))
    Q=cv2.resize(cv2.GaussianBlur(Q,(0,0),blur/2+.4),(W,H));return im+Q*1.25+cv2.resize(cv2.GaussianBlur(cv2.resize(Q,(W//8,H//8)),(0,0),12),(W,H))*.5
@fx
def VIS(im,t,u,T_,col=(1.12,1.0,.72),red=0.,frame=True,on=-9.):
    """a vision: seen through the black glasses"""
    g=im.mean(2,keepdims=True);q=(im*.50+g*.50)*(f32(col)*(1-red)+f32([.50,.55,1.35])*red);d=5;q=np.dstack([np.roll(q[...,0],d,1),q[...,1],np.roll(q[...,2],-d,1)])
    q*=(1+.05*sin(V_*.9+t*30))[...,None]*(1+.04*sin(t*19))
    if frame:
        e=(np.abs(A.U)/(W*.488))**5+(np.abs(V_+6)/(H*.478))**5;m=1-s(.80,1.0,e);l=np.exp(-((e-.93)/.09)**2);q=q*(m*(1-.28*s(.2,.9,e)))[...,None]+f32([20,16,14])*(1-m)[...,None]+(l*(.65+.2*sin(t*6)))[...,None]*(f32([210,175,50])*(1-red)+f32([50,40,230])*red)
    a=s(on,on+.35,t);return im*(1-a)+q*a
@fx
def TINT(im,t,u,T_,mul=(1,1,1),sat=1.,add=0.):g=im.mean(2,keepdims=True);return (g+(im-g)*sat)*f32(mul)+add
@fx
def SHAKE(im,t,u,T_,a=8.,k=0.):q=a*(np.exp(-t*k) if k else 1);return cv2.warpAffine(im,f32([[1.02,0,-W*.01+q*sin(T_*83)],[0,1.02,-H*.01+q*sin(T_*97+1)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
@fx
def FLASH(im,t,u,T_,at=0.,d=.35,col=(235,225,200),v=1.):k=max(0.,1-(t-at)/d)**2 if t>=at else 0.;return im+k*f32(col)*v if k else im
@fx
def BLACK(im,t,u,T_,a0=0.,a1=1.,t0=0.,t1=None):
    q=u if t1 is None else np.clip((t-t0)/(t1-t0),0,1);return im*(1-(a0+(a1-a0)*q))
@fx
def SPEED(im,t,u,T_,a=.6):return speed(im,t,a)
@fx
def WARP(im,t,u,T_,a=14.):return cv2.remap(im,(A.U+W/2-.5+a*sin(V_*.012+t*3.1)).astype(f32),(V_+H/2-.5+a*.6*sin(A.U*.010+t*2.3)).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
@fx
def BLUR(im,t,u,T_,b0=10.,b1=0.):
    b=b0+(b1-b0)*ease(u);return im if b<.6 else (cv2.GaussianBlur(im,(0,0),b) if b<4 else cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),b/4),(W,H)))
@fx
def LIDS(im,t,u,T_,o=((0,0),(.5,.25),(.8,.05),(1.4,1))):
    """eyelids of somebody waking up or passing out"""
    k=np.interp(t,[a for a,_ in o],[b for _,b in o]);yy=np.abs(V_)/H+(A.U/W)**2*.35*(1 if k<.98 else 0);return im*(1-s(.52*k-.04,.52*k+.06,yy))[...,None] if k<.98 else im
NOTE=np.random.default_rng(11).random((60,6))
@fx
def NOTES(im,t,u,T_,n=34,v=1.,big=1.):
    """plain green notes come floating down"""
    L=np.zeros((H,W,4),f32)
    for a,b,c,d,e,g in NOTE[:n]:
        sc=(.5+1.2*c)*big;x=(a*1.1-.05+.03*sin(t*1.7+e*6))*W;y=((b+t*(.16+.20*c)*v)%1.25-.12)*H;an=e*6+t*(1.2+2*d)*(1 if g>.5 else -1);k=abs(cos(t*(2+2*d)+g*6))*.8+.2;w,h=56*sc,27*sc*k;cc,ss=cos(an),sin(an);R_2=np.array([[cc,ss],[-ss,cc]])
        o=lambda f:np.int32((np.array([[-w,-h],[w,-h],[w,h],[-w,h]])*f@R_2+[x,y])*16);lt=.75+.35*k;cv2.fillPoly(L,[o(1)],(24,40,24,255),cv2.LINE_AA,4);cv2.fillPoly(L,[o(.92)],(118*lt,168*lt,128*lt,255),cv2.LINE_AA,4);cv2.polylines(L,[o(.76)],True,(80*lt,128*lt,88*lt,255),2,cv2.LINE_AA,4);cv2.circle(L,(int(x),int(y)),int(9*sc*max(k,.4)),(82*lt,130*lt,92*lt,255),-1,cv2.LINE_AA)
    return im*(1-L[...,3:]/255)+L[...,:3]
def txt(st,size,col=(255,255,255),edge=(10,8,18),ew=6,wt=800):
    f=ImageFont.truetype(F3+'source/mukta.ttf',size,layout_engine=ImageFont.Layout.RAQM)
    try:f.set_variation_by_axes([wt])
    except Exception:pass
    w=int(f.getlength(st))+60;L=Image.new('RGBA',(w,int(size*1.9)));d=ImageDraw.Draw(L)
    if ew:d.text((30,int(size*1.3)),st,font=f,anchor='ls',fill=(*edge,255),stroke_width=ew,stroke_fill=(*edge,255))
    d.text((30,int(size*1.3)),st,font=f,anchor='ls',fill=(*col,255));q=np.array(L)[...,[2,1,0,3]].astype(f32);q[...,:3]*=q[...,3:]/255;return q
TX={}
@fx
def TEXT(im,t,u,T_,st,X=.5,Y=.5,size=120,col=(255,255,255),at=0.,rot=0.,a=1.,ew=6,pop=True,k=1.):
    if t<at:return im
    if (st,size,col) not in TX:TX[st,size,col]=txt(st,size,col[::-1],ew=ew)
    q=TX[st,size,col];p=np.clip((t-at)/.18,0,1);z=k*((.6+.4*(1-(1-p)**3)+.14*sin(p*pi)) if pop else 1.);h,w=q.shape[:2];M=cv2.getRotationMatrix2D((w/2,h*.53),np.degrees(rot),z);M[:,2]+=[X*W-w/2,Y*H-h*.53];L=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR)*a*(p if pop else 1);return im*(1-L[...,3:]/255)+L[...,:3]
@fx
def GRAPH(im,t,u,T_,up=True,X0=.12,X1=.88,Y=.55,amp=.30):
    n=90;r=np.random.default_rng(4 if up else 8);w=np.cumsum(r.normal(0,1,n));w=(w-np.linspace(w[0],w[-1],n))/6;x=np.linspace(X0,X1,n);y=Y+(-1 if up else 1)*(np.linspace(-1,1,n)**3*.35+np.linspace(-1,1,n)*.65+w*.32)*amp;m=max(2,int(n*min(1,.12+u*1.15)));L=np.zeros((H,W),np.uint8);p=np.int32(np.stack([x*W,y*H],1)*16)[:m]
    cv2.polylines(L,[p],False,255,9,cv2.LINE_AA,4);cv2.circle(L,tuple(int(v) for v in p[-1]),14*16,255,-1,cv2.LINE_AA,4);q=L.astype(f32)/255;g=cv2.resize(cv2.GaussianBlur(cv2.resize(q,(W//4,H//4)),(0,0),6),(W,H));c=f32([110,235,90]) if up else f32([60,50,245]);return im*(1-q[...,None])+q[...,None]*(c*.7+75)+g[...,None]*c*1.3
@fx
def SHADOW(im,t,u,T_,X=.5,Y=.36,h=.62,grow=0.,eyes=True,a=.93,name='biz',t0=0.,t1=.9):
    """a black shape with burning red eyes stands behind him"""
    P=S[name];ey,_,hh=I[name];cx=np.mean([e[0] for e in ey]) if ey else CX.get(name,700);z=h*(1+grow*u)*H/hh;x=(A.U+W/2-X*W)/z+cx;y=(V_+H/2-Y*H)/z+hh*.5;x=x+26*sin(y*.006+t*2.2)+12*sin(y*.013-t*3.4);q=tex(P,x,y,z)[...,3].astype(f32)/255;w=wrap(MIST2,A.U*.8+30*sin(t),V_*.8+t*190);k=s(t0,t1,t);m=q*s(1.2*(1-k)-.15,1.2*(1-k)+.12,w+.02)
    m=np.maximum(cv2.GaussianBlur(m,(0,0),5),cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//8,H//8)),(0,0),6),(W,H))*.6)*a;im=im*(1-m[...,None])+f32([22,12,12])*m[...,None]
    if eyes:
        L=np.zeros((H,W),f32)
        for ex,ey_ in ey[:2]:
            for r,v in((h*22,1.2),(h*70,.4)):dot(L,(ex-cx)*z+X*W,(ey_-hh*.5)*z+Y*H,r,v)
        im=im+(L*k*(.85+.15*sin(t*23)))[...,None]*f32([70,60,255])
    return im
@fx
def DEBRIS(im,t,u,T_,at=0.,n=9,big=1.):
    """burning beams and plaster come down"""
    r=np.random.default_rng(21).random((n,6));L=np.zeros((H,W,4),f32);g=np.zeros((H,W),np.uint8)
    for a,b,c,d,e,f_ in r:
        q=t-at-b*.35
        if q<0:continue
        y=(-.25+2.6*q*q+.4*q)*H;y=min(y,(.86+.2*c)*H);x=(.12+.76*a)*W;an=e*3+(q*3*(f_-.5) if y<.86*H else 0);l,w=(120+300*c)*big,(16+34*d)*big;cc,ss=cos(an),sin(an);o=lambda k:np.int32((np.array([[-l,-w],[l,-w*.8],[l*.96,w],[-l,w*.9]])*k@np.array([[cc,ss],[-ss,cc]])+[x,y])*16)
        cv2.fillPoly(L,[o(1)],(10,14,20,255),cv2.LINE_AA,4);cv2.fillPoly(L,[o(.94)],(26,42,66,255),cv2.LINE_AA,4);p=o(.9);cv2.line(g,tuple(int(v) for v in p[0]),tuple(int(v) for v in p[1]),255,7,cv2.LINE_AA,4)
    im=im*(1-L[...,3:]/255)+L[...,:3];q=g.astype(f32)/255;return im+(q*.8+cv2.resize(cv2.GaussianBlur(cv2.resize(q,(W//4,H//4)),(0,0),7),(W,H))*1.5)[...,None]*f32([40,130,255])
CR=[(np.random.default_rng(i).random(9)-.5) for i in range(15)]
@fx
def CRACKS(im,t,u,T_,X=.5,Y=.5,at=0.,r=1.,v=1.):
    if t<at:return im
    L=np.zeros((H,W),np.uint8);k=min(1,(t-at)/.12)
    for i,c in enumerate(CR):
        a=i/15*2*pi+c[0]*.4;p=[(X*W,Y*H)]
        for j in range(1,8):a2=a+c[j]*.7;q=(.16+.10*c[j])*W*r*k;p.append((p[-1][0]+cos(a2)*q*.6,p[-1][1]+sin(a2)*q*.6))
        cv2.polylines(L,[np.int32(np.array(p)*16)],False,255,3 if i%3 else 5,cv2.LINE_AA,4)
    q=(L.astype(f32)/255)[...,None]*v;return im*(1-q*.5)+q*f32([235,235,225])*.8
@fx
def FACE2(im,t,u,T_,f1,f2,at=.5,d=.1,key=7):
    a=s(at,at+d,t);x=f1(im.copy(),t,u,T_,key) if a<1 else 0;y=f2(im.copy(),t,u,T_,key) if a>0 else 0;return x*(1-a)+y*a
def PUTON(X,Y,h,at=.65,off=False,A0='front',B0='glcalm',**k):
    """the glasses come down on his face (or are lifted off)"""
    f1,f2=F(A0,X,Y,h,dh=0,**k),F(B0,X,Y,h,dh=0,**k);ey=(475-396)/792*h;w=h*H*.52/W*1.03
    def f(im,t,u,T_,key):
        q=(t-at) if not off else (at-t)
        if q>=0:im=f2(im,t,u,T_,key)
        else:
            im=f1(im,t,u,T_,key);e=s(-.55,0,q)
            if e>0:im=GL(X,Y+ey+(1-e)*.42,w*(1+.35*(1-e)),rot=.5*(1-e),glow=.1,wob=0,sh=False)(im,t,u,T_,key)
        k_=max(0,1-abs(q)/.16);return im+k_*f32([90,80,40])
    return f
def MIR(name,h=.36,x=.60,w=.34,crack=False,pan=0.,**k):
    """tall gold mirror with his own picture in it"""
    def f(im,t,u,T_,key):
        x0,x1,y0,y1=int((x-w/2)*W),int((x+w/2)*W),int(.045*H),H+40;q,_=place(7,t,u,(.45,.42,.50),(.45,.42,.47),blur=5);q=q[:, ::-1]*.82;q=F(name,x+pan,.44,h,flip=True,**k)(q,t,u,T_,7) if not callable(name) else name(q,t,u,T_,7);q=q*f32([1.06,1.0,.94])+4;sl=((A.U+V_*.7+W*3-t*40)%900);q+=(np.exp(-((sl-450)/60)**2)*10)[...,None]
        if crack:q=CRACKS(X=x,Y=.42,r=.8)(q,t,u,T_,key)
        cv2.rectangle(im,(x0-34,y0-34),(x1+34,y1),(16,26,40),-1);cv2.rectangle(im,(x0-28,y0-28),(x1+28,y1),(62,112,160),-1);cv2.rectangle(im,(x0-18,y0-18),(x1+18,y1),(92,150,200),4);cv2.rectangle(im,(x0-6,y0-6),(x1+6,y1),(20,36,56),-1);im[y0:H,x0:x1]=q[y0:H,x0:x1];return im
    return f
def WIN(shot,X=.5,Y=.5,w=.46,h=.8,fr=(235,225,200),rot=0.):
    """another scene in a panel"""
    def f(im,t,u,T_,key):
        q=shot(t,u,T_);x0,x1,y0,y1=int((X-w/2)*W),int((X+w/2)*W),int((Y-h/2)*H),int((Y+h/2)*H);x0,y0=max(0,x0),max(0,y0);cv2.rectangle(im,(x0-7,y0-7),(x1+7,y1+7),fr,-1);q=np.roll(q,(int((Y-.5)*H),int((X-.5)*W)),(0,1));im[y0:y1,x0:x1]=q[y0:y1,x0:x1];return im
    return f
def LENSCAM(shot,eye=1,t0=0.,t1=1.2,h0=1500,h1=700,ang=.02):
    """the glasses fill the picture, another scene plays inside the lenses"""
    def f(t,u,T_):q=s(t0,t1,t);cx=1968+((1045 if eye==0 else 2903)-1968)*s(t0-.4,t1,t)*(1 if h1<1200 else 0);return A.glasses(space(t+T_*.1,1.1+.3*q),t+2,cx,735,h0+(h1-h0)*q,ang*sin(t+2),(shot(t,u,T_)*1.05,.92))
    return f
def COUNTER(y=.700):
    """the wooden counter of the shop in front of a person"""
    def f(im,t,u,T_,key,view=None):
        _,py=view.p(0,y);m=s(py-1.5,py+1.5,V_+H/2)[...,None];return im*(1-m)+f.bg*m
    f.view=True;f.needbg=True;return f
def DASH():
    def f(im,t,u,T_,key,view=None):
        x=(A.U/W)*view.w+view.x;yy=.655+.022*((x-.47)/.45)**2;_,py=view.p(0,yy);m=s(py-2,py+2,V_+H/2);r=s(-.004,.004,(x-.885)-(.66-((V_+H/2)/H-.5)*view.w-view.y)*.18);m=np.maximum(m,r)[...,None];return im*(1-m)+f.bg*m
    f.view=True;f.needbg=True;return f
def sh(bg,c0,c1=None,*items,blur=None,dim=1.,lit=None,post=()):
    """one shot: a place, a camera move, people and effects in order"""
    def f(t,u,T_):
        v=None
        if callable(bg):im=bg(t,u,T_)
        else:
            b=blur if blur is not None else 0;im,v=place(bg,t,u,c0,c1,b,dim)
        key=lit or (bg if not callable(bg) else getattr(bg,'key','space'));keep=im.copy() if any(getattr(i,'needbg',0) for i in items) else None
        for i in items:
            if getattr(i,'needbg',0):i.bg=keep
            im=i(im,t,u,T_,key,v) if getattr(i,'view',0) else i(im,t,u,T_,key)
        return im
    return f
def rd(k0=1.05,k1=1.12,off=0.,blur=2.6,mist=1.2,dim=1.,ox=0.,lamp=1.):
    f=lambda t,u,T_:road(t+off,k0+(k1-k0)*u,ox=ox,blur=blur,mist=mist,dim=dim,lamp=lamp);f.key='road';return f
def sd(off=0.,sp=1.,oy=0.,dim=1.,blur=0.):
    def f(t,u,T_):im,_=side(t+off,sp,oy=oy,dim=dim);return cv2.GaussianBlur(im,(0,0),blur) if blur else im
    f.key='side';return f
def sp(off=0.,k0=1.,k1=1.08,dim=1.):
    f=lambda t,u,T_:space(t+off,k0+(k1-k0)*u)*dim;f.key='space';return f
def blk(c=(14,10,8)):
    f=lambda t,u,T_:np.zeros((H,W,3),f32)+f32(c)+np.exp(-((A.U/900)**2+(V_/560)**2))[...,None]*f32([34,26,18]);f.key='dark';return f
def mix2(f1,f2,at=.8,d=.3):
    def f(t,u,T_):
        a=s(at,at+d,t);return f1(t,u,T_) if a<=0 else f2(t,u,T_) if a>=1 else f1(t,u,T_)*(1-a)+f2(t,u,T_)*a
    return f
def old(fn):f=lambda t,u,T_:fn(t,0,A_len(fn));return f
def A_len(fn):return next(b-a for a,b,g,_ in A.SH if g is fn)
import sys as _s;_s.modules.setdefault("film",_s.modules[__name__])
from shots import LINES_
SHOTS=[(a,b,fn_,tr) for a,b,fn_,tr in A.SH]
cnt={}
for a,b,l,tr in TL['shots']:
    if l<6:continue
    k=cnt.get(l,0);cnt[l]=k+1;SHOTS.append((a,b,LINES_[l][k],tr))
for l,n in cnt.items():assert n==len(LINES_[l]),(l,n,len(LINES_[l]))
END=TL['shots'][-1][1];N=int(round(END*FPS));import re;A.CAPS=[[a,b,re.sub(r'\*([^*\s]+)\*(?=[\u0900-\u0963\u0966-\u097f])',r'\1',c),*r] for a,b,c,*r in TL['caps']];OLD={g for _,_,g,_ in A.SH}
raw=subprocess.run(['ffmpeg','-v','error','-i',F3+'sound/narration.mp3','-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout;q=np.frombuffer(raw,f32);q=np.sqrt((q[:len(q)//1000*1000].reshape(-1,1000)**2).mean(1));MOUTH=np.convolve(np.clip(q/np.percentile(q,92),0,1),[.25,.5,.25],'same');A.MOUTH=MOUTH
STA=np.array([q[0] for q in SHOTS])
def frame(f):
    T_=f/FPS;i=int(np.searchsorted(STA,T_+1e-6,side='right'))-1;a,b,fn,tr=SHOTS[i];t=T_-a;e=b-a
    im=(fn(t,0,e) if fn in OLD else fn(t,min(1.,t/e),T_)).astype(f32);nx=SHOTS[i+1][3] if i+1<len(SHOTS) else '';lf=(b-T_)*FPS;kf=t*FPS;sx,sy=2.2*sin(T_*7.3)+1.4*sin(T_*13.1),1.8*sin(T_*6.1+1)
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
    sm=cv2.resize(im,(W//8,H//8),interpolation=cv2.INTER_AREA);im=im+cv2.resize(cv2.GaussianBlur(np.maximum(sm-165,0),(0,0),5),(W,H))*.32
    im=im*(1-.38*np.clip(((A.U/W)**2*1.5+(V_/H)**2*1.3)*1.9,0,1))[...,None];im=caption(im,T_)
    r=np.random.default_rng(f);im=im+cv2.resize(r.normal(0,1.5,(H//2,W//2)).astype(f32),(W,H))[...,None];im=im*s(0,.35,T_+.12)*s(0,.9,END-T_-.02);return np.clip(im+r.random((H,W,1),dtype=f32),0,255).astype(np.uint8)
def safe(f):
    try:return frame(f)
    except Exception as e:
        import traceback;print('FRAME',f,f/FPS,repr(e),traceback.format_exc()[-400:],flush=True);return np.zeros((H,W,3),np.uint8)
if __name__=='__main__':
    m,o=sys.argv[1:3]
    if m=='stills':
        fs=[int(float(x)*FPS) for x in sys.argv[3:]]
        with Pool(4) as p:ims=[cv2.resize(i,(640,360),interpolation=cv2.INTER_AREA) for i in p.imap(safe,fs)]
        for i,x in zip(ims,sys.argv[3:]):cv2.putText(i,x,(6,20),0,.6,(0,255,255),2)
        while len(ims)%3:ims.append(ims[-1]*0)
        cv2.imwrite(o,np.vstack([np.hstack(ims[i:i+3]) for i in range(0,len(ims),3)]),[1,86])
    elif m=='lines':   # contact sheet: lines OUT first last [part of the shot]
        a,b=int(sys.argv[3]),int(sys.argv[4]);fr=float(sys.argv[5]) if len(sys.argv)>5 else .6;fs=[];lb=[];c={}
        for x,y,l,_ in TL['shots']:
            c[l]=c.get(l,0)+1
            if a<=l<=b:fs.append(int((x+(y-x)*fr)*FPS));lb.append(f'{l}.{c[l]} {fs[-1]/FPS:.1f}')
        with Pool(4) as p:ims=[cv2.resize(i,(480,270),interpolation=cv2.INTER_AREA) for i in p.imap(safe,fs)]
        for i,x in zip(ims,lb):cv2.putText(i,x,(5,17),0,.5,(0,255,255),1,cv2.LINE_AA)
        while len(ims)%4:ims.append(ims[-1]*0)
        cv2.imwrite(o,np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]),[1,88])
    else:
        f0,f1=int(sys.argv[3]),min(N,int(sys.argv[4]))
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','2','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',o],stdin=subprocess.PIPE)
        with Pool(4) as p:
            for i in p.imap(safe,range(f0,f1),chunksize=2):ff.stdin.write(i.tobytes())
        ff.stdin.close();print(o,'ffmpeg',ff.wait(),flush=True)
