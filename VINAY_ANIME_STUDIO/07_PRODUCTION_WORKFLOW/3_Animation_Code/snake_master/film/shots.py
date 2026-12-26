"""THE SNAKE MASTER: The Boy Who Became the Guardian of Naglok"""
from kamra import *
# ---------- the places of the snakes ----------
F1,F5=floor(.70),floor(.52,.45);M4Q=quad((.660,.925),(.838,.930),(.868,.215),(.805,.225),1.,9.);M4C=((.655,.94),(.845,.945),(.872,.2),(.80,.2))
F6=quad((.33,.96),(.67,.96),(.585,.575),(.415,.575),1.,1.5);S6=flat()
FL6=[(.395,1.),(.333,.80),(.318,.76),(.338,.745),(.36,.60),(.378,.50),(.40,.475),(.44,.46),(.445,.41),(.50,.42),(.555,.41),(.56,.46),(.60,.475),(.622,.50),(.645,.60),(.67,.745),(.682,.76),(.668,.80),(.605,1.)]
FL5=[(-.1,1.1),(-.1,.60),(.50,.585),(.60,.583),(.648,.598),(.668,.600),(.70,.612),(.722,.634),(.745,.637),(.772,.658),(.800,.674),(.838,.700),(.845,.726),(.862,.728),(.89,.752),(.897,.785),(.935,.802),(.95,.815),(1.1,.93),(1.1,1.1)]   # the floor of M5 up to the shops
rnd=np.random.default_rng(3)
pour=lambda sd,n:Crowd(sd,np.stack([rnd.uniform(-1.5,1.6,n),rnd.uniform(1.0,5.2,n)],1),angle=-pi/2,spread=.22,speed=(.30,.52),fan=(.45,1.25))
C5=pour(1,420);C5b=pour(9,330);C1=Crowd(12,scatter(7,250,(-1.7,1.7),(1.0,4.2)),angle=-pi/2,spread=.2,speed=(.22,.40),fan=(.4,1.3))
C4=Crowd(3,np.stack([rnd.uniform(.1,.9,44),rnd.uniform(1.,12.,44)],1),angle=-pi/2,spread=.20,length=(1.6,2.7),thick=.022,speed=(1.5,2.2),bend=.05)
_gap=[(a+(b-a)*k,p+(q-p)*k) for a,b,p,q,n in((.709,.731,.612,.626,11),(.806,.837,.674,.697,24),(.623,.650,.588,.593,6),(.599,.614,.583,.586,4)) for k in np.linspace(.08,.92,n)]
C5s=Crowd(5,onfloor(F5,_gap),to=(.10,1.0),spread=.55,length=(.20,.34),speed=(.17,.30),emerge=True,delay=(-1.1,1.0),bend=1.2)
C8=Crowd(4,np.r_[np.stack([rnd.uniform(.352,.420,13),rnd.uniform(.155,.168,13)],1),np.stack([rnd.uniform(.346,.350,5),rnd.uniform(.10,.15,5)],1)],to=(.415,.56),spread=.34,length=(.16,.27),thick=.027,speed=(.075,.125),emerge=True,delay=(-1.1,1.2),bend=1.6,looks=('kala','ajgar','sona','bhura','slaeti'))
GRILL=[(.378,.112),(.470,.172),(.444,.347),(.345,.292)]
LIE=Crowd(6,scatter(7,330,(-1.7,1.7),(.93,3.9)),to=(0,3.),spread=1.4,length=(.17,.27),speed=(0,.004))
POS=scatter(5,420,(-1.65,1.65),(.96,4.0),gap=.046);BACKS=Flock(2,POS,BACK,(.080,.112))
P7=np.array([(x,z) for x,z in scatter(15,190,(.02,.98),(.04,1.46),gap=.045)]);SEE7=Flock(4,P7,FRONT,(.135,.165))
TIDE=Crowd(51,np.stack([rnd.uniform(.40,.60,300),rnd.uniform(.02,.27,300)],1),angle=pi/2,spread=.30,length=(.050,.080),thick=.036,speed=(.10,.17),fan=(-.55,.35),bend=1.5)
TIDE2=Crowd(52,[(x,z) for x in(.332,.668) for z in rnd.uniform(.40,.435,16)],to=(.5,.47),spread=.6,length=(.045,.07),thick=.036,speed=(.05,.10),emerge=True,delay=(-.9,1.2))
RAJ1=lambda v=1.,**k:RAJMANI('raj_hath',.5,.606,.062,v,vw=True,shadow=.3,rays=1.,**k)
RAJ3=lambda v=1.,**k:RAJMANI('raj_hath',.5,.560,.115,v,vw=True,shadow=.3,rays=1.,**k)
F_=lambda *a,**k:F(*a,lit='mani',**k)
CH=lambda X,Y,h,n=(.03,.80):lambda t:(X-(.5-n[0])*.531*h*9/16,Y-(1-n[1])*h-.002*sin(t*1.7))   # the free hand of the child
# ---------- music and quiet ----------
music(0,'sunsaan',.9);music(1,'ghabrahat');music(4,'raaz',.9);silence(30.70,36.50);music(35.6,'jaadu');music(10,'raaz',.9);music(12,'aam_din',.9);music(15,'parchhai',.8)
# ---------- 0: one flight: the sky, the glass dome, the floor of the mall ----------
ROAD=[(.885,.285,.35),(.845,.40,.55),(.795,.52,.8),(.72,.68,1.1),(.655,.83,1.6),(.57,1.0,2.2)];ROAD2=[(.62,.44,.6),(.80,.495,.7),(1.,.515,.7)];ROAD3=[(.05,.275,.3),(.33,.37,.4),(.62,.44,.5)]
def _c0(t):
    e=s(0,3.1,t);w=.72+(.30-.72)*e;q=s(2.75,3.55,t)**2;w=w*(.09/.30)**q;return .40+(.505-.40)*s(0,2.7,t),.40+(.472-.40)*s(.3,2.9,t),w
