"""THE SNAKE MASTER: The Boy Who Became the Guardian of Naglok"""
from snakes import *
# ---------- the places of the snakes ----------
F1,F5=floor(.70),floor(.52,.45);M4Q=quad((.660,.925),(.838,.930),(.868,.215),(.805,.225),1.,9.);M4C=((.655,.94),(.845,.945),(.872,.2),(.80,.2))
F7=quad((.33,.86),(.67,.86),(.585,.475),(.415,.475),1.,1.5)
RAIL3=[(.12,.503),(.255,.503),(.30,.484),(.40,.471),(.50,.466),(.60,.471),(.70,.484),(.745,.503),(.88,.503),(.88,.512),(.742,.512),(.70,.494),(.60,.480),(.50,.475),(.40,.480),(.30,.494),(.258,.512),(.12,.512)]
GLASS3=[(.258,.512),(.30,.494),(.40,.480),(.50,.475),(.60,.480),(.70,.494),(.742,.512),(.742,.57),(.5,.541),(.258,.57)]
RAIL7=[(.095,.60),(.16,.635),(.28,.70),(.40,.737),(.50,.745),(.60,.737),(.72,.70),(.84,.635),(.905,.60),(.905,.63),(.84,.66),(.72,.722),(.60,.757),(.50,.767),(.40,.757),(.28,.722),(.16,.66),(.095,.63)]
GLASS7=[(.10,.62),(.28,.72),(.40,.757),(.50,.767),(.60,.757),(.72,.72),(.90,.62),(.89,.78),(.72,.90),(.50,.955),(.28,.90),(.11,.78)]
rnd=np.random.default_rng(3)
pour=lambda sd,n,t0=0:Crowd(sd,np.stack([rnd.uniform(-1.5,1.6,n),rnd.uniform(1.0,5.2,n)],1),angle=-pi/2,spread=.22,speed=(.30,.52),fan=(.45,1.25))
C5=pour(1,420);C5b=pour(9,330);C1=Crowd(12,scatter(7,250,(-1.7,1.7),(1.0,4.2)),angle=-pi/2,spread=.2,speed=(.22,.40),fan=(.4,1.3))
C4=Crowd(3,np.stack([rnd.uniform(.1,.9,44),rnd.uniform(1.,12.,44)],1),angle=-pi/2,spread=.20,length=(1.6,2.7),thick=.022,speed=(1.5,2.2),bend=.05)
_gap=[(a+(b-a)*k,p+(q-p)*k) for a,b,p,q,n in((.709,.731,.612,.626,11),(.806,.837,.674,.697,24),(.623,.650,.588,.593,6),(.599,.614,.583,.586,4)) for k in np.linspace(.08,.92,n)]
C5s=Crowd(5,onfloor(F5,_gap),to=(.10,1.0),spread=.55,length=(.20,.34),speed=(.17,.30),emerge=True,delay=(-1.1,1.0),bend=1.2)
C8=Crowd(4,np.r_[np.stack([rnd.uniform(.352,.420,13),rnd.uniform(.155,.168,13)],1),np.stack([rnd.uniform(.346,.350,5),rnd.uniform(.10,.15,5)],1)],to=(.415,.56),spread=.34,length=(.16,.27),thick=.027,speed=(.075,.125),emerge=True,delay=(-1.1,1.2),bend=1.6,looks=('kala','ajgar','sona','bhura','slaeti'))
GRILL=[(.378,.112),(.470,.172),(.444,.347),(.345,.292)]
LIE=Crowd(6,scatter(7,330,(-1.7,1.7),(.93,3.9)),to=(0,3.),spread=1.4,length=(.17,.27),speed=(0,.004))
POS=scatter(5,420,(-1.65,1.65),(.96,4.0),gap=.046);BACKS=Flock(2,POS,BACK,(.080,.112))
P7=np.array([(x,z) for x,z in scatter(15,190,(.02,.98),(.04,1.46),gap=.045)]);SEE7=Flock(4,P7,FRONT,(.135,.165))
RAJ1=lambda v=1.:RAJMANI('raj_hath',.5,.600,.062,v,vw=True,gem=.20,shadow=0,rays=1.2)
_r3=lambda v,p:RAJMANI('raj_hath',.5,.546,.106,v,vw=True,gem=.17,shadow=0,part=p)
RAJ3=lambda v=1.:(_r3(v,'raj'),COVER(RAIL3),COVER(GLASS3,a=.26),_r3(v,'mani'))
F_=lambda *a,**k:F(*a,lit='mani',**k)
people=lambda y=.985:(O('s_dada',.10,y,.62,breathe=4),O('s_kurta',.27,y+.01,.60,breathe=4),O('s_babu',.735,y+.01,.66,breathe=4),O('s_guard',.90,y,.66,breathe=4))
# ---------- music and quiet ----------
music(0,'sunsaan',.9);music(1,'ghabrahat');music(4,'raaz',.9);silence(5,lines[7]+.0);music(7,'jaadu');music(10,'raaz',.9);music(12,'aam_din',.9);music(15,'parchhai',.8)
# ---------- 0: the city, the dome, the mall ----------
ROAD=[(.885,.285,.35),(.845,.40,.55),(.795,.52,.8),(.72,.68,1.1),(.655,.83,1.6),(.57,1.0,2.2)];ROAD2=[(.62,.44,.6),(.80,.495,.7),(1.,.515,.7)];ROAD3=[(.05,.275,.3),(.33,.37,.4),(.62,.44,.5)]
dv0=shc('M2',go((0,.505,.47,.30),(1.1,.505,.46,.09)),TRAFFIC(ROAD),GLOW(.5,.5,.5,.5,(110,170,210),lambda t:.9*s(.2,.9,t)))
dv1=shc('M6',lambda t:(.5,.5+.13*s(.5,1.7,t),.77-.27*s(.5,1.8,t)),SHOPPERS([(.5+.115*cos(a)*q,.80+.19*sin(a)*q) for a,q in zip(rnd.random(64)*6.28,rnd.uniform(.1,1.12,64)**.7)],3,size=.0105))
dive=mix2(dv0,dv1,.62,.34);dive.bg='M6';dive.actor='log';dive.key='M6'
FIRST=Crowd(21,[(-.30,1.30),(.62,1.62),(-.75,2.0),(-.55,1.12),(.1,2.4)],to=(.10,.90),spread=.35,length=(.36,.46),speed=(.30,.40),looks=('kala','ajgar','sona','bhura'),bend=.3)
line(0,(2.7,amb('shaam',shc('M2',go((0,.47,.40,.80),(2.9,.50,.455,.42)),TRAFFIC(ROAD,ROAD,ROAD2,ROAD3,n=90),BIRDS(.16,.20),FOG(.28,y=.30,w=.10,col=(110,84,70)))),'black',[(0.,'boom',.22),(.2,'whoosh_long',.06)]),
       (1.5,amb('mall',dive),'',[(.45,'whoosh_long',.12),(.62,'glassring',.05)]),
       (1.35,sh('M1',(.47,.79,.40),(.51,.80,.38),SNAKES(FIRST,F1,size=1.2,zr=(1.32,9)),O('s_babu',.24,.90,2.5,breathe=2,shadow=.6),O('s_maa',.78,.97,2.3,breathe=2,shadow=.6),SNAKES(FIRST,F1,size=1.2,zr=(0,1.32))),'',[(.1,H2,.16,-.3),(.5,'heart',.2)]),
       (1.15,amb('mall_dar',sh(EYES(0,1.0,1.14,wide=lambda t:.80+.24*s(.12,.30,t)),None,None,VIG(.5))),'flash',[(.10,'gasp',.12),(.16,'boom',.30)]))
