"""Scene 3, "Strange event": 14 seconds. The world stands still. He spins round, and his own faces hang in the air
like pieces of a broken mirror. python3 scene03.py stills OUTDIR 24 100 ...   or   python3 scene03.py movie out.mp4
"""
import sys,cv2,numpy as np,engine as e
from engine import s,f32,W,H,FPS,U,VV
DUR=14;NF=DUR*FPS;T1,T2=1.5,10.2  # the two spins
WT=9.0                            # the world clock never moves in this scene
A3=np.load(e.S+'art03.npz');ART={k:A3[k] for k in('back','side','shock','angry','worried')};SHOCK=A3['shockface']
PIV=1756;ORG={'back':(672,0),'side':(1075,-28)}  # where each half-size view sits on the master canvas
def view(name,sx,swing,look=0.):
    im=ART[name];ox,oy=ORG[name]
    def f(c):
        z=H/c.h;X=(U-W/2+.5)/z+c.cx;Y=(VV-H/2+.5)/z+c.cy;b=.5-.5*np.cos(2*np.pi*c.t/2.9)
        hd=1-s(560,800,Y);hair=np.maximum(s(230,480,np.hypot(X-PIV,(Y-330)*.9)),0)*(1-s(640,760,Y));x=PIV+(X-PIV-look*hd-swing*hair)/sx;y=Y+13*b*(1-s(1350,2330,Y))
        C=cv2.remap(im,((x-ox)/2-.25).astype(f32),((y-oy)/2-.25).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);return C,X,Y,z
    return f

# ---------- broken mirror pieces ----------
def pieces(name,seed,n=9):
    """cut one face into glass pieces: [picture, corner, centre, random numbers]"""
    r=np.random.default_rng(seed);im=ART[name];h=832;yy,xx=np.mgrid[0:h,0:h].astype(f32);out=[]
    # cracks run outwards from one point of impact, with a second crack across each wedge
    hit=np.array([416+r.uniform(-90,90),400+r.uniform(-70,110)]);A=(np.arange(n)+r.uniform(-.34,.34,n))/n*2*np.pi+r.random()
    edge=lambda a:1/max(abs(np.cos(a))/372,abs(np.sin(a))/388)  # distance to the picture frame, measured from its middle
    P1=[];P2=[]
    for a in A:
        d=np.array([np.cos(a),np.sin(a)]);far=np.array([416.,408.])+d*min(edge(a),440)*r.uniform(.74,1.04);P2.append(far);P1.append(hit+(far-hit)*r.uniform(.30,.62))
    poly=[]
    for i in range(n):
        j=(i+1)%n;poly+=[[hit,P1[i],P1[j]]]
        poly+=[[P1[i],P2[i],P2[j],P1[j]]] if r.random()<.55 else [[P1[i],P2[i],P2[j]],[P1[i],P2[j],P1[j]]]
    for q in poly:
        m=np.zeros((h,h),np.uint8);cv2.fillPoly(m,[np.int32(q)],1)
        if m.sum()<900:continue
        ys,xs=np.where(m);y0,y1,x0,x1=max(0,ys.min()-6),ys.max()+7,max(0,xs.min()-6),xs.max()+7;q=np.s_[y0:y1,x0:x1];m=m[q]
        d=cv2.distanceTransform(cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT),cv2.DIST_L2,5)[1:-1,1:-1];sh=np.clip(d/2,0,1)
        F=im[q].astype(f32);g=(xx[q]*.8+yy[q])/h;sheen=.13+.10*np.exp(-((g-r.uniform(.4,1.3))/.09)**2)
        a=F[...,3]/255*.80;col=F[...,:3]*.80*f32([1.10,1.0,.90])+f32([205,180,165])*(sheen*(1-a))[...,None];a=a+sheen*(1-a)
        ed=np.exp(-((d-2.5)/2.)**2)*(.55+.45*r.random());col=col*(1-ed[...,None])+f32([225,232,250])*ed[...,None];a=a*(1-ed)+ed
        out.append((np.dstack([col,a*255])*sh[...,None],(x0,y0),np.array([xs.mean(),ys.mean()]),r.random(4)))
    return out
# face, place on screen at the reference camera, size, depth (1 = beside him), arrival time, lean
ECHO=[('shock',1130,350,430,.80,3.3,-.10),('angry',1560,300,560,.95,4.5,.12),('worried',1290,760,360,.70,5.5,.07),('shock',1760,770,420,.85,6.2,-.16),('angry',905,170,250,.50,6.8,.10),
      ('worried',1405,95,230,.45,7.1,-.06),('angry',150,250,520,.95,11.3,-.12),('shock',330,690,400,.75,11.7,.10),('worried',560,170,270,.50,12.,.05)]
