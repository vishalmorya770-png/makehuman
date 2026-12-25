"""shots 62-122 ki harkat"""
from plan1 import *
import plan1 as _p1
R={}; CUT={}; XF={}
def shot(g):
    def d(f): R[g]=f; return f
    return d
def wt(g,i,df=1.):
    global _WT
    try: _WT
    except NameError: import json; _WT=json.load(open('/home/user/film/cues.json'))['WT']
    q=_WT.get(str(g)); return q[i][1] if q and i<len(q) else df
def SQ(*parts): return lambda d:auto_seq(parts,d)
def auto_seq(parts,d):
    from plan import Seq
    fx=sum(p[0] for p in parts if p[0]); L=[(p[0] if p[0] else d-fx,)+tuple(p[1:]) for p in parts]; return Seq(L)
RM=dict(env='room')
@shot(62)
def _(d):
    q=lambda t:1-back(seg(t,.0,.9),1.)
    return Shot(62,d,fg='N',parts=[('ph',lambda p:M.uni(p,'ph',M.poly(p,'a',[(.158,.198),(.461,.100),(.533,.706),(.232,.812)]),M.sam(p,'b',[(.12,.85),(.25,.75),(.10,.97)],[(.6,.6),(.35,.4)],(.03,.55,.33,1.))))],cam=(Cam(-.02,0,0,1.10,cx=.40,cy=.5),Cam(.02,0,.05,1.12,cx=.60,cy=.55)),env='table',face=False,lamps=[],acts=lambda s:[('ph',Mv(lambda t:-420*q(t)+Tr(2.4,2.)(t),lambda t:330*q(t)+Tr(2.4,1.8)(t),lambda t:-.10*q(t)+.004*sin(t*1.7),(.1,1.)))],post=lambda s:[glint(.59,.55,1.5,16),glint(.75,.60,1.9,18),glint(.86,.30,2.3,22),glint(.68,.68,2.7,14)])
@shot(63)
def _(d): return Shot(63,d,src=1063,cam=In(.14,(.52,.45),f=1.05),env='room',say=0,talk_amp=.7,brow=.02,gaze=((0,-.3,.5),(.45,.1,.0)),head_=((.35,.6,0,.03,-.05),),lamps=[])
@shot(64)
def _(d): return Shot(64,d,cam=(Cam(.03,0,0,1.10,cx=.54,cy=.42),Cam(-.03,0,.10,1.14,cx=.44,cy=.40)),env='room',face=False,acts=lambda s:[('fg',P(.47,.42,210,lambda t:-10*(1-back(seg(t,.5,1.3),1.2)),lambda t:120*(1-back(seg(t,.5,1.3),1.2)),260)),('fg',Hd(.60,.23,.09,.14,Tr(.012,.7),Tr(.03,.6))),('fg',breath(620,6,3.)),('bg',Cu(.12,.20,.05,.68,12))],post=lambda s:[flash(d-.5,.32,(230,225,150),8)])
CUT[64]=lambda d:[(2.55,(Cam(0,0,0,1.75,cx=.47,cy=.38),Cam(0,0,.08,1.80,cx=.45,cy=.37)))]
@shot(65)
def _(d): return Shot(65,d,fg='D.45',cam=In(.40,(.50,.46),f=1.05),env='room',face=False,blur=(0,4,0,0),fgz=(.70,.72),acts=lambda s:[('fg',Mv(Tr(3,1.3),Tr(3,1.1),lambda t:.006*sin(t*1.5),(.9,1.)))],post=lambda s:[glint(.477,.427,.5*d,10,1.2),glint(.505,.425,.5*d,10,1.2)])
@shot(66)
def _(d): return Shot(66,d,fg='N',cam=In(.05,(.50,.46),f=1.10),env='room',face=False,acts=lambda s:[('bg',Cu(.61,.735,.05,.93,16))])
@shot(67)
def _(d):
    def eye(tx,t): warp_patch(tx,.512*W,.535*H,150,150,lambda u,v:((1.6*sin(t*17)+3*noise1(t*2.3))*(1-ss(.45,1.,np.sqrt(u*u+v*v))),(1.2*sin(t*21))*(1-ss(.45,1.,np.sqrt(u*u+v*v)))))
    s=Shot(67,d,fg='N',cam=(Cam(0,0,0,1.06,cx=.5,cy=.52),Cam(0,0,.02,1.08,cx=.5,cy=.52)),env='room',face=False,lamps=[],dust=10); paint(s,'bg',eye); s.L['bg'].df=Def().add(P(.51,.20,330,Z0,Tr(4,2.))).add(breath(900,5,1.5)); return s
CUT[67]=lambda d:[(wt(67,2,1.1)-.05,(Cam(0,0,0,1.42,cx=.51,cy=.53),Cam(0,0,.03,1.44,cx=.51,cy=.53))),(wt(67,4,2.)-.05,(Cam(0,0,0,2.0,cx=.512,cy=.535),Cam(0,0,.12,2.05,cx=.512,cy=.535)))]
@shot(68)
def _(d):
    j=lambda t:seg(t,.10,.52); hop=lambda t:(1-j(t))*760-300*sin(pi*j(t))*(1-j(t)*.0)
    s=Shot(68,d,src=1068,fg=lambda p:M.sam(p,'fg',[(.53,.75),(.49,.40),(.60,.90),(.47,.90)],[(.2,.5),(.8,.6),(.35,.8)],(.40,.17,.74,1.)),cam=(Cam(0,0,0,1.04,cx=.5,cy=.5),Cam(0,0,.05,1.05,cx=.5,cy=.46)),env='room',face=False,lamps=[],hairk=0,acts=lambda s:[('fg',Mv(lambda t:-420*(1-j(t)),hop,lambda t:-.35*(1-j(t))+.0,(.52,.95))),('fg',lambda X,Y,t:(0*X,(Y-H)*(1/(1-.10*exp(-(t-.52)*7)*abs(cos((t-.52)*16))*(t>.52))-1))),('fg',breath(800,5,2.)),('bg',Cu(.70,1.,.0,1.,26,1.4))],post=lambda s:[]); zoomjolt(s,.55,.16,.02); eyesglow(s,[(.462,.385),(.522,.388)],lambda t:.35*ss(.7,1.,t)+.9*exp(-((t-1.5)/.12)**2),13,(70,215,235),1.1); return s
