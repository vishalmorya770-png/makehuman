import numpy as np,subprocess
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
F='/mnt/project-files/film03-kaala-chashma/sound/';SR=44100
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F+'narration.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
m=wavfile.read('/tmp/k/music.wav')[1].T/32768;n=min(len(v),m.shape[1]);v,m=v[:n],m[:,:n];e=np.sqrt(uniform_filter1d(v.astype(np.float64)**2,int(.3*SR)));sp=np.clip(e/.03,0,1);sp=uniform_filter1d(sp,int(.7*SR))
b=v[e>.02];vr=np.sqrt((b**2).mean());mr=np.sqrt((m**2).mean());g=vr*10**(-13/20)/mr*(1-.36*sp);x=v+m*g
print('voice vs music while speaking dB',20*np.log10(vr/np.sqrt(((m*g)[:,e>.02]**2).mean())));np.save('/tmp/k/duck.npy',g.astype(np.float32));wavfile.write('/tmp/k/pre.wav',SR,(np.clip(x/np.abs(x).max()*.93,-1,1).T*32767).astype(np.int16))
