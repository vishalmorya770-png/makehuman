import json,sys;sys.path.insert(0,'/home/claude/ba')
from snd import *
import farm
farm.E='/home/claude/ba/e4';farm.S1=29.07
from farm import end
F32=np.float32
SC=[f's{i}' for i in range(1,13)];OFF={};t=0
for s in SC:OFF[s]=t;t+=round(end(s)*24)/24
TOT=t
class MX(Mix):
    def __init__(s,d):s.d=d;n_=int(d*SR)+SR;s.v=np.zeros((n_,2),F32);s.x=np.zeros((n_,2),F32);s.m=np.zeros((n_,2),F32)
M=MX(TOT);v,x,m=M.v,M.x,M.m
D={s:json.load(open(f'e4/{s}.json')) for s in SC};ST={s:json.load(open(f'e4/{s}_steps.json')) for s in SC}
_,fx=W.read('v/FX.wav');fx=fx.astype(float)/32768;fx=fx if fx.ndim==1 else fx.mean(1)
def cut(a,b,k=1.,g=1.):
    y=fx[int(a*SR):int(b*SR)].copy();q=int(.01*SR);y[:q]*=np.linspace(0,1,q);y[-q*3:]*=np.linspace(1,0,q*3)
    if k!=1:y=np.interp(np.arange(0,len(y)-1,k),np.arange(len(y)),y)
    y=hp(y,90);return y*(g*.11/(np.sqrt((y[np.abs(y)>.01]**2).mean())+1e-6))
def laugh(i,k=1.,g=1.):return cut(*[(0,1.95),(2.38,4.42),(4.88,7.25),(7.78,9.85),(10.15,12.3)][i],k,g)
def cough_(i,k=1.,g=1.):return cut(*[(17.28,17.62),(17.95,18.22),(18.42,18.75),(19.7,20.02),(38.2,38.75),(39.35,39.95),(42.1,42.72),(44.35,44.95)][i],k,g)
def sniff_(g=1.):return cut(15.02,15.24,.95,g)
def sigh(k=1,g=1.):return cut(24.85,25.45,k,g)
def sob(k=1,g=1.):return cut(22.5,23.32,k,g)
def gasp(k=1,g=1.):return cut(20.68,20.98,k,g)
# ---- tuned things
def pluck(f,d=1.6,b=.5):
    t=T(d);return n(sum(np.sin(2*np.pi*f*h*t*(1+.0004*h*h))*np.exp(-t*(2.2+1.7*h))/h**(1.2-b*.3) for h in range(1,8)))*gate(d,.002,.2)
def flute(f,d,vb=5.2):
    t=T(d);e=np.minimum(1,t/.09)*np.clip((d-t)/.16,0,1);ph=2*np.pi*f*t+.055*f/40*np.sin(2*np.pi*vb*t)*np.clip(t/.5,0,1)*3;return (np.sin(ph)+.22*np.sin(2*ph)+.06*np.sin(3*ph)+.05*bp(N(d),f*.9,f*3))*e*.8
def pad(d,fs,a=.8,r=1.2,br=1500):
    y=strings(d,fs);return lp(y,br)*np.clip(T(d)/a,0,1)*np.clip((d-T(d))/r,0,1)
def bell(d,f=(1318,1046)):
    y=np.zeros(int(d*SR));q=0;t=T(d);y=n(np.sin(2*np.pi*2100*t)+.6*np.sin(2*np.pi*2790*t)+.3*np.sin(2*np.pi*5300*t))*(.55+.45*np.sign(np.sin(2*np.pi*22*t)));return y*gate(d,.004,.12)
def phone(d):
    t=T(d);return n(np.sin(2*np.pi*165*t)*(1+.6*np.sign(np.sin(2*np.pi*165*t)))+.35*bp(N(d),300,1500))*gate(d,.02,.04)
def knock(k=1.):
    d=.22;t=T(d);return n(np.sin(2*np.pi*118*k*t*(1-.8*t))*np.exp(-t/.035)+.6*bp(N(d),300,1600)*np.exp(-t/.012))
def rattle(d=.35):
    y=np.zeros(int(d*SR));
    for i in range(9):
        a=int(R.random()*.8*d*SR);z=knock(1.6+R.random())[:len(y)-a];y[a:a+len(z)]+=z*R.uniform(.3,1)
    return n(y)
def glass():
    d=1.8;y=np.zeros(int(d*SR));t=T(.25);z=n(hp(N(.25),1800)*np.exp(-t/.05));y[:len(z)]+=z*1.0
    for i in range(70):
        a=int(min(1.5,R.exponential(.32))*SR);q=T(.3);f=R.uniform(2200,7800);z=(np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.47*q))*np.exp(-q/R.uniform(.02,.07))*R.uniform(.08,.45);z=z[:len(y)-a];y[a:a+len(z)]+=z
    return n(y)
def wind(d):
    y=lp(N(d),700);t=T(d);return n(y*(.6+.4*np.sin(2*np.pi*.23*t+1))+.4*bp(N(d),500,1400)*(.5+.5*np.sin(2*np.pi*.37*t)))
def tape(d=.4):
    t=T(d);y=np.zeros(int(d*SR));x_=0
    while x_<d-.002:y[int(x_*SR)]=R.uniform(.4,1);x_+=R.uniform(.0018,.006)
    return n(bp(y,900,6500)*gate(d,.02,.03)+.05*hp(N(d),4000)*gate(d,.02,.03))
def metal(f=900):
    d=.5;t=T(d);return n(sum(np.sin(2*np.pi*f*r*t)*np.exp(-t/(.10/r)) for r in(1,2.32,3.9,5.1))+.5*hp(N(d),2500)*np.exp(-t/.006))
def click():
    d=.12;t=T(d);return n(metal(1400)[:int(d*SR)]*.4+np.sin(2*np.pi*190*t)*np.exp(-t/.018)+hp(N(d),2000)*np.exp(-t/.003))
def switch():
    d=.08;t=T(d);return n(hp(N(d),1500)*np.exp(-t/.0025)+.6*np.sin(2*np.pi*820*t)*np.exp(-t/.006))
def fridge(d):
    t=T(d);return n(np.sin(2*np.pi*50*t)+.5*np.sin(2*np.pi*100*t+.4)+.25*np.sin(2*np.pi*150*t)+.15*lp(N(d),400))*gate(d,.5,.3)