@shot(69)
def _(d): return Shot(69,d,cam=Out(.24,(.56,.34),f=1.06),env='room',acts=lambda s:[('fg',Mv(lambda t:-46*(1-ease(seg(t,0,.8))),lambda t:-10*abs(sin(pi*2.2*t))*(1-ss(.7,.95,t))+16*spring(t-.85,2.4,5)*(t>.85),lambda t:-.02*(1-ease(seg(t,0,.8))),(.55,1.))),('bg',Cu(.11,.20,.05,.68,14))],brow=.05,gaze=((0,-.4,.0),(.5,.0,.4)),blinks=[1.5])
@shot(70)
def _(d):
    s=Shot(70,d,fg='N',cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.08,1.10,cx=.5,cy=.54)),env='table',face=False,lamps=[],acts=lambda s:[('bg',P(.497,.60,95,Os(4,.45),Os(2.5,.7))),('bg',P(.18,.45,240,Tr(3,1.3),Tr(3,1.1))),('bg',P(.84,.45,240,Tr(3,1.2),Tr(3,.9)))]); m=np.exp(-(((np.arange(W)[None]-.497*W)/180)**2+((np.arange(H)[:,None]-.585*H)/180)**2)**4).astype(f32); paint(s,'bg',sweep(m,1.0,2.2,.55,.03)); paint(s,'bg',sweep(m,d-1.9,d-.8,.55,.03)); return s
CUT[70]=lambda d:[(wt(70,9,3.)-.05,(Cam(0,0,0,1.95,cx=.497,cy=.575),Cam(0,0,.22,2.05,cx=.497,cy=.585)))]
@shot(71)
def _(d):
    en=lambda t:1-ease(seg(t,wt(71,8,2.2),wt(71,8,2.2)+1.5))
    return Shot(71,d,fg='N',parts=[('sh',lambda p:M.uni(p,'sh',M.poly(p,'a',[(0,0),(.222,0),(.226,.16),(.215,.36),(.19,.50),(.20,.60),(.29,.70),(.335,.83),(.36,1.),(0,1.)],1.5)))],cam=Out(.26,(.60,.42),f=1.06),env='room',face=False,fgz=(1.25,1.3),blur=(0,0,7,5),acts=lambda s:[('sh',Mv(lambda t:-820*en(t)+Tr(3,.7)(t),breathy(3),None)),('bg',P(.605,.33,80,Os(3,.35),Os(3,.5)))],lamps=[(840,620,24,.4)])
def breathy(a): return lambda t:a*sin(t*2.1)
@shot(72)
def _(d): return auto_seq([(1.75,lambda q:Shot(72,q,cam=In(.08,(.52,.40),f=1.08),env='day',whip=('out',-1),post=lambda s:[beam(.05,.0,.55,1.,.10,.3,(150,200,225),.12),steam(.12,.93,.03,.16,.25)],acts=lambda s:[('fg',P(.50,.62,120,Os(4,.8),Os(4,1.)))],gaze=((.4,-.4,.4),))),(1.2,lambda q:Shot(49,q,cam=In(.10,(.50,.36),f=1.35),env='day',whip=('in',-1),acts=lambda s:[('fg',P(.40,.30,190,Z0,lambda t:50*(1-back(seg(t,.1,.6),1.2))))],lamps=[],grade=None)),(0,lambda q:Shot(48,q,cam=In(.12,(.52,.52),f=1.30),env='room',whip=('in',1),gaze=((0,-.1,.5),),acts=lambda s:[('fg',P(.445,.71,95,lambda t:22*sin(t*8.5),lambda t:13*cos(t*8.5)))]))],d)
@shot(73)
def _(d):
    c=wt(73,8,3.0)-.08
    return auto_seq([(c,lambda q:Shot(73,q,fg='S',cam=(Cam(.0,.05,0,1.12,cx=.45,cy=.45),Cam(.0,-.05,.05,1.12,cx=.52,cy=.45)),env='day',lamps=[],face=False,acts=lambda s:[('bg',sky(.20,.38,14)),('fg',Hd(.335,.30,.06,.10,Tr(.012,.8),Tr(.03,.7))),('fg',P(.42,.35,110,Z0,lambda t:46*(1-back(seg(t,.3,1.0),1.2)))),('fg',breath(600,5,3.)),('bg',Sw(.06,.72,.07,.14,9,1.5))],post=lambda s:[birds(.55,.16,0,6),leaf(4,.4,2.8,.3,.8,9,(60,130,110)),flash(q-.55,.30,(235,240,225),8)])),(0,lambda q:Shot(74,q,fg='D.45',cam=(Cam(0,0,0,1.9,cx=.53,cy=.62),Cam(0,0,.10,2.0,cx=.545,cy=.63)),env='day',face=False,blur=(5,5,0,0),acts=lambda s:[('fg',Mv(Tr(3,1.2),Tr(3,1.4)))]))],d)
@shot(74)
def _(d):
    go=lambda t:seg(t,.35,2.7); k=lambda t:1.-.42*(1-go(t))
    return Shot(74,d,fg='N',parts=[('car',lambda p:M.sam(p,'car',[(.76,.62),(.70,.60),(.80,.66)],[(.60,.60),(.9,.5),(.72,.80)],(.655,.51,.87,.74))),('fg','D.45' and (lambda p:fgmask_(p,'D.45')))],cam=(Cam(0,0,0,1.10,cx=.45,cy=.5),Cam(.01,0,.06,1.12,cx=.60,cy=.52)),env='day',face=False,blur=(4,0,0,3),acts=lambda s:[('car',Mv(lambda t:560*(1-go(t))-70*seg(t,2.7,d),lambda t:-235*(1-go(t))+26*seg(t,2.7,d)+1.5*sin(t*23),lambda t:.0,(.76,.70),k)),('fg',Hd(.28,.22,.14,.22,Tr(.012,.8),Ez(1.4,2.2,.10))),('fg',breath(760,6,3.)),('bg',Sw(.70,.10,.10,.13,7,1.2)),('bg',Sw(.08,.10,.06,.10,6,1.6))],post=lambda s:[leaf(8,.6,2.8,.2,.7,9,(60,130,110))])
def fgmask_(p,sp):
    from auto import fgmask; return fgmask(p,sp)
