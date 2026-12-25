"""Sound beds for the film, made entirely in code. python3 sound.py 4 out.wav"""
import sys,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;r=np.random.default_rng(21)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
nrm=lambda x:x/(np.abs(x).max()+1e-9)
def pan(x,p):return np.stack([x*np.cos(p*np.pi/2),x*np.sin(p*np.pi/2)])
class Bed:
    def __init__(b,d):b.n=int(SR*d);b.t=np.arange(b.n)/SR;b.dry=np.zeros((2,b.n));b.wet=np.zeros((2,b.n))
    def add(b,x,t0=0,p=.5,g=1.,wet=.4):
        x=pan(x,p) if x.ndim==1 else x;i=int(t0*SR);j=max(0,-i);m=min(b.n-max(i,0),x.shape[1]-j)
        if m>0:b.dry[:,max(i,0):max(i,0)+m]+=x[:,j:j+m]*g;b.wet[:,max(i,0):max(i,0)+m]+=x[:,j:j+m]*g*wet
    def mix(b,peak=.72):
        n=int(SR*2.2);ir=r.standard_normal((2,n))*np.exp(-np.arange(n)/SR*3);ir=np.stack([bp(i,180,4500) for i in ir]);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
        return b.dry+np.stack([fftconvolve(b.wet[c],ir[c])[:b.n] for c in(0,1)])
def tm(d):return np.arange(int(SR*d))/SR
def tick(f=2300):x=tm(.09);return (np.sin(2*np.pi*f*x)*np.exp(-x*90)+.6*np.sin(2*np.pi*f*.37*x)*np.exp(-x*55)+.25*r.standard_normal(len(x))*np.exp(-x*260))
def beat():
    x=tm(.7);one=lambda u,a:a*np.sin(2*np.pi*(46*u+2.2*(1-np.exp(-u*28))))*np.exp(-u*13)*(u>=0);return one(x,1)+one(np.clip(x-.24,0,None),.7)*(x>.24)
def boom():x=tm(2.2);return np.sin(2*np.pi*(34*x+5*(1-np.exp(-x*9))))*np.exp(-x*2.4)+.18*nrm(bp(r.standard_normal(len(x)),60,900))*np.exp(-x*7)
def glass(n=9,d=1.4):
    x=tm(d);o=np.zeros_like(x)
    for _ in range(n):
        f=r.uniform(2100,6800);t0=r.random()**2*.45;u=np.clip(x-t0,0,None);o+=(x>=t0)*np.sin(2*np.pi*f*u)*np.exp(-u*r.uniform(7,20))*r.uniform(.3,1)
    return nrm(o+.5*bp(r.standard_normal(len(x)),2500,9000)*np.exp(-x*22))
def whoosh(d=.7,up=.7,lo=250,hi=3200):x=tm(d);e=np.where(x<d*up,(x/(d*up))**2.2,np.exp(-(x-d*up)*14));return nrm(bp(r.standard_normal(len(x)),lo,hi))*e
def drone(t,fs,g=1.):return g*sum(np.sin(2*np.pi*f*(1+c)*t+f+c*999)/(1+.5*i) for i,f in enumerate(fs) for c in(-.002,0,.0023))/3
def hum(t,f=587.3):return sum(np.sin(2*np.pi*f*h*t*(1+.0007*i)+i)*(1+.4*np.sin(2*np.pi*(3+i)*t))/(1+i) for i,h in enumerate((1,1.5,2,3,4)))*.3
def whisper(d,f1,f2):
    """breathy vowel with no words in it"""
    n=r.standard_normal(int(SR*d));x=np.linspace(0,1,len(n));return (nrm(bp(n,f1*.86,f1*1.16))+.6*nrm(bp(n,f2*.93,f2*1.08)))*np.sin(np.pi*x)**.8
