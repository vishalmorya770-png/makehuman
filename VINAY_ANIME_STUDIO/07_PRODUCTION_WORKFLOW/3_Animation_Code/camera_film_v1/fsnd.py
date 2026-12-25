"""Poori film ke sound effect aur mahaul. Sab yahin code se bana hai, koi bahar ki file nahi."""
from snd import *; import json
from scipy.io import wavfile
C=json.load(open('cues.json')); O={g:(a,d) for g,a,d in C['O']}; WT=C['WT']; END=C['T']
S=lambda g,o=0:O[g][0]+o; D=lambda g:O[g][1]; w=lambda g,i,df=1.: S(g)+(WT[str(g)][i][1] if str(g) in WT and i<len(WT[str(g)]) else df)
m=Mix(END+1.)
R=lambda a,b:float(rng.uniform(a,b))
# --- nayi awaazein
def bell(f=1900,x=1.4): t=T(x); return nm(sum(a*np.sin(pi2*f*k*t)*np.exp(-t*d) for k,a,d in((1,1,3.2),(2.01,.5,5),(2.98,.35,7),(.5,.3,2.5))))
def shopbell(): y=np.zeros(int(1.8*SR)); [np.add.at(y,np.arange(int(s*SR),int(s*SR)+len(b)),b*g) for s,g,b in((0,1,bell(2350,1.2)),(.13,.7,bell(2210,1.2)),(.31,.45,bell(2350,1.2)))]; return nm(y)
def chime(f=330,x=3.): t=T(x); return nm(sum(a*np.sin(pi2*f*k*t)*np.exp(-t*d) for k,a,d in((1,1,1.2),(2,.6,1.8),(2.4,.4,2.2),(3.8,.25,3.4),(5.2,.15,5))))
def cyclebell(): return nm(np.concatenate([bell(3100,.09),bell(3100,.09),bell(3100,.9)]))
def bird(seed=0):
    r=np.random.default_rng(seed); y=np.zeros(int(1.3*SR)); t0=0.
    for _ in range(int(r.integers(3,7))):
        x=r.uniform(.05,.12); t=T(x); f=r.uniform(2900,4600); q=np.sin(pi2*(f*t+r.uniform(-9000,9000)*t*t))*np.sin(np.pi*t/x)**2; i=int(t0*SR); y[i:i+len(q)]+=q[:len(y)-i]; t0+=x+r.uniform(.03,.13)
        if t0>1.1: break
    return nm(y)
def birds(x,seed=1,rate=.9):
    y=np.zeros((2,int(x*SR)+2*SR)); r=np.random.default_rng(seed)
    for k in range(int(x*rate)): b=bird(seed*50+k); i=int(r.uniform(0,x)*SR); p=r.random(); g=r.uniform(.3,1); y[0,i:i+len(b)]+=b*(1-p)*g; y[1,i:i+len(b)]+=b*p*g
    return nm(y[:,:int(x*SR)])
def rain(x,seed=3): r=np.random.default_rng(seed); n=np.stack([bp(r.standard_normal(int(x*SR)),900,9000)+.5*bp(r.standard_normal(int(x*SR)),200,900) for _ in(0,1)]); d=np.stack([hp((r.random(int(x*SR))>.9993)*r.standard_normal(int(x*SR)),1500) for _ in(0,1)]); return nm(nm(n)+.8*nm(d))
def crowd(x,seed=2,lo=280,hi=1500):
    r=np.random.default_rng(seed); y=np.zeros((2,int(x*SR)))
    for i in range(12): s=bp(r.standard_normal(int(x*SR)),lo+40*i,hi+60*i,1)*np.clip(np.sin(pi2*r.uniform(2.2,4.6)*T(x)+r.random()*6),0,1)**1.5*slow(x,1.3,.05,seed*20+i); p=r.random(); y[0]+=s*(1-p); y[1]+=s*p
    return nm(y)
def traffic(x,seed=4): r=np.random.default_rng(seed); return nm(np.stack([lp(r.standard_normal(int(x*SR)),260)*slow(x,.35,.35,seed+i)+.12*bp(r.standard_normal(int(x*SR)),500,1400,1)*slow(x,.5,.1,seed+9+i) for i in(0,1)]))
def carpass(x=2.6): t=T(x)/x; e=np.exp(-((t-.55)/.18)**2); f=np.where(t<.55,1.06,.92); b=lp(np.sign(np.sin(pi2*np.cumsum(78*f)/SR))+wn(x)*1.2,520)*e; p=ss_(t); return nm(np.stack([b*np.sqrt(1-p),b*np.sqrt(p)]))
def ss_(t): t=np.clip((t-.2)/.7,0,1); return t*t*(3-2*t)
def horn(f=311,x=.7): t=T(x); return nm(sum(np.sign(np.sin(pi2*f*k*t))*.5+np.sin(pi2*f*k*t) for k in(1,1.26))*np.clip(np.minimum(t/.03,(x-t)/.08),0,1))
def train(x=5.): t=T(x); q=sum(np.sin(pi2*f*t+.3*np.sin(pi2*5*t)) for f in(277,349,415)); return nm(lp(q,900)*np.sin(np.pi*np.clip(t/x,0,1))**1.2+.7*lp(wn(x),180)*3)
def meow(): x=.75; t=T(x); f=520+330*np.sin(np.pi*(t/x)**.7)-120*t; ph=np.cumsum(f)/SR; y=sum(np.sin(pi2*ph*k)/k**.9 for k in range(1,9)); return nm(bp(y,600,2600,1)*np.sin(np.pi*t/x)**.8)
def coin(): f=R(3600,5200); t=T(.5); return nm(sum(np.sin(pi2*f*k*t)*np.exp(-t*d) for k,d in((1,16),(1.52,22),(2.31,30)))+.3*wn(.5)*np.exp(-t*220))
def keyclick(deep=1.): 
    y=np.zeros(int(.9*SR))
    for s,g,f in((0,.35,2600),(.05,.35,2450),(.10,.4,2300),(.17,1.,1500)): i=int(s*SR); t=T(.7)[:len(y)-i]; y[i:i+len(t)]+=g*(np.sin(pi2*f*t)*np.exp(-t*70)+.8*np.sin(pi2*f*.37*t)*np.exp(-t*40)+wn(.7)[:len(t)]*np.exp(-t*260)+deep*(s>.1)*1.5*np.sin(pi2*92*t)*np.exp(-t*14))
    return nm(y)
