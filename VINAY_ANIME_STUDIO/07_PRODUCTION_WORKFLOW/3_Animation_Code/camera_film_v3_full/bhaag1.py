"""kahani ke shot, hissa 1: line 15 se 74"""
from tasveer import *
LN=json.load(open(D+'lines.json'))['lines']
def K(n,w=None,o=0.):
    """line n ke shabd w (ya kram) ka samay"""
    q=LN[n]
    if w is None:return q['a']+o
    if isinstance(w,int):return q['w'][w][1]+o
    cl=lambda z:z.strip('".,!?।')
    for x in q['w']:
        if cl(x[0])==cl(w):return x[1]+o
    for x in q['w']:
        if x[0].strip('"').startswith(w.strip('"')):return x[1]+o
    raise KeyError((n,w))
Z=lambda n,o=0.:LN[n]['b']+o
S1=[]
def A(t,f,tr=''):S1.append([round(t,3),f,tr])
warm=dict(col=(40,120,215),line=(140,215,255));laal=dict(col=(46,20,120),line=(120,110,235));neela=dict(col=(70,34,20),line=(190,150,110))
def _hp(d0):
    """cx,cy: photo ki tasveer ke andar 0..1; likhavat cy 1.1 / 1.25 par"""
    def g(cx,cy,z,z1=None,cf=None,dx=0.,dy=0.,**k):return HPH(.048+.904*cx,.055+.712*cy,z,z1,dx=dx*.904,dy=dy*.712,cf=cf,**{**d0,**k})
    return g
RH=_hp(dict(bg=('B1',(.52,.45,.42)),key='B1',dim=.5))
DH=_hp(dict(bg=('B1d',(.52,.45,.42)),key='off',dim=.8,br=.62))
DS=_hp(dict(bg=('P4',(.42,.5,.5)),key='P4',dim=.9,br=1.08))
NH=_hp(dict(bg=('N1',(.42,.84,.34)),key='N1',dim=.42))
def CUT(name,k=1.6,base=None,**kw):
    """anime patti: peeche ka shot dhundhla"""
    b=base or sh('B1',(.5,.45,.5),(.5,.45,.47),blur=12,dim=.5)
    c=CUTIN(name,k,at=kw.pop('at',.03),**kw)
    f=lambda t,u,T_:c(b(t,u,T_),t,u,T_,'cut');f.key='cut';return f
dst=DUST(.35,col=(120,185,235));day=DUST(.25,col=(200,230,240),vx=.05);ngt=DUST(.18,col=(150,175,205))
lensM=[(596,472),(816,472)]
dukB=dict(blur=7,dim=.95)
# 15 aam ladka
A(77.28,sc('B4',(.42,.52,.88),(.50,.54,.74),CHAAL('chalS',.30,.89,.46,x2=.50,hz=.92),day),'flash')
A(K(15,'आम',-.12),sh('B4',(.55,.40,.46),(.57,.40,.42),F('shant',.46,.45,.60,dh=.06,look=lambda t:-5+12*s(.5,.6,t),blink=lambda t:hits(t,.42,1.)),day,blur=7),'whip')
A(K(15,'पुरानी'),sh('N3',(.24,.48,.40),(.36,.50,.38),DUST(.6,col=(90,170,240)),VIG(.4)),'zoom')
# 16 dukaan
A(K(16,None,-.12),sc('P2',(.42,.60,.80),(.47,.60,.70),CHAAL('chalS',.10,.93,.42,x2=.34,hz=.95,refl=.15),dst,mist(.2,y=.85,col=(120,96,84))),'fade')
A(K(16,'उसे'),sh('P2',(.30,.42,.40),(.32,.42,.36),F('baat',.45,.46,.62,dh=.05,flip=False,open_=.35,look=lambda t:-7+16*s(.25,.33,t),blink=0.),dst,blur=7),'')
A(K(16,'दुकान'),sh('P2',(.56,.50,.62),(.52,.53,.42),dst,mist(.25,y=.85,col=(120,96,84))),'whip')
# 17
A(K(17,None,-.1),sc('P3',(.50,.52,.86),(.50,.52,.66),O('boodha',.50,.87,.66,v=True,shadow=0),OCC(.728),dst),'fade')
A(K(17,'उसने'),sc('P3',(.50,.52,.62),(.52,.52,.58),O('boodha',.56,.87,.64,v=True,shadow=0),OCC(.728),O('pichhe',.20,1.32,1.18,shadow=0,dark=.30,wind=5) if 0 else O('peeth',.16,2.30,2.10,x2=.20,shadow=0,dark=.25),dst),'whip')
A(K(17,'"कुछ',-.06),sh('P3',(.50,.42,.42),(.50,.42,.38),F('boodha',.50,.50,.70,dh=.06,talk=True,look=lambda t:4*sin(t*1.3)),dst,**dukB),'')
# 18
A(K(18,None,-.08),sh('P3',(.30,.42,.40),(.30,.42,.37),F('shant',.52,.46,.62,look=-6,blink=lambda t:hits(t,.35,1.)),dst,**dukB),'')
A(K(18,'"पुराने',-.05),sh('P3',(.32,.42,.36),(.30,.42,.33),F('baat',.52,.46,.72,dh=.05,talk=True,pins=[(420,1500,260,14,10,.9,0)]),dst,**dukB),'')
A(K(18,'मुझे',-.03),sh('P3',(.40,.42,.46),(.38,.42,.43),F('baat',.44,.42,.52,dx=.02,talk=True,pins=[(420,1500,260,18,12,1.1,1)]),dst,**dukB),'whip')
# 19
A(K(19,None,-.08),sh('P3',(.56,.42,.40),(.56,.42,.37),F('boodhaS',.52,.47,.68,dh=.05,look=-5,open_=0.,blink=lambda t:hits(t,.7,1.,.16)),dst,**dukB),'')
A(K(19,'"हर',-.05),sh('P3',(.54,.42,.36),(.54,.42,.32),F('boodha',.50,.50,.86,dh=.08,talk=True),dst,blur=9,dim=.85),'')
A(K(19,'हिम्मत'),sh('P3',(.34,.42,.40),(.34,.42,.37),F('uljhan2',.50,.50,.98,dh=.05,look=lambda t:-6+10*s(.5,.6,t),open_=0.),dst,**dukB),'')
A(K(19,'हर')+3.6 if 0 else K(19,'किसी'),sh('P3',(.54,.40,.30),(.54,.40,.26),F('boodha',.50,.54,1.10,dh=.06,talk=True),VIG(.45),dst,blur=10,dim=.7),'')
# 20
A(K(20,None,-.1),sh('P3',(.34,.36,.40),(.34,.32,.37),F('shant',.50,.48,.70,dh=.05,look=lambda t:-4+11*s(.3,.42,t),looky=lambda t:-9*s(.3,.42,t),blink=lambda t:hits(t,.2,1.)),dst,**dukB),'')
A(K(20,'सबसे'),sh('P3',(.50,.62,.42),(.50,.27,.36),dst,VIG(.5)),'')
A(K(20,'वहां',-.05),sc('N3',(.50,.52,.86),(.50,.52,.62),O('cam3',.515,.700,.235,v=True,breathe=0,shadow=.6),DUST(.7,col=(90,170,240))),'fade')
A(K(20,'चांदी',.75),sc('N3',(.50,.56,.42),(.51,.57,.34),O('cam3',.515,.700,.235,v=True,breathe=0,shadow=.6),GLOW(.47,.44,.10,.16,(150,190,215),lambda t:.55*np.exp(-((t-.55)/.16)**2)),DUST(.6,col=(90,170,240))),'')
# 21
def CHAMAK(x,y,ln=1.,at=.5,d=.9,w=60,col=(215,230,245),v=.45,box=(.5,.5,.5,.5)):
    """dhatu par phisalti chamak"""
    def f(im,t,u,T_,key):
        p=(t-at)/d
        if p<0 or p>1:return im
        q=(U+(V)*.55)/W;g=np.exp(-((q-(-.6+1.2*p))/(w/W))**2);b=np.exp(-(((U/W+.5-box[0])/box[2])**8+((V/H+.5-box[1])/box[3])**8));lm=np.clip((im.mean(2)-40)/90,0,1);return im+(g*b*lm*v)[...,None]*f32(col)
    return f