city=deep('M2',_c0,lambda t:(.16*(1-s(0,2.8,t)),0,.30*s(0,3.2,t)),TRAFFIC(ROAD,ROAD,ROAD2,ROAD3,n=90),BIRDS(.10,.24,.15),CLOUDS(.55,.42,to=2.2),GLOW(.5,.5,.5,.5,(110,170,210),lambda t:.95*s(2.9,3.5,t)),ang=lambda t:.10*(1-s(0,2.6,t))-.06*s(1.4,3.4,t),rush=lambda t:.12*s(2.8,3.4,t))
WALK6=[(.5+.115*cos(a)*q,.79+.185*sin(a)*q) for a,q in zip(rnd.random(64)*6.28,rnd.uniform(.1,1.12,64)**.7)]
shaft=deep('M6',lambda t:(.5,.60+.16*s(3.2,4.9,t),.74-.36*s(3.2,5.3,t)),lambda t:(0,0,.10+.42*s(3.2,5.2,t)),SHOPPERS(WALK6,3,size=.0105),STREAKS(lambda t:.8*(1-s(3.6,4.6,t))),ang=lambda t:-.95+.95*s(3.2,5.1,t),rush=lambda t:.10*(1-s(3.4,4.5,t)))
FIRST=Crowd(21,[(-.30,1.30),(.62,1.62),(-.75,2.0),(-.55,1.12),(.1,2.4)],to=(.10,.90),spread=.35,length=(.36,.46),speed=(.30,.40),looks=('kala','ajgar','sona','bhura'),bend=.3)
dive=mix2(city,shaft,3.32,.26);dive.bg='M2';dive.actor='shahar';dive.key='M2'
line(0,(5.2,amb('shaam',dive),'black',[(0.,'boom',.22),(.2,'whoosh_long',.06),(2.75,'whoosh_long',.16),(3.36,'glassring',.09),(3.5,'whoosh_long',.10)]),
       (1.35,amb('mall',deep('M1',line_((0,.455,.765,.44),(1.4,.505,.775,.40)),(0,0,0),O('s_babu',.23,.80,.62,breathe=3,shadow=.5),O('s_dada',.36,.785,.56,breathe=3,shadow=.5),SNAKES(FIRST,F1,size=1.2,zr=(1.32,9)),O('s_maa',.68,.93,.84,breathe=3,shadow=.55),BALLOON(.545,.40,.17,hand=CH(.68,.93,.84)),SNAKES(FIRST,F1,size=1.25,zr=(0,1.32)))),'',[(.1,H2,.16,-.3),(.5,'heart',.2)]),
       (1.78,amb('mall_dar',EYEDIVE(0,0,.95,1.62)),'flash',[(.10,'gasp',.12),(.16,'boom',.30),(.95,'whoosh_long',.16)]))
