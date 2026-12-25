"""shots 226-259 ki harkat aur aakhri card"""
from plan4 import *
import plan4 as _p4
R={}; CUT={}; XF={}
def shot(g):
    def d(f): R[g]=f; return f
    return d
def turnY(y,t0,t1,n=1.):
    """chaabi apni leti dhuri par ghoomti hai: layer upar-neeche chapti hokar palatti hai"""
    def f(x,Y,t):
        q=seg(t,t0,t1)
        if not 0<q<1: return 0*x,0*Y
        k=cos(2*pi*n*ease(q)); k=k if abs(k)>.14 else (.14 if k>=0 else -.14); return 0*x,(Y-y*H)*(1/k-1)
    return f
@shot(226)
def _(d):
    t0=wt(226,3,1.2)-.1; s=Shot(92,d,fg='N',parts=[('key',lambda p:M.sam(p,'key',[(.236,.52),(.243,.60),(.240,.66),(.228,.485)],[(.285,.60),(.262,.47),(.215,.60),(.255,.42),(.20,.72)],(.215,.465,.272,.70)))],cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.05,1.10,cx=.44,cy=.54)),env='table',face=False,lamps=[],teal=lambda t:.03+.9*ss(t0+.6,t0+1.3,t)); s.L['key'].df.add(turnY(.592,t0,t0+1.15)); s.L['key'].Z=np.full_like(s.L['key'].Z,s.zat(.243*W,.592*H)); return s
CUT[226]=lambda d:[(wt(226,2,.9)-.1,(Cam(0,0,0,2.2,cx=.26,cy=.55),Cam(0,0,.06,2.3,cx=.26,cy=.55)))]
@shot(227)
def _(d):
    t0=wt(227,1,1.4)-.1; s=Shot(227,d,fg='N',cam=(Cam(0,0,0,1.55,cx=.33,cy=.58),Cam(0,0,.12,1.8,cx=.28,cy=.60)),env='table',face=False,lamps=[],teal=lambda t:1+.3*ss(t0,t0+.5,t)+.1*sin(t*5)); keyturn(s,'bg',.247,.605,105,t0,t0+1.0,1.,165); return s
@shot(228)
def _(d):
    a=wt(228,6,2.7)-.35
    def one(q): return Shot(228,q,fg=lambda p:M.sam(p,'fg',[(.70,.25),(.70,.45),(.60,.70),(.75,.60),(.86,.60),(.52,.54),(.64,.80)],[(.25,.6),(.95,.6),(.60,.90),(.40,.4)],(.45,.13,.91,.88)),parts=[('cam',lambda p:M.sam(p,'cam',[(.28,.62),(.24,.55),(.40,.75),(.15,.70),(.28,.92)],[(.05,.4),(.55,.9),(.7,.5)],(.09,.44,.47,1.)))],cam=(Cam(0,0,0,1.06,cx=.46,cy=.5),Cam(0,0,.10,1.14,cx=.42,cy=.52)),env='room',fog=None,fogf=0,face=False,teal=lambda t:1+.35*ss(0,.4,t)*sin(t*6)*.5,hh=.004,acts=lambda s:[('fg',Mv(lambda t:-46*(1-ease(seg(t,.1,.9))),lambda t:-10*abs(sin(t*5))*(1-ss(.8,1.1,t)))),('fg',P(.86,.62,110,Ez(.1,.7,14),Tr(2,6))),('bg',Cu(.40,.57,.0,.40,34,1.7)),('cam',Mv(lambda t:1.4*sin(t*52)*ss(.3,.6,t),Z0))])
    def two(q): 
        T=cv2.resize(cv2.imread('/home/user/film/u/229.jpg'),(1000,560)); im=np.zeros((1250,1000,3),np.uint8)+np.uint8([196,212,216]); pic=cv2.imread('/home/user/film/u/230.jpg')[int(.17*H):int(.72*H),int(.29*W):int(.74*W)]; im[70:1010,60:940]=cv2.resize(pic,(880,940)); return backslot(q,im,.1,lambda t:.62*ease(seg(t,.1,1.35)))
    return auto_seq([(a,one),(0,two)],d)