A(K(21,None,-.05),sh('N3',(.5,.4,.3),(.5,.4,.28),O('camF',.5,1.42,1.62,y2=1.38,h2=1.55,breathe=0,shadow=0),CHAMAK(0,0,at=.35,d=1.2,box=(.5,.5,.42,.6)),VIG(.35),blur=9,dim=.6),'zoom')
A(K(21,'और',-.05),sh('N3',(.5,.4,.3),(.5,.4,.28),O('camF',1.12,1.74,2.60,x2=1.06,breathe=0,shadow=0),CHAMAK(0,0,at=.55,d=.9,w=40,box=(.35,.5,.4,.5)),VIG(.35),blur=9,dim=.6),'whip')
A(K(21,'चाबी'),sh('N3',(.5,.4,.3),(.5,.4,.28),O('camF',1.66,2.32,4.20,x2=1.62,breathe=0,shadow=0,rot=0.),CHAMAK(0,0,at=.25,d=.8,w=50,box=(.40,.5,.35,.5)),VIG(.4),blur=10,dim=.55),'')
# 22 camera ghoomta hai
def palto(t,u,T_):
    im,_=place('N3',t,u,(.5,.45,.40),(.5,.45,.36),8,.7);p=s(.10,.62,t);c=cos(pi*p);n='camF' if c>0 else 'camB0';w_=max(.05,abs(c))
    l=S[n][1];z=2*.70*H/1136;cx=W/2;h,w=l.shape[:2];M=f32([[z*w_,0,cx-z*w_*w/2],[0,z,.90*H-z*h]]);L=cv2.warpAffine(l,M,(W,H),flags=cv2.INTER_LINEAR).astype(f32);g=np.exp(-(((U)/(W*.24*w_+30))**2+((V-.40*H)/(.03*H))**2));im*=(1-.55*g)[...,None]
    im=paste(im,L,z,(0,W,0,H),'N3',t);
    if c<=0:
        k=16;cx_,cy_=W/2+(630-714)*z/2*w_,.90*H+(654-1136)*z/2;q=np.zeros((H,W),np.uint8);zz=z/2;p_=[(cx_,cy_-145*zz),(cx_+12*zz*w_,cy_),(cx_,cy_+26*zz),(cx_-12*zz*w_,cy_)];cv2.fillPoly(q,[np.int32(np.array(p_)*k)],255,cv2.LINE_AA,4);m=q.astype(f32)[...,None]/255;im=im*(1-m)+f32([30,30,36])*m
    return im
