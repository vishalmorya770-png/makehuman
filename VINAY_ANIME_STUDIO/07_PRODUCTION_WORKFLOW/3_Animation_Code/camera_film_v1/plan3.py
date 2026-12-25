"""shots 123-191 ki harkat"""
from plan2 import *
import auto
R={}; CUT={}; XF={}
def shot(g):
    def d(f): R[g]=f; return f
    return d
FS=dict(env='fogday'); ST=dict(env='station')
def mo(g): return lambda t:auto.MOUTH.get(g,lambda t:0.)(t)
@shot(123)
def _(d): return Shot(123,d,cam=(Cam(0,0,.08,1.10,cx=.5,cy=.5),Cam(0,0,.0,1.12,cx=.5,cy=.5)),env='fogday',acts=lambda s:[('fg',Mv(Z0,Z0,None,(.5,.62),lambda t:.93+.16*t/d)),('fg',stroll(2.0,9,.010,piv=(.5,.92))),('fg',legs(.5,.62,.94,.055,2.0,.022))],post=lambda s:[steam(.84,.70,.03,.22,.35),steam(.77,.72,.02,.16,.25),lambda o,t,c:add_glow(o,*proj(c,1.,.557*W,.59*H),46*c.f,TEAL,.26+.08*sin(t*4)),leaf(3,.6,3.,.7,.95,10,(60,90,120)),leaf(9,2.,3.,.6,.9,8,(60,90,120))])
def rust(p):
    x=p.im.astype(f32); X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H); m=ss(.44,.50,X)*(1-ss(.68,.74,X))*ss(.68,.73,Y); g=x.mean(2); sat=x.max(2)-x.min(2); m=m*(1-ss(28,48,sat)); n=cv2.resize(FOG2,(W,H))*.6+cv2.resize(FOG,(W*2,H*2))[:H,:W]*.4; k=(m*ss(.38,.62,n)*.85)[...,None]; r=(g[...,None]*.55+22)*f32([.55,.95,1.75]); return np.clip(x*(1-k)+r*k,0,255).astype(np.uint8)
@shot(124)
def _(d): return Shot(124,d,src=1124,fg='N',imfn=rust,cam=(Cam(0,-.04,0,1.12,cx=.5,cy=.42),Cam(0,.02,.04,1.14,cx=.5,cy=.52)),env='fogday',fog=None,fogf=0,dust=50,face=False,post=lambda s:[dap(.26,3.,8,seed=4),fall(.45,.75,.70,.2,46,70,2.4,6,(60,95,165),.8,7.),fall(.1,.9,-.05,-2,30,40,1.6,7,(190,205,215),.4,9.)])
CUT[124]=lambda d:[(wt(124,4,1.6)-.08,(Cam(0,0,0,1.75,cx=.56,cy=.74),Cam(0,0,.06,1.8,cx=.57,cy=.76))),(wt(124,10,4.2)-.1,(Cam(0,0,0,2.6,cx=.585,cy=.80),Cam(0,0,.14,2.8,cx=.585,cy=.81)))]
@shot(125)
def _(d):
    kn=lambda t:bump(t,.15,.07)+bump(t,.55,.07)+bump(t,.95,.07); return Shot(125,d,cam=Do(.02,0,1.10,.05,(.52,.45)),env='fogday',fog=None,fogf=0,acts=lambda s:[('fg',P(.45,.42,170,lambda t:26-48*kn(t),lambda t:-6*kn(t)))],gaze=((0,-.3,0),(.75,-.7,.2)),post=lambda s:[puff(.42,.40,.2,.10,(170,185,200),.45,.9),puff(.42,.42,1.0,.10,(170,185,200),.45,.9),fall(.36,.48,.42,.2,30,120,2.2,5,(150,175,195),.7,2.)])
@shot(126)
def _(d): return Shot(126,d,fg='S',cam=In(.10,(.60,.42),f=1.10),env='fogday',fog=None,fogf=0,dust=50,gaze=((0,-.2,.2),(.6,.4,.2)),acts=lambda s:[('fg',P(.515,.36,110,lambda t:20*sin(t*7),lambda t:12*cos(t*7)))])
@shot(127)
def _(d): return Shot(127,d,fg='N',cam=Pan((.44,.50),(.60,.54),1.28,.05),env='fogday',fog=None,fogf=0,dust=80,face=False,lamps=[],post=lambda s:[beam(.95,.05,.35,.95,.05,.16,(175,190,200),.12)])
@shot(128)
def _(d):
    a=max(1.3,wt(128,4,1.7)-.05); b=max(1.2,wt(128,7,3.2)-a); k=dict(env='fogday',fog=None,fogf=0,dust=80,face=False,lamps=[])
    return auto_seq([(a,lambda q:Shot(128,q,fg='N',cam=(Cam(0,0,0,2.05,cx=.50,cy=.34),Cam(0,0,.05,2.1,cx=.50,cy=.36)),acts=lambda s:[('bg',Pend(.500,.30,.22,.05,.7,.012))],**k)),(b,lambda q:Shot(127,q,fg='N',cam=Pan((.30,.60),(.40,.62),1.85,.03),post=lambda s:[beam(.95,.05,.35,.95,.05,.16,(175,190,200),.12)],**k)),(0,lambda q:Shot(128,q,fg='N',cam=Pan((.40,.62),(.58,.60),1.30,.05),post=lambda s:[beam(.0,.0,.8,.9,.05,.18,(175,190,200),.12)],**k))],d)
