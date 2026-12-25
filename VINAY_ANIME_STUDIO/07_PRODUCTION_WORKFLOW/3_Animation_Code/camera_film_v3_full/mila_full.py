"""awaaz + sound + gaana -> snd/mix.m4a (-15 LUFS, Kaala jitna, true peak -1 se neeche). Kaala wala hi tareeka: bolte samay gaana 13 dB neeche"""
import numpy as np,subprocess,re,soundfile as sf
from scipy.signal import resample_poly,fftconvolve,butter,sosfilt
from scipy.ndimage import minimum_filter1d,uniform_filter1d
from scipy.io import wavfile
SR=48000;B=48;v,r=sf.read('vo_final.wav',dtype='float32');assert r==SR;n=len(v);fit=lambda x:np.pad(x,((0,0),(0,max(0,n-x.shape[1]))))[:,:n]
R=lambda f:wavfile.read(f)[1].T.astype(np.float64)/32768;s,m=fit(R('snd/sfx.wav')),fit(R('snd/music.wav'))
# asli awaaz waisi hi rehti hai; sirf uske peeche goonj judti hai
import json
LN=json.load(open('lines.json'))['lines'];V=np.stack([v,v]).astype(np.float64)
def ir(sec,dec,seed,gain):
    g=np.random.default_rng(seed);t=np.arange(int(sec*SR))/SR;return np.stack([g.standard_normal(len(t))*np.exp(-t*dec) for _ in(0,1)])/np.sqrt(SR*sec)*gain
def goonj(n,w,kind,g=1.,end=None):
    W=LN[n]['w'];k=next(i for i,q in enumerate(W) if q[0].startswith(w)) if w else 0;a=int((W[k][1]-.06)*SR);b=int(((W[end][2] if end is not None else LN[n]['b'])+.10)*SR);w_=v[a:b].astype(np.float64).copy();f=int(.05*SR);w_[:f]*=np.linspace(0,1,f);w_[-f:]*=np.linspace(1,0,f)
    if kind=='kaan':h=ir(1.3,5.2,4,2.0);q=sosfilt(butter(2,1400,'highpass',fs=SR,output='sos'),w_);wet=.50
    elif kind=='speaker':h=ir(1.6,4.2,9,2.0);q=sosfilt(butter(2,[500,3200],'bandpass',fs=SR,output='sos'),w_);wet=.62
    else:h=ir(2.6,2.7,11,2.2);q=sosfilt(butter(2,[140,2600],'bandpass',fs=SR,output='sos'),w_);wet=.46
    for c in(0,1):
        y=fftconvolve(q,h[c])*wet*g;m2=min(len(y),n_-a);V[c,a:a+m2]+=y[:m2]
    if kind=='kaan':
        d=int(.023*SR);V[1,a+d:a+d+len(q)]+=q*.30*g;V[0,a+2*d:a+2*d+len(q)]+=q*.16*g
n_=n
goonj(10,'"तुम्हें','kaan');goonj(103,'"तुम्हें','kaan');goonj(98,'"तुम','speaker');goonj(119,'"वो','hall',.9);goonj(121,'"क्या','hall',.9);goonj(142,'"आखिरकार','hall',1.15);goonj(133,'जो','hall',.75);goonj(137,None,'hall',.5)
e=np.sqrt(np.maximum(uniform_filter1d(v**2,int(.3*SR)),0));sp=np.clip(e/.03,0,1);sp=uniform_filter1d(sp,int(.7*SR));k=e>.02;vr=np.sqrt((v[k]**2).mean());mr=np.sqrt((m[:,np.abs(m).max(0)>1e-3]**2).mean());gm=vr*10**(-11.5/20)/mr*(1-.36*sp);mm=m*gm
x=(V+mm+.52*s).astype(np.float32);print('bolte samay awaaz/gaana dB %.1f'%(20*np.log10(vr/np.sqrt((mm[:,k]**2).mean()))),' sfx %.1f'%(20*np.log10(vr/np.sqrt((s[:,k]**2).mean()))))
def loud(args,data=None):
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats',*args,'-af','ebur128=peak=true','-f','null','-'],input=data,capture_output=True).stderr.decode();r=r[r.rindex('Summary:'):];return float(re.search(r'I:\s+(-?[\d.]+)',r)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',r)[1])
RAW=['-f','f32le','-ar',str(SR),'-ac','2','-i','-'];nb=-(-n//B);x=x.astype(np.float32);CH=SR*20;y=np.concatenate([np.max([np.abs(resample_poly(x[c,max(0,s0-480):s0+CH+480],4,1))[4*(s0-max(0,s0-480)):][:4*(min(n,s0+CH)-s0)] for c in(0,1)],axis=0) for s0 in range(0,n,CH)]);y=np.pad(y,(0,nb*4*B-len(y))).reshape(-1,4*B).max(1)
def lim(gdb,ceil=10**(-1.8/20)):q=10**(gdb/20);h=np.minimum(1,ceil/np.maximum(y*q,1e-9));h=uniform_filter1d(minimum_filter1d(h,41),31);return (x*q*np.interp(np.arange(n),np.arange(nb)*B+B/2,h)).astype(np.float32),h
G=-15-loud(RAW,x.astype(np.float32).T.tobytes())[0]
for _ in range(5):
    z,h=lim(G);dt=z.T.tobytes();i,p=loud(RAW,dt);print(f'gain {G:.2f} -> {i} LUFS, peak {p}, limiter {100*np.mean(h<.97):.1f}% (sabse zyada {20*np.log10(h.min()):.1f} dB)')
    if abs(i+15)<.2:break
    G+=-15-i
subprocess.run(['ffmpeg','-v','error','-y',*RAW,'-c:a','aac','-b:a','256k','snd/mix.m4a'],input=dt,check=True);wavfile.write('snd/mix.wav',SR,(np.clip(z,-1,1).T*32767).astype(np.int16));print('mix',loud(['-i','snd/mix.m4a']))
# chuppi ka naap: har aadhe second ka star
q=np.sqrt((z**2).mean(0));L=[20*np.log10(np.sqrt((q[int(a*SR):int((a+.5)*SR)]**2).mean())+1e-9) for a in np.arange(0,n/SR-.5,.5)];print('star:',' '.join(f'{a:.0f}:{l:.0f}' for a,l in zip(np.arange(0,n/SR-.5,.5)[::2],L[::2])))
