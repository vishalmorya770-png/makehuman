"""shots 192-225 ki harkat"""
from plan3 import *
import plan3 as _p3
R={}; CUT={}; XF={}
def shot(g):
    def d(f): R[g]=f; return f
    return d
@shot(192)
def _(d): return Shot(192,d,src=5,fg='N',cam=(Cam(0,0,0,1.14,cx=.5,cy=.5),Cam(0,0,.05,1.18,cx=.5,cy=.5)),env='station',face=False,lamps=[],teal=lambda t:.03+1.2*(1-ss(.25,1.05,t)))
@shot(193)
def _(d):
    s=Shot(193,d,fg=lambda p:M.sam(p,'fg',[(.497,.65),(.497,.55),(.497,.80)],[(.40,.7),(.6,.7)],(.45,.505,.545,.945)),cam=(Cam(0,-.05,0,1.12,cx=.5,cy=.46),Cam(0,.02,.05,1.10,cx=.5,cy=.55)),env='station',face=False,acts=lambda s:[('bg',Pend(.138,.05,.36,.03,.5,.035)),('bg',Pend(.885,.05,.36,.03,.55,.035,1.)),('fg',Mv(Tr(1.,.8),Z0))],fog=(.62,NIGHT),fogf=.30); return s
@shot(194)
def _(d): return Shot(194,d,cam=In(.08,(.52,.38),f=1.08),env='station',blinks=[1.0],body=1.4,gaze=((0,-.3,.6),(.40,.2,-.1)),head_=((0,.01,0,0,.06),(.35,.6,0,0,-.08)),acts=lambda s:[('fg',P(.54,.72,130,Z0,lambda t:34*ease(seg(t,.1,1.1))))],post=lambda s:[lambda o,t,c:breathcloud(o,t,c,.53,.34,1.3,a=.35)])
@shot(195)
def _(d): return Shot(195,d,fg=lambda p:np.maximum(fgmask_(p,'S'),M.sam(p,'bk',[(.50,.40),(.50,.55),(.505,.80),(.46,.62)],[(.40,.6),(.6,.6)],(.43,.34,.56,.95))),cam=(Cam(0,.06,0,1.14,cx=.5,cy=.62),Cam(0,-.03,.05,1.10,cx=.5,cy=.46)),env='station',face=False,lamps=[],fogf=.10,acts=lambda s:[('fg',breath(560,4,2.8)),('fg',Hd(.497,.39,.030,.055,Tr(.02,.8),Ez(.8,1.6,.10))),('bg',sky(.22,.36,7,1))],post=lambda s:[twinkle(s,.05,.34,.95,.62,18)])
@shot(196)
def _(d): return Shot(196,d,fg='N',cam=(Cam(-.03,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.0,3.1,cx=.507,cy=.52)),eas=lambda u:ease(u)**1.6,env='dark',face=False,lamps=[],fog=None,fogf=0,post=lambda s:[twinkle(s,.02,.02,.98,.42,16),darkfog(.507,.53,.012,.05,.55,(12,10,8),8)])
@shot(197)
def _(d): return Shot(197,d,fg='P',cam=(Cam(-.05,0,0,1.06,cx=.46,cy=.5),Cam(.03,0,.12,1.12,cx=.56,cy=.48)),env='dark',face=False,lamps=[],fog=None,fogf=0,acts=lambda s:[('fg',breath(560,4,3.4)),('fg',Hd(.62,.32,.03,.05,Tr(.015,.6),Tr(.05,.5)))],post=lambda s:[twinkle(s,.70,.38,.86,.62,10,r=9),beam(.70,.20,.18,1.0,.05,.22,(190,160,110),.10)])
CUT[197]=lambda d:[(wt(197,7,3.3)-.1,(Cam(0,0,0,1.75,cx=.62,cy=.45),Cam(0,0,.10,1.95,cx=.62,cy=.42)))]
@shot(198)
def _(d): return Shot(198,d,fg='S',cam=In(.08,(.50,.42),f=1.06),env='dark',lamps=[],fog=None,fogf=0,face=False,acts=lambda s:[('fg',breath(900,6,3.)),('fg',Sw(.44,.16,.20,.16,5,1.5)),('fg',Hd(.42,.34,.18,.34,Tr(.006,.6),Z0))],post=lambda s:[twinkle(s,.82,.65,.95,.86,8,r=16)])
@shot(199)
def _(d): return Shot(199,d,fg='L',cam=In(.08,(.52,.45),f=1.08),env='dark',lamps=[],fog=None,fogf=0,face=False,acts=lambda s:[('fg',breath(930,9,2.4)),('fg',Sw(.60,.18,.18,.18,9,1.8)),('fg',Hd(.52,.42,.16,.36,Tr(.010,.7),Ez(.2,1.5,.03)))],post=lambda s:[beam(1.,.1,.45,.6,.06,.2,(190,160,110),.09)])
@shot(200)
def _(d):
    a=3.75
    def run(q): return Shot(200,q,cam=(Cam(0,0,0,1.10,cx=.5,cy=.44),Cam(0,0,.02,1.14,cx=.5,cy=.42)),env='dark',fog=None,fogf=.05,hh=.0080,hairk=2.6,body=1.6,acts=lambda s:[('fg',Mv(lambda t:12*sin(pi*3.0*t),lambda t:-26*abs(sin(pi*3.0*t)),lambda t:.030*sin(pi*3.0*t),(.5,1.),lambda t:.94+.12*t/q)),('fg',P(.355,.62,120,lambda t:26*sin(pi*3.0*t),lambda t:-46*sin(pi*3.0*t))),('fg',P(.60,.55,120,lambda t:-20*sin(pi*3.0*t),lambda t:44*sin(pi*3.0*t))),('bg',Mv(Z0,Z0,None,(.5,.45),lambda t:1.05+.10*(t%1.2)/1.2*0+.05*t))],post=lambda s:[lines_(.5,.42,-1,99,26,4,.24,.62),shade(lambda t:1+.0*t),puff(.5,.95,.3,.10,(90,80,75),.35,.7),puff(.5,.95,1.6,.10,(90,80,75),.35,.7)])
    def still(q): return Shot(206,q,fg=bk206,cam=(Cam(0,0,0,1.35,cx=.51,cy=.36),Cam(0,0,.05,1.38,cx=.51,cy=.34)),env='dark',face=False,lamps=[],fog=None,fogf=0,hh=.0006,acts=lambda s:[('fg',breath(620,3,4.))],post=lambda s:[twinkle(s,.2,.42,.8,.9,14),flash(0,.45,(180,190,200),6)])
    return auto_seq([(a,run),(0,still)],d)