def glassbreak():
    y=np.zeros(int(1.8*SR)); y[:int(.25*SR)]+=1.4*wn(.25)*np.exp(-T(.25)*38)
    for k in range(34): s=R(0,.75)**1.6; f=R(2200,8200); t=T(.45); q=np.sin(pi2*f*t)*np.exp(-t*R(14,40))*R(.15,.7); i=int(s*SR); y[i:i+len(q)]+=q
    return nm(hp(y,700))
def shardjoin(): t=T(.4); f=R(2600,5200); return nm(np.sin(pi2*f*t)*np.exp(-t*20)+.5*np.sin(pi2*f*2.4*t)*np.exp(-t*30)+.4*wn(.4)*np.exp(-t*200))
def drop(f=1100): t=T(.35); return nm(np.sin(pi2*(f*t+900*t*t))*np.exp(-t*24)+.2*wn(.35)*np.exp(-t*160))
def knock(f=170): t=T(.28); return nm(np.sin(pi2*f*t)*np.exp(-t*34)+.7*np.sin(pi2*f*2.3*t)*np.exp(-t*60)+.6*wn(.28)*np.exp(-t*140))
def thunk(f=62): t=T(.9); return nm(np.tanh(1.8*np.sin(pi2*(f*t+10*np.exp(-t*40)*.02))*np.exp(-t*7))+.5*bp(wn(.9),700,2600)*np.exp(-t*70)+.35*np.sin(pi2*640*t)*np.exp(-t*28))
def scratch(n): 
    x=max(.25,n/15); y=np.zeros(int((x+.1)*SR))
    for k in range(int(n)): q=nm(bp(wn(.075),1900,7200)*np.sin(np.pi*T(.075)/.075)**.7)*R(.45,1); i=int((k/15+R(0,.015))*SR); q=q[:len(y)-i]; y[i:i+len(q)]+=q
    return nm(y)
def static(x): return nm(bp(wn(x),900,3400)*slow(x,38,.0,8)**2+.5*(rng.random(int(x*SR))>.9986)*wn(x)*3)
def rumble(x,f=42): return nm(lp(wn(x),95)*4+np.sin(pi2*f*T(x))*slow(x,3,.4,5)*.5)
def boil(x): return nm(bp(wn(x),220,900)*slow(x,17,.1,6)+.4*bp(wn(x),3500,8000)*slow(x,3,.4,7))
def dog(): 
    y=np.zeros(int(1.4*SR))
    for s in(0,.42): t=T(.24); q=bp(np.sign(np.sin(pi2*np.cumsum(380-420*t)/SR))+.7*wn(.24),350,1700,1)*np.sin(np.pi*t/.24)**.7; i=int(s*SR); y[i:i+len(q)]+=q
    return nm(y)
def fan(x): t=T(x); return nm(lp(wn(x),420)*(1+.35*np.sin(pi2*3.1*t))+.25*np.sin(pi2*97*t))
def flap(x=.7): return nm(lp(wn(x),1300)*np.sin(np.pi*T(x)/x)**2*slow(x,16,.1,int(rng.integers(99))))
def powerdown(x=1.6): t=T(x); f=420*np.exp(-t*1.9)+40; ph=np.cumsum(f)/SR; return nm((np.sin(pi2*ph)+.5*np.sin(pi2*2*ph)+.25*np.sin(pi2*3*ph))*np.exp(-t*1.4)*np.minimum(1,t/.02))
def powerup(x=1.4): t=T(x); f=55+260*(t/x)**2.2; ph=np.cumsum(f)/SR; return nm((np.sin(pi2*ph)+.5*np.sin(pi2*2.01*ph)+.3*np.sin(pi2*3.02*ph))*np.sin(np.pi*np.clip(t/x,0,1)**1.6)**.8)
def tealhum(x): t=T(x); return nm(sum(np.sin(pi2*f*t+.6*np.sin(pi2*.8*t+f))*a for f,a in((110,1),(220.7,.6),(331,.35),(554,.16)))*slow(x,1.4,.5,9))
def rwhisp(x): r=np.random.default_rng(77); return nm(bp(r.standard_normal(int(x*SR)),1800,6500)*slow(x,9,.0,31)**2)
def steps(t0,n,gap,g,pan=(0,0),kind='out',wet=.25,rev_=None):
    for k in range(n): m.add(t0+k*gap+R(-.012,.012),step(),g*R(.8,1.1),pan[0]+(pan[1]-pan[0])*k/max(1,n-1),kind,wet)
