"""Film ki awaazein: sab yahin bani hain (koi bahar ki file nahi)"""
import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; rng=np.random.default_rng(5); pi2=2*np.pi
T=lambda x:np.arange(int(x*SR))/SR
wn=lambda x:rng.standard_normal(int(x*SR))
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'bandpass',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'lowpass',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'highpass',fs=SR,output='sos'),x)
def ed(x,a=.4,b=.4): t=np.arange(len(x))/SR; return x*np.clip(np.minimum(t/a,(len(x)/SR-t)/b),0,1)
def nm(x): return x/(np.abs(x).max()+1e-9)
def slow(x,rate,lo=0.,seed=0): r=np.random.default_rng(seed); n=int(x*rate)+4; return lo+(1-lo)*np.interp(T(x)*rate,np.arange(n),r.random(n))
def _ir(sec,br,seed):
    r=np.random.default_rng(seed); t=T(sec); y=np.stack([r.standard_normal(len(t))*np.exp(-t*6.9/sec) for _ in range(2)]); return np.stack([lp(q,br) for q in y])/np.sqrt(SR*sec)*2.2
IR=dict(hall=_ir(2.4,3800,1),room=_ir(.7,5200,2),out=_ir(1.3,2600,3))
def rev(x,kind='hall',wet=.3):
    x=np.stack([x,x]) if x.ndim==1 else x; h=IR[kind]; w=np.stack([fftconvolve(x[i],h[i]) for i in(0,1)]); d=np.zeros_like(w); d[:,:x.shape[1]]=x; return d*(1-wet*.5)+w*wet*3
# --- mahaul
def crickets(x):
    t=T(x); y=np.zeros((2,len(t)))
    for i,(f,rt,ph) in enumerate(((4150,17,0),(4620,21,1.1),(3780,14,2.3),(5210,24,.6))):
        g=np.clip(np.sin(pi2*rt*t+ph),0,1)**2*(np.sin(pi2*(.55+.13*i)*t+ph*2)>-.2)*slow(x,.8,.3,i); g=lp(g,60); s=np.sin(pi2*f*t+2*np.sin(pi2*3*t))*g; p=(.2+.6*i/3); y[0]+=s*(1-p); y[1]+=s*p
    return nm(y)
def wind(x,seed=0,lo=160,hi=700):
    r=np.random.default_rng(seed); n=np.stack([bp(r.standard_normal(int(x*SR)),lo,hi) for _ in(0,1)]); m=slow(x,.45,.25,seed)**1.5; w=bp(r.standard_normal(int(x*SR)),480,560,1)*slow(x,.6,0,seed+1)**3*1.6; return nm((n*.8+w)*m)
def hum(x,f=100): t=T(x); return nm(sum(np.sin(pi2*f*k*t+k)/k**1.2 for k in(1,2,3,4,6,8))*(1+.12*np.sin(pi2*.7*t))+.25*bp(wn(x),1800,5200)*slow(x,9,.0,3)**4)
def drone(x,f=55):
    t=T(x); return nm(np.stack([sum(np.sin(pi2*f*k*(1+d*.0016)*t+k*d)/k**1.35*(1+.3*np.sin(pi2*(.07+.03*k)*t+k)) for k in(1,2,3,4,5)) for d in(-1,1)]))
# --- ek-ek awaaz
def cloth(x=.5): return nm(bp(wn(x),900,5200)*np.sin(np.pi*T(x)/x)**1.5*slow(x,26,.15,int(rng.integers(99))))
def breath(x=1.5,out=True): t=T(x)/x; e=(t**.5*(1-t)**1.8 if out else t**1.6*(1-t)**.7); return nm((bp(wn(x),420,2600)+.55*bp(wn(x),900,1500))*e*slow(x,14,.6,7))
def shutter():
    y=np.zeros(int(.9*SR)); t=T(.9)
    for s,g,f in((0,1.,1850),(.055,.75,1430),(.012,.5,3200)):
        i=int(s*SR); u=t[:len(t)-i]; y[i:]+=g*(np.sin(pi2*f*u)*np.exp(-u*95)+.7*np.sin(pi2*f*2.37*u)*np.exp(-u*130)+1.1*wn(.9)[:len(u)]*np.exp(-u*230)+1.4*np.sin(pi2*150*u)*np.exp(-u*55))
    return nm(y+.10*np.sin(pi2*2710*t)*np.exp(-t*9)+.06*np.sin(pi2*4170*t)*np.exp(-t*12))