def bk206(p): return M.clean(np.maximum.reduce([fgmask_(p,'S'),M.sam(p,'hd',[(.51,.20),(.51,.12),(.51,.35)],[(.35,.2),(.65,.2)],(.42,.06,.60,.45)),M.sam(p,'bd',[(.51,.60),(.40,.80),(.64,.80),(.51,.9)],[(.28,.6),(.76,.6)],(.31,.36,.71,1.))]))
class Shards:
    """toote kaanch ke tukde khud judte hue"""
    def __init__(s,sc,polys,seed=6,n=11,t_rise=2.5,t_a=3.75,t_b=5.05,miss=.5):
        s.sc=sc; im=sc.p.im.astype(f32); r=np.random.default_rng(seed); s.S=[]; s.end=t_b+.25; full_=np.zeros((H,W),f32); tr=[]
        for P0 in polys:
            q=np.float32([(x*W,y*H) for x,y in P0]); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(q)],255); full_=np.maximum(full_,m/255.); x0,y0,w,h=cv2.boundingRect(np.int32(q)); pt=[tuple(map(float,v)) for v in q]; k=0
            while k<n:
                p_=(r.uniform(x0+8,x0+w-8),r.uniform(y0+8,y0+h-8))
                if m[int(p_[1]),int(p_[0])]: pt.append(p_); k+=1
            sd=cv2.Subdiv2D((x0-2,y0-2,w+4,h+4)); [sd.insert(p_) for p_ in pt]
            for T in sd.getTriangleList().reshape(-1,3,2):
                c=T.mean(0)
                if not(0<=c[0]<W and 0<=c[1]<H) or not m[int(c[1]),int(c[0])]: continue
                tr.append(T)
        order=r.permutation(len(tr)); miss_=set(order[:int(len(tr)*miss)])
        for i,T in enumerate(tr):
            a,b=np.floor(T.min(0)).astype(int)-4,np.ceil(T.max(0)).astype(int)+4; a=np.maximum(a,0); w,h=b-a; m=np.zeros((h,w),np.uint8); cv2.fillConvexPoly(m,np.int32((T-a)*16),255,cv2.LINE_AA,4); e=np.zeros((h,w),np.uint8); cv2.polylines(e,[np.int32((T-a)*16)],True,255,2,cv2.LINE_AA,4); al=m.astype(f32)/255; col=im[a[1]:b[1],a[0]:b[0]]
            if col.shape[:2]!=al.shape: continue
            s.S.append(dict(o=a.astype(f32),c=T.mean(0),al=al,ed=e.astype(f32)/255*al,col=col,miss=i in miss_,off=f32([r.uniform(-330,330),r.uniform(120,430)]),rot=r.uniform(-2.6,2.6),ta=r.uniform(t_a,t_b),ph=r.random()*6,rise=t_rise+r.uniform(0,.5)))
        s.full=cv2.GaussianBlur(full_,(0,0),1.); L=sc.L['fg']; bg=sc.L['bg'].tex[...,:3].astype(f32); s.hole=bg*.80; ys,xs=np.where(s.full>.02); a0,b0,c0,d0=ys.min(),ys.max()+1,xs.min(),xs.max()+1; fm=s.full[a0:b0,c0:d0,None]; hl=s.hole[a0:b0,c0:d0]
        def pt(tx,t):
            if t<s.end: tx[a0:b0,c0:d0,:3]=(tx[a0:b0,c0:d0,:3]*(1-fm)+hl*fm).astype(np.uint8)
        paint_(sc,'fg',pt); sc.post.append(s.draw)
    def draw(s,o,t,c):
        if t>s.end+.6: return o
        df=s.sc.L['fg'].df; o=np.ascontiguousarray(o.astype(f32))
        for q in s.S:
            cx,cy=q['c']; Z=s.sc.zf(cx,cy); ox=oy=rot=0.; k=1.
            if q['miss']:
                if t<q['rise']: continue
                u=ease(seg(t,q['rise'],q['rise']+1.1)); j=seg(t,q['ta']-.55,q['ta']); j=j*j*(3-2*j); fl=1-j; ox=q['off'][0]*fl+9*sin(t*1.7+q['ph'])*fl; oy=(q['off'][1]*.55+(1-u)*620)*fl+11*sin(t*1.3+q['ph'])*fl; rot=(q['rot']+.5*sin(t*.9+q['ph']))*fl; k=1+.25*fl
            else: ox=.02*(cx-s.sc.S0[0]) if hasattr(s.sc,'S0') else 0.
            X0,Y0=proj(c,Z,cx,cy); X1,Y1=proj(c,Z,cx+100,cy); X2,Y2=proj(c,Z,cx,cy+100); J=f32([[(X1-X0)/100,(X2-X0)/100],[(Y1-Y0)/100,(Y2-Y0)/100]]); R2=f32([[cos(rot),-sin(rot)],[sin(rot),cos(rot)]])*k; A=J@R2; T=f32([X0,Y0])+J@f32([ox,oy])+A@(q['o']-q['c']); h,w=q['al'].shape; cn=(A@f32([[0,w,w,0],[0,0,h,h]])+T[:,None]); a,b=np.floor(cn.min(1)).astype(int)-1,np.ceil(cn.max(1)).astype(int)+2; a=np.maximum(a,0); b=np.minimum(b,[W,H])
            if (b-a).min()<=2: continue
            M_=np.hstack([A,(T-a)[:,None]]).astype(f32); sz=(int(b[0]-a[0]),int(b[1]-a[1])); al=cv2.warpAffine(q['al'],M_,sz)[...,None]; co=cv2.warpAffine(q['col'],M_,sz,borderMode=cv2.BORDER_REPLICATE); ed=cv2.warpAffine(q['ed'],M_,sz)[...,None]; gl=exp(-((t-q['ta'])/.10)**2) if q['miss'] else 0.; sh=(.30+.45*abs(sin(t*2.1+q['ph'])))*(1 if q['miss'] and t<q['ta'] else 0); crack=.62*(1-ss(s.end-.05,s.end+.5,t)); v=o[a[1]:b[1],a[0]:b[0]]; p=co*(1+sh*.8)+f32([70,60,30])*sh*.5; p=p+(f32([215,225,215])-p)*ed*crack+f32([190,200,90])*gl*.7; v[:]=v*(1-al)+p*al if t<s.end else v+(f32([215,225,200])-v)*ed*crack*al
        return o
