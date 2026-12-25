"""har shot ki hidayat (plan) se Scene banana: kirdaar, chehra, camera, roshni, hawa sab apne aap, khaas harkat alag se"""
from scn import *
import scn, zlib
K=lambda x,y:(x*W,y*H)
def Ez(t0,t1,a): return lambda t:a*ease(seg(t,t0,t1))
def Bk(t0,t1,a): return lambda t:a*back(seg(t,t0,t1),1.3)
def Os(a,f=.5,ph=0.): return lambda t:a*sin(2*pi*f*t+ph)
def Tr(a,f=9.,t0=0.,t1=99.): return lambda t:a*noise1(t*f,2.)*(1 if t0<=t<=t1 else 0)
def Su(*fs): return lambda t:sum(f(t) for f in fs)
def Sp(t0,a,f=2.2,d=4.): return lambda t:a*spring(t-t0,f,d) if t>=t0 else 0.
Z0=lambda t:0.
def P(x,y,r,mx=Z0,my=Z0,ry=None):
    """ek jagah ko naram khiskana (haath, ungli, kohni). x,y hisse mein, r pixel"""
    px,py=K(x,y); ry=ry or r
    def f(X,Y,t): dx,dy=mx(t),my(t); w=np.exp(-(((X-px-dx*.55)/r)**2+((Y-py-dy*.55)/ry)**2)**1.25); return -w*dx,-w*dy
    return f
def Ro(x,y,a,y0=None,y1=None,x0=None,x1=None):
    """jod par ghumana; y0..y1 ke upar ka hissa hi (narm kinara)"""
    px,py=K(x,y)
    def f(X,Y,t):
        w=1.
        if y0 is not None: w=w*(1-ss(y0*H,y1*H,Y))
        if x0 is not None: w=w*ss(x0*W,x1*W,X) if x1>x0 else w*(1-ss(x1*W,x0*W,X))
        return rot_about(X,Y,px,py,a(t),w)
    return f
def Mv(mx=Z0,my=Z0,rot=None,piv=(.5,1.),sc=None): return move(mx,my,rot,K(*piv),sc)
def Cu(x0,x1,y0,y1,amp=22,sp=1.1,bias=0.):
    """parda: upar bandha, neeche khula"""
    def f(X,Y,t):
        v=np.clip((Y/H-y0)/(y1-y0),0,1); w=ss(x0*W-30,x0*W+40,X)*(1-ss(x1*W-40,x1*W+30,X))*v**1.4*(1-ss(y1*H,y1*H+60,Y)); g=.6+.4*sin(t*.9); return -w*(amp*g*np.sin(t*sp*2.4+Y*.006)+.4*amp*np.sin(t*sp*4.1+Y*.013+X*.01)+bias*W),-w*amp*.25*np.cos(t*sp*2.4+X*.02)
    return f
def Sw(x,y,rx,ry,amp=5,sp=1.4):
    px,py=K(x,y); return sway(lambda X,Y:np.exp(-(((X-px)/(rx*W))**2+((Y-py)/(ry*H))**2)**1.5),amp,sp)
def Pend(x,y,l,a=.10,f=.8,w=.03,ph=0.):
    """latki cheez: lamp, laalten, pendulum. l=lambai (H)"""
    px,py=K(x,y)
    def g(X,Y,t): m=ss(py-4,py+20,Y)*(1-ss(py+l*H,py+l*H*1.18,Y))*(1-ss(w*W,w*W*1.35,np.abs(X-px))); return rot_about(X,Y,px,py,a(t) if callable(a) else a*sin(2*pi*f*t+ph),m)
    return g
