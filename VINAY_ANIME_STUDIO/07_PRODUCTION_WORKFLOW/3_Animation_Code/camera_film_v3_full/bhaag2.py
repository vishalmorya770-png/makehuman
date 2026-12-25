"""kahani ke shot, hissa 2: line 75 se 146"""
import bhaag1 as b1
from bhaag1 import *
S2=[]
def A(t,f,tr=''):S2.append([round(t,3),f,tr])
kohra=FOG(.35,y=.78,col=(150,140,130))
N1L=lambda t:1-.6*(sin(t*41)>.6)*(sin(t*7.7)>.3)
# 75 subah
A(K(75,None,-.12),sc('P4',(.40,.56,.70),(.50,.56,.66),CHAAL('daud',.22,.92,.42,x2=.62,hz=1.55),day,TINT((1.06,1.0,.94),.85)),'black')
A(K(75,'उसी'),sc('B5',(.40,.54,.72),(.44,.54,.60),O('peeth',.36,1.42,.98,y2=1.46,h2=1.02,shadow=0,breathe=9,wind=0),kohra),'whip')
A(K(75,'लेकिन',-.05),sc('B5',(.44,.48,.40),(.445,.50,.30),FOG(.2,y=.9,col=(150,140,130)),VIG(.4)),'zoom')
# 76 taala
A(K(76,None,-.08),sc('B5',(.448,.520,.17),(.448,.520,.12),VIG(.55),DUST(.25)),'fade')
A(K(76,'जो',-.05),sh('B5',(.40,.40,.42),(.40,.40,.38),F('uljhan2',.52,.50,.98,dh=.05,look=lambda t:-6+11*s(.8,.9,t),open_=0.,blink=lambda t:hits(t,.6,1.)),kohra,blur=8),'')
# 77
A(K(77,None,-.10),sc('B5',(.74,.56,.52),(.76,.56,.48),O('chai',.86,1.02,.46,v=True,flip=True,shadow=0),CHAAL('chalS',.52,.96,.50,x2=.62,hz=.95),kohra) if 0 else sc('B5',(.72,.58,.55),(.74,.58,.50),O('chai',.875,1.10,.62,v=True,flip=True,shadow=0),CHAAL('chalS',.50,.965,.54,x2=.64,hz=.95,stop=1.3),kohra),'whip')
A(K(77,'"भैया,',-.05),sh('B5',(.60,.42,.40),(.60,.42,.37),F('baat',.46,.46,.68,dh=.04,talk=True,flip=True,pins=[(420,1500,260,18,12,1.1,0)]),kohra,blur=7),'')
A(K(77,'वो',-.05),sh('B5',(.60,.42,.36),(.60,.42,.33),F('baat',.46,.48,.86,dh=.05,talk=True,flip=True),kohra,blur=8),'')
# 78
A(K(78,None,-.06),sh('B5',(.88,.44,.40),(.86,.44,.37),F('chai',.54,.46,.62,dh=.04,open_=.1,flip=True,look=4,blink=lambda t:hits(t,.7,1.),pins=[(1000,2050,260,6,10,.8,0)]),kohra,blur=7),'')
A(K(78,'"कौन',-.05),sh('B5',(.88,.44,.36),(.86,.44,.33),F('chai',.52,.48,.76,dh=.05,talk=True,flip=True),kohra,blur=8),'')
A(K(78,'ये',-.04),sh('B5',(.88,.44,.32),(.86,.44,.29),F('chai',.52,.50,.94,dh=.05,talk=True,flip=True,blink=0.),kohra,VIG(.35),blur=9,dim=.85),'')
A(K(78,'सालों'),sh('B5',(.50,.42,.40),(.50,.42,.36),F('shock2',.50,.48,.76,dh=.10,open_=lambda t:.3+.7*s(.3,.8,t),blink=0.,look=lambda t:3*sin(t*11)),kohra,VIG(.4),blur=8,dim=.85),'zoom')
# 79 zameen khiski
def khisak(t,u,T_):
    im,_=place('B5',t,u,(.46,.50,.30),(.46,.50,.86),4+6*u,.75,None);im=TINT((1.05,.92,.86),.6)(im,t,u,T_,'');return VIG(.6)(F('khauf',.50,.47,lambda t:.80-.10*0,dh=-.16,blink=0.,shake=lambda t:1.+1.5*u,open_=.8,wind=12,look=lambda t:2*sin(t*31))(im,t,u,T_,'B5'),t,u,T_,'')