palto.key='N3'
A(K(22,None,-.05),palto,'whip')
A(K(22,'ना')+1.55,sh('N3',(.5,.45,.36),(.5,.45,.33),CAMB(.5,1.14,1.10,h2=1.18,ang=0.,shadow=0),CHAMAK(0,0,at=.2,d=.8,box=(.5,.5,.42,.6)),blur=8,dim=.65),'')
A(K(22,'बस',-.05),sh('N3',(.5,.45,.30),(.5,.45,.28),CAMB(.598,1.50,2.35,h2=2.6,y2=1.60,x2=.608,ang=lambda t:.02*sin(t*3)+.10*np.exp(-max(0,t-1.7)*3)*sin(max(0,t-1.7)*22)*(t>1.7),shadow=0),VIG(.4),blur=9,dim=.55),'zoom')
A(K(22,'उसमें'),sh('N3',(.5,.45,.30),(.5,.45,.28),CAMB(.67,2.24,4.10,h2=4.4,y2=2.37,x2=.683,ang=lambda t:.35*s(.35,.42,t)-.35*s(1.0,1.5,t)+.02*sin(t*31)*(t>.4),shadow=0),VIG(.5),blur=9,dim=.5),'')
# 23
A(K(23,None,-.06),sh('P3',(.32,.42,.38),(.31,.42,.35),F('shant',.48,.46,.66,look=-5,looky=3),dst,**dukB),'fade')
A(K(23,'"ये',-.05),sh('P3',(.32,.42,.36),(.31,.42,.33),F('baat',.52,.46,.74,dh=.05,talk=True,pins=[(420,1500,260,14,10,.9,0)]),dst,**dukB),'')
# 24
A(K(24,None,-.1),sh('P3',(.54,.42,.38),(.54,.42,.35),F('boodhaD',.50,.48,.70,dh=.04,open_=0.),dst,**dukB),'')
A(K(24,'"इतना',-.08),sh('P3',(.54,.42,.34),(.54,.42,.30),F('boodha',.50,.50,.88,dh=.08,talk=True),dst,VIG(.3),blur=9,dim=.8),'')
A(K(24,'बनाने'),sh('B7',(.5,.40,.62),(.5,.40,.52),FOG(.5,y=.8,col=(96,90,40)),TINT((.9,.95,1.),.7),VIG(.6),dim=.75),'glitch')
A(K(24,'इसे')+0 if 0 else K(24,'होगा,',.25),sh('P3',(.54,.40,.28),(.54,.40,.24),F('boodha',.50,.54,1.16,dh=.06,talk=True,blink=0.),dst,VIG(.5),blur=10,dim=.62),'')
# 25 hansi
A(K(25,None,-.05),CUT('hansi',1.30,base=sh('P3',(.32,.42,.40),(.31,.42,.37),**dukB),fy=.71,sh=9.,side_=-1,tilt=.05,**warm),'')
A(K(25,'उसने',-.03),sh('P3',(.40,.42,.42),(.40,.42,.40),F('hansi',.50,.45,.60,dh=.04,rot=lambda t:.03*sin(t*9)*np.exp(-t),open_=.6),dst,**dukB),'')
A(K(25,'"अंकल,',-.05),sh('P3',(.32,.42,.38),(.31,.42,.35),F('baat',.48,.46,.68,dh=.05,talk=True,pins=[(420,1500,260,22,16,1.3,0)]),dst,**dukB),'')
A(K(25,'भूत'),sh('P3',(.36,.42,.38),(.36,.42,.34),F('hansi',.50,.48,.80,dh=.05,talk=True,rot=lambda t:.025*sin(t*8)),dst,**dukB),'whip')
# 26 nahi hansa
A(K(26,None,-.05),sh('P3',(.54,.42,.34),(.54,.42,.32),F('boodha',.50,.50,.84,dh=.02,nod=.2,open_=0.,blink=lambda t:hits(t,1.5,1.,.14)),VIG(.4),blur=9,dim=.72),'glitch')
A(K(26,'वो'),sc('P3',(.50,.52,.60),(.50,.50,.48),F('boodhaC',.52,lambda t:.40+.03*s(.2,1.3,t),lambda t:.46+.34*s(.2,1.3,t),dh=0,open_=.15,nod=.4),VIG(.5),blur=5,dim=lambda t:.8 if 0 else .75) if 0 else sh('P3',(.50,.48,.52),(.50,.47,.42),F('boodhaC',.52,lambda t:.42+.04*s(.2,1.5,t),lambda t:.50+.42*s(.2,1.5,t),dh=0,open_=.15,nod=.4),VIG(.55),DIM(lambda t:1-.30*s(.3,1.6,t)),blur=7,dim=.75),'')
# 27 chetavni
A(K(27,None,-.10),sh('P3',(.52,.45,.30),(.52,.45,.27),F('boodhaC',.54,.46,.96,dh=.04,talk=True,blink=0.),VIG(.65),blur=10,dim=.45),'')
A(K(27,'सिर्फ'),sh('N3',(.5,.45,.30),(.5,.45,.28),CAMB(-.22,1.58,2.60,turn_=lambda t:pi*s(.15,.55,t),ang=0.,shadow=0),VIG(.5),blur=10,dim=.4),'')
A(K(27,'दो',-.10),sh(blk((10,8,10),(30,26,40)),None,None,F('boodhaC',.50,.50,1.40,dh=.05,talk=True,blink=0.,lit='dark',dark=.10,nod=.3),VIG(.6)),'zoom')
A(K(27,'कभी'),sh(blk((10,8,10),(30,22,46)),None,None,F('boodhaC',.50,.62,2.05,dh=.05,talk=True,blink=0.,lit='dark',dark=.10,nod=.2,shake=.6),VIG(.7)),'')
# 28 paise
A(K(28,None,-.08),sc('P3',(.50,.66,.46),(.50,.68,.40),O('boodha',.50,.87,.66,v=True,shadow=0),OCC(.728),NOTES(.50,.785,.075,fall=.62),O('pahunch',lambda t:.86-.26*s(.05,.55,t)+.34*s(.95,1.5,t),lambda t:.86-.02*s(.1,.5,t),.46,shadow=0,breathe=0),dst),'fade')
A(K(28,'लेकिन',-.05),sh('P3',(.32,.42,.38),(.32,.42,.35),F('uljhan2',.50,.50,.96,dh=.04,looky=5,look=lambda t:5-9*s(.6,.7,t),open_=0.),dst,**dukB),'')
A(K(28,'दुकानदार'),sc('P3',(.50,.51,.62),(.50,.53,.53),O('boodha',.50,.87,.66,v=True,shadow=0),OCC(.728),NOTES(.50,.785,.075),dst,VIG(.45)),'')
A(K(28,'गिने'),sh('P3',(.54,.42,.32),(.54,.42,.28),F('boodha',.50,.50,.92,dh=.07,open_=0.,blink=0.,nod=.2),VIG(.5),blur=9,dim=.65),'zoom')
# 29
A(K(29,None,-.1),sh('P3',(.56,.42,.36),(.56,.42,.33),F('boodhaS',.50,.47,.76,dh=.04,look=-4,open_=0.),VIG(.35),blur=9,dim=.75),'')
A(K(29,'"याद',-.06),sh('P3',(.54,.42,.32),(.54,.42,.30),F('boodha',.50,.50,.94,dh=.05,talk=True,blink=0.),VIG(.45),blur=9,dim=.65),'')
A(K(29,'जो',-.05),lambda t,u,T_:lens(t,u,T_,.78,1.15,PH2,0.,'N3','N3'),'fade')
A(K(29,'जरूरी'),sh('P3',(.54,.42,.28),(.54,.42,.25),F('boodha',.50,.54,1.18,dh=.05,talk=True,blink=0.),VIG(.6),blur=10,dim=.5),'')
# 30
A(K(30,None,-.1),sc('P2',(.52,.60,.80),(.56,.60,.78),CHAAL('chalS',.50,.90,.40,x2=.82,hz=.95,refl=.15),GLOW(.60,.42,.10,.16,(70,150,230),.35),dst,mist(.25,y=.86,col=(120,96,84))),'whip')
A(K(30,'लेकिन',-.05),sh('P2',(.62,.47,.36),(.63,.47,.30),F('boodha',.545,.52,.22,dh=.02,dark=.90,rimx=.4,open_=0.,blink=0.),VIG(.5),TINT((1.05,.9,.8),.9),DIM(lambda t:1-.55*s(.9,1.3,t))),'fade')
A(K(30,'यही'),sh('N1d',(.5,.45,.50),(.5,.45,.44),F('khauf',.5,.48,.80,dh=.08,lit='off',dark=.15,look=lambda t:3*sin(t*23),blink=0.,shake=.8,rimx=1.2,open_=.6),VIG(.6),blur=9,dim=.8,lamp=0.),'glitch')
A(K(30,'गूंजने'),sh('N1d',(.5,.45,.44),(.5,.45,.40),GHOST('boodha',.5,.50,1.1,lambda t:.55*sin(min(1,t/1.2)*pi),lit='off',dark=.2,talk=False,open_=0.),VIG(.7),blur=12,dim=.6,lamp=0.),'fade')
# 31 ghar
A(K(31,None,-.12),sc('B1',(.50,.52,.96),(.44,.54,.78),CHAAL('chalS',.86,.94,.58,x2=.56,hz=.9,flip=True,refl=.2),PARDA1,ngt),'black')
A(K(31,'चांद'),sh('B1',(.35,.48,.36),(.35,.48,.34),CAMB(.25,1.10,1.35,turn_=lambda t:pi*s(.45,1.05,t),ang=lambda t:2*pi/12*3*s(.7,1.05,t),shadow=0),O('haathK',lambda t:1.07-.155*s(.0,.35,t),1.05,.72,rot=lambda t:-.16*s(.45,1.05,t),shadow=0,breathe=0),VIG(.35),blur=10,dim=.6),'whip')
A(K(31,'अपने'),sh('B1',(.60,.44,.50),(.60,.44,.47),O('click',.5,1.62,1.52,y2=1.66,h2=1.60,shadow=0,wind=6),SHOT(.62),FLASH(.68,.3,v=.9),ngt,blur=6),'')
# 32 photo
gp=lambda d=1.:CF('kamra',dev=d)
A(K(32,None,-.08),RH(.50,.52,.64,.72,cf=gp(lambda t:.25+.9*s(.0,.8,t))),'flash')
A(K(32,'लेकिन'),RH(.20,.40,1.25,1.35,cf=gp(),dx=.03),'')
A(K(32,'कांच'),RH(.32,.60,1.5,1.7,cf=gp(),dx=.08,dy=.10,trem=1.3),'')
A(K(32,'टूटा'),RH(.525,.84,2.3,2.6,cf=gp(),trem=1.5),'zoom')
# 33
A(K(33,None,-.08),sh('B1',(.60,.42,.44),(.58,.42,.40),F('photo',.52,.36,.52,dh=.05,look=lambda t:-3-9*s(.55,.65,t),looky=lambda t:7*(1-s(.55,.65,t)),blink=lambda t:hits(t,.6,1.)),ngt,blur=6),'')
A(K(33,'असली',-.05),sc('B2',(.52,.58,.70),(.55,.64,.46),O('gilas',.56,.86,.19,v=True,breathe=0,shadow=.4),CHAMAK(0,0,at=.9,d=.7,w=26,box=(.5,.6,.10,.4)),DUST(.4,col=(110,180,240))),'whip')
# 34
A(K(34,None,-.06),sh('B1',(.60,.42,.42),(.60,.42,.40),F('hansi',.48,.45,.62,dh=.03,open_=.5,rot=lambda t:.02*sin(t*7)),ngt,blur=6),'')
A(K(34,'"लगता',-.05),sh('B1',(.56,.42,.40),(.55,.42,.37),F('baat',.50,.46,.70,dh=.05,talk=True,pins=[(420,1500,260,18,14,1.2,0)]),ngt,blur=6),'')
# 35 hawa
A(K(35,None,-.06),sc('B3',(.52,.44,.74),(.52,.44,.64),KAPDA([(.335,.36,.075,.27,30),(.69,.36,.085,.27,34)],1.1,lambda t:.4+1.1*s(.2,.7,t)),HAWA(.75,at=.35,d=1.5),dim=1.25),'')
A(K(35,'और',-.10),sc('B2',(.50,.62,.70),(.50,.66,.62),O('gilas',.62,.86,.19,v=True,breathe=0,shadow=.4),O('kitab',lambda t:.36-.10*s(.35,.75,t)*0+.06*s(.2,.75,t),lambda t:.87+.55*max(0,t-.75)**2*2.6,.17,v=True,breathe=0,rot=lambda t:.10*sin(t*20)*s(.1,.3,t)*(t<.75)+1.8*max(0,t-.72),shadow=0),HAWA(.6,at=0.,d=1.2)),'whip')
A(K(35,'नीचे',.12),sc('B1',(.32,.80,.40),(.32,.80,.38),O('kitab',.34,lambda t:.95-.45*(1-min(1,t/.16))**2,.13,v=True,breathe=0,rot=lambda t:-.5*(1-min(1,t/.16)),shadow=.4),SHAKE(9,9.,.16),DUST(.3)),'')
# 36
A(K(36,None,-.10),sc('B1',(.34,.62,.72),(.34,.64,.66),O('kitab',.44,.95,.10,v=True,breathe=0),O('jhuk',.345,.95,lambda t:.50,rot=lambda t:-.10+.10*s(.1,.9,t),v=True,refl=.25,breathe=9),PARDA1),'')
A(K(36,'और',-.05),sc('B2',(.55,.62,.50),(.56,.64,.42),O('gilas',.56,.86,.19,v=True,breathe=0,shadow=.4,rot=lambda t:-.30*s(.95,1.15,t)),O('pahunch',lambda t:1.02-.27*s(.05,.95,t),.80,.50,shadow=0,breathe=0,rot=lambda t:.05*sin(t*3)),VIG(.35)),'whip')
# 37 toota
def girta(t,u,T_):
    t=t*.62;im,v=place('B2',t,u,(.56,.70,.42),(.56,.80,.40),5,.6);z=.62;y=.42+1.5*t*t*.55;return O('gilas',.5-.03*t,y+.32,z,rot=-.30-2.4*t,breathe=0,shadow=0,lit='B2',mb=0)(im,t,u,T_,'B2',None)