@shot(129)
def _(d): return Shot(129,d,fg='N',parts=[('ch',lambda p:M.sam(p,'ch',[(.26,.55),(.26,.27),(.17,.50),(.30,.45)],[(.24,.80),(.45,.6),(.08,.3)],(.08,.13,.37,.80))),('fg',lambda p:fgmask_(p,'S'))],cam=Do(.05,0,1.08,.06,(.5,.45)),env='fogday',fog=None,fogf=.08,say=None,body=1.5,acts=lambda s:[('fg',Mv(Z0,lambda t:5*sin(t*6.4)*(1-.5*t/d))),('fg',P(.55,.62,110,Os(5,.7),Os(5,.9))),('ch',P(.27,.28,110,Ez(.6,1.1,8),Z0)),('ch',breath(560,4,3.4))],post=lambda s:[steam(.455,.60,.035,.36,.45,drift=.05),steam(.30,.58,.02,.18,.22)])
@shot(130)
def _(d): return Shot(130,d,cam=(Cam(0,0,0,1.10,cx=.45,cy=.42),Cam(.02,0,.05,1.12,cx=.50,cy=.42)),whip=('in',1),env='fogday',fog=None,fogf=0,say=0,head_=((.0,.01,0,.0,0),(.35,.5,.0,.10,0),(.62,.8,0,-.12,.03)),gaze=((.35,.5,0),(.6,0,0)),acts=lambda s:[('fg',P(.72,.62,130,lambda t:-60*(1-back(seg(t,.1,.55),1.3))+8*bump(t,wt(130,7,2.),.15),lambda t:40*(1-back(seg(t,.1,.55),1.3))))],body=1.4)
@shot(131)
def _(d): return Shot(131,d,cam=In(.08,(.60,.38),f=1.06),env='fogday',fog=None,fogf=0,dust=20,say=0,talk_amp=.7,lamps=[],head_=((.1,.35,.03,.0,-.03),),acts=lambda s:[('fg',P(.51,.21,95,lambda t:7*sin(t*15),lambda t:5*cos(t*15)))],post=lambda s:[steam(.105,.93,.05,.5,.5)])
@shot(132)
def _(d): return Shot(132,d,cam=In(.10,(.46,.42),f=1.08),env='fogday',fog=None,fogf=0,say=0,body=1.5,head_=((.2,.4,.03,.02,.03),(.6,.8,-.03,-.02,-.02)),acts=lambda s:[('fg',P(.46,.82,150,lambda t:14*sin(t*3.4),lambda t:10*cos(t*2.7))),('fg',P(.66,.78,110,lambda t:-14*sin(t*3.4),lambda t:10*cos(t*2.7)))])
@shot(133)
def _(d): return Shot(133,d,fg='N',cam=(Cam(0,.02,0,1.08,cx=.5,cy=.55),Cam(0,-.01,.05,1.08,cx=.5,cy=.5)),env='fogday',fog=None,fogf=0,dust=16,face=False,lamps=[],acts=lambda s:[('bg',P(.47,.52,330,Z0,lambda t:-26*(1-ease(seg(t,0,.45)))))],post=lambda s:[steam(.70,.50,.035,.42,.5)])
@shot(134)
def _(d): return Shot(134,d,src=1134,fg='S',cam=In(.12,(.50,.40),f=1.06),env='fogday',fog=None,fogf=0,dust=16,say=0,talk_amp=.75,head_=((.15,.3,0,.08,0),(.5,.7,.03,-.05,.04)),gaze=((.12,.5,0),(.5,-.3,.2)),lamps=[],post=lambda s:[steam(.80,.84,.05,.6,.5,drift=.05)])
@shot(135)
def _(d): return Shot(135,d,fg=lambda p:np.maximum(fgmask_(p,'P'),M.sam(p,'hd',[(.21,.56),(.23,.70),(.205,.40),(.155,.54),(.18,.42),(.24,.45)],[(.10,.6),(.35,.5),(.20,.25)],(.12,.30,.335,1.))),cam=In(.12,(.50,.42),f=1.06),env='fogday',fog=None,fogf=0,gaze=((0,.3,0),(.25,-.6,.1)),head_=((0,.01,0,.10,0),(.12,.4,0,-.12,0)),blinks=[.5],acts=lambda s:[('fg',P(.27,.72,190,lambda t:36*(1-ease(seg(t,.3,1.))),lambda t:44*(1-ease(seg(t,.3,1.)))))],post=lambda s:[puff(.27,.62,1.0,.08,(190,200,205),.30,.9)])
@shot(136)
def _(d): return Shot(136,d,fg='N',cam=(Cam(0,0,0,1.36,cx=.5,cy=.70),Cam(0,0,.04,1.30,cx=.5,cy=.42)),env='room',dust=90,face=False,lamps=[],post=lambda s:[beam(-.05,.25,.75,.75,.06,.20,(185,205,215),.13),fall(.15,.85,.0,-1,40,40,1.7,8,(190,205,215),.5,9.)])
@shot(137)
def _(d): return Shot(137,d,src=136,fg='N',cam=(Cam(0,0,0,1.55,cx=.505,cy=.50),Cam(0,0,.18,1.75,cx=.505,cy=.52)),env='room',dust=70,face=False,lamps=[],post=lambda s:[beam(-.05,.25,.75,.75,.06,.20,(185,205,215),.13),lambda o,t,c:add_glow(o,*proj(c,.5,.505*W,.53*H),300,(205,220,230),.12*ss(wt(137,6,2.4),wt(137,6,2.4)+.6,t))])
@shot(138)
def _(d):
    def a(q):
        s=Shot(136,q,fg='N',cam=(Cam(0,0,0,1.92,cx=.505,cy=.52),Cam(0,0,.04,1.95,cx=.505,cy=.52)),env='room',dust=50,face=False,lamps=[]); p=Pic(32); X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H); m=M.clean((ss(.41,.49,p.d)*(X>.19)*(X<.722)*(Y>.05)).astype(f32)); sp=np.dstack([cv2.GaussianBlur(p.im,(0,0),1.2).astype(f32),m*255])[int(.085*H):int(.95*H),int(.20*W):int(.722*W)]; k=(.283*W)/sp.shape[1]; sp=cv2.resize(sp,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); hh_=sp.shape[0]
        put(s,'bg',sp,lambda t:(.365*W,.706*H-hh_,1.,.92*ease(seg(t,.35,1.05)))); s.post.append(lambda o,t,c:add_glow(o,*proj(c,.5,.505*W,.53*H),330,TEAL,.22*bump(t,.7,.4))); return s
    return auto_seq([(1.55,a),(0,lambda q:Shot(138,q,cam=In(.10,(.58,.34),f=1.08),env='room',brow=.05,gaze=((0,-.6,.1),),blinks=[],acts=lambda s:[('fg',P(.53,.45,170,Tr(3.4,8),Tr(3.4,9)))],post=lambda s:[]))],d)
@shot(139)
def _(d):
    a=wt(139,5,2.4)-.1
    return auto_seq([(a,lambda q:Shot(123,q,cam=(Cam(0,0,.0,1.45,cx=.5,cy=.55),Cam(0,0,.06,1.60,cx=.5,cy=.48)),env='fogday',hh=.0075,hairk=2.4,brow=.03,acts=lambda s:[('fg',Mv(Z0,Z0,None,(.5,.62),lambda t:.92+.34*t/q)),('fg',stroll(2.9,20,.022,piv=(.5,.92))),('fg',legs(.5,.62,.94,.11,2.9,.022)),('fg',P(.56,.60,40,Os(9,2.9),Os(9,2.9,1)))],post=lambda s:[lines_(.5,.45,-1,99,20,3,.20,.75),lambda o,t,c:add_glow(o,*proj(c,1.,.557*W,.59*H),60*c.f,TEAL,.35+.10*sin(t*6))])),(0,lambda q:Shot(140,q,cam=(Cam(0,0,0,1.75,cx=.66,cy=.66),Cam(0,0,.05,1.80,cx=.67,cy=.66)),env='room',face=False,lamps=[],teal=None,post=lambda s:[puff(.70,.79,.02,.12,(150,165,180),.35,.9),glint(.655,.71,.6,16)]))],d)
