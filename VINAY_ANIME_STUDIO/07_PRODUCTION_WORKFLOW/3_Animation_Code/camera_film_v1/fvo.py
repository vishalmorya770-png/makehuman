"""aawaz + sound effect + music = poori film ka mix"""
import sys; from snd import *; import json
from scipy.io import wavfile
C=json.load(open('cues.json')); O={g:(a,d) for g,a,d in C['O']}; WT=C['WT']; END=C['T']; S=lambda g,o=0:O[g][0]+o; N_=int((END+1)*SR)
def rd(f):
    r,x=wavfile.read(f); x=x.astype(np.float32)/(32768 if x.dtype==np.int16 else 1); x=np.stack([x,x],1) if x.ndim==1 else x
    if r!=SR: from scipy.signal import resample_poly; from math import gcd; g=gcd(r,SR); x=resample_poly(x,SR//g,r//g,axis=0)
    return x.T
def fit(x): y=np.zeros((2,N_),np.float32); n=min(N_,x.shape[1]); y[:,:n]=x[:,:n]; return y
def pitch(x,st):
    wavfile.write('t_p.wav',SR,(np.clip(x,-1,1)*32767).astype(np.int16)); k=2**(st/12); subprocess.run(['ffmpeg','-v','error','-y','-i','t_p.wav','-af',f'rubberband=pitch={k}:formant=shifted' if RB else f'asetrate={int(SR*k)},aresample={SR},atempo={1/k}','t_q.wav'],check=True); y=wavfile.read('t_q.wav')[1].astype(np.float32)/32768; y=y if y.ndim==1 else y[:,0]; z=np.zeros_like(x); n=min(len(x),len(y)); z[:n]=y[:n]; return z
def lim(y,c=.84):
    from scipy.ndimage import maximum_filter1d,uniform_filter1d
    w=int(.008*SR); e=maximum_filter1d(np.abs(y).max(0),2*w+1); g=np.minimum(1,c/np.maximum(e,1e-6)); return y*uniform_filter1d(g,w)
RB='rubberband' in subprocess.run(['ffmpeg','-v','error','-filters'],capture_output=True,text=True).stdout
nar=rd('vo/nar.wav')[0]; vo=np.zeros((2,N_),np.float32); fx=np.zeros((2,N_),np.float32)
MY={17:'wh',177:'wh',169:'sp',258:'big',206:'rm',209:'rm',212:'rm',240:'old',39:None}
def kindof(t):
    for g,k in MY.items():
        a,d=O[g]
        if k and a-.02<=t<a+d-.02: return g,k
    return None,None
def env_(x): e=np.abs(x); return lp(np.maximum(e,0),18,1)
def whisp(x):
    """usi awaaz ki lifaafe par saans: fusfusahat"""
    y=np.zeros_like(x); n=wn(len(x)/SR)[:len(x)]
    for lo,hi,g in((300,700,.5),(700,1300,.9),(1300,2200,1.2),(2200,3600,1.4),(3600,6000,1.3),(6000,9500,.8)): y+=bp(n,lo,hi)*np.clip(env_(bp(x,lo,hi)),0,None)*g*3
    return y
def hollow(x,q): z=rev(x,'hall',.45); y=np.zeros((2,len(x)),np.float32); n=min(y.shape[1],z.shape[1]); y[:,:n]=z[:,:n]; return y*q
P=C['P']
for k,(a,b,t) in enumerate(P):
    x=nar[int(a*SR):int(b*SR)].copy(); f=int(.006*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); i=int(t*SR); g,kd=kindof(t); y=np.stack([x,x])
    if kd=='wh':
        lo=pitch(x,-3.5); r_=np.sqrt((x**2).mean()); wh=whisp(x); wh*=r_/np.sqrt((wh**2).mean()+1e-12); q=.42*lo+.80*wh; q*=r_/np.sqrt((q**2).mean())*.92; p=np.linspace(-.8,.5,len(q)); y=np.stack([q*np.sqrt(.5*(1-p)),q*np.sqrt(.5*(1+p))])*1.35; y=y+hollow(q,.35)
    elif kd=='sp':
        lo=pitch(x,-3.5); q=np.tanh(bp(lo*.9+x*.25,420,3000)*7)*.22+bp(wn(len(x)/SR)[:len(x)],900,3200)*.006; q*=np.sqrt((x**2).mean()/(q**2).mean())*.95; y=np.stack([q,q])*.9+hollow(q,.45)
    elif kd=='rm':
        q=pitch(x,2.2)*.55+pitch(x,-1.2)*.55; q=hp(q,240); q*=np.sqrt((x**2).mean()/(q**2).mean()); d1=int(.017*SR); y=np.stack([q,np.concatenate([np.zeros(d1),q[:-d1]])]).astype(np.float32); y=y*np.array([[1.05],[.70]])+hollow(q,.55)
    elif kd in('big','old'):
        c=int(((WT[str(g)][10 if g==258 else 8][1])-.18-(t-O[g][0]))*SR); c=max(0,min(len(x),c)); q=x[c:]
        if len(q)>SR//2:
            if kd=='big': lo=pitch(q,-3.5); lo2=pitch(q,-12.); z=lo*1.+lo2*.40+q*.15; z*=np.sqrt((q**2).mean()/(z**2).mean())*1.12; y2=np.stack([z,z])*.95+hollow(z,.75)
            else: z=lp(pitch(q,-1.),3800); z*=np.sqrt((q**2).mean()/(z**2).mean()); y2=np.stack([z,z])*.75+hollow(z,.8)
            y=np.concatenate([np.stack([x[:c],x[:c]]),y2],1)
    if kd: y=lim(y)
    n=min(y.shape[1],N_-i); vo[:,i:i+n]+=y[:,:n]
np.save('vostem.npy',vo.astype(np.float32)); print('aawaz bani',np.abs(vo).max())
