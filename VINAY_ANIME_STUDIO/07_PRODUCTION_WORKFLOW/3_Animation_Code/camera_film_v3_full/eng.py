"""Camera ki kahani, Kaala Chashma ke hi tareeke se: engine. Shots shots.py mein.
python3 kc.py stills OUT t t .. | seg OUT f0 f1"""
import cv2,numpy as np,json,sys,os,subprocess
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);f32=np.float32;W,H,FPS=1920,1080,24;D=os.path.dirname(os.path.abspath(__file__))+'/'
U,V=np.meshgrid(np.arange(W,dtype=f32)-W/2+.5,np.arange(H,dtype=f32)-H/2+.5)
s=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
sin,cos,pi=np.sin,np.cos,np.pi;half=lambda i:cv2.resize(i,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
ease=lambda u:u*u*(3-2*u)*.55+u*.45
def back_(p,o=1.6):p=np.clip(p,0,1)-1;return 1+p*p*((o+1)*p+o)      # thoda aage jakar thehrna
def noise(h,w,sc,seed):
    r=np.random.default_rng(seed);o=0
    for k,a in((1,1.),(2,.55),(4,.3)):
        q=cv2.GaussianBlur(np.tile(r.random((h,w)).astype(f32),(3,3)),(0,0),sc/k)[h:2*h,w:2*w];o=o+a*(q-q.mean())/q.std()
    o=(o-o.min())/(o.max()-o.min());return s(.35,.85,o).astype(f32)
MIST=noise(256,512,22,1);MIST2=noise(256,512,14,2)
def wrap(t,x,y):
    h,w=t.shape[:2];return cv2.remap(t,np.mod(x,w).astype(f32),np.mod(y,h).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def tex(P,X,Y,z):
    l=int(np.clip(np.floor(np.log2(1/max(z,1e-6))+.35),0,len(P)-1));k=2**l
    return cv2.remap(P[l],((X+.5)/k-.5).astype(f32),((Y+.5)/k-.5).astype(f32),cv2.INTER_LINEAR if z<.9 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
def pyr(q,n=4):
    P=[q]
    for _ in range(n):P.append(half(P[-1]))
    return P
def vs(X,Y,cx,cy,w,h,O,k):
    m=1-s(w*.8,w*1.25,np.abs(X-cx));d=np.abs(Y-cy);kk=1+(k-1)*m
    r=np.where(d<h*kk,d/np.maximum(kk,.04),np.where(d<O,h+(d-h*kk)*(O-h)/np.maximum(O-h*kk,1),d));return cy+np.sign(Y-cy)*r
def irises(X,Y,eyes,dx,dy=0.):
    m=0
    for cx,cy,w,h in eyes:m=m+(1-s(w*.45,w,np.abs(X-cx)))*(1-s(h*.5,h,np.abs(Y-cy)))
    return X-dx*m,Y-dy*m
def hair(X,Y,cx,cy,t,wind,rad=330):
    r=np.hypot(X-cx,(Y-cy)*1.05);w=s(rad*.55,rad*1.15,r)*(1-s(cy+20,cy+170,Y));p=2*pi*1.15*t-.009*Y-.006*X
    return X-wind*w*(sin(p)+.45*sin(2.1*p+1)+.35),Y+wind*.45*w*sin(p+.8)
R=np.random.default_rng(5);DU=[(R.random()*1.2-.1,R.random(),R.uniform(.5,1.6),R.uniform(1.3,3.6),R.random()*6.28) for _ in range(44)];STARS=[(R.uniform(-1,1),R.uniform(-1,1),R.uniform(.2,1),R.random()*6.28) for _ in range(110)]
def dot(L,x,y,r,v):
    n=int(r*3+2);xi,yi=int(x),int(y);h,w=L.shape[:2];x0,x1,y0,y1=max(0,xi-n),min(w,xi+n+1),max(0,yi-n),min(h,yi+n+1)
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];L[y0:y1,x0:x1]+=v*np.exp(-((xx-x)**2+(yy-y)**2)/(2*(r*.7)**2)).astype(f32)
def dust(im,t,vx=.03,col=(200,190,140),v=.4,up=.012):
    L=np.zeros((H,W),f32)
    for x,y,p,r,ph in DU:dot(L,((x+vx*p*t)%1.2-.1)*W,((y-up*p*t)%1.)*H+9*sin(t*1.4+ph),r*1.5,v*(.6+.4*sin(t*1.8+ph)))
    return im+L[...,None]*f32(col)
def speed(im,t,a=1.,cx=0.,cy=0.):
    r=np.random.default_rng(int(t*24)//2);L=np.zeros((H,W),np.uint8)
    for _ in range(46):
        an=r.random()*6.28;d=r.uniform(620,1000);l=r.uniform(200,500);p=[(W/2+cx+cos(an)*q*1.15,H/2+cy+sin(an)*q*.8) for q in(d,d+l)];cv2.line(L,*[tuple(int(v) for v in q) for q in p],int(r.uniform(60,190)),int(r.uniform(2,6)),cv2.LINE_AA)
    return im+(cv2.GaussianBlur(L,(0,0),1.8).astype(f32)/255*a)[...,None]*f32([215,205,180])
def zoomblur(im,a):
    q=im
    for k in(1,2,4):z=1+a*k/7;q=(q+cv2.warpAffine(q,f32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),borderMode=cv2.BORDER_REPLICATE))/2
    return q
def soft(im,b):
    if b<.6:return im
    return cv2.GaussianBlur(im,(0,0),b) if b<4 else cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),b/4),(W,H))
