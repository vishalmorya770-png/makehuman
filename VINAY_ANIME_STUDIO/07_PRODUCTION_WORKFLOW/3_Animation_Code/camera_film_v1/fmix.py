"""mix"""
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
vo=np.load('vostem.npy'); mu=fit(rd('fmu.wav')); sf=fit(rd('fsfx.wav'))*1.33; RB=1
# lifaafa: bolte waqt 1
e=np.sqrt(lp((vo**2).mean(0),12,1).clip(0)); sp=(e>.012).astype(np.float32); step=SR//100; q=sp[::step]; g=np.zeros_like(q); cur=0.
look=22; qq=np.array([q[i:i+look].max() for i in range(len(q))])
for i,v in enumerate(qq): cur+=(v-cur)*(.10 if v>cur else .018); g[i]=cur
duck=np.interp(np.arange(N_)/step,np.arange(len(g)),g).astype(np.float32)
def kw(x): return hp(x,60,1)
rmsdb=lambda x,m: 10*np.log10((kw(x.mean(0))[m]**2).mean()+1e-12)
act=(np.sqrt(lp((mu**2).mean(0),2,1).clip(0))>.002); mm=(duck>.9)&act; vdb=rmsdb(vo,duck>.9); mdb=rmsdb(mu,mm); base=vdb-18.5-mdb; print('voice',round(vdb,1),'music',round(mdb,1),'gain',round(base,1),'rubberband',RB)
G=json.load(open('mugain.json')) if len(sys.argv)>1 else []
gm=base+6.5*(1-duck)
# sangeet ka star barabar: jahan bahut dheema wahan thoda upar, jahan zyada wahan neeche
from scipy.ndimage import uniform_filter1d
h_=SR//10; nn=N_//h_; e10=(kw(mu.mean(0))[:nn*h_].reshape(nn,h_)**2).mean(1); L_=10*np.log10(uniform_filter1d(e10,41)+1e-10)+base-vdb; ag=np.where(L_>-50,np.clip(.6*(-17.-L_),-6,8),0.); ag=uniform_filter1d(ag,31); gm+=np.interp(np.arange(N_)/h_,np.arange(nn)+.5,ag)

for a,b,db in ((S(20),S(21),3),(S(250),S(251),-2.),(S(252),S(253),4),(S(258),S(259)-.1,.5),(S(259)-.1,END+1,5.),(S(72),S(84),2.),(S(181),S(188),1.5),(S(59),S(60),2),(S(232),S(235),1.),*G): u=np.arange(N_)/SR; gm+=db*np.clip(np.minimum((u-a)/.4,(b-u)/.4),0,1)
mu=mu*10**(gm/20); 
# kai jagah poora sannata
u=np.arange(N_)/SR; cut=np.ones(N_,np.float32)
for a,b in ((S(9,-.1),S(12,.3)),(S(16,-.05),S(18,.2)),(S(34,2.1),S(35,.2)),(S(40),S(43,.1)),(S(47,3.4),S(48,.3)),(S(60),S(63,.0)),(S(92),S(95)),(S(105),S(109,.3)),(S(122,.02),S(123)),(S(140),S(142,.1)),(S(149)+O[149][1]-.02,S(150,.3)),(S(170),S(174)),(S(177),S(178)),(S(205,.3),S(206)),(S(225),S(228)),(S(241),S(242,.3)),(S(244,-.3),S(248,.1)),(S(251,.3),S(252,.2)),(END-.4,END+2)): cut*=1-np.clip(np.minimum((u-a+.25)/.25,(b-u)/.15),0,1)
mu*=cut; e10=(kw(sf.mean(0))[:nn*h_].reshape(nn,h_)**2).mean(1); L_=10*np.log10(uniform_filter1d(e10,4)+1e-10)-3.5-vdb; ag=np.where(L_>-17,-.75*(L_+17),0.); sfg=10**((-3.5+np.interp(np.arange(N_)/h_,np.arange(nn)+.5,ag).astype(np.float32))*duck/20); lvl=rmsdb(mu,(duck>.9)&act); print('music bolte waqt',round(lvl-vdb,1),'dB; khaali jagah',round(rmsdb(mu,(duck<.2)&act)-vdb,1),'sfx bolte waqt',round(rmsdb(sf*sfg,duck>.9)-vdb,1),'sfx khaali',round(rmsdb(sf,duck<.2)-vdb,1))
for g_ in (30,45,75,96,118,155,184,187,199,222,234,254):
    m_=(u>=S(g_))&(u<S(g_)+O[g_][1])&(duck>.8)
    if m_.sum()>SR//4: print(g_,round(rmsdb(mu,m_)-rmsdb(vo,m_),1),end=' | ')

TB=[]; h_=SR//4; nn=N_//h_; q4=lambda x:np.sqrt((kw(x.mean(0))[:nn*h_].reshape(nn,h_)**2).mean(1)+1e-12); a4,b4,c4,d4=q4(vo),q4(mu),q4(sf*sfg),duck[:nn*h_:h_]; np.savez('stem.npz',v=a4,m=b4,s=c4,d=d4); pk4=lambda x:np.abs(x[:,:nn*h_]).max(0).reshape(nn,h_).max(1); np.savez('stempk.npz',v=pk4(vo),m=pk4(mu),s=pk4(sf*sfg))
y=vo+mu+sf*sfg*1.0; y[:,-int(.3*SR):]*=np.linspace(1,0,int(.3*SR)); np.save('duck.npy',g); y=y[:,:N_]; pk=np.abs(y).max(); print('\nshikhar',round(float(pk),2)); wavfile.write('mix_raw.wav',SR,(y.T).astype(np.float32))
subprocess.run('ffmpeg -v error -y -i mix_raw.wav -af "volume=0.0dB,alimiter=limit=0.84:attack=4:release=80:level=disabled" -ar 48000 -c:a pcm_s16le fmix.wav',shell=True,check=True); print(subprocess.run('ffmpeg -nostats -i fmix.wav -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak:|LRA:"',shell=True,capture_output=True,text=True).stdout)
