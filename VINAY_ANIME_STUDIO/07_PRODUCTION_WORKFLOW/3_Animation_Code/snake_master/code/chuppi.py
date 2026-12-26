"""Vishal asked for silences at the right places. Nothing of the voice is changed or cut: only quiet is put in, in the middle of pauses that are already there."""
import wave,numpy as np
w=wave.open('voice/raj_naag_audio.wav');p=w.getparams();x=np.frombuffer(w.readframes(p.nframes),'<i2');SR=p.framerate;rng=np.random.default_rng(1)
PUT=[(0.,.90),(28.42,.50),(30.40,1.60),(35.30,.50),(44.93,1.30),(50.77,.50)]   # (second in Vishal's file, seconds of quiet)
o=[];last=0
for t,d in PUT:
    i=int(t*SR);assert i==0 or np.abs(x[i-240:i+240]).max()<90,(t,np.abs(x[i-240:i+240]).max());o+=[x[last:i],rng.integers(-3,4,int(d*SR)).astype('<i2')];last=i
o.append(x[last:]);y=np.concatenate(o)
with wave.open('voice/awaaz.wav','wb') as f:f.setparams(p);f.writeframes(y.astype('<i2').tobytes())
# proof: with the quiet taken out again it is bit for bit the same voice
k=[];pos=0
for a in range(0,len(o)):
    if a%2==0:k.append(y[pos:pos+len(o[a])])
    pos+=len(o[a])
print('same voice:',np.array_equal(np.concatenate(k),x),len(x)/SR,len(y)/SR)
