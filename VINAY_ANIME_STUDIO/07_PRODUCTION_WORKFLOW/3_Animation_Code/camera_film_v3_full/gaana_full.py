"""poori film ka gaana. shuruaat = manzoor namune ki hi dhun, naye samay par; aage wahi chaar sur (5 8 7 5) har jagah nayi shakl mein.
darawni line se theek pehle sab band. -> snd/music.wav"""
import re,sys
from samay import naya
src=open('gaana.py').read();cut=src.index("# 1. khaali station")
G=globals();exec(src[:cut].replace('END=75.62','END=769.89'),G)
_cue=cue
def cue(a,b,ev,vol,gain=1.,fi=.4,fo=1.2):
    a2,b2=naya(a),naya(min(b,75.62))+max(0,b-75.62);r=(b2-a2)/(b-a);_cue(a2,b2,[(i,n,v,t*r,d*r) for i,n,v,t,d in ev],vol,gain,fi,fo)
body=src[cut:src.index("wavfile.write('snd/music.wav'")].replace('END+3.5','77.2');exec(body,G)
cue=_cue
V0={PIANO:88,CEL:62,SLOW:82,HALO:54,CELLO:88,TREM:62,CB:98,PIZZ:88,CHOIR:74,STR:86,TIMP:96,HARP:92,WARM:74,HIT:92,TAIKO:118,VLN:62,VIB:84,BOX:80,FLUTE:66,OOH:60}
def C(a,b,e,g=1.,fi=.3,fo=.5,vol=None):cue(a,b,e,{**V0,**(vol or {})},g,fi,fo)
# --- chhote hisse
def hit(t,g=1.,n=38,l=1.6,ch=True):
    d=D(50,'phryg');e=[(HIT,n,100,0,1.),(TAIKO,33,116,0,.5)]+(chord(CHOIR,d,(1,2,5),48,.05,l) if ch else []);C(t,t+l+.6,e,g,.004,.8)
def dread(a,b,g=.8,mode='phryg',st=(1,2),per=3.2,up=0,fi=.6,fo=.25,ins=TREM,pz=True):
    """neeche ki lakeer, kaanpte sur, kabhi-kabhi ek pizz"""
    d=D(50+up,mode);L=b-a;e=[];t=0;k=0
    while t<L-.2:
        r=st[k%len(st)];l=min(per,L-t)+.1;e+=chord(ins,d,(r,r+4),40+int(16*t/L),t,l)+[(CB,d(r)-24,58+int(12*t/L),t,l),(HALO,d(r+7),28,t,l)]
        if pz:e+=[(PIZZ,d(q)-12,44+int(14*t/L),t+x*per,.4) for q,x in((r,.06),(r+1,.38),(r,.62),(r+4,.84)) if t+x*per<L-.1]
        t+=per;k+=1
    C(a,b,e,g,fi,fo)
def lakeer(a,b,g=.42,n=26,h=(38,39),fi=1.,fo=.4):
    L=b-a;C(a,b,[(CB,n,48,0,L),(HALO,h[0],30,0,L),(HALO,h[1],26,L*.45,L*.55)],g,fi,fo,{CB:92,HALO:58})
def dhun(a,b,g=.8,mode='harm',sp=1.25,lead=PIANO,up=0,pad=(1,6,4,5),seq=(5,8,7,5,6,5,4,5,8,10,9,8,7,5),fi=.6,fo=.6,dbl=CEL,arp=False,padl=5.0,ins=SLOW):
    """film ki dhun, dheere"""
    d=D(50+up,mode);L=b-a;e=[];t=0;k=0
    while t<L-.3:
        r=pad[k%len(pad)];l=min(padl,L-t)+.2;e+=chord(ins,d,(r,r+2,r+4),44,t,l)+[(CB,d(r)-24,52,t,l)]
        if arp:e+=[(HARP,d(r+q),42-(j>0)*5,t+j*padl/8+J(),1.3) for j,q in enumerate((0,2,4,7,9,7,4,2)) if t+j*padl/8<L-.2]
        t+=padl;k+=1
    t=sp*.7;k=0
    while t<L-.5:
        q=seq[k%len(seq)]
        if k%len(seq)!=len(seq)-1 or True:e+=[(lead,d(q)+12,50+4*(k%4==1),t+J(),sp*1.9)]+([(dbl,d(q)+24,24,t+.02,1.5)] if dbl else [])
        t+=sp*(1 if k%4!=3 else 1.7);k+=1
    C(a,b,e,g,fi,fo)