khisak.key='B5'
A(K(79,None,-.05),khisak,'')
A(K(79,'जमीन',-.05),CUT('khauf',1.62,base=sh('B5',(.46,.50,.5),(.46,.50,.5),blur=12,dim=.4),open_=1.,fy=.565,hh=490,sweat=0.,tilt=.05,side_=-1,look=lambda t:2*sin(t*35),**neela),'zoom')
# 80
A(K(80,None,.0),sc('B5',(.62,.46,.44),(.64,.46,.36),O('peeth',.60,1.60,1.30,v=False,shadow=0,breathe=8,y2=1.64,h2=1.36),VIG(.4),kohra),'')
A(K(80,'सबसे',-.04),sc('B6',(.60,.42,.62),(.42,.52,.52),DUST(.7,vx=.05,col=(190,190,185)),VIG(.5)),'black')
A(K(80,'धूल'),sc('B6',(.30,.68,.36),(.40,.70,.32),DUST(.8,vx=.05,col=(190,190,185)),VIG(.5)),'')
# 81
A(K(81,None,-.05),sc('B6',(.50,.68,.44),(.50,.71,.30),DUST(.6,vx=.04,col=(190,190,185)),VIG(.55)),'')
A(K(81,'ठीक',-.05),sc('B6',(.50,.62,.46),(.50,.62,.40),O('cam3',.50,.745,.25,v=True,breathe=0,shadow=0,a=lambda t:.55*s(.1,.6,t)*(1-s(1.1,1.6,t)),lit='teal'),DUST(.6,vx=.04,col=(190,190,185)),VIG(.55)),'fade')
# 82
A(K(82,None,-.10),sc('B2',(.52,.60,.66),(.52,.62,.60),CAMB(.55,lambda t:0 if 0 else .85,.30,v=True,ang=pi,shadow=.6) if 0 else CAMB(.55,.85,.30,v=True,ang=pi,shadow=.6),O('pahunch',lambda t:.80+.34*s(.5,1.3,t),lambda t:.74-.02*s(.5,1.2,t),.42,shadow=0,breathe=0),ngt),'fade')
A(K(82,'उससे',-.05),sc('B1',(.46,.55,.88),(.44,.55,.80),O('cam3',.125,.590,.105,v=True,breathe=0,shadow=.3,lit='B1'),CHAAL('chalS',.52,.95,.60,x2=.66,hz=.8,stop=1.2) if 0 else O('dekh',lambda t:.50+.16*s(.1,1.1,t),.95,.60,v=True,refl=.2,breathe=5,rot=lambda t:-.03*sin(pi*s(.1,1.1,t))),PARDA1,ngt),'whip')
A(K(82,'लेकिन',-.05),sh('B1',(.60,.42,.40),(.60,.42,.37),F('dar',.50,.50,.90,dh=.06,shake=.7,look=lambda t:-8,blink=lambda t:hits(t,.6,1.)),VIG(.4),blur=7,dim=.85),'')
A(K(82,'अपने'),lambda t,u,T_:SHOT(.95)(FLASH(1.0,.3)(jaagB(t+.3,u,T_,k0=.92,k1=1.02),t,u,T_,''),t,u,T_,''),'zoom')
# 83
S3L=lambda a,b_=0.,c=0.:[('अकेले आना।',104,390,1225,a),('खतरा वो नहीं है।',104,1180,1225,b_),('इस तस्वीर पर भरोसा मत करना।',100,830,1378,c)]
A(K(83,None,-.10),RH(.50,.52,.70,.78,cf=CF('st',dev=lambda t:.1+1.*s(.0,1.,t))),'flash')
A(K(83,'और',-.04),RH(.42,1.02,1.12,1.22,cf=CF('st',lines=S3L(lambda t:1.1*s(.7,2.0,t)))),'')
# 84
A(K(84,None,-.10),RH(.51,1.06,1.03,1.09,cf=CF('st',lines=S3L(1.1,lambda t:1.1*s(.8,2.3,t)))),'')
# 85
A(K(85,None,-.08),sh('B1',(.60,.42,.42),(.60,.42,.40),F('shant',.50,.44,.62,dh=.03,blink=lambda t:s(.2,.4,t)*(1-s(1.0,1.15,t)),looky=lambda t:3*s(1.1,1.3,t),breath=1.4,pins=[(800,1500,400,0,16,.6,0)]),BREATH(.52,.60,.05,.02,.55,1.1,24,120,.25),ngt,blur=6),'')
A(K(85,'यानी',-.05),sh('B9',(.50,.42,.50),(.50,.42,.44),F('aaravU',.50,.46,.62,dh=.05,lit='B9',look=lambda t:3*s(.4,.5,t),blink=lambda t:hits(t,.7,1.)),DUST(.2,col=(210,190,150)),blur=7),'fade')
# 86
A(K(86,None,-.08),RH(.50,1.10,1.06,1.10,cf=CF('st',lines=S3L(1.1,1.1,lambda t:.25*s(.8,1.9,t)))),'')
A(K(86,'"इस',-.05),RH(.50,1.18,1.05,1.11,cf=CF('st',lines=S3L(1.1,1.1,lambda t:.25+.9*s(.0,1.7,t))),trem=1.6),'')
A(K(86,'भरोसा',.25),sh('B1',(.60,.42,.38),(.60,.42,.33),F('shock2',.50,.48,.84,dh=.10,open_=.8,blink=0.,shake=1.,look=lambda t:2*sin(t*21)),VIG(.45),blur=8,dim=.8),'zoom')
# 87 do sach
lalA=lambda k=1.:sh(blk((14,10,26),(40,22,86)),None,None,F('aaravM',.27,.50,.92,dh=.05,lit='red',dark=.12,nod=.2,open_=0.),GLINT('aaravM',.27,.50,.92,lensM,lambda t:.15+.9*np.exp(-((t-.6)/.16)**2)),VIG(.5))
nilC=sh('B12',(.5,.45,.5),(.5,.45,.46),F('chhayaP',.74,.42,.82,dh=.06,lit='shadow',nod=.6),VIG(.5),blur=10,dim=.55)
A(K(87,None,-.10),DOFAAD(lalA(),lambda t,u,T_:np.zeros((H,W,3),f32)+f32([10,8,10]),k=.52,tilt=-.10),'glitch')
A(K(87,'और',-.05),DOFAAD(lalA(),nilC,k=.52,tilt=-.10,open2=.35),'')
A(K(87,'फिर',.15),sh('B1',(.60,.42,.40),(.60,.42,.35),F('uljhan2',.50,.50,1.0,dh=.08,look=lambda t:-8+16*s(.5,.6,t)-8*s(1.2,1.3,t),open_=0.,shake=.4),VIG(.5),blur=8,dim=.7),'black')
# 88
A(K(88,None,-.10),RH(.50,.50,1.0,1.12,cf=CF('st',lines=S3L(1.1,1.1,1.1)),trem=.6),'fade')
A(K(88,'इसलिए',-.05),sc('B12',(.46,.58,.76),(.48,.58,.64),O('peeth',.46,.96,lambda t:.52-.03*t,v=True,warp=QP(.95),refl=.35),FOG(.45,y=.74),VIG(.4)),'whip')
A(K(88,'वहां'),sc('N1',(.50,.52,.90),(.50,.53,.74),O('peeth',.47,.90,lambda t:.42-.035*t,v=True,warp=QP(.95),refl=.45),FOG(.5,y=.70),ngt,lamp=N1L),'black')
# 89 ghadi
gh47=lambda t:11*60+47
def gh(t,u,T_,w0=.150,w1=.118):return CLOCK(t,u,T_,w0,w1,mm=lambda q:11*60+47-.14*np.exp(-((q*1.02)%1.)*14)*sin(((q*1.02)%1.)*60)*.5,lampf=N1L)
gh.key='N2'
A(K(89,None,-.10),sc('N2',(.40,.44,.70),(.38,.36,.44),FOG(.3,y=.9),VIG(.35)),'fade')
A(K(89,'ग्यारह',-.05),gh,'zoom')
# 90
A(K(90,None,-.06),lambda t,u,T_:jaagB(t+.05,u,T_,bg='N2',at=.45,k0=.80,k1=.90),'black')
A(K(90,'और',-.05),CAMHAND(1279,1010,.98,1.10,lambda t:.10*(t>.1)+.16*s(.2,.32,t)+.18*s(.5,.62,t)+.22*s(.8,.92,t),bg=('N1',(.55,.46,.40)),key='N1',cf=CF('st2',dev=.15)),'')
# 91
A(K(91,None,-.10),NH(.50,.52,.74,.82,cf=CF('st2',dev=lambda t:.1+1.*s(.0,.9,t))),'flash')
A(K(91,'आखिरी',-.05),NH(.52,.66,1.5,2.1,cf=CF('st2'),trem=1.1),'')
A(K(91,'आदमी',-.35),NH(.528,.665,4.0,4.6,cf=CF('st2'),trem=1.3),'glitch')
# 92 sir uthata hai
A(K(92,None,-.40),sh('N1',(.62,.42,.42),(.62,.42,.37),F('photo',.50,lambda t:.40-.02*s(1.0,2.0,t),.62,dh=.07,rot=lambda t:.05*(1-s(.9,2.1,t)),looky=lambda t:8*(1-s(1.0,2.0,t)),look=0,blink=lambda t:.35*(1-s(1.0,2.0,t)),shake=.6,open_=.6),mist(.3,y=.85),ngt,blur=7,dim=.85),'black')
# 93
def saamne(t,u,T_):
    k=[.62,.40,.24][int(t>.95)+int(t>1.30)] if t<9 else .24
    return sc('N1',(.52,.60,k),(.52,.60,k*.97),O('aaravF',.535,.745,.175,v=True,dark=.50,shadow=.6,refl=.4),FOG(.5,y=.70),VIG(.5),lamp=N1L)(t,u,T_)
