"""awaaz + sound + gaana -> snd/mix.m4a (-15 LUFS, Kaala jitna, true peak -1 se neeche). Kaala wala hi tareeka: bolte samay gaana 13 dB neeche"""
import numpy as np,subprocess,re,soundfile as sf
from scipy.signal import resample_poly,fftconvolve,butter,sosfilt
from scipy.ndimage import minimum_filter1d,uniform_filter1d
from scipy.io import wavfile
SR=48000;B=48;v,r=sf.read('vo_final.wav');assert r==SR;n=len(v);fit=lambda x:np.pad(x,((0,0),(0,max(0,n-x.shape[1]))))[:,:n]
R=lambda f:wavfile.read(f)[1].T.astype(np.float64)/32768;s,m=fit(R('snd/sfx.wav')),fit(R('snd/music.wav'))
# kaan ke paas wali fusfusahat: halki goonj aur doosri saans, thoda daayein
V=np.stack([v,v]);a,b=int(52.95*SR),int(56.1*SR);w=v[a:b];g=np.random.default_rng(4);t=np.arange(int(1.3*SR))/SR;ir=np.stack([g.standard_normal(len(t))*np.exp(-t*5.2) for _ in(0,1)])/np.sqrt(SR*1.3)*2.0;hp=butter(2,1400,'highpass',fs=SR,output='sos');q=sosfilt(hp,w);X=np.zeros((2,b-a+len(t)))
for c in(0,1):X[c]+=fftconvolve(q,ir[c])[:X.shape[1]]*.55 if fftconvolve(q,ir[c]).shape[0]>=X.shape[1] else np.pad(fftconvolve(q,ir[c]),(0,X.shape[1]-(b-a+len(t)-1)))*.55
d=int(.023*SR);X[1,d:d+len(w)]+=q*.35;X[0,2*d:2*d+len(w)]+=q*.18;n2=min(X.shape[1],n-a);V[:,a:a+n2]+=X[:,:n2];V[0,a:b]*=.82;V[1,a:b]*=1.05
e=np.sqrt(np.maximum(uniform_filter1d(v**2,int(.3*SR)),0));sp=np.clip(e/.03,0,1);sp=uniform_filter1d(sp,int(.7*SR));k=e>.02;vr=np.sqrt((v[k]**2).mean());mr=np.sqrt((m[:,np.abs(m).max(0)>1e-3]**2).mean());gm=vr*10**(-11.5/20)/mr*(1-.36*sp);mm=m*gm
x=(V+mm+.52*s).astype(np.float64);print('bolte samay awaaz/gaana dB %.1f'%(20*np.log10(vr/np.sqrt((mm[:,k]**2).mean()))),' sfx %.1f'%(20*np.log10(vr/np.sqrt((s[:,k]**2).mean()))))
def loud(args,data=None):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats',*args,'-af','ebur128=peak=true','-f','null','-'],input=data,capture_output=True).stderr.decode();r=r[r.rindex('Summary:'):];return float(re.search(r'I:\s+(-?[\d.]+)',r)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',r)[1])
RAW=['-f','f32le','-ar',str(SR),'-ac','2','-i','-'];nb=-(-n//B);y=np.abs(resample_poly(x,4,1,axis=1)).max(0);y=np.pad(y,(0,nb*4*B-len(y))).reshape(-1,4*B).max(1)
def lim(gdb,ceil=10**(-1.8/20)):q=10**(gdb/20);h=np.minimum(1,ceil/np.maximum(y*q,1e-9));h=uniform_filter1d(minimum_filter1d(h,41),31);return (x*q*np.interp(np.arange(n),np.arange(nb)*B+B/2,h)).astype(np.float32),h
G=-15-loud(RAW,x.astype(np.float32).T.tobytes())[0]
for _ in range(5):
    z,h=lim(G);dt=z.T.tobytes();i,p=loud(RAW,dt);print(f'gain {G:.2f} -> {i} LUFS, peak {p}, limiter {100*np.mean(h<.97):.1f}% (sabse zyada {20*np.log10(h.min()):.1f} dB)')
    if abs(i+15)<.2:break
    G+=-15-i
subprocess.run(['ffmpeg','-v','error','-y',*RAW,'-c:a','aac','-b:a','256k','snd/mix.m4a'],input=dt,check=True);wavfile.write('snd/mix.wav',SR,(np.clip(z,-1,1).T*32767).astype(np.int16));print('mix',loud(['-i','snd/mix.m4a']))
# chuppi ka naap: har aadhe second ka star
q=np.sqrt((z**2).mean(0));L=[20*np.log10(np.sqrt((q[int(a*SR):int((a+.5)*SR)]**2).mean())+1e-9) for a in np.arange(0,n/SR-.5,.5)];print('star:',' '.join(f'{a:.0f}:{l:.0f}' for a,l in zip(np.arange(0,n/SR-.5,.5)[::2],L[::2])))