# ---------- 1: thousands come in ----------
line(1,(1.7,amb('mall_dar',shc('M5',go((0,.44,.67,.52),(1.9,.46,.70,.60)),SNAKES(C5,F5,t0=.2,zr=(2.9,99)),RUNNER('p_papa',.40,.655,.17,x2=.22,y2=.70,v=True,flip=True,ph=.3),RUNNER('p_kurta',.52,.64,.15,x2=.33,y2=.675,v=True,flip=True),SNAKES(C5,F5,t0=.2,zr=(1.75,2.9)),RUNNER('p_babu',.60,.70,.23,x2=.36,y2=.80,v=True,flip=True,ph=.6),SNAKES(C5,F5,t0=.2,zr=(-9,1.75)),SHAKE(5.))),'zoom',[(0.,'slam',.35),(.1,H1,.2,-.5),(.7,H3,.2,.5)]),
       (1.4,amb('mall_dar',sh('M1',(.52,.815,.37),(.48,.82,.35),SNAKES(C1,F1,t0=.5),CRAWLER('sm_ajgar',.86,.92,.62,h2=.95,x2=.92,y2=1.12,blur=1.),CRAWLER('sm_sona',.16,.84,.46,h2=.72,x2=.10,y2=1.0),CRAWLER('sm_kala',.50,.94,.66,h2=1.12,x2=.47,y2=1.20),SHAKE(4.),blur=0)),'whip',[(.15,H2,.3,.1),(.75,H1,.26,-.4),(1.0,'boom',.18)]))
