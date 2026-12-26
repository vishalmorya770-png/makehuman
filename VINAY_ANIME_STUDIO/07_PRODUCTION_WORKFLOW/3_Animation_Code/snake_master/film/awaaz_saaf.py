"""The sound of the film, made by the kit; the only addition: while the narration speaks, an effect that would cover it becomes softer (the voice itself is never touched).
python3 awaaz_saaf.py  -> out/mix.m4a"""
import sys,os;from pathlib import Path
F=Path(__file__).resolve().parent;K=F.parent/'kit/kaala-chashma-film';sys.path[:0]=[str(K),str(K/'engine')];os.environ['FILM_DIR']=str(F)
import numpy as np
def make(NEED=6.5,FLOOR=.30):
    import film,sound as so;from scipy.signal import butter,sosfiltfilt;from scipy.ndimage import uniform_filter1d,maximum_filter1d,minimum_filter1d
    from media import pcm
    org=so.effects;SR=so.SR
    def effects(Q,end):
        s,n_,amb=org(Q,end);v=pcm(so.voice_file(F),SR).T.astype(np.float64);v=v.mean(0) if v.ndim>1 else v;n=s.shape[1];v=np.pad(v,(0,max(0,n-len(v))))[:n]
        e=np.sqrt(np.maximum(uniform_filter1d(v**2,int(.3*SR)),0));ref=np.sqrt((v[e>.02*np.abs(v).max()/.6]**2).mean());k=e>ref*.2;lv=np.sqrt((v[k]**2).mean())/.16
        f=butter(3,[250,5200],'bandpass',fs=SR,output='sos');B=480;m=n//B;fr=lambda x:np.sqrt((x[:m*B].reshape(m,B)**2).mean(1));V=fr(sosfiltfilt(f,v));S_=np.maximum(fr(sosfiltfilt(f,s[0])),fr(sosfiltfilt(f,s[1])))*.52*lv
        V=np.sqrt(np.maximum(uniform_filter1d(V**2,9),0));S_=np.sqrt(np.maximum(uniform_filter1d(S_**2,5),0));on=V>np.percentile(V,95)*.10;on=maximum_filter1d(on.astype(float),13)>0;Vh=maximum_filter1d(V,25)*.75
        g=np.where(on,np.clip(np.maximum(V,Vh)/(S_*10**(NEED/20)+1e-9),FLOOR,1.),1.);g=minimum_filter1d(g,9);g=uniform_filter1d(g,13);print('softer for',round(float((g<.95).mean()*m*B/SR),1),'s, least',round(float(g.min()),2));G=np.interp(np.arange(n),np.arange(m)*B+B/2,g);return s*G,n_,amb
    so.effects=effects
    try:film.sound(F)
    finally:so.effects=org
if __name__=='__main__':make()
