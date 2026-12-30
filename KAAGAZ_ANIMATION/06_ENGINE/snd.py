import numpy as np,scipy.io.wavfile as W
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000
R=np.random.default_rng(5)
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2):return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
def hp(x,a,o=2):return sosfilt(butter(o,a,'high',fs=SR,output='sos'),x)
def N(d):return R.standard_normal(int(d*SR))
def T(d):return np.arange(int(d*SR))/SR
def env(d,a,r,p=2):t=T(d);return np.minimum(1,t/a)*np.exp(-t/r)
def gate(d,a,b):t=T(d);return np.clip(t/a,0,1)*np.clip((d-t)/b,0,1)
def n(x):return x/(np.abs(x).max()+1e-9)
def ir(sec,br,seed):
    r=np.random.default_rng(seed);t=np.arange(int(sec*SR))/SR;return np.stack([lp(r.standard_normal(len(t))*np.exp(-t*6.9/sec),br) for _ in range(2)],1)
ROOM=ir(.45,4200,1);ROOM/=np.sqrt((ROOM**2).sum(0))
# --- single sounds
def hiss(d,seed=1):
    r=np.random.default_rng(seed);x=r.standard_normal(int(d*SR));y=bp(x,2600,9000)+.35*bp(x,900,2600);t=T(d);w=1+.10*np.sin(2*np.pi*.7*t+1)+.06*np.sin(2*np.pi*2.3*t);wh=.06*np.sin(2*np.pi*3150*t+2*np.sin(2*np.pi*.9*t));return n(y*w)*.8+wh
def step(run,bare,k):
    f=[92,104,86,99,110][k%5]*(1.0+.06*R.standard_normal());d=.16;t=T(d);th=np.sin(2*np.pi*f*t*(1-.9*t))*np.exp(-t/.030);sl=bp(N(d),500 if bare else 900,2600 if bare else 4200)*np.exp(-t/(.014 if bare else .020));sc=bp(N(d),2500,7000)*np.exp(-((t-.05)/.022)**2)*.12;x=n(th)*.8+n(sl)*(.5 if bare else .42)+sc;return x*(1.0 if run else .62)*(.82+.36*R.random())
def tick(k):
    d=.05;t=T(d);f=2350 if k%2 else 1950;return (np.sin(2*np.pi*f*t)*np.exp(-t/.004)+.6*np.sin(2*np.pi*f*1.83*t)*np.exp(-t/.0025)+.5*bp(N(d),1500,6000)*np.exp(-t/.0015))*.7
def bangle(c=5):
    d=.5;x=np.zeros(int(d*SR));
    for i in range(c):
        a=int(R.random()*.13*SR);t=T(d)[:len(x)-a];f=R.uniform(3100,6200);x[a:]+=(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.51*t))*np.exp(-t/.05)*R.uniform(.3,1)
    return n(x)
def whoosh(d,a=300,b=2600):
    x=N(d);t=T(d);u=t/d;e=np.sin(np.pi*u)**2;y=np.zeros_like(x)
    for k in range(6):
        f=a*(b/a)**(k/5);y+=bp(x,f*.75,f*1.3)*np.exp(-((u-(k+.5)/6)/.22)**2)
    return n(y*e)
def cloth(d,seed=0):
    x=bp(N(d),700,5200);t=T(d);m=np.abs(lp(N(d),9));return n(x*(m/m.max())**1.3*gate(d,.03,.08))
def slap():
    d=.18;t=T(d);return n(bp(N(d),700,3800)*np.exp(-t/.010)+.7*np.sin(2*np.pi*160*t)*np.exp(-t/.03))
def cough(k):
    d=.34;t=T(d);f0=250*np.exp(-t*2.2)*(1+.02*np.sin(2*np.pi*31*t));ph=np.cumsum(f0)/SR*2*np.pi;src=np.sign(np.sin(ph))*.35+N(d)*1.0;y=bp(src,620,1050)+.8*bp(src,1350,2100)+.45*bp(src,2700,3900);e=np.minimum(1,t/.006)*(np.exp(-t/.05)+.35*np.exp(-((t-.15)/.05)**2));return n(y*e)
def sniff(d=.26):
    t=T(d);u=t/d;x=N(d);return n((bp(x,1500,4200)*.8+bp(x,4200,9000)*.5)*np.sin(np.pi*u**1.4)**1.5)