@shot(201)
def _(d):
    s=Shot(201,d,cam=(Cam(-.02,0,0,1.10,cx=.46,cy=.5),Cam(.02,0,.06,1.14,cx=.44,cy=.48)),env='dark',face=False,lamps=[],fog=None,fogf=0,acts=lambda s:[('fg',Mv(Tr(2.6,.9),Tr(2.6,.8),lambda t:.012*sin(t*1.2),(.85,.85)))],post=lambda s:[twinkle(s,.87,.45,.99,.75,8,r=16)]); L1=[(.352,.520),(.400,.490),(.478,.478),(.482,.560),(.462,.640),(.420,.690),(.375,.700),(.358,.640)]; L2=[(.540,.400),(.590,.370),(.645,.362),(.655,.400),(.655,.480),(.630,.550),(.590,.575),(.555,.560),(.545,.490)]
    s.df_=None; s.L['fg'].df=Def(); Shards(s,[L1,L2],t_rise=2.45,t_a=3.8,t_b=5.0); s.post.append(glint(.42,.58,5.25,34)); s.post.append(glint(.60,.46,5.4,30)); return s
CUT[201]=lambda d:[(2.35,(Cam(0,0,0,1.42,cx=.50,cy=.55),Cam(0,0,.06,1.5,cx=.50,cy=.54)))]
@shot(202)
def _(d):
    lens=np.zeros((H,W),np.uint8); cv2.fillPoly(lens,[np.int32([(x*W,y*H) for x,y in [(.325,.33),(.40,.26),(.62,.24),(.80,.27),(.78,.45),(.74,.72),(.69,.86),(.50,.86),(.40,.76),(.34,.55)]])],255); lens=cv2.GaussianBlur(lens.astype(f32)/255,(0,0),6)
    s=Shot(202,d,fg='N',cam=In(.14,(.54,.48),f=1.06),env='dark',face=False,lamps=[],fog=None,fogf=0,acts=lambda s:[('bg',Mv(Tr(2.4,.8),Tr(2.4,.7)))]); paint(s,'bg',sweep(lens,1.3,2.6,.9,.07)); 
    def eye(tx,t):
        k=blink_curve(t,[.75,2.75],.30); 
        if k>.02: warp_patch(tx,.548*W,.485*H,205,130,lambda u,v:(0*u,-(v*130)*(1/(1-.88*k)-1)*0+np.where(v<.25,-(k*78)*(1-ss(.55,1.,np.sqrt(u*u+v*v))),0*v)))
    return s