def glassring(x=2.4,f=1245): t=T(x); return nm(sum(a*np.sin(pi2*f*k*t+.4*np.sin(pi2*4.5*t))*np.exp(-t*d) for k,a,d in((1,1,1.6),(2.76,.45,2.6),(5.4,.2,4.),(.5,.5,1.2)))*np.minimum(1,t/.03))
def paper(x=.35): return nm(bp(wn(x),1500,8500)*np.sin(np.pi*T(x)/x)**.8*slow(x,60,.1,int(rng.integers(99)))**1.3)
def tick(f=2100): t=T(.09); return nm(np.sin(pi2*f*t)*np.exp(-t*85)+.8*wn(.09)*np.exp(-t*260)+.5*np.sin(pi2*f*.41*t)*np.exp(-t*60))
def whoosh(x=.5): t=T(x)/x; n=wn(x); y=np.zeros(len(n)); 
def whoosh(x=.5):
    t=T(x)/x; n=wn(x); a=bp(n,250,900); b=bp(n,900,3800); return nm((a*(1-t)+b*t*1.2)*np.sin(np.pi*t)**2.2)
def scrape(x=.28): return nm(bp(wn(x),700,4200)*np.exp(-T(x)*9)*slow(x,70,.1,4)+.6*np.sin(pi2*85*T(x))*np.exp(-T(x)*28))
def step(): t=T(.22); return nm(np.sin(pi2*(95-60*t)*t)*np.exp(-t*32)+.5*bp(wn(.22),500,3500)*np.exp(-t*55))
def heart():
    t=T(.8); y=np.zeros(len(t))
    for s,g in((0,1),(.23,.72)): m=t>=s; u=t[m]-s; y[m]+=g*np.sin(pi2*(66*u-52*u*u))*np.exp(-u*15)
    return nm(y)
def creak(x=.8): t=T(x); f=420+90*np.sin(pi2*1.3*t); s=np.sign(np.sin(pi2*np.cumsum(22+8*np.sin(pi2*1.1*t))/SR)); return nm(bp(np.diff(s,prepend=0)*8+.02*wn(x),350,2400,1)*np.sin(np.pi*t/x))
def boom(x=2.4): t=T(x); return nm(np.tanh(2*np.sin(pi2*(58*t-9*t*t))*np.exp(-t*2.2))+.3*lp(wn(x),110)*8*np.exp(-t*3))
def riser(x=1.5): t=T(x)/x; return nm(bp(wn(x),300,2600)*t**3+.5*np.sin(pi2*(180+160*t)*T(x))*t**3)
class Mix:
    def __init__(s,dur): s.y=np.zeros((2,int(dur*SR)+SR*4)); s.d=dur
    def add(s,t,x,g,pan=0.,rv=None,wet=.3):
        if rv: x=rev(x,rv,wet)
        x=np.stack([x,x]) if x.ndim==1 else x; x=x*np.array([[np.sqrt(.5*(1-pan))],[np.sqrt(.5*(1+pan))]])*1.414; i=int(max(0,t)*SR); n=min(x.shape[1],s.y.shape[1]-i)
        if n>0: s.y[:,i:i+n]+=g*x[:,:n]
    def bed(s,a,b,fn,g,fi=.5,fo=.5,pan=0.): x=fn(b-a); s.add(a,ed(x,fi,fo) if x.ndim==1 else np.stack([ed(q,fi,fo) for q in x]),g,pan)
    def save(s,f): from scipy.io import wavfile; wavfile.write(f,SR,(np.clip(s.y[:,:int(s.d*SR)],-1,1).T*32767).astype(np.int16))
