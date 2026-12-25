from snd import *; import s1,mido,json
c=[0]; 
for _,d in s1.SH: c.append(c[-1]+d)
S=lambda i,o=0:c[i-1]+o; E=c[-1]; m=Mix(E+1.0)
m.bed(0,S(4,.6),crickets,.050,.8,1.2); m.bed(S(10,-.1),E+1,crickets,.022,.5,.9); m.bed(0,E+1,wind,.055,.6,1.0)
m.bed(0,S(2),hum,.010,.5,.4,.15); m.bed(S(3),S(4),hum,.022,.2,.3,.3); m.bed(S(9),E+1,hum,.014,.1,.6,.2)
m.add(S(1,.25),tick(1300),.05,-.35,'out',.6); 
for k in range(4): m.add(S(1,.9+k),tick(1500 if k%2 else 1250),.045,-.35,'out',.6)
m.add(S(2,.02),cloth(.8),.13,-.1,'out',.15); m.add(S(2,.55),cloth(.35),.09,-.2); m.add(S(2,1.35),breath(1.2,False),.05); m.add(S(2,1.2),glassring(1.2,2100),.02,-.2,'hall',.4)
m.add(S(3,.1),creak(1.1),.035,.4,'out',.5); m.add(S(3,.2),wind(1.8,9,300,1200),.08,.2)
for o in(.25,2.65): m.add(S(4,o),breath(1.7),.22,-.45,'room',.25)
m.add(S(4,1.7),breath(.6,False),.12,.25); m.add(S(4,1.2),heart(),.30); m.add(S(4,2.15),heart(),.34); m.add(S(4,3.0),heart(),.38); m.add(S(4,.9),cloth(.7),.05,-.3); m.add(S(4,2.6),riser(1.45),.05)
K=S(5,.42); m.add(K,shutter(),.62,0,'out',.35); m.add(K+.03,glassring(2.6,1245),.10,0,'hall',.5); m.add(K,boom(1.8),.16); m.add(K+.05,glassring(2.2,1867),.05,.3,'hall',.5)
for o,x in((.12,.42),(.78,.42),(1.42,.48)): m.add(S(6,o),paper(x),.17,.05,'room',.15)
for k in range(9): m.add(S(6,.12+k*.235),tick(1900+60*(k%3)),.10,.4,'room',.15)
m.add(S(7,.02),paper(.4),.10,-.1); m.add(S(7,1.35),paper(.25),.05,-.2); m.add(S(7,1.9),breath(.9,False),.06,.4)
m.add(S(8,.05),boom(2.6),.24,0,'hall',.3); m.add(S(8,2.6),glassring(2.4,932),.075,0,'hall',.6); m.add(S(8,2.55),riser(1.75),.07)
m.add(S(9,-.12),whoosh(.6),.34,.1); m.add(S(9,.14),scrape(),.30,0,'out',.3); m.add(S(9,.22),cloth(.4),.16); m.add(S(9,.5),breath(.7,False),.15)
m.add(S(10,.0),wind(2.4,21,220,900),.16); m.add(S(10,.15),creak(.9),.055,.25,'out',.5); m.add(S(10,1.0),creak(.9),.04,.25,'out',.5)
m.save('sfx.wav')
# music: ek dheemi cello aur piano, D minor. Photo ke baad neeche girta hai
ev=[]; N=lambda ch,p,v,t,d:ev.extend([(t,1,ch,p,v),(t+d,0,ch,p,0)])
for t,d,ns in((0.,6.9,(38,50,57)),(6.8,6.2,(34,46,53,58)),(17.0,3.9,(38,50,57)),(20.7,4.3,(36,43,51))): 
    for n in ns: N(0,n,44,t,d)
for t,n,v in((.8,74,46),(1.7,69,40),(2.6,77,48),(3.6,76,42),(5.0,74,44),(6.2,69,38),(7.6,70,42),(9.2,65,36)): N(1,n,v,t,1.9)
N(2,50,58,17.2,1.8); N(2,53,54,18.9,1.9); N(2,51,64,20.8,3.9); N(2,39,60,20.8,3.9)
for t,n in((14.9,86),(15.4,81),(15.9,89),(16.5,88)): N(3,n,38,t,1.6)
N(4,38,50,9.2,3.7); N(4,39,46,10.6,2.3); N(4,26,58,22.6,2.4)
ev.sort(key=lambda e:(e[0],e[1])); mf=mido.MidiFile(ticks_per_beat=480); tr=mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=500000))
for ch,ins,vol in((0,49,82),(1,0,84),(2,42,92),(3,10,64),(4,44,78)): tr.append(mido.Message('program_change',channel=ch,program=ins)); [tr.append(mido.Message('control_change',channel=ch,control=a,value=b)) for a,b in((7,vol),(91,96),(93,18))]
x=0
for t,on,ch,p,v in ev: tk=int(t*960); tr.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=p,velocity=v,time=max(0,tk-x))); x=max(x,tk)
mf.save('mu.mid'); subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-o','synth.reverb.room-size=.9','-o','synth.reverb.level=.8','-F','mu.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','mu.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print('khatam',E+1.0)