# ---------- 2: escalator, shutters, walls ----------
line(2,(2.0,amb('mall_saanp',shc('M4',go((0,.66,.36,.50),(2.1,.70,.66,.42)),SNAKES(C4,M4Q,step=.32,clip=M4C),DUST(.2))),'whip',[(.1,H1,.18,.3),(.9,H3,.16,.5)]),
       (1.9,amb('mall_saanp',shc('M5',go((0,.775,.645,.19),(2.,.735,.665,.27)),SNAKES(C5s,F5),DUST(.25,col=(130,190,235)))),'',[(.15,'scrape',.16,.3),(.5,H2,.18,.4)]),
       (2.1,amb('mall_saanp',shc('M8',go((0,.43,.27,.40),(2.2,.42,.42,.48)),SNAKES(C8,flat(),sh_=.5),COVER(GRILL),DUST(.3))),'',[(.05,'creak',.14,-.2),(.6,H1,.2,-.2),(1.3,H3,.18,.2)]))
# ---------- 3: people run ----------
far_run=(RUNNER('p_babu',.10,.93,.62,x2=.62,ph=.2,mb=5),RUNNER('p_ladki',-.12,.99,.66,x2=.44,ph=.6,mb=5))
line(3,(1.15,amb('mall_dar',sh('M1',(.40,.66,.55),(.56,.66,.55),RUNNER('p_kurta',.62,.86,.42,x2=1.02,ph=.1),SNAKES(C1,F1,t0=1.2),RUNNER('p_papa',.32,.90,.52,x2=.86,ph=.4,mb=3),*far_run,CRAWLER('sm_kala',.88,1.02,.42,h2=.50,x2=.80,blur=2.),SHAKE(9.))),'whip',[(.05,lambda:scream(760,.7),.16,.4),(.1,'step_loud',.2),(.35,'step_loud',.2),(.6,'step_loud',.2)]),
       (.72,amb('mall_dar',sh('M1',(.45,.74,.34),(.55,.74,.34),SNAKES(C1,F1,t0=1.9),RUNNER('p_babu',.20,.92,2.3,x2=.95,ph=.45,mb=7),RUNNER('p_ladki',-.25,.98,2.3,x2=.55,ph=.1,mb=7),SHAKE(9.),blur=3)),'',[(.05,'step_loud',.3,-.3),(.28,'step_loud',.3,.1),(.5,'step_loud',.3,.4)]),
       (.85,amb('mall_dar',sh('M1',(.55,.72,.36),(.55,.73,.34),SNAKES(C1,F1,t0=2.2),THROWN('t_thaila',(.38,.22,.18,1.7),.55,3.2,floor_y=.88),SHAKE(5.),blur=2)),'',[(.26,'thunk',.4),(.34,'paper',.12)]),
       (.95,amb('mall_dar',sh(STRIPS((0,1,2),(-.12,.10,.24)),None,None,SHAKE(5.))),'',[(.05,'gasp',.12)]))