def crick(t,x,g,pan=0.): m.add(t,creak(x),g,pan,'room',.3)
def shut(t,g=.5): m.add(t,shutter(),g,0,'room',.3); m.add(t+.03,glassring(2.2,1245),g*.17,0,'hall',.5); m.add(t,boom(1.6),g*.25)
def write(t,txt,g=.12): m.add(t,scratch(len(txt)),g,-.1,'room',.12)
def dbl(t,n,g=.24,step_=.95): [m.add(t+k*step_,heart(),g*(1+.05*k)) for k in range(n)]
E1=lambda g:S(g)+D(g)
# ============ SCENE 1 (1-19)
m.bed(0,S(4,.6),crickets,.045,.8,1.2); m.bed(S(10,-.1),S(12),crickets,.022,.5,.9); m.bed(0,S(18),wind,.050,.8,1.0); m.bed(0,S(2),hum,.010,.5,.4,.15); m.bed(S(3),S(4),hum,.020,.2,.3,.3); m.bed(S(9),S(15,1.2),hum,.013,.1,.1,.2)
m.add(S(1,.25),tick(1300),.05,-.35,'out',.6)
for k in range(5): m.add(S(1,.9+k),tick(1500 if k%2 else 1250),.042,-.35,'out',.6)
m.add(S(2,.02),cloth(.8),.12,-.1,'out',.15); m.add(S(2,1.35),breath(1.2,False),.05); m.add(S(3,.1),creak(1.1),.03,.4,'out',.5); m.add(S(3,.2),wind(1.8,9,300,1200),.07,.2)
for o in(.25,2.65): m.add(S(4,o),breath(1.7),.20,-.45,'room',.25)
m.add(S(4,1.7),breath(.6,False),.11,.25); dbl(S(4,1.2),3,.26,.85); m.add(S(4,.9),cloth(.7),.05,-.3); m.add(S(4,2.6),riser(1.45),.05)
shut(S(5,.42),.55)
for o,x in((.12,.42),(.78,.42),(1.42,.48)): m.add(S(6,o),paper(x),.16,.05,'room',.15)
for k in range(10): m.add(S(6,.12+k*.235),tick(1900+60*(k%3)),.08,.4,'room',.15)
m.add(S(7,.02),paper(.4),.09,-.1); m.add(S(7,1.9),breath(.9,False),.05,.4); m.add(S(8,.05),boom(2.6),.22,0,'hall',.3); m.add(S(8,2.55),riser(1.75),.05)
m.add(S(9,-.12),whoosh(.6),.30,.1); m.add(S(9,.14),scrape(),.26,0,'out',.3); m.add(S(9,.22),cloth(.4),.14); m.add(S(9,.5),breath(.7,False),.12); m.add(S(10,.0),wind(1.6,21,220,900),.14); m.add(S(10,.15),creak(.9),.05,.25,'out',.5)
write(S(11,1.5),'AARAV'); dbl(S(12,.1),1,.34); write(S(13,1.2),"DON'T LET",.13); write(S(13,2.0),'HIM SEE YOU.',.13); dbl(S(13,3.6),2,.30)
m.add(S(14,.3),step(),.20,.3,'out',.4); m.add(S(14,.9),scrape(),.14,.3,'out',.4); m.add(S(14,2.2),breath(.9,False),.10)
for k in range(4): m.add(S(15,.35+.62*k),thunk(66-4*k),.34,.6-.4*k,'hall',.4)
m.add(S(16,.3),breath(1.6),.15,-.4,'room',.2); m.add(S(16,2.4),breath(1.6),.17,-.2,'room',.2); m.add(S(16,3.2),rwhisp(1.8),.04,-.5,'hall',.5); m.add(S(17,3.3),breath(.35,False),.10)
for k in range(9): m.add(S(18,.3+k*.55),nm(tick(1400)[::-1]),.09,.3 if k%2 else -.3,'room',.3)
m.add(S(18,4.8),riser(2.2),.10); 
for k in range(3): m.add(S(19,.35+k*1.15),chime(294,3.2),.055,.3,'hall',.5)
m.bed(S(19,1.),S(24),traffic,.026,1.2,1.); m.bed(S(19,1.),S(23),lambda x:crowd(x,5),.012,1.5,1.)
m.add(S(20,.15),powerup(1.2),.06,0,'hall',.4); m.add(S(20,1.5),boom(2.6),.24,0,'hall',.3)
# ============ SCENE 2 dukaan
steps(S(21,.2),7,.56,.12,(-.4,.1)); m.add(S(21,1.1),cyclebell(),.05,-.6,'out',.5); m.add(S(21,3.4),bird(3),.02,.5,'out',.5); m.add(S(23,.25),shopbell(),.12,.2,'room',.4); m.add(S(23,.15),creak(.9),.07,.2,'room',.3); steps(S(23,1.5),4,.6,.12,(-.1,.1),'room')
for a,b in((23,28),(35,40),(42,46)): 
    x0,x1=S(a,.8),S(b); k=0
    while x0+k*.5<x1: m.add(x0+k*.5,tick(1750 if k%2 else 1500),.030 if k%3 else .042,-.5+.25*(k%5),'room',.35); k+=1