@shot(75)
def _(d): return Shot(75,d,src=1075,fg=lambda p:cv2.imread('/home/user/film/log/m1075.png',0).astype(f32)/255,cam=Do(.05,0,1.10,.05,(.48,.42)),env='day',face=False,hh=.0032,acts=lambda s:[('fg',P(.40,.33,140,Z0,lambda t:40*(1-back(seg(t,.1,.7),1.2)))),('fg',breath(700,6,2.8)),('bg',P(.67,.28,130,Os(5,.8),lambda t:-7*abs(sin(t*3.2)))),('bg',Sw(.05,.10,.10,.16,7,1.3))],post=lambda s:[flash(1.35,.45,(240,245,235),8),leaf(3,.2,2.6,.2,.7,9,(60,130,110))])
@shot(76)
def _(d): return Shot(76,d,fg=lambda p:M.poly(p,'fg',[(.234,.125),(.710,.035),(.770,.855),(.288,.965)]),cam=In(.30,(.54,.40),f=1.05),env='table',face=False,lamps=[],acts=lambda s:[('fg',Mv(Z0,lambda t:30*(1-back(seg(t,0,.5),1.2)),lambda t:-.05*(1-back(seg(t,0,.5),1.2))+.004*sin(t*2),(.5,1.)))],post=lambda s:[dap(.35,2.5,14,seed=2)])
@shot(77)
def _(d): return Shot(77,d,cam=Do(.04,0,1.08,.06,(.45,.40)),env='day',say=0,body=1.5,head_=((.1,.25,.05,.02,-.05),(.45,.6,-.05,.0,.05)),acts=lambda s:[('fg',P(.50,.62,110,lambda t:8*sin(t*3.),lambda t:-10*abs(sin(t*3.2)))),('bg',sky(.20,.34,12)),('bg',Sw(.08,.10,.10,.14,7,1.3)),('bg',Sw(.95,.08,.08,.14,7,1.2))],post=lambda s:[leaf(5,.3,3.,.2,.8,9,(60,130,110))])
CUT[77]=lambda d:[(wt(77,7,2.4)-.1,(Cam(0,0,0,1.75,cx=.40,cy=.32),Cam(0,0,.06,1.8,cx=.40,cy=.31)))]
@shot(78)
def _(d):
    T1=1.45; f=lambda t:-240+240*seg(t,.0,T1)**1.7 if t<T1 else -46*abs(sin(7.5*(t-T1)))*exp(-4*(t-T1))
    return Shot(78,d,fg='P',parts=[('ph',lambda p:M.sam(p,'ph',[(.55,.86),(.56,.90)],[(.48,.8),(.63,.9)],(.51,.76,.59,.98)))],cam=(Cam(0,-.03,0,1.12,cx=.5,cy=.40),Cam(0,.05,.04,1.14,cx=.52,cy=.58)),env='day',body=1.4,acts=lambda s:[('ph',Mv(lambda t:30*(1-seg(t,0,T1)),f,lambda t:-1.9*(1-seg(t,0,T1)**1.2)+.10*sin((t-T1)*20)*exp(-5*max(0,t-T1))*(t>T1),(.55,.87))),('fg',P(.20,.42,130,Z0,lambda t:-16*ss(1.9,2.1,t)*(1-ss(2.45,2.7,t)))),('fg',P(.42,.42,110,Z0,lambda t:-16*ss(1.9,2.1,t)*(1-ss(2.45,2.7,t)))),('bg',Sw(.08,.10,.12,.18,7,1.3))],post=lambda s:[puff(.55,.94,T1,.09,(190,205,215),.45,.9)])
CUT[78]=lambda d:[(1.32,(Cam(0,0,0,1.8,cx=.56,cy=.78),Cam(0,0,.05,1.8,cx=.55,cy=.80))),(1.95,(Cam(0,0,0,1.12,cx=.48,cy=.42),Cam(0,0,.04,1.12,cx=.46,cy=.40)))]
@shot(79)
def _(d): return Shot(79,d,cam=(Cam(-.04,.03,0,1.10,cx=.5,cy=.5),Cam(.04,-.03,.05,1.10,cx=.5,cy=.46)),env='day',lamps=[],acts=lambda s:[('bg',sky(.52,.72,22,3)),('fg',P(.38,.38,200,Z0,lambda t:44*(1-back(seg(t,.1,.8),1.2)))),('bg',Sw(.05,.85,.10,.12,7,1.3)),('bg',Sw(.95,.92,.08,.10,7,1.2))],gaze=((0,-.4,.0),),post=lambda s:[glint(.345,.35,1.1,30),lambda o,t,c:add_glow(o,W*(.10+.03*t),H*.06,420,(200,235,250),.22+.03*sin(t*2)),birds(.62,.20,0,6)],hairk=1.5)
@shot(80)
def _(d):
    run=lambda t:t/ d
    return Shot(80,d,fg='N',parts=[('run',lambda p:M.sam(p,'run',[(.30,.62),(.29,.45),(.32,.78),(.36,.80)],[(.42,.6),(.22,.6),(.30,.97)],(.21,.38,.42,.93))),('fg',lambda p:np.maximum(np.maximum(fgmask_(p,'S'),M.sam(p,'hr',[(.675,.27),(.66,.30),(.70,.31),(.675,.36)],[(.62,.2),(.75,.2)],(.61,.20,.74,.48))),M.sam(p,'umb',[(.58,.22),(.76,.24),(.66,.15)],[(.82,.6),(.50,.5),(.67,.36),(.68,.6)],(.45,.10,.84,.42))))],cam=(Cam(0,-.06,0,1.12,cx=.55,cy=.42),Cam(0,.03,.05,1.12,cx=.55,cy=.54)),env='day',acts=lambda s:[('run',Mv(lambda t:170-300*run(t),lambda t:-13*abs(sin(pi*2.6*t)),lambda t:.03*sin(pi*2.6*t),(.30,.9))),('run',legs(.31,.66,.92,.12,2.6,.035)),('fg',Mv(None or Z0,Z0,lambda t:.006*sin(t*1.8),(.68,1.))),('bg',Mv(Z0,Z0))],post=lambda s:[rain(.34),wetfloor(.62,.13),drops(.63,.13,.0,10,240,1300,4,6,-pi/2,2.6,life=.7),drops(.72,.14,.9,10,240,1300,4,7,-pi/2,2.6,life=.7),drops(.60,.15,1.9,10,240,1300,4,8,-pi/2,2.6,life=.7),drops(.70,.13,2.8,10,240,1300,4,9,-pi/2,2.6,life=.7),shade(lambda t:1+.5*exp(-max(0,t-2.6)*9)*(t>2.6)*(1 if int((t-2.6)*14)%2==0 else .3))],gaze=((.4,-.6,.0),(.75,0,0)))