def daud(a,b,g=.9,mode='phryg',st=.20,up=0,fi=.1,fo=.06,rise=True,drum=True):
    """bhaagti cello-string: ghabrahat"""
    d=D(50+up,mode);L=b-a;e=[];n=int(L/st);P=(1,1,2,1,5,1,2,3)
    for k in range(n):
        v=56+int((34 if rise else 12)*k/n)+(8 if k%4==0 else 0);e+=[(STR,d(P[k%8]+(k//16 if rise else 0)),v,k*st,st*.95),(CELLO,d(1)-12,v+4,k*st,st*.8)]
        if drum and k%8==0:e+=[(TAIKO,33,70+int(30*k/n),k*st,.3)]
        if drum and k%8==5:e+=[(TIMP,38,54+int(24*k/n),k*st,.2)]
    C(a,b,e,g,fi,fo)
def halka(a,b,g=.62,up=0,mode='harm',st=.36,fi=.15,fo=.5,vib=True):
    """halka-phulka: pizz aur vibraphone, thodi shararat"""
    d=D(50+up,mode);L=b-a;e=[];n=int(L/st);B=(1,5,4,5,1,5,2,5);M_=(None,8,None,10,9,None,8,None,None,7,None,9,8,None,5,None)
    for k in range(n):
        if k%2==0:e+=[(PIZZ,d(B[(k//2)%8])-12,58,k*st,.3)]
        else:e+=[(PIZZ,d(8),36,k*st,.2),(PIZZ,d(10),34,k*st,.2)]
        q=M_[k%16]
        if q and vib:e+=[(VIB,d(q)+12,44,k*st+J(),.6)]
    C(a,b,e,g,fi,fo)
def mandir(a,b,g=.95,up=0,fi=.7,fo=.7,bells=True):
    """purani deewar: bhairav, gehre gale, ghante"""
    d=D(50+up,'bhairav');L=b-a;e=[];t=0;k=0
    while t<L-.3:
        r=(1,2,1,6)[k%4];l=min(4.2,L-t)+.2;e+=chord(CHOIR,d,(r,r+2,r+4),50,t,l)+[(CB,d(r)-24,66,t,l),(CELLO,d(r)-12,56,t,l)]
        if bells:e+=[(HARP,d(q)+12,44,t+x,1.8) for q,x in((r,.3),(r+4,.95),(r+1,1.7),(r+7,2.5),(r+4,3.3)) if t+x<L-.3]
        t+=4.2;k+=1
    e+=[(TAIKO,33,92,.02,.6)];C(a,b,e,g,fi,fo)
def raat(a,b,g=.8,fi=.3,fo=.5,up=0):
    """Aarav: thandi raat, dheemi chaal, bass aur vibraphone"""
    d=D(45+up,'minor');L=b-a;st=.42;n=int(L/st);e=[];t=0;k=0
    while t<L-.3:r=(1,6,4,5)[k%4];l=min(3.36,L-t)+.1;e+=chord(WARM,d,(r+7,r+9,r+11),42,t,l);t+=3.36;k+=1
    for k in range(n):
        r=(1,6,4,5)[(k//8)%4]
        if k%8 in(0,3,6):e+=[(CB,d(r)-12,74,k*st,st*1.5),(PIZZ,d(r)-12,62,k*st,.3)]
        q={1:12,2:11,4:8,7:9}.get(k%8)
        if q:e+=[(VIB,d(q)+12,40,k*st+J(),1.2)]
        if k%8==4:e+=[(TIMP,45,44,k*st,.3)]
    C(a,b,e,g,fi,fo)
def masti(a,b,g=1.):
    """do din ka mazaa: tez, khush, lydian"""
    d=D(55,'lydian');L=b-a;st=.268;n=int(L/st);e=[];R=(1,1,5,5,6,6,4,5)
    M_=(8,None,10,8,12,None,10,None,9,None,11,9,13,12,10,None)
    for k in range(n):
        r=R[(k//8)%8];lift=k>n*.45
        if k%8 in(0,4):e+=[(PIZZ,d(r)-24,82,k*st,.3),(CB,d(r)-24,76,k*st,.35)]
        if k%2==1:e+=[(PIZZ,d(r+q),46,k*st,.2) for q in(2,4)]
        q=M_[k%16]
        if q:e+=[(VIB,d(q)+(12 if lift and k%32>15 else 0),56,k*st+J(),.5),(FLUTE,d(q)+12,44,k*st,.3)]
        if lift and k%8==0:e+=chord(STR,d,(r+7,r+9,r+11),44,k*st,st*7.5)
        if k%16==12:e+=[(HARP,d(r+7+j),46,k*st+j*.045,.8) for j in range(6)]
        if k%4==2:e+=[(TAIKO,55,46,k*st,.1)]
    C(a,b,e,g,.05,.05)
def purani(a,b,g=.8):
    """sau saal purani tasveer: music box aur ek akela violin"""
    d=D(50,'harm');L=b-a;e=[];t=0;k=0;st=.40;P=(5,8,7,5,6,8,5,4,3,5,8,7,9,8,7,5)
    while t<L-.4:e+=[(BOX,d(P[k%16])+12,54,t+J(),1.6)]+([(BOX,d((1,6,4,5)[(k//4)%4]),44,t,2.)] if k%4==0 else []);t+=st*(1.+.35*(k%8==7));k+=1
    for i,(q,t,l) in enumerate(((8,1.6,2.4),(7,4.,1.8),(5,5.8,3.),(6,9.,2.),(5,11.,2.6),(8,13.6,2.))):
        if t<L-1:e+=[(VLN,d(q),46,t,l)]
    e+=[(HALO,38,30,0,L),(CB,26,40,0,L)];C(a,b,e,g,.5,.6)
def ujala(a,b,g=1.,fi=.2,fo=.4):
    d=D(50,'lydian');L=b-a;C(a,b,chord(SLOW,d,(1,3,5,8),54,0,L)+chord(CHOIR,d,(5,8,10),44,.3,L)+[(HARP,d(q),52,.05+j*.09,1.6) for j,q in enumerate((1,3,5,8,10,12,15))]+[(CB,38,60,0,L)],g,fi,fo)
# ================= teen din pehle
dhun(77.3,85.2,.72,'lydian',.62,VIB,5,(1,4,5,1),(5,8,7,5,9,8,7,8,10,9,8,5),.3,.8,None,True,3.4,WARM)
halka(85.4,101.9,.60,0,'harm',.40,.4,.7)
dhun(103.8,121.2,.80,'harm',1.15,CEL,0,(1,6,4,2),(5,8,7,5,6,5,4,5,8,10,9,8),1.,.6,None,True,4.6)
halka(121.4,124.5,.45,0,'harm',.40,.1,.3,False)
dread(124.9,131.95,.62,'phryg',(1,2),3.5,0,.8,.3,CHOIR,False)
halka(132.55,138.62,.85,0,'harm',.27,.02,.03)                       # hansi, phir ek dum chup
lakeer(139.2,144.2,.45);hit(147.5,.75,36,1.0)
C(149.9,155.6,[(PIZZ,D(50,'phryg')(q)-12,54,.2+k*.55,.4) for k,q in enumerate((1,1,2,1,5,1,2,1,6,5))]+[(HALO,50,30,0,5.6)],.55,.2,.2)
lakeer(156.0,162.9,.50,26,(38,41))
dhun(163.75,166.2,.70,'harm',.62,VIB,0,(1,),(5,8,7,5),.1,.1,None,True,2.6);dread(166.35,169.5,.85,'phryg',(2,1),1.7,0,.1,.5,CHOIR,False)
# ghar, pehli photo
dhun(169.95,174.3,.70,'harm',.95,PIANO,0,(1,4),(5,8,7,5),.2,.4)
dread(174.8,180.45,.70,'phryg',(1,2),2.9,0,.3,.05);hit(180.52,.70,38,1.0,False)
halka(183.7,188.9,.52,0,'harm',.38,.2,.4)
daud(189.7,197.55,.80,'harm',.24,0,1.2,.04)
hit(200.44,1.05,38,1.4);dread(201.9,204.85,.90,'phryg',(1,2),1.5,1,.1,.04)
hit(205.02,1.15,38,1.3)
dread(206.9,214.4,.68,'harm',(1,4,2),2.6,0,.3,.2)
hit(219.42,1.05,40,1.5);ujala(223.7,226.2,1.05,.1,.12)
dread(226.5,231.75,.80,'phryg',(1,2),2.7,-2,.4,.06,CHOIR,False)
masti(232.5,262.38,1.)
# kaali parchhain
lakeer(262.55,268.6,.55);hit(267.62,.55,33,1.1)
dread(269.7,274.4,.52,'phryg',(1,),2.4,0,.6,.1)
for k,t in enumerate((275.78,277.26,278.75)):hit(t,.62+.14*k,36+k*2,.9,k>0)
dread(278.8,283.15,.85,'phryg',(2,3),2.2,1,.1,.04)
hit(286.36,.75,38,1.4);hit(288.2,1.25,38,1.2)
dhun(290.0,301.2,.58,'phryg',1.7,PIANO,0,(1,2),(5,8,7,5,6,5),1.,.25,None,False,5.6)
lakeer(305.2,307.6,.6,26,(38,39),.4,.03);hit(307.70,1.0,38,1.4)
C(309.2,312.25,chord(CHOIR,D(50,'phryg'),(1,2,5),54,0,3.1)+[(CB,26,74,0,3.1),(CELLO,38,64,0,3.1)],.95,.15,.05)
dhun(321.3,329.7,.82,'bhairav',1.15,CEL,0,(1,2),(5,8,7,5,6,8),.5,.5,HALO,True,4.2,CHOIR)
daud(330.5,337.2,.92,'phryg',.22,0,.3,.03)
dread(338.05,341.3,.85,'phryg',(1,2),1.7,-2,.3,.03,CHOIR,False);hit(341.40,1.1,38,1.6)
mandir(343.8,353.6,.82,0,.6,.10,False);hit(354.56,1.25,38,1.5)
dread(356.25,360.2,.74,'phryg',(1,2),2.,0,.2,.04);hit(360.35,1.05,40,1.2)
daud(361.95,366.3,1.0,'phryg',.17,1,.05,.02)
mandir(371.2,384.1,.95)
dhun(384.75,387.95,.75,'harm',.8,VLN,0,(6,5),(8,7,5,4),.2,.05,None,False,1.6);hit(388.02,1.2,36,2.4)
# ================= dukaan band
daud(392.7,397.35,.70,'harm',.21,0,.1,.10,False);lakeer(397.5,400.9,.55,26,(38,39),.2,.4)
halka(401.4,411.45,.50,0,'harm',.40,.2,.04)
C(413.72,414.74,chord(TREM,D(50,'phryg'),(1,2,8,9),70,0,1.)+[(TIMP,38,44+6*k,k*.08,.08) for k in range(12)],1.1,.05,.02);hit(414.75,1.25,38,1.3)
dhun(417.95,425.3,.55,'phryg',1.55,CEL,0,(1,2),(5,8,7,5),.8,.6,None,False,3.8,HALO)
dread(425.95,430.75,.66,'phryg',(1,2),2.4,0,.5,.03);hit(431.72,1.0,38,1.)
dhun(432.6,441.3,.66,'harm',1.2,PIANO,0,(1,4),(5,8,7,5,6,5),.3,.5)
C(441.9,445.2,chord(WARM,D(50,'lydian'),(1,3,5,8),52,0,3.4)+[(HARP,D(50,'lydian')(q)+12,44,.2+.3*k,1.4) for k,q in enumerate((5,8,10,9,8))],.70,.4,.12)
hit(449.36,1.1,38,1.4)
daud(451.15,456.4,.82,'phryg',.24,0,.2,.03);lakeer(456.55,458.0,.5,26,(38,39),.2,.4)
dhun(458.25,463.55,1.0,'harm',.92,PIANO,0,(1,6),(5,8,7,5,8),.15,.4,CEL,True,3.0)
lakeer(463.7,467.1,.50,26,(38,39),.4,.1);dread(469.0,474.3,.82,'phryg',(1,2),2.1,0,.3,.03);hit(474.42,1.0,36,1.2)
lakeer(478.0,482.1,.65,26,(38,39),1.4,.03);hit(482.25,1.35,38,1.7)
lakeer(484.2,487.0,.45,25,(37,38),.5,.2)
dread(490.3,497.3,.80,'phryg',(1,2,3),2.4,0,.4,.10)
C(497.6,501.0,[(PIANO,D(50,'harm')(q)+12,48,t,2.2) for q,t in((5,.2),(8,1.0),(7,2.4))]+[(HALO,38,30,0,3.4)],.55,.3,.4)
hit(507.2,.70,36,1.2)
daud(511.8,517.0,.80,'phryg',.255,0,.3,.05)
C(524.3,529.25,chord(TREM,D(50,'phryg'),(1,5),44,0,1.7)+chord(TREM,D(50,'phryg'),(2,6),56,1.6,1.7)+chord(TREM,D(50,'phryg'),(3,7),68,3.2,1.8)+[(CB,26,66,0,1.7),(CB,27,70,1.6,1.7),(CB,29,78,3.2,1.8)]+[(TIMP,38,34+3*k,2.0+k*.1,.1) for k in range(30)],1.0,.4,.012)
lakeer(533.9,535.2,.4,26,(38,39),.5,.1)
C(538.3,545.2,chord(CHOIR,D(50,'phryg'),(1,5),44,0,3.4)+chord(CHOIR,D(50,'phryg'),(2,5),46,3.4,3.4)+[(CB,26,62,0,6.9)]+[(TAIKO,33,70,k*1.15,.3) for k in range(6)],.62,.5,.4)
purani(545.6,561.7,.85)
dhun(562.3,568.9,.82,'harm',.95,VLN,0,(6,4,5),(8,7,5,6,8,9),.3,.05,None,True,2.3);hit(569.0,.95,38,2.0)
dread(571.7,576.5,.70,'phryg',(1,2),2.4,0,.4,.1);C(576.65,580.3,chord(CHOIR,D(50,'phryg'),(1,2,5),50,0,3.7)+[(CB,26,72,0,3.7)],.80,.3,.08)
hit(582.92,1.05,38,1.6)
lakeer(585.2,587.4,.45);C(587.5,590.55,chord(TREM,D(50,'phryg'),(1,2,8),54,0,3.)+[(TIMP,38,36+3*k,k*.1,.1) for k in range(30)]+[(CB,27,74,0,3.)],1.05,.3,.012)
# ================= Aarav
raat(590.65,597.7,.85);daud(597.8,600.8,.88,'minor',.21,-5,.05,.12);raat(600.9,607.9,.80);hit(608.1,1.0,40,1.2,False)
raat(609.8,614.0,.72,.2,.25);raat(618.95,624.1,.70,.2,.06);raat(627.6,633.0,.85,.3,.1,1);C(633.1,635.6,chord(CHOIR,D(45,'phryg'),(1,5,8),56,0,2.4)+[(CB,33,80,0,2.4),(HIT,33,90,1.75,.7),(TAIKO,33,112,1.75,.5)],1.0,.1,.3)
# ================= raaz
dhun(636.1,645.2,.62,'harm',1.3,PIANO,0,(1,6),(5,8,7,5,6,5),.5,.3)
dread(645.55,648.65,.72,'phryg',(1,2),1.6,0,.3,.03);hit(648.78,1.05,36,1.4);dread(650.2,653.2,.80,'phryg',(2,3),1.5,1,.2,.05,CHOIR,False)
C(653.3,656.1,chord(STR,D(50,'phryg'),(1,5,8),56,0,1.3)+chord(STR,D(50,'phryg'),(2,6,9),62,1.3,1.4)+[(CB,26,74,0,1.3),(CB,27,78,1.3,1.4)],.95,.1,.04)
hit(657.18,1.25,38,1.7)
hit(665.95,1.15,36,1.0)
mandir(668.9,675.9,1.0,0,.3,.4);dread(676.3,683.3,.78,'bhairav',(1,2),2.4,0,.3,.2,CHOIR)
mandir(685.4,690.2,1.05,1,.15,.04,False);hit(690.36,1.2,36,1.8)
C(692.6,700.15,[(BOX,D(50,'harm')(q)+12,50,.3+k*.62,1.5) for k,q in enumerate((5,8,7,5,6,5,4,5,8,7,9))]+chord(TREM,D(50,'phryg'),(1,2),40,0,3.8)+chord(TREM,D(50,'phryg'),(1,2,8),60,3.8,3.8)+[(CB,26,60,0,3.8),(CB,27,72,3.8,3.8)],.88,.6,.012)
lakeer(707.7,712.7,.42,26,(38,39),1.2,.1);hit(712.96,.85,33,1.4)
lakeer(718.4,722.2,.55,25,(37,38),.8,.02);hit(722.38,1.35,38,2.0)
# ================= anjaan jagah
mandir(724.8,734.6,1.08,0,.8,.10);C(735.0,742.4,chord(CHOIR,D(45,'bhairav'),(1,3,5,8),62,0,3.2)+chord(CHOIR,D(45,'bhairav'),(2,4,6,9),68,3.2,4.2)+[(CB,33,82,0,3.2),(CB,34,88,3.2,4.2),(TAIKO,33,112,.02,.6),(TAIKO,33,120,3.25,.6),(HIT,33,92,3.25,1.)],1.15,.1,.5)
dhun(742.75,757.3,.95,'harm',.9,PIANO,0,(1,6,4,5),(5,8,7,5,6,8,9,8,10,9,8,5),.3,.15,CEL,True,3.6)
C(757.6,761.3,chord(TREM,D(50,'phryg'),(1,2,8),56,0,3.7)+chord(CHOIR,D(50,'phryg'),(1,5),52,0,3.7)+[(CB,26,74,0,3.7)]+[(TIMP,38,34+3*k,.7+k*.1,.1) for k in range(29)],1.05,.3,.012)
hit(761.20,1.35,36,.9)
d=D(50,'harm');C(762.3,769.8,chord(SLOW,d,(1,5,8),50,.2,7)+chord(CHOIR,d,(1,5),44,1.2,6)+[(CB,26,64,.2,7)]+[(CEL,d(q)+12,54,t,2.) for q,t in((5,.5),(8,1.3),(7,2.1),(5,2.9),(1,4.2))]+[(HARP,d(q),50,t,2.) for q,t in((1,.5),(5,.9),(8,1.3),(10,2.1),(8,2.9),(1,4.2))],.95,.2,2.0)
y=OUT[:,:int(END*SR)];wavfile.write('snd/music.wav',SR,(np.tanh(y*1.4).T/1.4*32767).astype(np.int16));print('gaana',np.abs(y).max(),y.shape[1]/SR)