def Hd(x,y,rx,ry,rot=Z0,yaw=Z0,pitch=Z0,neck=None):
    """peeche se dikhta sir"""
    cx,cy=K(x,y); RX,RY=rx*W,ry*H; nx,ny=K(*neck) if neck else (cx,cy+RY*1.05)
    def f(X,Y,t):
        r=np.sqrt(((X-cx)/RX)**2+((Y-cy)/RY)**2); w=(1-ss(1.0,1.5,r))*(1-ss(cy+RY*.75,cy+RY*1.35,Y)); a,b=rot_about(X,Y,nx,ny,rot(t),w); z=np.sqrt(np.clip(1-((X-cx)/(RX*1.1))**2-((Y-cy)/(RY*1.1))**2,0,1)); s_=ss(.6,1.05,r)*w; return a-yaw(t)*RX*z*w-s_*4*np.sin(t*2.6+X*.012+Y*.007),b-pitch(t)*RY*z*w
    return f
def steam(x,y,w=.05,h=.34,a=.5,col=(225,222,215),drift=.02,sp=1.,on=lambda t:1.):
    def f(o,t,c):
        q=4; ww,hh=W//q,H//q; X,Y=np.meshgrid(np.arange(ww,dtype=f32)/ww,np.arange(hh,dtype=f32)/hh); v=(y-Y)/h; px=x+drift*v+.012*np.sin(v*7-t*2.4*sp)*v+.006*np.sin(v*15-t*3.9*sp); wd=w*(.22+.9*np.clip(v,0,1)); n=scroll(FOG,2.2,1.5,0,t*62*sp,0 or ww,hh); m=np.exp(-((X-px)/wd)**2)*ss(0,.10,v)*(1-ss(.45,1.,v))*ss(.28,.72,n)*a*on(t); m=cv2.resize(cv2.GaussianBlur(m.astype(f32),(0,0),2),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return o*(1-m)+f32(col)*m
    return f