@shot(203)
def _(d):
    t0=wt(203,5,1.9)-.1; s=Shot(203,d,cam=(Cam(0,0,0,1.42,cx=.5,cy=.44),Cam(0,0,.05,1.12,cx=.5,cy=.46)),env='dark',lamps=[],fog=None,fogf=0,body=.6,head_=((0,.01,0,0,.10),(.35,.7,0,0,-.10)),teal=lambda t:.05+1.05*ss(t0,t0+.6,t)); [sunrise(s,nm,a,b,.375,.432,t0,t0+.95) for nm in('fg',) for a,b in((.395,.480),(.535,.620))]; s.post.append(lambda o,t,c:add_glow(o,*proj(c,.8,.5*W,.42*H),420,TEAL,.12*ss(t0+.3,t0+1.,t))); return s
@shot(204)
def _(d):
    q=lambda t:.10*ss(1.0,1.8,t)+.35*ss(2.4,3.2,t)+.55*ss(3.2,3.9,t)
    s=Shot(204,d,fg=lambda p:M.poly(p,'fg',[(.385,.055),(.738,.128),(.665,.935),(.308,.800)],1.5),cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.14,1.14,cx=.52,cy=.48)),env='dark',face=False,lamps=[],fog=None,fogf=0,fgz=(.62,.64),bgz=(.5,.6),acts=lambda s:[('fg',Mv(lambda t:q(t)*7*sin(t*61),lambda t:q(t)*4*sin(t*47),lambda t:q(t)*(.045*sin(t*23)+.012*sin(t*57)),(.565,.02)))],post=lambda s:[puff(.50,.88,3.35,.10,(130,125,115),.35,1.),fall(.33,.70,.86,3.2,40,120,2.2,5,(130,125,115),.6,2.5),fall(.33,.70,.86,2.3,18,90,2.,6,(130,125,115),.5,2.5)]); return s