def backslot(d,tex,t0,ln,cam=None,glow=.16):
    def im(p):
        m=np.zeros((H,W),f32); m[int(.655*H):,int(.262*W):int(.642*W)]=1; from prep import lama; return lama(p.im.copy(),m)
    s=Shot(94,d,fg='N',imfn=im,cam=cam or (Cam(0,-.02,0,1.18,cx=.46,cy=.56),Cam(0,.0,.05,1.24,cx=.46,cy=.64)),env='table',face=False,lamps=[],hh=.0022,post=lambda s:[lambda o,t,c:add_glow(o,W*.5,H*1.0,640,TEAL,glow+.03*noise1(t*4))]); eject(s,'bg',(.276,.648),(.624,.645),(.0,.85),ln,tex); s.L['bg'].df=Def().add(Mv(lambda t:1.2*sin(t*48)*ss(t0-.3,t0,t)*(1-ss(t0+1.2,t0+1.5,t)),Z0)); return s
@shot(229)
def _(d):
    s=Shot(229,d,fg='N',cam=In(.05,f=1.1),env='table',face=False,lamps=[],bgz=(.6,.62),post=lambda s:[dap(.16,2.6,6,seed=4),fall(.1,.8,.05,-2,18,50,1.6,5,(150,180,200),.45,6.)]); C=lambda x,y,f,z=0:Cam(0,0,z,f,cx=x,cy=y); a,b,c=wt(229,1,1.4)-.7,wt(229,3,2.8)-.1,wt(229,6,5.6)-.35; inphoto(s,[(.0,.0),(.86,.0),(.90,1.),(.02,1.)],develop(-.2,.9)); campath(s,[(0,C(.44,.5,1.10)),(a,C(.40,.5,1.14)),(a+.6,C(.225,.50,2.0)),(b,C(.225,.49,2.08)),(b+.65,C(.475,.50,2.0)),(c,C(.478,.50,2.1)),(c+.7,C(.69,.45,2.0)),(d,C(.70,.45,2.15))]); s.post.append(darkfog(.70,.46,.075,.20,.80,(7,6,5),12)); return s
@shot(230)
def _(d):
    s=Shot(230,d,fg='N',cam=In(.05,f=1.1),env='table',face=False,lamps=[],bgz=(.6,.62),post=lambda s:[dap(.20,2.6,6,seed=5)]); C=lambda x,y,f,z=0:Cam(0,0,z,f,cx=x,cy=y); a=wt(230,1,.6)+.3; campath(s,[(0,C(.50,.5,1.08)),(a,C(.51,.5,1.14)),(a+1.6,C(.655,.44,2.5)),(d,C(.660,.44,2.95))]); s.post.append(darkfog(.665,.44,.045,.13,.86,(6,5,4),12)); return s
L3=['THE FIRST TWO HAVE','FOUND EACH OTHER.','THE LAST ONE IS','ALREADY AWAKE.']
@shot(231)
def _(d): return strips.strip('three',[(L3[0],wt(231,3,2.2)-.6),(L3[1],wt(231,6,3.3)-.3),(L3[2],99),(L3[3],99)],d,hold=1.2,cam=(Cam(0,-.03,0,1.08,cx=.5,cy=.50),Cam(0,0,.04,1.10,cx=.5,cy=.58)))
@shot(232)
def _(d): return strips.strip('three',[(L3[0],-9),(L3[1],-9),(L3[2],.35),(L3[3],1.45)],d,hold=1.5,cam=(Cam(0,0,0,1.16,cx=.5,cy=.62),Cam(0,0,.05,1.18,cx=.5,cy=.66)))
@shot(233)
def _(d): return Shot(233,d,cam=In(.14,(.5,.46),f=1.06),env='dark',lamps=[],fog=None,fogf=0,blinks=[],body=.4,hairk=.4,brow=lambda t:.03*ss(.4,.7,t),gaze=((0,0,.1),(.45,0,-.1)),teal=lambda t:1+.14*sin(t*4))
def photocorner(x,y): return x,y
@shot(234)
def _(d):
    s=Shot(234,d,fg='N',cam=In(.05,f=1.1),env='table',face=False,lamps=[],bgz=(.6,.62)); C=lambda x,y,f,z=0:Cam(0,0,z,f,cx=x,cy=y); a,b,c=wt(234,4,1.9)-.3,wt(234,5,4.1)-.2,wt(234,10,6.2)+.4; inphoto(s,[(.245,.17),(.715,.095),(.755,.725),(.278,.805)],develop(-.1,1.0)); campath(s,[(0,C(.50,.5,1.08)),(a,C(.50,.49,1.12)),(a+1.1,C(.51,.50,1.75)),(b,C(.505,.47,1.9)),(b+.9,C(.50,.27,2.6)),(c,C(.50,.27,2.7)),(d,C(.50,.55,1.5))])
    fl=lambda t:.8+.2*noise1(t*9)
    def f(o,t,c):
        k=ss(.6,1.2,t)*fl(t); X,Y=proj(c,.61,.607*W,.665*H); o=add_glow(o,X,Y,34*c.f,(120,200,255),.55*k); o=add_glow(o,X,Y,190*c.f,(70,140,230),.24*k); q=ss(b+.5,b+1.2,t)*(.75+.25*sin(t*3)); 
        if q>0:
            X,Y=proj(c,.61,.497*W,.262*H); r=30*c.f; m=np.zeros((H,W),np.uint8); cv2.ellipse(m,(int(X),int(Y)),(int(r),int(r)),0,118,196,255,max(2,int(3.2*c.f)),cv2.LINE_AA); m=cv2.GaussianBlur(m.astype(f32)/255,(0,0),1.6*c.f)[...,None]; o=o+(TEAL_-o)*m*.62*q; o=add_glow(o,X-r*.7,Y+r*.3,60*c.f,TEAL,.22*q)
        return o
    s.post.append(f); return s