# ---------- 1: thousands come in ----------
tide=deep('M6',way((0,.5,.70,.40),(1.7,.5,.67,.60)),lambda t:(0,0,.42-.30*s(0,1.7,t)),SNAKES(TIDE,S6,t0=.55,clip=FL6,big=2.6),SNAKES(TIDE2,S6,t0=.3,clip=FL6,big=2.6),SHOPPERS(WALK6,3,size=.0105,flee=0.,way=pi/2,v=.02),ang=lambda t:.30-.36*s(0,1.8,t))
line(1,(1.55,amb('mall_dar',IRIS(BLACK,tide,0.,.42,lambda t:W/2,lambda t:H/2,14)),'',[(0.,'slam',.35),(.1,H1,.2,-.5),(.7,H3,.2,.5)]),
       (1.25,amb('mall_dar',deep('M5',line_((0,.44,.69,.52),(1.3,.47,.71,.48)),lambda t:(.05*sin(t*4.2),0,.05+.38*t/1.3),SNAKES(C5,F5,t0=.2,zr=(2.6,99)),RUNNER('p_papa',.40,.655,.17,x2=.25,y2=.69,v=True,flip=True,ph=.3),RUNNER('p_kurta',.52,.64,.15,x2=.37,y2=.67,v=True,flip=True),RUNNER('p_babu',.60,.70,.21,x2=.41,y2=.76,v=True,flip=True,ph=.6),SNAKES(C5,F5,t0=.2,zr=(-9,2.6)),SHAKE(4.),ang=lambda t:.07*sin(t*4.2+1),rush=.022)),'whip',[(.1,H2,.2,-.5),(.6,H1,.2,.5)]),
       (1.05,amb('mall_dar',sh('M1',(.52,.815,.37),(.48,.82,.35),SNAKES(C1,F1,t0=.5),CRAWLER('sm_ajgar',.86,.92,.62,h2=.95,x2=.92,y2=1.12,blur=1.),CRAWLER('sm_sona',.16,.84,.46,h2=.72,x2=.10,y2=1.0),CRAWLER('sm_kala',.50,.94,.66,h2=1.12,x2=.47,y2=1.20),SHAKE(4.),blur=0)),'',[(.05,H2,.3,.1),(.5,H1,.26,-.4),(.7,'boom',.18)]))
# ---------- 2: escalator, shutters, walls ----------
esc=TILT(deep('M4',way((0,.765,.33,.42),(2.2,.705,.655,.345)),lambda t:(0,0,.12*s(0,2.2,t)),SNAKES(C4,M4Q,step=.32,clip=M4C),DUST(.2)),lambda t:.13-.20*s(0,2.2,t))
line(2,(2.05,amb('mall_saanp',esc),'whip',[(.1,H1,.18,.3),(.9,H3,.16,.5)]),
       (2.0,amb('mall_saanp',deep('M5',line_((0,.785,.655,.20),(2.2,.705,.665,.27)),lambda t:(.05-.05*t,0,.12),SNAKES(C5s,F5,clip=FL5),DUST(.25,col=(130,190,235)),ang=lambda t:-.05+.05*s(0,2.,t))),'',[(.15,'scrape',.16,.3),(.5,H2,.18,.4)]),
       (2.3,amb('mall_saanp',shc('M8',go((0,.43,.24,.30),(2.4,.415,.42,.46)),SNAKES(C8,flat(),sh_=.5),COVER(GRILL),CRUMBS(.46,.36,at=.1),CRUMBS(.44,.52,at=.9,seed_=5),DUST(.3))),'',[(.05,'creak',.14,-.2),(.6,H1,.2,-.2),(1.3,H3,.18,.2)]))