@shot(81)
def _(d): return Shot(81,d,fg='S',parts=[('fr',lambda p:np.clip(ss(.41,.49,p.d)*((np.arange(H)[:,None]>.45*H)),0,1))],cam=In(.16,(.48,.42),f=1.05),env='day',acts=lambda s:[('fg',Mv(Z0,lambda t:120*(1-back(seg(t,.25,.85),1.)))),('fg',P(.40,.55,120,Z0,lambda t:-8*abs(sin(t*2.4)))),('fr',P(.13,.56,120,Bk(.7,1.2,14),Z0)),('fr',P(.90,.55,120,Bk(.9,1.4,-12),Z0)),('bg',P(.30,.46,60,Bk(1.2,1.6,-6),Bk(1.2,1.6,-6)))],post=lambda s:[beam(.0,.0,.50,.9,.08,.26,(170,205,225),.10)],lamps=[],gaze=((0,-.5,.2),(.5,.1,0)))
@shot(82)
def _(d): return Shot(82,d,cam=(Cam(0,.05,0,1.10,cx=.44,cy=.5),Cam(0,-.04,.05,1.10,cx=.50,cy=.44)),env='dusk',acts=lambda s:[('bg',sky(.28,.42,16,3)),('fg',P(.40,.90,70,lambda t:6*sin(t*2.2),lambda t:4*sin(t*2.2)))],post=lambda s:[birds(.52,.18,0,8,(70,-10)),lambda o,t,c:add_glow(o,*proj(c,.4,.68*W,.28*H),300,(90,175,250),.20+.02*sin(t*1.7)),leaf(6,.8,3.2,.4,.8,8)],hairk=1.5)
CUT[82]=lambda d:[(wt(82,2,1.2)-.05,(Cam(0,0,0,2.1,cx=.375,cy=.24),Cam(0,0,.08,2.15,cx=.38,cy=.25)))]
@shot(83)
def _(d): return Shot(83,d,cam=In(.12,(.56,.34),f=1.05),env='dusk',say=0,talk_amp=.55,brow=-.015,head_=((.1,.5,-.02,-.05,.06),(.7,.95,0,0,-.03)),gaze=((0,.4,0),(.55,.0,0)),acts=lambda s:[('bg',sky(.45,.6,14,2))],hairk=1.4,post=lambda s:[lambda o,t,c:add_glow(o,W*.08,H*.42,480,(90,175,250),.14+.02*sin(t*1.7))])
@shot(84)
def _(d): return Shot(84,d,fg='N',cam=(Cam(0,0,0,1.10,cx=.5,cy=.55),Cam(0,0,.05,1.12,cx=.5,cy=.5)),env='table',face=False,lamps=[],acts=lambda s:[('bg',P(.32,.66,190,lambda t:26*sin(t*2.6),lambda t:-12*abs(sin(t*2.6)))),('bg',P(.68,.62,190,lambda t:-24*sin(t*2.6+1),lambda t:-12*abs(sin(t*2.6+1)))),('bg',P(.48,.35,150,lambda t:8*sin(t*2.6+2),lambda t:-6*abs(sin(t*2.6+2))))],post=lambda s:[dap(.30,2.6,10,seed=5)])
CUT[84]=lambda d:[(1.45,(Cam(0,0,0,2.1,cx=.33,cy=.62),Cam(0,0,.03,2.1,cx=.345,cy=.60))),(2.9,(Cam(0,0,0,2.1,cx=.60,cy=.52),Cam(0,0,.10,2.2,cx=.63,cy=.50)))]
@shot(85)
def _(d): return Shot(85,d,src=1085,fg=lambda p:M.clean((1-ss(62,88,cv2.GaussianBlur(p.im.astype(f32).mean(2),(0,0),1.)))*(np.abs(np.arange(W)/W-.52)<.115)[None]),cam=In(.34,(.52,.20),f=1.05),env='black',face=False,lamps=[],fgz=(.40,.42),bgz=(.30,.45),acts=lambda s:[('fg',Mv(Tr(3,.6),Z0,lambda t:.012*sin(t*1.1),(.52,1.),lambda t:1+.05*t/d))],post=lambda s:[shade(lambda t:(1-.18*t/d)),shade(lambda t:f32([.94,.97,.98])),fall(0,1,-.1,-3,30,40,1.5,3,(200,215,225),.35,9.)],hh=.002)
@shot(86)
def _(d): return Shot(86,d,cam=In(.08,(.52,.42),f=1.08),env='room',gaze=((0,-.6,.5),(.55,-.7,.2)),head_=((.5,.7,-.03,-.10,.02),),acts=lambda s:[('fg',P(.505,.76,95,lambda t:18*sin(t*8)*(1-ss(1.5,1.8,t)),lambda t:14*cos(t*8)*(1-ss(1.5,1.8,t)))),('fg',P(.42,.55,170,Ez(1.5,2.1,-14),Ez(1.5,2.1,-34))),('bg',Cu(.225,.34,.0,.80,12))],post=lambda s:[glint(.42,.55,2.2,26)],brow=-.02)
@shot(87)
def _(d):
    a,b,c_=1.6,max(2.9,wt(87,6,2.6)),max(4.3,wt(87,11,4.)); s=Shot(87,d,fg='N',env='table',face=False,lamps=[],post=lambda s:[dap(.28,2.6,8,seed=6)],hh=.0016); C=lambda x,y,f,z=0:Cam(0,0,z,f,cx=x,cy=y)
    campath(s,[(0,C(.48,.5,1.05)),(a,C(.45,.5,1.10)),(a+.45,C(.21,.42,2.15)),(b,C(.215,.41,2.25)),(b+.40,C(.50,.46,2.15)),(c_,C(.505,.44,2.25)),(c_+.40,C(.80,.52,2.10)),(d,C(.81,.46,2.6))]); eyesglow(s,[(.516,.384),(.5315,.385)],lambda t:.7*ss(b+.5,b+.9,t),7); eyesglow(s,[(.801,.454),(.830,.454)],lambda t:ss(c_+.5,c_+.8,t),10); return s
@shot(88)
def _(d): return auto_seq([(max(1.5,wt(88,4,1.9)-.1),lambda q:Shot(87,q,fg='N',cam=(Cam(0,0,0,2.0,cx=.215,cy=.45),Cam(0,0,.14,2.3,cx=.225,cy=.40)),env='table',face=False,lamps=[],post=lambda s:[dap(.28,2.6,8,seed=6)])),(0,lambda q:_88(q))],d)
def _88(q):
    s=Shot(88,q,fg='N',cam=(Cam(0,0,0,1.15,cx=.52,cy=.45),Cam(0,0,.30,1.55,cx=.55,cy=.38)),env='table',face=False,lamps=[],post=lambda s:[dap(.28,2.6,8,seed=7)]); eyesglow(s,[(.5625,.348),(.5705,.348)],lambda t:.8*ss(.6,1.1,t),8); return s