TEAL_=f32([200,212,96])
@shot(235)
def _(d): return strips.strip('door',[('DO NOT OPEN IT.',.35)],d,hold=2.6,cam=(Cam(0,0,0,1.10,cx=.5,cy=.60),Cam(0,0,.12,1.16,cx=.5,cy=.64)))
@shot(236)
def _(d):
    t0=.35; dy=lambda t:150*min(1.,(max(0,t-t0)/.55))**1.7; s=Shot(236,d,fg='N',parts=[('ph',lambda p:M.poly(p,'ph',[(.541,.392),(.657,.632),(.553,.812),(.420,.575)],1.)),('fg',lambda p:M.sam(p,'fg',[(.42,.35),(.36,.15),(.47,.45),(.32,.06)],[(.20,.6),(.55,.7),(.7,.3)],(.20,.0,.535,.56)))],cam=(Cam(0,-.02,0,1.08,cx=.5,cy=.5),Cam(0,.02,.04,1.12,cx=.54,cy=.58)),env='room',lamps=[],fog=None,fogf=0,face=False,acts=lambda s:[('ph',Mv(lambda t:-60*seg(t,t0,t0+.55)+14*sin(t*6)*(1-ss(t0+.5,t0+.7,t)),dy,lambda t:-.55*ease(seg(t,t0,t0+.6))+.05*sin(t*7)*(1-ss(t0+.5,t0+.7,t)),(.54,.60))),('fg',P(.45,.42,170,Ez(.25,.8,16),Ez(.3,.9,-34))),('fg',P(.45,.45,90,Tr(3,9),Tr(3,8)))],post=lambda s:[puff(.52,.88,t0+.55,.07,(130,125,115),.25,.7)]); return s
def photospr(n,q,w=1200,h=1000):
    im=cv2.imread(f'/home/user/film/u/{n}.jpg'); r=cv2.warpPerspective(im,cv2.getPerspectiveTransform(f32([(x*W,y*H) for x,y in q]),f32([(0,0),(w,0),(w,h),(0,h)])),(w,h),flags=cv2.INTER_CUBIC); return r
