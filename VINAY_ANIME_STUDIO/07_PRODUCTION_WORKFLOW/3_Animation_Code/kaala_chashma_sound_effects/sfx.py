import numpy as np,wave,json,re
from common import HERE, duration
import os; os.chdir(HERE)
d=json.load(open('timeline.json',encoding='utf-8')); SHOTS=d['shots']; LINES=d['lines']; CAPS=d['caps']
DUR=duration(); SR=44100; out=np.zeros(int(DUR*SR)+SR); rng=np.random.default_rng(1)
def tt(x): return np.arange(int(x*SR))/SR
def lp(n,k): return np.convolve(n,np.ones(k)/k,'same')
def add(t,x,g):
    i=int(max(0,t)*SR); n=min(len(x),len(out)-i)
    if n>0: out[i:i+n]+=g*x[:n]/(np.abs(x).max()+1e-9)
def ting(x=.9):
    t=tt(x); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in [(2350,1,5),(3720,.7,7),(5610,.4,10),(1180,.25,6)])
def whoosh(x=.4,k=18):
    t=tt(x); return lp(rng.standard_normal(len(t)),k)*np.sin(np.pi*t/x)**2
def thud(x=.7):
    t=tt(x); return np.sin(2*np.pi*(95*t-45*t*t))*np.exp(-t*7)
def shimmer(x=1.3):
    t=tt(x); y=np.zeros(len(t))
    for j in range(26):
        s=j*(x*.75/26); f=1800+j*140+rng.uniform(-80,80); m=t>=s; u=t[m]-s; y[m]+=np.sin(2*np.pi*f*u)*np.exp(-u*9)
    return y
def swell(x):
    t=tt(x); return (np.sin(2*np.pi*82*t)+.6*np.sin(2*np.pi*123.5*t)+.35*np.sin(2*np.pi*165*t))*(t/x)**2*np.minimum(1,(x-t)/.25)
def pop(x=.16):
    t=tt(x); return np.sin(2*np.pi*(500*t+2600*t*t))*np.exp(-t*22)
def glitch(x=.28):
    t=tt(x); y=np.sign(np.sin(2*np.pi*180*t*(1+3*(np.floor(t*40)%4))))*.5+rng.standard_normal(len(t))*.5
    return y*(np.floor(t*32)%3!=1)*(1-t/x)
def buzz(x=.55):
    t=tt(x); return np.sin(2*np.pi*165*t)*(np.sin(2*np.pi*31*t)>0)*((t<.22)|(t>.3))
def chime(x=.8,f=880):
    t=tt(x); y=np.sin(2*np.pi*f*t)*np.exp(-t*6); m=t>.12; u=t[m]-.12; y[m]+=np.sin(2*np.pi*f*1.5*u)*np.exp(-u*6); return y
def rain(x):
    t=tt(x); n=rng.standard_normal(len(t)); y=lp(n,4)-lp(n,60)
    for _ in range(int(x*34)):
        i=rng.integers(0,max(1,len(t)-600)); y[i:i+400]+=rng.uniform(.4,1.4)*rng.standard_normal(400)[:len(y[i:i+400])]*np.exp(-np.arange(len(y[i:i+400]))/70)
    f=np.minimum(1,np.minimum(t/.5,(x-t)/.5)); return y*np.clip(f,0,1)
def heart(x=.7):
    t=tt(x); y=np.zeros(len(t))
    for s,g in ((0,1),(.24,.7)):
        m=t>=s; u=t[m]-s; y[m]+=g*np.sin(2*np.pi*(70*u-60*u*u))*np.exp(-u*16)
    return y

def shots(i): return [s for s in SHOTS if s[2]==i]
def a(i,k=0): return shots(i)[k][0]
def L(i): return LINES[i][0]
def cap(word,after=0):
    return next((c[0] for c in CAPS if c[0]>=after and word in c[2]),None)

# one sound per transition type
for s,(t0,t1,ln,tr) in enumerate(SHOTS):
    if tr=='whip': add(t0-.12,whoosh(.34),.085)
    elif tr=='zoom': add(t0-.08,whoosh(.24,34),.075)
    elif tr=='flash': add(t0,shimmer(.55),.045)
    elif tr=='glitch': add(t0,glitch(),.055)
    elif tr=='black': add(t0,whoosh(.55,70),.05)
