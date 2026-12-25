"""Shuruaat ke sound effect: sab code se bane. -> snd/sfx.wav"""
from awaaz_lib import *
END=75.62;m=Mix(END);A=m.add
def buzz(x,seed=1):t=T(x);q=np.sign(np.sin(pi2*100*t))*.5+np.sin(pi2*200*t)*.4+np.sin(pi2*50*t)*.5;return nm(bp(q,90,3200)*(.35+.65*slow(x,24,.0,seed)**2)+.6*static(x)*slow(x,15,.0,seed+3)**3)
def clunk():t=T(1.4);return nm(1.6*np.tanh(2.2*np.sin(pi2*(54*t+3*np.exp(-t*30)))*np.exp(-t*5))+bp(wn(1.4),500,3600)*np.exp(-t*48)*1.3+.5*np.sin(pi2*410*t)*np.exp(-t*22)+.35*np.sin(pi2*927*t)*np.exp(-t*30))
def servo(x):t=T(x);f=170+22*np.sin(pi2*9*t);q=np.sign(np.sin(pi2*np.cumsum(f)/SR));return nm(bp(q,260,2400)*.8+.5*bp(wn(x),1500,6000)*(np.sin(pi2*27*t)>0))
def shing(x=1.1):t=T(x);return nm(sum(a*np.sin(pi2*f*t+2*np.sin(pi2*3*t))*np.exp(-t*d) for f,a,d in((3120,1,5),(4710,.6,7),(6930,.35,9),(8800,.2,12)))+hp(wn(x),5200)*np.exp(-t*16)*.6)
def slam():t=T(1.6);return nm(np.tanh(3*np.sin(pi2*(70*t-14*t*t))*np.exp(-t*3.2))+.8*bp(wn(1.6),180,1800)*np.exp(-t*20)+.4*hp(wn(1.6),3000)*np.exp(-t*34))
def sigh(x=1.15):t=T(x)/x;e=np.sin(np.pi*t**.75)**1.4;n=wn(x);return nm((bp(n,300,1100)+.7*bp(n,1100,2600)+.25*bp(n,2600,5200))*e*(1+.25*np.sin(pi2*11*T(x))*t))
def ghadi(x):   # ghadi tezi se ulti
    y=np.zeros(int((x+.3)*SR));u=0;k=0
    while u<x:q=tick(1300+500*(k%2))*(.4+.6*u/x);i=int(u*SR);n=min(len(q),len(y)-i);y[i:i+n]+=q[:n];u+=.16*(1-u/x)+.028;k+=1
    return nm(y)