@shot(89)
def _(d):
    t1=wt(89,8,2.6); s=Shot(89,d,fg='N',parts=[('sh',lambda p:M.sam(p,'sh',[(.59,.32),(.60,.55),(.55,.62),(.66,.60)],[(.47,.45),(.75,.4),(.50,.7)],(.51,.20,.71,.77)))],cam=(Cam(0,0,0,1.08,cx=.50,cy=.5),Cam(0,0,.05,1.12,cx=.50,cy=.46)),env='table',face=False,lamps=[],z=dict(sh=lambda Z:np.full_like(Z,.62)),bgz=(.60,.64),acts=lambda s:[('sh',Mv(lambda t:-16*ease(seg(t,t1-.2,d)),Z0,None,(.60,.77),lambda t:1+.05*ease(seg(t,t1-.2,d))))],post=lambda s:[dap(.24,2.6,8,seed=8),shade(lambda t:1-.12*ss(t1,d,t))]); eyesglow(s,[(.578,.306),(.606,.306)],lambda t:.35+1.1*ss(t1,t1+.35,t),11); return s
CUT[89]=lambda d:[(wt(89,8,2.6)-.05,(Cam(0,0,0,1.85,cx=.545,cy=.40),Cam(0,0,.14,2.0,cx=.575,cy=.36)))]
@shot(90)
def _(d):
    pl=lambda t:-15*(bump(t,1.45)+bump(t,2.0)); return Shot(90,d,fg=lambda p:M.sam(p,'fg',[(.05,.64),(.15,.62),(.28,.66),(.42,.52),(.52,.46),(.50,.60),(.10,.72)],[(.7,.55),(.6,.8),(.3,.2),(.62,.54)],(0,.38,.60,.96)),cam=(Cam(-.02,0,0,1.10,cx=.45,cy=.5),Cam(.02,0,.06,1.16,cx=.60,cy=.54)),env='room',face=False,lamps=[],hairk=0,acts=lambda s:[('fg',Mv(lambda t:-150*(1-ease(seg(t,.25,.95)))+pl(t),lambda t:4*sin(t*2)))],post=lambda s:[fall(.60,.85,.42,1.45,18,120,2.,4,(120,150,175),.6,1.4)])
def bump(t,a,w=.10): return ss(a,a+w,t)*(1-ss(a+w,a+2.4*w,t))
@shot(91)
def _(d): return Shot(91,d,cam=In(.10,(.50,.36),f=1.06),env='room',gaze=((0,-.5,.1),(.7,-.6,.1)),head_=((0,.01,0,.12,0),(.10,.35,0,-.12,0)),acts=lambda s:[('fg',P(.40,.33,200,Tr(3.4,8),Su(Tr(3.4,7),lambda t:80*(1-back(seg(t,.3,1.1),1.1))))),('bg',Cu(.12,.19,.1,.70,12))],body=1.5,post=lambda s:[flash(d-.45,.34,(230,225,150),8)])
@shot(92)
def _(d): return Shot(92,d,fg='N',cam=In(.10,(.52,.56),f=1.06),env='table',face=False,lamps=[],teal=lambda t:.03+1.75*ss(.25,.55,t)*(1-ss(.9,1.7,t)))
@shot(93)
def _(d): return Shot(93,d,cam=In(.10,(.55,.40),f=1.05),env='room',gaze=((0,-.4,.7),),blinks=[.7],acts=lambda s:[('fg',P(.60,.83,70,Z0,lambda t:-9*bump(t,.75,.16)))])
@shot(94)
def _(d):
    def im(p):
        m=np.zeros((H,W),f32); m[int(.655*H):,int(.262*W):int(.642*W)]=1; from prep import lama; return lama(p.im.copy(),m)
    t0=wt(94,6,4.2)-.3; s=Shot(94,d,fg='N',imfn=im,cam=(Cam(0,-.02,0,1.10,cx=.46,cy=.40),Cam(0,.0,.05,1.12,cx=.46,cy=.48)),env='table',face=False,lamps=[],hh=.0016); needle(s,'bg',.436,.327,136,lambda t:.05*sin(t*31)*ss(.4,.9,t)+.12*noise1(t*3)*ss(.4,.9,t)); ln=lambda t:.012*seg(t,t0-.5,t0)+.16*ease(seg(t,t0,t0+.7))+.16*ease(seg(t,t0+.95,t0+1.6))+.30*ease(seg(t,t0+1.8,d+.6)); eject(s,'bg',(.276,.648),(.624,.645),(.0,.85),ln,undeveloped(1000,1250,.22)); s.L['bg'].df=Def().add(Mv(lambda t:1.2*sin(t*48)*ss(t0-.6,t0-.3,t))); return s
CUT[94]=lambda d:[(1.35,(Cam(0,0,0,1.9,cx=.436,cy=.33),Cam(0,0,.05,1.95,cx=.436,cy=.33))),(wt(94,6,4.2)-.5,(Cam(0,0,0,1.25,cx=.45,cy=.68),Cam(0,.02,.08,1.32,cx=.45,cy=.72)))]
@shot(95)
def _(d): return Shot(95,d,cam=In(.16,(.55,.40),f=1.05),env='room',brow=lambda t:.05*ss(.7,1.,t),gaze=((0,-.4,.5),(.6,-.2,.1)),head_=((.3,.45,0,.03,-.08),),acts=lambda s:[('fg',P(.40,.72,140,Tr(3.2,8),lambda t:50*(1-back(seg(t,0,.45),1.2))+Tr(3,9)(t)))],blinks=[])
@shot(96)
def _(d):
    t1=wt(96,2,1.0); s=Shot(96,d,fg='N',cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.06,1.12,cx=.50,cy=.46)),env='table',face=False,lamps=[],bgz=(.60,.64),post=lambda s:[dap(.24,2.6,8,seed=9)]); eyesglow(s,[(.672,.297),(.691,.297)],lambda t:.35*ss(3.,4.,t)*(.6+.4*sin(t*2)),7); return s