m.add(S(24,.3),flap(.6),.04,.2); m.add(S(27,5.0),chime(392,2.6),.028,-.5,'hall',.5); m.add(S(28,2.6),glassring(1.6,1660),.02)
m.add(S(29,.1),glassring(2.6,1245),.10,0,'hall',.6); m.add(S(29,.2),powerup(1.3),.035); m.add(S(31,.5),keyclick(.2),.04,.3,'room',.3); m.add(S(31,2.),coin(),.02,.2); m.add(S(32,.4),wind(3.2,31,220,1000),.12); m.add(S(33,.5),knock(210),.12,0,'room',.2); m.add(S(34,.2),cloth(.8),.10); m.add(S(34,2.2),step(),.10,0,'room',.2)
m.bed(S(35),S(36),lambda x:nm(lp(wn(x),300)*slow(x,8,.2,3)),.018); m.add(S(37,.1),cloth(.4),.06); m.add(S(38,.2),creak(1.),.07,-.2,'room',.3); m.add(S(39,1.),keyclick(1.),.12,.1,'hall',.6)
for k,o in enumerate((.35,.62,.95,1.15,1.5)): m.add(S(42,o),coin(),.07,.1*k-.2,'room',.25)
m.add(S(42,.5),paper(.4),.08); m.add(S(43,.4),cloth(.6),.09); m.add(S(43,1.2),leather(.6) if 'leather' in globals() else creak(.4),.03); steps(S(44,.0),2,.55,.14,(.1,.1),'room'); m.add(S(44,1.2),scrape(),.05,.1); m.add(S(45,.05),boom(2.4),.16,0,'hall',.4)
m.bed(S(46),S(48),traffic,.026,.3,1.); steps(S(46,.2),6,.57,.12,(.1,-.2)); m.add(S(46,.9),shopbell(),.05,.4,'out',.4); steps(S(47,.1),4,.6,.07,(-.2,-.4),'out',.5); m.add(w(47,4,1.8),thunk(70),.16,.4,'out',.5); m.add(w(47,4,1.8)+.35,thunk(64),.12,.6,'out',.5)
# ============ SCENE 3 kamra (48-71)
m.bed(S(48),S(60,.05),lambda x:crickets(x),.010,1.,.05); m.bed(S(48),S(60,.05),lambda x:hum(x),.006,1,.05,.3); m.bed(S(61),S(72),lambda x:crickets(x),.008,1.5,.4); m.bed(S(61),S(72),lambda x:hum(x),.006,1,.3,.3)
def clockbed(a,b,g=.028,pan=-.3,gap=1.):
    k=0
    while a+k*gap<b: m.add(a+k*gap,tick(1700 if k%2 else 1450),g,pan,'room',.3); k+=1