def rain(a=.32,seed=3,ang=.10):
    r=np.random.default_rng(seed); L=[]
    for z,n,l,v in((1.,240,58,3300),(.6,420,34,2300),(.35,620,20,1500)): L.append((r.random((n,2)),z,l,v))
    def f(o,t,c):
        b=np.zeros((H//2,W//2),np.uint8)
        for p,z,l,v in L:
            y=((p[:,1]*H*1.2+v*t)%(H*1.2))-60; x=(p[:,0]*W*1.15-ang*(y)+0)%(W*1.1)
            for X,Y in zip(x,y): cv2.line(b,(int(X/2),int(Y/2)),(int((X-ang*l)/2),int((Y+l)/2)),int(90+150*z),1,cv2.LINE_AA)
        m=cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR).astype(f32)[...,None]/255*a; return o*(1-m)+f32([235,228,220])*m
    return f
def shade(fn):
    """poori tasveer ka ujala/rang: fn(t)->3 ya 1"""
    return lambda o,t,c:o*f32(fn(t))
def flash(t0,a=.8,col=(235,235,215),d=7.): return lambda o,t,c:o if t<t0 else o+(f32(col)-o)*a*exp(-d*(t-t0))
def talk(tex,F,o):
    """band honth ko bolte hue kholna: neeche ka jabda neeche, beech mein andhera"""
    if o<.04: return
    cx,cy=F.mc; mw=F.mw*.82; g=o*F.mw*.42; x0,x1=int(max(0,cx-F.mw*1.7)),int(min(W,cx+F.mw*1.7)); y0,y1=int(max(0,cy-F.mw*.6)),int(min(H,F.chin[1]+F.ry*.12))
    if x1-x0<8 or y1-y0<8: return
    X,Y=np.meshgrid(np.arange(x0,x1,dtype=f32),np.arange(y0,y1,dtype=f32)); ca,sa=cos(F.roll),sin(F.roll); u=((X-cx)*ca+(Y-cy)*sa)/mw; v=-(X-cx)*sa+(Y-cy)*ca; gap=g*np.clip(1-u*u,0,1)**.62; J=(F.chin[1]-cy)*1.12; side=1-ss(.9,1.9,np.abs(u)); drop=g*side*np.clip(1-u*u*.25,0,1); low=1-ss(.45*J,J,v); s=np.where(v>gap*.72,np.minimum(drop,np.maximum(gap,drop*.8))*low,0); s=np.where(v>gap*.72,np.where(np.abs(u)<1,gap*low+(drop-gap).clip(0)*low*ss(0,F.mw*.5,v-gap),drop*low*ss(0,F.mw*.5,v)),0)
    up_=np.where(v<=0,-g*.10*side*(1-ss(0,F.mw*.5,-v)),0); q=cv2.remap(tex[y0:y1,x0:x1],(X-x0-sa*0).astype(f32),(Y-y0-s-up_).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(f32)
    m=np.clip((gap*.80-v)/1.6+.5,0,1)*np.clip((v+gap*.16)/1.6+.5,0,1)*(np.abs(u)<1)*(gap>1.2); m=cv2.GaussianBlur(m.astype(f32),(0,0),.8)[...,None]; teeth=np.clip((gap*.10-v)/1.5+.5,0,1)[...,None]*(gap[...,None]>4); tongue=np.clip((v-gap*.46)/3+.5,0,1)[...,None]; inn=f32([42,28,62])*(1-tongue)+f32([96,82,168])*tongue; inn=inn*(1-teeth*.85)+f32([226,232,238])*teeth*.85; q[...,:3]=q[...,:3]*(1-m)+inn*m
    ln=np.clip(1.6-np.abs(v-gap*.80),0,1)[...,None]*(np.abs(u)<.97)[...,None]*(gap[...,None]>2); q[...,:3]=q[...,:3]*(1-ln*.75)+f32([44,34,60])*ln*.75; tex[y0:y1,x0:x1]=np.clip(q,0,255).astype(np.uint8)
def syl(seed):
    """bolne ki laya (awaaz aane par asli laya lagegi)"""
    r=np.random.default_rng(seed); n=r.random(400)
    def f(t): i=t*4.6; k=int(i); u=i-k; a=.35+.65*n[k%400]; a=0 if n[(k+7)%400]<.10 else a; return a*sin(pi*u)**.8
    return f
MOUTH={}   # shot -> (t)->0..1, awaaz se
def teal_paint(s,fn,off=None):
    """tasveer ki teal roshni ko dheema/tez karna"""
    T=cv2.GaussianBlur(teal(s.p.im),(0,0),1.5)
    if T.sum()<900: return
    ys,xs=np.where(T>.5); cx,cy=(np.median(xs),np.median(ys)) if len(xs) else (W/2,H/2); s.tc=(cx,cy); s.tr=max(40.,min(260.,(len(xs)/pi)**.5*.8)) if len(xs) else 60.
    for nm,L in s.L.items():
        al=L.tex[...,3:].astype(f32)/255 if L.tex.shape[2]==4 else 1.; t3=(T[...,None]*(al if not np.isscalar(al) else 1.)); yy,xx=np.where(t3[...,0]>.02)
        if len(yy)<200: continue
        a,b,c_,d_=yy.min(),yy.max()+1,xx.min(),xx.max()+1; src=L.tex[a:b,c_:d_,:3].astype(f32); t4=t3[a:b,c_:d_]; dead=src*(1-t4)+(src.mean(2,keepdims=True)*.78)*t4; hot=t4*f32([52,48,8]); old=L.paint
        def pt(tx,t,a=a,b=b,c_=c_,d_=d_,src=src,dead=dead,hot=hot,old=old):
            k=fn(t); tx[a:b,c_:d_,:3]=np.clip(dead+(src-dead)*min(1.,k)+hot*(k-1 if k>1 else 0)*1.4,0,255).astype(np.uint8)
            if old: old(tx,t)
        L.paint=pt
    def gl(o,t,c): k=fn(t); X,Y=proj(c,s.zf(cx,cy),cx,cy); o=add_glow(o,X,Y,s.tr*c.f,TEAL,.10+.34*max(0,k-1)+.05*k if k>.05 else 0); return o
    s.post.append(gl)
def find_lamps(im,n=5):
    f=im.astype(np.int32); m=((f.min(2)>150)&(f[...,2]>238)&(f[...,1]>205)&(f[...,2]-f[...,0]>22)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); k,L,st,ce=cv2.connectedComponentsWithStats(m); o=[]
    for i in range(1,k):
        x,y,w,h,a=st[i]
        if 90<a<26000 and a/(w*h)>.42 and .22<w/h<4.5: o.append((float(ce[i][0]),float(ce[i][1]),float(np.clip((a/pi)**.5*1.5,12,75)),a))
    o.sort(key=lambda q:-q[3]); return [(x,y,r,.34) for x,y,r,a in o[:n]]
ENV=dict(station=dict(fog=(.42,NIGHT),fogf=.16,dust=36,flick=.10),room=dict(fog=None,fogf=0,dust=30,flick=.03),shop=dict(fog=None,fogf=0,dust=60,flick=.09),dusk=dict(fog=(.10,(130,105,120)),fogf=0,dust=24,flick=.05),day=dict(fog=None,fogf=0,dust=0,flick=0),fogday=dict(fog=(.30,(205,200,192)),fogf=.10,dust=20,flick=0),dark=dict(fog=(.22,(70,58,40)),fogf=.08,dust=26,flick=.05),table=dict(fog=None,fogf=0,dust=22,flick=.02),black=dict(fog=None,fogf=0,dust=14,flick=0),ruin=dict(fog=(.38,(88,92,62)),fogf=.2,dust=60,flick=.05))
def In(k=.10,at=(.5,.5),f=1.04,frm=None): a=frm or (.5+(at[0]-.5)*.35,.5+(at[1]-.5)*.35); return (Cam(0,0,0,f,cx=a[0],cy=a[1]),Cam(0,0,k,f+.02,cx=at[0],cy=at[1]))
def Out(k=.10,at=(.5,.5),f=1.04): a,b=In(k,at,f); return (b,a)
def Pan(a,b,f=1.12,k=0.): return (Cam(0,0,0,f,cx=a[0],cy=a[1]),Cam(0,0,k,f,cx=b[0],cy=b[1]))
def St(f=1.05,at=(.5,.5),k=.02): return (Cam(0,0,0,f,cx=at[0],cy=at[1]),Cam(0,0,k,f,cx=at[0],cy=at[1]))
def Do(dx=.04,dy=0.,f=1.07,k=.03,at=(.5,.5)): return (Cam(-dx/2,-dy/2,0,f,cx=at[0],cy=at[1]),Cam(dx/2,dy/2,k,f,cx=at[0],cy=at[1]))
def fgmask(p,spec):
    if callable(spec): return spec(p)
    f=f'/home/user/film/c/{getattr(p,"src",p.n)}_m.npz'; P_=None
    def per():
        q=np.load(f)['p'].astype(f32)/255 if os.path.exists(f) else M.prep.person(p.im); return cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)
    if spec in(None,'P'): return M.clean(ss(.34,.62,per()))
    if spec[0]=='S': return samauto(p,per(),float(spec[1:] or .13))
    if spec[0]=='L': return lowm(per(),float(spec[1:] or .13))
    k=spec[0]; th=float(spec[1:]); D=ss(th-.04,th+.04,p.d)
    return M.clean({'D':lambda:D,'|':lambda:np.maximum(ss(.34,.62,per()),D),'&':lambda:per()*D}[k]())
def lowm(q,th=.13,r=25):
    b=(q>th).astype(np.uint8); n,L,st,_=cv2.connectedComponentsWithStats(b)
    if n>1: b=np.isin(L,[i for i in range(1,n) if st[i,4]>max(9000,.12*st[1:,4].max())]).astype(np.uint8)
    b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(2*r+1,)*2)); return cv2.GaussianBlur(M.clean(b.astype(f32)),(0,0),1.)