@shot(140)
def _(d): return Shot(140,d,cam=Out(.10,(.45,.45),f=1.10),env='room',lamps=[],gaze=((0,.5,.2),),blinks=[1.6],brow=.03,acts=lambda s:[('fg',Mv(lambda t:70*(1-ease(seg(t,.2,1.3))),lambda t:-8*abs(sin(pi*1.8*t))*(1-ss(1.,1.4,t))))],body=1.6)
@shot(141)
def _(d):
    t0=wt(141,4,1.6); return _141(d,t0)
def _141(d,t0):
    ln=lambda t:1-ease(seg(t,t0+.35,t0+1.35)); s=Shot(141,d,fg='P',parts=[('ph',lambda p:M.poly(p,'ph',[(.232,.842),(.300,.815),(.372,.878),(.302,.922)],1.))],cam=(Cam(0,0,0,1.08,cx=.42,cy=.52),Cam(0,0,.08,1.12,cx=.40,cy=.56)),env='room',teal=lambda t:.05+1.7*exp(-max(0,t-t0)*1.1)*(t>t0-.05)+.35*(t>t0),acts=lambda s:[('ph',Mv(lambda t:-62*ln(t),lambda t:-66*ln(t),None,(.23,.84),lambda t:1-.30*ln(t))),('fg',Mv(lambda t:26*ease(seg(t,t0+.05,t0+.5)),lambda t:-12*bump(t,t0+.02,.10))),('fg',P(.58,.36,60,Tr(3,8),Tr(3,7)))],brow=lambda t:.05*ss(t0,t0+.15,t),post=lambda s:[flash(t0,.5,(235,232,170),7)],gaze=((0,-.6,.4),)); layfade(s,'ph',lambda t:ss(t0+.33,t0+.5,t)); return s
CUT[141]=lambda d:[(wt(141,4,1.6)-.25,(Cam(0,0,0,1.75,cx=.27,cy=.72),Cam(0,0,.05,1.8,cx=.28,cy=.74)))]
@shot(142)
def _(d):
    a=wt(142,9,2.7)-.15
    def one(q): s=Shot(142,q,fg='S',cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.14,1.26,cx=.51,cy=.42)),env='table',face=False,lamps=[],fgz=(.66,.70),acts=lambda s:[('fg',Mv(Tr(2.5,1.2),lambda t:60*(1-back(seg(t,0,.5),1.2))+Tr(2.5,1.)(t)))]); inphoto(s,[(.290,.150),(.700,.075),(.742,.692),(.327,.765)],develop(.0,1.1),'fg'); return s
    return auto_seq([(a,one),(0,lambda q:strips.strip('stn',[('COME ALONE.',max(.3,q-.8-2.75)),('HE IS NOT THE DANGER.',99),('DO NOT TRUST THE PHOTOGRAPH.',99)],q,hold=1.,cam=(Cam(0,-.04,0,1.08,cx=.5,cy=.48),Cam(0,0,.05,1.08,cx=.5,cy=.58))))],d)
@shot(143)
def _(d): return strips.strip('stn',[('COME ALONE.',-9),('HE IS NOT THE DANGER.',.9),('DO NOT TRUST THE PHOTOGRAPH.',99)],d,hold=1.,cam=(Cam(-.015,0,0,1.10,cx=.48,cy=.60),Cam(.015,0,.04,1.10,cx=.52,cy=.60)))
@shot(145)
def _(d): return Shot(145,d,cam=Out(.12,(.62,.42),f=1.06),env='room',blinks=[],hairk=.6,head_=((.05,.5,.04,0,-.05),),acts=lambda s:[('fg',lambda X,Y,t:(0*X,-(16*(1-ease(seg(t,.3,1.4))))*0-(np.exp(-(((X-.65*W)/260)**2+((Y-.55*H)/220)**2))*(18*ease(seg(t,.3,1.3)))))),('bg',Cu(.14,.22,.0,.52,10))],post=lambda s:[puff(.565,.36,.55,.06,(225,228,230),.35,1.2)])
@shot(146)
def _(d): return strips.strip('stn',[('COME ALONE.',-9),('HE IS NOT THE DANGER.',-9),('DO NOT TRUST THE PHOTOGRAPH.',1.35)],d,hold=1.3,cam=(Cam(0,-.02,0,1.06,cx=.5,cy=.52),Cam(0,0,.02,1.08,cx=.5,cy=.56)))
CUT[146]=lambda d:[(1.2,(Cam(0,0,0,1.10,cx=.5,cy=.62),Cam(0,0,.02,1.11,cx=.5,cy=.63)))]
@shot(147)
def _(d): return Shot(147,d,cam=In(.22,(.52,.36),f=1.10),env='room',gaze=((0,-.4,.6),(.25,-.4,.2),(.42,-.4,.6),(.62,-.2,.0)),brow=lambda t:.06*ss(.6*d,.8*d,t),blinks=[],head_=((.6,.8,0,.0,-.06),),acts=lambda s:[('fg',P(.40,.70,130,Tr(3,7),Tr(3,8)))])
@shot(148)
def _(d): 
    v=lambda t:9*sin(t*1.9); s=Shot(148,d,cam=St(1.08,(.5,.5),.05),env='fogday',fog=None,fogf=0,lamps=[],gaze=((0,-.7,.1),(.32,.7,.1),(.64,-.7,.1),(.86,0,0)),head_=((0,.08,-.02,-.08,0),(.30,.42,.04,.16,0),(.62,.74,-.04,-.16,0),(.84,.95,.02,.08,0)),acts=lambda s:[('bg',Mv(lambda t:-14*(t-2),Z0,None,(.5,.5),lambda t:1.08))])
    # photoein sakht rehti hain, sirf haath ke saath upar-neeche
    q=[(.095,.375),(.297,.288),(.353,.725),(.215,.79),(.215,1.02),(.07,1.02),(.07,.70)]; ms=[]
    for pt in(q,[(1-x,y) for x,y in q]): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([(x*W,y*H) for x,y in pt])],1); ms.append((1-ss(6,60,cv2.distanceTransform(1-m,2,5))).astype(f32))
    at=lambda m,x,y:cv2.remap(m,x.astype(f32),y.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); L=s.L['fg']; old=list(L.df.f)
    def wr(f): 
        def g(x,y,t): a,b=f(x,y,t); k=1-np.maximum(at(ms[0],x,y),at(ms[1],x,y)); return a*k,b*k
        return g
    L.df.f=[wr(f) for f in old]; L.df.add(lambda x,y,t:(0*x,-v(t)*at(ms[0],x,y)+v(t)*at(ms[1],x,y))); return s