girta.key='B2'
A(K(37,None,-.12),girta,'')
A(K(37,'टूट'),sc('B1',(.36,.86,.30),(.36,.86,.27),O('toota',.36,.945,.145,v=True,breathe=0,shadow=.3),FLASH(0.,.3,v=.8),SHAKE(16,7.,0.),CHAMAK(0,0,at=.5,d=.8,w=30,box=(.5,.6,.25,.3))),'zoom')
A(K(37,'और',-.05),RH(.525,.80,1.35,1.5,cf=gp(),trem=1.4),'')
A(K(37,'ठीक'),sc('B1',(.36,.80,.50),(.36,.80,.44),O('toota',.36,.93,.12,v=True,breathe=0,shadow=.3),lambda im,t,u,T_,key:im*1.),'fade')
A(K(37,'जैसा'),CUT('shock',1.62,cy=.44,open_=lambda t:1.05+.1*sin(t*40),sweat=.6),'')
# 38
A(K(38,None,-.08),sh('B1',(.52,.44,.46),(.50,.44,.42),O('click',.5,1.70,1.60,y2=1.74,h2=1.68,shadow=0,wind=6,flip=False),ngt,blur=6),'whip')
A(K(38,'इस',-.05),sc('B3',(.51,.38,.62),(.50,.38,.54),PARDA,FINDER,SHOT(1.45),dim=1.35),'')
# 39
A(K(39,None,-.10),RH(.50,.48,.70,.78,cf=CF('billi',dev=lambda t:.1+1.0*s(.1,1.1,t))),'flash')
A(K(39,'काली'),RH(.49,.60,1.7,2.0,cf=CF('billi'),trem=1.2),'zoom')
# 40 ek second
A(K(40,None,-.35),sc('B3',(.50,.38,.70),(.50,.38,.66),PARDA,dim=1.3),'black')
A(K(40,2,-.12) if 0 else K(40,'दो',-.10),sh('B1',(.60,.42,.32),(.60,.42,.30),F('shock2',.50,.50,1.02,dh=.03,blink=0.,open_=.4,look=lambda t:-6+3*sin(t*9)),VIG(.4),blur=9),'')
A(K(40,'तीन',-.10),sc('B3',(.50,.40,.48),(.50,.40,.44),PARDA,VIG(.5),dim=1.3),'')
# 41 billi
A(K(41,None,-.05),sc('B3',(.51,.40,.60),(.50,.40,.52),PARDA,O('billiK',lambda t:.80-.26*min(1,t/.62),lambda t:.60-.28*min(1,t/.62)+.24*min(1,t/.62)**2,.17,v=True,breathe=0,shadow=0,a=lambda t:1. if t<.66 else 0.,rot=lambda t:.15-.35*min(1,t/.62)),O('billi',.505,.555,.20,v=True,shadow=0,a=lambda t:0. if t<.66 else 1.,rimx=1.5,warp=lambda x,y,t:(x+10*sin(t*3)*s(700,950,x)*s(900,1100,y),y)),dim=1.3),'')
A(K(41,'खिड़की'),sc('B3',(.505,.46,.27),(.505,.45,.21),O('billi',.505,.555,.20,v=True,shadow=0,rimx=1.7,warp=lambda x,y,t:(x+14*sin(t*3)*s(700,950,x)*s(900,1100,y),y)),VIG(.4),blur=2.5,dim=1.35),'zoom')
# 42
A(K(42,None,-.05),sh('B1',(.58,.42,.40),(.58,.42,.34),F('shock',.5,.47,.70,dh=.14,open_=.8,blink=0.,wind=14),SPEED(lambda t:.35*s(.1,.3,t)),blur=7),'zoom')
A(K(42,'आने'),sh('B2',(.5,.5,.44),(.5,.5,.40),O('cam3',.5,.98,.74,h2=.80,breathe=0,shadow=.6),CHAMAK(0,0,at=.2,d=.8,box=(.5,.5,.4,.5)),VIG(.35),blur=7,dim=.8),'whip')
# 43 koi use bhi
A(K(43,None,-.08),sc('B3',(.50,.34,.30),(.50,.34,.36),F('hansi',.52,.62,.36,dh=0,lit='B1',open_=.4),PARDA,VIG(.4),dim=1.2) if 0 else sh('B1',(.52,.44,.52),(.52,.44,.48),F('hansi',.46,.46,.52,dh=.02,open_=.4,rot=lambda t:.02*sin(t*5)),ngt,blur=5),'')
A(K(43,'उस',-.05),sc('B12',(.50,.52,.60),(.50,.52,.50),O('chhaya',.505,.790,.27,v=True,lit='shadow',shadow=.6,refl=.4,a=lambda t:.95*s(.0,.9,t)),FOG(.6,y=.72),VIG(.6),dim=.75),'black')
A(K(43,'कोई'),sc('B12',(.505,.56,.30),(.505,.55,.22),O('chhaya',.505,.790,.27,v=True,lit='shadow',shadow=.6,refl=.4,a=.96),FOG(.5,y=.80),VIG(.7),blur=1.5,dim=.7),'fade')
# 44 do din
A(K(44,None,-.10),sc('B4',(.46,.52,.80),(.48,.52,.72),O('chal',.48,.84,lambda t:.36+.10*min(1,t/2),v=True,warp=QC(1.0)),day),'flash')
A(K(44,'हाथ'),sh('B4',(.60,.42,.44),(.60,.42,.41),O('click',.5,1.62,1.52,h2=1.60,y2=1.66,shadow=0,wind=8),SHOT(.35),SHOT(.95),FLASH(.40,.25,v=.5),day,blur=6),'whip')
A(K(44,'नहीं'),sh('P4',(.40,.45,.5),(.42,.45,.47),O('camF',.5,1.02,.80,breathe=0,shadow=0),SHOT(.12),SHOT(.50),day,blur=7),'zoom')
# 45 dost
A(K(45,None,-.06),sh('P4',(.42,.45,.56),(.42,.45,.52),F('dostH',.50,.40,.46,dh=.03,open_=.7,rot=lambda t:.02*sin(t*4)),FINDER,SHOT(1.15)),'')
A(K(45,'फोटो',.35) if 0 else K(45,'फोटो')+1.02,DS(.50,.50,.70,.78,cf=CF('dost',dev=lambda t:.25+.9*s(.0,.7,t))),'flash')
A(K(45,'जमीन'),DS(.80,.76,1.6,1.8,cf=CF('dost')),'zoom')
# 46
A(K(46,None,-.05),sh('P4',(.42,.42,.44),(.42,.42,.42),F('dostH',.50,.42,.54,dh=.03,open_=.8,rot=lambda t:.03*sin(t*8)),day,blur=6),'')
A(K(46,'"मेरा',-.05),sh('P4',(.42,.42,.40),(.42,.42,.37),F('dostH',.48,.44,.62,dh=.05,talk=True,pins=[(1250,1600,220,16,20,1.4,0)]),day,blur=6),'')
A(K(46,'आज'),sh('P4',(.44,.42,.40),(.44,.42,.36),F('dostH',.50,.46,.78,dh=.05,talk=True,rot=lambda t:.03*sin(t*6),look=4),day,blur=7),'whip')
# 47
def phgir(t,u,T_):
    im,_=place('P4',t,u,(.42,.62,.44),(.42,.78,.42),4,.95);p=max(0.,t-.28);y=.62+1.9*p*p;im=O('phone',.52+.05*t,y,.42,rot=.25+3.6*p,breathe=0,shadow=0,lit='P4')(im,t,u,T_,'P4',None);return O('pahunch',.62+.02*t,.42-.05*t,.46,rot=-.25,breathe=0,shadow=0,lit='P4')(im,t,u,T_,'P4',None) if t<.8 and 0 else im