def samauto(p,q,th=.13):
    b=lowm(q,th); n,L,st,_=cv2.connectedComponentsWithStats((b>.5).astype(np.uint8)); O=np.zeros((H,W),f32)
    for i in range(1,n):
        m=(L==i).astype(np.uint8); x,y,w,h,a=st[i]
        if a<6000: continue
        m=cv2.copyMakeBorder(m,1,1,1,1,cv2.BORDER_CONSTANT,value=1)[1:-1,1:-1]; dt=cv2.distanceTransform(m,2,5); pts=[]
        for _ in range(6):
            j=np.unravel_index(dt.argmax(),dt.shape)
            if dt[j]<12: break
            pts.append((j[1]/W,j[0]/H)); yy,xx=np.ogrid[:H,:W]; dt[(yy-j[0])**2+(xx-j[1])**2<(dt[j]*1.6)**2]=0
        if pts: s,_=p.sam()(pts,(),(x/W,y/H,(x+w)/W,(y+h)/H)); O=np.maximum(O,s)
    return M.clean(O)
def _sig(x):
    if callable(x): c=x.__code__; return f'{c.co_code.hex()[:400]}{[k for k in c.co_consts if not hasattr(k,"co_code")]}{[_sig(q.cell_contents) for q in (x.__closure__ or ()) if not hasattr(q.cell_contents,"im")]}'
    if isinstance(x,(tuple,list)): return '('+','.join(_sig(q) for q in x)+')'
    return repr(x) if isinstance(x,(int,float,str,type(None))) else type(x).__name__
