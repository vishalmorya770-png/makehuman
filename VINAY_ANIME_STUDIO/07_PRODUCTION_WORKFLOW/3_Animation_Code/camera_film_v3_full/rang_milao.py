"""LOCKED (Vishal, 25 Dec): asli take -> Kaala jaisi chamak -> 1.07 raftaar.
python3 rang_milao.py asli_take.wav kaala_original_recording_part1.wav vo_t.wav"""
import sys,subprocess,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,firwin2
def ltas(x,sr=24000,n=4096):
    P=0;K=[]
    for s in range(0,len(x)-n,1024):w=x[s:s+n]*np.hanning(n);K.append((float((w**2).sum()),s))
    th=np.percentile([k[0] for k in K],40)
    for e,s in K:
        if e>th:P=P+np.abs(np.fft.rfft(x[s:s+n]*np.hanning(n)))**2
    return P,np.fft.rfftfreq(n,1/sr)
def sm(P,f):
    o=np.zeros(len(f))
    for i,q in enumerate(f):q=max(q,60);m=(f>=q*2**(-1/4))&(f<=q*2**(1/4));o[i]=10*np.log10(P[m].mean()+1e-20)
    return o
def eq(g,ref):
    A,f=ltas(ref);B,_=ltas(g);D=sm(A,f)-sm(B,f);m=(f>300)&(f<1000);D-=D[m].mean();D=np.clip(D,-3,8)*.85;D[f<70]=0;D[f>9800]=np.minimum(D[f>9800],4)
    y=fftconvolve(g,firwin2(1023,f/12000,10**(D/20)),'same');y*=np.sqrt((g**2).mean()/(y**2).mean());return y*min(1,.95/np.abs(y).max())
if __name__=='__main__':
    g,sr=sf.read(sys.argv[1]);r,s2=sf.read(sys.argv[2]);assert sr==s2==24000
    sf.write('_eq.wav',eq(g,r),sr,subtype='PCM_24')
    subprocess.run(['ffmpeg','-v','error','-y','-i','_eq.wav','-af','rubberband=tempo=1.07:pitchq=quality:transients=smooth:window=long','-ar','48000','-ac','1','-c:a','pcm_s24le',sys.argv[3]],check=True)