def fan(d):
    t=T(d);f=np.clip(t/2.2,0,1)*3.4;ph=2*np.pi*np.cumsum(f)/SR*3;return n(lp(N(d),900)*(.55+.45*np.sin(ph)))*np.clip(t/1.5,0,1)*gate(d,.1,.25)
def hum(d):
    # a man humming out of tune: nasal, slightly wandering
    notes=[(196,.34),(220,.30),(247,.55),(220,.28),(196,.30),(174,.62),(196,.30),(262,.34),(247,.30),(208,.70)];y=np.zeros(int(d*SR));p=0
    while p<d-.2:
        for f,l in notes:
            if p>=d-.12:break
            l2=min(l,d-p);t=T(l2);f=f*.62*(1+R.uniform(-.018,.018));ph=2*np.pi*f*t+.25*np.sin(2*np.pi*5*t);s=sum(np.sin(h*ph)/h**1.1 for h in range(1,12));s=lp(s,420,3)+.18*bp(s,900,1300);e=np.clip(t/.05,0,1)*np.clip((l2-t)/.07,0,1);i=int(p*SR);s=s*e;y[i:i+len(s)]+=s[:len(y)-i];p+=l*.98
    return n(y)
def spoon():return metal(R.uniform(2300,3000))[:int(.2*SR)]
def tick2(k):return tick(k)
def tvv(y):return np.tanh(bp(y,350,4200,3)*5)*.30
def P(b,s,tt,y,g=1.,pan=0,wet=0.):M.put(b,OFF[s]+tt,np.asarray(y,F32) if not isinstance(y,np.ndarray) else y,g,pan,wet)
def mk(s,k):return D[s]['m'][k]
def ln(s,i):return D[s]['L'][i]['t']
def le(s,i):return D[s]['L'][i]['t']+D[s]['L'][i]['d']
# ================= VOICES
LG={('s2',11):1.12,('s3',30-24):1.1}
PAN={'P':.10,'M':-.10,'A':.14,'K':-.04,'D':-.02,'B':.05,'R':.05,'T':.12}
SM=[[1.56,2.45,1.0],[2.55,3.30,.75],[5.5,6.5,1.0],[6.5,26.22,19.72],[26.22,26.30,.9],[26.30,32.0,5.7]]
def fwd(t):
    o=0
    for a,b,d in SM:
        if a<=t<b:return o+(t-a)*d/(b-a)
        o+=d
    return None
D['s1']['L']=[dict(l,t=fwd(l['t']),d=l['b']-l['a'],file=l['f'],i=-1,t0=l['t']) for l in D['s1']['L']]
SOFT={'s11':1.0}
for s in SC:
    for i,l in enumerate(D[s]['L']):
        y=line(l['file'],l['a'],l['b']);g=1.;w=l['w'];wet=.22;k0=l.get('t0')
        if s=='s1':
            g={7.62:1.25,29.45:1.15,29.6:1.05,12.3:1.35,16.0:1.2,23.75:1.15,28.35:1.15}.get(k0,1.)
            if k0 in(21.25,24.75):y=lp(y,1500,3)*1.5
        if w=='K':y=np.interp(np.arange(0,len(y)-1,1.035),np.arange(len(y)),y)
        if w=='T':y=tvv(y);g=1.9;wet=.6
        if s=='s8':
            # through the door
            t_=T(len(y)/SR)[:len(y)];mu=lp(y,900,3)*1.05;full=y
            if i==0:c=np.clip((t_-1.25)/.12,0,1)*np.clip((2.35-t_)/.12,0,1);y=full*(1-c)+mu*c;g=1.2
            if i==4:c=np.clip((t_-1.9)/.12,0,1);y=full*(1-c)+mu*c;g=1.2
        if s=='s12' and w=='B':y=lp(y,1300,3)*1.35;wet=.5
        if s in('s8','s9') and w in'BMPAKD':wet=.45 if (s=='s9' or w=='B') else .22
        P(v,s,l['t'],y,g*LG.get((s,i),1.),PAN[w]*(0 if s=='s1' and l['t']<5.5 else 1),wet)
# ================= GAS, CLOCK, STEPS over the whole film
h=hiss(OFF['s8']+1,3);tt=np.arange(len(h))/SR
pts=[(0,0),(fwd(2.05),0),(fwd(2.35),.17),(1.73,.30),(1.77,.030),(3.65,.030),(fwd(12.8),.026),(fwd(13.4),.055),(fwd(14.5),.09),(fwd(14.62),.17),(fwd(15.8),.17),(fwd(15.95),.055),(fwd(16.6),.028),(fwd(18.6),.015),(fwd(26.15),.014),(fwd(26.25),.022),(OFF['s1']+28.2,.02)]
def o(s,a,b):pts.append((OFF[s]+a,b))
o('s2',.0,.028);o('s2',mk('s2','clock'),.036);o('s2',mk('s2','beat'),.030);o('s2',mk('s2','sil')+.1,.045);o('s2',ln('s2',11),.028)
o('s3',0,.022);o('s3',mk('s3','smash'),.020);o('s3',mk('s3','air')+.2,.012);o('s3',mk('s3','hiss')-.3,.014);o('s3',mk('s3','hiss')+.2,.10);o('s3',mk('s3','hiss')+1.2,.09);o('s3',ln('s3',18)+.5,.03);o('s3',ln('s3',18)+1.8,.05);o('s3',ln('s3',18)+3.4,.12);o('s3',ln('s3',19),.028);o('s3',58,.03)
o('s4',.0,.085);o('s4',.9,.075);o('s4',mk('s4','tight'),.085);o('s4',mk('s4','turn'),.09);o('s4',mk('s4','rise'),.09);o('s4',mk('s4','rise')+2.6,.19);o('s4',mk('s4','rise')+4.4,.19);o('s4',ln('s4',9)-.1,.07);o('s4',mk('s4','stare'),.075);o('s4',mk('s4','stare')+1.0,.15);o('s4',mk('s4','stare')+1.8,.07)
o('s5',0,.022);o('s5',mk('s5','tick'),.024);o('s5',48,.022);o('s6',0,.022);o('s6',29,.024)
o('s7',0,.026);o('s7',mk('s7','go')+.2,.03);o('s7',mk('s7','go')+1.5,.08);o('s7',mk('s7','feel'),.10);o('s7',mk('s7','up'),.10);o('s7',mk('s7','knob'),.20);o('s7',mk('s7','off')-.7,.20);o('s7',mk('s7','off')+.03,.13);o('s7',mk('s7','off')+.09,0);o('s7',33,0)
pts.sort();env_=np.interp(tt,[p[0] for p in pts],[p[1] for p in pts]);k=len(h);x[:k]+=np.stack([h*env_*1.02,h*env_*.98],1).astype(F32)
rm=lp(N(20),260);rm=n(rm)*.010
for i in range(int(TOT/19)+1):M.put(x,i*19,rm*gate(20,.5,.5)[:len(rm)],1)
def ticks(s,a,b,g):
    k=0
    for q in np.arange(np.ceil(a),b,1.):P(x,s,q,tick(int(q)),g if not callable(g) else g(q),.15,.35)