CUT[148]=lambda d:[(1.7,(Cam(0,0,0,1.75,cx=.24,cy=.50),Cam(0,0,.05,1.8,cx=.235,cy=.48))),(3.1,(Cam(0,0,0,1.75,cx=.77,cy=.50),Cam(0,0,.05,1.8,cx=.775,cy=.48)))]
@shot(149)
def _(d):
    s=Shot(149,d,fg='P',cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.12,1.16,cx=.42,cy=.49)),env='dark',fog=None,fogf=0,face=False,lamps=[],teal=lambda t:1+.22*sin(t*2.6),acts=lambda s:[('fg',breath(800,5,2.4)),('fg',P(.36,.17,300,Z0,Tr(5,1.4))),('bg',P(.955,.72,170,lambda t:-46*ease(seg(t,2.8,6.5)),Os(5,.3)))],hairk=0)
    def eye(tx,t):
        k=.10*sin(t*1.7)+.18*ss(5.,6.,t); warp_patch(tx,.375*W,.487*H,118,118,lambda u,v:(((u*118*k)+2.2*sin(t*19))*(1-ss(.35,1.,np.sqrt(u*u+v*v))),(v*118*k+1.6*sin(t*23))*(1-ss(.35,1.,np.sqrt(u*u+v*v)))))
    paint(s,'fg',eye); return s
CUT[149]=lambda d:[(wt(149,6,2.8)-.45,(Cam(0,0,0,1.18,cx=.62,cy=.58),Cam(0,0,.06,1.22,cx=.66,cy=.60))),(wt(149,12,5.4)-.5,(Cam(0,0,0,2.0,cx=.375,cy=.49),Cam(0,0,.24,2.2,cx=.375,cy=.49)))]
@shot(150)
def _(d): return Shot(150,d,fg=lambda p:M.sam(p,'fg',[(.508,.58),(.505,.66),(.508,.54)],[(.47,.6),(.55,.6)],(.482,.515,.535,.755)),cam=(Cam(0,.05,0,1.06,cx=.45,cy=.52),Cam(0,-.03,.06,1.12,cx=.50,cy=.50)),env='station',face=False,fgz=(.42,.44),acts=lambda s:[('fg',Mv(lambda t:-110+150*t/d,lambda t:-3.4*abs(sin(pi*1.8*t)),lambda t:.012*sin(pi*1.8*t),(.508,.75))),('fg',legs(.508,.64,.745,.16,1.8,.011)),('bg',sky(.15,.42,10,2))],post=lambda s:[leaf(2,1.2,3.2,.75,.95,10)])
CUT[150]=lambda d:[(wt(150,5,3.)-.1,(Cam(-.02,0,0,2.2,cx=.49,cy=.60),Cam(.02,0,.04,2.25,cx=.52,cy=.60)))]
@shot(151)
def _(d): return Shot(151,d,fg='N',cam=(Cam(-.02,.01,0,1.08,cx=.5,cy=.5),Cam(.02,0,.16,1.12,cx=.56,cy=.48)),env='station',face=False,fog=(.62,NIGHT),fogf=.24,flick=None if False else .10) if False else Shot(151,d,fg='N',cam=(Cam(-.02,.01,0,1.08,cx=.5,cy=.5),Cam(.02,0,.16,1.12,cx=.56,cy=.48)),env='station',face=False,fog=(.62,NIGHT),fogf=.24,post=lambda s:[leaf(5,.4,2.4,.7,.92,11),shade(lambda t:1-.16*(noise1(t*13)>.55))])
def clock152(d,cam,jit=.35,**k):
    s=Shot(152,d,fg='N',cam=cam,env='station',face=False,**k); hands(s,'bg',993,588,252,265,lambda t:11,lambda t:47+jit*abs(sin(t*9))*(sin(t*2.6)>0)); return s
@shot(152)
def _(d): return clock152(d,(Cam(0,.03,0,1.06,cx=.5,cy=.5),Cam(0,0,.16,1.25,cx=.515,cy=.53)))
@shot(153)
def _(d): return Shot(153,d,fg=lambda p:M.sam(p,'fg',[(.478,.55),(.478,.65),(.478,.44)],[(.40,.6),(.55,.6)],(.435,.385,.525,.815)),cam=(Cam(-.05,0,0,1.12,cx=.46,cy=.5),Cam(.05,0,.04,1.12,cx=.52,cy=.52)),env='station',face=False,fogf=.26,acts=lambda s:[('fg',Mv(lambda t:-70+120*t/d,lambda t:-5*abs(sin(pi*1.5*t)),lambda t:.010*sin(pi*1.5*t),(.478,.8))),('fg',legs(.478,.60,.79,.14,1.5,.016))])
@shot(154)
def _(d):
    t0=wt(154,6,2.6)-.4; return Shot(154,d,src=187,cam=(Cam(0,0,0,1.5,cx=.54,cy=.38),Cam(0,0,.10,1.6,cx=.50,cy=.42)),env='station',teal=lambda t:.03+1.75*ss(t0,t0+.35,t)*(1-.22*ss(t0+.5,t0+1.2,t)),gaze=((0,.2,0),((t0+.05)/d,-.7,.4)),brow=lambda t:.05*ss(t0,t0+.2,t),blinks=[1.1],acts=lambda s:[('fg',Mv(Z0,lambda t:-9*bump(t,t0,.12))),('bg',Pend(.37,.0,.24,.04,.5,.03))],post=lambda s:[lambda o,t,c:add_glow(o,W*.45,H*.62,760,TEAL,.17*ss(t0,t0+.4,t))])
CUT[154]=lambda d:[(wt(154,6,2.6)-.55,(Cam(0,0,0,2.3,cx=.44,cy=.44),Cam(0,0,.10,2.4,cx=.44,cy=.45)))]
@shot(155)
def _(d):
    s=Shot(155,d,fg='D.45',cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.05,1.10,cx=.52,cy=.52)),env='station',face=False,acts=lambda s:[('fg',Hd(.27,.24,.18,.28,Tr(.010,.7),Tr(.03,.6))),('fg',P(.58,.66,190,Tr(3,5),Tr(3,6))),('fg',breath(820,6,2.6))],post=lambda s:[steam(.42,.52,.05,.20,.35,(215,205,190),.10,1.,lambda t:ss(0,.5,(t%2.6)/2.6)*(1-ss(.5,1,(t%2.6)/2.6)))]); inphoto(s,[(.538,.463),(.676,.492),(.640,.775),(.476,.735)],develop(.2,2.4),'fg'); return s
