"""Slow background score for the Tavish-style Kaala Chashma: one piece for each event of the story.
Every piece is written here and played with FluidR3 GM (free, MIT licence). python3 score.py -> /tmp/k/music.wav"""
import numpy as np,json,subprocess,mido,os
from multiprocessing import Pool
from scipy.io import wavfile
F3='/mnt/project-files/film03-kaala-chashma/';SR=44100;L=[l[0] for l in json.load(open(F3+'sound/timeline.json'))['lines']];END=504.9
M=dict(minor=[0,2,3,5,7,8,10],harm=[0,2,3,5,7,8,11],major=[0,2,4,5,7,9,11],lydian=[0,2,4,6,7,9,11],bhairav=[0,1,4,5,7,8,11],phryg=[0,1,3,5,7,8,10],dorian=[0,2,3,5,7,9,10])
PIANO,EP,CEL,BOX,VIB,NGTR,CB,TREM,HARP,STR,SLOW,CHOIR,OOH,FLUTE,PAN,WARM,HALO,SITAR,VLN,CELLO,ORG,OBOE=0,4,8,10,11,24,43,44,46,48,49,52,53,73,75,89,94,104,40,42,19,68
# name, first line, key (midi of degree 1), mode, bpm, chords (degree per bar), pad, broken chords + pattern, melody instrument, melody
# melody: degree:beats, 0 = rest. degree 8 = octave. The film's own four-note idea is 5 8 7 5, heard in many of the pieces.
CUES=[
('Raat ki daud',0,50,'harm',58,'1 6 4 5',SLOW,(CELLO,'1 5 8 5',-12),PIANO,'5:2 8:2 7:3 5:1 6:2 5:1 4:1 5:4'),
('Aam zindagi',6,57,'minor',60,'1 7 6 7',WARM,(NGTR,'1 5 8 10 9 8 5 3',0),PIANO,'5:3 3:1 4:2 2:2 3:3 1:1 2:4'),
('Purani dukaan',8,52,'bhairav',50,'1 1 2 1',HALO,(HARP,'1 5 8 9',0),FLUTE,'5:3 6:1 5:2 4:1 3:1 2:3 3:1 1:4 0:2 8:2 7:1 6:1 5:4 0:4'),
('Pehli jhalak',13,55,'minor',56,'1 4 6 5',TREM,(VIB,'1 0 5 0 8 0 9 0',0),CELLO,'1:4 2:2 3:2 6:3 5:1 4:4 5:8'),
('Bhavishya ka jaadu',20,60,'lydian',58,'1 2 6 3',SLOW,(CEL,'1 5 8 9 10 9 8 5',12),FLUTE,'5:2 8:2 7:2 5:2 6:4 5:2 4:2 3:6 0:2'),
('Paisa aur ghar',26,53,'major',62,'1 6 2 5',WARM,(EP,'1 3 5 7 8 7 5 3',0),VIB,'5:2 8:2 7:2 5:1 3:1 6:4 4:4 5:2 3:2 2:4 1:6 0:2'),
('Nanhi bachchi',37,55,'major',56,'1 5 6 4',SLOW,(NGTR,'1 5 8 10 8 5',0),OBOE,'3:3 4:1 5:4 8:2 7:2 6:4 5:3 3:1 4:4'),
('Aansu',42,52,'minor',48,'1 6 4 5',SLOW,(PIANO,'1 0 5 0 8 0 5 0',0),VLN,'5:3 6:1 5:2 3:2 4:3 3:1 2:4 1:8'),
('Kaali parchhai',47,49,'phryg',46,'1 1 2 1',CHOIR,(CB,'1 0 0 0',-12),CELLO,'1:4 2:4 1:4 0:4 5:3 4:1 3:2 2:2 1:8'),
('Tasveeron wala ghar',57,55,'harm',50,'1 4 1 5',OOH,(HARP,'1 0 5 0 8 0 10 0',0),ORG,'5:4 4:2 3:2 2:4 0:4 3:4 2:2 1:2 7:4 0:4'),
('Aaina',69,57,'minor',46,'1 6 1 7',HALO,(CEL,'8 0 0 0 5 0 0 0',12),PIANO,'8:4 7:4 5:6 0:2 6:4 5:4 3:6 0:2'),
('Aag ka sapna',73,48,'harm',50,'1 6 4 5',CHOIR,(CELLO,'1 0 5 0',-12),SLOW,'5:4 8:4 7:6 5:2 6:4 5:4 4:4 5:4'),
('Shehar chhodna',84,50,'dorian',56,'1 7 4 1',WARM,(NGTR,'1 5 8 10 8 5 3 5',0),OBOE,'5:3 4:1 3:4 4:2 3:2 1:4 2:3 3:1 5:4 1:8'),
('Boodhe ka jawab',87,52,'bhairav',46,'1 2 1 2',OOH,(HARP,'1 0 5 0 8 0 5 0',0),FLUTE,'8:4 7:1 6:1 5:4 0:2 4:3 3:1 2:4 1:8'),
('Maa ka phone',94,50,'minor',62,'1 6 3 7',STR,(CELLO,'1 1 5 5 8 8 5 5',-12),VLN,'1:2 2:2 3:4 5:2 4:2 3:4 6:4 5:4 8:6 7:2'),
('Sab dhundhla',104,50,'minor',42,'1 6 4 1',OOH,(PIANO,'8 0 0 0 0 0 0 0',12),CELLO,'5:4 4:4 3:4 1:4'),
('Aankhein khulin',107,55,'major',54,'4 1 5 6',SLOW,(PIANO,'1 5 8 10 8 5',0),VLN,'5:2 8:2 7:2 8:2 10:4 9:2 8:2 6:4 5:4'),
('Toota chashma',110,57,'harm',48,'1 4 5 1',HALO,(BOX,'8 10 12 10 8 7 5 7',0),CELLO,'0:4 1:4 2:4 3:4 0:4 5:4 4:4 1:4'),
('Kal ka darr',116,50,'minor',56,'1 6 3 7 4 1 6 5',SLOW,(PIANO,'1 5 8 10 9 8 5 3',0),VLN,'5:2 8:2 7:3 5:1 6:2 5:2 3:4 4:2 6:2 5:3 3:1 4:4 2:4 1:8'),
]
def run(i):
    name,ln,key,mode,bpm,prog,pad,(ai,pat,ao),mi,mel=CUES[i];a=L[ln] if ln else 0;b=L[CUES[i+1][1]] if i+1<len(CUES) else END;dur=b-a+4.5
    sc=M[mode];beat=60/bpm;D=lambda d:key+sc[(d-1)%7]+12*((d-1)//7);rng=np.random.default_rng(i);ev=[]
    note=lambda ch,m,v,t,d:ev.extend([(max(0,t),1,ch,int(m),int(v)),(t+d,0,ch,int(m),0)])
    prog=[int(x) for x in prog.split()];pat=[int(x) for x in pat.split()];bar=4*beat;t=0;k=0;last=dur-4.5
    while t<last+.1:
        r=prog[k%len(prog)];fin=t+bar>=last  # last bar comes to rest on the home chord
        if fin and i==len(CUES)-1:r=1
        for d in(0,2,4):
            m=D(r+d);m-=12 if m>key+14 else 0;note(0,m+(0 if pad in(CHOIR,OOH,WARM,HALO) else 0),50 if pad not in(CHOIR,TREM) else 42,t+rng.uniform(0,.05),bar*1.06)
        note(3,D(r)-12-(12 if D(r)-12>50 else 0),46,t,bar*1.02);st=bar/len(pat)
        for j,p in enumerate(pat):
            if not p or (fin and j>len(pat)//2):continue
            deg=r+p-1;note(1,D(deg)+ao,(50 if j==0 else 39)+rng.integers(-4,5),t+j*st+rng.uniform(0,.02),st*(2.6 if ai in(HARP,PIANO,NGTR,CEL,BOX,VIB,EP) else 1.05))
        t+=bar;k+=1
    # the tune enters after two bars, rests, then returns a little changed
    q=[(int(x.split(':')[0]),float(x.split(':')[1])) for x in mel.split()];t=bar*(1 if last<22 else 2);n=0
    while t<last-beat*2:
        for d,l in q:
            if t+min(l,2)*beat>last:break
            if d:
                up=12 if mi in(FLUTE,VIB,PIANO,VLN,OBOE) else 0;note(2,D(d)+up,56+rng.integers(-5,6)-(6 if n%2 else 0),t+rng.uniform(0,.03),l*beat*(.98 if mi not in(PIANO,VIB) else 1.5))
            t+=l*beat
        t=np.ceil(t/bar-.01)*bar+bar*(1 if n%2==0 else 2);n+=1
    ev.sort(key=lambda e:(e[0],e[1]));mf=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000))
    vol=lambda ins:{CEL:78,BOX:74,EP:88,HARP:92,CHOIR:70,OOH:80,TREM:66,ORG:46,SLOW:84,VLN:66,FLUTE:78,OBOE:62,PIANO:92,CB:96,HALO:58}.get(ins,84)
    for ch,ins,pan in((0,pad,64),(1,ai,44),(2,mi,78),(3,CB if pad not in(WARM,) else 32,64)):
        tr.append(mido.Message('program_change',channel=ch,program=ins));
        for c,v in((7,vol(ins)-(8 if ch==0 else 0)),(10,pan),(91,95),(93,20)):tr.append(mido.Message('control_change',channel=ch,control=c,value=v))
    x=0
    for tt,on,ch,m,v in ev:
        tk=int(tt*960);tr.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=int(np.clip(m,20,108)),velocity=int(v),time=max(0,tk-x)));x=max(x,tk)
    p=f'/tmp/k/cue{i:02d}';mf.save(p+'.mid')
    subprocess.run(['fluidsynth','-ni','-q','-g','.6','-r',str(SR),'-o','synth.reverb.room-size=.88','-o','synth.reverb.width=1','-o','synth.reverb.damp=.35','-o','synth.reverb.level=.75','-F',p+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',p+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    r,y=wavfile.read(p+'.wav');y=y.astype(np.float64).T/32768;y=y/np.sqrt((y[:,:int(last*SR)]**2).mean())*.055;return i,name,a,b,y
if __name__=='__main__':
    N=int(END*SR);out=np.zeros((2,N+SR*6))
    with Pool(4) as p:
        for i,name,a,b,y in p.imap(run,range(len(CUES))):
            n=min(y.shape[1],int((b-a+(4 if i==len(CUES)-1 else 2.6))*SR));y=y[:,:n].copy();fi=int((.6 if i==0 else 1.4)*SR);y[:,:fi]*=np.sin(np.linspace(0,np.pi/2,fi))**2;fo=int((2.6 if i<len(CUES)-1 else 5)*SR);y[:,-fo:]*=np.cos(np.linspace(0,np.pi/2,fo))**2
            s=int(a*SR);out[:,s:s+n]+=y;print(f'{a:6.1f} {b:6.1f} {name}  peak {np.abs(y).max():.2f}')
    out=out[:,:N];k=int(.8*SR);out[:,-k:]*=np.linspace(1,0,k);out=np.tanh(out*1.6)/1.6;wavfile.write('/tmp/k/music.wav',SR,(out.T*32767).astype(np.int16))
    db=[20*np.log10(np.sqrt((out[:,int(x*SR):int((x+10)*SR)]**2).mean())+1e-9) for x in range(0,500,10)];print('10 s levels',[round(d) for d in db])