saamne.key='N1'
A(K(93,None,-.25),sc('N1',(.52,.55,.80),(.52,.57,.56),O('aaravF',.535,.745,.175,v=True,dark=.62,shadow=.6,refl=.4,a=lambda t:s(.4,1.6,t)),FOG(.65,y=.68),ngt,VIG(.4),lamp=N1L),'')
A(K(93,'वो',2.) if 0 else K(93,9,-.1),sc('N1',(.535,.645,.40),(.535,.645,.36),O('aaravF',.535,.745,.175,v=True,dark=.45,shadow=.6,refl=.4),FOG(.45,y=.74),VIG(.55)),'zoom')
A(K(93,'वहां'),sc('N1',(.535,.605,.17),(.535,.600,.13),O('aaravF',.535,.745,.175,v=True,dark=.40,shadow=.6,refl=.4,breathe=9),FOG(.3,y=.86),VIG(.65),blur=1.),'zoom')
# 94
A(K(94,None,-.10),sh('N1',(.62,.42,.40),(.62,.42,.37),F('khauf',.50,.46,.68,dh=.04,open_=.5,shake=1.1,look=lambda t:2*sin(t*23),blink=lambda t:hits(t,.5,1.)),BREATH(.52,.60,.05,.02,.5,1.0,26,120,.35),ngt,blur=7,dim=.85),'')
A(K(94,'"कौन',-.05),sh('N1',(.62,.42,.34),(.62,.42,.31),F('khauf',.50,.48,.92,dh=.05,talk=True,shake=1.3,blink=0.),VIG(.45),blur=8,dim=.8),'')
# 95 sannata
A(Z(94,.35),sc('N1',(.50,.54,.92),(.50,.545,.82),O('aaravF',.535,.745,.165,v=True,dark=.62,shadow=.6,refl=.4),O('peeth',.40,1.06,.52,v=True,refl=0,shadow=.3,breathe=6),FOG(.6,y=.72,sp=1.4),ngt,VIG(.4),lamp=N1L),'fade')
# 96
L4=lambda p,q:[('तुमने दूसरी चीज ढूंढ ली है।',116,830,1225,p),('अब उसके मालिक को ढूंढो।',116,830,1375,q)]
A(K(96,None,-.12),NH(.50,1.04,.92,.98,cf=CF('st2',lines=L4(lambda t:.35*s(.8,2.0,t),0.)),trem=1.6),'')
A(K(96,'"तुमने',-.05),NH(.50,1.12,1.08,1.14,cf=CF('st2',lines=L4(lambda t:.35+.8*s(.0,1.6,t),0.)),trem=1.2),'')
A(K(96,'अब',-.05),NH(.50,1.22,1.12,1.20,cf=CF('st2',lines=L4(1.1,lambda t:1.1*s(.0,1.4,t))),trem=1.5),'')
# 97
A(K(97,None,-.08),sh('N1',(.62,.42,.38),(.62,.42,.33),F('khauf',.50,.47,.82,dh=.07,open_=.35,shake=.6,look=lambda t:1.5*sin(t*17),blink=lambda t:hits(t,.8,1.)),VIG(.45),blur=8,dim=.8),'')
A(K(97,'"आरव...',-.08),sh('N1',(.62,.42,.30),(.62,.42,.28),F('khauf',.50,.44,1.20,dh=.04,talk=True,shake=.7,blink=0.,nod=.3),VIG(.6),blur=10,dim=.7),'')
# 98 speaker
A(K(98,None,-.10),sc('B10',(.50,.46,.80),(.53,.44,.56),SHAKE(5,0.,1.6),VIG(.45),FOG(.3,y=.9)),'glitch')
A(K(98,'"तुम',-.05),sc('B10',(.555,.425,.36),(.565,.425,.26),TARANG(.45,.5,.8),SHAKE(5.),VIG(.5)),'zoom')
A(K(98,'पहुंचे'),sh('N1',(.60,.42,.40),(.60,.42,.36),F('mud',.50,.46,.72,dh=.05,look=lambda t:8*s(.1,.2,t),looky=-7,shake=1.1,blink=0.,open_=.9),VIG(.45),blur=8,dim=.8),'whip')
A(K(98,'आर्यन।',-.10),sc('B10',(.575,.42,.17),(.575,.42,.12),SHAKE(7.),VIG(.6)),'zoom')
# 99 kate taar
A(K(99,None,-.15),sc('B10',(.50,.44,.44),(.42,.74,.26),VIG(.5)),'black')
A(K(99,'कटे',-.10),sc('B10',(.425,.76,.22),(.425,.77,.15),VIG(.6)),'zoom')
# 100
A(K(100,None,-.10),sh('N1',(.58,.42,.42),(.58,.42,.38),F('dar',.50,.50,.94,dh=.06,shake=1.2,look=lambda t:-8*s(.4,.5,t)+3*sin(t*13),looky=lambda t:-7*s(.4,.5,t),blink=lambda t:hits(t,.25,1.)),VIG(.4),blur=7,dim=.85),'whip')
A(K(100,'घड़ी',.25) if 0 else K(100,'अब',-.10),sc('N2',(.42,.40,.60),(.376,.32,.30),VIG(.45),lamp=N1L),'whip')
A(K(100,'सैंतालीस',-.05),gh,'')
A(K(100,'सुई',-.05),lambda t,u,T_:VIG(.5)(gh(t,u,T_,.075,.060),t,u,T_,''),'zoom')
# 101 saans
def ear2(t,u,T_):
    im,_=place('N1',t,u,(.40,.45,.34),(.38,.45,.31),15,.5,flip=True);p=max(0.,sin(2*pi*(t-.30)/1.5));im=F('aaravM',.86,.30,1.10,dx=-.02,dh=.05,lit='N1m',dark=.95,rimx=.30,a=lambda t:.75*s(.5,1.9,t),wind=3,open_=0.)(im,t,u,T_,'N1m');im=GLINT('aaravM',.86,.30,1.10,lensM,lambda t:.55*s(1.6,2.1,t),dx=-.02,dh=.05)(im,t,u,T_,'N1m');im=soft(im,6.)
    im=F('side2',.30,.36,1.10,dh=.05,wind=lambda t:5+13*p,lit='N1m',nod=.3,shake=.6)(im,t,u,T_,'N1m') if 0 else F('khauf',.36,.50,.98,dh=.05,wind=lambda t:5+13*p,blink=lambda t:hits(t,1.7,1.,.2),look=lambda t:12*s(1.2,1.4,t),lit='N1m',nod=.2,shake=.7,open_=.5)(im,t,u,T_,'N1m');im=BREATH(.74,.62,-.18,.02,.25,1.3,80,300,.55)(im,t,u,T_,'N1');return BREATH(.74,.62,-.20,.03,1.75,1.4,80,300,.6)(im,t,u,T_,'N1')
ear2.key='N1m'
A(K(101,None,-.40),sh('N1',(.56,.46,.44),(.58,.46,.40),F('pichheC',.44,.42,.60,dh=.04,lit='N1',wind=lambda t:5+16*max(0,sin(2*pi*(t-.9)/1.4))),mist(.4,y=.8),VIG(.55),blur=4,dim=.8),'black')
A(K(101,'गर्दन',-.05),ear2,'fade')
# 102
A(K(102,None,-.10),sh('N2',(.62,.42,.44),(.62,.42,.40),F('aageC',.50,.42,.66,dh=.05,look=lambda t:8*s(.5,.6,t),shake=.8,blink=lambda t:hits(t,.3,1.)),mist(.3,y=.85),blur=6),'whip')
A(K(102,'अपना',-.05),sh('N2',(.62,.42,.40),(.62,.42,.36),O('click',.5,2.02,1.92,y2=2.06,h2=2.02,shadow=0,wind=8),SHOT(1.20),FLASH(1.25,.3),blur=6,dim=.85),'')
A(K(102,'फोटो',-.05),CAMHAND(1279,1040,1.02,1.10,lambda t:.10*(t>.1)+.30*s(.2,.5,t)+.30*s(.6,.9,t),bg=('N1',(.55,.46,.40)),key='N1',cf=CF('old',dev=.10)),'')
def batti2(t,u,T_):
    off=1.28;im,_=place('N2',t,u,(.44,.46,.84),(.44,.46,.78),0,1.,lambda t:(1-.8*(sin(t*47)>.3)*(sin(t*8.3)>-.1)*(t>.1))*(t<off)+0.);im=O('kadamC',.60,.90,.60,lit='N2' if t<off else 'off',refl=.35,dark=0. if t<off else .5,breathe=5)(im,t,u,T_,'N2',None);return im
batti2.key='N2'
A(K(102,'उसी',-.05),batti2,'whip')
# 103 fusfusahat
A(Z(102,.45),sh('N1d',(.42,.45,.50),(.42,.45,.46),F('khauf',.44,.47,.66,dh=.05,lit='off',dark=.35,rimx=1.3,shake=.9,blink=lambda t:hits(t,.9,1.,.10),look=lambda t:-8+17*s(1.2,1.35,t),open_=.6),blur=8,dim=1.05,lamp=0.),'black')
def kaan2(X,h,X2,h2,dk,talk=True,b=12):
    def f(t,u,T_):
        im,_=place('N1d',t,u,(.40,.45,.46),None,b,.9,lamp=0.);im=F('aaravM',X2,.40,h2,dx=-.02,dh=.05,lit='off',dark=dk,rimx=1.2,talk=talk,wind=5,nod=.4,open_=None if talk else 0.)(im,t,u,T_,'off');im=GLINT('aaravM',X2,.40,h2,lensM,.6,dx=-.02,dh=.05)(im,t,u,T_,'off');im=F('khauf',X,.52,h,dh=.04,lit='off',dark=.16,rimx=1.3,shake=1.2,blink=0.,look=lambda t:9+1.3*sin(t*29),wind=6,open_=.5,nod=.2)(im,t,u,T_,'off')
        if talk:
            for k in range(3):im=BREATH(X2-.05,.58,-.09,.0,.2+k*.75,.9,26,110,.26)(im,t,u,T_,'off')
        return im
    f.key='off';return f