VOW={'aa':(760,1250),'ee':(320,2350),'oh':(520,900),'oo':(340,800)}
def scene4():
    from scene04 import SYL,DUR,FREEZE,REW,SNAP
    f=Bed(DUR);t=f.t;a=1-ss(FREEZE-.01,FREEZE+.02,t)  # everything that belongs to normal time
    f.add(drone(t,(36.7,73.4,110,116.5))*ss(0,1.5,t)*(.5+.5*ss(2,FREEZE,t)),g=.20)
    f.add(nrm(bp(r.standard_normal(f.n),120,420))*(.6+.4*np.sin(t*1.3)),g=.07)
    q=1.0
    while q<FREEZE-.2:f.add(beat(),q,g=.42+.3*ss(2,FREEZE,q),wet=.12);q+=1.05-.42*ss(2,FREEZE,q)
    for u,m,o,d in SYL:
        d=min(d,.6)
        for dl,p,g in((0,.5,1),(.13,.16,.55),(.21,.84,.55)):f.add(whisper(d+.12,*VOW[m]),u+dl,p,.17*o*g*(.5+.5*ss(3,7,u)),.8)
    f.add(whoosh(.5),.62,g=.07)
    fwd=f.mix()*a
    # the rewind is the real sound of the seconds before, played backwards at double speed
    i0,i1=int((FREEZE-2*(SNAP-REW))*SR),int(FREEZE*SR);back=fwd[:,i0:i1][:,::-1][:,::2]
    o=Bed(DUR);w=SNAP-REW;env=ss(REW,REW+.15,t)*(1-ss(SNAP-.02,SNAP,t))
    b=np.zeros((2,o.n));k=int(REW*SR);b[:,k:k+back.shape[1]]=back[:,:o.n-k];out=fwd+b*env*1.15
    u=np.clip(t-REW,0,w)/w;o.add(nrm(bp(r.standard_normal(o.n),300,2600))*u**2*env,g=.16)
    o.add(np.sin(2*np.pi*np.cumsum(90+520*u**2)/SR)*env*u,g=.07)
    q=REW+.05
    while q<SNAP-.05:o.add(tick(2300)[::-1],q,.3+.4*r.random(),.20,.3);q+=.17-.09*(q-REW)/w
    o.add(np.sin(2*np.pi*3140*t)*ss(FREEZE,FREEZE+.05,t)*(1-ss(REW,REW+.3,t)),g=.022,wet=.2);o.add(boom(),FREEZE,g=.30)
    o.add(boom(),SNAP,g=.62);o.add(glass(),SNAP,g=.10);o.add(hum(t)*(.10*ss(5,FREEZE,t)+.5*ss(FREEZE,REW,t)*(1-ss(SNAP,SNAP+1.7,t))),g=.10)
    o.add(beat(),SNAP+.9,g=.55,wet=.15);return out+o.mix()
def scene3():
    from scene03 import ECHO,DUR,T1,T2
    b=Bed(DUR);t=b.t
    b.add(drone(t,(36.7,55,77.8,110))*ss(0,2.5,t)*(.45+.55*ss(3,12,t)),g=.17)          # no wind here: the world has stopped
    b.add(np.sin(2*np.pi*3140*t)*(.5+.5*np.sin(t*.9))*(1-ss(12,13,t)),g=.012,wet=.3)
    for u,v,p in((.55,'oh',.12),(.80,'aa',.10)):b.add(whisper(.34,*VOW[v]),u,p,.16,.9)     # the voice behind him
    b.add(beat(),.95,g=.55,wet=.12)
    for T in(T1,T2):b.add(whoosh(.62,.6),T-.22,g=.42,wet=.25);b.add(nrm(bp(r.standard_normal(int(SR*.16)),700,3800))*np.exp(-tm(.16)*30),T+.36,g=.15,wet=.2)
    for i,(n,x,y,size,d,u,l) in enumerate(ECHO):
        g=.10+.16*size/560;p=np.clip(x/1920,.06,.94);b.add(whoosh(.5,.9,900,7000),u-.42,p,g*.35);b.add(glass(8+i),u,p,g,.7);b.add(boom(),u,g=g*.8,wet=.2)
        b.add(whisper(.9,*VOW[('oh','aa','oo','ee')[i%4]]),u+.25,p,.10,1.)
        for q in np.arange(u+1.4,DUR-.8,2.7+.4*i):b.add(whisper(.5,*VOW[('aa','oo','ee','oh')[i%4]]),q,p,.055,1.)
    q=2.4
    while q<DUR-.3:b.add(beat(),q,g=.32+.32*ss(9,13,q),wet=.12);q+=1.15-.5*ss(9,13.5,q)
    b.add(hum(t)*ss(12.,13.8,t),g=.11);u=np.clip(t-12.7,0,None)/1.3;b.add(nrm(bp(r.standard_normal(b.n),1500,8000))*u**2*np.abs(np.sin(t*55)),g=.10)
    return b.mix()
def clock():
    x=tm(.5);return nrm(np.sin(2*np.pi*(150*x))*np.exp(-x*26)+.55*np.sin(2*np.pi*880*x)*np.exp(-x*60)+.35*np.sin(2*np.pi*2100*x)*np.exp(-x*95)+.25*r.standard_normal(len(x))*np.exp(-x*210))
def chime(f=293.66):
    x=tm(3.6);return nrm(sum(a*np.sin(2*np.pi*f*h*x+h)*np.exp(-x*d) for h,a,d in((.5,.5,.9),(1,1,1.1),(1.19,.55,1.5),(1.5,.4,1.8),(2,.7,2.2),(2.74,.4,3.2),(3.76,.25,5),(5.4,.15,8)))*(1-np.exp(-x*900)))