def sizzle(d):
    x=hp(N(d),3000);m=np.abs(lp(N(d),60));c=(R.random(int(d*SR))>.9993)*1.;c=fftconvolve(c,np.exp(-T(.004)/.0008))[:len(x)]*hp(N(d),2000);t=T(d);return n((x*(.4+m/m.max())+3*c)*np.minimum(1,t/.05)*np.exp(-t/(d*.45)))
def boil(d):
    y=np.zeros(int(d*SR))
    for i in range(int(d*26)):
        a=R.random()*d;q=.03+.03*R.random();t=T(q);f=R.uniform(260,620);b=np.sin(2*np.pi*(f*t+f*6*t*t))*np.sin(np.pi*t/q)**2;i0=int(a*SR);b=b[:len(y)-i0];y[i0:i0+len(b)]+=b*R.uniform(.3,1)*(.4+.6*a/d)
    return n(y)
def pizz(f,d=.6):
    # plucked string
    N0=int(SR/f);b=lp(R.standard_normal(N0),3500);b-=b.mean();o=np.zeros(int(d*SR));q=b.copy()
    for i in range(0,len(o),N0):
        k=min(N0,len(o)-i);o[i:i+k]=q[:k];q=.5*(q+np.roll(q,1))*.985
    return n(o)*gate(d,.001,.15)
def drone(d,fs,br=700):
    t=T(d);y=0
    for f in fs:
        for det in(-.4,.3,.9):y=y+np.sin(2*np.pi*(f+det*.4)*t+3*np.sin(2*np.pi*.13*t+det))+.3*np.sin(4*np.pi*(f+det*.4)*t)
    return n(lp(y,br))
def strings(d,fs,trem=0):
    t=T(d);y=0
    for f in fs:
        for det in(-1.2,0,1.4):ph=2*np.pi*(f*(1+det*.0012))*t+.3*np.sin(2*np.pi*5.2*t+det);y=y+sum(np.sin(k*ph)/k**1.3 for k in range(1,9))
    y=lp(y,2400);y*=(1+.55*np.sin(2*np.pi*trem*t)) if trem else 1;return n(y)
def heart():
    d=.5;t=T(d);a=np.sin(2*np.pi*(58-20*t)*t)*np.exp(-t/.07);b=np.roll(a,int(.19*SR))*.7;b[:int(.19*SR)]=0;return n(a+b)
def hit(f=48,d=1.2):
    t=T(d);return n(np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*18))/18*2))*np.exp(-t/.32)+.35*lp(N(d),900)*np.exp(-t/.05)+.12*bp(N(d),2000,6000)*np.exp(-t/.03))
def riser(d):
    t=T(d);u=t/d;f=180*2**(u*1.6);ph=2*np.pi*np.cumsum(f)/SR;return n((np.sin(ph)+.5*np.sin(1.5*ph)+.4*bp(N(d),1200,5000)*u)*u**2.2)
def creak():
    d=.38;t=T(d);p=np.zeros(int(d*SR));x=0
    while x<d-.01:
        p[int(x*SR)]=1;x+=1/(70+60*np.sin(np.pi*x/d)+8*R.random())
    return n(bp(p,380,1600)*np.sin(np.pi*t/d))
def tink(f=1900):
    d=.7;t=T(d);return n(np.sin(2*np.pi*f*t)*np.exp(-t/.12)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t/.05))
class Mix:
    def __init__(s,d):s.d=d;s.v=np.zeros((int(d*SR),2));s.x=np.zeros((int(d*SR),2));s.m=np.zeros((int(d*SR),2))
    def put(s,b,t,x,g=1,pan=0,wet=.0):
        i=int(t*SR);x=np.asarray(x)
        if i<0:x=x[-i:];i=0
        l,r=np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414;y=np.stack([x*l,x*r],1)*g if x.ndim==1 else x*g
        if wet:
            z=np.pad(y,((0,int(.45*SR)),(0,0)));w=np.stack([fftconvolve(z[:,k],ROOM[:,k])[:len(z)] for k in(0,1)],1);y=z*(1-.25*wet)+w*wet*.9
        k=min(len(y),len(b)-i)
        if k>0:b[i:i+k]+=y[:k]
def line(f,a,b):
    sr,x=W.read('/home/claude/ba/v/'+f);x=x.astype(float)/32768;x=x if x.ndim==1 else x.mean(1);x=x[int(a*sr):int(b*sr)];k=int(.008*sr);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);x=hp(x,75);r=np.sqrt((x[np.abs(x)>.02]**2).mean());x=x*(.115/r);return np.tanh(x*1.5)/1.5
