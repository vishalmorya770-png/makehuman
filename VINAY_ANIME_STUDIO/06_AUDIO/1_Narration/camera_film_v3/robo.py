"""robot-pan ka naap: pitch, HNR, CPP, modulation, transient teekhapan, onchi patti me shor"""
import parselmouth as pm,numpy as np,sys,soundfile as sf
from parselmouth.praat import call
from scipy.signal import resample_poly,butter,sosfiltfilt,hilbert
def rd(f,a=0,b=None):
    x,sr=sf.read(f);x=x if x.ndim==1 else x.mean(1)
    if sr!=24000:
        from math import gcd;g=gcd(sr,24000);x=resample_poly(x,24000//g,sr//g)
    return x[int(a*24000):int(b*24000) if b else None]
def m(x,sr=24000):
    s=pm.Sound(x,sr);p=s.to_pitch_ac(0.01,120,very_accurate=False,pitch_ceiling=600);f=p.selected_array['frequency'];v=f[f>0];st=12*np.log2(v/100)
    h=s.to_harmonicity_cc(0.01,120);hv=h.values[h.values>-100];pp=call(s,'To PointProcess (periodic, cc)',120,600)
    jit=call(pp,'Get jitter (local)',0,0,.0001,.02,1.3)*100;shi=call([s,pp],'Get shimmer (local)',0,0,.0001,.02,1.3,1.6)*100
    pc=call(s,'To PowerCepstrogram',120,.004,11000,50);cpp=call(pc,'Get CPPS','no',.02,.0005,120,600,.05,'parabolic','.001-0.05'.replace('.001-0.05','0.001') and .001,.05,'Straight','Robust')
    e=np.sqrt(np.convolve(x**2,np.ones(120)/120,'same')[::24]+1e-12);dbe=20*np.log10(e);d=np.maximum(0,dbe[5:]-dbe[:-5]);act=dbe[5:]>np.percentile(dbe,95)-25;tr=np.percentile(d[act],95)
    c=np.abs(np.diff(st));c=c[c<3]
    q=lambda a,b:10*np.log10((sosfiltfilt(butter(4,[a,b],'band',fs=sr,output='sos'),x)**2).mean())
    r=q(300,1000)
    return dict(f0=np.median(v),f0_5=np.percentile(v,5),f0_95=np.percentile(v,95),st_sd=st.std(),flat=np.mean(c<.12)*100,hnr=np.median(hv),jit=jit,shim=shi,cpp=cpp,trans=tr,b2_4=q(2000,4000)-r,b4_7=q(4000,7000)-r,b7_11=q(7000,11000)-r)
if __name__=='__main__':
    K=None
    for a in sys.argv[1:]:
        f,*t=a.split('@');t=[float(q) for q in t[0].split('-')] if t else [0,None];r=m(rd(f,*t))
        if K is None:K=r;print(f"{'':34s}"+' '.join(f'{k:>7s}' for k in r))
        print(f'{a[-34:]:34s}'+' '.join(f'{v:7.2f}' for v in r.values()))