@shot(237)
def _(d):
    t1=wt(237,9,4.6)-.15; sp=photospr(234,[(.2185,.122),(.744,.042),(.786,.872),(.2575,.957)],1050,880); a=6*pi/180; big=np.zeros((1080,1300,4),f32); A=cv2.getRotationMatrix2D((525,440),-4.,1.); A[:,2]+=[120,95]; big[...,:3]=cv2.warpAffine(sp.astype(f32),A,(1300,1080)); big[...,3]=cv2.warpAffine(np.full(sp.shape[:2],255,f32),A,(1300,1080)); 
    s=Shot(118,d,fg='N',cam=In(.05,f=1.1),env='table',face=False,lamps=[],bgz=(.60,.64),post=lambda s:[dap(.20,2.6,8,seed=4)]); C=lambda x,y,f,z=0:Cam(0,0,z,f,cx=x,cy=y); u=wt(237,5,2.3); campath(s,[(0,C(.50,.48,1.10)),(u-.3,C(.50,.47,1.2)),(u+.3,C(.36,.45,1.9)),(u+.95,C(.38,.45,1.9)),(u+1.4,C(.62,.44,1.9)),(t1-.35,C(.62,.44,1.95)),(t1+.35,C(.53,.5,1.10)),(d,C(.55,.5,1.16))])
    s.post.append(lambda o,t,c:add_glow(add_glow(o,*proj(c,.62,.385*W,.40*H),120*c.f,TEAL,.34*ss(u,u+.4,t)*(1-ss(t1-.2,t1+.2,t))),*proj(c,.62,.60*W,.39*H),130*c.f,TEAL,.34*ss(u+1.1,u+1.5,t)*(1-ss(t1-.2,t1+.2,t))))
    k=.86; put(s,'bg',big,lambda t:((.40+.62*(1-ease(seg(t,t1-.05,t1+.40)))**1.3)*W,.12*H,k,1. if t>t1-.1 else 0.)); return s
@shot(238)
def _(d):
    a=.75; return auto_seq([(a,lambda q:strips.strip('old',[('NOW FIND AARAV.',-9)],q,aged=True,env='dark',hold=1.5,cam=(Cam(0,0,0,1.14,cx=.5,cy=.62),Cam(0,0,.05,1.18,cx=.5,cy=.63)),post=lambda s:[flash(0,.35,(200,225,190),6)])),(0,lambda q:Shot(97,q,fg='N',cam=(Cam(0,0,0,1.10,cx=.40,cy=.5),Cam(0,0,.10,1.22,cx=.36,cy=.46)),env='table',face=False,lamps=[],post=lambda s:[flash(0,.35,(200,225,190),6),lambda o,t,c:add_glow(o,W*.0,H*.7,700,TEAL,.16)]))],d)
@shot(239)
def _(d): return Shot(239,d,cam=(Cam(0,0,0,1.10,cx=.5,cy=.46),Cam(0,0,-.08,1.12,cx=.5,cy=.46)),env='dark',lamps=[],fog=None,fogf=0,blinks=[1.6],teal=lambda t:1+.12*sin(t*3),head_=((.05,.14,.0,-.16,.02),(.20,.32,0,.30,0),(.38,.50,0,-.28,0),(.56,.70,0,.18,.03)),gaze=((0,0,.6),(.62,.2,.2)),brow=.03,post=lambda s:[lambda o,t,c:breathcloud(o,t,c,.5,.72,2.2,a=.25)])
@shot(240)
def _(d):
    a=wt(240,3,1.6)-.15; b=wt(240,10,6.1)-a-.1; w=shade(lambda t:f32([.80,.98,1.10]))
    return auto_seq([(a,lambda q:Shot(239,q,cam=In(.06,(.5,.44),f=1.35),env='dark',lamps=[],fog=None,fogf=0,blinks=[.5],teal=lambda t:1+.12*sin(t*3),gaze=((0,.3,.3),),body=.6)),(b,lambda q:Shot(45,q,fg='S',cam=In(.16,(.50,.36),f=1.16),env='shop',face=True,body=.5,blinks=[2.1],lamps=[(585,880,46,.5)],mouthk=None,post=lambda s:[w,lambda o,t,c:vigwarm(o)]),.45),(0,lambda q:Shot(239,q,cam=In(.16,(.5,.42),f=1.22),env='dark',lamps=[],fog=None,fogf=0,blinks=[],teal=lambda t:1+.12*sin(t*3),gaze=((0,-.2,.3),(.4,.1,-.1)),brow=.04),.35)],d)
_VW=None
def vigwarm(o):
    global _VW
    if _VW is None: X,Y=np.meshgrid(np.linspace(-1,1,W,dtype=f32),np.linspace(-1,1,H,dtype=f32)); _VW=(1-.62*ss(.45,1.25,np.sqrt(X*X+Y*Y)))[...,None]
    return o*_VW+f32([6,14,22])
