"""awaaz barabar karna: har vaakya ka star, halki EQ, -16 LUFS"""
import numpy as np,soundfile as sf,subprocess
from scipy.ndimage import gaussian_filter1d as gf
x,sr=sf.read('vo/full.wav',dtype='float32'); h=480; n=len(x)//h; X=x[:n*h].reshape(n,h); e=np.sqrt((X**2).mean(1)+1e-12); db=20*np.log10(e); noise=np.percentile(db,8); sp=db>max(noise+14,-46)
sp2=np.convolve(sp,np.ones(9),'same')>0; seg=[]; i=0
while i<n:
    if sp2[i]:
        j=i
        while j<n and (sp2[j] or sp2[j:j+30].any()): j+=1
        seg.append((i,j)); i=j
    else: i+=1
L=[]
for a,b in seg: v=X[a:b][sp[a:b]]; L.append(10*np.log10((v**2).mean()+1e-12) if len(v) else -60)
L=np.array(L); W=np.array([b-a for a,b in seg]); T=np.average(L[L>-40],weights=W[L>-40]); g=np.clip((T-L)*.72,-7,10); G=np.full(n,np.nan)
for (a,b),q in zip(seg,g): G[a:b]=q
idx=np.arange(n); ok=~np.isnan(G); G=np.interp(idx,idx[ok],G[ok]); G=gf(G,6); gg=np.interp(np.arange(len(x)),idx*h+h/2,G); y=x*10**(gg/20)
# khamoshi mein shor thoda neeche
k=gf(np.where(sp2,0.,-8.),4); y=y*10**(np.interp(np.arange(len(x)),idx*h+h/2,k)/20)
sf.write('vo/ed0.wav',y,sr); print('vaakya',len(seg),'star pehle',L.min().round(1),L.max().round(1),'sudhaar',g.min().round(1),g.max().round(1))
f='highpass=f=55,equalizer=f=120:t=q:w=1:g=1.2,equalizer=f=320:t=q:w=1.2:g=-1.5,equalizer=f=3400:t=q:w=1:g=1.8,deesser=i=0.25,acompressor=threshold=-24dB:ratio=2.4:attack=8:release=160:makeup=2'
import re
r=subprocess.run(['ffmpeg','-hide_banner','-i','vo/ed0.wav','-af',f+',loudnorm=I=-16:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; import json; j=json.loads(r[r.rindex('{'):r.rindex('}')+1]); print(j['input_i'],j['input_lra'],j['input_tp'])
subprocess.run(['ffmpeg','-y','-v','error','-i','vo/ed0.wav','-af',f+f",loudnorm=I=-16:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_LRA={j['input_lra']}:measured_TP={j['input_tp']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','vo/nar.wav'],check=True)
print(subprocess.run("ffmpeg -hide_banner -i vo/nar.wav -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|LRA:|Peak:'",shell=True,capture_output=True,text=True).stdout)
