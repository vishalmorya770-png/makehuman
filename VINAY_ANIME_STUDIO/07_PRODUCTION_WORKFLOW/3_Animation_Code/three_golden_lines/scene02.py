"""Scene 2, "Setup": 11 seconds. He pulls at his collar and looks round; the wind, mist and leaves stop dead;
then a voice speaks behind him. python3 scene02.py stills OUTDIR 0 40 ...   or   python3 scene02.py movie out.mp4"""
import sys,numpy as np,engine as e
from engine import s,f32,FPS
DUR=11;NF=DUR*FPS;STILL,VOICE=3.1,6.5
_t=np.arange(NF*10+1)/(FPS*10);_v=1-s(STILL-.25,STILL+.15,_t);_c=np.concatenate([[0],np.cumsum(_v[:-1])/(FPS*10)]);_c+=9.-_c[-1]  # stops at 9, where scene 3 begins
SHOCK=np.load(e.S+'art03.npz')['shockface']
KEY=[(0,0,0),(.7,0,0),(.85,-12,0),(1.7,-12,0),(1.85,12,0),(2.9,12,0),(3.35,0,-3),(4.2,0,-3),(4.35,-13,0),(5.2,-13,0),(5.32,13,0),(6.3,13,0),(6.45,0,0),(11,0,0)]  # where the eyes look
def frame(f):
    t=f/FPS;w=float(np.interp(t,_t,_c));calm=s(STILL-.2,STILL+.5,t)
    k=s(0,DUR,t);jump=s(VOICE+.35,VOICE+.65,t);h=2050-260*k-330*jump-60*s(VOICE+1,DUR,t);cx=1755+30*np.sin(t*.35);cy=1085-120*k-165*jump
    hit=np.exp(-max(0,t-VOICE-.5)*6)*(t>VOICE+.5);cx+=12*hit*np.sin(t*40);cy+=10*hit*np.sin(t*36)
    tug=sum(a*np.exp(-((t-q)/d)**2) for q,a,d in((.55,26,.16),(1.05,17,.14),(2.2,22,.18),(4.75,13,.25),(5.9,10,.2)))+16*jump+1.6*np.sin(t*47)*s(VOICE,VOICE+.6,t)
    lx=float(np.interp(t,[q[0] for q in KEY],[q[1] for q in KEY]));ly=float(np.interp(t,[q[0] for q in KEY],[q[2] for q in KEY]))
    blink=any(a<=t<a+.13 for a in(.72,1.74,3.7,5.2,VOICE+.42))
    c=e.Shot(4+t,(cx,cy,h),world_t=w,wind=1-calm,body='collar',tug=tug,push=.8+.45*(2050-h)/650,soft=3.,head=(lx*1.5,-6*jump+4*np.exp(-((t-STILL-.3)/.4)**2)),tilt=lx*.0011)
    c.eyes='closed' if blink else SHOCK if t>VOICE+.5 else e.look(e.FT[0],lx,ly) if lx or ly else 'open'
    c.glow=.12+.5*np.exp(-((t-STILL)/.35)**2)+.45*jump*(.7+.3*np.sin(t*5))
    c.behind=lambda im:e.leaves(im,w,(cx,cy,h));im=e.draw(c,f)
    g=im.mean(2,keepdims=True);warm=np.clip((im[...,2:]-im[...,:1]-105)/70,0,1);return e.finish(im+(g*f32([1.12,1.,.90])-im)*(.30*calm*(1-.8*warm)),f)
if __name__=='__main__':
    e.load()
    if sys.argv[1]=='stills':e.stills(frame,[int(x) for x in sys.argv[3:]],sys.argv[2])
    else:e.movie(frame,NF,sys.argv[2])