@shot(205)
def _(d): return Shot(205,d,fg='N',cam=(Cam(.02,0,0,1.06,cx=.5,cy=.5),Cam(-.03,0,.22,1.20,cx=.40,cy=.45)),env='dark',face=False,lamps=[],fog=None,fogf=0,post=lambda s:[darkfog(.36,.42,.16,.42,.88,(6,4,3),14,lambda t:.8+.35*ss(.5,3.,t)+.05*sin(t*2)),shade(lambda t:1.18)])
@shot(206)
def _(d):
    m=mo(206); return Shot(206,d,fg=bk206,cam=(Cam(0,0,0,1.06,cx=.51,cy=.5),Cam(0,0,.09,1.10,cx=.51,cy=.44)),env='dark',face=False,lamps=[],fog=None,fogf=0,hh=.0008,acts=lambda s:[('fg',breath(620,2.5,4.))],post=lambda s:[twinkle(s,.2,.42,.8,.9,14),darkfog(.02,.5,.22,.9,.85,(6,4,3),18,lambda t:.7+.35*ss(0,2.6,t)+.10*m(t)),darkfog(1.0,.55,.18,.9,.85,(6,4,3),18,lambda t:.7+.35*ss(0,2.6,t)+.10*m(t))])
@shot(207)
def _(d): return Shot(207,d,cam=(Cam(-.02,0,0,1.10,cx=.5,cy=.44),Cam(.02,0,.08,1.14,cx=.5,cy=.40)),env='dark',lamps=[],fog=None,fogf=0,body=.4,hairk=.5,acts=lambda s:[('fg',breath(800,6,2.4))],post=lambda s:[],blur=(9,9,0,0),bgz=(.35,.5),teal=None,pre=lambda s:s.post.insert(0,lambda o,t,c:o))
@shot(208)
def _(d): return Shot(208,d,src=1208,cam=In(.10,(.5,.52),f=1.08),env='dark',lamps=[],fog=None,fogf=0,say=0,talk_amp=.55,body=.35,hairk=.4)
@shot(209)
def _(d):
    m=mo(209); return Shot(209,d,fg='S',cam=(Cam(-.03,.02,0,1.08,cx=.46,cy=.5),Cam(.03,0,.08,1.12,cx=.34,cy=.46)),env='dark',face=False,lamps=[],fog=None,fogf=0,acts=lambda s:[('fg',breath(760,4,3.4)),('bg',Hd(.235,.40,.07,.14,Tr(.010,.6),Tr(.02,.5)))],post=lambda s:[twinkle(s,.0,.62,.46,.98,14),darkfog(.95,.5,.16,.9,.8,(6,4,3),18,lambda t:.8+.12*m(t))])
@shot(210)
def _(d):
    t0=wt(210,3,1.); return Shot(210,d,src=1210,fg=lambda p:(lambda im:np.clip(1-ss(1.02,1.22,cv2.GaussianBlur(im[...,0]/np.maximum(1,im[...,2]),(0,0),2.)),0,1)*0+M.sam(p,'fg',[(.60,.45),(.50,.70),(.55,.35),(.45,.95)],[(.8,.6),(.3,.5),(.8,.2)],(.35,.20,.68,1.)))(p.im.astype(f32)),cam=In(.12,(.50,.52),f=1.10),env='dark',face=False,lamps=[],fog=None,fogf=0,acts=lambda s:[('fg',breath(930,4,3.2)),('fg',P(.548,.75,24,Z0,Ez(t0,t0+1.1,-13))),('fg',P(.505,.755,22,Z0,Ez(t0+.1,t0+1.2,-5))),('fg',Hd(.53,.55,.09,.25,Ez(t0,t0+1.4,-.02),Tr(.01,.6)))],post=lambda s:[beam(.86,.0,.62,.55,.02,.06,(210,180,130),.10),glint(.555,.60,t0+1.1,14)])
@shot(211)
def _(d):
    t0=wt(211,5,2.4)-.25; s=Shot(211,d,fg='D.40',cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.12,1.22,cx=.33,cy=.55)),env='dark',face=False,lamps=[],fog=None,fogf=0,teal=lambda t:1+.12*sin(t*2.6),acts=lambda s:[('fg',breath(900,4,3.2))]); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([(x*W,y*H) for x,y in [(.150,.375),(.175,.355),(.40,.345),(.425,.38),(.415,.60),(.385,.71),(.34,.73),(.22,.725),(.175,.65)]])],255,cv2.LINE_AA); m=cv2.GaussianBlur(m.astype(f32)/255,(0,0),4); ys,xs=np.where(m>.01); a,b,c_,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1; m=m[a:b,c_:e,None]; g=np.linspace(1.,.45,b-a)[:,None,None]
    def pt(tx,t):
        k=1-ease(seg(t,t0,t0+.8)); 
        if k>0: q=tx[a:b,c_:e,:3].astype(f32); dk=f32([34,30,20])*g+q*.10; tx[a:b,c_:e,:3]=(q*(1-m*k)+dk*m*k).astype(np.uint8)
    for nm in('fg','bg'): paint_(s,nm,pt)
    return s