CUT[96]=lambda d:[(2.35,(Cam(0,0,0,1.55,cx=.58,cy=.42),Cam(0,0,.10,1.62,cx=.585,cy=.38))),(wt(96,8,3.6),(Cam(0,0,0,2.5,cx=.59,cy=.30),Cam(0,0,.10,2.6,cx=.59,cy=.30)))]
@shot(97)
def _(d):
    s=Shot(97,d,fg='L',cam=In(.12,(.30,.40),f=1.05),env='black',face=False,lamps=[],fgz=(.60,.70),bgz=(.40,.56),acts=lambda s:[('fg',Ro(.28,.62,lambda t:-.030*ease(seg(t,2.6,5.2)),.50,.66)),('fg',breath(800,4,3.6))],hairk=0); m=M.poly(s.p,'gls',[(.185,.375),(.40,.375),(.395,.48),(.31,.49),(.29,.42),(.28,.49),(.20,.48)]); paint(s,'fg',sweep(m*(s.L['fg'].tex[...,3]>100),3.2,4.6,.8,.03)); eyesglow(s,[(.618,.466),(.648,.466)],lambda t:.55*ss(3.6,4.6,t)*(.7+.3*sin(t*2.4)),9); return s
CUT[97]=lambda d:[(wt(97,7,2.4)-.1,(Cam(0,0,0,1.85,cx=.285,cy=.40),Cam(0,0,.10,1.95,cx=.285,cy=.40))),(4.7,(Cam(0,0,0,1.12,cx=.45,cy=.46),Cam(0,0,.14,1.20,cx=.60,cy=.47)))]
def reflect(d,f0=1.45,f1=1.6,t_in=.1):
    s=Shot(66,d,fg='N',cam=(Cam(0,0,0,f0,cx=.47,cy=.46),Cam(0,0,.05,f1,cx=.47,cy=.42)),env='room',face=False,acts=lambda s:[('bg',Cu(.61,.735,.05,.93,14))],post=lambda s:[shade(lambda t:.88)]); im=s.p.im.astype(f32); g=(im[...,0]>im[...,2]*.98)&(im.mean(2)<120); X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H); m=cv2.GaussianBlur((g&(X>.31)&(X<.625)&(Y>.15)&(Y<.86)).astype(f32),(0,0),1.); sp=sprite(108,flip=True,x0=.10,x1=1.,y1=.80); k=.40; sp=cv2.resize(sp,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    put(s,'bg',sp,lambda t:(.300*W+3*noise1(t*.8),.245*H+4*sin(t*1.9),1.,.44*ss(t_in,t_in+.8,t)),m,lambda c:c*f32([1.05,.92,.80])); return s
@shot(98)
def _(d): return auto_seq([(wt(98,4,2.2)-.08,lambda q:Shot(93,q,cam=In(.08,(.58,.34),f=1.35),env='room',blinks=[],gaze=((0,-.3,.4),(.45,.65,.0)),body=.35,brow=.03,hairk=.5)),(0,lambda q:reflect(q))],d)
@shot(99)
def _(d): return auto_seq([(wt(99,6,2.4)-.08,lambda q:reflect(q,2.0,2.2,-2)),(0,lambda q:Shot(99,q,src=1099,fg='N',cam=(Cam(0,0,0,1.10,cx=.55,cy=.5),Cam(0,0,.20,1.5,cx=.64,cy=.54)),env='room',face=False,lamps=[],acts=lambda s:[],post=lambda s:[glint(.72,.545,.9,16),dap(.22,2.6,7,seed=1)]))],d)
@shot(100)
def _(d): return Shot(100,d,cam=(Cam(0,0,0,1.06,cx=.55,cy=.5),Cam(0,0,.14,1.16,cx=.46,cy=.55)),env='room',acts=lambda s:[('fg',P(.43,.58,190,Su(Tr(4.4,9),Ez(.2,1.6,-34)),Su(Tr(4,8.3),Ez(.2,1.6,-16)))),('bg',Cu(.20,.31,.0,.72,12))],gaze=((0,-.3,.6),))
@shot(101)
def _(d):
    t1=wt(101,13,5.6); return Shot(101,d,fg='N',cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.10,1.14,cx=.52,cy=.46)),env='table',face=False,lamps=[],bgz=(.60,.64),teal=lambda t:.0+1.5*ss(t1-.6,t1+.3,t)*(.92+.08*sin(t*3)),post=lambda s:[dap(.22,2.6,8,seed=3)])
CUT[101]=lambda d:[(wt(101,8,2.9)-.1,(Cam(0,0,0,1.65,cx=.50,cy=.44),Cam(0,0,.08,1.72,cx=.50,cy=.43))),(wt(101,12,5.2)-.1,(Cam(0,0,0,2.4,cx=.565,cy=.41),Cam(0,0,.16,2.6,cx=.565,cy=.41)))]
def sun102(q,cam,t0=.9,t1=1.7):
    s=Shot(102,q,cam=cam,env='black',lamps=[],face=False,teal=lambda t:.1+1.1*ss(.1,.7,t)+.08*sin(t*3),acts=lambda s:[('fg',breath(900,4,3.4))]); [sunrise(s,nm,.612,.742,.445,.5745,t0,t1) for nm in('bg','fg')]; return s
@shot(102)
def _(d): return sun102(d,In(.12,(.62,.52),f=1.05),wt(102,4,1.1),wt(102,4,1.1)+.9)
@shot(103)
def _(d):
    c=1.05
    def b(q):
        s=Shot(103,q,fg='N',parts=[('hd',lambda p:M.sam(p,'hd',[(.85,.60),(.75,.50),(.92,.80),(.78,.60)],[(.60,.60),(.9,.2),(.70,.75)],(.68,.33,1.,1.)))],cam=(Cam(0,0,0,1.65,cx=.51,cy=.55),Cam(0,0,.02,1.06,cx=.5,cy=.5)),env='table',face=False,lamps=[],teal=None,acts=lambda s:[('hd',Mv(lambda t:120*(1-ease(seg(t,.6,1.4)))+Os(3,.5)(t),lambda t:40*(1-ease(seg(t,.6,1.4)))+Os(3,.7)(t)))]); m=M.poly(s.p,'cam',[(.235,.55),(.24,.36),(.33,.20),(.50,.15),(.66,.25),(.72,.42),(.73,.72),(.34,.88)]); paint(s,'bg',sweep(m,1.3,2.6,.8,.05)); s.post.append(glint(.50,.52,2.4,24)); return s
    return auto_seq([(c,lambda q:sun102(q,(Cam(0,0,0,2.0,cx=.67,cy=.52),Cam(0,0,.08,2.2,cx=.672,cy=.53)),-2,-1)),(0,b,.35)],d)