def shor(a,b,g):m.bed(a,b,lambda x:wind(x,3),g,.8,.8)
# station: hawa, jhingur, ghadi
shor(0,57.0,.050);m.bed(1.2,10.2,crickets,.020,1.2,1.2);m.bed(27.3,30.2,crickets,.012,.3,1.)
for k,(a,g) in enumerate(((.30,.11),(.98,.30),(1.98,.08),(2.98,.07),(3.98,.06),(4.98,.05))):A(a,tick(1450 if k%2 else 1650),g,-.15,'hall',.35)
A(.98,thunk(80),.10,0,'hall',.3)
A(2.7,drop(900),.035,.4,'hall',.6);A(7.9,drop(760),.04,-.5,'hall',.6);A(28.9,drop(820),.055,.45,'hall',.65)
m.bed(1.4,10.2,lambda x:hum(x,100),.012,.8,.6);A(4.6,breath(1.1),.035,0,'room',.2)
A(5.50,cloth(.9),.075,.15,'room',.2);A(6.3,cloth(.4),.05,.2);A(6.55,knock(420),.035,.2,'room',.25);A(6.86,whoosh(.28),.05)
A(7.46,shutter(),.42,0,'room',.3);A(7.50,glassring(1.8,1245),.030,0,'hall',.5)
m.bed(7.66,9.1,lambda x:buzz(x,4),.012,.1,.3)
# gardan ke paas saans: baaki sab band
A(11.80,sigh(1.2),.15,.55,'room',.15);A(12.68,sigh(1.1),.15,.60,'room',.15);A(11.2,heart(),.16);A(12.15,heart(),.20);A(13.0,heart(),.20)
# photo nikalna
for a,x,g in((13.79,.20,.10),(13.94,.12,.09),(14.19,.12,.09),(14.39,.13,.13),(14.64,.14,.13),(14.89,.15,.13),(15.14,.17,.13)):A(a,servo(x),g,.05,'room',.2);A(a+x,knock(700),g*.45,.05,'room',.2)
A(15.32,paper(.3),.09,.1,'room',.2);A(15.42,whoosh(.35),.10);A(16.04,shutter(),.40,0,'room',.3);A(16.46,static(.22),.09);A(17.45,whoosh(.25),.06);A(17.6,paper(.45),.07,-.1,'room',.2)
m.bed(17.7,18.9,boil,.018,.3,.4)
A(19.35,heart(),.17);A(20.3,heart(),.22);A(21.05,heart(),.26)
m.bed(20.3,21.4,lambda x:rumble(x,38),.10,.7,.3);A(21.45,boom(2.4),.22);A(23.16,static(.22),.10);A(23.72,shing(.9),.045,.1,'hall',.4)
# safed patti
A(24.33,whoosh(.24),.20,-.3);A(24.48,slam(),.42,0,'hall',.25);A(24.49,shing(1.0),.085,.1,'hall',.4);A(24.98,heart(),.24)
# palatna
A(25.62,whoosh(.42),.30,-.4);A(25.70,cloth(.6),.16,.1);A(26.0,scrape(.28),.14,.1,'out',.3);A(26.03,step(),.18,.1,'out',.3);A(26.2,breath(.7,False),.07)
A(27.14,whoosh(.3),.16,.3)
m.bed(28.75,29.2,lambda x:buzz(x,8),.03,.03,.05)
A(29.9,breath(.9),.06,0,'room',.15);A(30.05,paper(.5),.05,-.1);A(30.7,paper(.4),.045,.1);A(31.4,paper(.4),.04,0);A(31.2,heart(),.14)
def likh(a,b,n,g=.05):A(a,scratch(n)[:int((b-a)*SR)],g,.05,'room',.2)
likh(32.75,33.95,18,.045);likh(34.0,35.3,20,.07);m.bed(32.5,35.4,lambda x:rumble(x,45),.05,.8,.3)
A(35.52,boom(2.6),.42);A(35.54,slam(),.16,0,'hall',.3);A(36.08,static(.2),.11);A(36.40,shing(.8),.05,.1,'hall',.4)
likh(37.0,38.15,18,.055);likh(39.18,40.4,19,.075);A(39.16,boom(2.),.16)
A(41.0,whoosh(.2),.08);A(41.02,boom(2.2),.22);[A(t,heart(),g) for t,g in((41.12,.26),(41.72,.28),(42.3,.20))];A(41.2,breath(.8,False),.07,0,'room',.15)
# pair peeche
A(42.40,scrape(.3),.10,-.1,'room',.25);A(42.84,step(),.42,-.1,'hall',.25);A(42.85,thunk(70),.16,-.1);A(43.38,cloth(.4),.06);A(43.80,step(),.24,-.1,'out',.3)
m.bed(44.3,47.05,lambda x:buzz(x,11),.055,.15,.02);
for a in(44.72,44.95,45.5,46.1,46.55,46.8):A(a,static(.12),.08,R(-.3,.3))
A(47.08,clunk(),.62,0,'hall',.35);A(47.10,powerdown(1.5),.13,0,'hall',.3)
m.bed(47.6,56.2,lambda x:rumble(x,36),.030,1.2,.8);A(48.25,breath(1.0),.06,-.1,'room',.2)
for a,g,p in((49.72,.10,.75),(50.36,.12,.6),(51.0,.14,.45),(51.7,.13,.35)):A(a,step(),g,p,'out',.35)
A(50.0,shing(.6),.012,.5,'hall',.5);A(51.6,cloth(.8),.035,.4,'room',.2);A(52.62,sigh(.55),.10,.5,'room',.1)
m.bed(53.05,55.8,rwhisp,.016,.2,.2,.45);[A(t,heart(),g) for t,g in((52.2,.13),(55.95,.24))]
A(56.34,whoosh(.2),.16,.3);A(56.46,slam(),.26,0,'hall',.3);A(57.17,shing(.9),.06,-.1,'hall',.4)
# tasveerein, ghadi, dukaan
A(57.66,whoosh(.4),.14);A(57.72,glassring(2.6,880),.05,0,'hall',.5)
for k,a in enumerate((58.3,58.95,59.5,60.1,60.65,61.1)):A(a,flap(.4),.045,-.6+.24*k,'room',.2)
A(61.52,ghadi(1.95),.16,0,'room',.3);A(61.6,whoosh(1.7),.05);A(63.5,thunk(64),.20,0,'hall',.3)
m.bed(63.6,67.2,lambda x:wind(x,9,120,520),.07,.4,.6);A(64.0,bell(1900,1.2),.018,.4,'hall',.5) if 'bell' in globals() else 0
A(65.2,whoosh(1.7),.11,0,'hall',.3);A(66.1,rwhisp(.9)*np.sin(np.pi*T(.9)/.9),.03,-.2,'hall',.4)
A(67.3,creak(1.1),.085,.1,'hall',.35);m.bed(67.4,68.7,tealhum,.012,.6,.2)
A(68.66,whoosh(.25),.09);A(69.575,drop(700),.17,0,'room',.2);A(69.58,bell(2100,1.),.05,0,'hall',.35)
m.bed(70.3,73.0,lambda x:rumble(x,50),.03,.6,.4);A(72.95,powerup(1.3),.10,0,'hall',.3);m.bed(73.0,75.36,tealhum,.055,.5,.02);A(73.95,riser(1.4),.12);A(74.02,whoosh(.4),.10);A(75.34,slam(),.40,0,'hall',.4)
y=m.y[:,:int(END*SR)]
# aankhon wali poori chuppi par bhi hawa bani rahe; sannata = sirf hawa
from scipy.io import wavfile;wavfile.write('snd/sfx.wav',SR,(np.clip(y,-1,1).T*32767).astype(np.int16));print('sfx',np.abs(y).max())