# ---------- 3: people run ----------
line(3,(1.12,amb('mall_dar',deep('M5',line_((0,.30,.625,.46),(1.2,.47,.63,.46)),(0,0,.06),SNAKES(C5,F5,t0=1.,zr=(2.2,99)),RUNNER('p_kurta',.40,.67,.21,x2=.72,v=True,ph=.1),RUNNER('p_papa',.24,.715,.25,x2=.56,v=True,ph=.4),SNAKES(C5,F5,t0=1.,zr=(1.35,2.2)),RUNNER('p_babu',.10,.775,.30,x2=.44,v=True,ph=.2),SNAKES(C5,F5,t0=1.,zr=(-9,1.35)),SHAKE(7.))),'whip',[(.05,lambda:scream(760,.7),.16,.4),(.1,'step_loud',.2),(.35,'step_loud',.2),(.6,'step_loud',.2)]),
       (.66,amb('mall_dar',sh('M1',(.45,.74,.34),(.55,.74,.34),SNAKES(C1,F1,t0=1.9),RUNNER('p_babu',.20,.92,2.1,x2=.95,ph=.45,mb=7),RUNNER('p_ladki',-.25,.98,2.1,x2=.55,ph=.1,mb=7),SHAKE(9.),blur=3)),'',[(.05,'step_loud',.3,-.3),(.28,'step_loud',.3,.1),(.5,'step_loud',.3,.4)]),
       (.86,amb('mall_dar',sh('M1',(.55,.72,.36),(.55,.73,.34),SNAKES(C1,F1,t0=2.2),THROWN('t_thaila',(.38,.22,.18,1.7),.55,3.2,floor_y=.88),SHAKE(5.),blur=2)),'',[(.26,'thunk',.4),(.34,'paper',.12)]),
       (.95,amb('mall_dar',sh(STRIPS((0,1,2),(-.12,.10,.24)),None,None,SHAKE(5.))),'',[(.05,'gasp',.12)]))
# ---------- 4: but nobody is bitten ----------
_a=np.array([(x,z) for x,z in scatter(33,64,(-.75,.75),(.98,2.6),gap=.06) if not 1.20<z<1.40])
AROUND=Crowd(31,_a,angle=-pi/2,spread=.12,length=(.28,.38),speed=(.16,.26),bend=.3,fan=(1.1,1.5))
def _keep(x,z):return (x-.02)**2+((z-1.22)*.8)**2>.17**2
C1n=Crowd(14,scatter(17,260,(-1.7,1.7),(1.0,4.2),keep=_keep),angle=-pi/2,spread=.2,speed=(.03,.07),fan=(1.2,1.5))
line(4,(1.75,amb('mall_saanp',deep('M1',line_((0,.46,.80,.40),(2.,.54,.80,.37)),(0,0,0),SNAKES(AROUND,F1,t0=.2,zr=(1.29,9)),O('s_kurta',.505,.832,.90,v=True,breathe=2,shadow=.6),SNAKES(AROUND,F1,t0=.2,zr=(0,1.29)))),'',[(.3,'heart',.24),(1.1,'heart',.24),(.6,H2,.12,-.4)]),
       (1.6,amb('mall_saanp',sh('M1',(.40,.55,.45),(.40,.55,.42),F('d_babu',.5,.46,.60,shake=1.5,look=lambda t:-6*s(.3,.6,t),looky=7),REACT('d_kurta','dar',at=.10),blur=9,dim=.8)),'',[(.3,'breath',.10)]),
       (2.6,amb('mall_saanp',deep('M1',way((0,.44,.72,.55),(2.8,.53,.70,.445)),lambda t:(.05-.05*s(0,2.8,t),0,0),SNAKES(C1n,F1,t0=3.,zr=(1.22,9)),O('s_maa',.50,.85,.33,v=True,breathe=3,shadow=.6),BALLOON(0,.21,.062,foot=(.452,.85),hand=None),SNAKES(C1n,F1,t0=3.,zr=(0,1.22)),DUST(.2))),'',[(.4,'heart',.2),(1.2,'heart',.2),(.5,H1,.14,-.5)]))