CUT[155]=lambda d:[(wt(155,3,1.8)-.1,(Cam(0,0,0,1.9,cx=.56,cy=.60),Cam(0,0,.04,1.95,cx=.56,cy=.60))),(wt(155,8,4.6)-.1,(Cam(0,0,0,1.95,cx=.56,cy=.60),Cam(0,0,.05,3.1,cx=.578,cy=.61))),(wt(155,15,7.9)-.1,(Cam(0,0,0,1.25,cx=.42,cy=.45),Cam(0,0,.05,1.28,cx=.44,cy=.46)))]
@shot(156)
def _(d): return Shot(156,d,cam=(Cam(0,0,0,1.42,cx=.58,cy=.76),Cam(0,0,.08,1.22,cx=.50,cy=.42)),env='station',blinks=[],gaze=((0,.4,.6),(.55,.15,-.1)),head_=((0,.01,0,0,.08),(.35,.85,0,0,-.10)),brow=lambda t:.04*ss(.6*d,.8*d,t),acts=lambda s:[('fg',P(.65,.93,190,Z0,Ez(.3,1.8,70)))],post=lambda s:[steam(.48,.62,.05,.16,.35,(215,205,190),.10,1.,lambda t:ss(0,.5,(t%2.4)/2.4)*(1-ss(.5,1,(t%2.4)/2.4)))])
def manfar():
    p=Pic(193); m=M.sam(p,'man',[(.497,.65),(.497,.55),(.497,.80)],[(.40,.7),(.6,.7)],(.45,.505,.545,.945)); f=p.im.astype(f32); Y=np.arange(H)[:,None]/H; X=np.arange(W)[None]/W; tor=(ss(.585,.60,Y)*(1-ss(.735,.75,Y)))[...,None]; q=f*.7+f32([52,40,30]); j=f32([36,58,122]); q=q*(1-tor)+(j*(.75+.5*(f.mean(2,keepdims=True)/60)))*tor; o=np.dstack([q.astype(f32),cv2.GaussianBlur(m,(0,0),1.)*255]); return o[int(.505*H):int(.945*H),int(.45*W):int(.545*W)]
@shot(157)
def _(d):
    s=Shot(157,d,src=10,fg='N',cam=(Cam(0,0,0,1.35,cx=.58,cy=.56),Cam(0,0,.06,1.45,cx=.60,cy=.56)),env='station',face=False,fog=(.7,NIGHT),fogf=.18); sp=manfar(); k=.36; sp=cv2.resize(sp,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); hh_,ww_=sp.shape[:2]
    put(s,'bg',sp,lambda t:(.605*W-ww_/2,.745*H-hh_,1.,.92*ease(seg(t,.35,1.7)))); s.post.insert(0,lambda o,t,c:fog(o,t*1.2+9,NIGHT,.75*(1-ease(seg(t,.3,1.8))),sp=30,y0=.30,dens=(.2,.6))); return s
@shot(158)
def _(d): return Shot(158,d,cam=(Cam(0,.03,0,1.06,cx=.5,cy=.48),Cam(0,-.01,.14,1.14,cx=.50,cy=.36)),env='station',blinks=[],body=.35,hairk=1.,fog=(.62,NIGHT),fogf=.26,post=lambda s:[glint(.478,.315,1.2,12),glint(.528,.315,1.3,12),leaf(6,.7,2.6,.6,.8,10)])
@shot(159)
def _(d): return Shot(159,d,cam=In(.18,(.49,.32),f=1.12),env='station',say=0,talk_amp=.6,hh=.006,body=1.8,brow=-.02,acts=lambda s:[('fg',Mv(Z0,Z0,None,(.5,1.),lambda t:.95+.07*ease(seg(t,0,.4)))),('bg',Pend(.66,.03,.16,.07,.7,.03))],post=lambda s:[steam(.52,.42,.05,.16,.4,(215,205,190),.12)])
@shot(160)
def _(d): return Shot(160,d,fg='N',cam=Out(.16,(.62,.52),f=1.10),env='station',face=False,fog=(.72,NIGHT),fogf=.30,post=lambda s:[leaf(3,.3,2.,.7,.9,11)])
@shot(161)
def _(d): return Shot(161,d,cam=In(.10,(.55,.42),f=1.08),whip=('in',-1),env='station',fog=None,fogf=.10,blinks=[],teal=lambda t:.55+1.3*exp(-max(0,t-1.1)*2.2)*(t>1.05)+.1*sin(t*5),acts=lambda s:[('fg',P(.75,.45,220,lambda t:-60*(1-back(seg(t,.0,.5),1.3)),lambda t:110*(1-back(seg(t,.0,.5),1.3)),260))],post=lambda s:[flash(1.1,.60,(235,232,170),6),lines_(.55,.45,.0,.40,24,4,.20,.62)])
@shot(162)
def _(d):
    s=Shot(162,d,fg='N',cam=(Cam(0,0,0,1.08,cx=.5,cy=.5),Cam(0,0,.06,1.16,cx=.5,cy=.48)),env='station',face=False,lamps=[],fogf=.0,fog=None); inphoto(s,[(.257,.106),(.735,.106),(.735,.80),(.257,.80)],develop(.0,1.5)); return s
CUT[162]=lambda d:[(wt(162,6,1.7)-.15,(Cam(0,0,0,1.75,cx=.50,cy=.40),Cam(0,0,.05,1.8,cx=.50,cy=.42))),(wt(162,10,3.1)-.1,(Cam(0,0,0,2.6,cx=.50,cy=.50),Cam(0,0,.12,2.8,cx=.50,cy=.49)))]
@shot(163)
def _(d):
    t0=wt(163,3,1.2)-.1; s=Shot(163,d,fg='N',cam=In(.24,(.40,.74),f=1.10,frm=(.42,.60)),env='table',face=False,lamps=[],acts=lambda s:[('bg',Mv(Tr(2,.8),Tr(2.4,.7)))]); tealsun(s,'bg',.492,.822,38,t0,t0+1.3,ln=2.0); tealsun(s,'bg',.312,.825,38,t0,t0+1.3,ln=2.0); s.post.append(lambda o,t,c:add_glow(o,*proj(c,.6,.40*W,.81*H),330,TEAL,.18*ss(t0+.6,t0+1.5,t))); return s
@shot(164)
def _(d): return Shot(164,d,fg='D.45',cam=(Cam(-.02,0,0,1.10,cx=.42,cy=.46),Cam(.02,0,.12,1.14,cx=.56,cy=.46)),env='station',face=False,blur=(4,0,0,3),fog=(.72,NIGHT),fogf=.22,acts=lambda s:[('fg',Hd(.265,.27,.12,.22,Su(Tr(.012,.8),Ez(.3,.8,.03)),Ez(.3,.8,.16))),('fg',breath(700,7,2.2)),('fg',P(.46,.8,150,Tr(3,5),Tr(2,6)))],post=lambda s:[puff(.67,.70,.2,.16,(170,150,128),.55,2.2)])
@shot(165)
def _(d): return strips.strip('ar',[('YOU HAVE FOUND',.7),('THE SECOND ARTIFACT.',1.75),('NOW FIND ITS OWNER.',99)],d,env='dark',hold=1.4,cam=(Cam(0,-.04,0,1.08,cx=.5,cy=.50),Cam(0,.0,.05,1.08,cx=.5,cy=.60)))
@shot(166)
def _(d): return strips.strip('ar',[('YOU HAVE FOUND',-9),('THE SECOND ARTIFACT.',-9),('NOW FIND ITS OWNER.',.6)],d,env='dark',hold=1.4,cam=(Cam(-.015,0,0,1.14,cx=.49,cy=.62),Cam(.015,0,.04,1.14,cx=.51,cy=.62)))
@shot(167)
def _(d):
    m=mo(167); return Shot(167,d,cam=In(.10,(.52,.42),f=1.06),env='dark',fog=None,fogf=.06,face=False,teal=lambda t:1+.1*sin(t*4),acts=lambda s:[('fg',P(.50,.55,150,Z0,lambda t:24*m(t),120)),('fg',P(.555,.445,60,lambda t:-7*m(t),lambda t:9*m(t))),('fg',breath(900,5,2.6))],hairk=0,post=lambda s:[lambda o,t,c:breathcloud(o,t,c,.57,.41,.35)])