@shot(212)
def _(d): return Shot(212,d,fg=lambda p:M.sam(p,'fg',[(.473,.55),(.473,.42),(.47,.70)],[(.42,.6),(.54,.6)],(.44,.35,.525,.84)),cam=(Cam(.03,0,0,1.08,cx=.48,cy=.5),Cam(-.02,0,.02,1.06,cx=.48,cy=.5)),env='dark',face=False,lamps=[],fog=None,fogf=0,post=lambda s:[darkfog(.62,.42,.20,.40,.72,(8,5,3),16,lambda t:.7+.5*ss(0,1.6,t)+.1*mo(212)(t)),twinkle(s,.12,.25,.27,.62,8,r=9)])
@shot(213)
def _(d): return Shot(213,d,fg='L',cam=In(.12,(.42,.42),f=1.06),env='dark',lamps=[],fog=None,fogf=0,face=False,teal=lambda t:1+.16*sin(t*2.8),acts=lambda s:[('fg',Hd(.50,.42,.17,.36,Ez(.3,1.5,.02),Z0,Ez(.3,1.5,.06))),('fg',P(.36,.42,190,Ez(.8,2.2,-20),Ez(.8,2.2,26))),('fg',breath(900,7,2.8))])
@shot(214)
def _(d): return Shot(214,d,cam=In(.05,(.5,.46),f=1.06),env='dark',lamps=[],fog=None,fogf=0,say=0,talk_amp=.7,blinks=[],gaze=((0,0,.2),(.45,-.1,.65)),head_=((.4,.95,0,0,.07),))
@shot(215)
def _(d): return Shot(215,d,fg='S',cam=(Cam(0,0,0,1.08,cx=.52,cy=.5),Cam(0,0,.06,1.12,cx=.58,cy=.48)),env='dark',face=False,lamps=[],fog=None,fogf=0,acts=lambda s:[('fg',Mv(Tr(2.5,.9),Tr(2.5,.8)))],post=lambda s:[lambda o,t,c:add_glow(add_glow(o,*proj(c,.8,.49*W,.51*H),150,TEAL,(.42-.30*seg(t,.1,1.5))*(1+.1*sin(t*9))),*proj(c,.8,.72*W,.42*H),140,TEAL,(.36-.26*seg(t,.1,1.5)))])
@shot(216)
def _(d): return Shot(216,d,fg='S',cam=(Cam(0,0,.06,1.14,cx=.40,cy=.44),Cam(0,0,0,1.06,cx=.46,cy=.5)),env='dark',face=False,lamps=[],fog=None,fogf=0,acts=lambda s:[('fg',Hd(.38,.21,.07,.14,Ez(.3,1.4,.02),Ez(.3,1.4,-.12))),('fg',breath(700,5,3.4)),('bg',sky(.30,.48,8,1)),('fg',P(.57,.50,120,Tr(3,.8),Tr(4,.7)))],post=lambda s:[twinkle(s,.05,.55,.98,.98,18)])
@shot(217)
def _(d): return Shot(217,d,fg='S',cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.06,1.12,cx=.46,cy=.48)),env='room',lamps=None,fog=None,fogf=0,face=False,acts=lambda s:[('fg',Hd(.47,.39,.05,.10,Tr(.012,.6),Tr(.02,.5),Ez(.5,2.2,.06))),('fg',breath(620,4,3.2)),('bg',Cu(.80,.90,.02,.55,10)),('bg',Cu(.60,.68,.05,.40,8))])
CUT[217]=lambda d:[(wt(217,8,3.6)-.12,(Cam(0,0,0,2.1,cx=.24,cy=.50),Cam(0,0,.12,2.3,cx=.23,cy=.52)))]
def floorphotos():
    p=Pic(218); pts=[(1551,270),(1524,297),(1541,318),(1567,332),(1612,340),(1651,337),(1690,331),(1728,305),(1739,283),(1718,268),(1594,310),(1620,312),(1656,312)]; A=np.zeros((H,W),f32); out=[]
    for i,(x,y) in enumerate(pts):
        u,v=(x-1280)/640,y/360; m=M.sam(p,f'f{i}',[(u,v)],[],(u-.032,v-.045,u+.032,v+.045)); a=(m>.5).sum()/(W*H)
        if not .0004<a<.0035: continue
        ys,xs=np.where(m>.3); r=(max(0,ys.min()-3),ys.max()+4,xs.min()-3,xs.max()+4); q=np.dstack([p.im[r[0]:r[1],r[2]:r[3]].astype(f32),cv2.GaussianBlur(m,(0,0),.8)[r[0]:r[1],r[2]:r[3]]*255]); out.append((r[2],r[0],q)); A=np.maximum(A,m)
    print('photo',len(out)); from prep import lama; return lama(p.im.copy(),(cv2.dilate(A,np.ones((13,13)))>.2).astype(f32)),out