@shot(241)
def _(d):
    a=wt(241,6,2.4)+.75
    def lit(q):
        s=Shot(224,q,fg=lambda p:M.sam(p,'fg',[(.52,.66),(.52,.48),(.47,.78),(.57,.78),(.52,.80)],[(.40,.7),(.65,.7),(.52,.92)],(.42,.40,.64,.90)),cam=(Cam(0,0,0,1.16,cx=.40,cy=.52),Cam(0,0,.04,1.20,cx=.38,cy=.50)),env='room',face=False,fog=None,fogf=0,acts=lambda s:[('bg',Cu(.25,.43,.05,.52,22,1.4)),('bg',Cu(.60,.76,.05,.52,22,1.4)),('fg',breath(620,2,4.))]); fl=lambda t:1. if t<1.1 else (.45+.55*(noise1(t*31)>-.1)); s.post.append(shade(lambda t:.72+.28*fl(t))); 
        if s.lamps: lampoff(s,[a-.05 for _ in s.lamps],glob=(1.,.22))
        return s
    return auto_seq([(a+.25,lit),(0,lambda q:Shot(241,q,fg='N',cam=In(.05,(.40,.50),f=1.08),env='black',face=False,lamps=[],post=lambda s:[shade(lambda t:.35+.65*ss(0,1.,t))]))],d)
@shot(242)
def _(d):
    a=wt(242,8,3.4)-.15; b=wt(242,17,7.6)-a-.15; night=shade(lambda t:f32([.92,.78,.60])*.62)
    def one(q): return backslot(q,undeveloped(1000,1250,.22),.15,lambda t:.20*ease(seg(t,.2,.8))+.42*ease(seg(t,.95,2.6)),glow=.26)
    def two(q): return Shot(49,q,cam=(Cam(0,.03,0,1.10,cx=.46,cy=.52),Cam(0,-.01,.12,1.16,cx=.42,cy=.38)),env='black',lamps=[],teal=lambda t:.35+.9*ss(.6,1.6,t),blinks=[2.6],gaze=((0,-.3,.5),(.45,-.4,.1)),acts=lambda s:[('fg',P(.40,.30,210,Tr(2.,7),lambda t:150*(1-back(seg(t,.9,1.9),1.1))+Tr(2.,8)(t),250))],post=lambda s:[night,lambda o,t,c:add_glow(o,*proj(c,1.,.35*W,.32*H),420*c.f,TEAL,.12+.16*ss(.6,1.6,t))])
    def three(q):
        s=Shot(64,q,cam=(Cam(.05,0,0,1.12,cx=.56,cy=.44),Cam(-.06,0,.16,1.22,cx=.34,cy=.40)),env='black',face=False,lamps=[],acts=lambda s:[('fg',P(.47,.42,240,lambda t:60*(1-ease(seg(t,.2,1.5))),Tr(2,7))),('fg',Hd(.60,.22,.08,.16,Ez(.2,1.4,-.03),Ez(.2,1.4,-.14))),('fg',breath(700,6,2.2)),('bg',Cu(.04,.12,.05,.60,14))],post=lambda s:[night,lambda o,t,c:add_glow(o,*proj(c,1.,.44*W,.34*H),380*c.f,TEAL,.22+.05*sin(t*5)),flash(q-.75,.75,(215,215,130),3.5)]); return s
    return auto_seq([(a,one),(b,two),(0,three)],d)
@shot(243)
def _(d):
    s=Shot(243,d,fg='N',cam=In(.05,f=1.06),env='black',face=False,lamps=[],acts=lambda s:[('bg',Mv(Tr(2.8,1.2),lambda t:70*(1-back(seg(t,0,.7),1.1))+Tr(2.8,1.)(t),lambda t:.006*sin(t*1.7),(.5,1.)))],post=lambda s:[lambda o,t,c:add_glow(o,W*.5,H*1.05,700,TEAL,.10+.04*noise1(t*4))]); return s
