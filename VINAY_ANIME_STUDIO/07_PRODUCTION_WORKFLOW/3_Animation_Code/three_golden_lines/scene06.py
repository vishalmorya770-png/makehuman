"""Scene 6, "Loop": 5 seconds. A whip of the camera lands on scene 1, which then plays backwards to its own first
frame, so the last frame of the film runs straight into the first.
python3 scene06.py stills OUTDIR 0 40 ...   or   python3 scene06.py movie out.mp4"""
import sys,cv2,numpy as np,engine as e,scene01 as one
from engine import s,FPS
from scene04 import glitch
from scene05 import whip
DUR=5;NF=DUR*FPS;LAND,BACK=.25,1.9
def when(t):
    """moment of scene 1 shown at time t: it holds, then runs back to the start"""
    if t<BACK:return 4.5+.35*t
    u=(t-BACK)/(DUR-BACK);return (4.5+.35*BACK)*(1-(.12*u+.88*u*u*(3-2*u)))
def frame(f):
    t=f/FPS;q=when(t);c=one.state(q,f);im=e.draw(c,f);x=1-s(0,LAND,t)
    im=whip(im,x,1)
    a=s(BACK,BACK+.2,t)*(1-s(DUR-.8,DUR-.25,t))
    if a>.02:im=glitch(im,f,.7*a)
    return e.finish(im,f if f<NF-1 else 0)
if __name__=='__main__':
    e.load()
    if sys.argv[1]=='stills':e.stills(frame,[int(x) for x in sys.argv[3:]],sys.argv[2])
    else:e.movie(frame,NF,sys.argv[2])