# ---------- 4: but nobody is bitten ----------
_a=np.array([(x,z) for x,z in scatter(33,60,(-.75,.75),(.98,2.6),gap=.06) if not 1.20<z<1.40])
AROUND=Crowd(31,_a,angle=-pi/2,spread=.12,length=(.28,.38),speed=(.16,.26),bend=.3,fan=(1.1,1.5))
line(4,(2.2,amb('mall_saanp',sh('M1',(.50,.80,.38),(.50,.81,.36),SNAKES(AROUND,F1,t0=.2,zr=(1.29,9)),O('s_kurta',.505,.91,2.5,breathe=2,shadow=.6),SNAKES(AROUND,F1,t0=.2,zr=(0,1.29)))),'',[(.3,'heart',.24),(1.1,'heart',.24),(.6,H2,.12,-.4)]),
       (1.6,amb('mall_saanp',sh('M1',(.40,.55,.45),(.40,.55,.42),F('d_babu',.5,.46,.60,shake=1.5,look=lambda t:-6*s(.3,.6,t),looky=7),REACT('d_kurta','dar',at=.10),blur=9,dim=.8)),'',[(.3,'breath',.10)]),
       (2.2,amb('mall_saanp',sh('M1',(.52,.74,.46),(.49,.75,.42),SNAKES(C1,F1,t0=3.,zr=(1.7,9)),O('s_maa',.50,1.00,.92,breathe=3,shadow=.6),CRAWLER('sm_ajgar',.20,.86,.36,h2=.62,x2=.10,y2=1.10,sp_=.9),CRAWLER('sm_kala',.82,.88,.40,h2=.70,x2=.93,y2=1.14,sp_=.9),DUST(.2))),'',[(.4,'heart',.2),(1.2,'heart',.2),(.5,H1,.14,-.5)]))
# ---------- 5: they stop ----------
stopat=.95
cam5=lambda t:(.36+.20*min(t,stopat+.10*(1-np.exp(-max(t-stopat,0)/.10)) if t>stopat else t),.70,.42)
line(5,(1.75,amb('mall_saanp',shc('M5',cam5,SNAKES(C5b,F5,t0=1.4,stop=1.4+stopat),DUST(.15))),'whip',[(stopat-.05,'boom',.40),(stopat,'jhatka',.12)]),
       (1.0,amb('mall_ruka',sh('M1',(.5,.70,.42),(.5,.70,.41),SNAKES(LIE,F1),COBRAS(Flock(7,[(-.20,1.12),(.17,1.08),(-.02,1.32),(.38,1.36),(-.42,1.38),(.06,1.02)],FRONT,(.17,.21)),F1,rise=-.30))),'',[(.05,H1,.22,-.2),(.25,'cloth',.12)]))
# ---------- 6: the boy above ----------
line(6,(2.3,amb('chup',shc('M1',go((0,.5,.80,.40),(.7,.5,.797,.395),(2.2,.5,.555,.34)),SNAKES(LIE,F1),RAJ1(lambda t:s(.8,1.7,t)),LIGHTUP(.5,.4,.6,lambda t:.5*s(.9,2.,t)),COBRAS(BACKS,F1))),'',[(.2,'heart',.12)]),
       (1.9,amb('mani',shc('M3',go((0,.5,.50,.46),(2.1,.5,.485,.25)),LIGHTUP(.45,.42,.35,.7),*RAJ3(),DUST(.4,col=(235,200,140)))),'',[(.0,magic,.42)]))