@shot(104)
def _(d): return Shot(104,d,cam=In(.06,(.52,.45),f=1.06),env='room',gaze=((0,-.6,.5),(.5,.35,.6)),head_=((.45,.65,.0,.12,.0),),blinks=[.82],acts=lambda s:[('fg',P(.42,.66,150,Tr(3,5),lambda t:-10*ease(seg(t,0,.5)))),('fg',P(.58,.86,130,Tr(2,5),Ez(.8,1.3,-14)))])
@shot(105)
def _(d): return Shot(105,d,cam=In(.12,(.52,.55),f=1.06),env='room',gaze=((0,-.3,.4),),acts=lambda s:[('fg',Ro(.90,.95,lambda t:.05*(1-ease(seg(t,0,1.4))),.55,.95)),('fg',P(.58,.80,130,lambda t:70*(1-ease(seg(t,.8,1.9))),lambda t:-26*(1-ease(seg(t,.8,1.9))))),('bg',Cu(.15,.27,.0,.68,12))],teal=lambda t:0.) 
@shot(106)
def _(d): return keyshot(d,(Cam(0,0,0,1.10,cx=.42,cy=.5),Cam(0,0,.06,1.14,cx=.38,cy=.5)),.55,1.15)
def keyshot(d,cam,a,b,am=.55,stuck=False,src=106,at=(.335,.515),teal=None,**k):
    tw=(lambda t:-am*ease(seg(t,a,b))+am*.25*ease(seg(t,b+.25,b+.6))) if not stuck else (lambda t:.07*noise1(t*9)+.10*(bump(t,.6,.35)+bump(t,1.7,.4)+bump(t,2.9,.45)))
    s=Shot(src,d,fg='N',cam=cam,env='table',face=False,lamps=[],teal=teal,acts=lambda s:[('bg',Rl(at[0],at[1],175,tw)),('bg',Mv(Tr(1.4,3),Tr(1.4,2.6)))],**k); return s
@shot(107)
def _(d): return keyshot(d,(Cam(0,0,0,1.70,cx=.36,cy=.52),Cam(0,0,.12,1.85,cx=.345,cy=.52)),1.7,2.35)
@shot(108)
def _(d): return zoomjolt(Shot(108,d,cam=In(.10,(.55,.38),f=1.08),env='room',blinks=[],brow=.05,mouthk=lambda t:1+.4*ss(.1,.35,t),gaze=((0,-.4,.4),(.25,0,0)),post=lambda s:[lines_(.57,.42,.0,.45,26,5,.22,.62)]),.08,.12,.02)
@shot(109)
def _(d):
    w=shade(lambda t:f32([.72,.95,1.16])); a=max(1.4,wt(109,5,2.2)-.35)
    return auto_seq([(a,lambda q:Shot(25,q,cam=In(.08,(.62,.33),f=1.55),env='shop',lamps=[],head_=((.2,.5,.0,.0,.07),),post=lambda s:[w,flash(0,.55,(150,210,245),3.)])),(max(1.2,wt(109,8,3.6)-a),lambda q:Shot(39,q,fg='N',cam=In(.12,(.42,.50),f=1.30),env='shop',face=False,lamps=[],post=lambda s:[w])),(0,lambda q:Shot(108,q,cam=In(.12,(.55,.40),f=1.02),env='room',blinks=[],gaze=((0,-.3,.7),(.5,.1,0)),post=lambda s:[shade(lambda t:f32([1.02,1.,.93])),flash(0,.35,(200,215,225),5.)],head_=((.4,.7,.0,.0,-.04),)))],d)
@shot(110)
def _(d): return Shot(110,d,fg=lambda p:M.sam(p,'fg',[(.63,.18),(.63,.62),(.80,.70),(.62,.90),(.66,.35)],[(.25,.75),(.45,.60),(.9,.4),(.4,.95)],(.47,.02,.97,1.)),cam=Out(.12,(.42,.55),f=1.06),env='room',teal=lambda t:.02+1.35*ease(seg(t,wt(110,3,1.2),wt(110,3,1.2)+1.5))+.10*sin(t*3)*ss(2,3,t),blinks=[2.4],brow=.03,gaze=((0,-.5,.5),),head_=((.35,.5,0,.04,-.06),),post=lambda s:[lambda o,t,c:o*(1-(1-f32([.98,.95,.80]))*ss(1.4,3.2,t))])
@shot(111)
def _(d):
    a=3.2; t0=max(1.6,min(wt(111,17,7.)-a-.3,d-a-2.5))
    def one(q):
        s=Shot(96,q,fg='N',cam=(Cam(0,0,0,1.10,cx=.50,cy=.50),Cam(0,0,.12,1.22,cx=.52,cy=.52)),env='table',face=False,lamps=[],bgz=(.60,.64)); inphoto(s,[(.256,.14),(.728,.062),(.755,.755),(.285,.80)],ripple(9,.4,9.)); s.post.append(lambda o,t,c:add_glow(o,*proj(c,.62,.51*W,.45*H),420,TEAL,.13*ss(.5,1.5,t)*(1+.3*sin(t*4)))); return s
    return auto_seq([(a,one),(0,lambda q:strips.strip('p6',[('AARAV',t0)],q,hold=1.1,cam=(Cam(0,-.05,0,1.08,cx=.5,cy=.45),Cam(0,.0,.06,1.08,cx=.5,cy=.58))))],d)
@shot(112)
def _(d): return Shot(112,d,cam=In(.08,(.52,.55),f=1.04),env='room',say=0,talk_amp=.8,blinks=[],gaze=((0,-.1,.5),),body=.6)
@shot(113)
def _(d):
    t0=1.5; return strips.strip('p6',[('AARAV',-9),('THE SECOND ARTIFACT',t0),('IS NOT A CAMERA.',t0+1.35)],d,hold=1.2,cam=(Cam(-.02,0,0,1.12,cx=.46,cy=.62),Cam(.02,0,.03,1.12,cx=.54,cy=.62)))
@shot(114)
def _(d): return keyshot(d,(Cam(-.01,0,0,1.10,cx=.40,cy=.52),Cam(.01,0,.10,1.16,cx=.36,cy=.55)),0,1,stuck=True,src=114,at=(.33,.60),teal=lambda t:1.05+.25*noise1(t*6),hh=.0042)
CUT[114]=lambda d:[(2.5,(Cam(0,0,0,1.75,cx=.34,cy=.60),Cam(0,0,.08,1.8,cx=.34,cy=.60)))]
def dial(d,ang,cam,roll=None,**k):
    s=Shot(115,d,fg='N',cam=cam,env='table',face=False,lamps=[],post=lambda s:[lambda o,t,c:add_glow(o,W*1.02,H*.95,620,TEAL,.16+.05*noise1(t*4))],**k); needle(s,'bg',.417,.668,272,ang,back=.20,w=.12); 
    if roll:
        oc=s.camera
        def cm(t): c=oc(t); c.r+=roll(t); return s.keep(c)
        s.camera=cm
    return s
