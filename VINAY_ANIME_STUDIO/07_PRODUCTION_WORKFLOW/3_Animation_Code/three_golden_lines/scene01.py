"""Scene 1, "Hook": 7 seconds. The gold lines run backwards; he touches his neck in shock; the ticking stops.
python3 scene01.py stills OUTDIR 0 40 ...   or   python3 scene01.py movie out.mp4"""
import sys,numpy as np,engine as e
from engine import s,f32,W,H,FPS
DUR=7;NF=DUR*FPS;OUT=1.75;TOUCH=3.35;STOP=5.35  # pull back, hand on neck, ticking stops
TICKS=[.25+.5*i for i in range(11) if .25+.5*i<STOP]
SHOCK=np.load(e.S+'art03.npz')['shockface']
def running(t,rate=2.):
    """light jumps from the bottom line to the top one, a step for each part of a tick"""
    return tuple(.22+.78*np.exp(-((((t-.25)*rate-(2-i)/3+.5)%1-.5)/.17)**2) for i in range(3))
def state(t,f):
    k=s(OUT,OUT+.75,t);h=500-40*s(0,OUT,t)+690*k-150*s(2.6,DUR,t);cx=1850-20*s(0,OUT,t)-65*k;cy=905-225*k+22*s(2.6,DUR,t)
    hit=np.exp(-max(0,t-TOUCH)*6)*(t>TOUCH);sh=1.+1.5*k;cx+=sh*np.sin(t*2.3)+9*hit*np.sin(t*39);cy+=sh*np.sin(t*2.9+1)+9*hit*np.sin(t*35)
    u=np.clip((t-(TOUCH-.42))/.42,0,1);v=1-(1-u)**3;over=22*np.exp(-max(0,t-TOUCH)*8)*np.sin(max(0,t-TOUCH)*22)
    hand=None if t<TOUCH-.42 else (-4+280*(1-v),84+790*(1-v)-over+3*np.sin(t*13)*(t>TOUCH+.4),.22*(1-v))
    c=e.Shot(4+t,(cx,cy,h),push=.95+.5*(1240-h)/700,soft=4.5+2*(1-k),hand=hand,head=(-9*s(TOUCH-.1,TOUCH+.12,t),6*hit-5*s(2.2,2.5,t)),tilt=.012*s(TOUCH-.1,TOUCH+.2,t))
    ey='open' if t<2.35 else 'closed' if t<2.47 else SHOCK
    if 5.0<=t<5.12:ey='closed'
    c.eyes=ey;c.lines=running(t) if t<STOP else (1.,1.,1.)
    beat=max([np.exp(-(t-q)*5) for q in TICKS if t>=q],default=0.)
    c.glow=(.45+.65*beat+.35*hit) if t<STOP else .22+1.1*np.exp(-(t-STOP)*3.2)
    c.behind=lambda im:e.leaves(im,c.t,(cx,cy,h),k);return c
def frame(f):
    return e.finish(e.draw(state(f/FPS,f),f),f)
if __name__=='__main__':
    e.load()
    if sys.argv[1]=='stills':e.stills(frame,[int(x) for x in sys.argv[3:]],sys.argv[2])
    else:e.movie(frame,NF,sys.argv[2])