phgir.key='P4'
A(K(47,None,-.06),sh('P4',(.42,.42,.44),(.42,.42,.42),F('dostS',.50,.42,.54,dh=.04,open_=.5,blink=0.),O('phone',.60,lambda t:.95+1.6*max(0,t-.25)**2,.24,rot=lambda t:.3+2.5*max(0,t-.2),shadow=0,breathe=0),day,blur=6),'')
A(K(47,'फिसलकर'),phgir,'whip')
A(K(47,'जमीन'),sc('P4',(.22,.86,.22),(.22,.86,.20),O('phone',.22,lambda t:.93-.10*np.exp(-t*9)*abs(cos(t*16)),.135,v=True,rot=lambda t:1.45+.12*np.exp(-t*7)*sin(t*30),breathe=0,shadow=0),SHAKE(14,8.,0.),DUST(.3)),'')
A(Z(47,.02),CUT('dostJ',1.34,base=sh('P4',(.42,.42,.44),(.42,.42,.42),blur=8),fy=.74,sh=8.,tilt=.055,side_=-1,sweat=0.,**warm),'')
# 48
A(K(48,None,.28),sc('B4',(.55,.46,.70),(.55,.44,.56),GLOW(.55,.34,.30,.55,(70,120,150),.45),O('chal',.55,1.02,.86,h2=.98,y2=1.10,warp=QC(1.0),shadow=0),SPEED(.30),day,blur=2.5),'zoom')
# 49
A(K(49,None,-.05),sc('P4',(.42,.54,.84),(.42,.54,.76),O('chhata',.40,1.20,lambda t:.98,shadow=0,rot=lambda t:-.03*np.exp(-t*4)*sin(t*20)),RAIN(lambda t:.9*s(.25,1.0,t)),TINT((1.02,.94,.88),.75)),'')
A(K(49,'पास')+.35,sh('P4',(.42,.42,.40),(.42,.42,.37),F('chhata',.52,.44,.86,dh=.04,open_=.75,blink=lambda t:hits(t,.5,1.)),RAIN(.9,sp=2.6),TINT((1.02,.94,.88),.75),blur=6),'')
A(K(49,'और',-.05),sc('B11',(.44,.50,.80),(.46,.50,.70),O('haathU',.40,1.28,1.05,shadow=0,rot=lambda t:.02*sin(t*5)),day),'whip')
A(K(49,'पास')+3.3 if 0 else K(49,'जवाब'),sh('B11',(.42,.42,.40),(.42,.42,.36),F('haathU',.50,.48,.80,dh=.06,blink=lambda t:hits(t,.4,1.)),day,blur=7),'')
# 50
A(K(50,None,-.05),sc('P4',(.42,.52,.80),(.42,.52,.76),O('dostJ',.30,1.20,.95,shadow=0),O('chai',.64,1.20,.95,shadow=0,flip=True),TINT((.8,.95,1.12),.8),FOG(.25,y=.85,col=(190,205,215))),'fade')
A(K(50,'इंतजार'),lambda t,u,T_:TINT((.95,1.,1.05),.35)(CLOCK(t,u,T_,.16,.13,lambda q:9*60+q*55),t,u,T_,'N2'),'fade')
# 51
def jeb(t,u,T_):
    im=sc('P4',(.40,.46,.60),(.42,.46,.54),F('shant',.50,.40,.50,dh=.03,look=5,blink=lambda t:hits(t,.5,1.)),day,blur=5)(t,u,T_);n=5
    for i in range(n):
        a=i/n*2*pi+t*.9;x=.5+.36*cos(a);d=sin(a);C=CF(['kamra0','dost','billi','click','khidki'][i])(0) if 0 else JC[i];h,w=C.shape[:2];q=(.17+.03*d)*W/w;r=.12*sin(t*1.5+i*2);c,s_=cos(r),sin(r);y=.46+.27*d;M=f32([[q*c,-q*s_,x*W-(w/2*q*c-h/2*q*s_)],[q*s_,q*c,y*H-(w/2*q*s_+h/2*q*c)]]);im=flat(C,im,M,f32([1.,1.,1.])) if d>-.35 else im
    return im