# ---------- 7: the stone ----------
line(7,(1.9,amb('mani',sh('M3',(.5,.40,.5),(.5,.40,.44),RAJMANI('haath_mani',.52,lambda t:1.22-.06*s(0,1.2,t),.86,lambda t:.75+.45*s(.2,1.,t),shadow=0,gem=.50),DUST(.4,col=(235,200,140)),blur=12,dim=.40)),'',[(.15,'shing',.06,.1)]),
       (1.6,amb('mani',sh('M3',(.42,.40,.5),(.42,.40,.45),SHINEBACK(.16,.80,150),F_('raj_shaant',.56,.46,.56,dh=.08,look=lambda t:-7+9*s(.6,.75,t),blink=lambda t:hits(t,.55,1.,.14)),GEM(.16,.80,.36,1.,shine=0),DUST(.4,col=(235,200,140)),blur=9,dim=.50)),''))
# ---------- 8: thousands bow ----------
BOW3=Flock(8,[(-.235,1.09),(.015,1.01),(.25,1.11),(-.125,1.30),(.135,1.32),(-.36,1.46),(.37,1.44),(.01,1.62)],('ph_kala','ph_sona','ph_bhura','ph_kala','ph_sona'),(.18,.20),flip=.4)
line(8,(2.3,amb('mani',shc('M1',go((0,.5,.62,.70),(2.4,.5,.635,.77)),SNAKES(LIE,F1),RAJ1(),LIGHTUP(.5,.46,.55,.75),COBRAS(BACKS,F1,bow=.45,wave=(0,2.6,.42)),DUST(.3,col=(235,200,140)))),'zoom',[(.35,bowsound,.32),(.0,'gehra',.16)]),
       (1.15,amb('mani',sh('M1',(.5,.72,.40),(.5,.735,.37),LIGHTUP(.5,.2,.7,.5),SNAKES(LIE,F1),COBRAS(BOW3,F1,bow=.12,wave=(0,1.,.35)),blur=0)),'',[(.15,bowsound,.25)]),
       (1.7,amb('mani',shc('M7',go((0,.5,.70,.52),(1.9,.5,.66,.64)),LIGHTUP(.5,.45,.55,.18),COBRAS(SEE7,F7,bow=-1.2,wave=(.5,0,.9)),COVER(RAIL7),COVER(GLASS7,a=.42),SHINEBACK(.5,.52,44,.6),O('raj_peeth',.5,1.20,.92,lit='mani',shadow=.3),SHINEBACK(.561,.835,15,.85),DUST(.35,col=(235,200,140)))),'',[(.1,'boom',.14)]))
# ---------- 9: his name ----------
line(9,(1.,amb('mani',sh('M3',(.46,.40,.5),(.46,.40,.43),LIGHTUP(.3,.6,.4,.5),RAJMANI('raj_hath',.60,1.86,1.80,lambda t:1+.15*sin(t*4),shadow=0,gem=.10),TEXT('राज',.24,.30,230,(92,214,255),at=.95,ew=12),DUST(.45,col=(235,200,140)),blur=9,dim=.55)),'',[(.95,'thunk',.24),(.97,'shing',.05)]))
# ---------- 10: why? ----------
line(10,(1.6,amb('mani',sh('M1',(.5,.60,.56),(.5,.60,.60),RAJ1(),LIGHTUP(.5,.42,.55,.55),COBRAS(BACKS,F1,bow=-6.),*people(1.10))),'',[(.2,'whispers',.04)]),
        (1.8,amb('mani',sh('M1',(.5,.70,.30),(.5,.70,.27),LIGHTUP(.3,.1,.8,.7),O('jh_sona',lambda t:.80+.004*sin(t*1.1),.92,.52,breathe=26,shadow=.5),O('jh_kala',lambda t:.40+.004*sin(t*1.3+1),1.06,.86,breathe=24,shadow=.5),DUST(.4,col=(235,200,140)),blur=7,dim=.75)),''))