# ---------- 5: they stop ----------
stopat=2.42
def cam5(t):
    q=min(t,stopat) if t<stopat else stopat+.12*(1-np.exp(-(t-stopat)/.12));return .30+.085*q,.69,.46-.02*q
def trk5(t):q=min(t,stopat) if t<stopat else stopat+.12*(1-np.exp(-(t-stopat)/.12));return -.02+.03*q,0,.02+.075*q
line(5,(3.15,amb('mall_saanp',deep('M5',cam5,trk5,SNAKES(C5b,F5,t0=1.4,stop=1.4+stopat),DUST(.15),ang=lambda t:.05*(1-s(1.6,stopat,t)))),'whip',[(stopat-.05,'boom',.40),(stopat,'jhatka',.12)]),
       (2.35,amb('mall_ruka',deep('M1',way((0,.5,.80,.385),(2.4,.5,.795,.375)),(0,0,0),SNAKES(LIE,F1),COBRAS(Flock(7,[(-.24,1.12),(.21,1.08),(-.06,1.36),(.42,1.36),(-.46,1.38),(.10,1.55)],FRONT,(.16,.20)),F1,rise=.10),BALLOON(lambda t:.50+.02*sin(t*.9),lambda t:1.12-.36*max(0,t-.45),.19),DUST(.2))),'',[(.10,H1,.20,-.2),(.45,'cloth',.10)]))
# ---------- 6: the balloon shows the way: the boy above ----------
line(6,(2.75,amb('chup',deep('M1',way((0,.5,.80,.385),(.35,.5,.798,.383),(2.45,.5,.585,.235),(2.9,.5,.583,.225)),(0,0,0),SNAKES(LIE,F1),RAJ1(lambda t:.55*s(2.35,2.75,t),dark=lambda t:.62-.4*s(2.35,2.75,t)),COBRAS(BACKS,F1),BALLOON(lambda t:.50+.018*sin(t*1.1),lambda t:(.80-.20*s(0,1.2,t)-.10*max(0,t-1.)-.55*max(0,t-1.45)**1.7),lambda t:.20+.03*t))),'',[(.9,'heart',.10),(2.0,'heart',.10)]),
       (2.65,amb('mani',deep('M3',way((0,.5,.56,.42),(2.6,.5,.505,.20)),(0,0,0),LIGHTUP(.45,.40,.30,lambda t:.30*s(0,.5,t),gold=.2),RAJ3(lambda t:.4+.75*back_(np.clip(t/.55,0,1),1.8),warp=hawa('raj_hath',.8),breathe=0),RING(flat(),.5,.315,lambda t:.9*max(0,t-.02),lambda t:.0,.05),DUST(.4,col=(235,200,140)))),'flash',[(.0,magic,.42)]))
# ---------- 7: the stone and the eyes ----------
line(7,(2.3,amb('mani',deep('M3',(.5,.40,.44),(0,0,0),RAJMANI('haath_mani',lambda t:.56-.02*t,lambda t:1.26-.07*s(0,1.4,t),.90,lambda t:.75+.45*s(.2,1.,t),shadow=0,breathe=0,rot=lambda t:.012*sin(t*1.1)),DUST(.4,col=(235,200,140)),blur=12,dim=.40)),'',[(.15,'shing',.06,.1)]),
       (2.25,amb('mani',sh('M3',(.44,.40,.46),(.42,.40,.40),RIM(.12,1.02,.40,.55),F_('raj_shaant',.54,.47,.58,dh=.10,rot=lambda t:-.03+.03*s(0,2.,t),look=lambda t:-5+7*s(.9,1.2,t),blink=lambda t:1-s(.42,.72,t),wind=26.),SHINE_(.08,1.12,170,.6),DUST(.4,col=(235,200,140)),blur=9,dim=.50)),'',[(.45,'riser',.05)]))