JC=[thumb(PIX[k]) for k in('kamra','dost','billi','click','imarat')];jeb.key='P4'
A(K(51,None,-.05),jeb,'whip')
A(K(51,'लेकर'),sc('B4',(.52,.46,.62),(.52,.44,.52),O('chal',.52,1.04,.92,h2=1.04,y2=1.14,warp=QC(1.05),shadow=0),day,blur=2.5),'')
# 52 parchhai
def bichhi(names,pts,c0,c1,bg='B2',dim=.55,**k):
    return sc(bg,c0,c1,*[PIC(CF(n),p) for n,p in zip(names,pts)],dim=dim,**k)
def quad(x,y,w,r=0.,h=None,k=.62):
    """mez par leti photo: beech, chaudai, ghumav; k: kitni leti hui"""
    h=(h or w*1460/1660);c,s_=cos(r),sin(r);ar=4013/2258;P=[]
    for dx,dy in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)):
        X_=dx*w;Y_=dy*h;xx=X_*c-Y_*s_;yy=(X_*s_+Y_*c)*k*ar;p=1+.35*(yy);P.append((x+xx*p,y+yy))
    return P
A(K(52,None,-.10),sc('B2',(.46,.86,.50),(.56,.86,.44),PIC(CF('click'),quad(.36,.84,.13,-.12)),PIC(CF('sadak'),quad(.52,.86,.135,.08)),PIC(CF('imarat'),quad(.67,.84,.13,-.05)),VIG(.5),dim=.75),'black')
A(K(52,'एक'),RH(.60,.52,1.0,1.12,cf=CF('sadak'),trem=.8),'fade')
A(K(52,'एक',0)+1.95 if 0 else K(52,'काली',-.42),RH(.785,.585,3.0,3.6,cf=CF('sadak'),trem=1.2),'glitch')
# 53
A(K(53,None,-.05),sh('B1',(.58,.42,.42),(.58,.42,.39),F('uljhan2',.50,.50,.98,dh=.04,looky=6,look=lambda t:4*sin(t*2),open_=0.),ngt,blur=7),'')
def daag(im,t,u,T_,key):
    x,y=.545,.40;g=np.exp(-((np.hypot((U+W/2-x*W)*1.1,(V+H/2-y*H))/(46+8*sin(t*2)))**3));return im*(1-.75*g)[...,None]
A(K(53,'लेंस'),lambda t,u,T_:O('pahunch',.86-.16*s(.2,.9,t)+.03*sin(t*8)*(t>.8),.78,.70,breathe=0,shadow=0,lit='B1')(daag(lens(t,u,T_,.95,1.05,PH2,0.,'B1','B1'),t,u,T_,''),t,u,T_,'B1',None),'zoom')
# 54 har photo mein paas
A(K(54,None,-.08),RH(.55,.50,.72,.78,cf=CF('sadak'),trem=.5),'')
A(K(54,'और',-.05),RH(.785,.585,2.0,2.1,cf=CF('sadak'),trem=.9),'zoom')
A(K(54,'हर'),RH(.72,.55,1.65,1.75,cf=CF('imarat'),trem=1.1),'flash')
A(K(54,'पास'),RH(.70,.42,1.25,1.42,cf=CF('peeche'),trem=1.6),'flash')
# 55
A(K(55,None,-.08),sc('P4',(.54,.60,.40),(.60,.61,.24),O('chhaya',.63,.690,.150,v=True,lit='shadow',shadow=.4,a=.96),TINT((1.05,.95,.86),.35),VIG(.5),dim=.8),'fade')
A(K(55,'फिर',-.05),sc('B4',(.66,.52,.60),(.72,.55,.42),O('chhaya',lambda t:.85-.030*s(.3,1.4,t),.735,.42,v=True,lit='shadow',shadow=.4,a=.96),TINT((1.05,.95,.86),.30),VIG(.55),dim=.72),'black')
A(K(55,'और',-.02),RH(.36,.46,.80,.86,cf=CF('peeche',dev=lambda t:.05+.42*s(.2,1.7,t)),trem=.6),'black')
A(K(55,'वो',0)+0 if 0 else K(55,'ठीक',-.22),RH(.66,.36,1.15,1.35,cf=CF('peeche'),trem=2.),'glitch')
A(K(55,'खड़ी'),CUT('khauf',1.62,open_=lambda t:1.+.12*sin(t*38),fy=.565,cy=.46,hh=490,tilt=-.045,col=(40,14,22),line=(110,90,120)),'')
# 56 kamra band
def kundi(t,u,T_):
    im,v=place('B1',t,u,(.905,.46,.19),(.905,.46,.17),0,1.15);return O('pahunch',lambda t:.98-.34*s(.0,.35,t)-.10*s(.55,.80,t),.80,.80,rot=-.20,breathe=0,shadow=0,lit='B1')(im,t,u,T_,'B1',None)
kundi.key='B1'
A(K(56,None,-.12),sc('B1',(.70,.52,.60),(.76,.52,.50),O('peeth',.835,.965,.66,v=True,refl=.2,breathe=6),PARDA1,ngt),'black')
A(K(56,'दरवाजा'),kundi,'')
A(K(56,'फिर',-.05),sh('B1',(.40,.45,.44),(.40,.45,.40),F('shant',.50,.42,.62,dh=.05,look=0,blink=lambda t:hits(t,.5,1.)),O('camB0',.5,lambda t:1.75-.62*s(.25,.9,t),.72,breathe=0,shadow=0),VIG(.4),blur=8),'')
A(K(56,'अपनी'),lambda t,u,T_:FLASH(2.60,.35)(SHOT(2.56)(lens(t,u,T_,.72,1.0,SELF_,0.,'B1','B1'),t,u,T_,''),t,u,T_,''),'whip')
SELF_=sh('B1',(.60,.42,.62),(.60,.42,.60),F('shant',.5,.5,.62,dh=0,look=0,blink=0.),blur=3)
# 57
A(K(57,None,-.08),CAMHAND(1279,900,.80,.84,lambda t:0.,bg=('B1',(.52,.45,.42)),key='B1',cf=CF('self0',dev=.1)),'')
A(K(57,'फिर',-.05),CAMHAND(1279,1010,.98,1.12,lambda t:.04+.68*s(.25,1.95,t),bg=('B1',(.52,.45,.42)),key='B1',cf=CF('self0',dev=.12)),'')
# 58-60
A(Z(57,.25),RH(.36,.50,.78,.84,cf=CF(lambda t:[('self0',1.-s(1.0,2.6,t)),('self1',s(1.0,2.6,t))],dev=lambda t:.05+1.*s(.1,1.2,t)),trem=.7),'fade')
A(K(59,None,-.10),RH(.52,.46,1.0,1.25,cf=CF('self1'),dx=.10,dy=-.02,trem=1.1),'')
A(K(59,'काला',-.05),RH(.725,.40,2.2,2.6,cf=CF('self1'),trem=1.3),'glitch')
A(K(60,None,-.04),sh(blk(),None,None,F('aaravM',.50,.52,1.10,dh=.14,lit='dark',dark=.28,nod=.15,wind=4,open_=0.),GLINT('aaravM',.50,.52,1.10,lensM,lambda t:.10+1.1*np.exp(-((t-.75)/.16)**2),dh=.14),VIG(.7)),'zoom')
A(K(60,'तरफ'),sh(blk(),None,None,F('aaravM',.50,.50,1.9,dh=.05,lit='dark',dark=.22,nod=.1,wind=2,open_=0.),VIG(.7)),'')
# 61
A(K(61,None,-.35),sh('B1',(.60,.42,.40),(.60,.42,.36),F('khauf',.5,.47,.72,dh=.05,shake=.9,look=lambda t:2.5*sin(t*29),blink=0.,nod=.15,open_=.7),VIG(.5),blur=8,dim=.8),'black')
A(K(61,'उसने'),sh('B1',(.60,.42,.34),(.60,.42,.32),F('khauf',.5,.42,1.10,dh=.04,shake=.8,look=lambda t:-14*s(.35,.5,t),blink=lambda t:hits(t,.25,1.),nod=.15,open_=.6),VIG(.5),blur=9,dim=.8),'')
# 62 kaanch
def KAANCH(two=False,z=(.44,.33,.30),z1=(.44,.33,.24)):
    def f(t,u,T_):
        im,v=place('B1',t,u,z,z1,0,1.05);q=F('khauf',.52,.60,.46,dh=.05,lit='B9',blink=0.,shake=.5,look=lambda t:2*sin(t*17),open_=.6)(im.copy(),t,u,T_,'B9');bars=np.clip((im.max(2)-im.min(2)-26)/30,0,1);d=np.clip((im[...,0]-im[...,2]-14)/22,0,1)[...,None];return im*(1-.70*d)+q*.74*d
    f.key='B1';return f