A(K(103,None,-.10),kaan2(.34,.86,.72,.62,.55,talk=False),'fade')
A(K(103,'"तुम्हें',-.05),kaan2(.28,1.00,.70,.80,.38),'zoom')
A(K(103,'खरीदना',-.05),sh('N1d',(.40,.45,.40),(.40,.45,.36),F('aaravM',.5,.46,1.30,dh=.06,lit='off',dark=.30,rimx=1.3,talk=True,wind=4,nod=.3),GLINT('aaravM',.5,.46,1.30,lensM,lambda t:.25+.8*np.exp(-((t-1.1)/.15)**2),dh=.06),VIG(.6),blur=14,dim=.7,lamp=0.),'glitch')
# 104
A(K(104,None,-.12),sh('N1d',(.42,.45,.44),(.42,.45,.40),F('khauf',.50,.47,.84,dh=.04,lit='off',dark=.22,rimx=1.3,shake=1.4,blink=0.,open_=.7,nod=0.,breath=.01,wind=2),VIG(.5),blur=9,dim=.9,lamp=0.),'black')
A(K(104,'तभी',-.05),CAMHAND(1279,1010,.98,1.08,lambda t:.10*(t>.5)+.18*s(.7,.85,t)+.2*s(1.1,1.25,t)+.2*s(1.5,1.65,t),bg=('N1d',(.55,.46,.40)),key='off',cf=CF('old',dev=.12),dim=.8,glow=1.4),'')
ND=b1._hp(dict(bg=('N1d',(.42,.60,.40)),key='off',dim=.9,br=.92))
A(K(104,'ये',-.05),ND(.50,.52,.74,.80,cf=CF('old',dev=lambda t:.05+1.*s(.1,1.5,t))),'fade')
# 105
A(K(105,None,-.08),ND(.62,.40,1.35,1.55,cf=CF('old'),trem=.8),'')
A(K(105,'लेकिन',-.05),ND(.635,.32,2.0,2.2,cf=CF(lambda t:[('oldb',1-s(.8,1.6,t)),('old',s(.8,1.6,t))]),trem=.8),'fade')
A(K(105,2) if 0 else K(105,'बीस',-.25),ND(.665,.32,3.0,3.4,cf=CF('old'),trem=.9),'zoom')
# 106
A(K(106,None,-.08),ND(.69,.76,2.2,2.6,cf=CF('old'),trem=.8),'')
A(K(106,'और',-.05),ND(.40,.42,1.5,1.35,cf=CF('old'),dx=-.02,trem=.8),'whip')
# 107
L5=lambda p,q:[('कैमरा अपना अगला मालिक',122,830,1222,p),('खुद चुनता है।',122,830,1372,q)]
A(K(107,None,-.08),ND(.50,1.06,.96,1.0,cf=CF('old',lines=L5(lambda t:.4*s(.4,1.3,t),0.))),'')
A(K(107,'"कैमरा',-.05),ND(.50,1.18,1.10,1.18,cf=CF('old',lines=L5(lambda t:.4+.75*s(.0,1.2,t),lambda t:1.1*s(1.2,2.1,t))),trem=1.3),'')
# 108
A(K(108,None,-.10),sh('N1d',(.42,.45,.44),(.42,.45,.40),F('uljhan2',.50,.50,.98,dh=.05,lit='off',dark=.10,rimx=1.2,look=lambda t:-5+9*s(.7,.8,t),open_=0.),VIG(.45),blur=8,dim=1.,lamp=0.),'')
A(K(108,'दुकानदार',-.05),sc('P3',(.50,.60,.50),(.50,.62,.42),O('boodha',.50,.87,.66,v=True,shadow=0),OCC(.728),NOTES(.50,.785,.075),SEPIA(1.),VIG(.6)),'flash')
A(K(108,'पैसे',.15) if 0 else K(108,'गिने'),sh('P3',(.54,.42,.30),(.54,.42,.27),F('boodha',.50,.50,1.0,dh=.05,open_=0.,blink=0.,nod=.2),SEPIA(1.),VIG(.6),blur=9,dim=.7),'')
# 109
A(K(109,None,.0),sc('N3',(.50,.56,.60),(.50,.57,.40),O('cam3',.515,.700,.235,v=True,breathe=0,shadow=.6),SEPIA(1.),DUST(.5,col=(170,190,200)),VIG(.5)),'flash')
CHUNA=sh('N1',(.60,.42,.62),(.60,.42,.60),F('khauf',.5,.5,.66,dh=0,look=0,blink=0.,open_=.5),blur=3)
A(K(109,'कैमरे',-.05),lambda t,u,T_:VIG(.4)(lens(t,u,T_,.95,2.0,CHUNA,1.,'N2','N2'),t,u,T_,''),'zoom')
# 110 kona
A(K(110,None,-.10),sh('N1d',(.42,.45,.40),(.42,.45,.36),F('dar2',.50,.52,1.08,dh=.05,lit='off',dark=.12,rimx=1.2,looky=8,look=lambda t:5-13*s(.7,.85,t),shake=.9,blink=lambda t:hits(t,.35,1.)),VIG(.45),blur=9,dim=1.,lamp=0.),'')
A(K(110,'अंधेरे',-.05),ND(.52,.45,1.1,1.6,cf=CF('old'),dx=-.24,dy=.05,trem=.9),'')
A(K(110,'वहां',-.05),ND(.22,.48,2.0,2.6,cf=CF('old'),dx=-.02,trem=1.1),'glitch')
# 111
def kona(k0,k1,g=1.):
    return sh('B7',(.36,.42,.30),(.36,.42,.27),F('aarav',.5,.48,k0,dh=k1/k0-1,dark=.80,rimx=.5,lit='sep',nod=.2,wind=3),GLINT('aarav',.5,.48,k0,lens_of,lambda t:.12+g*np.exp(-((t-.9)/.18)**2),dh=k1/k0-1),SEPIA(1.),VIG(.7),blur=6,dim=.45)
A(K(111,None,-.10),kona(.62,.74,0.),'fade')
A(K(111,'आंखों',-.05),kona(1.05,1.25,1.2),'zoom')
# 112
L6=lambda p:[('अब आरव को ढूंढो।',160,830,1310,p)]
A(K(112,None,.0),ND(.50,1.06,.96,1.0,cf=CF('old',lines=L6(lambda t:.25*s(1.0,2.0,t)))),'')
A(K(112,'"अब',-.05),ND(.50,1.18,1.18,1.30,cf=CF('old',lines=L6(lambda t:.25+.9*s(.0,1.1,t))),trem=1.8),'')
# 113
A(K(113,None,-.12),sc('N1d',(.50,.54,.86),(.48,.56,.66),O('peeth',.46,.86,.32,v=True,lit='off',dark=.3,refl=.3),FOG(.5,y=.74,col=(110,84,60)),VIG(.4),dim=1.25,lamp=0.),'black')
def pahle(t,u,T_):
    im,_=place('N1d',t,u,(.46,.50,.60),(.46,.50,.56),8,1.1,lamp=0.);im=F('mud',.36,.44,.46,dh=.03,lit='off',dark=.25,look=-5,blink=lambda t:hits(t,.6,1.),open_=.3)(im,t,u,T_,'off');return VIG(.4)(GLINT('aaravM',.70,.44,1.10,lensM,lambda t:.75*s(.8,1.3,t),dh=.05)(F('aaravM',.70,.44,1.10,dh=.05,lit='off',dark=.80,rimx=.9,a=lambda t:s(.2,.8,t),open_=0.,nod=.3)(im,t,u,T_,'off'),t,u,T_,'off'),t,u,T_,'')
pahle.key='off'
A(K(113,'आरव',-.05),pahle,'fade')
# 114 Aarav ka kamra
A(K(114,None,.0),sc('B12',(.52,.40,.70),(.52,.30,.60),FOG(.4,y=.8),VIG(.4)),'black')
A(K(114,'एक',-.05),sc('B9',(.47,.50,.86),(.47,.52,.68),O('aaravP',.47,1.10,.80,v=True,shadow=0,breathe=6),DUST(.25,col=(210,180,140)),VIG(.4)),'fade')
# 115
def palat(t,u,T_):
    im,_=place('B9',t,u,(.47,.44,.50),(.47,.44,.44),6,.95);p=s(.10,.42,t);
    if t<.26:return F('aaravP',.5,.46,.66,dh=.03,sx=lambda t:1-.6*s(.08,.26,t),mb=lambda t:44*s(.08,.26,t),lit='B9')(im,t,u,T_,'B9')
    return F('aaravU',.5,.46,.66,dh=.06,sx=lambda t:.4+.6*float(back_((t-.26)/.26,1.6)),mb=lambda t:44*(1-s(.26,.40,t)),blink=0.,lit='B9')(im,t,u,T_,'B9')