CUT[243]=lambda d:[(wt(243,4,2.5)-.15,(Cam(0,0,0,1.5,cx=.48,cy=.40),Cam(0,0,.20,1.9,cx=.48,cy=.40)))]
@shot(244)
def _(d): return strips.strip('p1',[('HE IS WATCHING YOU.',.25)],d,dark=True,env='dark',hold=1.6,cam=(Cam(0,0,0,1.10,cx=.5,cy=.40),Cam(0,0,.10,1.16,cx=.5,cy=.40)),g=11)
@shot(245)
def _(d): return Shot(245,d,cam=(Cam(-.02,0,0,1.08,cx=.52,cy=.46),Cam(.02,0,.06,1.10,cx=.48,cy=.44)),env='dark',lamps=[],fog=None,fogf=0,blinks=[],body=1.4,gaze=((0,.2,.5),(.30,.1,.1),(.62,-.7,0)),brow=lambda t:.04*ss(1.6,2.,t),blur=(6,2,0,0),bgz=(.35,.6),acts=lambda s:[('bg',Cu(.10,.42,.0,1.,46,1.3)),('fg',breath(860,9,1.1))],post=lambda s:[lambda o,t,c:breathcloud(o,t,c,.55,.66,.5,a=.3,dx=-.18),lambda o,t,c:breathcloud(o,t,c,.55,.66,1.7,a=.3,dx=-.18)])
@shot(246)
def _(d): return Shot(246,d,cam=(Cam(0,0,0,1.10,cx=.55,cy=.48),Cam(0,0,.18,1.30,cx=.53,cy=.36)),env='dark',lamps=[],fog=None,fogf=0,blinks=[],gaze=((0,.4,.8),(.30,-.1,.4),(.55,-.6,-.1)),head_=((0,.01,0,.10,.10),(.38,.85,0,-.16,-.12)),teal=lambda t:1+.12*sin(t*3),post=lambda s:[shade(lambda t:1.18)])
@shot(248)
def _(d): return Shot(248,d,fg='N',cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.14,1.20,cx=.48,cy=.48)),env='dark',face=False,lamps=[],fog=None,fogf=0,acts=lambda s:[('bg',Cu(.62,.90,.03,.92,34,1.2))],post=lambda s:[beam(.42,.20,.22,1.0,.10,.30,(200,175,130),.09),fall(.2,.8,.1,-3,26,22,1.6,5,(215,205,180),.5,9.)])
@shot(249)
def _(d): return Shot(249,d,fg='N',cam=(Cam(-.02,0,0,1.10,cx=.56,cy=.5),Cam(.03,0,.08,1.14,cx=.64,cy=.5)),env='dark',face=False,lamps=[],fog=None,fogf=0,acts=lambda s:[('bg',Cu(.42,.98,.0,1.0,86,1.0)),('bg',Cu(.10,.22,.0,1.,12))],post=lambda s:[shade(lambda t:1-.45*ss(1.5,2.2,t)),beam(1.0,.15,.35,1.0,.05,.22,(200,175,130),.08)])
@shot(250)
def _(d): return Shot(250,d,fg='N',cam=(Cam(0,0,0,1.55,cx=.48,cy=.50),Cam(0,0,.14,1.85,cx=.50,cy=.46)),env='dark',face=False,lamps=[],fog=None,fogf=0,acts=lambda s:[('bg',Cu(.15,.47,.05,.80,30,1.4))],post=lambda s:[shade(lambda t:f32([1.,.86,.74])*(.42+.58*ss(.0,.7,t)))])
@shot(251)
def _(d):
    def f(t):
        o=np.zeros((H,W,3),f32); k=(1-ss(1.3,2.35,t))*(1+.10*sin(t*6))*ss(0,.12,t)*(1 if t<1.3 else 1)
        if k>.003: r=1-.35*ss(1.3,2.3,t); o=add_glow(o,960,540,16*r,(235,240,190),1.*k); o=add_glow(o,960,540,60*r,TEAL,.85*k); o=add_glow(o,960,540,210*r,TEAL,.22*k)
        return o
    return Card(f)
@shot(252)
def _(d):
    tx=textmask('VINAY ANIME STUDIO',76,500,16); X=np.arange(W,dtype=f32); ln=np.zeros((H,W),f32); ln[618:621]=1; ln=cv2.GaussianBlur(ln,(0,0),.7)*(1-ss(.35,1.,np.abs(X-960)/640))[None]; g=cv2.GaussianBlur(ln,(0,0),14)*9
    def f(t):
        k=ss(.35,1.25,t)*(1-ss(d-.7,d-.1,t)); b=(.62+.38*sin(t*2.1-.6))*ss(.1,.9,t)*(1-ss(d-.7,d-.1,t)); return BG+(INKW-BG)*(tx*k)[...,None]+TL_*(ln*b)[...,None]+TL_*(np.clip(g,0,1)*b*.5)[...,None]
    return Card(f)
