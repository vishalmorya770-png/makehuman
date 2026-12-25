"""Scene 4, "The turn": 14 seconds. He blinks, his mouth moves by itself, time freezes, then runs backwards.

python3 scene04.py stills 24 100 ...   or   python3 scene04.py movie out.mp4
"""
import sys,cv2,numpy as np,engine as e
from engine import s,f32,W,H,FPS
DUR=14;NF=DUR*FPS;FREEZE,REW,SNAP=8.5,9.1,12.1
# speed of time: forward, stopped, backward at double speed, forward again
_t=np.arange(NF*10+1)/(FPS*10);_v=1-s(FREEZE,FREEZE+.12,_t)-2*s(REW,REW+.25,_t)*(1-s(SNAP-.12,SNAP,_t))+.6*s(SNAP+.1,SNAP+.5,_t)
_c=np.concatenate([[0],np.cumsum(_v[:-1])/(FPS*10)])
clock=lambda t:float(np.interp(t,_t,_c))
# mouth movements: start, shape, how far it opens, length
SYL=[(3.2,'oo',.7,.36),(3.7,'aa',.5,.4),(4.15,'ee',.7,.3),(4.5,'oh',.8,.45),(5.2,'aa',.65,.45),(5.7,'ee',.8,.3),(6.,'oh',.9,.4),(6.4,'oo',1.,.27),(6.9,'aa',.55,.3),(7.2,'ee',.7,.22),(7.42,'aa',.65,.3),(7.72,'oh',1.,.25),(7.98,'aa',.78,1.1)]
def mouth(p):
    for a,m,o,d in SYL:
        if a<=p<a+d:return m,o*np.sin(np.pi*(p-a)/d)**.7
    return None,0.
def lids(p):
    """half-closed after the first blink, with one slow flutter"""
    for a,b,k in((.90,.95,'half'),(.95,1.30,'closed'),(5.55,5.68,'closed')):
        if a<=p<b:return k
    return 'open' if p<.90 else 'half'
def shot(f):
    t=f/FPS;p=clock(t);p2=np.floor(p*12)/12  # the drawn face changes on every second frame
    m,o=mouth(p2);_,js=mouth(p);jaw={'aa':20,'oh':13,'ee':5,'oo':7}.get(m,0)*js;ey=lids(p)
    after=t>SNAP
    if after:m,o,jaw=None,0,0;ey='closed' if t<SNAP+.17 else 'half' if t<SNAP+.25 else 'open'
    odd=s(3,8.2,p)*(not after)
    k=s(0,FREEZE,t);h=1240-330*k+190*s(REW,SNAP,t)-250*s(SNAP,SNAP+.13,t)-25*s(SNAP+.2,DUR,t);cy=655-55*k+25*s(REW,SNAP,t)-32*s(SNAP,SNAP+.13,t)
    sh=1.2+3*odd*(t<FREEZE)+7*(REW<t<SNAP)+46*np.exp(-max(0,t-SNAP)*6)*after;q=0 if FREEZE<t<REW else 1
    cx=1752+q*sh*(np.sin(t*7.1)+.6*np.sin(t*15.7+1));cy+=q*sh*.8*(np.sin(t*8.3+2)+.6*np.sin(t*18.1))
    pulse=.18*s(3.2,5,t)*(.6+.4*np.sin(t*5))+.45*s(7,FREEZE,t)+.45*s(FREEZE,FREEZE+.2,t)
    if after:pulse=.25+.8*np.exp(-(t-SNAP)*1.6)
    ln=(1.,1.,1.)
    if REW-.1<t<SNAP:ln=tuple(.18+.82*np.exp(-((((t-REW)*2.6-(2-i)/3+.5)%1-.5)/.2)**2) for i in range(3))  # light runs from the bottom line up
    j=np.random.default_rng(f//2);sp=(16+60*odd)*odd*(.6+.4*np.sin(t*3.1))
    ec=() if odd<.05 else ((-sp-j.uniform(0,8),-5*odd,.34*odd,(1.25,.95,.8)),(sp+j.uniform(0,8),4*odd,.34*odd,(.7,1.,1.35)))
    c=e.Shot(4+p,(cx,cy,h),eyes=ey,mouth=m,open=o,jaw=jaw,tilt=-.034*odd,head=(0,7*odd-10*after*np.exp(-max(0,t-SNAP)*5)),
        glow=pulse,lines=ln,push=1.0+(1240-h)/330*.6,soft=4+4*k,echo=ec,wind=1.)
    return c,t
def glitch(im,f,a):
    """Rewind damage: sliding strips and separated colours."""
    r=np.random.default_rng(900+f//2);o=im.copy();d=int(3+6*a);o[:,d:,2]=im[:,:-d,2];o[:,:-d,0]=im[:,d:,0]
    for _ in range(int(3+5*a)):
        y=r.integers(0,H-90);h=r.integers(6,90);o[y:y+h]=np.roll(o[y:y+h],int(r.normal(0,34*a)),1)
    y=(np.arange(H)-(H*1.15-(f*37)%(H*1.3)));return o+(np.exp(-(y/60.)**2)*16*a)[:,None,None].astype(f32)*f32([.5,.9,1.4])
def frame(f):
    c,t=shot(f);im=e.draw(c,f);fz=s(FREEZE,FREEZE+.1,t)*(1-s(SNAP,SNAP+.1,t))
    if fz>0:  # colour drains from the world while time is broken; gold stays
        g=im.mean(2,keepdims=True);warm=np.clip((im[...,2:]-im[...,:1]-95)/70,0,1);im=im+(g*f32([1.08,1.,.94])-im)*(.52*fz*(1-warm))
    a=s(REW,REW+.2,t)*(1-s(SNAP-.05,SNAP+.12,t))
    if a>0:im=glitch(im,f,a)
    fl=np.exp(-((t-SNAP)/.05)**2)*.75;im=im*(1-fl)+f32([205,235,255])*fl
    return e.finish(im,f)
if __name__=='__main__':
    e.load()
    if sys.argv[1]=='stills':e.stills(frame,[int(x) for x in sys.argv[3:]],sys.argv[2])
    else:e.movie(frame,NF,sys.argv[2])