palat.key='B9'
A(K(115,None,-.12),palat,'')
# 116
A(K(116,None,-.10),sc('B12',(.40,.58,.66),(.52,.58,.62),CHAAL('aaravD',.24,.94,.50,x2=.70,hz=1.6,refl=.3),TINT((1.05,.95,.85),.45),FOG(.4,y=.8),VIG(.45)),'whip')
A(K(116,'भविष्य',-.05),sc('B12',(.44,.52,.44),(.58,.52,.42),O('chhaya',.36,.86,.42,v=True,lit='shadow',shadow=.4,x2=.44),CHAAL('aaravD',.52,.90,.46,x2=.78,hz=1.7,refl=.3),TINT((1.05,.95,.85),.45),FOG(.4,y=.8),VIG(.5)),'')
A(K(116,'लेकिन',-.05),sc('B9',(.40,.50,.70),(.44,.50,.60),O('aaravP',.47,1.10,.80,v=True,shadow=0,breathe=7),DUST(.25,col=(210,180,140)),VIG(.4)),'black')
# 117
A(K(117,None,-.10),sh('B9',(.5,.42,.44),(.5,.42,.40),O('chashmaH',.5,1.05,.88,h2=.94,breathe=7,shadow=0),VIG(.35),blur=9,dim=.85),'')
A(K(117,'जिसे',-.05),sc('B12',(.50,.58,.60),(.50,.60,.56),O('aaravT',.44,.94,.56,v=True,refl=.3,rot=lambda t:-.05+.07*s(.1,.35,t)),O('chashma',lambda t:.56+.16*min(1,t/.7),lambda t:.70+.24*min(1,(t/.7))**2,.05,v=True,rot=lambda t:7*min(t,.7),breathe=0,shadow=0),TINT((1.05,.95,.85),.45),VIG(.45)),'glitch')
SHR=np.random.default_rng(8).random((26,5))
def tootchashma(t,u,T_):
    im=sc('B12',(.52,.90,.20),(.52,.90,.18),O('chashma',.52,lambda t:.955-.02*np.exp(-t*8)*abs(sin(t*18)),.075,v=True,rot=lambda t:.35*np.exp(-t*6)*sin(t*20),breathe=0),TINT((1.05,.95,.85),.45),VIG(.4))(t,u,T_);L=np.zeros((H,W),np.uint8);k=16
    for a,b,c,d,e in SHR:
        an=-pi*a;v=.25+.75*b;x=W/2+cos(an)*v*900*t;y=H*.62+sin(an)*v*1100*t+1900*t*t;r=10+26*c;q=np.array([(x+r*cos(d*6+e*9*t+j*2.1),y+r*.8*sin(d*6+e*9*t+j*2.1)) for j in range(3)]);cv2.fillPoly(L,[np.int32(q*k)],int(90+120*e),cv2.LINE_AA,4)
    m=L.astype(f32)[...,None]/255;return SHAKE(12,8.,0.)(im*(1-m*.7)+m*f32([200,190,180])*.75,t,u,T_,'')
tootchashma.key='B12'
A(K(117,'पटककर',.10),tootchashma,'flash')
# 118
A(K(118,None,-.08),sh('B9',(.5,.42,.40),(.5,.42,.37),O('chashmaH',.5,1.24,1.30,h2=1.40,y2=1.28,breathe=7,shadow=0),CHAMAK(0,0,at=.6,d=1.1,w=46,box=(.5,.33,.17,.13),v=.8),VIG(.4),blur=10,dim=.8),'fade')
# 119 chashma pehna
def pehna(t,u,T_):
    im,_=place('B9',t,u,(.47,.44,.44),(.47,.44,.38),7,.9);j=float(np.exp(-((t-.74)/.10)**2));Y_=.46+.055*j;q_=dict(dh=.05,lit='B9',rot=.03*j)
    im=F('aaravU',.5,Y_,.72,blink=lambda t:s(.45,.62,t),**q_)(im,t,u,T_,'B9') if t<.74 else F('aaravM',.5,Y_,.72,open_=0.,**q_)(im,t,u,T_,'B9')
    if j>.05:k_=int(34*j)|1;im=cv2.blur(im,(1,k_))
    return GLINT('aaravM',.5,.46,.72,lensM,lambda t:1.1*np.exp(-((t-1.25)/.16)**2),dh=.05)(im,t,u,T_,'B9')
pehna.key='B9'
A(K(119,None,-.10),pehna,'')
A(K(119,'तभी',-.05),sc('B9',(.86,.50,.26),(.88,.50,.23),O('chhaya',.93,.98,.70,v=True,lit='shadow',shadow=0,a=lambda t:.75*s(.6,1.6,t)),VIG(.7),dim=.45) if 0 else sc('B9',(.12,.44,.24),(.12,.44,.20),VIG(.55),DUST(.5,col=(150,130,110)),dim=.72),'black')
A(K(119,'"वो',-.05),sh('B9',(.30,.44,.44),(.30,.44,.40),F('aaravM',.62,.47,.70,dh=.04,lit='B9',dark=.10,open_=0.,rot=lambda t:-.02*s(.3,.6,t)),GLOW(.12,.5,.20,.7,(-26,-20,-16),1.),VIG(.45),blur=9,dim=.8),'')
# 120
A(K(120,None,-.08),sh('B9',(.50,.44,.46),(.50,.44,.43),F('aaravM',.50,.45,.62,dh=.04,lit='B9',open_=0.),DUST(.2,col=(210,180,140)),blur=7),'whip')
A(K(120,'"मुझे',-.05),sh('B9',(.50,.44,.42),(.50,.44,.39),F('aaravM',.50,.46,.74,dh=.04,lit='B9',talk=True),blur=8,dim=.95),'')
A(K(120,'उसका',-.05),sh('B9',(.50,.44,.36),(.50,.44,.33),F('aaravM',.50,.48,.94,dh=.05,lit='B9',talk=True),VIG(.35),blur=9,dim=.85),'')
# 121
A(K(121,None,.0),sc('B9',(.12,.42,.24),(.11,.42,.18),VIG(.6),O('chhayaH',.115,.835,.62,v=True,lit='shadow',shadow=0,breathe=4,a=lambda t:.42*s(.5,2.4,t)),DUST(.4,col=(150,130,110)),dim=.68),'black')
# 122
A(K(122,None,-.35),sh('B9',(.50,.44,.38),(.50,.44,.34),F('aaravM',.50,.47,.86,dh=.06,lit='B9',open_=0.,rot=lambda t:.03*s(.8,1.6,t)),GLINT('aaravM',.50,.47,.86,lensM,lambda t:.9*np.exp(-((t-1.7)/.18)**2),dh=.06),VIG(.35),blur=8,dim=.9),'')
A(K(122,'"अभी',-.05),sh('B9',(.50,.44,.32),(.50,.44,.30),F('aaravM',.50,.49,1.06,dh=.05,lit='B9',talk=True,dark=.05),VIG(.45),blur=10,dim=.75),'')
A(K(122,'जल्द',-.05),sh(blk(),None,None,F('aaravM',.50,.50,1.25,dh=.08,lit='dark',dark=.12,talk=True,nod=.4),GLINT('aaravM',.50,.50,1.25,lensM,lambda t:.10+1.0*np.exp(-((t-1.6)/.18)**2),dh=.08),VIG(.65)),'fade')
# 123
fk=lambda *q,**k:[PIC(CF(n),quad(x,y,w,r,k=.40),sd=.4) for n,x,y,w,r in q]
A(K(123,None,-.12),sc('B1',(.50,.62,.74),(.50,.64,.66),*fk(('kamra',.34,.90,.075,.2),('billi',.44,.965,.08,-.15),('dost',.66,.965,.08,.12)),O('baitha',.545,.955,.44,v=True,breathe=8,shadow=.4),PARDA1,ngt),'black')
def farsh(pts,c0,c1,**k):
    """upar se farsh par tasveerein"""
    base=lambda t,u,T_:None
    def f(t,u,T_):
        im,v=place('B1',t,u,(.62,.93,.12),(.62,.93,.12),6,.75);
        class V_:pass
        v=V_();e=ease(u);x,y,w=[a+(b_-a)*e for a,b_ in zip(c0,c1)];v.w=w;v.p=lambda a,b_:((a-x)/w*W+W/2,(b_-y)/w*W+H/2)
        for n,X_,Y_,wd,r,*at in pts:
            q=1. if not at else np.clip((t-at[0])/.16,0,1)
            if q<=0:continue
            h=wd*1460/1660;c,s_=cos(r+.25*(1-q)),sin(r+.25*(1-q));z=1+.5*(1-q)**2;im=PIC(PC[n],[(X_+(dx*wd*c-dy*h*s_)*z,Y_+(dx*wd*s_+dy*h*c)*z) for dx,dy in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))],a=float(q),shade=.92)(im,t,u,T_,'B1',v)
        return VIG(k.get('vig',.45))(im,t,u,T_,'')
    f.key='B1';return f