clockbed(S(48,.3),S(60)); clockbed(S(63),S(68)); m.add(S(48,.4),cloth(1.),.09); m.add(S(48,1.9),cloth(.7),.07); m.add(S(49,.4),cloth(.5),.08); m.add(S(49,1.1),keyclick(.4),.14,0,'room',.2); shut(S(50,.55),.42); m.add(S(51,.6),paper(1.2),.14); m.add(S(51,2.6),paper(.5),.09); m.add(S(52,1.),paper(.4),.06); m.add(S(53,2.),paper(.3),.05); m.add(S(55,.8),paper(.35),.08); m.add(S(56,.3),paper(.25),.12); m.add(S(56,.32),knock(260),.06)
m.add(S(57,.0),wind(2.6,41,250,1200),.17); m.add(S(57,.35),flap(1.),.12,-.4); [m.add(S(57,.5+.22*k),paper(.2),.06,-.3) for k in range(5)]; m.add(S(57,1.5),knock(120),.22,-.3,'room',.2); m.add(S(58,.3),cloth(.6),.09); m.add(w(58,8,3.6) if len(WT.get('58',[]))>8 else S(58,3.6),glassring(.7,2400),.09,.2); m.add(S(59,.1),riser(2.7),.07); dbl(S(59,.7),2,.30,1.1); m.add(S(59,.6),cloth(.7),.07)
m.add(S(60,.0),glassbreak(),.60,.1,'room',.25); m.add(S(60,.0),knock(140),.3); 
for k,o in enumerate((.3,1.0,1.6)): m.add(S(61,o),drop(1000+150*k),.10,.2,'room',.4)
m.add(S(61,.5),breath(.8,False),.09)
for i,o in enumerate((1.2,2.2,3.2)): m.add(S(62,o),tick(2300),.10,-.2+.2*i,'hall',.4)
m.add(S(64,.4),keyclick(.4),.13,0,'room',.2); shut(S(64,2.9),.42); m.add(S(65,.3),paper(1.),.13); m.bed(S(66),S(69),lambda x:wind(x,51),.035,.3,.4)
[m.add(S(67,.3+k),tick(1600),.08,0,'room',.3) for k in range(3)]; m.add(S(68,.25),meow(),.10,-.2,'room',.4); m.add(S(68,.15),keyclick(.6),.10,-.3,'room',.4); m.add(S(68,.1),boom(1.4),.18); m.add(S(69,.3),scrape(),.20,0,'room',.2); m.add(S(69,.55),step(),.15); m.add(S(70,.3),cloth(.4),.05); m.add(S(71,.5),breath(1.4),.10)
# ============ SCENE 4 din (72-85)
m.bed(S(72),S(75),lambda x:birds(x,2),.030,.4,.5); m.bed(S(73),S(76),traffic,.03,.5,.5); shut(S(73,2.2),.32); m.add(S(74,.1),carpass(3.2),.18); m.add(S(74,1.6),horn(392,.4),.04,.3,'out',.4); m.bed(S(75),S(79),lambda x:crowd(x,7),.045,.4,.5); m.add(S(76,.3),riser(1.2),.03); m.add(S(78,.2),whoosh(.5),.12); m.add(S(78,1.35),knock(150),.22,.2); m.add(S(78,1.38),glassbreak(),.07,.2)
m.bed(S(79),S(80),lambda x:birds(x,4),.030,.3,.3); shut(S(79,1.5),.28); m.bed(S(80,-.2),S(81),rain,.085,.3,.3); m.add(S(80,.7),horn(233,.9),.055,-.5,'out',.5); steps(S(80,.5),8,.24,.09,(-.4,-.7)); m.add(S(80,1.2),boom(2.4),.10,.3,'out',.6)
m.bed(S(81),S(82),lambda x:crowd(x,9),.035,.2,.3); m.add(S(81,.05),bell(1450,1.8),.06,.4,'room',.5); m.add(S(81,.4),creak(.4),.06); m.bed(S(82),S(84),lambda x:wind(x,61),.045,.4,.6); m.bed(S(82),S(84),lambda x:birds(x,6,.35),.018,.4,.6); m.bed(S(82),S(84),traffic,.02,.4,.6)
for o in(.2,.7,1.2,1.8,2.3): m.add(S(84,o),paper(.3),.09,R(-.3,.3))
m.add(S(85,.05),boom(2.8),.24,0,'hall',.4); m.add(S(85,.9),riser(1.9),.05)
# ============ SCENE 5 raat (86-122)
m.bed(S(86),S(98),lambda x:hum(x),.007,.6,.3,.3); m.bed(S(86),S(90),lambda x:crickets(x),.008,.6,.5); [m.add(S(86,.3+.45*k),cloth(.35),.045) for k in range(4)]; m.add(S(86,2.2),glassring(1.2,2100),.02)
for g,ns in((87,3),(88,3)): [m.add(S(g,.4+k*(D(g)-.8)/ns),step(),.13+.05*k+(.08 if g==88 else 0),-.6+.4*k,'hall',.55) for k in range(ns)]
m.add(S(89,.1),step(),.30,.2,'hall',.5); m.add(S(89,2.6),glassring(1.6,622),.03); m.add(S(90,.5),keyclick(1.),.17,.2,'room',.3); m.add(S(90,.3),scrape(),.10,.2); m.add(S(90,2.2),creak(.7),.05,.3,'room',.4); m.add(S(91,1.2),keyclick(.4),.12,0,'room',.2); shut(S(92,.3),.40); clockbed(S(92,1.2),S(99),.036)
m.add(S(94,3.9),paper(.9),.15); m.add(S(94,5.0),paper(.9),.15); m.add(S(94,.5),nm(lp(wn(1.4),900)*slow(1.4,40,.2,2)),.03); m.add(S(95,.8),riser(1.25),.07); m.add(S(95,1.3),breath(.6,False),.10); dbl(S(97,.6),6,.22,.95); m.add(S(98,2.2),whoosh(.4),.14); m.add(S(98,2.4),wind(2.,71,250,900),.05); m.add(S(99,2.3),whoosh(.35),.12); m.add(S(99,2.5),thunk(80),.10,.3,'room',.3)
for k in range(9): m.add(S(100,.1+.2*k),paper(.14),.05)
m.add(S(101,5.2),glassring(2.6,932),.07,0,'hall',.6); m.add(S(101,5.0),powerup(1.6),.05); m.add(S(102,1.1),glassring(2.4,1245),.07,0,'hall',.6); m.add(S(103,.1),glassring(3.,1245),.08,0,'hall',.6); m.add(S(104,.2),breath(1.1),.10); m.add(S(105,.2),creak(.9),.07,.2,'room',.3); m.add(S(105,1.2),cloth(.8),.06)
m.add(S(106,.85),keyclick(1.),.30,0,'room',.35); m.add(S(107,1.95),keyclick(1.6),.42,0,'hall',.5); m.add(S(107,2.1),boom(2.8),.24,0,'hall',.4); m.add(S(109,.1),shopbell(),.02,-.3,'hall',.8); m.bed(S(110),S(114),tealhum,.030,.8,.8); m.add(S(110,.2),powerup(1.5),.06); m.bed(S(110),S(112),lambda x:wind(x,81,160,500),.05,.5,.5)
write(w(111,4,3.) if len(WT.get('111',[]))>4 else S(111,3.5),'AARAV'); write(S(113,1.5),'THE SECOND ARTIFACT'); write(S(113,2.85),'IS NOT A CAMERA.'); m.add(S(113,5.),boom(2.2),.10); crick(S(114,.6),.6,.10); crick(S(114,1.7),.6,.12); crick(S(114,2.9),.8,.13); m.bed(S(114),S(118),tealhum,.045,.3,.3)
t=0.; g=.42
while t<D(115)+1.35: m.add(S(115,.1+t),tick(2100),.10+.10*t/5.5,0,'room',.3); t+=g; g=max(.055,g*.90)
m.add(S(116,1.36),thunk(58),.30,0,'hall',.4); m.add(S(117,.4),paper(1.),.14); m.add(S(117,1.7),paper(.6),.10); m.add(S(118,.1),rumble(2.6),.14); m.add(S(118,.1),boom(3.),.18,0,'hall',.6); m.add(S(119,.3),scrape(),.05); m.bed(S(119),S(120),lambda x:rumble(x),.03)
write(S(120,.9),'WHEN THE TWO ARTIFACTS MEET,'); write(S(120,3.),'THE HIDDEN DOOR WILL OPEN.'); m.bed(S(121),E1(122),tealhum,.05,.3,.03); m.add(S(122,.9),powerup(1.9),.07); 
# ============ SCENE 6 subah (123-141)
m.bed(S(123),S(136),lambda x:birds(x,8,.7),.020,.4,.8); m.bed(S(123),S(136),traffic,.018,.4,.6); steps(S(123,.05),10,.48,.17,(-.1,.1)); m.add(w(124,4,1.6),crea(.5) if 'crea' in globals() else creak(.7),.09,.1,'out',.3); m.add(w(124,10,4.2),creak(1.),.12,.1,'out',.3); m.add(S(124,.4),wind(3.,91,200,800),.05)
for o in(.15,.55,.95): m.add(S(125,o),knock(150),.36,-.1,'hall',.35)
for k in range(5): m.add(S(126,.1+.24*k),nm(bp(wn(.2),1400,5200)*np.sin(np.pi*T(.2)/.2)),.05,R(-.1,.2))
m.bed(S(127),S(129),lambda x:wind(x,95,140,420),.05,.3,.3); [m.add(S(128,.1+o),knock(110),.12,0,'hall',.5) for o in(0,wt_ if False else 1.7,3.3)]
m.bed(S(129),S(133,.45),boil,.040,.2,.1,.3); m.bed(S(129),S(134),lambda x:crowd(x,12),.010,.3,.3); m.add(S(129,.5),coin(),.02,-.5); m.add(S(130,-.1),whoosh(.4),.16); m.add(S(133,.38),knock(240),.26,.1,'room',.2); m.add(S(133,.40),bell(900,.9),.05); dbl(S(135,.2),3,.26,.85); m.add(S(135,.5),scrape(),.05,-.3); m.bed(S(136),S(139),lambda x:wind(x,97,140,500),.045,.3,.3); m.add(S(138,.5),glassring(2.,1245),.06,0,'hall',.6); m.add(S(138,1.6),coin(),.05); m.add(S(138,1.55),keyclick(.2),.06)
steps(S(139,.0),12,.27,.20,(-.1,.1)); [m.add(S(139,.1+.55*k),breath(.4,k%2==0),.09) for k in range(5)]; m.add(w(139,5,2.4)-.1,knock(120),.26,.2,'room',.25); m.add(S(140,.05),thunk(74),.28,.5,'room',.3); m.add(S(140,.12),keyclick(.8),.12,.5,'room',.3); [m.add(S(140,.5+.7*k),breath(.55,k%2==0),.10) for k in range(3)]; shut(w(141,4,1.6),.46); m.add(w(141,4,1.6)+.3,paper(.8),.12,-.2)
# photoein 142-149
m.add(S(142,.2),train(5.4),.05,.4,'hall',.7); m.add(S(142,.05),paper(.4),.10); write(S(142,max(.3,D(142)-(w(142,9,2.7)-S(142)-.15)-.0-2.0)+2.55),'COME ALONE.'); write(S(143,.9),'HE IS NOT THE DANGER.'); m.add(S(145,.5),breath(1.8),.18); m.add(S(145,.1),cloth(.8),.07); write(S(146,1.35),'DO NOT TRUST THE PHOTOGRAPH.',.17); clockbed(S(147),S(148,.1),.05); m.bed(S(148),S(149),lambda x:wind(x,99),.05,.3,.3); m.bed(S(149),E1(149),lambda x:nm(lp(drone(x,41),300)),.05,1.5,.02); m.add(S(149,5.2),riser(2.0),.10)
# ============ SCENE 7 station (150-196)
m.bed(S(150),S(168),crickets,.020,.8,1.); m.bed(S(150),S(176),lambda x:wind(x,101),.050,.8,.6); m.bed(S(178),S(196),lambda x:wind(x,102),.040,.5,.8); m.bed(S(150),S(168),lambda x:hum(x),.009,.8,.3,.3); m.add(S(150,.1),creak(1.3),.11,-.4,'out',.5); m.add(S(150,.2),bell(700,.8),.02,-.4); steps(S(150,2.8),7,.55,.11,(-.2,.2),'hall',.35); m.add(S(151,.2),static(1.),.012,.3); m.add(S(152,.6),tick(1200),.18,0,'hall',.5); m.add(S(152,2.4),tick(1150),.12,0,'hall',.5)
steps(S(153,.1),4,.67,.14,(-.3,.1),'hall',.45); m.add(S(153,2.72),step(),.17,-.7,'hall',.6); m.add(w(154,6,2.6)-.4,powerup(1.4),.12); m.bed(w(154,6,2.6)-.2,S(156),tealhum,.035,.5,1.); m.add(S(155,.2),paper(1.),.12); m.add(S(156,.3),breath(.5,False),.12); clockbed(S(157),S(158),.06); m.bed(S(157),S(161),lambda x:nm(lp(drone(x,41),300)),.030,1.,.4); m.add(S(159,.3),rev(nm(bp(wn(.5),300,2000)*np.exp(-T(.5)*9)),'hall',.8),.02)
m.add(S(160,.1),wind(1.9,103,200,900),.14); m.add(S(161,-.1),whoosh(.5),.22); shut(S(161,1.1),.52); m.add(S(162,.1),paper(.6),.12); m.add(S(163,1.1),glassring(2.6,1245),.09,0,'hall',.6); m.add(S(164,.1),wind(2.6,105,250,1300),.18); write(S(165,.7),'YOU HAVE FOUND'); write(S(165,1.75),'THE SECOND ARTIFACT.'); write(S(166,.6),'NOW FIND ITS OWNER.'); m.add(S(167,.6),breath(.7),.07)
b=w(168,11,3.8)-.1; m.add(b,static(1.4),.24,.1,'hall',.3); m.add(b,horn(960,.5),.05,.1,'hall',.5); m.bed(S(169),E1(169),static,.045,.05,.3); m.add(E1(169)-.1,thunk(70),.12); m.add(S(170,.5),keyclick(.2),.08,.2,'out',.4); m.add(S(170,1.2),bell(1500,.6),.02,.2); dbl(S(171,.4),6,.24,.92); m.add(S(173,.7),breath(1.7),.22,-.7,'room',.2); m.add(S(173,3.1),breath(1.3),.24,-.8,'room',.2); m.add(S(174,.4),cloth(.5),.08); m.add(S(174,1.6),keyclick(.3),.10)
shut(S(175,.95),.34); write(S(175,2.0),"HIM SEE YOU.",.10); dbl(S(175,2.6),2,.32,.9)
for k in range(4): m.add(w(176,1,.8)+.05*k+.55*k,thunk(66-4*k),.36,.5-.35*k,'hall',.45)
m.add(S(177,.02),breath(.3),.06,-.7); m.add(S(177,3.4),breath(.5,False),.11); m.add(S(178,-.1),whoosh(.5),.18); m.add(S(178,.3),cloth(.5),.12); [m.add(S(178,.7+.55*k),breath(.4,k%2==0),.08) for k in range(5)]; m.add(w(179,6,2.5),nm(paper(2.)*slow(2.,30,.2,3)),.10); [m.add(S(180,.4+.5*k),nm(bp(wn(.12),1200,5000)*np.exp(-T(.12)*40)),.06) for k in range(3)]
m.add(S(182,.9),shopbell(),.04,.4,'hall',.8); m.add(S(183,.2),shutter(),.16,0,'hall',.6); m.bed(S(184),S(186),lambda x:rumble(x),.035,.6,.6); write(S(185,.6),'THE CAMERA CHOOSES'); write(S(185,1.9),'ITS NEXT OWNER.'); [m.add(w(186,5,1.4)-.05+.17*k,coin(),.09,.1,'hall',.6) for k in range(4)]; m.bed(S(187),S(192),tealhum,.030,.5,.1); m.add(S(188,2.4),paper(.5),.08); m.add(w(189,5,2.6),glassring(2.2,622),.05,0,'hall',.6); m.add(S(190,1.2),glassring(2.6,1245),.08,0,'hall',.6)
write(w(191,4,1.9)-.5,'NOW FIND AARAV.'); dbl(S(191,3.2),2,.24,.95); m.add(S(192,.2),powerdown(1.5),.16,0,'hall',.3); m.add(S(193,.9),tick(1250),.20,.1,'hall',.5); m.add(S(193,1.9),tick(1450),.14,.1,'hall',.5); m.add(S(193,.1),wind(2.,107,200,800),.10); m.add(S(194,.3),creak(.35),.05); m.add(S(194,.6),cloth(.6),.12); m.add(S(194,1.5),breath(1.2),.09); m.bed(S(195),S(200),traffic,.032,.8,1.)
# ============ SCENE 8 Aarav (197-216)
m.bed(S(197),S(205),lambda x:traffic(x,14),.030,.6,.8); m.add(S(196,2.6),horn(277,.6),.012,.4,'hall',.8); m.bed(S(198),S(200),lambda x:wind(x,111),.035,.3,.3); steps(S(200,.0),11,.333,.20,(-.1,.1),'hall',.3); [m.add(S(200,.1+.66*k),breath(.5,k%2==0),.10) for k in range(5)]; m.add(S(200,3.7),boom(2.),.12,0,'hall',.4); m.add(S(201,.3),cloth(.4),.04)
m.add(S(201,2.4),nm(glassbreak()[::-1]),.09,.1,'hall',.5); r_=np.random.default_rng(6); [m.add(S(201,float(o)),shardjoin(),.07,R(-.3,.3),'hall',.4) for o in np.linspace(3.8,5.0,12)]; m.add(S(201,5.15),glassring(2.2,1660),.09,0,'hall',.6); m.add(S(202,1.3),nm(bp(wn(.8),2600,6000)*np.sin(np.pi*T(.8)/.8)),.03); m.add(w(203,5,1.9),glassring(2.6,1245),.09,0,'hall',.6); m.add(S(203,.4),cloth(.5),.04)
for k in range(16): o=1.2+.18*k; m.add(S(204,o),knock(230+20*(k%3)),.03+.010*k,.1,'room',.25)
m.add(S(205,.15),boom(2.6),.12,0,'hall',.4); m.bed(S(205,.4),S(213),lambda x:nm(lp(drone(x,36.7),220)),.045,1.,.8); m.add(S(207,.5),breath(1.4),.05); m.add(S(210,1.),glassring(1.6,1865),.02); m.add(w(211,5,2.4)-.2,glassring(2.2,932),.05,0,'hall',.6); m.bed(S(213),S(217),lambda x:traffic(x,15),.022,.5,.6); m.add(S(213,1.2),keyclick(.0),.05); dbl(S(215,.2),2,.22,.85); m.bed(S(213),S(216),tealhum,.022,.3,.8)
# ============ SCENE 9 (217-251)
m.bed(S(217),S(219,1.6),fan,.030,.6,1.2); m.bed(S(219,1.6),S(225),fan,.012,.6,.6); m.add(S(217,1.7),dog(),.022,.6,'hall',.8); m.add(S(217,5.),dog(),.016,.6,'hall',.8); clockbed(S(217),S(221),.024); [m.add(S(218,.15+(D(218)-1.1)*k/12),paper(.16),.10,R(-.4,.4)) for k in range(12)]; m.add(S(219,1.7),cloth(.3),.05); m.add(S(220,.4),nm(bp(wn(1.1),1500,4800)*np.sin(np.pi*T(1.1)/1.1)),.05); m.add(w(221,14,6.9),boom(2.6),.18,0,'hall',.5); m.add(w(222,5,4.),boom(2.4),.12,0,'hall',.5); dbl(S(223,.1),2,.32,.85); m.add(S(223,1.),cloth(.4),.06); m.add(S(224,.1),wind(2.2,121,200,900),.13); m.add(S(224,.4),flap(1.2),.08,.2)
crick(w(225,1,.7),.7,.07,.3); m.add(w(226,3,1.2)+.55,keyclick(1.),.36,-.2,'room',.35); crick(w(226,3,1.2)-.1,.6,.08,-.2); m.add(w(227,1,1.4)+.4,keyclick(1.8),.46,-.2,'hall',.5); m.add(w(227,1,1.4)+.5,boom(3.),.26,0,'hall',.4); crick(w(227,1,1.4)-.1,.55,.10,-.2); m.bed(S(227,1.),S(236),tealhum,.032,.6,.5); m.add(S(228,.05),powerup(1.5),.10); m.add(S(228,.2),scrape(),.14,.4,'room',.2); m.add(w(228,6,2.7)-.2,paper(1.3),.17)
m.bed(S(229),S(231),lambda x:rumble(x),.030,.6,.6); m.add(w(229,6,5.6),boom(2.6),.14,0,'hall',.6); m.add(S(230,1.6),wind(3.5,131,120,420),.09); write(w(231,3,2.2)-.6,'THE FIRST TWO HAVE'); write(w(231,6,3.3)-.3,'FOUND EACH OTHER.'); write(S(232,.35),'THE LAST ONE IS'); write(S(232,1.45),'ALREADY AWAKE.'); dbl(S(232,2.),2,.30,.95); m.add(S(233,1.6),paper(1.),.15); m.add(S(234,.1),rumble(6.5),.07); m.add(S(234,.3),boom(3.),.16,0,'hall',.7); m.add(w(234,5,4.1)+.5,glassring(3.,466),.05,0,'hall',.7)
m.add(S(235,.3),nm(scratch(15)),.24); m.add(S(235,1.35),thunk(56),.30,0,'hall',.4); m.add(S(236,.3),paper(.7),.12); m.add(S(236,.92),knock(300),.08); m.add(w(237,5,2.3),glassring(2.,622),.05,-.2,'hall',.6); m.add(w(237,5,2.3)+1.1,glassring(2.,784),.05,.2,'hall',.6); m.add(w(237,9,4.6)-.1,paper(.5),.15); m.add(S(238,.02),shutter(),.16); m.add(S(238,.76),shutter(),.16); m.add(S(239,.3),cloth(.6),.05); m.add(S(239,2.2),breath(1.2),.12); m.add(S(240,1.5),shopbell(),.025,-.3,'hall',.8)
m.bed(S(241),S(241,2.4),hum,.020,.1,.1,.3); m.add(w(241,6,2.4)+.7,thunk(64),.40,-.3,'room',.35); m.add(w(241,6,2.4)+1.0,powerdown(1.4),.10); m.bed(w(241,6,2.4)+1.,S(253)-7.5,lambda x:crickets(x),.006,1.,1.); m.add(S(242,.2),paper(.7),.12); m.add(S(242,1.1),paper(1.3),.12); m.bed(S(242),S(244),tealhum,.030,.5,1.); m.add(w(242,14,5.8),cloth(.7),.13); m.add(w(242,14,5.8)+.6,breath(.9,False),.09); m.add(S(242,8.),cloth(.6),.09); shut(E1(242)-.75,.55); m.add(S(243,.1),paper(.9),.14); m.add(S(243,2.4),paper(.4),.08); m.add(S(243,4.2),breath(1.1),.08)
[m.add(S(245,.15+.62*k),breath(.55,k%2==0),.14) for k in range(4)]; m.add(S(245,1.2),flap(1.6),.06,-.5); m.add(S(246,.5),breath(.6,False),.08); m.add(S(246,1.4),cloth(1.2),.08); m.bed(S(248),S(251),lambda x:wind(x,141,150,700),.13,.4,.15); m.add(S(248,.6),creak(1.),.06,-.3,'room',.5); m.add(S(249,.1),flap(1.8),.17,.2); m.add(S(250,.3),boom(3.2),.55,0,'hall',.35); m.add(S(250,.3),drone(1.6,36.7)*np.exp(-T(1.6)*1.5),.20); m.add(S(251,1.3),powerdown(1.2),.035); m.add(S(251,2.3),tick(1200),.05,0,'hall',.6)
# ============ SCENE 10 deewar (253-259)
m.bed(S(253),S(258),lambda x:nm(lp(drone(x,36.7),200)),.045,1.5,.8); m.bed(S(253),E1(258),lambda x:wind(x,151,120,420),.050,1.5,.4); 
for o in(.8,3.1,5.9,8.6,11.5,14.2): m.add(S(253,o),drop(R(900,1300)),.10,R(-.6,.6),'hall',.8)
m.add(w(253,11,6.1),powerup(1.6),.06,0,'hall',.5); m.add(w(255,4,1.6)-.6,rumble(2.6),.14); m.add(w(255,4,1.6),glassring(2.4,466),.06,0,'hall',.7); m.add(S(256,.4),cloth(1.4),.07,.2,'hall',.4); m.add(w(257,8,3.6)+.5,rumble(3.5),.16); m.add(w(257,8,3.6)+.5,nm(bp(wn(1.2),700,3200)*np.sin(np.pi*T(1.2)/1.2)),.05,0,'hall',.4); m.add(w(257,8,3.6)+.6,boom(3.),.16,0,'hall',.6); m.bed(S(258),E1(258),lambda x:rumble(x,38),.13,1.,.25); m.add(E1(258)-.1,boom(3.6),.55,0,'hall',.35)
m.save('fsfx.wav'); print('sfx',round(np.abs(m.y).max(),2))