def wind(t,g=1.):return g*(nrm(bp(r.standard_normal(len(t)),110,420))*(.6+.3*np.sin(t*1.45)+.1*np.sin(t*3.9))+.4*nrm(bp(r.standard_normal(len(t)),500,1300))*(.6+.4*np.sin(t*1.45-.5))**2)
def cloth(d=.28):x=tm(d);return nrm(bp(r.standard_normal(len(x)),900,5200))*np.sin(np.pi*np.clip(x/d,0,1))**1.5*(.6+.4*np.sin(x*160))
def scene1():
    from scene01 import DUR,OUT,TOUCH,STOP,TICKS
    b=Bed(DUR);t=b.t;b.add(wind(t),g=.085);b.add(drone(t,(36.7,73.4,110))*(1-ss(STOP-.01,STOP+.03,t)),g=.15)
    for i,q in enumerate(TICKS):b.add(clock(),q,.42+.16*(i%2),.62,.35);b.add(hum(tm(.45))*np.exp(-tm(.45)*7),q,.6,.12,.5)
    b.add(whoosh(.75,.6),OUT-.1,g=.22);b.add(boom(),OUT+.35,g=.28);b.add(whoosh(.45,.85,500,4200),TOUCH-.42,.62,.14);b.add(cloth(.2),TOUCH-.3,.6,.10);b.add(beat(),TOUCH,g=.75,wet=.15)
    b.add(hum(t)*ss(TOUCH,TOUCH+.3,t)*(1-ss(STOP-.01,STOP+.02,t)),g=.10);return b.mix()
def scene2():
    from scene02 import DUR,STILL,VOICE
    b=Bed(DUR);t=b.t;live=1-ss(STILL-.25,STILL+.1,t);b.add(wind(t)*live,g=.13)
    for q in(.3,1.2,1.9,2.5):b.add(cloth(.5),q,r.random(),.035)
    for q,g in((.5,.13),(1.,.09),(2.15,.11),(4.7,.07),(5.85,.06),(VOICE+.4,.13)):b.add(cloth(),q,.5,g,.15)
    x=tm(.7);b.add(np.sin(2*np.pi*np.cumsum(220*np.exp(-x*5)+20)/SR)*np.exp(-x*3),STILL-.25,g=.32)      # the world runs down
    b.add(np.sin(2*np.pi*3140*t)*ss(STILL,STILL+.3,t)*(.6+.4*np.sin(t*.9)),g=.011,wet=.2);b.add(drone(t,(36.7,38.9,77.8))*ss(5,DUR,t),g=.17)
    q=3.9
    while q<DUR-.4:b.add(beat(),q,g=.30+.35*ss(VOICE,VOICE+1,q),wet=.12);q+=1.25-.45*ss(VOICE,VOICE+1,q)
    for u,v,p in((VOICE-.55,'aa',.08),(VOICE-.2,'oo',.14)):b.add(whisper(.4,*VOW[v]),u,p,.16,1.)
    b.add(whoosh(.5,.75),VOICE+.1,g=.20);b.add(boom(),VOICE+.5,g=.38);return b.mix()
def scene5():
    from scene05 import DUR,FIST,HERO,CLOSE,COUNT
    b=Bed(DUR);t=b.t;b.add(wind(t)*(.15+.85*ss(1.2,3,t)),g=.15);b.add(drone(t,(36.7,73.4,110,146.8))*ss(0,2,t),g=.20);b.add(drone(t,(146.8,220,293.7))*ss(HERO,DUR,t),g=.10)
    b.add(beat(),.35,g=.5,wet=.12);b.add(whoosh(.6,.8),.75,g=.16);b.add(boom(),1.3,g=.42);b.add(hum(t)*ss(1.,2.4,t)*(1-.4*ss(FIST,FIST+.1,t)),g=.085);b.add(beat(),2.4,g=.55,wet=.12)
    b.add(cloth(.35),CLOSE-.25,.4,.16,.1);b.add(boom(),CLOSE,g=.72);b.add(nrm(bp(r.standard_normal(int(SR*.12)),200,1600))*np.exp(-tm(.12)*40),CLOSE,g=.30,wet=.15)
    b.add(whoosh(.4,.7),HERO-.2,g=.20)
    for q in COUNT:b.add(clock(),q,.5,.72,.5);b.add(boom(),q,g=.30,wet=.2)
    b.add(whoosh(.75,.72,300,5000),DUR-.55,g=.50,wet=.2);return b.mix()
def scene6():
    from scene06 import DUR,LAND,BACK,when
    b=Bed(DUR);t=b.t;b.add(whoosh(.5,.15),-.1,g=.32);b.add(chime(),LAND,g=.46,wet=.6);b.add(chime(440),LAND+.02,g=.12,wet=.6);b.add(beat(),1.15,g=.5,wet=.12)
    one=scene1();q=np.array([when(x) for x in t[::480]]);q=np.interp(t,t[::480],q);src=np.stack([np.interp(q*SR,np.arange(one.shape[1]),c) for c in one])  # scene 1's own sound, backwards
    b.add(src*ss(BACK-.05,BACK+.1,t),g=.9,wet=0.)
    for u in np.arange(BACK+.1,DUR-.4,.14):b.add(tick()[::-1],u,.3+.4*r.random(),.10,.3)
    return b.mix()
def save(x,path):
    x=np.tanh(x*1.15);x*=.75/np.abs(x).max();n=int(SR*.02);x[:,:n]*=np.linspace(0,1,n);x[:,-n:]*=np.linspace(1,0,n)
    wavfile.write(path,SR,(x.T*32767).astype(np.int16));print('loudness by second (dB):',[round(20*np.log10(np.sqrt((x[:,i:i+SR]**2).mean())+1e-9),1) for i in range(0,x.shape[1]-SR//2,SR)])
if __name__=='__main__':save(globals()['scene'+sys.argv[1]](),sys.argv[2])