ticks('s1',1.8,3.7,.20);ticks('s1',fwd(12.8),fwd(14.5),.16);ticks('s1',fwd(25.95),fwd(27.6),.17);ticks('s1',27.2,29.0,.12)
for s,a,b,g in(('s2',0,34.8,.07),('s2',mk('s2','clock'),mk('s2','clock')+1.5,.24),('s2',mk('s2','still'),mk('s2','still')+1,.14),('s2',mk('s2','sil'),mk('s2','sil')+1.7,.20),('s3',3,20,.04),('s5',mk('s5','stop'),mk('s5','stop')+2,.12),('s5',mk('s5','tick'),mk('s5','tick')+2.9,.26),('s5',30.6,48,.05),('s6',4,29,.05),('s7',mk('s7','off')+.4,mk('s7','specs')+5.5,.09),('s8',mk('s8','clock'),mk('s8','clock')+1.1,.30),('s8',mk('s8','wrap'),mk('s8','hand'),.10),('s9',mk('s9','home'),mk('s9','sil')+.9,.22),('s11',mk('s11','long'),mk('s11','long')+3.4,.07),('s11',mk('s11','four'),mk('s11','four')+2.8,.07)):ticks(s,a,b,g)
KIN={'maa':1,'dadi':1,'pinky':0,'ankur':0,'papa':0,'mama':0,'mistri':0}
for s in SC:
    for i,q in enumerate(ST[s]):
        t_=q['t']
        if s=='s1':
            t_=fwd(q['t'])
            if t_ is None or t_<1.6:continue
        if q.get('gone'):continue
        a=.27 if q['run'] else .15;a*=.45 if q.get('soft') else 1;a*={'pinky':.6,'dadi':.6,'papa':1.15,'mama':1.25}.get(q['n'],1.)
        P(x,s,t_,step(q['run'],KIN[q['n']],i),a,float(np.clip(q['x']/5,-.5,.5)),.35 if s in('s8','s9') else .22)
# ================= SCENE 1
def S1(b,t0,y,g,pan=0,wet=0):
    q=fwd(t0)
    if q is not None:P(b,'s1',q,y,g,pan,wet)
P(x,'s1',0,boil(1.35)[int(.75*SR):],.42,0,.1);P(x,'s1',0,n(lp(N(1.25),700)*gate(1.25,.02,.1)),.10);S1(x,1.57,sizzle(1.0),.36,0,.15);S1(x,1.98,n(lp(N(.25),500)*env(.25,.01,.06)),.35)
P(x,'s1',1.84,cough_(0,1.,.75),1,.1,.25);P(x,'s1',2.16,cough_(1,1.,.65),1,.1,.25);S1(x,5.2,cough_(2,1.,.6),1,.1,.25)
for c,gn in((6.6,.05),(7.60,.09),(9.5,.08),(10.4,.05),(17.0,.05),(17.7,.05),(18.4,.05),(19.62,.09),(19.95,.08),(20.3,.08),(20.6,.07),(23.75,.05),(29.55,.10)):S1(x,c,bangle(),gn,-.1,.25)
S1(x,6.55,cloth(.6),.06);S1(x,7.40,whoosh(.24),.22);S1(x,7.56,slap(),.50,0,.2);S1(x,7.60,gasp(1.,.7),1,0,.2);S1(x,9.42,whoosh(.28),.22);S1(x,10.25,whoosh(.25),.14)
for c in(13.10,13.53):S1(x,c,sniff_(.9),1,0,.1)
S1(x,14.12,sniff_(1.1),1,0,.1);S1(x,16.43,whoosh(.35,200,1800),.18);S1(x,19.65,cloth(1.25),.34,0,.1);S1(x,21.4,cloth(.5),.20);S1(x,22.85,cloth(.45),.18);S1(x,25.3,cloth(.5),.13);S1(x,27.32,cloth(.34),.30);S1(x,28.15,cloth(.45),.34);S1(x,28.16,creak(),.20);S1(x,28.18,whoosh(.35),.22);S1(x,26.66,slap(),.24,-.2,.2);S1(x,27.80,tink(),.16,0,.3);S1(x,28.95,whoosh(.38),.24);S1(x,29.52,slap(),.45,0,.2);S1(x,29.3,creak(),.12)
P(m,'s1',0,riser(.72),.20);P(m,'s1',.74,hit(42,1.4),.60);P(m,'s1',.76,n(strings(1.1,[220,233.1,311]))*env(1.1,.01,.4),.13,0,.3);P(m,'s1',.8,drone(2.9,[49,73.4])*gate(2.9,.3,.3),.20);P(m,'s1',2.55,riser(1.24),.22);S1(m,7.56,hit(50),.62);S1(m,7.56,n(strings(1.3,[466,494,740]))*env(1.3,.01,.35),.17,0,.3)
S1(m,12.7,drone(4.0,[49,73.4])*gate(4.0,.8,.3),.18)
for q in(13.0,13.95,14.8,15.55):S1(m,q,heart(),.36)
S1(m,14.62,strings(1.75,[277,293.7],7)*gate(1.75,.9,.15),.09,0,.3);S1(m,15.96,hit(41),.34)
RUN=[110,110,130.8,110,146.8,130.8,110,103.8]
def run(s,a,b,g=.17,k=1.,dt=.2175):
    for i,q in enumerate(np.arange(a,b,dt)):P(m,s,q,pizz(RUN[i%8]*k,.35),g*(1+.25*(i%4==0)),(-1)**i*.2,.2)
def duo(s,t_,fs=(196,185),g=.13,dt=.17):
    for i,f in enumerate(fs):P(m,s,t_+i*dt,pizz(f,.7),g,0,.3)