W3=[(.268,.300),(.505,.395),(.690,.425)]
def stonelight(s,ks,rr=(150,150,95),base=.55):
    """nishaanon ki roshni kam-zyada: ks[i](t) 0..1.4; 1 = jaisa bana hai"""
    T=s.L['bg'].tex; q=T[...,:3].astype(f32); g=np.clip((np.minimum(q[...,0],q[...,1])-q[...,2]-26)/70,0,1); X,Y=np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32)); ms=[]
    for (x,y),r in zip(s.marks,rr): w=1-ss(.65,1.1,np.sqrt((X-x*W)**2+(Y-y*H)**2)/r); ms.append(cv2.GaussianBlur((g*w).astype(f32),(0,0),1.2)[...,None])
    dark=q.mean(2,keepdims=True)*.34+f32([14,13,7]); u=f32([200,212,96])
    def pt(tx,t):
        o=tx[...,:3].astype(f32)
        for m,k in zip(ms,ks):
            v=k(t)
            if v<1: o=o+(dark-o)*m*(1-v)
            elif v>1: o=o+(u*1.12-o)*m*min(1,(v-1)*1.4)
        tx[...,:3]=np.clip(o,0,255).astype(np.uint8)
    paint_(s,'bg',pt)
    def gl(o,t,c):
        for (x,y),r,k in zip(s.marks,rr,ks):
            v=k(t)
            if v>.02: o=add_glow(o,*proj(c,s.zat(x*W,y*H),x*W,y*H),r*1.9*c.f,TEAL,.20*v)
        return o
    s.post.append(gl); return s
@shot(253)
def _(d):
    s=Shot(253,d,fg='N',cam=(Cam(0,.10,0,1.30,cx=.5,cy=.80),Cam(0,-.04,.0,1.08,cx=.5,cy=.44)),env='dark',face=False,lamps=[],fog=(.70,(58,54,30)),fogf=.34,eas=lambda u:ease(min(1,u*1.12)),post=lambda s:[fall(0,1,.0,-3,34,26,1.8,5,(150,160,140),.5,9.)]); s.marks=W3; a=wt(253,11,6.1); stonelight(s,[lambda t:.10+.75*ss(a,a+.8,t),lambda t:.05+.6*ss(a+.25,a+1.,t),lambda t:.12+1.0*ss(a+.5,a+1.2,t)]); s.post.append(shade(lambda t:.55+.45*ss(0,3.5,t))); return s
@shot(254)
def _(d):
    s=Shot(254,d,fg='N',cam=(Cam(-.02,0,0,1.10,cx=.42,cy=.5),Cam(.02,0,.05,1.12,cx=.56,cy=.5)),env='dark',face=False,lamps=[],fog=None,fogf=0,post=lambda s:[fall(0,1,.0,-3,24,24,1.8,5,(150,160,140),.5,9.)]); s.marks=[(.284,.485),(.734,.485)]; br=lambda ph:(lambda t:.50+.48*sin(t*2.1+ph)); return stonelight(s,[br(-.6),br(-1.4)],(330,330))
@shot(255)
def _(d): return Shot(255,d,fg='N',cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.20,1.24,cx=.48,cy=.46)),env='dark',face=False,lamps=[],fog=None,fogf=0,hh=.004,post=lambda s:[lambda o,t,c:add_glow(o,*proj(c,.6,.48*W,.45*H),520,TEAL,.20+.16*sin(t*5)*sin(t*2.3)),darkfog(.42,.50,.10,.20,.55,(12,12,6),14),fall(.2,.8,.3,.0,46,120,2.6,5,(130,140,125),.8,2.8)])
def hand257(p): return M.sam(p,'fg',[(.60,.70),(.52,.55),(.60,.42),(.50,.28),(.43,.30),(.39,.62),(.66,.90),(.62,.40)],[(.30,.5),(.45,.62),(.80,.5),(.25,.8)],(.355,.15,.80,1.))
@shot(256)
def _(d):
    p=Pic(257); m=cv2.GaussianBlur(hand257(p),(0,0),1.); im=p.im.astype(f32); g=im.mean(2,keepdims=True); im=(im*.35+g*.65)*f32([1.05,.98,.86]); pm=np.dstack([im*m[...,None],m]); Y,X=np.meshgrid(np.arange(H,dtype=f32)/H,np.arange(W,dtype=f32)/W,indexing='ij'); lt=(1-ss(.30,.98,Y+.35*(X-.5)))[...,None]; BG_=f32([13,12,9]); N_=cv2.GaussianBlur(cv2.resize(FOG,(W,H)),(0,0),9)[...,None]
    def f(t):
        k=1-(1-seg(t,.2,2.2))**2.2; s_=.80+.18*k; dx,dy=(1-k)*300+3*noise1(t*2),(1-k)*520+4*noise1(t*1.7); A=f32([[s_,0,.55*W*(1-s_)+dx],[0,s_,.45*H*(1-s_)+dy]]); q=cv2.warpAffine(pm,A,(W,H),flags=cv2.INTER_LINEAR); l=(.10+.85*lt)*(.25+.75*k); o=BG_*(.6+.9*N_)*lt*1.5; o=o*(1-q[...,3:])+q[...,:3]*l*1.15; return add_glow(o,W*.42,H*.10,760,TEAL,.10*k)
    return Card(f)