def hits(t,b,a=.7,d=.12):return a*max(0.,1-abs(t-b)/d)
rr=np.hypot(U,V)
def space(t,k=1.,back=False):
    im=np.zeros((H,W,3),f32)+f32([30,16,8]);im+=np.exp(-(rr/620)**2)[...,None]*f32([92,74,18]);m=wrap(MIST,U*.35+t*14,V*.5-t*6);im+=(m*np.exp(-(rr/800)**2))[...,None]*f32([70,50,14]);L=np.zeros((H,W),np.uint8);S_=-3 if back else 1
    for r,n,sp in((430,60,.25),(560,12,-.16),(700,72,.10)):
        r*=k;cv2.circle(L,(W//2,H//2),int(r),70,2,cv2.LINE_AA)
        for i in range(n):
            a=i/n*2*pi+sp*t*S_;l=34 if i%5==0 else 15;cv2.line(L,(int(W/2+cos(a)*r),int(H/2+sin(a)*r)),(int(W/2+cos(a)*(r-l)),int(H/2+sin(a)*(r-l))),150 if i%5==0 else 80,3 if i%5==0 else 2,cv2.LINE_AA)
    L=L.astype(f32)/255;L=L+cv2.resize(cv2.GaussianBlur(cv2.resize(L,(W//4,H//4)),(0,0),4),(W,H))*1.6;im+=L[...,None]*f32([190,170,60])*.62;P=np.zeros((H,W),f32)
    for x,y,p,ph in STARS:q=1+.12*t*p;dot(P,W/2+x*W*.62*q*k,H/2+y*H*.62*q*k,1.2+2*p,.75*(.6+.4*sin(t*3+ph)))
    return im+P[...,None]*f32([230,220,170])
# ---------- tasveeren ----------
S={f[:-4]:pyr(cv2.imread(D+'sp/'+f,-1)) for f in sorted(os.listdir(D+'sp')) if f.endswith('.png')}
CLK={'N1':(.4965,.167,.0572),'N2':(.3755,.309,.0520)}
def hands(q,cx,cy,r,hh,mm,al=1.,sh=True):
    """ghadi ki sui: hh:mm (mm dashamlav mein bhi)"""
    h,w=q.shape[:2];k=16;L=np.zeros((h,w),np.uint8);
    for an,l,b,wd in(((hh%12+mm/60)/12*2*pi,.50,.10,.030),(mm/60*2*pi,.76,.14,.021)):
        c,z=sin(an),-cos(an);nx,ny=-z,c;p=[(cx-c*b*r+nx*wd*r*.8,cy-z*b*r+ny*wd*r*.8),(cx-c*b*r-nx*wd*r*.8,cy-z*b*r-ny*wd*r*.8),(cx+c*l*r-nx*wd*r*.35,cy+z*l*r-ny*wd*r*.35),(cx+c*l*r+nx*wd*r*.35,cy+z*l*r+ny*wd*r*.35)];cv2.fillPoly(L,[np.int32(np.array(p)*k)],255,cv2.LINE_AA,4)
    cv2.circle(L,(int(cx*k),int(cy*k)),int(.055*r*k),255,-1,cv2.LINE_AA,4);m=L.astype(f32)[...,None]/255
    if sh:d=max(1,r*.022);n=cv2.warpAffine(cv2.GaussianBlur(L,(0,0),max(.6,r*.02)),f32([[1,0,d],[0,1,d*1.6]]),(w,h)).astype(f32)[...,None]/255;q=q*(1-.28*n)
    return q*(1-m)+f32([22,20,26])*m
def load_bg():
    B={}
    for n in('N1','N2','N3','P2','P3'):B[n]=cv2.imread(D+f'u/{n}.png')
    for n,(a,b,r) in CLK.items():
        q=B[n];h,w=q.shape[:2];cx,cy,r=a*w,b*h,r*w;x0,y0,x1,y1=[int(v) for v in(cx-r*1.1,cy-r*1.1,cx+r*1.1,cy+r*1.1)];c=q[y0:y1,x0:x1].copy();yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-cx,yy-cy);g=c.astype(f32).mean(2);bg=cv2.medianBlur(cv2.resize(c,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),45).astype(f32).mean(2);bg=cv2.resize(bg,(c.shape[1],c.shape[0]));m=((g<bg-16)&(d<r*.80)).astype(np.uint8);m=cv2.dilate(m,np.ones((19,19)));m[d>r*.82]=0
        c=cv2.inpaint(c,m,7,cv2.INPAINT_TELEA);B[n]=q=q.copy();q[y0:y1,x0:x1]=c;B[n+'c']=q.copy();k=hands(c.astype(f32),cx-x0,cy-y0,r,11,47);q[y0:y1,x0:x1]=np.clip(k,0,255)
    return B
def lampoff(q,n):
    f=q.astype(f32);b,g,r=f[...,0],f[...,1],f[...,2];lum=.5*b+.3*g+.2*np.minimum(r,g);wm=np.clip((r-b)/90,0,1);o=(lum*(1-.75*wm))[...,None]*f32([1.0,.78,.60])*.55
    return np.clip(o,0,255).astype(np.uint8)
_c=D+'bg.npz'
if not os.path.exists(_c):
    B=load_bg();B['N1d']=lampoff(B['N1'],'N1');B['N2d']=lampoff(B['N2'],'N2');np.savez(_c,**B)
_z=np.load(_c);BG={k:pyr(_z[k],2) for k in _z.files}
NB=['P4']+['B%d'%k for k in range(1,13)]
def _nb():
    os.makedirs(D+'bgn',exist_ok=True)
    for n in NB:
        f=D+f'bgn/{n}.npy'
        if not os.path.exists(f):np.save(f,cv2.imread(D+f'u/{n}.png'))
    if not os.path.exists(D+'bgn/B1d.npy'):q=cv2.imread(D+'u/B1.png');np.save(D+'bgn/B1d.npy',lampoff(q,'B1'));q=cv2.imread(D+'u/B2.png');np.save(D+'bgn/B2d.npy',lampoff(q,'B2'))
_nb()
for n in NB+['B1d','B2d']:BG[n]=pyr(np.load(D+f'bgn/{n}.npy'),2)
LAMP={'N1':[(.338,.155,190,(90,175,255),.30),(.446,.398,90,(90,175,255),.30),(.476,.492,50,(90,175,255),.35),(.857,.178,330,(230,190,140),.10)],'N2':[(.25,.185,300,(80,165,250),.22)],'N3':[(.14,.03,420,(70,150,240),.16)],'P2':[(.665,.44,300,(80,170,235),.16),(.42,.40,60,(100,190,240),.3),(.70,.36,70,(100,190,240),.3)],'P3':[(.23,.20,110,(80,170,235),.28),(.315,.26,120,(80,170,235),.28),(.635,.23,100,(80,170,235),.28),(.688,.30,90,(80,170,235),.24),(.80,.24,120,(80,170,235),.28)]}
LAMP.update(B1=[(.142,.385,230,(80,165,250),.24)],B2=[(.165,.29,330,(80,165,250),.22)],B3=[(.485,.215,240,(240,205,150),.12)],B7=[(.5,.04,700,(150,140,40),.10)],B8=[(.5,.62,260,(190,200,120),.16)],B9=[(.5,.62,700,(120,90,60),.06)],B10=[(.78,.84,150,(80,170,235),.24)],B12=[(.375,.20,150,(80,175,245),.30),(.45,.443,60,(90,180,245),.30),(.5,.60,220,(150,130,70),.10)],N3x=[])
# (dehh ka rang, kinare ki roshni, taakat, taraf)
LIT={'N1':((.80,.71,.71),(110,180,250),1.15,-1),'N1m':((.80,.64,.55),(240,195,130),1.1,1),'N2':((.62,.72,.84),(90,170,250),1.15,-1),'off':((.80,.60,.50),(240,190,120),1.25,1),'N3':((.62,.72,.88),(60,150,250),1.1,-1),'P2':((.80,.76,.78),(110,180,235),.8,-1),'P3':((.64,.79,.93),(80,165,235),.9,1),'space':((.95,.86,.70),(230,205,90),1.,1),'dark':((.80,.70,.64),(225,185,115),1.1,1),'red':((.55,.52,.95),(90,90,255),1.2,-1)}
LIT['N1d']=LIT['N2d']=LIT['off'];LIT['N2c']=LIT['N2'];LIT['N1c']=LIT['N1']
LIT.update(B1=((.70,.73,.82),(90,170,250),1.05,-1),B2=((.66,.74,.86),(80,165,250),1.15,-1),B3=((.80,.60,.46),(245,195,125),1.3,1),B4=((.97,.97,.97),(215,240,255),.75,1),P4=((.97,.98,.98),(230,245,252),.7,-1),B5=((.86,.80,.76),(215,200,185),.75,-1),B6=((.74,.71,.69),(205,200,195),.9,-1),B7=((.72,.62,.40),(195,185,60),1.25,1),B8=((.60,.64,.50),(190,205,130),1.2,1),B9=((.80,.64,.50),(235,185,115),1.2,1),B10=((.66,.55,.45),(100,180,235),.9,1),B11=((.90,.95,1.),(205,240,255),.7,-1),B12=((.70,.66,.66),(95,180,245),1.1,-1),sep=((.72,.86,.96),(170,215,240),.6,-1),teal=((.86,.72,.46),(215,200,60),1.35,-1),shadow=((.9,.8,.7),(150,120,90),.35,1))
LIT['B1d']=LIT['B2d']=LIT['off']
STAR=(.885,.80,.945,.885);bs=lambda i:i.rstrip('dc')
PW={**{k:STAR for k in('P2','P3','P4')},**{k:(.880,.790,.935,.878) for k in('B8','B9','B10','B11','B12')}}
class View:pass
def place(i,t,u,c0,c1=None,blur=0.,dim=1.,lamp=None,flip=False):
    """camera ek tasveer par. lamp: 0..1 ya f(t) (0 = batti bujhi)"""
    c1=c1 or (c0[0],c0[1],c0[2]*.93);e=ease(u);x,y,w=[a+(b-a)*e for a,b in zip(c0,c1)];q_=seed(i);x+=.0016*sin(t*1.1+q_);y+=.0013*sin(t*1.4+2);w=min(w,.995);x=np.clip(x,w/2,1-w/2);y=np.clip(y,w/2,1-w/2)
    STAR=PW.get(bs(i))
    if STAR and w/2+x>STAR[0] and x-w/2<STAR[2] and y+w/2>STAR[1]-.004 and y-w/2<STAR[3]:
        if y+w/2-STAR[1]<x+w/2-STAR[0] and STAR[1]-.004-w>=0:y=STAR[1]-.004-w/2
        elif STAR[0]-w>=0:x=STAR[0]-w/2
        else:y=max(w/2,STAR[1]-.004-w/2)
    BH,BW=BG[i][0].shape[:2];v=View();v.x,v.y,v.w=x,y,w;fl=-1 if flip else 1;v.p=lambda a,b:(fl*(a-x)/w*W+W/2,(b-y)/w*(W*BH/BW)+H/2);v.k=W/(w*BW)
    n=2 if blur>=3 else 1;s0=1/v.k;X=fl*U[::n,::n]*s0+x*BW;Y=V[::n,::n]*s0+y*BH;l=1 if s0*n>1.6 else 0;l=2 if s0*n>3.2 else l;k=2**l;sm=BW/4013
    g=lambda nm:cv2.remap(BG[nm][l],((X+.5)/k-.5).astype(f32),((Y+.5)/k-.5).astype(f32),cv2.INTER_LINEAR if s0/k>.75 or n>1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(f32)
    lv=1. if lamp is None else float(lamp(t) if callable(lamp) else lamp);d=bs(i)+'d';im=g(i) if lv>=.999 or d not in BG else g(d)*(1-lv)+g(i)*lv if lv>.001 else g(d)
    for j,(a,b,r,col,q) in enumerate(LAMP.get(bs(i),())):
        f_=((.5+.5*sin(t*(2.1+j*.7)+j*2))*.5+.5*(.5+.5*sin(t*11+j*3)));on=lv if not(bs(i)=='N1' and j==3) else 1;im+=(np.exp(-((X-a*BW)**2+(Y-b*BH)**2)/(2*(r*(1 if i[0]=='N' else 1))**2))*q*(.25+.75*f_)*on)[...,None]*f32(col)*.55
    if n>1:im=cv2.resize(cv2.GaussianBlur(im,(0,0),blur/n),(W,H),interpolation=cv2.INTER_LINEAR)
    elif blur>0:im=cv2.GaussianBlur(im,(0,0),blur)
    v.X,v.Y=x,y;return im*dim,v
# ---------- log ----------
seed=lambda n:sum(ord(c)*(i+3) for i,c in enumerate(str(n)))
I=dict(photo=([(770,578),(1008,578)],(893,803,65,15,'o'),930),photoP=([(770,578),(1008,578)],(893,803,65,15,'o'),930),mud=([(460,540),(682,500)],(590,745,68,25,'o'),880),aageC=([(945,650),(1250,650)],(1100,942,80,18,'o'),1100),aage=([(945,650),(1250,650)],(1100,942,80,18,'o'),1100),
side=([(420,1060),(820,1020)],(610,1500,110,30,'o'),1770),side2=([],None,1500),shock=([(668,630),(955,630)],(815,895,68,40,'o'),1010),shock2=([(668,630),(955,630)],(815,895,68,30,'o'),1010),dar=([(650,630),(940,630)],(817,888,100,28,'n'),1010),dar2=([(650,630),(940,630)],(817,888,100,28,'n'),1010),
uljhan=([(660,625),(960,620)],(825,885,60,14,'l'),1010),uljhan2=([(660,625),(960,620)],(825,885,60,14,'l'),1010),aarav=([],(725,648,62,14,'l'),765),aaravS=([],(203,632,28,10,'n'),745),click=([],None,470),pichheC=([],None,860),peeth=([],None,680))
I.update(shant=([(717,485),(929,462)],(831,679,65,14,'l'),825),hansi=([],(1046,704,94,36,'o'),844),baat=([(758,485),(952,479)],(871,704,71,25,'o'),833),khauf=([(1147,960),(1613,960)],(1377,1394,118,27,'o'),1659),haathU=([(908,717),(1133,698)],(1037,908,98,30,'n'),1052),kaanB=([],(733,756,80,25,'o'),875),baitha=([(1112,554),(1283,581)],(1142,756,46,10,'n'),858),
dostH=([(744,481),(967,485)],(852,687,96,42,'o'),829),dostS=([(790,487),(1017,487)],(908,708,92,52,'o'),848),dostJ=([(469,560),(679,537)],(621,731,75,22,'n'),850),chai=([(954,479),(1160,481)],(1048,727,68,20,'o'),875),jawan=([(694,465),(925,462)],(812,700,78,14,'l'),838),
boodha=([(626,467),(847,470)],(736,695,74,14,'l'),900),boodhaC=([(978,652),(1273,649)],(1130,994,104,22,'o'),1250),boodhaD=([],(724,726,78,14,'l'),930),boodhaS=([(399,472),(596,467)],(509,695,70,14,'l'),900),aaravU=([(744,450),(948,448)],(848,650,64,14,'l'),767),aaravM=([],(729,665,64,14,'l'),777),chhata=([(829,767),(1050,762)],(948,971,85,30,'o'),1106),
aaravP=([],None,700),chhayaP=([],None,700),chhayaH=([],None,720),aaravD=([(1156,262),(1244,286)],None,467),aaravT=([(910,290),(1000,309)],None,471),daud=([(1231,273),(1312,290)],None,470),chalS=([(653,257)],None,431))
CX=dict(hansi=1046,kaanB=800,boodhaD=724,aaravM=722,aaravP=712,chhayaP=565,chhayaH=1112,aarav=722,aaravS=330,click=470,pichheC=760,peeth=700,side2=850)
def wink(t,n,T0):p=2.3+(seed(n)%7)*.17;q=(t+T0*.37+seed(n)*.31)%p;return max(0.,1-abs(q-p*.55)/.11)
def region(X0,Y0,z,h,w,m=60):return int(np.clip(X0-m,0,W)),int(np.clip(X0+w*z+m,0,W)),int(np.clip(Y0-m,0,H)),int(np.clip(Y0+h*z+m,0,H))
MT=None
def mouthenv(T_):
    T_=T_ if MT is None else MT;return float(MOUTH[min(len(MOUTH)-1,max(0,int(T_*FPS)))])
SK={};EH=dict(boodha=780,boodhaC=1040,boodhaS=780,chhata=760,haathU=800);LIDK={('side',420):(.055,.052),('side',820):(.088,.056),('mud',460):(.072,.056),('mud',682):(.090,.058)}
def skin(n,a,b,hh):
    if (n,a) not in SK:P=S[n][0];q=[P[int(b+dy*hh),int(a+dx*hh)] for dy,dx in((.092,-.02),(.092,.02),(.10,0.),(.095,.045),(.095,-.045))];SK[n,a]=np.median(np.array(q,f32)[:,:3],0)
    return SK[n,a]
def eyelid(cc,x,y,a,b,hh,bk,col,z,k=None):
    w,h=k or (.098,.062);w*=hh;h*=hh;d=(x-a)/w;arc=np.clip(1-d*d,0,1);top=b-h*1.02*arc**.8;bot=b+h*.80*arc;ln=top*(1-bk)+bot*bk;sf=max(1.2/z,1.);e=np.clip((1.02-np.abs(d))*w/sf,0,1)
    m=np.clip((ln-y)/sf+.5,0,1)*np.clip((y-(top-.010*hh))/sf+.5,0,1)*e;th=.0085*hh*(.35+.65*arc);l=np.clip((th-np.abs(y-ln))/sf+.5,0,1)*np.clip((1.10-np.abs(d))*w/sf,0,1);A_=cc[...,3:]/255;m,l=m[...,None],l[...,None]
    sh_=1-.10*np.clip((ln-y)/(h*1.6),0,1)[...,None];cc[...,:3]=cc[...,:3]*(1-m)+f32(col)*sh_*A_*m;cc[...,:3]=cc[...,:3]*(1-l)+f32([34,24,30])*A_*l;return cc
def paste(im,cc,z,box,key,t,a=1.,dark=0.,rimx=1.,mask=None):
    x0,x1,y0,y1=box;k,rim,rs,side_=LIT[key];Aa=cc[...,3]/255;c=cc[...,:3];gr=c.mean(2,keepdims=True);c=(c*.90+gr*.10)*f32(k);yy=(V[y0:y1,:1]/H+.5)[...,None];c=c*(1.05-.24*yy);h,w=Aa.shape;wd=float(np.clip(11*z,2.2,15))
    def ed(ddx,ddy):q=cv2.warpAffine(Aa,f32([[1,0,ddx],[0,1,ddy]]),(w,h),borderMode=cv2.BORDER_REPLICATE);return (Aa*np.clip(1-cv2.GaussianBlur(q,(0,0),wd*.35),0,1))[...,None]
    if dark:c=c*(1-dark)
    c=c+ed(-side_*wd,wd*.6)*f32(rim)*.62*rs*rimx
    # narm chhaya: roshni ki doosri taraf
    if h>200 and rimx:c=c*(1-.22*ed(side_*wd*3.4,-wd*.4))
    if a<1:c=c*a;Aa=Aa*a
    if mask is not None:m=mask[y0:y1,x0:x1];Aa=Aa*m;c=c*m[...,None]
    im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-Aa[...,None])+c;return im
val=lambda q,t:q(t) if callable(q) else q
def F(name,X=.5,Y=.42,h=.5,dx=0.,dy=0.,dh=.05,flip=False,rot=0.,look=0.,looky=0.,talk=False,open_=None,pins=(),shake=0.,wind=9.,blink=None,lit=None,a=1.,dark=0.,nod=1.,at=None,rimx=1.,sx=1.,wid=1.,mb=0,lids=None,breath=1.):
    """paas se vyakti. X,Y,h,rot,sx,dark,a: sankhya ya f(t)"""
    def f(im,t,u,T_,key):
        eyes,mo,hh=I[name];P=S[name];sh,sw=P[0].shape[:2];cx=np.mean([e[0] for e in eyes]) if eyes else CX.get(name,sw/2);cy=hh*.5;h_=val(h,t);X_,Y_=val(X,t),val(Y,t);r0=val(rot,t);qx=val(sx,t);shk=val(shake,t)
        H_=h_*(1+dh*ease(u))*H;z=H_/hh;tt=t+seed(name)*.13;xs=(X_+dx*ease(u))*W+(shk*sin(t*71)+shk*.7*sin(t*47+1) if shk else 0);ys=(Y_+dy*ease(u))*H+(shk*sin(t*59+2) if shk else 0)
        fx=(sw-cx) if flip else cx;x0,x1,y0,y1=region(xs-fx*z,ys-cy*z,z,sh,sw,60+int(abs(r0)*900))
        if x1<=x0 or y1<=y0:return im
        uu=U[y0:y1,x0:x1]+W/2-xs;vv=V[y0:y1,x0:x1]+H/2-ys;r=r0+.006*nod*sin(tt*.9);c,s_=cos(r),sin(r);x=(uu*c+vv*s_)/z/qx;y=(-uu*s_+vv*c)/z
        if flip:x=-x
        x=x+cx;y=y+cy;b=.5-.5*cos(2*pi*tt/2.9*breath);j=hh/800;y=y+11*j*b*s(hh*.95,hh*2.6,y);x=x-(x-cx)*.007*b*s(hh,hh*1.5,y)*(1-s(hh*2,hh*3,y));hd=1-s(hh*.88,hh*1.28,y)
        x=x-hd*(y-hh)*.012*nod*sin(2*pi*tt/3.7);y=y-hd*3.5*j*nod*sin(2*pi*tt/2.3+1)
        if talk:
            e=mouthenv(T_);y=y-hd*5*j*e*sin(t*7)
            if name=='aaravS':g=np.exp(-(((x-255)/95)**2+((y-700)/62)**2));y=y-g*26*e;g=np.exp(-(((x-205)/40)**2+((y-640)/12)**2))
        for (px,py,pr,ax,ay,fr,ph) in pins:g=np.exp(-((x-px)**2+(y-py)**2)/(2*pr*pr));x=x-g*ax*sin(2*pi*fr*t+ph);y=y-g*ay*sin(2*pi*fr*t+ph+.9)
        wi=val(wind,t)
        if wi:x,y=hair(x,y,cx,hh*.42,tt,wi*j,hh*.40)
        o=None;ld=[]
        if eyes:
            ew,eh=.085*hh,.047*hh;lk=val(look,t);ly=val(looky,t)
            if lk or ly:x,y=irises(x,y,[(a_,b_,ew*.72,eh*1.2) for a_,b_ in eyes],lk*j,ly*j)
            bk=wink(t,name,T_-t) if blink is None else val(blink,t)
            if bk>.02:ld=[(x,y,a_,b_,min(1.,bk*1.06)) for a_,b_ in eyes]
        if mo:
            mx,my,mw,mh,kd=mo;e=mouthenv(T_) if talk else 0.;q=open_(t) if callable(open_) else open_ if open_ is not None else ((.42+.75*e) if talk else (1. if kd=='o' else 0.))
            if kd=='o' and q!=1.:y=vs(x,y,mx,my,mw,mh,mh*1.9,q)
            elif kd=='l' and q>.05:hh_=mh*1.25*q;e2=((x-mx)/(mw*.80))**2+((y-my-hh_*.75)/hh_)**2;o=np.clip((1.08-e2)*3.5,0,1)*s(my-3,my+4,y)
        cc=tex(P,x,y,z).astype(f32)
        for lx,ly_,a_,b_,bk in ld:cc=eyelid(cc,lx,ly_,a_,b_,EH.get(name,hh),bk,max((skin(name,*e_,EH.get(name,hh)) for e_ in eyes),key=lambda q:q.sum()),z,lids or LIDK.get((name,a_)))
        if o is not None:
            o=o[...,None]*(cc[...,3:]/255);ins=np.where((((x-mx)/(mw*.5))**2+((y-my-mh*1.9)/(mh*.8))**2<1)[...,None],f32([70,70,150]),f32([28,22,48]));cc[...,:3]=cc[...,:3]*(1-o)+ins*o
        if val(mb,t):cc=cv2.blur(cc,(int(val(mb,t))|1,1))
        return paste(im,cc,z,(x0,x1,y0,y1),lit or key,t,val(a,t),val(dark,t),rimx)
    return f
def O(name,X=.5,Y=.95,h=.6,x2=None,y2=None,h2=None,flip=False,rot=0.,walk=0.,mb=0,shadow=.5,a=1.,dark=0.,lit=None,v=False,lift=0.,rimx=1.,refl=0.,warp=None,wind=0.,breathe=6.):
    """poora sharir ya cheez. X beech, Y pair, h unchai (screen ke hisse; v=True par tasveer ke)"""
    def f(im,t,u,T_,key,view=None):
        P=S[name];sh,sw=P[0].shape[:2];e=u if walk else ease(u);X_,Y_,h_=val(X,t),val(Y,t),val(h,t);xx=X_+((x2-X_)*e if x2 is not None else 0);yy=Y_+((y2-Y_)*e if y2 is not None else 0);hh=h_+((h2-h_)*e if h2 is not None else 0)
        if v:px,py=view.p(xx,yy);Hh=hh*H/view.w
        else:px,py,Hh=xx*W,yy*H,hh*H
        r=val(rot,t);z=Hh/sh;bb=abs(sin(2*pi*walk*t))*Hh*.012 if walk else 0;py-=bb+val(lift,t)*H;m=60+int(abs(r)*Hh);x0,x1,y0,y1=region(px-sw*z/2,py-sh*z,z,sh,sw,m);aa=val(a,t)
        if x1<=x0 or y1<=y0 or aa<=0:return im
        def smp(x0,x1,y0,y1,mir=False):
            uu=U[y0:y1,x0:x1]+W/2-px;vv=V[y0:y1,x0:x1]+H/2-py;c,s_=cos(r),sin(r)
            if mir:vv=-vv*1.7
            x=(uu*c+vv*s_)/z;y=(-uu*s_+vv*c)/z+sh
            if flip:x=-x
            x=x+sw/2;tt=t+seed(name)*.1
            if warp:x,y=warp(x,y,t)
            elif breathe:y=y+breathe*(.5-.5*cos(2*pi*tt/2.9))*(1-s(.5*sh,.75*sh,y))
            if wind and name in I:x,y=hair(x,y,CX.get(name,sw/2),I[name][2]*.42,tt,wind*I[name][2]/800,I[name][2]*.4)
            return tex(P,x,y,z).astype(f32)
        if refl:
            ry1=int(min(H,py+Hh*.6));ry0=int(max(0,py-4))
            if ry1>ry0+2:
                q=smp(x0,x1,ry0,ry1,True);q=cv2.blur(q,(5,int(9+Hh*.03)|1));fd=np.clip(1-(np.arange(ry0,ry1)-py)/(Hh*.55),0,1)[:,None,None]*refl*aa;n_=(.65+.5*wrap(MIST2,(U[ry0:ry1,x0:x1])*.5,V[ry0:ry1,x0:x1]*3.))[...,None];q=q*np.clip(fd*n_,0,1);im[ry0:ry1,x0:x1]=im[ry0:ry1,x0:x1]*(1-q[...,3:]/255)+q[...,:3]*f32(LIT[lit or key][0])*.6*(1-val(dark,t))
        if shadow and not r:wd=sw*z*.42;q=np.exp(-(((U+W/2-px)/wd)**2+((V+H/2-py-bb)/(Hh*.022+4))**2)*1.6);im*=(1-shadow*aa*q)[...,None]
        C=smp(x0,x1,y0,y1)
        if mb:C=cv2.blur(C,(mb|1,1))
        return paste(im,C,z,(x0,x1,y0,y1),lit or key,t,aa,val(dark,t),rimx)
    f.view=True;return f
# ---------- asar: f(im,t,u,T_,key) ----------
def fx(g):
    def mk(*a,**k):return lambda im,t,u,T_,key:g(im,t,u,T_,*a,**k)
    return mk
@fx
def DUST(im,t,u,T_,v=.3,vx=.03,col=(200,210,220)):return dust(im,t,vx,col,v)
@fx
def FOG(im,t,u,T_,v=.4,y=.62,w=.16,col=(120,92,70),sp=1.,sc=.4):
    """zameen ke paas behti dhundh, do parton mein"""
    yy=V/H+.5;m=wrap(MIST,U*sc-t*22*sp,V*sc*2.4+4*sin(t*.6))*np.exp(-((yy-y)/w)**2)*.75+wrap(MIST2,U*sc*.7+t*34*sp,V*sc*1.7+70)*np.exp(-((yy-y-w*.7)/(w*1.2))**2)*.55;a=np.clip(m*val(v,t),0,.9)[...,None];return im*(1-a)+f32(col)*a
@fx
def SMOKE(im,t,u,T_,v=.6,top=.5,col=(34,36,42)):
    m=wrap(MIST,U*.30+t*26,V*.42+t*52)*.7+wrap(MIST2,U*.2-t*18,V*.3+t*36)*.6;y=V/H+.5;m=np.clip(m*(1-s(top-.3,top+.35,y))+.18*m,0,1)*val(v,t);return im*(1-m[...,None])+f32(col)*m[...,None]
@fx
def TINT(im,t,u,T_,mul=(1,1,1),sat=1.,add=0.):g=im.mean(2,keepdims=True);return (g+(im-g)*sat)*f32(mul)+add
@fx
def SHAKE(im,t,u,T_,a=8.,k=0.,at=0.):
    if t<at:return im
    q=a*(np.exp(-(t-at)*k) if k else 1);return cv2.warpAffine(im,f32([[1.02,0,-W*.01+q*sin(T_*83)],[0,1.02,-H*.01+q*sin(T_*97+1)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
@fx
def FLASH(im,t,u,T_,at=0.,d=.35,col=(235,225,200),v=1.):k=max(0.,1-(t-at)/d)**2 if t>=at else 0.;return im+k*f32(col)*v if k else im
@fx
def DIM(im,t,u,T_,g):return im*g(t)
@fx
def SPEED(im,t,u,T_,a=.6):return speed(im,t,val(a,t))
@fx
def BLUR(im,t,u,T_,b0=10.,b1=0.):return soft(im,b0+(b1-b0)*ease(u))
@fx
def SHOT(im,t,u,T_,at=0.):
    """camera ka parda: 3 frame ke liye gol kala parda band"""
    q=(t-at)*FPS
    if q<-1 or q>5:return im
    k=[1.2,.35,.0,.0,.45,.9,1.2][int(np.clip(q+1,0,6))];return im*np.clip((k*W*.62-rr)/40+.5,0,1)[...,None]
@fx
def VIG(im,t,u,T_,a=.5,r0=.35,r1=.75):q=np.hypot(U/W,V/H*.8);return im*(1-a*s(r0,r1,q))[...,None]
FT={}
def font(n,size,wt=800):
    if (n,size,wt) not in FT:
        f=ImageFont.truetype(D+'font/'+n,size,layout_engine=ImageFont.Layout.RAQM)
        if n=='mukta.ttf':
            try:f.set_variation_by_axes([wt])
            except Exception:pass
        FT[n,size,wt]=f
    return FT[n,size,wt]
def txt(st,size,col=(255,255,255),edge=(10,8,18),ew=6,fn='mukta.ttf',wt=800):
    f=font(fn,size,wt);w=int(f.getlength(st))+60;L=Image.new('RGBA',(w,int(size*1.9)));d=ImageDraw.Draw(L)
    if ew:d.text((30,int(size*1.3)),st,font=f,anchor='ls',fill=(*edge,255),stroke_width=ew,stroke_fill=(*edge,255))
    d.text((30,int(size*1.3)),st,font=f,anchor='ls',fill=(*col,255));q=np.array(L)[...,[2,1,0,3]].astype(f32);q[...,:3]*=q[...,3:]/255;return q
TX={}
@fx
def TEXT(im,t,u,T_,st,X=.5,Y=.5,size=120,col=(255,255,255),at=0.,rot=0.,a=1.,ew=6,pop=True,k=1.,fn='mukta.ttf'):
    if t<at:return im
    if (st,size,col) not in TX:TX[st,size,col]=txt(st,size,col[::-1],ew=ew,fn=fn)
    q=TX[st,size,col];p=np.clip((t-at)/.18,0,1);z=k*((.6+.4*(1-(1-p)**3)+.14*sin(p*pi)) if pop else 1.);h,w=q.shape[:2];M=cv2.getRotationMatrix2D((w/2,h*.53),np.degrees(rot),z);M[:,2]+=[X*W-w/2,Y*H-h*.53];L=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR)*val(a,t)*(p if pop else 1);return im*(1-L[...,3:]/255)+L[...,:3]
def layer(im,q,z,x,y,rot=0.,a=1.,k=(1,1,1),blur=0.,flags=None):
    """premult BGRA tasveer ka (0,0) screen ke (x,y) par"""
    q_=q if isinstance(q,list) else [q];l=int(np.clip(np.floor(np.log2(1/max(z,1e-6))+.35),0,len(q_)-1));p=q_[l];m=2**l;c,s_=cos(rot),sin(rot);L=cv2.warpAffine(p,f32([[z*m*c,-z*m*s_,x],[z*m*s_,z*m*c,y]]),(W,H),flags=cv2.INTER_LINEAR).astype(f32)
    if blur:L=cv2.GaussianBlur(L,(0,0),blur)
    return im*(1-L[...,3:]/255*a)+L[...,:3]*f32(k)*a
def BREATH(x,y,dx,dy,at,d=1.1,r0=30,r1=150,v=.5,col=(225,205,185)):
    """thandi hawa mein saans ki bhaap"""
    def f(im,t,u,T_,key):
        q=(t-at)/d
        if q<=0 or q>=1:return im
        r=r0+(r1-r0)*q**.7;cx,cy=(x+dx*q**.75)*W,(y+dy*q)*H;X,Y=U+W/2-cx,V+H/2-cy;n=soft(wrap(MIST2,U*(24./r)-t*40+at*90,V*(32./r)+t*18),max(3.,r*.05));g=np.exp(-((X/r)**2+(Y/(r*.62))**2))*(.55+.75*n)*sin(pi*q**.8)**1.3*v;return im+(f32(col)-im)*np.clip(g,0,.8)[...,None]
    return f
def BARS(top,bot,t0=0.):
    return lambda im,t,u,T_,key:im*(1-np.clip((np.abs(V)/H-(.5-.11*s(t0,t0+.25,t)))*H+.5,0,1))[...,None]
def CUTIN(name,k=1.,at=0.,cy=.47,hh=470,tilt=-.055,col=(80,26,42),line=(150,96,120),side_=1,fx_=.5,fy=None,sh=5.,look=0.,lit='cut',out=None,sweat=0.,open_=None,bg='rays',zoom=.05):
    """anime wali patti: do safed lakeeron ke beech achanak chehra"""
    def f(im,t,u,T_,key):
        q=t-at
        if q<0:return im
        o=back_(q/.17,1.2);c=1. if out is None else 1-s(out,out+.13,t);hb=hh*o*c/1080*H/2
        if hb<2:return im
        yc=(cy-.5)*H;d=(V-yc)-U*np.tan(tilt);m=np.clip(hb-np.abs(d)+.5,0,1);P=np.zeros((H,W,3),f32)+f32(col);r=np.random.default_rng(int(T_*12));L=np.zeros((H,W),np.uint8)
        if bg=='rays':
            for i in range(54):a=r.random()*2*pi;r0=r.uniform(330,620);p=[(W*fx_+cos(a)*r_*1.35,H/2+yc+sin(a)*r_*.8) for r_ in(r0,r0+900)];cv2.line(L,*[tuple(int(v_) for v_ in q_) for q_ in p],int(r.uniform(60,200)),int(r.uniform(2,8)),cv2.LINE_AA)
        else:
            for i in range(46):y=r.uniform(0,H);x=r.uniform(-300,W);l=r.uniform(300,1100);cv2.line(L,(int(x),int(y+(x-W/2)*np.tan(tilt))),(int(x+l),int(y+(x+l-W/2)*np.tan(tilt))),int(r.uniform(40,170)),int(r.uniform(2,6)),cv2.LINE_AA)
        P+=(L.astype(f32)/255)[...,None]*f32(line)*1.3;P*=(1.25-.7*np.clip(np.abs(d)/(hh/2),0,1))[...,None]
        ex=(1-back_((q-.04)/.22,1.1))*side_;j=sh*np.exp(-q*3.)+1.1;eyes,_,h0=I[name];ey=(np.mean([e[1] for e in eyes])/h0 if eyes else .36) if fy is None else fy;hd=k*(1+zoom*q)
        P=F(name,fx_+ex*.75,cy+(.5-ey)*hd+j*sin(t*61)/H,hd,dh=0,nod=.3,wind=14,look=look,blink=0.,shake=j*.5,lit=lit,open_=open_)(P,t,u,T_,key)
        if sweat and name in I and eyes:
            z=hd*H/h0;sx_,sy_=(fx_+ex*.75)*W+(1062-812)*z,(cy+(.5-ey)*hd)*H+(655-h0/2)*z+(q*70*sweat);g=np.zeros((H,W),f32);X,Y=U+W/2-sx_,V+H/2-sy_;w_=13*z*(1+0*Y)*np.clip((Y+30*z)/(46*z),0.02,1);dd=np.where(Y<14*z,np.abs(X)/np.maximum(w_,.1),np.hypot(X,Y-14*z)/(13*z));mk=np.clip((1-dd)*6,0,1)*(Y>-30*z);P=P*(1-.75*mk[...,None])+f32([250,235,215])*.75*mk[...,None]
        im=im*(1-.45*o*c);im=im*(1-m[...,None])+P*m[...,None];e=np.clip(7.5-np.abs(np.abs(d)-hb)+.5,0,1);g=np.exp(-((np.abs(d)-hb)/22)**2)*.35
        return im+(f32([255,252,248])-im)*np.clip(e,0,1)[...,None]+g[...,None]*f32([120,90,110])
    return f
LIT['cut']=((1.0,.95,.96),(255,235,220),1.0,1)
def sh(bg,c0=None,c1=None,*items,blur=0,dim=1.,lit=None,lamp=None,flip=False):
    def f(t,u,T_):
        v=None
        if callable(bg):im=bg(t,u,T_)
        else:im,v=place(bg,t,u,c0,c1,blur,dim,lamp,flip)
        key=lit or (bg if not callable(bg) else getattr(bg,'key','space'))
        for i in items:im=i(im,t,u,T_,key,v) if getattr(i,'view',0) else i(im,t,u,T_,key)
        return im
    return f
def blk(c=(14,10,8),g=(34,26,18)):
    f=lambda t,u,T_:np.zeros((H,W,3),f32)+f32(c)+np.exp(-((U/900)**2+(V/560)**2))[...,None]*f32(g);f.key='dark';return f
def sp(off=0.,k0=1.,k1=1.08,dim=1.,back=False):
    f=lambda t,u,T_:space(t+off,k0+(k1-k0)*u,back)*dim;f.key='space';return f
def mix2(f1,f2,at=.8,d=.3):
    def f(t,u,T_):a=s(at,at+d,t);return f1(t,u,T_) if a<=0 else f2(t,u,T_) if a>=1 else f1(t,u,T_)*(1-a)+f2(t,u,T_)*a
    return f
def caption(im,T_):
    c=next((c for c in CAPS if c[0]<=T_<c[1]),None)
    if not c:return im
    FN=font('mukta.ttf',68);p=np.clip((T_-c[0])/.14,0,1);k=.86+.14*(1-(1-p)**3)+sin(p*pi)*.05;hi=False;parts=[]
    for q in c[2].split('*'):
        if q:parts.append((q,hi))
        hi=not hi
    tw=sum(FN.getlength(q) for q,_ in parts);L=Image.new('RGBA',(int(tw)+60,150));dr=ImageDraw.Draw(L);x=30
    for fill in(0,1):
        x=30
        for q,h in parts:dr.text((x,105),q,font=FN,anchor='ls',fill=((255,210,63,255) if h else (255,255,255,255)) if fill else (10,8,18,255),**({} if fill else dict(stroke_width=7,stroke_fill=(10,8,18,255))));x+=FN.getlength(q)
    k*=min(1,1760/tw);a=np.array(L)[...,[2,1,0,3]];a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC).astype(f32);h,w=a.shape[:2];x0=(W-w)//2;y0=int(1012-105*k);h=min(h,H-y0);q=a[:h];r=im[y0:y0+h,x0:x0+w];im[y0:y0+h,x0:x0+w]=r*(1-q[...,3:]/255)+q[...,:3]*(q[...,3:]/255);return im
_l=json.load(open(D+'lines.json'));END=_l['end'];N=int(round(END*FPS));CAPS=[];SHOTS=[];STA=None
raw=subprocess.run(['ffmpeg','-v','error','-i',D+'vo_final.wav','-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout;q=np.frombuffer(raw,f32);q=np.sqrt((q[:len(q)//1000*1000].reshape(-1,1000)**2).mean(1));MOUTH=np.convolve(np.clip(q/np.percentile(q,92),0,1),[.25,.5,.25],'same')
def frame(f):
    T_=f/FPS;i=max(0,int(np.searchsorted(STA,T_+1e-6,side='right'))-1);a,b,fn,tr=SHOTS[i];t=T_-a;e=b-a;im=fn(t,min(1.,t/e),T_).astype(f32);nx=SHOTS[i+1][3] if i+1<len(SHOTS) else '';lf=(b-T_)*FPS;kf=t*FPS;sx,sy=2.2*sin(T_*7.3)+1.4*sin(T_*13.1),1.8*sin(T_*6.1+1)
    im=cv2.warpAffine(im,f32([[1.012,0,sx-W*.006],[0,1.012,sy-H*.006]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    if tr=='whip' and kf<5:k=(1-kf/5)**2;im=cv2.warpAffine(im,f32([[1,0,k*500],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT);im=cv2.blur(im,(int(20+k*420)|1,1))
    if nx=='whip' and lf<=3:k=((4-lf)/3)**2 if lf>0 else 1;im=cv2.blur(cv2.warpAffine(im,f32([[1,0,-k*340],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT),(int(20+k*380)|1,1))
    if tr=='zoom' and kf<5:im=zoomblur(im,.42*(1-kf/5)**2)
    if nx=='zoom' and lf<=2.5:im=zoomblur(im,.10*(3.5-lf))
    if tr=='flash' and kf<8:k=(1-kf/8)**2;im=im+k*f32([235,225,200])*.8
    if tr=='black':im=im*s(-.02,.5,t)
    if nx=='black':im=im*s(0,.22,b-T_)
    if tr=='fade' and kf<7:
        g=SHOTS[i-1];k=1-(kf+1)/8;im=im*(1-k)+g[2](g[1]-g[0]+t,1.,T_).astype(f32)*k
    if tr=='glitch' and kf<6 or nx=='glitch' and lf<=2:
        r=np.random.default_rng(f);k=1-kf/7 if kf<6 else .5;im=im.copy()
        for _ in range(9):y=r.integers(0,H-80);hh=r.integers(12,90);im[y:y+hh]=np.roll(im[y:y+hh],int(r.normal(0,110*k)),1)
        d=int(16*k)+2;im=np.dstack([np.roll(im[...,0],d,1),im[...,1],np.roll(im[...,2],-d,1)])
    sm=cv2.resize(im,(W//8,H//8),interpolation=cv2.INTER_AREA);im=im+cv2.resize(cv2.GaussianBlur(np.maximum(sm-165,0),(0,0),5),(W,H))*.32
    im=im*(1-.38*np.clip(((U/W)**2*1.5+(V/H)**2*1.3)*1.9,0,1))[...,None];im=caption(im,T_);r=np.random.default_rng(f);im=im+cv2.resize(r.normal(0,1.5,(H//2,W//2)).astype(f32),(W,H))[...,None]
    im=im*s(0,.35,T_+.12)*s(0,.35,END-T_-.02);return np.clip(im+r.random((H,W,1),dtype=f32),0,255).astype(np.uint8)