def wah(s,t_,g=.18):duo(s,t_,(164.8,155.6,146.8,110),g,.26)
run('s1',fwd(16.45),fwd(19.7));S1(m,19.7,hit(46,.8),.25);duo('s1',fwd(22.95));wah('s1',fwd(26.33));S1(m,28.19,hit(55,.8),.42);S1(m,28.6,riser(.92),.20);S1(m,29.50,hit(48),.62);S1(m,29.50,n(strings(1.3,[440,466,698]))*env(1.3,.01,.35),.17,0,.3);S1(m,30.3,drone(1.7,[49,73.4])*gate(1.7,.5,.4),.18);S1(m,30.85,heart(),.33)
def tense(s,a,b,g=.12,fs=(49,73.4)):P(m,s,a,drone(b-a,fs)*gate(b-a,min(1.2,(b-a)/3),min(1.,(b-a)/3)),g)
def hearts(s,a,b,dt=.95,g=.32):
    for q in np.arange(a,b,dt):P(m,s,q,heart(),g)
# ================= SCENE 2
tense('s2',mk('s2','clock')-.2,mk('s2','beat'),.15);hearts('s2',ln('s2',3)+2.2,mk('s2','beat')-.2);P(m,'s2',le('s2',3)-.45,hit(42),.30);duo('s2',mk('s2','look')+.15,(220,208),.13);duo('s2',le('s2',5)+.05,(196,147),.12);duo('s2',le('s2',8)+.02,(146.8,138.6),.13);wah('s2',le('s2',10)-.05,.13);P(m,'s2',mk('s2','sil')+.25,hit(40),.24);run('s2',ln('s2',12)-.2,34.9,.13);P(x,'s2',le('s2',12)-.4,cloth(.5),.08)
# ================= SCENE 3
for q in(.25,.87,1.49,2.05):P(x,'s3',q+.12,rattle(.3),.34,0,.2);P(x,'s3',q+.1,creak(),.12,0,.2)
hk=mk('s3','thak');P(x,'s3',hk-.02,metal(620),.50,0,.25);P(x,'s3',hk,knock(.8),.55,0,.3);P(x,'s3',hk+.06,whoosh(.25),.15);P(m,'s3',0,riser(2.28),.15);P(m,'s3',hk,hit(60,.6),.30);wah('s3',hk+.42,.14)
run('s3',0.1,2.2,.10);duo('s3',le('s3',2)+.02,(208,196),.12);duo('s3',le('s3',4)+.02,(147,139),.13)
for i,(f,a) in enumerate(((293.7,0),(370,.22),(440,.44))):P(m,'s3',mk('s3','soft')+.05+a,pluck(f),.10,0,.4)
duo('s3',mk('s3','soft')+.78,(155.6,),.15);run('s3',mk('s3','run')-.1,mk('s3','curtain')+.3,.15);P(m,'s3',mk('s3','curtain')+.42,hit(44),.30);duo('s3',mk('s3','curtain')+.9,(174.6,164.8),.12);duo('s3',le('s3',11)+.02,(196,185),.12)
for q in np.arange(mk('s3','tape')+.1,ln('s3',13)-.2,.85):P(x,'s3',q,tape(.28),.13,-.1,.1)
run('s3',mk('s3','belan')-.5,ln('s3',14),.15,1.122);P(x,'s3',mk('s3','smash')+.18,whoosh(.32),.34);HT=mk('s3','smash')+.46;P(m,'s3',mk('s3','smash')-.6,riser(1.05),.20);P(x,'s3',HT,glass(),.85,0,.3);P(x,'s3',HT,knock(.9),.6,0,.3);P(m,'s3',HT,hit(46),.6)
P(x,'s3',HT+.1,wind(14)*gate(14,.4,3),.17);P(x,'s3',mk('s3','air')+.45,sigh(1.,.45),1,-.1,.15);P(x,'s3',mk('s3','air')+.6,sigh(.72,.45),1,.15,.15)
for i,f in enumerate((293.7,349.2,440,587.3)):P(m,'s3',mk('s3','air')+.35+i*.36,pluck(f),.11,0,.4)
P(m,'s3',mk('s3','hiss')+.1,hit(41),.34);tense('s3',mk('s3','hiss')+.1,ln('s3',19)-.1,.17);duo('s3',le('s3',22)+.03,(147,139),.12);wah('s3',le('s3',24)-.05,.13);P(m,'s3',mk('s3','key')+.1,drone(2.1,[55,82.4])*gate(2.1,.5,.4),.14)
# ================= SCENE 4
tense('s4',0,9.5,.12,(46.2,69.3));duo('s4',le('s4',3)+.02,(139,131),.13);P(m,'s4',mk('s4','tight')+.1,pad(2.3,[146.8,174.6,220]),.07,0,.4);P(x,'s4',mk('s4','tight')+.1,cloth(.7),.10);P(x,'s4',ln('s4',5),step(False,1,0),.1)
for q in np.arange(mk('s4','turn')+.05,mk('s4','cloth')-.4,.30):P(x,'s4',q,metal(1500+200*R.random())[:int(.09*SR)],.13,0,.15)
duo('s4',le('s4',8)+.02,(147,139),.13);P(x,'s4',mk('s4','cloth')+.1,cloth(1.3),.26,0,.1);r0=mk('s4','rise');P(m,'s4',r0+.2,strings(4.3,[110,116.5],0)*np.clip(T(4.3)/3.2,0,1)*gate(4.3,.1,.25),.13,0,.4);hearts('s4',r0+1.2,r0+4.4,.9,.40);P(m,'s4',r0+3.2,hit(38),.42);run('s4',ln('s4',10)-.1,le('s4',12),.11);P(m,'s4',mk('s4','stare')+.95,hit(40),.26);tense('s4',mk('s4','stare')+.2,34.9,.16);P(m,'s4',le('s4',13)-.1,hit(44),.34)
# ================= SCENE 5
P(x,'s5',.35,cloth(.35),.10);P(x,'s5',.62,rattle(.3),.10);P(m,'s5',0,riser(2.35),.17);P(m,'s5',2.38,hit(48),.45);run('s5',.9,2.4,.12);tense('s5',2.6,mk('s5','stop'),.09);P(m,'s5',mk('s5','stop')+.35,hit(38),.22)
P(m,'s5',ln('s5',8)+2.2,pad(8.5,[146.8,174.6,220],1.8,2.4,1100),.075,0,.5)
def theme(s,a,g=.10,dt=.52,oc=1.,ns=(0,1,2,3,4,5,6,7)):
    # our own little tune: D  F# A  B  A  F# E  D
    f=[293.7,370,440,493.9,440,370,329.6,293.7,392,493.9,587.3,554.4,493.9,440];d=[1,1,1.5,.5,1,1,1,2.2,1,1,1.5,.5,1,2.4];p=a
    for i in ns:P(m,s,p,pluck(f[i]*oc,2.2),g,(-1)**i*.12,.5);p+=dt*d[i]
    return p