# ---------- 11: some days back ----------
def back(t,u,T_):im=sp(3,1.,1.25,.9,back=True)(t,u,T_);return im
back.key='space';back.actor='samay'
line(11,(1.5,amb('mani',sh('M3',(.5,.40,.5),(.5,.40,.44),GEM(.5,.52,lambda t:.62+1.9*ease(np.clip(t/1.6,0,1))**2.2,1.,rays=1.),blur=12,dim=.35)),'zoom',[(.6,'riser',.14)]),
        (1.25,sh(back,None,None,GEM(.5,.5,lambda t:.42-.12*t,.8,rot=lambda t:-4.*t,rays=.6)),'flash',[(.0,'clock_race',.10)]),
        (1.5,shc('R1',go((0,.52,.36,.44),(1.6,.42,.46,.72)),DUST(.35,col=(120,190,235)),FLY(.25,.35)),'fade',[(.2,'bell',.03)]))

# ---------- 12: Raj, an ordinary boy ----------
RD=floor(.60,.52);W1=Crowd(41,[(.30,1.26)],to=(-2.6,1.20),spread=0,length=(.46,.47),thick=.036,speed=(.17,.171),looks=('ajgar',),bend=.05)
line(12,(1.,amb('gali',shc('R1',go((0,.34,.70,.50),(2.3,.50,.70,.46)),RUNNER('raj',.24,.90,.34,x2=.54,v=True,sp_=.92,ph=.1),FLY(.5,.3,-.05),DUST(.3,col=(120,190,235)))),'',[(.25,'step',.10),(.80,'step',.10),(1.35,'step',.10),(1.9,'step',.10),(.5,'cyclebell',.03,.5)] if 0 else [(.25,'step',.10),(.80,'step',.10),(1.35,'step',.10),(1.9,'step',.10)]))
# ---------- 13: snakes frighten him ----------
line(13,(1.25,amb('gali',sh('R1',(.46,.82,.33),(.46,.82,.32),RUNNER('raj',.30,.885,.40,x2=.40,v=True,sp_=.92,ph=.6,t1=.62),APPEAR(O('raj_jam',.375,.885,.40,v=True,breathe=3),.62),SNAKES(W1,RD,t0=.6))),'whip',[(.3,'step',.14),(.62,'scrape',.14),(.15,H2,.16,.4)]),
        (1.6,amb('gali',sh('R1',(.40,.55,.5),(.40,.55,.46),F('raj_dar',.5,.48,.62,shake=2.),REACT('raj','dar',at=.10),blur=9)),'zoom',[(.5,'heart',.26),(1.3,'heart',.26)]))
# ---------- 14: he goes another way ----------
def lizard(x,y,t):   # it looks around, its tail moves
    e=np.clip((420-x)/420,0,1);return x+5*sin(t*9)*(x>1250),y+26*e**2*sin(t*5+x*.006)-10*(x>1250)*np.clip(sin(t*7),0,1)
