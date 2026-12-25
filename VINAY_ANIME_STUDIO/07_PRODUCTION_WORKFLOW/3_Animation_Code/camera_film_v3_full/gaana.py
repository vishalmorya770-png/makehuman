"""Kaala Chashma ke hi tareeke ka dheema suspense: apni dhun, FluidR3 GM par. darawni line se theek pehle band. -> snd/music.wav"""
import numpy as np,subprocess,mido
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
SR=48000;END=75.62;OUT=np.zeros((2,int(SR*(END+4))));M=dict(minor=[0,2,3,5,7,8,10],harm=[0,2,3,5,7,8,11],phryg=[0,1,3,5,7,8,10],bhairav=[0,1,4,5,7,8,11],lydian=[0,2,4,6,7,9,11])
PIANO,CEL,BOX,VIB,CB,TREM,PIZZ,HARP,TIMP,STR,SLOW,CHOIR,OOH,FLUTE,WARM,HALO,VLN,CELLO,HIT,TAIKO,REV=0,8,10,11,43,44,45,46,47,48,49,52,53,73,89,94,40,42,55,116,119
def cue(a,b,ev,vol,gain=1.,fi=.4,fo=1.2):
    """ev: (tract, midi note, taakat, shuru, lambai). a..b film mein"""
    mf=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000));ins=[];E=[]
    for i,n,v,t,d in ev:
        if i not in ins:ins.append(i)
        c=ins.index(i);c+=c>=9;E+=[(max(0,t),1,c,int(n),int(v)),(t+d,0,c,int(n),0)]
    for k,i in enumerate(ins):
        c=k+(k>=9);tr.append(mido.Message('program_change',channel=c,program=i))
        for cc,v in((7,vol.get(i,80)),(10,[64,44,82,56,72,64,50,78][k%8]),(91,100),(93,20)):tr.append(mido.Message('control_change',channel=c,control=cc,value=v))
    E.sort(key=lambda e:(e[0],e[1]));x=0
    for tt,on,c,n,v in E:tk=int(tt*960);tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=int(np.clip(n,20,108)),velocity=min(127,v),time=max(0,tk-x)));x=max(x,tk)
    tr.append(mido.Message('note_off',channel=0,note=1,velocity=0,time=3000));mf.save('snd/_c.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.6','-r',str(SR),'-o','synth.reverb.room-size=.88','-o','synth.reverb.width=1','-o','synth.reverb.damp=.35','-o','synth.reverb.level=.75','-F','snd/_c.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','snd/_c.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    y=wavfile.read('snd/_c.wav')[1].astype(np.float64).T/32768;n=int((b-a)*SR);y=y[:,:n] if y.shape[1]>=n else np.pad(y,((0,0),(0,n-y.shape[1])));w=y[:,:max(1,n)];y=y/np.sqrt((w**2).mean()+1e-12)*.055*gain;f=int(fi*SR);y[:,:f]*=np.sin(np.linspace(0,np.pi/2,f))**2;f=min(n,int(fo*SR));y[:,-f:]*=np.cos(np.linspace(0,np.pi/2,f))**2;i=int(a*SR);OUT[:,i:i+n]+=y[:,:OUT.shape[1]-i]
def D(key,mode):sc=M[mode];return lambda d:key+sc[(d-1)%7]+12*((d-1)//7)
rg=np.random.default_rng(3);J=lambda:rg.uniform(0,.025)
def chord(I,d,ds,v,t,l):return [(I,d(q),v,t+J(),l) for q in ds]
# 1. khaali station: film ki chaar sur wali dhun 5 8 7 5, bahut kam sur
d=D(50,'harm');e=chord(SLOW,d,(1,5,8),46,0,5.2)+chord(SLOW,d,(1,4,8),46,5.,5.4)+[(CELLO,d(1)-12,56,0,5.2),(CELLO,d(1)-12,56,5.,5.4),(HALO,d(5)+12,34,2.4,7.6)]
for q,t in((5,1.3),(8,2.5),(7,3.7),(5,5.6),(6,6.8),(5,8.1)):e+=[(PIANO,d(q)+12,50,t+J(),2.4),(CEL,d(q)+24,24,t+.02,1.6)]
cue(0,10.42,e,{PIANO:88,CEL:58,SLOW:80,HALO:52,CELLO:88},.95,.9,.55)
# 2. photo nikalti hai: tremolo aur bhari cello, 'akela nahi tha' se pehle band
d=D(50,'phryg');e=chord(TREM,d,(1,5),40,0,3.4)+chord(TREM,d,(2,6),46,3.3,3.2)+[(CB,d(1)-24,58,0,3.3),(CB,d(2)-24,60,3.3,3.2)]
for k in range(9):e+=[(PIZZ,d([1,1,2,1,5,1,2,1,6][k])-12+(12 if k%4==2 else 0),44+2*k,.35+k*.68,.5)]
cue(13.36,19.42,e,{TREM:62,CB:96,PIZZ:86},.80,.25,.5)
# 3. uske theek peeche ek aadmi: gehri aawaazein aur jhatka
e=chord(CHOIR,d,(1,2,5),50,0,3.0)+[(CB,d(1)-24,70,0,3.),(CELLO,d(1)-12,60,0,1.5),(CELLO,d(2)-12,66,1.5,1.5)];cue(21.44,24.46,e,{CHOIR:72,CB:100},.95,.35,.06)
e=[(HIT,38,112,0,1.2),(HIT,45,104,0,1.2),(TAIKO,38,116,0,.6),(TAIKO,33,116,.02,.6)]+chord(TREM,d,(1,2,8,9),74,0,1.1);cue(24.47,25.62,e,{HIT:104,TAIKO:120,TREM:78},1.7,.004,.5)
e=[]
for k in range(13):e+=[(STR,d(1+k%2)+12*(k//5)+k//2,60+4*k,k*.125,.16),(CELLO,d(1)-12,70,k*.125,.13)]
e+=[(TIMP,38,70+4*k,k*.10,.1) for k in range(15)];cue(25.60,27.24,e,{STR:86,CELLO:92,TIMP:96},1.15,.08,.04)
# 4. kaanpte haath aur naam
d=D(50,'harm');e=chord(SLOW,d,(1,5),40,0,5.6)+[(CELLO,d(1)-12,52,0,5.6)]
for q,t in((5,.5),(8,1.7),(7,3.0),(5,4.3)):e+=[(PIANO,d(q)+12,46,t,2.2)]
cue(29.95,35.50,e,{SLOW:76,PIANO:86,CELLO:86},.80,.8,.10)
d=D(50,'phryg');e=[(HIT,38,86,0,1.4),(TAIKO,33,112,0,.6)]+chord(CHOIR,d,(1,2,5),50,.0,1.6);cue(35.52,37.0,e,{HIT:84,TAIKO:116,CHOIR:76},1.2,.004,.7)
e=chord(TREM,d,(1,5,8),40,0,2.5)+[(CB,d(1)-24,60,0,2.5)]+[(PIZZ,d(q)-12,46,t,.5) for q,t in((1,.2),(2,.85),(1,1.5),(6,2.1))];cue(36.72,39.14,e,{TREM:60,CB:98,PIZZ:84},.72,.4,.10)
# 5. pair peeche, battiyan: chadhta tanav, battiyon ke saath ek jhatke mein band
e=chord(TREM,d,(1,5),44,0,1.7)+chord(TREM,d,(2,6),52,1.6,1.6)+chord(TREM,d,(3,7),62,3.1,1.9)+[(CB,d(1)-24,64,0,1.6),(CB,d(2)-24,68,1.6,1.6),(CB,d(3)-24,76,3.1,1.9),(CELLO,d(8),56,3.1,1.9)]+[(TIMP,38,34+3*k,1.9+k*.1,.1) for k in range(30)];cue(42.2,47.09,e,{TREM:72,CB:104,TIMP:84,CELLO:80},1.05,.5,.02)
# andhera: poora sannata. phir bahut halki ek gehri lakeer, fusfusahat se pehle band
e=[(CB,26,46,0,3.2),(HALO,38,30,0,3.2),(HALO,39,26,1.4,1.8)];cue(49.6,52.9,e,{CB:92,HALO:58},.42,1.0,.45)
e=[(HIT,38,84,0,1.),(TAIKO,33,104,0,.5)]+chord(CHOIR,d,(1,5),44,.05,1.6);cue(56.46,57.8,e,{HIT:78,TAIKO:112,CHOIR:70},1.0,.004,.7)
# 6. raaz: ghoomti tasveerein, teen din peeche, gayab dukaan
d=D(50,'harm');e=[]
for k,(r,t,l) in enumerate(((1,0,1.95),(6,1.9,1.95),(4,3.8,2.05),(5,5.8,1.75),(1,7.5,2.6))):
    e+=chord(SLOW,d,(r,r+2,r+4),50,t,l+.2)+[(CB,d(r)-24,62,t,l)]
    for j,q in enumerate((0,4,7,9,8,7)):
        if k<4:e+=[(HARP,d(r+q),44-(j>0)*6,t+j*l/6+J(),1.2),(CEL,d(r+q)+12,28,t+j*l/6,.9)]
for q,t,l in((5,.2,1.6),(8,1.95,1.7),(7,3.85,1.5),(5,5.2,.6),(6,5.85,1.5),(5,7.5,2.0)):e+=[(VLN,d(q)+12,58,t,l)]
cue(57.72,67.0,e,{SLOW:84,HARP:92,CEL:70,VLN:62,CB:94},1.10,.25,1.6)
e=[(HARP,d(q)+(12 if k>3 else 0),50,.1+k*.30,1.6) for k,q in enumerate((1,5,8,10,5,8,9,12,8))]+chord(WARM,d,(1,5,8),42,0,3.0)+[(PIZZ,d(1)-12,60,.0,.4),(PIZZ,d(5)-12,56,1.2,.4),(PIZZ,d(1)-12,60,2.32,.4)];cue(67.3,70.45,e,{HARP:94,WARM:74,PIZZ:88},.90,.2,.4)
d=D(50,'phryg');e=chord(CHOIR,d,(1,5),44,0,1.7)+[(CB,26,64,0,2.0)]+chord(CHOIR,d,(2,5,8),52,2.15,1.6)+chord(TREM,d,(1,2,8),56,3.4,1.6)+[(CB,27,70,2.15,1.6),(CB,26,78,3.7,1.4),(HALO,62,40,2.6,2.4)]+[(TIMP,38,40+5*k,3.7+k*.09,.09) for k in range(14)];cue(70.38,75.34,e,{CHOIR:80,CB:100,TREM:74,HALO:66,TIMP:92},1.05,.5,.02)
e=[(HIT,38,100,0,1.),(TAIKO,33,116,0,.5)];cue(75.34,END+3.5,e,{HIT:92,TAIKO:120},.9,.004,1.8)
wavfile.write('snd/music.wav',SR,(np.tanh(OUT[:,:int(END*SR)]*1.4).T/1.4*32767).astype(np.int16));print('gaana',np.abs(OUT).max())