theme('s5',mk('s5','take')+.2,.09,.50,.5);P(x,'s5',mk('s5','take')+1.75,cloth(.4),.12);P(m,'s5',mk('s5','pocket')-1.8,pad(5.0,[146.8,185,220],1.4,1.6,1000),.07,0,.5);P(x,'s5',mk('s5','pocket')+1.5,cloth(.35),.12)
# ================= SCENE 6
for q in(.0,1.05,2.10,3.15):P(x,'s6',q+.02,phone(.60),.30 if q<3 else .30,.12,.2)
P(m,'s6',0.02,hit(50,.7),.45);tense('s6',.2,4.6,.15);P(m,'s6',mk('s6','name')+1.75,pizz(147,.7),.10,0,.3);duo('s6',le('s6',2)+.02,(294,370),.09,.13);P(m,'s6',mk('s6','bell')+.05,hit(43),.38);tense('s6',mk('s6','bell'),mk('s6','bell')+1.6,.16);P(x,'s6',mk('s6','relief')+.05,sigh(1.,.5),1,-.1,.15);P(x,'s6',mk('s6','relief')+.18,laugh(0,.80,.55),1,.12,.2);P(x,'s6',mk('s6','relief')+.30,laugh(0,1.,.45)[:int(.9*SR)],1,-.12,.2)
P(m,'s6',ln('s6',6)-.05,hit(40),.34);P(m,'s6',le('s6',8)-1.6,strings(1.9,[233,246.9],7)*gate(1.9,1.2,.2),.08,0,.3);wah('s6',le('s6',10)-.02,.15);Z=mk('s6','steps');hm=lp(hum(2.9),800,3);P(x,'s6',Z-.15,hm*np.linspace(.35,1,len(hm)),.17,.2,.8);
for i,q in enumerate(np.arange(Z+.05,29.4,.52)):P(x,'s6',q,lp(step(False,0,i),500),.14+.03*i,.2,.8)
P(m,'s6',Z+.35,hit(43),.34);tense('s6',Z+.3,29.4,.2)
# ================= SCENE 7
F0=mk('s7','fan');run('s7',F0-.1,mk('s7','go')+.4,.14,1.0,.2075)
for i,q in enumerate(np.arange(F0,mk('s7','go')+.6,.8727/2)):P(x,'s7',q,n(lp(whoosh(.38,120,900),1200)),.30,(-1)**i*.25,.15);P(x,'s7',q,cloth(.3),.08)
P(m,'s7',mk('s7','go')+.5,drone(9.2,[49,73.4])*gate(9.2,2,.12),.15);hearts('s7',mk('s7','feel')+.6,mk('s7','off')-.5,1.0,.34);P(m,'s7',mk('s7','up')+.2,strings(4.2,[220,233.1],0)*np.clip(T(4.2)/4,0,1)**1.5*gate(4.2,.1,.08),.12,0,.4);P(x,'s7',mk('s7','off')-.72,metal(1300)[:int(.12*SR)],.12,0,.1);P(x,'s7',mk('s7','off')+.02,click(),.34,0,.15)
P(x,'s7',mk('s7','off')+1.5,sigh(.72,.35),1,0,.1);P(m,'s7',mk('s7','specs')+1.4,pad(7.5,[110,146.8,174.6],2.2,2.2,900),.085,0,.5);P(m,'s7',mk('s7','specs')+1.75,pluck(293.7),.12,0,.5);P(m,'s7',mk('s7','specs')+2.6,pluck(349.2),.10,0,.5);P(m,'s7',mk('s7','specs')+3.4,pluck(220),.11,0,.5);P(x,'s7',mk('s7','specs')+3.0,spoon(),.07,0,.1);P(x,'s7',ln('s7',1)+.2,cloth(.3),.12);duo('s7',le('s7',3)+.05,(147,139),.10);P(m,'s7',mk('s7','end')+.1,pad(2.2,[146.8,174.6,220],.7,.9,900),.08,0,.5)
# ================= SCENE 8
hm=hum(2.0);P(x,'s8',0,hm,.20,.05,.6);h2=hum(1.0);P(x,'s8',ln('s8',0)+1.42,h2,.20,.05,.6);h3=hum(2.2);P(x,'s8',mk('s8','finger')+.05,h3,.20,.05,.6)
for q in np.arange(1.9,mk('s8','finger')+1.35,.349):
    dull=(ln('s8',0)+1.3<q<ln('s8',0)+2.4) or q>mk('s8','finger')
    y=knock(R.uniform(.85,1.15));P(x,'s8',q,lp(y,420) if dull else y,.30 if dull else .38,R.uniform(-.3,.2),.35)