def _tag(pc,fg,parts):
    """har shot ke parton ka apna alag cache"""
    import hashlib,glob
    n=pc.n; sg=_sig((fg,parts)); old=hashlib.md5(sg.encode()).hexdigest(); P_=fg in(None,'P') or (isinstance(fg,str) and fg[0]=='|'); pc.tg=hashlib.md5((sg+('v2' if P_ else '')).encode()).hexdigest()[:6]
    f=f'/home/user/film/c/{n}.tag'
    if os.path.exists(f) and open(f).read()==old:
        g=f'/home/user/film/c/{n}_fg.png'
        if not P_ or (os.path.exists(g) and os.path.getmtime(g)>1798104479):
            import shutil
            for q in glob.glob(f'/home/user/film/c/{n}_*.png'):
                b=os.path.basename(q)[len(str(n))+1:]; z=f'/home/user/film/c/{n}-{pc.tg}_{b}'
                if b not in('hl.png','hr.png') and not os.path.exists(z): shutil.copy2(q,z)
class Shot(Scene):
    def __init__(s,g,d,src=None,fg='P',parts=(),cam=None,env='room',lamps=None,teal=None,face=True,acts=None,post=None,bgz=(.30,1.),fgz=(.55,.92),blur=None,say=None,blinks=None,gaze=(),head_=(),talk_amp=1.,brow=0.,body=1.,hairk=1.,grade=None,dust=None,fog=0,fogf=None,hh=.0014,whip=None,z=None,pre=None,imfn=None,mouthk=None,eas=ease,vig=1.):
        s.g=g; n=src or g; s.d=d; r=np.random.default_rng(g*7+1); e=dict(ENV[env]); 
        if dust is not None: e['dust']=dust
        if fog!=0: e['fog']=fog
        if fogf is not None: e['fogf']=fogf
        pc=Pic(n); 
        pc.src=n
        if imfn: pc.im=imfn(pc); pc.n=f'{g}i'
        ms=[]; _tag(pc,fg,parts)
        if fg!='N': ms.append(('fg',pc.part('fg',lambda:fgmask(pc,fg))))
        for q in parts: ms.append((q[0],q[1](pc) if callable(q[1]) else M.sam(pc,q[0],*q[1])))
        _P=scn.Pic; scn.Pic=lambda _:pc
        try: Scene.__init__(s,n,d,cam=cam or In(.08),parts=ms,bgz=bgz,fgz=fgz,blur=blur,lamps=find_lamps(pc.im) if lamps is None else lamps,fog=e['fog'],fogf=e['fogf'],dust=e['dust'],flick=e['flick'],handheld=hh,eas=eas,seed=g%97,vig=vig)
        finally: scn.Pic=_P
        if z:
            for k,v in z.items(): s.L[k].Z=np.full_like(s.L[k].Z,v) if not callable(v) else v(s.L[k].Z)
        if teal is True: teal=lambda t:1.+.10*sin(t*2.6)
        if teal: teal_paint(s,teal)
        s.F=sorted([f for f in pc.faces if f.sz>=20],key=lambda f:-f.sz); L=s.L.get('fg'); dfs=[]
        if L is not None:
            base=[] 
            if face:
                for i,F in enumerate(s.F[:4]):
                    ph=r.random()*6; a=body
                    hs=[h for h in head_ if (h[5] if len(h)>5 else 0)==i]
                    def tot(j,hs=hs,ph=ph,a=a): 
                        amp=(.010,.030,.016)[j]*a
                        return lambda t:amp*noise1(t*.75,ph+j)+sum(ease(seg(t,h[0]*d,h[1]*d))*h[2+j] for h in hs)
                    base.append(head(F,tot(0),tot(1),tot(2)))
                    base.append(hair(F,min(9.,F.sz*.045)*hairk,1.))
                if s.F: F=s.F[0]; base.append(breath(min(H-60,F.chin[1]+F.ry*1.6),min(8.,F.sz*.05)*body,3.1,r.random()*6))
                else: base.append(breath(620,3.*body,3.1,r.random()*6))
                bl=blinks if blinks is not None else [q for q in np.cumsum(r.uniform(1.5,3.4,8))-r.uniform(.6,1.4) if q<d-.1]
                tk=MOUTH.get(g) or syl(g); old=L.paint
                def pnt(x,t):
                    if old: old(x,t)
                    for i,F in enumerate(s.F[:4]):
                        if F.sz<62: continue
                        if i==0 or say==i:
                            dx=dy=0.
                            for (tt,gx_,gy_) in gaze: 
                                q=ease(seg(t,tt*d,tt*d+.09)); dx+=(gx_-dx)*q; dy+=(gy_-dy)*q
                            for e_ in F.eyes:
                                if e_ is not None and i==0: iris(x,e_,dx*e_['w']*.5,dy*e_['h']*(.5 if F.sz<230 else .18))
                        for e_ in F.eyes: lids(x,e_,blink_curve(t+(.37*i),bl,.28))
                        if brow and i==0: brows(x,F,brow(t) if callable(brow) else brow*ease(seg(t,.2*d,.45*d)))
                        if say==i:
                            o_=tk(t)*talk_amp
                            if F.mopen>F.mw*.22: mouth(x,F,.45+.85*o_)
                            else: talk(x,F,o_)
                        elif mouthk and i==0: mouth(x,F,mouthk(t))
                L.paint=pnt
            L.df=Def(); [L.df.add(f) for f in base]
        for nm in s.L:
            if nm not in('fg','bg'): s.L[nm].df=Def()
        s.acts=acts(s) if acts else []
        for nm,f in s.acts: s.L[nm].df.add(f)
        if post: s.post+=post(s)
        if grade: g0=grade; s.grade=lambda k,t:g0(k,t)
        if whip:
            oc=s.camera; w0,sd=whip if isinstance(whip,tuple) else (whip,-1)
            if w0=='in': 
                def cam_(t): c=oc(t); c.tx+=sd*.5*(1-seg(t,0,.32))**3; return s.keep(c)
                s.whip=lambda t:320*(1-seg(t,0,.32))**2
            else:
                def cam_(t): c=oc(t); c.tx+=sd*.5*seg(t,d-.2,d)**3; return s.keep(c)
                s.whip=lambda t:320*seg(t,d-.2,d)**2
            s.camera=cam_
        if pre: pre(s)
    def zf(s,x,y):
        for nm in s.order[::-1]:
            L=s.L[nm]
            if nm!='bg' and L.tex[int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1)),3]>128: Z=L.Z; return float(Z) if np.isscalar(Z) else float(Z[int(np.clip(y/G,0,Z.shape[0]-1)),int(np.clip(x/G,0,Z.shape[1]-1))])
        return s.zat(x,y)