def boom(x=1.9):
    t=tt(x); return np.tanh(2.2*np.sin(2*np.pi*(62*t-13*t*t))*np.exp(-t*2.6))+.5*lp(rng.standard_normal(len(t)),120)*6*np.exp(-t*4)
def rise(x):
    t=tt(x); return lp(rng.standard_normal(len(t)),10)*(t/x)**3

def lpf(x,hz):
    from scipy.signal import butter,sosfilt
    return sosfilt(butter(2,hz,'lowpass',fs=SR,output='sos'),x)
def bpf(x,a,b):
    from scipy.signal import butter,sosfilt
    return sosfilt(butter(2,[a,b],'bandpass',fs=SR,output='sos'),x)
def edges(x,a=.4,b=.4):
    n=len(x); t=np.arange(n)/SR; return x*np.clip(np.minimum(t/a,(n/SR-t)/b),0,1)
def fire(x):
    n=int(x*SR); y=1.3*lpf(rng.standard_normal(n),320)*(1+.35*np.sin(2*np.pi*.7*np.arange(n)/SR))
    for _ in range(int(x*16)):
        i=rng.integers(0,max(1,n-900)); m=rng.integers(120,800); y[i:i+m]+=rng.uniform(.3,1.5)*rng.standard_normal(m)[:n-i]*np.exp(-np.arange(m)/rng.uniform(25,160))
    return edges(y,.25,.35)
def wind(x):
    n=int(x*SR); t=np.arange(n)/SR; return edges(bpf(rng.standard_normal(n),250,900)*(.6+.4*np.sin(2*np.pi*.23*t+1)))
def engine(x,f=62):
    t=tt(x); ph=2*np.pi*np.cumsum(f*(1+.25*np.minimum(1,t/x)+.02*np.sin(2*np.pi*5*t)))/SR
    return edges(sum(np.sin(ph*h)/h for h in (1,2,3,4,6))+.35*lpf(rng.standard_normal(len(t)),500),.25,.35)
def step(): 
    t=tt(.12); return (np.sin(2*np.pi*90*t)+.5*lp(rng.standard_normal(len(t)),14))*np.exp(-t*45)
def steps(t0,t1,gap,g):
    t=t0
    while t<t1-.05: add(t,step(),g); t+=gap
def glass(x=1.3):
    t=tt(x); y=rng.standard_normal(len(t))*np.exp(-t*30)*1.2
    for _ in range(34):
        s=rng.uniform(0,.55)**1.6; f=rng.uniform(2200,8200); m=t>=s; u=t[m]-s; y[m]+=rng.uniform(.2,.8)*np.sin(2*np.pi*f*u)*np.exp(-u*rng.uniform(12,30))
    return y
def ring(x=1.5):
    t=tt(x); return (np.sin(2*np.pi*880*t)+np.sin(2*np.pi*1108*t))*(np.sin(2*np.pi*11*t)>0)*(((t%.75)<.5))*np.minimum(1,(x-t)/.05)
def tick(): 
    t=tt(.05); return np.sin(2*np.pi*1900*t)*np.exp(-t*110)
def beep(): 
    t=tt(.13); return np.sin(2*np.pi*980*t)*np.minimum(1,(.13-t)/.02)*np.minimum(1,t/.005)
def door(x=.9):
    t=tt(x); return np.sin(2*np.pi*(180+60*np.sin(2*np.pi*3*t))*t)*bpf(rng.standard_normal(len(t)),200,1500)*np.minimum(1,(x-t)/.3)
def vision(x=1.1):
    t=tt(x); return np.sin(2*np.pi*(240*t+420*t*t))*np.exp(-t*2.2)*(1+.5*np.sin(2*np.pi*22*t))
def n(i): return len(shots(i))
def span(i,k=0,k2=None): s=shots(i); return s[k][0],s[(len(s)-1) if k2 is None else k2][1]
def bed(i,k,j,k2,fn,g):
    t0=a(i,k); t1=span(j,0,k2)[1]; add(t0,fn(t1-t0),g)