G8=mk('s8','grab');P(m,'s8',mk('s8','finger')-.1,riser(G8-mk('s8','finger')+.05),.26);tense('s8',mk('s8','climb')+1.9,G8,.15);P(m,'s8',G8-.02,hit(55),.62);P(x,'s8',G8-.08,slap(),.42,0,.3);P(x,'s8',G8-.3,whoosh(.25),.22);duo('s8',le('s8',3)+.02,(196,185),.13);wah('s8',mk('s8','palm')+.12,.15);P(x,'s8',mk('s8','palm')+.05,slap(),.22,-.1,.2);run('s8',mk('s8','palm')+1.0,mk('s8','clock'),.15);P(m,'s8',mk('s8','clock')+.05,hit(43),.45)
w0=mk('s8','wrap')
for i,q in enumerate(np.arange(w0+.12,mk('s8','turn')-.1,.739)):P(x,'s8',q,tape(.42),.20,.05,.12)
tense('s8',w0-.1,mk('s8','click'),.15,(55,82.4));theme('s8',mk('s8','hand')-.3,.075,.5,.5,(0,1,2,3,4));t8=mk('s8','turn');P(m,'s8',t8+.1,strings(3.3,[146.8,155.6,220],0)*np.clip(T(3.3)/3.1,0,1)**1.4*gate(3.3,.05,.05),.20,0,.3);hearts('s8',t8+.2,mk('s8','click')-.1,.62,.36);P(x,'s8',t8+.8,creak(),.16);P(x,'s8',t8+1.7,creak(),.22);P(x,'s8',t8+2.6,creak(),.26);P(x,'s8',mk('s8','click')-.03,click(),.75,0,.3);P(x,'s8',mk('s8','click')+.12,creak(),.26,0,.3);P(x,'s8',mk('s8','click')+.3,creak(),.2,0,.3)
P(m,'s8',mk('s8','click')+.25,pad(1.6,[146.8,220,293.7],.2,.6,2400),.16,0,.4);run('s8',ln('s8',10)-.05,41.8,.18,1.122)
# ================= SCENE 9
P(x,'s9',0,sigh(.72,.4),1,.1,.4);P(x,'s9',.35,sigh(1.1,.35),1,-.1,.4);P(x,'s9',.9,sigh(.8,.35),1,.0,.4);tense('s9',.2,mk('s9','home'),.17);S9=mk('s9','street');P(x,'s9',S9+.35,switch(),.30,-.3,.3);P(x,'s9',S9+.36,n(np.sin(2*np.pi*100*T(1.2))+.3*np.sin(2*np.pi*200*T(1.2)))*gate(1.2,.02,.4),.06)
for i,q in enumerate((.25,1.35)):P(x,'s9',mk('s9','floors')+q,click(),.34,0,.4);P(m,'s9',mk('s9','floors')+q,hit(46+4*i,.9),.36)
hearts('s9',mk('s9','floors')+1.9,mk('s9','home')+.1,.72,.38);P(m,'s9',mk('s9','floors')+2.4,riser(4.1),.22);HM=mk('s9','home');P(x,'s9',HM+.25,click(),.55,0,.3);P(m,'s9',HM+.25,hit(48,1.),.5);P(x,'s9',HM+.32,n(np.sin(2*np.pi*100*T(2.4)))*gate(2.4,.02,.5),.04);P(x,'s9',HM+.5,fan(3.0),.22,0,.2);P(x,'s9',HM+1.9,fridge(1.6),.22,-.2,.2)
TV=ln('s9',0);P(m,'s9',TV-.02,hit(60,.6),.4)
for i,f in enumerate((523,659,784,1046)):P(x,'s9',TV+.0+i*.09,tvv(n(np.sign(np.sin(2*np.pi*f*T(.5))))*env(.5,.005,.2)),.5,.1,.5)
def vox(f,a,b,k=1.):
    y=line(f,a,b);return np.interp(np.arange(0,len(y)-1,k),np.arange(len(y)),y) if k!=1 else y
P(v,'s9',TV+1.02,vox('M.wav',.02,.66),1.25,-.2,.6);P(v,'s9',TV+1.05,vox('A.wav',.01,.42),1.2,.2,.6);P(v,'s9',TV+1.0,vox('BR.wav',.02,1.0,.8),.8,.05,.6);P(v,'s9',TV+1.08,vox('DK.wav',86.78,87.2,.94),1.0,-.05,.6)
P(m,'s9',TV+1.02,hit(52,.8),.5);P(m,'s9',mk('s9','real')+.2,pizz(147,.7),.12,0,.3);duo('s9',le('s9',2)+.05,(196,185,147),.13)
L9=mk('s9','laugh');P(v,'s9',L9+.02,laugh(3,1.28,.85),1,-.05,.4);P(v,'s9',L9+.75,laugh(1,.74,.8),1,.2,.4);P(v,'s9',L9+.95,laugh(2,1.0,.75),1,-.2,.4);P(v,'s9',L9+1.05,laugh(1,.62,.7),1,.1,.4);P(v,'s9',L9+1.3,laugh(0,.92,.6),1,0,.4);P(v,'s9',L9+2.0,laugh(4,1.3,.5),1,-.1,.4)
theme('s9',L9+.2,.09,.36);P(m,'s9',L9+3.2,pad(8,[146.8,174.6,220],1.6,2.5,900),.085,0,.5);theme('s9',mk('s9','shawl')-.1,.09,.5,.5);P(x,'s9',mk('s9','shawl')+.5,cloth(.9),.16,0,.2)
# ================= SCENE 10  morning
def bird():
    y=np.zeros(int(.6*SR));p=0
    for i in range(R.integers(2,5)):
        d=.07+.05*R.random();t=T(d);f=R.uniform(3000,4300);z=np.sin(2*np.pi*(f*t+R.uniform(-6000,9000)*t*t))*np.sin(np.pi*t/d);k=int(p*SR);y[k:k+len(z)]+=z[:len(y)-k];p+=d+.03+.05*R.random()
    return n(y)