@shot(218)
def _(d):
    im,ph=floorphotos(); s=Shot(218,d,fg='S',imfn=lambda p:im,cam=(Cam(0,-.03,0,1.10,cx=.54,cy=.55),Cam(0,.03,.08,1.20,cx=.55,cy=.66)),env='room',face=False,fog=None,fogf=0,acts=lambda s:[('fg',P(.60,.70,70,lambda t:12*sin(t*6),lambda t:9*abs(sin(t*6)))),('fg',P(.52,.70,70,lambda t:-12*sin(t*6+1),lambda t:9*abs(sin(t*6+1)))),('fg',Hd(.565,.51,.035,.06,Tr(.03,1.),lambda t:.10*sin(t*2.2),lambda t:.05))])
    n=len(ph); 
    for i,(x,y,q) in enumerate(ph):
        t0=.12+(d-1.1)*i/n; dx,dy=(.565*W-x)*.55,(.72*H-y)*.55
        def fn(t,x=x,y=y,t0=t0,dx=dx,dy=dy): k=1-(1-seg(t,t0,t0+.30))**3; return (x+dx*(1-k),y+dy*(1-k)-26*sin(pi*k)*(1-k),1.,1. if t>=t0 else 0.)
        put(s,'bg',q,fn)
    return s
@shot(219)
def _(d): return Shot(219,d,cam=In(.14,(.52,.38),f=1.06),env='room',fog=None,fogf=0,blinks=[.35],gaze=((0,-.1,.5),(.48,-.2,.75)),head_=((.05,.12,0,.03,.02),(.50,.9,.0,-.02,.10)),brow=lambda t:.0+.02*ss(2.2,2.6,t),acts=lambda s:[('fg',P(.40,.70,130,lambda t:22*sin(t*3.2)*(1-ss(1.6,1.9,t)),lambda t:-24*ease(seg(t,1.7,2.1))+Tr(2.5,8)(t)*ss(2.,2.2,t))),('fg',P(.56,.88,120,lambda t:14*sin(t*3)*(1-ss(1.6,1.9,t)),Z0))])
CUT[219]=lambda d:[(wt(219,5,2.5)-.1,(Cam(0,0,0,1.62,cx=.50,cy=.36),Cam(0,0,.10,1.75,cx=.50,cy=.36)))]
@shot(220)
def _(d): return Shot(220,d,fg='N',parts=[('fg',lambda p:M.sam(p,'fg',[(.90,.62),(.78,.52),(.72,.46),(.85,.80),(.95,.80)],[(.5,.6),(.85,.3),(.62,.85)],(.67,.41,1.,1.)))],cam=(Cam(0,0,0,1.42,cx=.56,cy=.42),Cam(0,0,.06,1.50,cx=.58,cy=.42)),env='room',face=False,lamps=[],blur=(0,0,0,0),acts=lambda s:[('fg',Mv(lambda t:-150*(1-ease(seg(t,.35,1.5))),lambda t:-95*(1-ease(seg(t,.35,1.5)))+Tr(2,6)(t)))])
def grown(y0): return lambda t:1.
@shot(221)
def _(d):
    s=Shot(221,d,src=97,fg='N',cam=In(.05,(.34,.46),f=1.10),env='table',face=False,lamps=[],bgz=(.6,.62),post=lambda s:[dap(.14,2.6,6,seed=3)]); C=lambda x,y,f,z=0:Cam(0,0,z,f,cx=x,cy=y); a,b=wt(221,9,3.4)-.2,wt(221,11,4.7)
    campath(s,[(0,C(.36,.48,1.06)),(a,C(.38,.46,1.14)),(a+.9,C(.60,.54,1.50)),(b+.4,C(.60,.52,1.58)),(d,C(.628,.49,2.3))])
    def hide(tx,t):
        k=1-ss(b+.6,b+1.6,t)
        if k<=0: return
        for x,y in((.607,.471),(.648,.470)):
            X,Y=int(x*W),int(y*H); q=tx[Y-34:Y+34,X-30:X+30,:3].astype(f32); yy,xx=np.mgrid[-34:34,-30:30]; m=(k*(1-ss(.72,1.,np.sqrt((xx/30.)**2+(yy/34.)**2))))[...,None].astype(f32); tx[Y-34:Y+34,X-30:X+30,:3]=(q*(1-m)+f32([10,7,8])*m).astype(np.uint8)
    paint_(s,'bg',hide); eyesglow(s,[(.607,.471),(.648,.470)],lambda t:.55*ss(b+.6,b+1.6,t)*(.92+.08*sin(t*5)),11); return s