# ---------- 8: thousands bow ----------
SIDE=Flock(8,[(-.34,1.03),(.02,1.08),(.37,1.04),(-.17,1.37),(.21,1.37),(-.47,1.60),(.02,1.80),(.52,1.62)],('ph_kala','ph_sona','ph_bhura','ph_kala'),(.17,.20),flip=.4)
line(8,(1.45,amb('mani',deep('M1',line_((0,.45,.725,.42),(1.6,.54,.725,.42)),lambda t:(.035-.045*t,0,0),LIGHTUP(.5,.2,.7,.4),SNAKES(LIE,F1),RAJ1(),COBRAS(SIDE,F1))),'',[(.1,H2,.12,-.3)]),
       (3.05,amb('mani',deep('M1',way((0,.5,.62,.60),(1.3,.5,.625,.64),(3.2,.5,.64,.76)),(0,0,0),SNAKES(LIE,F1),RING(F1,0,3.4,lambda t:-.1+1.75*max(0,t-1.0),lambda t:s(1.0,1.2,t)*(1-s(2.2,2.9,t)),.10),RAJ1(lambda t:1+.5*np.exp(-((t-1.1)/.3)**2)),LIGHTUP(.5,.46,.55,.75),COBRAS(BACKS,F1,bow=1.15,wave=(0,3.4,.45)),DUST(.3,col=(235,200,140)))),'zoom',[(1.0,'boom',.22),(1.35,bowsound,.34)]),
       (1.9,amb('mani',deep('M6',way((0,.5,.66,.50),(2.,.5,.72,.60)),lambda t:(0,0,.10-.05*t),LIGHTUP(.5,.45,.55,.18),COBRAS(SEE7,F6,bow=-.35,wave=(.5,0,.9)),RIM(.56,.60,.20,.35),LEDGE(.80,.055,lambda t:.045-.025*t),RAJPEETH(lambda t:.92+.045-.025*t,.62),DUST(.35,col=(235,200,140)))),'',[(.1,'boom',.14),(.3,bowsound,.2)]))
# ---------- 9: his name ----------
line(9,(1.,amb('mani',deep('M3',(.46,.40,.46),(0,0,0),LIGHTUP(.3,.6,.4,.5),AURA('ph_kala',.62,.985,.955,at=.45,rise=.9,v=.95),RAJMANI('raj_hath',.62,.985,.80,lambda t:1+.15*sin(t*4),shadow=0,warp=hawa('raj_hath',1.),breathe=0),NAAM('राज',.25,.36,300,at=1.12),DUST(.45,col=(235,200,140)),blur=9,dim=.50)),'',[(.45,'gehra',.16),(1.12,'boom',.26),(1.14,'shing',.05)]))
# ---------- 10: why? ----------
PPL=lambda dx:(O('s_dada',.10+dx,1.0,.70,breathe=4),O('s_kurta',.265+dx,1.0,.68,breathe=4),O('s_babu',.745+dx,1.0,.74,breathe=4),O('s_guard',.90+dx,1.0,.76,breathe=4))
def _ppl(im,t,u,T_,key):
    for q in PPL(.030-.028*t):im=q(im,t,u,T_,key)
    return im
_ppl.actor='log'
line(10,(1.9,amb('mani',deep('M1',way((0,.485,.575,.44),(2.1,.505,.60,.52)),(0,0,0),SNAKES(LIE,F1),RAJ1(),LIGHTUP(.5,.42,.55,.45),COBRAS(BACKS,F1,bow=-6.),_ppl)),'',[(.2,'whispers',.04)]),
        (2.0,amb('mani',deep('M1',way((0,.42,.70,.30),(2.2,.52,.69,.27)),(0,0,0),LIGHTUP(.3,.1,.8,.6),O('jh_sona',lambda t:.84-.03*t+.004*sin(t*1.1),.90,.50,breathe=26,shadow=.5),O('jh_kala',lambda t:.45-.055*t+.004*sin(t*1.3+1),1.05,.84,breathe=24,shadow=.5),DUST(.4,col=(235,200,140)),blur=7,dim=.75)),''))