def breathcloud(o,t,c,x,y,t0,col=(205,198,170),a=.55,life=1.5,dx=.26):
    u=(t-t0)/life
    if not 0<u<1: return o
    X,Y=proj(c,1.,(x+dx*(1-(1-u)**2))*W,(y-.02*u)*H); X/=4; Y/=4; xx,yy=np.meshgrid(np.arange(W//4,dtype=f32),np.arange(H//4,dtype=f32)); r=20+75*u; n=scroll(FOG,1.5,2.,-t*46,t*8); d_=np.sqrt(((xx-X)/(r*1.5))**2+((yy-Y)/(r*.7))**2)+.7*(n-.5); m=(1-ss(.3,1.,d_))*a*(1-u)*ss(0,.15,u); m=cv2.resize(m.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return o*(1-m)+f32(col)*m
@shot(168)
def _(d):
    a=wt(168,7,2.0)-.15; b=wt(168,11,3.8)-a-.1
    def two(q):
        s=Shot(168,q,src=1168,fg=lambda p:M.sam(p,'fg',[(.60,.55),(.40,.62),(.62,.30),(.62,.80),(.25,.62)],[(.85,.5),(.05,.3),(.45,.9)],(.10,.12,.73,1.)),cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.05,1.08,cx=.5,cy=.52)),env='station',face=False,lamps=[],hairk=0,acts=lambda s:[('fg',Mv(lambda t:7*sin(t*61)*ss(b-.05,b+.05,t),lambda t:5*sin(t*73)*ss(b-.05,b+.05,t),lambda t:.010*sin(t*47)*ss(b-.05,b+.05,t),(.15,.6)))],post=lambda s:[fall(.35,.70,.70,b,60,150,3.,5,(60,85,140),.85,3.)]); zoomjolt(s,b,.30,.03); return s
    return auto_seq([(a,lambda q:Shot(156,q,cam=In(.08,(.52,.42),f=1.18),env='station',blinks=[.9],gaze=((0,.3,.4),(.6,.1,0)),post=lambda s:[lambda o,t,c:breathcloud(o,t,c,.52,.62,.3)])),(0,two)],d)
@shot(169)
def _(d):
    m=mo(169); return Shot(169,d,cam=(Cam(0,0,0,1.08,cx=.46,cy=.48),Cam(.02,0,.20,1.16,cx=.60,cy=.52)),env='station',face=False,acts=lambda s:[('bg',P(.36,.36,230,lambda t:9*m(t)*sin(t*70),lambda t:8*m(t)*sin(t*83))),('fg',Hd(.673,.47,.035,.07,Ez(.3,.8,-.05),Z0,Ez(.3,.9,-.18))),('fg',breath(620,3,2.))],post=lambda s:[fall(.38,.52,.50,.25,30,130,2.4,5,(60,85,140),.8,2.6)],fogf=.24)
@shot(170)
def _(d): return Shot(170,d,fg='N',cam=(Cam(0,0,0,1.55,cx=.74,cy=.30),Cam(0,0,.02,1.40,cx=.50,cy=.62)),env='station',face=False,lamps=[],acts=lambda s:[('bg',Sw(.44,.76,.10,.14,20,1.5)),('bg',Sw(.55,.62,.05,.12,12,1.5)),('bg',Sw(.745,.78,.02,.2,7,1.3))])
@shot(171)
def _(d): return Shot(171,d,cam=(Cam(-.07,0,0,1.12,cx=.47,cy=.42),Cam(.07,0,.06,1.12,cx=.51,cy=.40)),env='station',body=.15,hairk=.5,blinks=[2.4],gaze=((0,.5,0),(.18,-.7,.0),(.34,.7,-.2),(.62,-.5,.1),(.80,.6,0)),teal=lambda t:1+.12*sin(t*3),acts=lambda s:[('bg',Pend(.845,.02,.28,.05,.55,.03)),('bg',Pend(.305,.24,.18,.06,.6,.018)),('fg',Mv(Tr(1.2,9),Z0))],post=lambda s:[lambda o,t,c:breathcloud(o,t,c,.54,.32,1.1,a=.35),lambda o,t,c:breathcloud(o,t,c,.54,.32,3.6,a=.35)])
CUT[171]=lambda d:[(wt(171,8,2.6)-.1,(Cam(0,0,0,2.05,cx=.50,cy=.27),Cam(0,0,.08,2.1,cx=.505,cy=.27)))]
@shot(172)
def _(d):
    a=wt(172,5,2.)-.12; b=wt(172,9,4.1)-a-.12
    return auto_seq([(a,lambda q:Shot(171,q,cam=In(.06,(.52,.34),f=1.42),env='station',body=.3,blinks=[],gaze=((0,.2,0),(.2,.4,-.4)),head_=((.2,.6,0,.0,-.08),),teal=lambda t:1.)),(b,lambda q:clock152(q,(Cam(0,0,0,1.12,cx=.51,cy=.52),Cam(0,0,.05,1.18,cx=.515,cy=.53)),0.)),(0,lambda q:clock152(q,(Cam(0,0,0,2.0,cx=.49,cy=.52),Cam(0,0,.12,2.2,cx=.48,cy=.53)),.4))],d)
@shot(173)
def _(d):
    g=lambda t:.5+.5*sin(t*2.5-1.2); nap=lambda X,Y:np.exp(-(((X-.33*W)/150)**2+((Y-.47*H)/110)**2))
    return Shot(173,d,fg='D.45',cam=(Cam(.02,0,0,1.06,cx=.52,cy=.48),Cam(-.012,0,.14,1.12,cx=.40,cy=.50)),env='station',face=False,blur=(1.5,5,0,0),acts=lambda s:[('fg',lambda X,Y,t:(-nap(X,Y)*g(t)*(10*np.sin(t*7+Y*.05)+9),-nap(X,Y)*g(t)*(8*np.sin(t*8+X*.02)-10))),('fg',lambda X,Y,t:(lambda w:(-w*g(t)*(8+6*np.sin(t*9+Y*.02)),-w*g(t)*8*np.sin(t*8+X*.016)))(np.exp(-(((X-.22*W)/230)**2+((Y-.70*H)/150)**2)))),('fg',Sw(.40,.10,.20,.14,6,1.5)),('fg',breath(860,7,1.7)),('bg',lambda X,Y,t:(lambda w:(-w*12*np.sin(X*.016+t*3.1)-w*16*np.sin(t*.9),-w*15*np.sin(X*.014+t*3.6)))((1-ss(.25*W,.42*W,X))*np.exp(-((Y-.49*H)/110)**2)))],post=lambda s:[s4br(.49)])