@shot(222)
def _(d):
    s=Shot(222,d,fg='N',cam=In(.05,(.50,.46),f=1.06),env='table',face=False,lamps=[],bgz=(.6,.62),post=lambda s:[dap(.20,2.6,6,seed=5)]); C=lambda x,y,f,z=0:Cam(0,0,z,f,cx=x,cy=y); a,b,c=wt(222,1,2.1)-.35,wt(222,5,4.)-.35,wt(222,7,5.3)-.35; campath(s,[(0,C(.49,.48,1.08)),(a,C(.49,.47,1.14)),(a+.55,C(.575,.34,2.1)),(b,C(.580,.33,2.2)),(b+.5,C(.675,.36,2.6)),(c,C(.678,.35,2.7)),(c+.45,C(.60,.36,1.7)),(d,C(.60,.36,1.78))]); eyesglow(s,[(.677,.352),(.690,.350)],lambda t:.55*ss(b+.4,b+1.,t),6); return s
@shot(223)
def _(d): return zoomjolt(Shot(223,d,cam=In(.18,(.50,.36),f=1.08),env='room',fog=None,fogf=0,blinks=[],brow=lambda t:.05*ss(.15,.4,t),gaze=((0,-.2,.6),(.30,.0,-.05)),head_=((.25,.45,0,0,-.05),),acts=lambda s:[('fg',P(.35,.90,210,Z0,Ez(.7,1.6,80)))]),.62,.08)
@shot(224)
def _(d): return Shot(224,d,fg=lambda p:M.sam(p,'fg',[(.52,.66),(.52,.48),(.47,.78),(.57,.78),(.52,.80)],[(.40,.7),(.65,.7),(.52,.92)],(.42,.40,.64,.90)),cam=(Cam(0,0,0,1.08,cx=.5,cy=.52),Cam(0,0,-.02,1.06,cx=.5,cy=.5)),env='room',face=False,fog=None,fogf=0,acts=lambda s:[('bg',Cu(.25,.43,.05,.52,34,1.6)),('bg',Cu(.60,.76,.05,.52,34,1.6)),('fg',breath(620,2,4.))],post=lambda s:[leaf(4,.2,1.8,.55,.8,10,(120,105,90))])
@shot(225)
def _(d):
    t0=wt(225,1,.7); return Shot(225,d,fg='D.45',cam=(Cam(0,0,0,1.06,cx=.5,cy=.5),Cam(0,0,.10,1.20,cx=.62,cy=.42)),env='room',face=False,fog=None,fogf=0,blur=(5,0,0,4),acts=lambda s:[('fg',Hd(.28,.22,.13,.24,Ez(.5,1.2,.02),Ez(.5,1.2,.16))),('bg',Mv(Z0,Z0)),('bg',P(.69,.32,70,lambda t:5*sin(t*70)*ss(t0,t0+.1,t)*(1-ss(t0+.7,t0+1.1,t)),Z0)),('fg',breath(760,5,2.4))],post=lambda s:[lambda o,t,c:add_glow(o,*proj(c,.5,.69*W,.35*H),190*c.f,TEAL,.10+.34*ss(t0,t0+.3,t)*(.85+.15*sin(t*7)))])