PIECES=[pieces(x[0],40+i) for i,x in enumerate(ECHO)]
REF=(2330.,1090.,1900.)
def echoes(t,cam):
    zr=H/REF[2];z=H/cam[2]
    def paint(im):
        for i in np.argsort([x[4] for x in ECHO]):
            _,x,y,size,d,t0,lean=ECHO[i];u=t-t0
            if u<=0:continue
            k=1-(1-min(1,u/.45))**3;zz=(z/zr)**d;late=s(12.9,14.,t)
            cx=W/2+(x-W/2)*zz-(cam[0]-REF[0])*z*d;cy=H/2+(y-H/2)*zz-(cam[1]-REF[1])*z*d;sc=size*zz/832
            spread=1.025+.012*np.sin(t*.8+i)+1.5*(1-k)+.30*late;sh=late*3.0
            for P,(px,py),c,r in PIECES[i]:
                th=lean+(r[0]-.5)*.09*np.sin(t*.55+r[1]*6.28)+(1-k)*(r[0]-.5)*2.2+late*(r[2]-.5)*.5;ca,sa=np.cos(th)*sc,np.sin(th)*sc
                o=(c-[416,400])*spread+[4*np.sin(t*.7+r[2]*6.28),4*np.cos(t*.6+r[3]*6.28)];cl,sl=np.cos(lean)*sc,np.sin(lean)*sc
                gx=cx+cl*o[0]-sl*o[1]+sh*np.sin(t*61+r[3]*9);gy=cy+sl*o[0]+cl*o[1]+sh*np.cos(t*57+r[2]*9)
                R=int(np.hypot(*P.shape[:2])*sc/2+4)+int(30*sc);x0,x1,y0,y1=max(0,int(gx)-R),min(W,int(gx)+R),max(0,int(gy)-R),min(H,int(gy)+R)
                if x1-x0<2 or y1-y0<2:continue
                q=c-[px,py];M=f32([[ca,-sa,gx-x0-ca*q[0]+sa*q[1]],[sa,ca,gy-y0-sa*q[0]-ca*q[1]]])
                L=cv2.warpAffine(P,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if sc>.6 else cv2.INTER_LINEAR)*(k*(.80+.10*np.sin(t*.9+r[1]*6.28)))
                im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-L[...,3:]/255)+L[...,:3]*(1+.9*np.exp(-u*5)+.12*np.sin(t*1.7+r[0]*6.28))
            if u<.6:  # flash as the face appears
                g=np.exp(-((U[::4,::4]-cx)**2+(VV[::4,::4]-cy)**2)/(2*(size*.55)**2)).astype(f32)*np.exp(-u*9)*.55;im+=cv2.resize(g,(W,H))[...,None]*f32([235,215,190])
        return im
    return paint
# ---------- spins: view, width of the view, blur, hair drag; one entry for each frame ----------
SPIN=[('front',.86,40,-20),('front',.62,110,-45),('side',.80,120,-55),('side',1.,70,-55),('side',.78,120,-50),('back',.62,110,-60),('back',.90,50,-48),('back',1.04,16,-30),('back',1.02,0,-14),('back',1.,0,0)]
BACK=[('back',.86,40,20),('back',.60,110,45),('side',.78,120,50),('side',1.,70,55),('side',.80,120,50),('front',.62,110,60),('front',.90,50,45),('front',1.04,16,30),('front',1.02,0,12)]
def squeeze(sx):
    """front view turned part of the way, drawn from the full layers"""
    def f(c):
        q=c.sprite;c.sprite=None;C,X,Y,z=e.character(c);c.sprite=q;px=(PIV-c.cx)*z+W/2
        return cv2.warpAffine(C,f32([[sx,0,px*(1-sx)],[0,1,0]]),(W,H)),X,Y,z
    return f
def shot(f):
    t=f/FPS;a=s(T1,T1+.42,t);b=s(T2,T2+.45,t);out=s(T2+.4,DUR,t)
    k=s(T1+.4,T2,t);cx=1755+(2290-1755)*a+110*k-(2400-1770)*b;cy=930-25*s(0,T1,t)+120*a-40*k-(985-760)*b-70*out;h=1900-90*s(0,T1,t)+90*a-170*k-(1730-1400)*b-290*out
    hit=np.exp(-max(0,t-T1-.3)*7)*(t>T1+.3)+np.exp(-max(0,t-T2-.3)*7)*(t>T2+.3);cx+=26*hit*np.sin(t*41)+2*np.sin(t*1.9);cy+=18*hit*np.sin(t*37)+2*np.sin(t*2.3)
    ant=s(T1-.28,T1-.05,t)*(t<T1+.1)
    c=e.Shot(4+t,(cx,cy,h),world_t=WT,wind=0.,push=.9+.35*(1900-h)/500,pan=(cx-1755)*.10,soft=3+1.5*b,head=(9*ant,12*ant))
    c.eyes='open'
    if .62<=t<.75:c.eyes='closed'
    elif t>=.75:c.eyes=SHOCK
    if 12.35<=t<12.45:c.eyes='closed'
    c.glow=.75*s(12.2,13.6,t)+.12
    for T,tab in((T1,SPIN),(T2,BACK)):
        i=int(round((t-T)*FPS))
        if 0<=i<len(tab):
            v,sx,c.blur,c.swing=tab[i];c.sprite=squeeze(sx) if v=='front' else view(v,sx,c.swing)
        elif T==T1 and i>=len(tab) and t<T2:
            # he searches the air: head left, then right as each face appears
            lk=-10*s(2.5,2.9,t)+34*s(3.35,3.6,t)-12*s(5.5,5.8,t)+8*s(6.2,6.5,t);st=t-T1-len(tab)/FPS;c.sprite=view('back',1.,14*np.exp(-st*3.2)*np.sin(st*9),lk)
        elif T==T2 and i>=len(tab):st=t-T2-len(tab)/FPS;c.swing=-22*np.exp(-st*3)*np.sin(st*9)
    ec=echoes(t,(cx,cy,h));c.behind=lambda im:ec(e.leaves(im,WT,(cx,cy,h)));return c,t
def frame(f):
    c,t=shot(f);im=e.draw(c,f);g=im.mean(2,keepdims=True);warm=np.clip((im[...,2:]-im[...,:1]-105)/70,0,1)
    im=im+(g*f32([1.12,1.,.90])-im)*(.30*(1-.8*warm))  # still, cold air
    return e.finish(im,f)
if __name__=='__main__':
    e.load()
    if sys.argv[1]=='stills':e.stills(frame,[int(x) for x in sys.argv[3:]],sys.argv[2])
    else:e.movie(frame,NF,sys.argv[2])