def s4br(yy):
    def br(o,t,c):
        w,h=W//4,H//4; X,Y=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); q=(t*2.5/(2*pi)-.05)%1; f=ss(0,.25,q)*(1-ss(.55,1.,q)); hd_=-20+240*q; y0=yy*h+8*np.sin(X*.05-t*3)+4*np.sin(X*.11-t*5); wd=5+X*.10; n=scroll(FOG,1.6,3.2,-t*70,0,w,h); a=np.exp(-((Y-y0)/wd)**2)*ss(.30,.75,n)*(1-ss(hd_-70,hd_,X))*(1-ss(120,185,X))*f; a=cv2.resize(cv2.GaussianBlur(a.astype(f32),(0,0),1.5),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*.60; return o*(1-a)+f32([225,215,200])*a
    return br
@shot(174)
def _(d): return Shot(174,d,cam=In(.12,(.52,.36),f=1.08),env='station',blinks=[],teal=lambda t:.55+.1*sin(t*3),acts=lambda s:[('fg',P(.45,.42,260,lambda t:-14*(1-back(seg(t,.1,.9),1.3)),lambda t:150*(1-back(seg(t,.1,.9),1.3))+Tr(1.6,9)(t),300))],post=lambda s:[glint(.465,.42,1.5,30)])
@shot(175)
def _(d):
    import s1
    def t5(q): return s1.sh5(q)
    def ph(q): return Shot(7,q,fg='N',cam=(Cam(0,0,0,1.75,cx=.46,cy=.46),Cam(0,0,.10,1.9,cx=.46,cy=.42)),env='station',face=False,lamps=[],fog=None,fogf=0,post=lambda s:[flash(0,.6,(235,235,215),6)])
    return auto_seq([(.95,t5),(1.0,ph),(0,lambda q:strips.strip('p1',[("DON'T LET",-9),("HIM SEE YOU.",-9)],q,hold=1.6,cam=(Cam(0,0,0,1.12,cx=.5,cy=.58),Cam(0,0,.08,1.20,cx=.5,cy=.62)),post=lambda s:[flash(0,.5,(235,235,215),6)]))],d)
@shot(176)
def _(d):
    t0=wt(176,1,.8); s=Shot(176,d,fg='N',cam=(Cam(0,0,0,1.16,cx=.60,cy=.55),Cam(0,0,.10,1.26,cx=.66,cy=.55)),env='station',face=False,acts=lambda s:[('bg',P(.80,.50,150,Ez(.0,t0,-10),Z0,260))]); lampoff(s,[t0+.05*i for i in range(len(s.lamps))],glob=(1.,.52)) if s.lamps else None; s.post.append(shade(lambda t:f32([1.,.97,.92])*(1-.10*ss(t0,t0+.2,t)))); return s
@shot(177)
def _(d): return Shot(177,d,fg='L',cam=In(.10,(.50,.40),f=1.05),env='black',body=.5,hairk=.5,blinks=[2.9],teal=lambda t:.85+.18*noise1(t*7),gaze=((0,0,0),(.12,.6,0),(.55,.7,.0)),brow=.02,acts=lambda s:[('fg',Mv(Tr(1.6,9),Tr(1.6,10)))],post=lambda s:[shade(lambda t:.90+.08*noise1(t*6)),s4br(.42)])
@shot(178)
def _(d): return Shot(178,d,cam=(Cam(-.03,0,0,1.12,cx=.5,cy=.42),Cam(.03,0,.06,1.14,cx=.5,cy=.38)),env='station',body=.12,hairk=.6,blinks=[2.6],teal=lambda t:1+.16*sin(t*4),gaze=((0,.2,0),(.15,.75,0),(.45,-.6,0),(.62,.7,0)),acts=lambda s:[('fg',Mv(Tr(2.4,9),Tr(1.8,10)))],post=lambda s:[shade(lambda t:f32([.86,.80,.70]))])
@shot(179)
def _(d):
    def im(p):
        m=np.zeros((H,W),f32); m[int(.690*H):,int(.285*W):int(.615*W)]=1; from prep import lama; return lama(p.im.copy(),m)
    t0=wt(179,7,2.7); T=cv2.imread('/home/user/film/u/181.jpg')[72:1010,215:1715]; T=cv2.resize(T,(1000,1000)); T=T.astype(f32)*f32([1.05,.92,.66]); s=Shot(179,d,fg='N',imfn=im,cam=(Cam(0,-.03,0,1.10,cx=.47,cy=.44),Cam(0,.0,.04,1.12,cx=.47,cy=.50)),env='black',face=False,lamps=[],hh=.0022,post=lambda s:[lambda o,t,c:add_glow(o,W*.5,H*.95,520,TEAL,.10+.03*noise1(t*5)),shade(lambda t:.92+.06*noise1(t*7))]); needle(s,'bg',.459,.405,138,lambda t:.09*sin(t*33)*(1-ss(t0-.2,t0+.3,t))+.2*noise1(t*4)*(1-ss(t0,t0+.4,t))); eject(s,'bg',(.309,.668),(.594,.668),(.0,.95),lambda t:.36*ease(seg(t,t0-.2,d+.2)),T); return s
CUT[179]=lambda d:[(wt(179,6,2.5)-.3,(Cam(0,0,0,1.30,cx=.46,cy=.66),Cam(0,.02,.06,1.34,cx=.46,cy=.70)))]
@shot(180)
def _(d): return Shot(180,d,cam=(Cam(0,0,0,1.55,cx=.50,cy=.62),Cam(0,0,.04,1.30,cx=.54,cy=.44)),env='dark',fog=None,fogf=0,face=False,lamps=[],teal=None,acts=lambda s:[('fg',Mv(Tr(2.6,1.3),Tr(2.6,1.1),lambda t:.005*sin(t*2),(.5,1.)))],post=lambda s:[lambda o,t,c:add_glow(o,W*.92,H*.05,700,TEAL,.14+.05*noise1(t*4))])
@shot(181)
def _(d): return Shot(181,d,fg='N',cam=(Cam(0,0,0,1.04,cx=.5,cy=.5),Cam(0,0,.04,1.18,cx=.50,cy=.42)),env='table',face=False,lamps=[],bgz=(.60,.64),post=lambda s:[dap(.20,2.6,8,seed=2),fall(0,1,-.1,-3,24,30,1.6,3,(190,215,230),.5,9.)])
CUT[181]=lambda d:[(wt(181,6,3.)-.25,(Cam(0,0,0,2.2,cx=.505,cy=.31),Cam(0,0,.12,2.4,cx=.505,cy=.30)))]
@shot(182)
def _(d):
    sep=shade(lambda t:f32([.80,.96,1.08])); def_=lambda o,t,c:o
    def old(q): return Shot(35,q,fg='D.45',cam=(Cam(0,0,0,1.55,cx=.53,cy=.45),Cam(0,0,.03,1.58,cx=.53,cy=.45)),env='shop',lamps=[],blinks=[],post=lambda s:[lambda o,t,c:sepia(o,.85)])
    def yng(q,a=1.0): return Shot(183,q,cam=(Cam(0,0,0,1.25,cx=.445,cy=.45),Cam(0,0,.03,1.27,cx=.445,cy=.45)),env='table',lamps=[],blinks=[],body=.5,hairk=.5)
    return auto_seq([(1.,yng),(1.25,old,.6),(0,yng,.5)],d)