PC={k:CF(k) for k in('kamra','billi','dost','sadak','imarat','peeche','st2','dwar','wall3','kaala')};PC['old']=CF('old',lines=L6(1.1));PC['wall2']=CF('wall2',lines=L3(1.1,1.1));PC['st']=CF('st',lines=S3L(1.1,1.1,1.1));PC['self1']=CF('self1',lines=L2(1.1));PC['self2']=CF('self2',lines=L2(1.1))
JAAL=[('kamra',-.36,-.17,.22,-.08),('billi',-.12,-.20,.22,.06),('dost',.13,-.18,.22,-.05),('sadak',.38,-.19,.22,.09),('imarat',-.38,.08,.22,.07),('self2',-.02,.06,.25,-.04),('st',.27,.07,.22,.05),('old',.52,.08,.22,-.07),('wall2',-.20,.30,.22,.04),('st2',.14,.31,.22,-.06),('peeche',.42,.32,.22,.03)]
A(K(123,'उसने',-.05),farsh([(*q,.10+.17*i) for i,q in enumerate(JAAL)],(.02,.04,.90),(.02,.05,.80)),'')
# 124
A(K(124,None,-.10),sh('B1',(.60,.60,.40),(.60,.60,.36),F('baitha',.48,.44,.62,dh=.05,look=lambda t:-4+7*s(.5,.6,t),looky=4,blink=lambda t:hits(t,.4,1.)),ngt,blur=7,dim=.85),'')
A(K(124,'जो',-.05),sh('B1',(.60,.60,.34),(.60,.60,.30),F('baitha',.50,.46,1.0,dh=.06,looky=5,shake=.5,blink=0.),VIG(.45),blur=8,dim=.7),'')
# 125
A(K(125,None,-.12),farsh(JAAL,(.02,.05,.70),(-.02,.05,.34)),'fade')
A(K(125,'उसी',-.05),RH(.50,.46,1.05,1.35,cf=CF('self2'),dx=.12,dy=-.06,trem=.7,th=(30,240)),'')
A(K(125,'काली',-.40),RH(.87,.30,1.9,2.6,cf=CF('self2'),dx=-.01,trem=1.2,th=(60,330)),'glitch')
A(K(125,'आरव',.05) if 0 else K(125,20 if len(LN[125]['w'])>20 else -3,-.05),RH(.76,.36,1.6,1.8,cf=CF('self2'),trem=1.4,th=(60,330)),'')
# 126
A(K(126,None,-.05),DOFAAD(nilB:=sh('B12',(.5,.45,.5),(.5,.45,.46),F('chhayaP',.27,.42,.82,dh=.06,lit='shadow',nod=.6),VIG(.5),blur=10,dim=.6),sh('B9',(.5,.45,.5),(.5,.45,.46),F('aaravM',.75,.48,.80,dh=.05,lit='B9',open_=0.),GLINT('aaravM',.75,.48,.80,lensM,lambda t:.9*np.exp(-((t-1.0)/.18)**2)),blur=8,dim=.9),k=.51,tilt=.10),'')
# 127
A(K(127,None,-.05),sh('B1',(.60,.60,.36),(.60,.60,.32),F('baitha',.50,.44,.84,dh=.05,look=lambda t:3*sin(t*9),looky=4,shake=.8,blink=lambda t:hits(t,.5,1.)),VIG(.4),blur=8,dim=.75),'')
A(K(127,'गलत',-.05),CUT('shock',1.62,cy=.44,open_=lambda t:1.05+.1*sin(t*40),sweat=.8,tilt=.055,side_=-1,**laal),'')
# 128 chaabi khud
A(K(128,None,-.30),sh('B1',(.60,.55,.38),(.60,.55,.35),F('shock2',.50,.48,.80,dh=.05,look=lambda t:-9*s(.7,.82,t),blink=0.,open_=.3),VIG(.4),blur=8,dim=.8),'black')
def KHUD(t0,n0,X=.22,h=1.60):
    return sh('B2',(.40,.52,.34),(.40,.52,.31),CAMB(X,1.25,h,turn_=lambda t:pi*(n0+s(t0,t0+.7,t)),ang=lambda t:pi+2*pi/12*3*(n0+s(t0+.1,t0+.7,t)),shadow=0,glow=lambda t:.5+.5*s(t0,t0+.7,t)),VIG(.5),blur=10,dim=.5)
A(K(128,'चांद',-.05),KHUD(1.05,0.),'zoom')
A(K(128,'एक',-.05) if 0 else K(128,'बार।',-.25),sh('B2',(.40,.52,.30),(.40,.52,.28),CAMB(-.35,1.52,2.45,turn_=lambda t:pi*(1+.04*sin(t*30)*np.exp(-t*3)),ang=pi*1.5,shadow=0,glow=.8),VIG(.55),blur=11,dim=.42),'')
A(K(128,'दूसरी',-.45),sh('B2',(.40,.52,.30),(.40,.52,.28),CAMB(-.35,1.52,2.45,turn_=lambda t:pi*(1+s(.40,.95,t)),ang=pi*1.5,shadow=0,glow=1.),SHAKE(7,8.,.95),VIG(.55),blur=11,dim=.42),'')
# 129
A(K(129,None,-.12),NIKAS(CF('wall3',dev=lambda t:.1+.6*s(.8,2.,t)),lambda t:.25*s(.0,.2,t)+.25*s(.35,.55,t)+.25*s(.7,.9,t)+.25*s(1.05,1.25,t),c0=(.49,.68,.50),c1=(.49,.74,.38),glow=1.,ang=0.),'black')
A(K(129,'इस',-.05),RH(.44,.44,.86,1.05,cf=CF('wall3'),trem=.8),'flash')
A(K(129,'तीन',-.05),sc('B7',(.50,.44,.94),(.56,.43,.72),NISH(cam=1.,chashma=1.,teesra=lambda t:s(.5,1.4,t)),FOG(.4,y=.85,col=(90,86,40)),VIG(.5)),'fade')
A(K(129,'और',-.05),sc('B7',(.70,.42,.40),(.7625,.42,.26),NISH(chashma=1.,teesra=1.),FOG(.75,y=.5,w=.5,col=(44,40,22)),VIG(.6)),'')
A(K(129,'पहले',-.05),sh('B1',(.60,.42,.38),(.60,.42,.34),F('uljhan2',.50,.50,1.02,dh=.06,looky=7,look=lambda t:3*sin(t*3),open_=0.,shake=.5,lit='teal'),VIG(.5),blur=8,dim=.65),'')
# 130
L7=lambda p,q:[('पहले दो एक-दूसरे को ढूंढ चुके हैं।',104,830,1222,p),('आखिरी वाला पहले से जाग चुका है।',104,830,1370,q)]
A(K(130,None,-.10),RH(.50,1.04,.92,.98,cf=CF('wall3',lines=L7(lambda t:.25*s(.4,1.2,t),0.))),'')
A(K(130,'"पहले',-.05),RH(.50,1.14,1.04,1.09,cf=CF('wall3',lines=L7(lambda t:.25+.9*s(.0,2.,t),0.)),trem=1.2),'')
A(K(130,'आखिरी',-.05),RH(.50,1.22,1.04,1.09,cf=CF('wall3',lines=L7(1.1,lambda t:1.1*s(.0,1.9,t))),trem=1.7),'zoom')
# 131
A(K(131,None,-.12),NIKAS(CF('dwar',dev=lambda t:.1+.6*s(.6,1.6,t)),lambda t:.3*s(.0,.2,t)+.35*s(.35,.55,t)+.35*s(.7,.9,t),c0=(.51,.68,.46),c1=(.51,.74,.38),glow=1.),'black')
A(K(131,'उसमें',-.05),RH(.50,.52,.80,1.0,cf=CF('dwar'),trem=.8),'flash')
# 132
L8=lambda p:[('इसे मत खोलना।',170,830,1310,p)]
A(K(132,None,-.10),sc('B8',(.50,.55,.66),(.50,.60,.42),GLOW(.5,.5,.03,.5,(190,205,130),lambda t:.3+.2*sin(t*6)),FOG(.5,y=.86,col=(96,104,70)),VIG(.6),dim=1.1),'fade')
A(K(132,'"इसे',-.15),RH(.50,1.17,1.18,1.28,cf=CF('dwar',lines=L8(lambda t:1.12*s(.0,1.0,t))),trem=1.8),'')
# 133 goonj
A(K(133,None,-.35),sh('B1',(.60,.45,.40),(.60,.45,.36),GHOST('boodha',.76,.36,.62,lambda t:.34*s(1.2,2.0,t),lit='sep',open_=0.),F('khauf',.40,.48,.70,dh=.05,shake=.7,look=lambda t:2*sin(t*13),blink=lambda t:hits(t,.9,1.),open_=.5),VIG(.5),blur=9,dim=.6),'black')
A(K(133,'जो',-.05),sh('B1',(.60,.45,.36),(.60,.45,.32),GHOST('boodhaC',.5,.46,1.3,lambda t:.55*s(.0,.4,t)*(1-s(1.6,2.1,t)),lit='sep',open_=.2,blink=0.),VIG(.7),blur=14,dim=.32),'fade')
A(K(133,'जरूरी',-.05),sh('B1',(.60,.45,.32),(.60,.45,.29),GHOST('boodhaC',.5,.50,2.0,lambda t:.30,lit='sep',open_=.2,blink=0.),F('kaanB',.50,.50,.80,dh=.06,shake=1.2),VIG(.5),blur=10,dim=.5),'fade')
# 134 battiyan
def ghupp(t,u,T_):
    off=1.05;im,v=place('B1',t,u,(.50,.55,.90),(.50,.56,.82),0,1. if t<off else 1.2,lambda t:(1-.8*(sin(t*43)>.3)*(sin(t*9.1+1)>-.1)*(t>.1))*(t<off)+0.);k='B1' if t<off else 'off';im=O('cam3g',.125,.590,.105,v=True,breathe=0,shadow=.3,lit=k)(im,t,u,T_,k,v);im=GLOW(.10,.52,.10,.14,(120,110,20),.6)(im,t,u,T_,k);return O('dekh',.56,.95,.60,v=True,refl=.2,breathe=5,dark=0. if t<off else .45)(im,t,u,T_,k,v)