A(K(62,None,-.08),KAANCH(),'fade')
A(K(62,'और',-.05),sh('B1',(.905,.46,.24),(.905,.46,.17),VIG(.6),DIM(lambda t:.95)),'black')
# 63
A(K(63,None,-.08),RH(.72,.42,1.7,2.0,cf=CF('self1'),trem=1.),'')
def chashme_mein(kind='suraj',k0=2.6,k1=3.3):
    """kaale chashme ke sheeshe mein nishaan"""
    def f(t,u,T_):
        im=blk((8,7,10),(26,22,30))(t,u,T_);h=k0+(k1-k0)*ease(u);im=F('aaravM',.5,.42,h,dh=0,lit='dark',dark=.20,nod=.1,wind=0,open_=0.)(im,t,u,T_,'dark');z=h*H/777
        for lx,g in((612,1.),(833,.85)):
            x=W/2+(lx-722)*z;y=.42*H+(500-388)*z;p=s(.15,.9,t)*g*(.9+.1*sin(t*13));im=icon(im,kind,x,y,86*z,p,col=(150,215,250),glow_=(20,90,190),engr=False,T_=T_)
        return VIG(.55)(im,t,u,T_,'')
    f.key='dark';return f
A(K(63,'एक'),chashme_mein(),'zoom')
A(K(63,'ठीक',-.05),sh('B2',(.5,.45,.3),(.5,.45,.28),O('camF',.5,1.42,1.62,y2=1.36,h2=1.52,breathe=0,shadow=0),CHAMAK(0,0,at=.5,d=1.3,box=(.5,.5,.42,.6),v=.8,col=(120,200,250)),GLOW(.5,.36,.24,.3,(40,110,190),lambda t:.5*s(.3,1.2,t)),VIG(.4),blur=9,dim=.6),'flash')
# 64
A(K(64,None,-.08),sh('B1',(.56,.42,.42),(.56,.42,.38),F('uljhan2',.50,.50,.98,dh=.07,look=lambda t:-3+6*s(.4,.5,t),open_=0.,shake=.4),ngt,blur=7),'')
def ghumaao(t0,t1,n0=0.,n1=1.,bg='B1',**k):
    return sh(bg,(.35,.48,.34),(.35,.48,.32),CAMB(.20,1.25,1.60,turn_=lambda t:pi*(n0+(n1-n0)*s(t0,t1,t)),ang=lambda t:2*pi/12*(3*n0+3*(n1-n0)*s(t0+.2,t1,t)),shadow=0,**k),O('haathK',lambda t:1.18-.20*s(.0,t0*.8+.02,t),1.18,.84,rot=lambda t:-.20*s(t0,t1,t),shadow=0,breathe=0),VIG(.4),blur=10,dim=.55)
A(K(64,'उसने',-.04),ghumaao(.35,.95),'whip')
A(K(64,'लेकिन',-.04),sh('B2',(.5,.52,.5),(.5,.52,.46),CAMB(.5,.97,.86,ang=2*pi/4,shadow=.6),VIG(.45),DUST(.3),blur=5,dim=.65),'')
A(K(64,'तो',-.05),ghumaao(.55,1.2,1.,2.),'zoom')
# 65
A(K(65,None,-.06),sh(blk((10,8,10),(30,26,40)),None,None,F('boodhaC',.50,.48,1.05,dh=.05,blink=0.,lit='dark',dark=.12,nod=.3,open_=.3),SEPIA(.8),VIG(.6)),'glitch')
A(K(65,'आर्यन',-.05),CUT('dar',1.60,cy=.45,look=lambda t:2*sin(t*33),sweat=.9,side_=-1,tilt=.05,**laal),'')
# 66 jaagna
def jaagB(t,u,T_,bg='B2',at=.35,k0=.74,k1=.84):
    im,_=place(bg,t,u,(.5,.52,.50),(.5,.52,.42),6,.62);g=s(at,at+.7,t)*(.86+.14*sin(t*19)*(t<at+1));A_=dict(X=.5,Y=.95,h=k0,h2=k1,shadow=.6,breathe=0,lit=bg);im=O('cam3',**A_)(im,t,u,T_,bg,None)
    if g>0:im=O('cam3g',**{**A_,'shadow':0},a=float(g))(im,t,u,T_,bg,None);im=GLOW(.41,.62,.18,.26,(190,170,30),lambda t:.6*g)(im,t,u,T_,bg)
    return DUST(.3,col=(170,180,120))(im,t,u,T_,bg)
jaagB.key='B2'
A(K(66,None,-.06),jaagB,'black')
A(K(66,'और',-.04),sh('B1',(.60,.42,.40),(.60,.42,.36),F('khauf',.5,.46,.74,dh=.06,lit='teal',shake=.6,looky=8,look=lambda t:2*sin(t*19),blink=0.,open_=.7),GLOW(.5,1.02,.5,.42,(170,150,24),lambda t:.45+.08*sin(t*5)),VIG(.45),blur=8,dim=.6),'')
A(Z(66,-.25),lambda t,u,T_:lens(t,u,T_,.95,1.5,None,.9,'B2','B2'),'zoom')
# 67
TB=dict(bg=('B1',(.52,.45,.42)),dim=.36)
name_=lambda p:[('आरव।',190,830,1290,p)]
A(K(67,None,-.05),RH(.55,.52,.72,.80,cf=CF('self1'),trem=2.2),'')
A(K(67,'उस',-.03),RH(.60,.78,.98,1.08,cf=CF('self1',lines=name_(lambda t:.45*s(.7,2.2,t))),trem=1.2,dy=.14),'')
A(K(67,'आरव।',-.45),RH(.50,1.10,1.35,1.5,cf=CF('self1',lines=name_(lambda t:.45+.7*s(.05,.6,t))),trem=1.6),'')
A(K(67,'आरव।',.30),sh(blk(),None,None,F('aaravM',.50,.50,1.15,dh=.10,lit='dark',dark=.25,nod=.2,wind=4,open_=0.),GLINT('aaravM',.50,.50,1.15,lensM,lambda t:.10+1.1*np.exp(-((t-.40)/.14)**2),dh=.10),VIG(.7)),'glitch')
# 68
L2=lambda p:[('आरव।',132,830,1226,1.1),('दूसरी जादुई चीज कैमरा नहीं है।',104,830,1380,p)]
A(K(68,None,-.05),RH(.50,.98,.90,.96,cf=CF('self1',lines=L2(lambda t:.35*s(.6,1.6,t)))),'')
A(K(68,'"दूसरी',-.05),RH(.50,1.17,1.12,1.18,cf=CF('self1',lines=L2(lambda t:.35+.8*s(.0,2.0,t))),trem=1.3),'')
A(K(68,'नहीं',-.05),CUT('uljhan2',1.55,cy=.45,look=lambda t:-6+12*s(.3,.36,t),**neela),'')
# 69
A(K(69,None,-.10),sh('B1',(.60,.42,.40),(.60,.42,.35),F('dar',.5,.50,.96,dh=.08,shake=1.5,look=lambda t:7*sin(t*7),blink=0.),VIG(.45),blur=8,dim=.8),'zoom')
def atki(t,u,T_):
    j=.10*sin(t*46)*s(.35,.5,t)
    return sh('B1',(.35,.48,.34),(.35,.48,.31),CAMB(.20+.004*sin(t*51)*(t>.4),1.25,1.60,turn_=j,ang=pi,shadow=0,glow=.8),O('haathK',lambda t:1.18-.20*s(.0,.3,t)+.004*sin(t*51),1.18,.84,rot=.8*j,shadow=0,breathe=0),VIG(.4),blur=10,dim=.5)(t,u,T_)
