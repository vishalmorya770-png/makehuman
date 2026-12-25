"""Scene 5, "Resolve": 9 seconds. His face hardens, his fists close, the wind returns and each heartbeat lights the lines.
python3 scene05.py stills OUTDIR 0 40 ...   or   python3 scene05.py movie out.mp4"""
import sys,cv2,numpy as np,engine as e
from engine import s,f32,W,H,FPS
DUR=9;NF=DUR*FPS;FIST,HERO,CLOSE=3.35,4.75,3.85  # cut to the hand, cut to the wide shot, the fist closes
COUNT=(5.0,5.75,6.5,7.25,8.0)                     # one flash of light for each second of the countdown
def whip(im,x,way):
    """fast sideways camera move: x is its strength from 0 to 1, way is -1 or 1"""
    if x<=0:return im
    m=cv2.warpAffine(im,f32([[1,0,way*700*x*x],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT);return cv2.blur(m,(max(1,int(420*x)),1),borderType=cv2.BORDER_REFLECT)
def frame(f):
    t=f/FPS;c=None
    if t<FIST:
        k=s(0,FIST,t);b=s(1.05,1.75,t);h=1120-230*k;cx=1752+3*np.sin(t*2.1);cy=640-30*k+3*np.sin(t*2.7)
        c=e.Shot(18+t,(cx,cy,h),push=1.1+.5*k,soft=5.5,wind=.25+.9*s(1.2,2.6,t),head=(0,10*b),glow=.15+.75*s(1.,2.4,t))
        c.eyes='closed' if .62<=t<.76 else f'brow{max(1,min(12,int(1+11*b)))}' if t>1.05 else 'open'
    elif t<HERO:
        u=t-CLOSE;hit=np.exp(-max(0,u)*7)*(u>0);k=(t-FIST)/(HERO-FIST);h=1250-150*k-60*hit;cx=1180+15*hit*np.sin(t*60);cy=2880+20*k+13*hit*np.sin(t*53)
        # the drawn fist replaces the open hand on the beat, hidden by a two-frame squeeze
        c=e.Shot(18+t,(cx,cy,h),push=1.5,soft=9.,wind=1.2,body='fists' if u>=0 else None,eyes='brow12',pan=-150)
    else:
        u=t-HERO;k=s(0,DUR-HERO,u);h=3330-250*k-150*np.exp(-u*5);cx=1755;cy=1700-100*k
        be=max([np.exp(-(t-q)*4.5) for q in COUNT if t>=q],default=0.);cx+=10*be*np.sin(t*43);cy+=8*be*np.sin(t*39)
        c=e.Shot(18+t,(cx,cy,h),push=.25+.3*k,soft=0,wind=1.55,body='fists',eyes='brow12',head=(0,10),glow=.55+.75*be)
        c.lines=tuple(1. if (COUNT.index(max([q for q in COUNT if q<=t],default=COUNT[0]))%3)==i else .5 for i in(2,1,0))
    c.behind=lambda im:e.leaves(im,c.t*1.6,(c.cx,c.cy,c.h),1. if t>1.4 else s(.8,1.4,t));im=e.draw(c,f)
    if FIST<=t<HERO:
        u=t-CLOSE
        if u>=0:  # gold light bursts from the closed hand
            z=H/c.h;x,y=(990-c.cx)*z+W/2,(3060-c.cy)*z+H/2;r=np.hypot(e.U[::4,::4]-x,e.VV[::4,::4]-y);im+=cv2.resize((np.exp(-(r/260)**2)*.30*np.exp(-u*3.5)+np.exp(-((r-900*u)/55)**2)*.30*np.exp(-u*5)).astype(f32),(W,H))[...,None]*f32([60,170,255])
    x=s(DUR-.20,DUR,t+1/FPS)
    im=whip(im,x,-1)
    # the world is still cold when he starts and warms as he decides
    cold=.30*(1-s(1.,2.4,t))
    if cold>0:g=im.mean(2,keepdims=True);im=im+(g*f32([1.12,1.,.90])-im)*cold
    return e.finish(im,f)
if __name__=='__main__':
    e.load()
    if sys.argv[1]=='stills':e.stills(frame,[int(x) for x in sys.argv[3:]],sys.argv[2])
    else:e.movie(frame,NF,sys.argv[2])