def sepia(o,k): g=o.astype(f32).mean(2,keepdims=True); return o*(1-k)+(g*f32([.62,.88,1.06])+f32([6,10,12]))*k
@shot(183)
def _(d): return Shot(183,d,cam=(Cam(-.05,0,0,1.10,cx=.47,cy=.46),Cam(.05,0,.06,1.10,cx=.47,cy=.44)),env='table',lamps=[],blinks=[1.2],body=.7,hairk=.8,bgz=(.35,.55),acts=lambda s:[('bg',sky(.30,.55,10,2))],post=lambda s:[fall(0,1,-.1,-3,24,30,1.6,3,(190,215,230),.5,9.)])
@shot(184)
def _(d): return Shot(184,d,fg='P',cam=(Cam(.05,0,0,1.12,cx=.64,cy=.56),Cam(-.05,0,.06,1.12,cx=.42,cy=.48)),env='table',lamps=[],face=False,blur=(6,0,0,5),bgz=(.35,.55),acts=lambda s:[('fg',breath(700,5,3.)),('bg',sky(.10,.32,10,2))],post=lambda s:[fall(0,1,-.1,-3,24,30,1.6,3,(190,215,230),.5,9.)])
CUT[184]=lambda d:[(wt(184,7,3.3)-.1,(Cam(.03,0,0,1.35,cx=.42,cy=.52),Cam(-.04,0,.06,1.35,cx=.32,cy=.50)))]
@shot(185)
def _(d): return strips.strip('old',[('THE CAMERA CHOOSES',.6),('ITS NEXT OWNER.',1.9)],d,aged=True,env='dark',hold=1.2,cam=(Cam(-.02,-.02,0,1.10,cx=.48,cy=.52),Cam(.02,0,.04,1.10,cx=.52,cy=.60)))
@shot(186)
def _(d):
    a=wt(186,5,1.4)-.1; b=1.25; w=shade(lambda t:f32([.72,.95,1.14]))
    return auto_seq([(a,lambda q:Shot(186,q,cam=In(.10,(.50,.36),f=1.10),env='station',gaze=((0,.4,.5),(.5,.0,.0)),blinks=[.6])),(b,lambda q:Shot(43,q,fg='N',cam=(Cam(0,0,0,2.2,cx=.27,cy=.82),Cam(0,0,.05,1.9,cx=.36,cy=.55)),env='shop',lamps=[],face=False,post=lambda s:[w,flash(0,.45,(150,210,245),4.)])),(0,lambda q:Shot(186,q,cam=In(.16,(.48,.34),f=1.62),env='station',gaze=((0,.1,0),),blinks=[],brow=.05,mouthk=lambda t:1+.3*ss(0,.5,t),post=lambda s:[flash(0,.3,(200,215,225),5.)]))],d)
@shot(187)
def _(d): return Shot(187,d,cam=Out(.20,(.55,.38),f=1.08),env='station',gaze=((0,-.6,.4),),teal=lambda t:1+.14*sin(t*2.2),blinks=[1.4,3.6],acts=lambda s:[('fg',P(.43,.46,200,lambda t:-20*ease(seg(t,.4,2.2)),lambda t:8*sin(t*1.1))),('bg',Pend(.37,.0,.24,.04,.5,.03))],post=lambda s:[lambda o,t,c:breathcloud(o,t,c,.56,.30,1.,a=.35)])
@shot(188)
def _(d): return Shot(188,d,cam=(Cam(0,0,0,1.06,cx=.5,cy=.45),Cam(0,0,.10,1.12,cx=.44,cy=.52)),env='dark',fog=None,fogf=.08,blinks=[.9],gaze=((0,-.4,.4),(.40,-.55,.6)),head_=((.35,.55,.0,-.05,.05),),acts=lambda s:[('fg',P(.33,.80,210,lambda t:30*ease(seg(t,2.2,3.2)),lambda t:-60*ease(seg(t,2.2,3.2))+Tr(2,6)(t)))],post=lambda s:[lambda o,t,c:add_glow(o,W*.35,H*.65,420,TEAL,.08+.03*sin(t*3))])
CUT[188]=lambda d:[(wt(188,7,2.6)-.1,(Cam(0,0,0,1.75,cx=.34,cy=.70),Cam(0,0,.10,1.9,cx=.36,cy=.66)))]
def left190(p): 
    x=p.im[:, :int(.4985*W)]; w=x.shape[1]; h=int(w*9/16); y0=int(.18*H); q=x[y0:y0+h]; return cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)
def eyes189(d,cam,on,**k):
    s=Shot(190,d,fg='N',imfn=left190,cam=cam,env='black',face=False,lamps=[],bgz=(.60,.64),**k); 
    pts=[(((1397-1280)/640)/.4985,((1258-1080)/360*H-.18*H)/(.4985*W*9/16)),(((1450-1280)/640)/.4985,((1243-1080)/360*H-.18*H)/(.4985*W*9/16))]; eyesglow(s,pts,on,46,(215,225,235),.62); return s
@shot(189)
def _(d):
    t0=wt(189,5,2.6); return eyes189(d,(Cam(0,0,0,1.05,cx=.5,cy=.5),Cam(0,0,.10,1.45,cx=.47,cy=.58)),lambda t:.12+.75*ss(t0,t0+1.2,t)*(.9+.1*sin(t*4)),post=lambda s:[dap(.16,2.6,6,seed=3)])
CUT[189]=None
@shot(190)
def _(d):
    a=1.35; return auto_seq([(a,lambda q:eyes189(q,(Cam(0,0,0,1.75,cx=.47,cy=.60),Cam(0,0,.05,1.8,cx=.47,cy=.60)),lambda t:.9)),(0,lambda q:sun102(q,(Cam(0,0,0,1.10,cx=.48,cy=.52),Cam(0,0,.10,1.16,cx=.52,cy=.52)),-2,-1),.7)],d)
@shot(191)
def _(d): return strips.strip('old',[('NOW FIND AARAV.',wt(191,4,1.9)-.5)],d,aged=True,env='dark',hold=1.5,cam=(Cam(0,-.03,0,1.08,cx=.5,cy=.52),Cam(0,0,.12,1.14,cx=.5,cy=.62)))