atki.key='B1'
A(K(69,'उसने',-.03),atki,'whip')
A(K(69,'लेकिन',-.02),sh('B1',(.60,.42,.34),(.60,.42,.31),F('dar2',.5,.52,1.12,dh=.05,shake=1.2,looky=8,look=lambda t:3*sin(t*13),blink=lambda t:hits(t,.3,1.),lit='teal'),VIG(.5),blur=9,dim=.7),'')
# 70 khud chalta hai
def NIKAS(cf,out,bg='B2',c0=(.5,.60,.62),c1=(.5,.62,.52),X=.5,Y=.835,h=.36,glow=.9,dim=.72,lit=None,extra=(),flash_=None,ang=pi,turn_=0.):
    """mez par akela camera khud photo nikalta hai"""
    def f(t,u,T_):
        im,v=place(bg,t,u,c0,c1,2.5,dim);k=lit or bg;im=CAMB(X,Y,h,ang=ang,turn_=turn_,v=True,glow=glow,shadow=.6,lit=k)(im,t,u,T_,k,v);z=h*2258/1136/4013;q=out(t);cx=X+(630-714)*z;y0=Y+(975-1136)*h/1136;w=560*z;L=.300*h/.36
        if q>0:pts=lambda t:[(cx-w/2,y0),(cx+w/2,y0),(cx+w/2*(1+.40*q),y0+L*q),(cx-w/2*(1+.40*q),y0+L*q)];im=PIC(cf,pts,vis=lambda t:max(.02,q),sd=.4)(im,t,u,T_,k,v)
        for e in extra:im=e(im,t,u,T_,k,v) if getattr(e,'view',0) else e(im,t,u,T_,k)
        return im
    f.key=bg;return f
A(K(70,None,-.05),NIKAS(CF('wall2',dev=.15),lambda t:0.,c0=(.5,.60,.72),c1=(.5,.60,.62)),'black')
A(K(70,'कैमरे'),NIKAS(CF('wall2',dev=lambda t:.1+.5*s(.8,2.,t)),lambda t:.22*s(.0,.15,t)+.22*s(.3,.45,t)+.26*s(.6,.75,t)+.3*s(.95,1.1,t),c0=(.49,.70,.44),c1=(.49,.74,.38)),'zoom')
# 71 deewar
A(K(71,None,-.08),RH(.50,.52,.72,.80,cf=CF('wall2',dev=lambda t:.3+.8*s(.0,.8,t))),'flash')
A(K(71,'और',-.05),sc('B7',(.38,.44,.80),(.38,.43,.62),NISH(cam=lambda t:s(.4,1.1,t),chashma=lambda t:s(.8,1.5,t)),FOG(.4,y=.85,col=(90,86,40)),VIG(.5)),'fade')
A(K(71,'एक',0) if 0 else K(71,'कैमरे',-.35),sc('B7',(.262,.42,.34),(.262,.42,.26),NISH(cam=1.),VIG(.5)),'')
A(K(71,'काले',-.40),sc('B7',(.500,.42,.34),(.500,.42,.26),NISH(chashma=1.),VIG(.5)),'whip')
# 72
L3=lambda p,q:[('जब ये दोनों चीजें मिलेंगी,',118,830,1225,p),('तो छुपा हुआ दरवाजा खुलेगा।',118,830,1375,q)]
A(K(72,None,-.06),RH(.50,1.04,.98,1.04,cf=CF('wall2',lines=L3(lambda t:.2+.95*s(.3,2.0,t),0.))),'')
A(K(72,'तो',-.05),RH(.50,1.17,1.12,1.18,cf=CF('wall2',lines=L3(1.1,lambda t:1.1*s(.0,.72,t))),trem=1.2),'')
A(K(72,'दरवाजा',.30),sc('B8',(.5,.58,.44),(.5,.60,.30),GLOW(.5,.5,.04,.5,(190,205,130),lambda t:.4+.2*sin(t*6)),FOG(.5,y=.86,col=(96,104,70)),VIG(.6),dim=1.15),'black')
# 73
A(K(73,None,-.10),sh('B1',(.56,.42,.50),(.56,.42,.46),F('photo',.50,.34,.48,dh=.04,looky=6,look=0,lit='teal'),VIG(.45),blur=7,dim=.6),'fade')
# 74 kathputli
def kathputli(t,u,T_):
    im=blk((9,8,6),(36,30,14))(t,u,T_);z=1+.10*ease(u);A_=dict(X=.5,Y=1.10,h=1.12*z,breathe=0,shadow=0,lit='teal',dark=.35);im=O('camF',**A_)(im,t,u,T_,'dark',None);zz=1.12*z*H/1136;lx,ly=W/2+(792-714)*zz,1.10*H+(643-1136)*zz;d=np.hypot(U+W/2-lx,V+H/2-ly);im+=((np.exp(-(d/(150*zz))**2)*.9+np.exp(-((d-185*zz)/(16*zz))**2)*.6)*(.85+.15*sin(t*3)))[...,None]*f32([170,150,26])
    sw=.018*sin(t*2.1);px,py=.5+sw,.93;h_=.50;im=O('dekh',px,py,h_,breathe=3,shadow=.5,rot=.03*sin(t*2.1+.6),dark=.35,lit='teal')(im,t,u,T_,'teal',None);L=np.zeros((H,W),np.uint8);k=h_*H/2670
    for hx,hy,tx in((250,930,.36),(640,930,.64),(470,60,.5)):cv2.line(L,(int((tx+sw*.3)*W),-10),(int(px*W+(hx-466)*k),int(py*H+(hy-2670)*k)),200,2,cv2.LINE_AA)
    return VIG(.5)(im+(L.astype(f32)/255)[...,None]*f32([190,185,170])*.8,t,u,T_,'')
kathputli.key='dark'
A(K(74,None,-.10),kathputli,'zoom')
A(Z(74,1.7),lambda t,u,T_:np.zeros((H,W,3),f32),'black')