for q in np.arange(.2,34,1.9):P(x,'s10',q+R.random(),bird(),.035,R.uniform(-.8,.8),.6)
P(x,'s10',.3,metal(1100)[:int(.2*SR)],.12);P(x,'s10',.9,metal(1500)[:int(.2*SR)],.10)
for i,f in enumerate((293.7,370,440,587.3)):P(m,'s10',.05+i*.24,pluck(f),.09,0,.4)
c0=mk('s10','cough')
for i,q in enumerate((.10,.45,.87)):P(x,'s10',c0+q,cough_(4+i%3,.80,.75)[:int(.42*SR)],1,.1,.2)
P(m,'s10',c0+1.3,pad(5.0,[110,146.8,174.6],1.4,.25,900),.10,0,.5);hearts('s10',mk('s10','dadi')+.5,mk('s10','dadi')+2.3,.8,.28);P(x,'s10',mk('s10','dadi')+1.6,gasp(1.05,.4),1,0,.2)
P(m,'s10',mk('s10','pocket')+.4,pluck(293.7),.11,0,.5);P(m,'s10',mk('s10','pocket')+1.3,pluck(349.2),.10,0,.5);P(m,'s10',mk('s10','pocket')+1.35,pad(8.2,[146.8,174.6,220],1.8,2.4,950),.095,0,.5);theme('s10',mk('s10','turn')-.2,.085,.5,.5,(0,1,2,3,4));P(x,'s10',mk('s10','turn')+.9,sob(1.05,.32),1,-.1,.3)
# ================= SCENE 11  quiet
P(m,'s11',.1,pad(6.5,[146.8,185,220],1.8,2.2,900),.075,0,.5);theme('s11',.4,.075,.62,.5,(0,1,2,3,4));P(x,'s11',mk('s11','take')+.8,cloth(.3),.05);P(x,'s11',mk('s11','take')+1.35,spoon(),.05)
P(m,'s11',ln('s11',2)-.3,pad(13.5,[110,146.8,185],3,3,800),.065,0,.5);P(x,'s11',mk('s11','break')+.4,sob(.98,.40),1,0,.3);P(x,'s11',le('s11',4)+.05,sniff_(.35),1,0,.2);P(x,'s11',le('s11',6)+.05,sniff_(.35),1,0,.2);P(x,'s11',mk('s11','long')+1.4,spoon(),.05);P(x,'s11',le('s11',10)+.5,sob(1.02,.30),1,0,.3)
P(m,'s11',mk('s11','hand')-.1,pad(7.0,[146.8,185,220,293.7],1.6,1.6,1500),.12,0,.5);pp=theme('s11',mk('s11','hand')+.05,.12,.50,1.,(0,1,2,3,4,5,6,7));P(x,'s11',mk('s11','ankur')+.9,sniff_(.4),1,.1,.2)
# ================= SCENE 12
for q in(.2,.55,.9,1.3):P(x,'s12',q,metal(1900)[:int(.07*SR)],.10,-.1,.15)
theme('s12',.2,.07,.45,.5,(0,1,2,3,4,5));P(x,'s12',ln('s12',0)+.5,cloth(.3),.12);P(m,'s12',le('s12',2)-.1,pad(3.4,[146.8,185,220],.8,1.2,1200),.09,0,.5);P(m,'s12',mk('s12','smile')+.1,pluck(440),.10,0,.5);P(m,'s12',mk('s12','smile')+.5,pluck(587.3),.10,0,.5)
s0=mk('s12','sniff')
for q,k in((.5,1.),(.75,.8),(1.0,1.15),(1.45,1.),(1.62,.75)):P(x,'s12',s0+q,cut(15.02,15.24,k,.5),1,R.uniform(-.3,.3),.12)
ON=mk('s12','light')+.55;P(x,'s12',ON-.03,switch(),.42,0,.2);P(m,'s12',ON,pad(4.5,[146.8,185,220,293.7],.25,1.6,2000),.13,0,.5);theme('s12',ON+.05,.12,.33,1.,(0,1,2,3,4,5,6,7));P(x,'s12',ON+.1,fan(26)*.6,.10)
J=mk('s12','tring');P(x,'s12',J,bell(1.75),.34,0,.25);P(m,'s12',J+.02,hit(60,.6),.45);P(v,'s12',J+.10,vox('M.wav',.02,.66),.9,-.2,.3);P(v,'s12',J+.14,vox('A.wav',.01,.42),.8,.2,.3);P(x,'s12',J+.12,rattle(.3),.12)
for q in(.1,.16,.3):P(x,'s12',J+q,spoon(),.14,R.uniform(-.4,.4),.2)
P(x,'s12',mk('s12','mama')-.45,creak(),.14,0,.2);ML=mk('s12','mama')+.1;P(v,'s12',ML,laugh(1,.74,.6),1,.2,.25);P(v,'s12',ML+.15,laugh(3,1.28,.6),1,-.1,.25);P(v,'s12',ML+.3,laugh(2,1.,.55),1,-.2,.25);P(v,'s12',ML+.35,laugh(1,.62,.5),1,.1,.25);run('s12',mk('s12','mama')-.1,mk('s12','mama')+2.4,.09,1.335)
for q in(mk('s12','calm')+.4,mk('s12','calm')+.95,mk('s12','calm')+1.3,mk('s12','bite')+.1,mk('s12','bite')+1.6,mk('s12','see')+.5,mk('s12','see')+1.9):P(x,'s12',q,spoon(),.07,R.uniform(-.4,.4),.2)
P(m,'s12',mk('s12','bite')+.75,pizz(147,.8),.10,0,.3);P(m,'s12',mk('s12','see')+.3,pad(9.5,[146.8,185,220,293.7],2.2,1.5,1500),.12,0,.5);theme('s12',le('s12',9)+.15,.125,.46,1.,tuple(range(14)));P(m,'s12',mk('s12','card')-.3,pad(8.0,[146.8,185,220,293.7],1.0,2.2,1800),.12,0,.5)
for i in range(6):P(m,'s12',mk('s12','card')+5.0+i*.30,pluck([293.7,370,440,587.3,740,880][i]),.09,0,.5)
# ================= NEW: more life in scenes 2, 5, 6
for q in(7.34,8.0,8.64):P(x,'s2',q,whoosh(.26),.20)
P(x,'s2',6.90,lp(step(False,0,1),500),.55,0,.2);P(x,'s2',6.88,cloth(.35),.30);P(x,'s2',7.0,whoosh(.2),.10)
P(m,'s2',7.38,pizz(220,.6),.14,-.2,.3);P(m,'s2',8.04,pizz(247,.6),.14,.0,.3);P(m,'s2',8.68,pizz(294,.6),.15,.2,.3);run('s2',8.75,10.4,.13);P(x,'s2',11.05,click(),.30,0,.3);P(x,'s2',12.02,slap(),.40,0,.3);P(x,'s2',12.0,whoosh(.35),.24);P(m,'s2',12.04,hit(46),.40)
P(x,'s2',13.6,whoosh(.25),.12);P(x,'s2',18.46,slap(),.34,0,.2);P(x,'s2',18.7,cloth(.5),.22);P(x,'s2',18.95,whoosh(.4),.20);run('s2',18.7,20.3,.15,1.122);P(x,'s2',20.35,knock(.5),.35,0,.2);P(x,'s2',21.95,cloth(.4),.20);P(x,'s2',22.0,whoosh(.28),.16);P(m,'s2',22.62,hit(43),.34);duo('s2',22.7,(174.6,164.8),.12);P(x,'s2',33.3,whoosh(.4),.22)
for q in(17.9,18.2):P(x,'s2',q,bangle(),.07,-.1,.2)
for a_,b_ in((2.2,5.6),(13.4,18.3),(20.6,22.4),(24.2,27.7)):
    for i,q in enumerate(np.arange(a_,b_,.435)):P(m,'s2',q,pizz((110,164.8,130.8,164.8)[i%4],.45),.13,(-1)**i*.2,.25)
def scratch():
    d=.16;return n(bp(N(d),2600,8500))*np.linspace(.2,1,int(d*SR))[:len(bp(N(d),2600,8500))]*gate(d,.01,.02)
for q in(8.72,17.62):
    P(x,'s5',q,scratch(),.13,0,.1);P(m,'s5',q-.55,riser(.6),.13);P(m,'s5',q+.02,hit(50,.7),.30)