ghupp.key='B1'
A(K(134,None,-.10),ghupp,'')
A(K(134,'बुझ',.25),sh('B1d',(.60,.44,.50),(.60,.44,.46),F('khauf',.5,.47,.66,dh=.04,lit='off',dark=.30,rimx=1.4,shake=.9,look=lambda t:-7+15*s(.5,.62,t),blink=lambda t:hits(t,.3,1.),open_=.6),blur=8,dim=1.1),'black')
# 135
A(K(135,None,-.12),sh('B1d',(.50,.46,.52),(.50,.46,.46),UTHANA(X=.42,Y=.42,h=.54,t0=.6,t1=1.5),VIG(.4),blur=4,dim=1.3,lit='off'),'')
A(K(135,'खिड़की',-.05),sc('B3',(.56,.38,.66),(.50,.38,.56),PARDA,FINDER,SHOT(1.55),FLASH(1.6,.3),dim=1.2),'whip')
# 136
A(K(136,None,-.08),DH(.50,.52,.74,.84,cf=CF('kaala'),br=.85),'fade')
WL=lambda p:[('वो तुम्हें देख रहा है।',176,830,640,p)]
A(K(136,'उस',-.05),DH(.50,.55,.94,1.0,cf=CF('kaala',wl=WL(lambda t:.18*s(1.0,2.2,t))),trem=.8,br=.85),'')
# 137
A(K(137,None,-.12),DH(.50,.55,1.0,1.12,cf=CF('kaala',wl=WL(lambda t:.18+1.0*s(.0,1.2,t))),trem=2.,br=.9,th=(0,260)),'zoom')
# 138
A(K(138,None,-.55),sh('B1d',(.60,.44,.44),(.60,.44,.38),F('khauf',.5,.47,.86,dh=.07,lit='off',dark=.18,rimx=1.4,shake=.8,looky=lambda t:9*(1-s(1.1,2.2,t)),blink=lambda t:.35*(1-s(1.1,2.2,t)),open_=.5,nod=.2,rot=lambda t:.03*(1-s(1.0,2.2,t))),VIG(.45),blur=9,dim=1.),'black')
# 139 parde ke peeche
def khidki(c0,c1,a0,ph=0.,pd=PARDA):
    return sc('B3',c0,c1,O('chhaya',.335,.86,.62,v=True,lit='shadow',shadow=0,a=lambda t:a0(t),breathe=5),KAPDE(.62),pd,VIG(.45),dim=1.25)
def KAPDE(a):
    """parda parchhai ke aage"""
    def f(im,t,u,T_,key,v):
        x0,y0=v.p(.262,.10);x1,y1=v.p(.425,.66);xx=(U+W/2-x0)/(x1-x0);yy=(V+H/2-y0)/(y1-y0);m=np.clip((im*0+1)[...,0]*s(0,.08,xx)*(1-s(.92,1.,xx))*s(0,.05,yy)*(1-s(.90,1.02,yy)),0,1);c=BGIM[0];q=np.clip((c[...,0]-30)/120,0,1)*m;return im*(1-.55*q[...,None])+c*.62*q[...,None]
    f.view=True;f.occ=True;return f
