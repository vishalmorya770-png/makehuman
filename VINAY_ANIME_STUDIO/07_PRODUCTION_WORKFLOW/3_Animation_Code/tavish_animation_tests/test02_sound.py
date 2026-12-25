import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;N=SR*5;t=np.arange(N)/SR;r=np.random.default_rng(11)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def nrm(x):return x/np.abs(x).max()
def ss(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
L=[];
# wind: two noise bands swelling with slow gusts, separate for each ear
def wind(k):
    g=.55+.28*np.sin(2*np.pi*.23*t+k*.5)+.17*np.sin(2*np.pi*.61*t+1.3+k)
    lo=nrm(bp(r.standard_normal(N),110,420));hi=nrm(bp(r.standard_normal(N),500,1300));return lo*g*.75+hi*g**3*.35
W=np.stack([wind(0),wind(1)])
# soft D minor pad and a few bell-like harp notes
def note(f,t0,d,a,pan,kind):
    x=np.clip(t-t0,0,None);on=(t>=t0)
    if kind=='pad':s=sum(np.sin(2*np.pi*f*h*(1+c)*x+h+c*900)/h**2.1 for h in(1,2,3,4) for c in(-.0016,0,.0019))/3*ss(0,1.1,x)*(1-ss(d-1,d,x))
    else:s=sum(np.sin(2*np.pi*f*h*x)*np.exp(-x*(1.6+h*1.3))/h**1.4 for h in(1,2,3,4,5))*(1-np.exp(-x*350))
    s=s*on*a;return np.stack([s*np.cos(pan*np.pi/2),s*np.sin(pan*np.pi/2)])
M=np.zeros((2,N))
for f,p in((73.42,.5),(146.83,.35),(220,.65),(349.23,.4)):M+=note(f,-.6,4.6,.16,p,'pad')
for f,p in((58.27,.5),(116.54,.4),(233.08,.6),(293.66,.35),(440,.65)):M+=note(f,3.0,3.5,.17,p,'pad')
for f,t0,p in((293.66,.35,.35),(440,.95,.6),(349.23,1.55,.45),(523.25,2.15,.65),(440,2.75,.4),(587.33,3.45,.55),(880,3.62,.7)):M+=note(f,t0,2,.20,p,'harp')
# glow: low swell, shimmer rising with the light, tiny sparks
x=np.clip(t-3.3,0,None);env=ss(3.3,4.1,t)*(1-.35*ss(4.3,5,t));G=np.zeros((2,N))
for i,f in enumerate((587.33,880,1174.7,1760,2349.3,3520)):
    p=.25+.1*i;s=np.sin(2*np.pi*f*x*(1+.0015*np.sin(i))+i)*(1+.5*np.sin(2*np.pi*(4+i*.9)*t+i))*env/(1+i*.8)*.13;G+=np.stack([s*np.cos(p*np.pi/2),s*np.sin(p*np.pi/2)])
G+=.30*np.sin(2*np.pi*(48*x+9*x*x))*env*np.exp(-x*.7)
ws=nrm(bp(r.standard_normal(N),1800,6000))*ss(2.9,3.55,t)*np.exp(-np.clip(t-3.55,0,None)*4)*.16;G+=ws
for t0 in 3.5+np.sort(r.random(14))*1.4:G+=note(r.choice([2349.3,2793.8,3520,4698.6]),t0,1,.05,r.random(),'harp')
n=int(SR*1.8);ir=r.standard_normal((2,n))*np.exp(-np.arange(n)/SR*3.6);ir=np.stack([bp(i,200,5000) for i in ir]);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
rv=lambda z,w:z+w*np.stack([fftconvolve(z[c],ir[c])[:N] for c in(0,1)])
mix=W*.17*(1-.25*ss(3.3,4,t))+rv(M,.45)*.42+rv(G,.5)*.42
mix*=ss(0,.25,t)*(1-ss(4.55,5,t));mix=np.tanh(mix*1.1);mix*=.75/np.abs(mix).max()
wavfile.write('/tmp/bg/sound.wav',SR,(mix.T*32767).astype(np.int16))
for n_,z in(('wind',W*.17),('music',M*.42),('glow',G*.62)):print(n_,[round(20*np.log10(np.sqrt((z[:,int(a*SR):int((a+1)*SR)]**2).mean())+1e-9),1) for a in range(5)])