hop=lambda t,a:max(0.,1-((t-a-.16)/.16)**2) if a<t<a+.32 else 0.
line(14,(1.35,amb('gali',sh('R1',(.43,.70,.46),(.42,.70,.43),O('raj_jam',lambda t:.34+.0016*sin(t*47)*s(.1,.3,t),.90,.40,v=True,breathe=2),SNAKES(W1,RD,t0=1.7),DUST(.3,col=(120,190,235)))),'',[(.2,'heart',.24),(1.0,'heart',.24)]),
        (1.05,amb('gali',sh('R1',(.55,.80,.30),(.55,.80,.28),O('haath_kaamp',lambda t:.50+.004*sin(t*43),1.12,.86,rot=lambda t:.012*sin(t*51),shadow=0,breathe=0),blur=10)),'',[(.1,'heart',.28),(.8,'heart',.28)]),
        (1.45,amb('gali',sh('R1',(.36,.70,.47),(.32,.70,.47),SNAKES(W1,RD,t0=2.4),O('raj_chaunk',lambda t:.36-.075*s(0,.22,t)-.075*s(.40,.62,t),lambda t:.90-.02*hop(t,0.)-.02*hop(t,.38),.40,v=True,breathe=2))),'whip',[(.20,'step',.16),(.60,'step',.16),(.05,'gasp',.10)]),
        (1.7,amb('gali',sh('R1',(.062,.20,.12),(.062,.20,.112),O('chhipkali',.692,.625,.30,rot=-.10,shadow=0,breathe=0,warp=lizard,dark=1.,a=.35),O('chhipkali',.68,.60,.30,rot=-.10,shadow=0,breathe=0,warp=lizard),F('raj_shock',.27,lambda t:1.35-.83*back_((t-.30)/.24,2.2)-.10*hop(t,.95),.50,shake=lambda t:2.*(t>.6),look=8),blur=4)),'',[(.0,'tick',.10),(.30,'pop',.22),(.95,'pop',.18),(.34,'gasp',.12)]))
# ---------- 15: something moves in the bushes ----------
def rustle(x,y,t):
    k=np.clip((1400-y)/1400,0,1);b=(.35+.65*(sin(t*2.6)>-.2));return x+(13*sin(t*23+y*.010)+7*sin(t*37+x*.012))*k*b,y+6*sin(t*29+x*.014)*k*b
line(15,(1.6,amb('jhaadi',shc('R2',go((0,.36,.60,.52),(1.8,.40,.62,.42)),O('jhaadi',.52,1.02,.80,shadow=.5,breathe=0,warp=rustle),LEAVES(.52,.45),DUST(.4,col=(130,200,240)))),'fade',[(.1,'cloth',.30),(.7,'cloth',.30),(1.2,'cloth_s',.25),(.9,H3,.08)]),
        (1.6,amb('jhaadi',sh('R2',(.55,.35,.5),(.55,.35,.45),TURN(F('raj_calm',.5,.46,.58,dh=.06,look=lambda t:-4+15*s(.40,.48,t),rot=lambda t:.03*s(.42,.6,t),blink=lambda t:hits(t,.30,1.,.10)),F('raj_dar',.5,lambda t:.46-.012*hop(t,.82),.58,dh=.06,look=11,rot=.03),.82),DUST(.4,col=(130,200,240)),blur=8)),'',[(.45,'cloth_s',.16,.6),(.80,'heart',.16)]))
# ---------- 16: the little green snake ----------
def squirm(x,y,t):
    g=np.exp(-((x-1950)/420)**2)*np.clip((900-y)/900,0,1);k=np.clip(sin(t*3.4),0,1)**2;return x-g*70*k*sin(t*7),y+g*60*k-14*np.exp(-((x-900)/700)**2)*sin(t*3.4+1)
line(16,(2.3,amb('jhaadi',shc('R2',go((0,.38,.76,.42),(2.4,.42,.78,.34)),O('mani_dabaa',.53,.86,.40,shadow=.55,breathe=0,warp=squirm),O('tehni',.42,.90,.46,rot=lambda t:.05+.012*np.clip(sin(t*3.4),0,1)*sin(t*7),shadow=.3,breathe=0),DUST(.4,col=(130,200,240)))),'whip',[(.3,'creak',.12),(1.2,'creak',.09),(.8,H3,.06)]),
        (1.9,amb('jhaadi',sh('R2',(.45,.60,.4),(.45,.60,.36),MANIEYE('mani_face',.5,1.02,2.2,2.45),blur=12)),'',[(.3,'heart',.14),(1.3,'heart',.14)]))