@shot(257)
def _(d):
    t0=wt(257,8,3.6)+.55; s=Shot(257,d,fg=hand257,cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.12,1.22,cx=.50,cy=.48)),env='dark',face=False,lamps=[],fog=None,fogf=0,teal=lambda t:.25+1.25*ss(t0,t0+.8,t)+.12*sin(t*4),acts=lambda s:[('fg',Mv(lambda t:230*(1-ease(seg(t,.1,t0))),lambda t:190*(1-ease(seg(t,.1,t0)))+2*noise1(t*2),None,(.7,1.),lambda t:1.10-.10*ease(seg(t,.1,t0)))),('fg',P(.47,.30,120,Tr(2.5,2),Tr(2.5,2.2)))],post=lambda s:[fall(.30,.62,.35,t0,46,90,2.4,5,(135,150,150),.85,3.),fall(.1,.9,.0,-3,24,24,1.6,6,(150,160,140),.4,9.),lambda o,t,c:add_glow(o,*proj(c,.6,.43*W,.52*H),420,TEAL,.05+.32*ss(t0,t0+.8,t)*(.9+.1*sin(t*5)))]); return s
@shot(258)
def _(d):
    s=Shot(253,d,fg='N',cam=(Cam(0,-.05,.40,1.55,cx=.55,cy=.42),Cam(0,.02,.0,1.06,cx=.5,cy=.55)),env='dark',face=False,lamps=[],fog=(.70,(72,66,34)),fogf=.30,eas=lambda u:1-(1-u)**2.2,post=lambda s:[fall(0,1,.0,-3,40,30,2.,5,(170,180,150),.55,9.)]); s.marks=W3; a=wt(258,10,5.); b=wt(258,14,7.3)
    k=lambda i:(lambda t:.8+.25*sin(t*2+i)+.75*ss(a-.6,a+.8,t)); stonelight(s,[k(0),k(1),k(2)])
    S_=np.zeros((420,260),np.uint8); cv2.ellipse(S_,(130,62),(30,37),0,0,360,255,-1,cv2.LINE_AA); cv2.fillPoly(S_,[np.int32([(118,92),(142,92),(150,108),(186,124),(196,170),(200,290),(188,400),(72,400),(60,290),(64,170),(74,124),(110,108)])],255,cv2.LINE_AA); cv2.fillPoly(S_,[np.int32([(68,150),(52,120),(40,60),(48,56),(64,112),(84,140)])],255,cv2.LINE_AA); S_=cv2.GaussianBlur(S_.astype(f32),(0,0),2.2); sp=np.dstack([np.zeros((420,260,3),f32)+f32([12,11,8]),S_]); kk=.50; sp=cv2.resize(sp,None,fx=kk,fy=kk,interpolation=cv2.INTER_AREA)
    s.post.insert(0,lambda o,t,c:add_glow(o,*proj(c,.5,.47*W,.86*H),330*c.f,(120,118,60),.34)); put(s,'bg',sp,lambda t:(.47*W-65,.965*H-205,1.,.96)); s.post.append(lambda o,t,c:o+(f32([232,236,170])-o)*(.0+.38*ss(b+.35,d,t))); return s
@shot(259)
def _(d):
    return titlecard(d,t_text=1.0,lines=(('THE CAMERA THAT',66,560,8),('PHOTOGRAPHED TOMORROW',88,650,8),('TO BE CONTINUED...',46,800,12),('VINAY ANIME STUDIO',40,930,14)),cy=420,fadeout=1.1)