P(x,'s5',9.0,gasp(1.05,.45),1,-.15,.2);P(x,'s5',18.0,gasp(.92,.45),1,.15,.2);hearts('s5',5.4,8.0,.9,.26);hearts('s5',15.6,20.2,.85,.30);tense('s5',5.0,9.4,.12);tense('s5',13.0,20.6,.14,(46.2,69.3))
for q in np.arange(9.70,13.3,.476):P(x,'s6',q+.18,step(False,0,1),.10,-.1,.2)
P(x,'s6',20.4,whoosh(.25),.12);run('s6',19.75,21.4,.11);P(x,'s6',21.35,knock(.4),.22,.2,.2)
# ================= NEW: score for the feeling
CH=[(146.8,220,293.7,370),(123.5,185,246.9,293.7),(98,196,246.9,293.7),(110,164.8,220,277.2),(146.8,220,293.7,440),(123.5,185,293.7,370),(98,146.8,246.9,392),(110,220,277.2,329.6)]
def score(s,a,b,bar=4.2,g0=.10,g1=.18,arp=.05,first=0,mel=()):
    k=0;t=a
    while t<b-.4:
        d=min(bar+1.3,b-t+1.1);u=(t-a)/max(1,b-a);g=g0+(g1-g0)*u;c=CH[(k+first)%8]
        P(m,s,t,pad(d,c[1:],1.0,1.2,1700),g,0,.5);P(m,s,t,lp(strings(d,(c[0],c[0]*2)),520)*np.clip(T(d)/.9,0,1)*np.clip((d-T(d))/1.1,0,1),g*.95,0,.3)
        if arp:
            for i,q in enumerate(np.arange(t+.12,min(t+bar,b),bar/8)):P(m,s,q,pluck(c[(0,2,3,2,1,2,3,2)[i%8]]*2,2.0),arp*(1.25 if i%4==0 else 1)*(1+u*.5),(-1)**i*.16,.5)
        t+=bar;k+=1
    for q,f,d,g in mel:P(m,s,q,flute(f,d),g,.08,.55)
A=lambda i:ln('s11',i)
E11=[le('s11',i) for i in range(len(D['s11']['L']))]
def fl(t0,notes,g=.085,st=.62):
    o=[];t=t0
    for f,d in notes:o.append((t,f,d*st+.25,g));t+=d*st
    return o
score('s11',.3,E11[3],4.2,.065,.09,.030,0,fl(.8,((440,1),(370,1),(329.6,1),(293.7,2)),.07))
score('s11',E11[3]+.15,mk('s11','hand')-.2,4.2,.075,.105,.032,1,fl(E11[3]+.35,((370,1),(440,1),(493.9,1.5),(440,2)),.09)+fl(E11[6]+.1,((329.6,1),(293.7,2)),.07)+fl(E11[9]+.1,((440,1),(493.9,1),(440,1),(370,2)),.09))
score('s11',mk('s11','hand')-.1,61.2,3.6,.18,.20,.065,0,fl(mk('s11','hand')+.3,((587.3,1.5),(554.4,.5),(493.9,1),(440,2),(493.9,1),(440,1),(370,1),(293.7,2.5)),.13,.62))
score('s5',27.0,48.6,4.2,.07,.14,.036,1,fl(le('s5',8)+.1,((370,1),(329.6,1),(293.7,2)),.075,.5)+fl(le('s5',10)+.15,((440,1),(370,1),(329.6,1),(293.7,2)),.095,.6))
score('s10',mk('s10','dadi')-.2,35.7,4.2,.10,.20,.045,1,fl(mk('s10','pocket')+1.5,((370,1),(440,1),(493.9,2)),.09,.6)+fl(le('s10',7)+.1,((440,1),(370,1),(293.7,2)),.09,.6))
score('s9',le('s9',4)-.3,31.2,3.8,.12,.18,.045,0);score('s7',mk('s7','specs')+1.6,33.3,4.0,.10,.15,.03,1);score('s12',mk('s12','see')+.2,mk('s12','card')+1,3.9,.13,.20,.055,0)
SOFTM=[('s5',27.,48.8),('s7',20.,33.6),('s9',24.,31.3),('s10',16.,35.9),('s11',0,61.6),('s12',30.,49.)]
if __name__=='__main__':
    e=np.abs(v).max(1);k=int(.05*SR);e=e[:len(e)//k*k].reshape(-1,k).max(1);e=np.convolve(e,np.array([.1,.2,.3,.25,.15]),'same');du=1-.55*np.clip(e/.05,0,1);du=np.interp(np.arange(len(v)),np.arange(len(du))*k,du).astype(F32)[:,None]
    dm=du.copy()
    for s_,a_,b_ in SOFTM:
        q0,q1=int((OFF[s_]+a_)*SR),int((OFF[s_]+b_)*SR);dm[q0:q1]=np.maximum(dm[q0:q1],.14+.86*dm[q0:q1])
    st=(v+x*(.55+.45*du)*.95)[:int(TOT*SR)];W.write('out/stem2.wav',SR,(np.clip(st,-1,1)*32767).astype(np.int16));y=v*1.0+x*(.55+.45*du)*.95+m*dm*1.0;y=y[:int(TOT*SR)];q=int(1.2*SR);y[-q:]*=np.linspace(1,0,q)[:,None];y=np.tanh(y*1.25)/1.25;y/=max(1,np.abs(y).max()/.95)
    W.write('out/film2.wav',SR,(y*32767).astype(np.int16));json.dump(OFF,open('out/off2.json','w'));print('total',TOT)
    for s in SC:
        a=int(OFF[s]*SR);b=int((OFF[s]+end(s))*SR);z=y[a:b];print(s,'rms',round(20*np.log10(np.sqrt((z**2).mean())),1),'peak',round(float(np.abs(z).max()),2),'voice/music dB',round(20*np.log10(np.sqrt((v[a:b]**2).mean())/np.sqrt((m[a:b]**2).mean())),1))
    db=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1)
    for s in SC:
        a=int(OFF[s]*SR);b=int((OFF[s]+end(s))*SR);k=np.zeros(b-a,bool)
        for l in D[s]['L']:
            if l['t'] is not None:k[int(l['t']*SR):int((l['t']+l['d'])*SR)]=1
        mm=(m*dm)[a:b].mean(1);vv=v[a:b].mean(1);print(s,'talk: voice',db(vv[k]),'music',db(mm[k]),'| gaps music',db(mm[~k]))