A(K(139,None,-.12),sc('B3',(.50,.44,.80),(.48,.42,.64),KAPDA([(.335,.36,.075,.27,22),(.69,.36,.085,.27,24)],.7),VIG(.4),dim=1.3),'')
A(K(139,'और',-.05),khidki((.42,.40,.52),(.36,.40,.40),lambda t:.0+.55*s(1.6,2.6,t)),'')
A(K(139,'एक',-.10),khidki((.345,.36,.28),(.338,.34,.20),lambda t:.92),'glitch')
# 140 anjaan jagah
A(K(140,None,-.40),sc('B7',(.50,.54,.96),(.50,.48,.88),NISH(cam=lambda t:s(3.2,4.0,t),chashma=lambda t:s(3.5,4.3,t),teesra=lambda t:s(3.9,4.8,t)),FOG(.6,y=.82,col=(90,86,40)),VIG(.45)),'black')
A(K(140,'तीन',-.05),sc('B7',(.40,.42,.60),(.58,.42,.56),NISH(cam=1.,chashma=1.,teesra=1.),FOG(.45,y=.82,col=(90,86,40)),VIG(.5)),'fade')
# 141 haath
A(K(141,None,-.08),sc('B7',(.62,.44,.46),(.66,.44,.40),NISH(chashma=1.,teesra=1.),O('haathB',lambda t:.06+.30*s(.2,1.5,t),1.12,.80,shadow=0,breathe=0,dark=.72,lit='teal',rimx=1.3),VIG(.55)),'')
A(K(141,'धीरे',-.05),sc('B7',(.68,.44,.34),(.70,.44,.30),NISH(teesra=1.),O('haathB',lambda t:.30+.085*s(.0,1.1,t),1.16,.96,shadow=0,breathe=0,dark=.72,lit='teal',rimx=1.3,rot=lambda t:-.04+.04*s(.0,1.,t)),GLOW(.60,.46,.18,.3,(120,110,20),lambda t:.8*s(1.1,1.4,t)*np.exp(-max(0,t-1.3)*1.1)),SHAKE(5,5.,1.12),VIG(.55)),'')
# 142
A(K(142,None,-.12),sc('B8',(.50,.50,.88),(.50,.53,.70),FOG(.6,y=.84,col=(96,104,70)),VIG(.5),dim=1.),'black')
A(K(142,'"आखिरकार,',-.05),sc('B7',(.50,.42,.70),(.50,.42,.60),NISH(cam=1.,chashma=1.,teesra=1.),F('chhayaP',.50,.44,.95,dh=.06,lit='teal',nod=.5,rimx=.8),FOG(.4,y=.85,col=(90,86,40)),VIG(.55),dim=.8),'fade')
A(K(142,'मालिक',-.05),lambda t,u,T_:VIG(.4)(lens(t,u,T_,.95,1.7,CHUNA,1.,'B2','B2'),t,u,T_,''),'zoom')
# 143 sawal
A(K(143,None,-.12),sc('B7',(.72,.42,.44),(.7625,.42,.24),NISH(chashma=1.,teesra=1.),FOG(.7,y=.5,w=.5,col=(44,40,22)),TEXT('?',.5,.46,430,(255,214,80),at=1.15),VIG(.6)),'black')
# 144
A(K(144,None,-.10),sc('B2',(.50,.60,.62),(.50,.62,.54),O('cam3g',.50,.86,.40,v=True,breathe=0,shadow=.6),GLOW(.43,.52,.12,.18,(170,150,24),lambda t:.45+.12*sin(t*4)),DUST(.3)),'fade')
A(K(144,'क्या',-.05),ghumaao(.9,1.6,0.,1.),'zoom')
def COMM(at,X=.5,Y=.46):
    """comment ka bulbula"""
    def f(im,t,u,T_,key):
        p=np.clip((t-at)/.22,0,1);k=float(back_(p,1.8)) if p>0 else 0
        if k<=0:return im
        w,h=.40*W*k,.34*H*k;cx,cy=X*W,Y*H;L=np.zeros((H,W),np.uint8);q=_se(cx,cy,w/2,h/2,5,80);cv2.fillPoly(L,[np.int32(q*16)],255,cv2.LINE_AA,4);cv2.fillPoly(L,[np.int32(np.array([(cx-w*.22,cy+h*.45),(cx-w*.30,cy+h*.78),(cx-w*.04,cy+h*.46)])*16)],255,cv2.LINE_AA,4);sd=cv2.GaussianBlur(cv2.resize(L,(W//4,H//4)),(0,0),5);sd=cv2.resize(sd,(W,H)).astype(f32)[...,None]/255;im=im*(1-.45*np.roll(sd,14,0));m=L.astype(f32)[...,None]/255;im=im*(1-m)+f32([250,250,252])*m
        for i in range(3):
            j=abs(sin(max(0,t-at-.2-i*.14)*5))*h*.09;r=h*.085*np.clip((t-at-.18-i*.12)/.12,0,1);g=np.clip(r-np.hypot(U+W/2-(cx+(i-1)*w*.22),V+H/2-(cy-j))+.5,0,1)[...,None];im=im*(1-g)+f32([205,120,40])*g
        return im
    return f
from saaman import _se
A(K(144,'कमेंट',-.25),sc('B2',(.50,.60,.62),(.50,.62,.56),COMM(.10),VIG(.35),blur=12,dim=.45),'whip')
# 145 subscribe
def GHANTI(im,x,y,r,a,col=(60,205,255)):
    q=np.vstack([_arc(0,-.15,.52,pi,2*pi),[(.56,.35),(.78,.55),(-.78,.55),(-.56,.35)]]);c,s_=cos(a),sin(a);q=(q+[0,.6])@np.array([[c,s_],[-s_,c]])-[0,.6];L=np.zeros((H,W),np.uint8);cv2.fillPoly(L,[np.int32((q*r+[x,y])*16)],255,cv2.LINE_AA,4);k=np.array([(0,.74),(0,-.74)])+[0,.6];k=k@np.array([[c,s_],[-s_,c]])-[0,.6];cv2.circle(L,(int((k[0,0]*r+x)*16),int((k[0,1]*r+y)*16)),int(r*.17*16),255,-1,cv2.LINE_AA,4);cv2.circle(L,(int((k[1,0]*r+x)*16),int((k[1,1]*r+y)*16)),int(r*.12*16),255,-1,cv2.LINE_AA,4);m=L.astype(f32)[...,None]/255;return im*(1-m)+f32(col)*m
from saaman import _arc
def SUBS(at=.35,dab=1.6):
    """subscribe ka button dabta hai, ghanti bajti hai"""
    def f(im,t,u,T_,key):
        p=np.clip((t-at)/.22,0,1);k=float(back_(p,1.6)) if p>0 else 0
        if k<=0:return im
        q=t-dab;on=s(-.01,.08,q);k*=1-.10*np.exp(-(q/.05)**2);w,h=.44*W*k,.17*H*k;cx,cy=W*.46,H*.46;L=np.zeros((H,W),np.uint8);cv2.fillPoly(L,[np.int32(_se(cx,cy,w/2,h/2,7,90)*16)],255,cv2.LINE_AA,4);sd=cv2.resize(cv2.GaussianBlur(cv2.resize(L,(W//4,H//4)),(0,0),5),(W,H)).astype(f32)[...,None]/255;im=im*(1-.45*np.roll(sd,14,0));m=L.astype(f32)[...,None]/255;im=im*(1-m)+(f32([40,34,214])*(1-on)+f32([96,92,90])*on)*m
        im=TEXT('सब्सक्राइब' if q<.03 else 'सब्सक्राइब किया',.46,.462,96 if q<.03 else 82,(255,255,255),at=0,ew=0,pop=False,k=k)(im,t,u,T_,key);g=s(.15,.35,q)
        if g>0:im=GHANTI(im,W*.745,H*.455,74*float(back_(g,1.8)),.42*np.exp(-max(0,q-.3)*1.6)*sin(max(0,q-.3)*17));
        if q>0:
            P=np.zeros((H,W),f32)
            for a_,b_,c2 in np.random.default_rng(6).random((24,3)):l=120+(500+300*b_)*(1-np.exp(-q*3.));dot(P,cx+cos(a_*6.28)*l*1.2,cy+sin(a_*6.28)*l*.6+q*q*140,4+6*c2,max(0,1-q*.9))
            im=im+P[...,None]*f32([90,205,255])
        return im
    return f
A(K(145,None,-.10),sc('B12',(.50,.50,.70),(.50,.54,.56),O('chhaya',.505,.790,.20,v=True,lit='shadow',shadow=.5,refl=.4,a=lambda t:.9*s(.6,1.6,t)),FOG(.5,y=.76),VIG(.5)),'fade')
A(K(145,'विशाल',-.15),sc('B2',(.50,.56,.62),(.50,.56,.56),SUBS(.15,1.75),VIG(.35),blur=12,dim=.45),'whip')
# 146
A(K(146,None,-.10),sc('B8',(.50,.50,.80),(.50,.56,.50),GLOW(.5,.5,.03,.5,(190,205,130),lambda t:.35+.2*sin(t*5)),FOG(.6,y=.84,col=(96,104,70)),VIG(.55),dim=1.05),'black')
A(K(146,'अभी',-.10),sc('B8',(.50,.58,.34),(.50,.60,.18),GLOW(.5,.5,.03+0,.6,(190,205,130),lambda t:.5+.3*sin(t*9)),SHAKE(6,3.,.0),FOG(.4,y=.9,col=(96,104,70)),VIG(.6),DIM(lambda t:1. if t<1.75 else 0.)),'zoom')
def ANT(t,u,T_):
    """aakhri card"""
    im=blk((8,7,6),(34,28,14))(t,u,T_);z=.78;im=O('camF',.5,.70,.52,breathe=0,shadow=0,lit='teal',dark=lambda t:.75-.35*s(.3,1.6,t),a=lambda t:s(.1,1.,t))(im,t,u,T_,'dark',None);zz=.52*H/1136;lx,ly=W/2+(792-714)*zz,.70*H+(643-1136)*zz;d=np.hypot(U+W/2-lx,V+H/2-ly);im+=((np.exp(-(d/(150*zz))**2)*.9+np.exp(-((d-185*zz)/(14*zz))**2)*.6)*(.8+.2*sin(t*2.4))*s(.8,1.8,t))[...,None]*f32([170,150,26]);im=FOG(.35,y=.82,col=(60,54,26))(im,t,u,T_,'')
    im=TEXT('VINAY ANIME STUDIO',.5,.845,118,(255,255,255),at=0.,a=lambda t:float(s(1.2,2.0,t)),ew=0,pop=False)(im,t,u,T_,'');return TEXT('कहानी अभी बाकी है...',.5,.925,58,(255,210,63),at=0.,a=lambda t:float(s(2.4,3.2,t)),ew=0,pop=False,fn='Kalam-Bold.ttf')(im,t,u,T_,'')*s(0.,1.1,E_.END-T_-.1)
ANT.key='dark'
A(Z(146,1.15),ANT,'black')
# line 75-80: subah hai, isliye band dukaan wali gali par pheeki subah ki roshni
def _subah(f):
    def g(t,u,T_):
        im=f(t,u,T_);y=np.clip((V/H+.5),0,1)[...,None];l=im.mean(2,keepdims=True);q=im*1.32+(1-np.clip(l/170,0,1))*f32([30,27,21])*(1.15-.55*y);return q+np.exp(-((U/W+.42)/.42)**2)[...,None]*np.clip(1.1-1.2*y,0,1)*f32([46,44,38])
    g.key=getattr(f,'key','');return g
for q in S2:
    if 394.0<q[0]<417.5 and getattr(q[1],'key','')!='cut':q[1]=_subah(q[1])