# opening: night road, running, wind
bed(0,0,4,None,wind,.05); steps(a(0),span(0,0,1)[1],.29,.13); steps(a(0,2),span(0)[1],.3,.1)
for q in np.arange(a(1),span(2)[1],.75): add(q,heart(.6),.15)
add(a(4,n(4)-1),rise(1.2),.06); add(a(5)+.7,vision(),.12); add(a(5)+.75,shimmer(1.3),.08); add(a(5,1),thud(1.0),.2)
# scene 1
add(a(6)+.05,pop(),.09); add(a(8),swell(2.0),.1); add(a(8,2),shimmer(1.6),.08); add(a(10,2),vision(),.09)
add(a(12)+.75,pop(),.12); add(a(12)+.8,vision(.8),.07)
add(a(14)+.45,vision(),.14); add(a(14,1),glitch(.4),.09); add(a(15),engine(span(15,0,0)[1]-a(15),95),.1); add(a(15,1),boom(1.4),.3); add(a(15,1),glass(.8),.1)
s=shots(17)[1]; add(s[0],engine((s[1]-s[0])*.95,95),.15); add(s[0]+.35,whoosh(.7,12),.12)
for q in np.arange(a(18),span(18)[1]-.3,.8): add(q,heart(.6),.17)
add(a(19)+.45,thud(.9),.24); add(a(19),swell(1.4),.12)
# every time the glasses light up / a vision opens
for i,k in ((40,0),(41,0),(49,1),(73,0)): add(a(i,k)+.1,vision(),.13)
for i,k in ((42,0),(43,0),(50,0),(51,0)): add(a(i,k),glitch(.45),.08)
add(L(37),engine(span(38,0,0)[1]-L(37),52),.045); add(a(38)+.3,pop(),.09)
add(a(41)+.9,shimmer(1.4),.09); add(a(41,2),chime(1.2,784),.07); bed(43,0,43,None,wind,.04); add(a(43,1),swell(2.0),.1)
add(a(45,1)+.05,chime(1.0,784),.08); add(a(45,1)+.55,chime(1.0,466),.09); add(a(46)+.5,thud(.4),.12)
steps(a(47),span(47,0,1)[1],.45,.11); add(a(48)+.3,pop(),.11)
add(a(50),swell(2.2),.17); add(a(50,1),boom(1.6),.22); add(a(51),heart(),.26); add(a(51)+.75,heart(),.26); add(a(51,1),thud(1.2),.3)
add(a(53,1)+.3,whoosh(.5,60),.07); add(a(54),thud(.9),.22); add(a(54,1),vision(1.0),.08)
add(a(55),boom(1.8),.32); add(a(55,1),whoosh(1.4,30),.14); add(a(56)+.6,pop(),.13)
# scene 4
steps(a(57),span(57,0,0)[1],.5,.08); add(a(57,2),door(),.1); bed(57,1,57,None,wind,.05); bed(58,0,58,None,wind,.03)
add(a(59,1),tick(),.1); add(a(59,1)+.45,tick(),.1); add(a(59,1)+.9,tick(),.1)
for q in range(12): add(a(60,1)+q*.07,tick(),.07)
add(a(60,1)+.85,thud(1.0),.28); add(a(61),swell(1.4),.12); add(a(61)+.3,step(),.16); add(a(61)+.8,step(),.18); add(a(62),whoosh(.4),.11)
add(a(63)+.2,vision(1.0),.08); add(a(64,1)+.7,buzz(.5),.12); add(a(64,1)+.82,thud(.8),.22)
steps(a(65),span(65)[1],.23,.06); add(a(65,2)+.25,thud(.9),.25); add(a(65,1),rise(1.4),.06)
add(a(67,2),thud(1.0),.2); steps(a(68),span(68)[1]-.4,.55,.1); add(a(68),shimmer(1.8),.05); add(a(69,1),swell(2.0),.12)
# mirror and the first fire vision
for q in np.arange(a(70),span(72)[1],1.0): add(q,tick(),.035)
add(a(71)+.65,pop(),.1); add(a(72,2)+.5,pop(),.1); add(a(73)+.35,shimmer(1.4),.1); add(a(73,1),rise(span(73)[1]-a(73,1)),.12)
bed(74,0,80,None,fire,.1); add(a(74),boom(1.6),.26); add(a(76,2),glass(1.2),.15); add(a(76,2),thud(.8),.18)
add(a(77),thud(1.0),.25); add(a(78,1),swell(1.8),.14); add(a(78,2)+.35,boom(1.5),.3)
for q in np.arange(a(79),span(79)[1]-.3,.9): add(q,heart(),.2)
add(a(79,3),glitch(.4),.09); add(a(80,3)+.45,thud(1.1),.28)
add(a(81),glitch(.5),.13); add(a(81)+.05,boom(1.2),.2); add(a(81,1)+.2,whoosh(.55),.15); add(a(81,1)+.95,thud(.4),.15)
for q in range(4): add(a(81,2)+.05+q*.35,edges(bpf(rng.standard_normal(int(.3*SR)),500,2200),.1,.15),.05)
for q in range(3): add(a(83,1)+q*.22,pop(),.09)
add(a(83,2)+.3,thud(1.0),.25)
# scene 5
add(a(84)+1.15,thud(.5),.24); add(a(84)+1.2,tick(),.12)
for q in range(3): add(a(84,1)+.15+q*.35,pop(),.09)
add(a(85)+.2,pop(),.11); steps(a(85,1),span(85,0,1)[1],.45,.09); add(a(86,1)+.7,shimmer(1.2),.07)
bed(87,0,94,0,wind,.035); steps(a(87),span(87,0,0)[1],.45,.09); add(a(87,1),swell(1.9),.13); add(a(87,3),thud(.9),.2)
steps(a(88),span(88)[1],.27,.15); add(a(91,1)+.35,whoosh(.35,10),.12); add(a(93,2),swell(1.6),.15); add(a(93,2)+.6,boom(1.4),.28)
add(a(94),buzz(),.12); add(a(94,1),ring(min(1.5,span(94)[1]-a(94,1))),.07); bed(95,0,95,1,fire,.03)
bed(96,0,98,None,lambda x:engine(x,74),.07); add(a(96),whoosh(.9,14),.13); add(a(97,1),glitch(.5),.09)
bed(98,0,98,1,fire,.09); add(a(98),boom(1.3),.2)
# the real fire
bed(99,0,106,None,fire,.11); steps(a(99),span(99,0,0)[1],.27,.12); add(a(99,1)+.25,door(),.16); add(a(99,1)+.5,thud(.9),.22)
add(a(100,1),glitch(.4),.1); add(a(100,2),thud(1.0),.22); add(a(101),swell(1.6),.12)
steps(a(102,1),span(102)[1],.26,.15); add(a(102,1),whoosh(.8,20),.14)
add(a(104),bpf(rng.standard_normal(int(.7*SR)),150,1200)*np.exp(-tt(.7)*4),.16); add(a(104),rise(max(.6,a(104,2)-a(104))),.13); add(a(104,2),boom(2.0),.42); add(a(104,2),glass(1.0),.07)
for q in np.arange(a(105)+.6,span(106)[1]-.8,1.05): add(q,heart(.7),.24)
add(a(106),glass(.6),.08); add(a(106,1)+.65,thud(1.1),.24)
# hospital
for q in np.arange(a(107)+.4,span(108)[1],1.15): add(q,beep(),.035)
add(a(107,1),whoosh(.5,20),.09); add(a(108,2),chime(1.4,660),.08)
steps(a(109),span(109,0,0)[1],.47,.09)
add(a(110)+.3,whoosh(.4,12),.15); add(a(110,1)+.22,glass(1.6),.36); add(a(110,1)+.22,thud(.9),.3)
add(a(111)+.55,vision(1.3),.12); add(a(111,2),rise(max(.5,span(111)[1]-a(111,2))),.09)
bed(112,0,113,None,wind,.03); add(a(112,2),vision(),.09); add(a(113,1)+.45,swell(1.8),.17); add(a(113,1)+.9,vision(1.2),.12)
for q in range(4): add(a(114,1)+q*.15,vision(.5),.05)
for q in range(8): add(a(115)+.2+q*.09,ting(.3),.05)
add(a(115,1)+.4,thud(1.2),.27)
# to the viewer
add(a(116,1)+.5,thud(.8),.18)
for q in range(3): add(a(117,1)+q*.45,thud(.6),.16)
add(a(117,2),boom(1.4),.22); add(a(118)+.05,chime(1.0,880),.09); add(a(118,1),swell(1.4),.14)
for q in np.arange(a(118,2),span(118)[1],.5): add(q,tick(),.09)
add(a(119,1)+.5,shimmer(1.3),.09); add(a(120)+.1,vision(),.09); add(a(120,1)+.1,pop(),.12); add(a(120,1)+.3,pop(),.12); add(a(120,1)+.65,pop(.2),.13)
add(a(121,1)+.05,pop(),.13); add(a(121,1)+.9,tick(),.18); add(a(121,1)+.95,chime(1.1,1040),.13); add(a(122)+.15,boom(1.6),.22); add(a(122)+.3,shimmer(1.8),.09)
out=out[:int(DUR*SR)]
with wave.open('sfx.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
print('sfx peak',round(float(np.abs(out).max()),3))