# ---------- 11: some days back ----------
def back(t,u,T_):im=sp(3,1.,1.25,.9,back=True)(t,u,T_);return im
back.key='space';back.actor='samay'
ZM=lambda t:np.exp(max(0.,t-.25)**1.6*1.95)
def intostone(t,u,T_):
    """the camera falls into the stone on his hand"""
    im=_hold(t,u,T_);k=ZM(t);x,y=_gx*W,_gy*H;g=min(1.,(k-1)/2.2);cx,cy=x+(W/2-x)*g,y+(H/2-y)*g
    if k<1.01:return im
    if k<2.4:return cv2.warpAffine(im.astype(f32),f32([[k,0,cx-k*x],[0,k,cy-k*y]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    a=float(s(2.0,2.4,k));bg_=cv2.warpAffine(im.astype(f32),f32([[k,0,cx-k*x],[0,k,cy-k*y]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return GEM(cx/W,cy/H,_gh*k,1.,rays=.7,shine=.5)(bg_,t,u,T_,'mani')
line(11,(1.6,amb('mani',intostone),'',[(.35,'riser',.16),(.5,'whoosh_long',.10)]),
        (1.2,sh(back,None,None,GEM(.5,.5,lambda t:.42-.12*t,.8,rot=lambda t:-4.*t,rays=.6)),'flash',[(.0,'clock_race',.10)]),
        (1.45,deep('R1',way((0,.55,.36,.44),(1.6,.47,.50,.68)),lambda t:(.06-.04*t,-.10+.065*t,.05),DUST(.35,col=(120,190,235))),'fade',[(.2,'bell',.03)]))
_hold=deep('M3',(.5,.40,.44),(0,0,0),RAJMANI('haath_mani',.53,1.19,.90,1.2,shadow=0,breathe=0),DUST(.4,col=(235,200,140)),blur=12,dim=.40)
_sh,_sw=1172,1327;_z=.90/_sh;_gx=.53+(815-_sw/2)*_z*H/W;_gh=gemk('haath_mani')*.90;_gy=1.19+(212-_sh)*_z-_gh*.44
# ---------- 12: Raj, an ordinary boy ----------
RD=floor(.60,.52);W1=Crowd(41,[(.64,1.165)],to=(-2.6,1.10),spread=0,length=(.46,.47),thick=.036,speed=(.17,.171),looks=('ajgar',),bend=.05)
line(12,(1.,amb('gali',deep('R1',line_((0,.485,.725,.50),(2.2,.555,.725,.46)),lambda t:(.03-.03*t,0,0),RUNNER('raj',.44,.90,.36,x2=.60,v=True,sp_=.92,ph=.1),DUST(.3,col=(120,190,235)))),'',[(.25,'step',.10),(.80,'step',.10),(1.35,'step',.10),(1.9,'step',.10)]))
# ---------- 13: snakes frighten him ----------
line(13,(1.3,amb('gali',deep('R1',way((0,.605,.705,.50),(1.4,.59,.70,.455)),lambda t:(.02-.03*t,0,0),RUNNER('raj',.45,.885,.38,x2=.548,v=True,sp_=.92,ph=.6,t1=.62),APPEAR(O('raj_jam',.50,.885,.38,v=True,breathe=3),.62),SNAKES(W1,RD,t0=1.7,size=1.1))),'whip',[(.3,'step',.14),(.62,'scrape',.14),(.15,H2,.16,.4)]),
        (1.6,amb('gali',sh('R1',(.40,.55,.5),(.40,.55,.46),F('raj_dar',.5,.48,.62,shake=2.),REACT('raj','dar',at=.10),blur=9)),'zoom',[(.5,'heart',.26),(1.3,'heart',.26)]))
# ---------- 14: he goes another way ----------
def lizard(x,y,t):   # it looks around, its tail moves
    e=np.clip((420-x)/420,0,1);return x+5*sin(t*9)*(x>1250),y+26*e**2*sin(t*5+x*.006)-10*(x>1250)*np.clip(sin(t*7),0,1)
hop=lambda t,a:max(0.,1-((t-a-.16)/.16)**2) if a<t<a+.32 else 0.
line(14,(1.4,amb('gali',TILT(deep('R1',way((0,.585,.70,.53),(1.5,.575,.70,.48)),lambda t:(-.03+.05*t,0,0),O('raj_jam',lambda t:.50+.0014*sin(t*47)*s(.1,.3,t),.885,.38,v=True,breathe=2),SNAKES(W1,RD,t0=2.1,size=1.1),DUST(.3,col=(120,190,235))),lambda t:.05*s(0,1.3,t))),'',[(.2,'heart',.24),(1.0,'heart',.24)]),
        (1.0,amb('gali',sh('R1',(.55,.80,.30),(.55,.80,.28),O('haath_kaamp',lambda t:.50+.004*sin(t*43),1.12,.86,rot=lambda t:.012*sin(t*51),shadow=0,breathe=0),blur=10)),'',[(.1,'heart',.28),(.8,'heart',.28)]),
        (1.35,amb('gali',deep('R1',way((0,.585,.695,.49),(1.5,.55,.695,.47)),lambda t:(.01,0,0),SNAKES(W1,RD,t0=2.8,size=1.1),O('raj_chaunk',lambda t:.50-.04*s(0,.22,t)-.04*s(.40,.62,t),lambda t:.885-.02*hop(t,0.)-.02*hop(t,.38),.38,v=True,breathe=2))),'whip',[(.20,'step',.16),(.60,'step',.16),(.05,'gasp',.10)]),
        (1.7,amb('gali',sh('R1',(.062,.20,.12),(.062,.20,.112),O('chhipkali',.700,.625,.30,rot=-.10,shadow=0,breathe=0,warp=lizard,dark=1.,a=.35),O('chhipkali',.688,.60,.30,rot=-.10,shadow=0,breathe=0,warp=lizard),F('raj_shock',.205,lambda t:1.35-.83*back_((t-.30)/.24,2.2)-.10*hop(t,.95),.50,shake=lambda t:2.*(t>.6),look=8),blur=4)),'',[(.0,'tick',.10),(.30,'pop',.22),(.95,'pop',.18),(.34,'gasp',.12)]))
# ---------- 15: something moves in the bushes ----------
def rustle(x,y,t):
    k=np.clip((1400-y)/1400,0,1);b=(.35+.65*(sin(t*2.6)>-.2));return x+(13*sin(t*23+y*.010)+7*sin(t*37+x*.012))*k*b,y+6*sin(t*29+x*.014)*k*b
line(15,(1.6,amb('jhaadi',shc('R2',go((0,.36,.58,.56),(1.8,.40,.62,.42)),O('jhaadi',.52,1.02,.80,shadow=.5,breathe=0,warp=rustle),LEAVES(.52,.45),DUST(.4,col=(130,200,240)))),'fade',[(.1,'cloth',.30),(.7,'cloth',.30),(1.2,'cloth_s',.25),(.9,H3,.08)]),
        (1.6,amb('jhaadi',sh('R2',(.55,.35,.5),(.55,.35,.45),TURN(F('raj_calm',.5,.46,.58,dh=.06,look=lambda t:-4+15*s(.40,.48,t),rot=lambda t:.03*s(.42,.6,t),blink=lambda t:hits(t,.30,1.,.10)),F('raj_dar',.5,lambda t:.46-.012*hop(t,.82),.58,dh=.06,look=11,rot=.03),.82),DUST(.4,col=(130,200,240)),blur=8)),'',[(.45,'cloth_s',.16,.6),(.80,'heart',.16)]))
# ---------- 16: the little green snake: the branch lies still, only Mani struggles under it ----------
def squirm(x,y,t):
    g=np.exp(-((x-1950)/420)**2)*np.clip((900-y)/900,0,1);k=np.clip(sin(t*3.4),0,1)**2;return x-g*70*k*sin(t*7),y+g*60*k
line(16,(2.3,amb('jhaadi',shc('R2',go((0,.40,.72,.46),(2.4,.42,.78,.34)),O('mani_dabaa',.53,.86,.40,shadow=.55,breathe=0,warp=squirm),O('tehni',.42,.90,.46,rot=.05,shadow=.3,breathe=0,dark=-.45),DUST(.4,col=(130,200,240)))),'whip',[(.3,'creak',.12),(1.2,'creak',.09),(.8,H3,.06)]),
        (1.9,amb('jhaadi',sh('R2',(.45,.60,.4),(.45,.60,.36),MANIEYE('mani_face',.5,1.02,2.2,2.45),blur=12)),'',[(.3,'heart',.14),(1.3,'heart',.14)]))