@shot(115)
def _(d):
    def ang(t):
        if t<.8: return .03*sin(t*40)*ss(.2,.6,t)
        q=t-.8; n=int(q/.42); u=q/.42-n; return (n+back(min(1,u*2.2),2.))*pi/6*(1+.0*n)
    return dial(d,ang,(Cam(0,0,0,1.06,cx=.45,cy=.55),Cam(0,0,.14,1.12,cx=.43,cy=.62)))
CUT[115]=lambda d:[(2.4,(Cam(0,0,0,1.55,cx=.417,cy=.62),Cam(0,0,.10,1.62,cx=.417,cy=.62)))]
@shot(116)
def _(d): return dial(d,lambda t:2*pi*(6*seg(t,0,1.35)**1.5) if t<1.35 else .10*spring(t-1.35,6,7),(Cam(0,0,0,1.6,cx=.417,cy=.63),Cam(0,0,.10,1.75,cx=.417,cy=.63)),lambda t:.10*(1-ease(seg(t,0,1.35))))
@shot(117)
def _(d):
    t0=wt(117,7,2.0); ln=lambda t:1-ease(seg(t,t0,t0+1.2)); s=Shot(117,d,fg='P',parts=[('ph',lambda p:M.poly(p,'ph',[(.700,.830),(.846,.785),(.925,.890),(.790,.940)],1.)),('cam',lambda p:M.sam(p,'cam',[(.72,.60),(.78,.65),(.63,.68),(.70,.78)],[(.80,.88),(.5,.9),(.95,.7)],(.57,.42,.88,.87)))],cam=In(.08,(.52,.50),f=1.06),env='room',teal=lambda t:.9+.2*sin(t*3)+.6*exp(-((t-t0)/.4)**2),acts=lambda s:[('ph',Mv(lambda t:-150*ln(t),lambda t:-105*ln(t),None,(.8,.9),lambda t:1-.12*ln(t))),('fg',Mv(lambda t:-30*ease(seg(t,.2,1.2)),lambda t:-6*abs(sin(t*5))*(1-ss(.9,1.2,t)))),('fg',P(.27,.38,70,Tr(3.4,8),Tr(3,8))),('fg',P(.54,.33,70,Tr(3.4,7),Tr(3,9)))],gaze=((0,.6,.6),),brow=.04,body=1.5); layfade(s,'ph',lambda t:ss(t0-.02,t0+.12,t)); return s
CUT[117]=lambda d:[(wt(117,7,2.0)-.15,(Cam(0,0,0,1.75,cx=.76,cy=.74),Cam(0,0,.05,1.8,cx=.78,cy=.76)))]
@shot(118)
def _(d): return Shot(118,d,fg='N',cam=In(.22,(.50,.46),f=1.05),env='table',face=False,lamps=[],bgz=(.60,.64),post=lambda s:[dap(.24,2.6,8,seed=4),fall(.25,.75,.10,-2,26,60,1.6,5,(150,180,200),.4,9.),glint(.56,.41,1.2,12,.62),glint(.655,.40,1.4,12,.62)])
@shot(119)
def _(d):
    a=wt(119,7,2.2)-.6; b=wt(119,10,4.8)-.45; e=lambda t,x:ease(seg(t,x,x+.75)); X=lambda t:560*(1-e(t,a))-275*e(t,a)*(1-e(t,b)); Y=lambda t:330*(1-e(t,a))-190*e(t,a)*(1-e(t,b))
    s=Shot(119,d,fg='N',parts=[('hd',lambda p:M.sam(p,'hd',[(.75,.52),(.68,.46),(.90,.65),(.80,.70),(.73,.86)],[(.5,.7),(.4,.4),(.72,.95)],(.625,.38,1.,1.)))],cam=(Cam(0,0,0,1.10,cx=.48,cy=.46),Cam(0,0,.05,1.14,cx=.50,cy=.5)),env='table',face=False,lamps=[],bgz=(.60,.64),fgz=(.7,.72),acts=lambda s:[('hd',Mv(lambda t:X(t)+Tr(2,1.2)(t),lambda t:Y(t)+Tr(2,1.)(t)))],post=lambda s:[dap(.20,2.6,8,seed=2)]); s.post+=[lambda o,t,c:add_glow(o,*proj(c,.62,.50*W,.33*H),130,TEAL,.22*ss(a+.6,a+1.,t)*(1-ss(b,b+.5,t))),lambda o,t,c:add_glow(add_glow(o,*proj(c,.62,.455*W,.56*H),90,TEAL,.24*ss(b+.6,b+1.,t)),*proj(c,.62,.59*W,.525*H),90,TEAL,.24*ss(b+.6,b+1.,t))]; return s
CUT[119]=lambda d:[(wt(119,7,2.2)-.65,(Cam(0,0,0,1.65,cx=.50,cy=.36),Cam(0,0,.05,1.68,cx=.50,cy=.36))),(wt(119,10,4.8)-.5,(Cam(0,0,0,1.65,cx=.53,cy=.50),Cam(0,0,.08,1.72,cx=.53,cy=.53)))]
@shot(120)
def _(d): return strips.strip('wall',[('WHEN THE TWO ARTIFACTS MEET,',.9),('THE HIDDEN DOOR WILL OPEN.',3.0)],d,hold=1.1,cam=(Cam(-.02,-.03,0,1.10,cx=.47,cy=.52),Cam(.02,0,.03,1.10,cx=.53,cy=.62)))
@shot(121)
def _(d): return Shot(121,d,cam=(Cam(-.04,0,0,1.08,cx=.48,cy=.46),Cam(.04,0,.14,1.12,cx=.44,cy=.44)),env='dark',teal=lambda t:1+.22*sin(t*2.4),fog=None,acts=lambda s:[('bg',Cu(.12,.22,.0,.68,12)),('fg',Ro(.80,.95,Ez(.4,2.6,-.03),.5,.95))],blinks=[1.7],post=lambda s:[beam(.36,.62,.62,.40,.02,.10,(150,140,30),.13)])
@shot(122)
def _(d): return Shot(122,d,fg='S',cam=(Cam(0,.05,0,1.06,cx=.5,cy=.55),Cam(0,-.04,.02,1.10,cx=.52,cy=.45)),env='dark',fog=None,face=False,teal=lambda t:1+.16*sin(t*2.2),acts=lambda s:[('bg',Sc(.635,.30,.22,.34,lambda t:1+.10*ease(seg(t,.2,d))+.012*sin(t*2.2),.25))],post=lambda s:[shade(lambda t:1+.05*sin(t*2.2))])
