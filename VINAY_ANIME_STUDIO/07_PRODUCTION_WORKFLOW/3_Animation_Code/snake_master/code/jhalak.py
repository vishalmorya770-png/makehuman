"""sound of the preview without a voice: only effects + music. usage: jhalak.py FILM out.wav seconds"""
import sys,os,time;from pathlib import Path;import numpy as np
K='/home/user/sm/kit/kaala-chashma-film';sys.path[:0]=[K,K+'/engine'];F=Path(sys.argv[1]).resolve();os.environ['FILM_DIR']=str(F);sys.argv=['film.py','check',str(F)]+sys.argv[2:]
import film;Q,C=film.shots(F);import sound as S;from media import loudness,write_wav;SR=48000
out,T=sys.argv[3],float(sys.argv[4]);t0=time.time();s,n,A=S.effects(Q,C.END);m,mus=S.score(Q,C.END);print('NaN',np.isnan(s).any(),np.isnan(m).any(),n,time.time()-t0)
i=int(T*SR);s,m=s[:,:i],m[:,:i];k=np.abs(m).max(0)>1e-3;m=m*.16*10**(-11.5/20)/np.sqrt((m[:,k]**2).mean());x=m+1.0*s;np.save('/tmp/w/s.npy',s[:,::8].astype('f4'));np.save('/tmp/w/m.npy',m[:,::8].astype('f4'))
from scipy.ndimage import minimum_filter1d,uniform_filter1d
def lim(g):
    y=x*10**(g/20);h=np.minimum(1,.78/np.maximum(np.abs(y).max(0),1e-9));return y*uniform_filter1d(minimum_filter1d(h,481),361)
G=-16-loudness(x)[0]
for _ in range(3):
    z=lim(G);l,p=loudness(z);print('LUFS',l,'peak',p);G+=-16-l
    if abs(l+16)<.2:break
f=int(.6*SR);z[:,-f:]*=np.cos(np.linspace(0,np.pi/2,f))**2;write_wav(out,z);print(mus);print([(round(a,1),round(b,1),c) for a,b,c in A])
