"""sirf bolti (voiced) aur sirf fusfus (unvoiced) frames ka alag spectrum: rang ka milan"""
import numpy as np,soundfile as sf,parselmouth as pm,sys
B=[(80,160),(160,300),(300,600),(600,1000),(1000,1700),(1700,2700),(2700,4000),(4000,5500),(5500,7500),(7500,9500),(9500,11500)]
def go(f,a,b,sr=24000):
    x,s=sf.read(f);x=x[int(a*s):int(b*s)]
    if s!=sr:
        from scipy.signal import resample_poly;x=resample_poly(x,1,s//sr)
    h=pm.Sound(x,sr).to_harmonicity_cc(.01,120);t=h.xs();H=h.values[0];n=1024;o=[]
    X=[];hv=[]
    for tt,v in zip(t,H):
        k=int(tt*sr)-n//2
        if k<0 or k+n>len(x):continue
        w=x[k:k+n]*np.hanning(n);X.append(np.abs(np.fft.rfft(w))**2);hv.append(v)
    X=np.array(X);hv=np.array(hv);e=X.sum(1);loud=e>np.percentile(e,95)*10**(-2.8);f_=np.fft.rfftfreq(n,1/sr)
    def r(m):
        P=X[m].mean(0);q=np.array([10*np.log10(P[(f_>=l)&(f_<u)].mean()+1e-20) for l,u in B]);return q-q[2]
    V=(hv>8)&loud;U=(hv<1)&loud
    return r(V),r(U),V.sum()/loud.sum(),10*np.log10(e[U].mean()/e[V].mean())
for z in sys.argv[1:]:
    f,a,b=z.split('@');v,u,sh,g=go(f,float(a),float(b));print(f'{f[-14:]:14s}{a:>4s} V',' '.join(f'{q:6.1f}' for q in v),f' voiced {sh:.2f} U/V {g:.1f}');print(f'{"":18s} U',' '.join(f'{q:6.1f}' for q in u))
