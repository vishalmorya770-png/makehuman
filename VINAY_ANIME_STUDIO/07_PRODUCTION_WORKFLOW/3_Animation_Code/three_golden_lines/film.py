"""Joins the six scenes, the music, the sound and the Hindi narration.
python3 film.py VIDEO_DIR VOICE_DIR OUT_DIR   (VIDEO_DIR holds f1.mp4 to f6.mp4 from the scene scripts)"""
import sys,subprocess,numpy as np,sound as S
from scipy.io import wavfile
from scipy.signal import resample_poly
from voice_lines import LINES
SR,ss=S.SR,S.ss;DUR={1:7,2:11,3:14,4:14,5:9,6:5};START={};x=0
for n in DUR:START[n]=x;x+=DUR[n]
T=x;N=T*SR;t=np.arange(N)/SR
def level(x,a=.0005):q=np.abs(x).max(0) if x.ndim>1 else np.abs(x);v=q[q>a];return np.sqrt((v**2).mean())
def bed():
    o=np.zeros((2,N))
    for n in DUR:
        x=S.__dict__[f'scene{n}']();x=np.tanh(x*1.1);k=int(.012*SR);x[:,:k]*=np.linspace(0,1,k);x[:,-k:]*=np.linspace(1,0,k);i=START[n]*SR;o[:,i:i+x.shape[1]]+=x[:,:DUR[n]*SR]
    return o
def music():
    """slow D minor bed; it falls silent where the world stops, and swells for the decision"""
    b=S.Bed(T)
    def note(f,t0,d,g,p,soft):
        x=S.tm(d+1.5)
        if soft:y=sum(np.sin(2*np.pi*f*h*(1+c)*x+h+c*900)/h**2.1 for h in(1,2,3,4) for c in(-.0016,0,.0019))/3*ss(0,1.3,x)*(1-ss(d-.4,d+1.4,x))
        else:y=sum(np.sin(2*np.pi*f*h*x)*np.exp(-x*(1.5+h*1.2))/h**1.4 for h in(1,2,3,4))*(1-np.exp(-x*300))
        b.add(y,t0,p,g,.5)
    D=(73.4,146.8,220,349.2);Bb=(58.3,116.5,233.1,293.7);G=(49,98,196,233.1);A=(55,110,220,277.2)
    for c,t0,d,g in((D,0,5.2,.10),(Bb,7,3.,.10),(G,14,4.5,.07),(D,20,6,.07),(Bb,26,5.5,.09),(G,32.5,5,.07),(A,37.5,3,.10),(D,46.5,3.5,.10),(Bb,49.8,3.3,.13),(A,53,2.1,.15)):
        for i,f in enumerate(c):note(f,t0,d,g,.35+.1*i,True)
    for f,t0 in((587.3,.5),(440,1.5),(349.2,2.5),(440,4.5),(466.2,7.4),(349.2,8.4),(293.7,9.4),(587.3,21.4),(554.4,22.7),(440,24.1),(587.3,28.6),(698.5,29.4),(440,33.4),(415.3,35),(440,47.2),(523.3,48.2),(587.3,49.9),(698.5,51),(880,52),(1046.5,53.3)):note(f,t0,2.2,.085,.3+.4*((f*7)%1),False)
    return b.mix()
def voice(d):
    dry=np.zeros((2,N));spans=[]
    for n,q in LINES.items():
        for j,(_,at) in enumerate(q):
            r,x=wavfile.read(f'{d}/v{n}_{j}.wav');x=resample_poly(x/32768.,SR,r);x=x*(.155/level(x,.02));x=np.tanh(x*1.1);i=int((START[n]+at)*SR)
            if n==6:k=int(.02*SR);x=x[:int((DUR[6]-at)*SR)];x[-k:]*=np.linspace(1,0,k)
            x=x[:N-i];dry[:,i:i+len(x)]+=x;spans.append((n,j,i/SR,(i+len(x))/SR,(START[n]+DUR[n])))
    r,x=wavfile.read(f'{d}/v1_0.wav');g=resample_poly(x/32768.,SR,r);g=S.bp(resample_poly(g,9,8),250,2200);g=g[:int(1.45*SR)];g[-SR//3:]*=np.linspace(1,0,SR//3);i=int((START[2]+4.75)*SR);ghost=np.zeros((2,N));ghost[0,i:i+len(g)]+=g*1.3;ghost[1,i:i+len(g)]+=g*.25  # his own voice, behind him
    R=np.random.default_rng(3);m=int(SR*1.6);ir=R.standard_normal((2,m))*np.exp(-np.arange(m)/SR*4.2);ir=np.stack([S.bp(q,250,4000) for q in ir]);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
    wet=np.stack([S.fftconvolve(dry[c]*.10+ghost[c]*.9,ir[c])[:N] for c in(0,1)]);return dry+ghost*.5+wet,spans
if __name__=='__main__':
    V,A,O=sys.argv[1:4];b,m=bed(),music();v,spans=voice(A)
    for n,j,a,z,e in spans:print(f'scene {n} line {j}: {a:.2f} to {z:.2f} s',''if z<=e+.01 else '  RUNS PAST THE SCENE')
    env=np.zeros(N)
    for _,_,a,z,_ in spans:env=np.maximum(env,ss(a-.25,a,t)*(1-ss(z,z+.45,t)))
    back=(b*.62+m*.85)*(1-.50*env);x=back+v;x=np.tanh(x*1.05);x*=.89/np.abs(x).max()
    va=np.zeros(N,bool)
    for _,_,a,z,_ in spans:va[int(a*SR):int(z*SR)]=True
    db=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9);print('while he speaks: voice',round(db(v[:,va]),1),'dB, everything else',round(db(back[:,va]),1),'dB');print('each second:',[int(round(db(x[:,i*SR:(i+1)*SR]))) for i in range(T)])
    wavfile.write('/tmp/film.wav',SR,(x.T*32767).astype(np.int16))
    if V!='-':
        open('/tmp/film.txt','w').write(''.join(f"file '{V}/f{n}.mp4'\n" for n in DUR))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/film.txt','-i','/tmp/film.wav','-c:v','copy','-c:a','aac','-b:a','256k','-t',str(T),'-movflags','+faststart',O+'/The_Three_Golden_Lines.mp4'],check=True)
