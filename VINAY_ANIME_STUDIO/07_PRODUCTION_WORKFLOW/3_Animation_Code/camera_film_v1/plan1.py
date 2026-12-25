"""shots 11-61 ki harkat"""
from auto import *
import strips
from fx import *
R={}; CUT={}; XF={}
def shot(g):
    def d(f): R[g]=f; return f
    return d
def glint(x,y,t0,r=16,z=None):
    def f(o,t,c):
        q=seg(t,t0,t0+.6)
        if 0<q<1: X,Y=proj(c,z or 1.25,x*W,y*H); k=sin(pi*q); o=add_glow(o,X,Y,r,(235,240,240),1.*k); o=add_glow(o,X,Y,r*4,(225,230,215),.28*k)
        return o
    return f
def sweep(m,t0,t1,a=.5,w=.10,ang=.35,col=(200,225,240)):
    """m mask par sarakti roshni ki lakeer (layer ke texture par)"""
    X=np.arange(W,dtype=f32)[None]/W+ang*np.arange(H,dtype=f32)[:,None]/W; M_=m.astype(f32)[...,None]; ys,xs=np.where(m>.3); a0,b0,c0,d0=ys.min(),ys.max()+1,xs.min(),xs.max()+1; X=X[a0:b0,c0:d0]; M_=M_[a0:b0,c0:d0]; lo,hi=X[M_[...,0]>.3].min()-w,X[M_[...,0]>.3].max()+w
    def f(tx,t):
        q=seg(t,t0,t1)
        if not 0<q<1: return
        g=np.exp(-((X-(lo+(hi-lo)*q))/w)**2)[...,None]*M_*a; p=tx[a0:b0,c0:d0,:3].astype(f32); tx[a0:b0,c0:d0,:3]=np.clip(p+g*(p*.55+f32(col)*.22),0,255).astype(np.uint8)
    return f
def paint(s,nm,fn):
    old=s.L[nm].paint
    def f(tx,t):
        if old: old(tx,t)
        fn(tx,t)
    s.L[nm].paint=f
def lampoff(s,times,lamps=None,glob=(1.,.30),rad=420,fl=True):
    """batti-dar-batti bujhna. lamps:(x,y,r) pixel; times: har ek ka samay"""
    Ls=lamps or [(x,y,r) for x,y,r,_ in s.lamps]; n=len(Ls); old=s.lampf; idx={i:None for i in range(len(s.lamps))}
    on=lambda i,t:(1. if t<times[i]-.10 else ((.35+.65*(noise1(t*47+i)>0)) if fl and t<times[i] else 0.))
    for i,(x,y,r,_) in enumerate(s.lamps):
        j=min(range(n),key=lambda j:abs(Ls[j][0]-x)+abs(Ls[j][1]-y)); idx[i]=j if abs(Ls[j][0]-x)+abs(Ls[j][1]-y)<60 else None
    s.lampf=lambda t,i:old(t,i)*(on(idx[i],t) if idx.get(i) is not None else 1)
    im=s.p.im.astype(f32)
    for nm in s.L:
        T=s.L[nm].tex
        for i,(x,y,r) in enumerate(Ls):
            R_=int(r*3.2); a,b,c,d=int(max(0,y-R_)),int(min(H,y+R_)),int(max(0,x-R_)),int(min(W,x+R_)); q=T[a:b,c:d,:3].astype(f32); warm=ss(8,60,q[...,2]-q[...,0])*ss(110,220,q[...,2]); al=T[a:b,c:d,3]/255. if T.shape[2]==4 else 1.; m=cv2.GaussianBlur((warm*al).astype(f32),(0,0),1.5)[...,None]
            if m.sum()<80: continue
            dead=np.clip(q*(1-m)+(q.mean(2,keepdims=True)*.30+f32([12,8,4]))*m,0,255)
            def f(tx,t,a=a,b=b,c=c,d=d,q=q,dead=dead,i=i):
                k=on(i,t)
                if k<1: tx[a:b,c:d,:3]=(dead+(q-dead)*k).astype(np.uint8)
            paint(s,nm,f)
    X,Y=np.meshgrid(np.arange(0,W,8,dtype=f32),np.arange(0,H,8,dtype=f32))
    def sh(o,t,c):
        k=sum(on(i,t) for i in range(n))/n; g=np.full(X.shape,glob[1]+(glob[0]-glob[1])*k,f32)
        for i,(x,y,r) in enumerate(Ls):
            px,py=proj(c,s.zat(x,y),x,y); g*=1-.45*(1-on(i,t))*np.exp(-(((X-px)/rad)**2+((Y-py-rad*.35)/rad)**2))
        return o*cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*(f32([1.0+.10*(1-k),1.,1-.10*(1-k)]))
    s.post.insert(0,sh)
def _nolamp(q,m,L=0):
    from prep import lama; h=cv2.dilate(m,np.ones((11,11),np.uint8)); r=q.shape[0]/2; Y,X=np.mgrid[0:q.shape[0],0:q.shape[1]]-r; h=np.maximum(h,((np.abs(X)<L*.13)&(Y<-L*.06)&(Y>-L*1.0)).astype(np.uint8)); return lama(q.copy(),h.astype(f32))
def needle(s,nm,cx,cy,L,ang,back=.28,w=.17):
    """dial ki sui ko kaatkar ghumana. cx,cy hisse mein, L pixel"""
    px,py=cx*W,cy*H; tex=s.L[nm].tex; r=int(L*1.12); a,b,c,d=int(py-r),int(py+r),int(px-r),int(px+r); q=tex[a:b,c:d,:3].copy(); X,Y=np.meshgrid(np.arange(c,d)-px,np.arange(a,b)-py); g=q.mean(2).astype(f32); med=cv2.medianBlur(q,int(L*.16)*2+1).mean(2); m=((g<med-14)&(np.abs(X)<L*w*np.clip(1.05-(-Y)/L,.22,1))&(Y>-L)&(Y<L*back)).astype(np.uint8); m=np.maximum(m,(X*X+Y*Y<(L*.12)**2).astype(np.uint8)); m=cv2.dilate(m,np.ones((5,5),np.uint8)); base=_nolamp(q,m,L); al=cv2.GaussianBlur(m.astype(f32),(0,0),.9); nd=np.dstack([q.astype(f32)*al[...,None],al]); base=base.astype(f32)
    def f(tx,t):
        A=cv2.getRotationMatrix2D((px-c,py-a),-ang(t)*180/pi,1.); n=cv2.warpAffine(nd,A,(d-c,b-a),flags=cv2.INTER_LINEAR); sh=cv2.warpAffine(al,A+np.float32([[0,0,3],[0,0,4]]),(d-c,b-a)); o=base*(1-.25*cv2.GaussianBlur(sh,(0,0),2)[...,None]); tx[a:b,c:d,:3]=np.clip(o*(1-n[...,3:])+n[...,:3],0,255).astype(np.uint8)
    paint(s,nm,f)
_DARK=None
def undeveloped(w=1000,h=960,strip=.26,pic=None,k=1.):
    """nayi photo: safed kinara, andar gehra"""
    r=np.random.default_rng(9); o=np.full((h,w,3),f32([206,218,224]),f32)+r.normal(0,1.6,(h,w,1)).astype(f32); m=int(w*.055); y1=int(h*(1-strip)); g=np.linspace(0,1,y1-m)[:,None,None]; o[m:y1,m:w-m]=(f32([44,42,20])*(1-g)+f32([22,20,10])*g)
    if pic is not None: o[m:y1,m:w-m]=o[m:y1,m:w-m]*(1-k)+cv2.resize(pic,(w-2*m,y1-m),interpolation=cv2.INTER_AREA).astype(f32)*k
    cv2.rectangle(o,(1,1),(w-2,h-2),(120,130,138),3); return o
def eject(s,nm,sl,sr,dn,ln,tex=None,lip=6):
    """photo ka jhirri se neeche sarakna. sl,sr jhirri ke sire (hisse), dn poori photo ka neeche ka hatav (hisse), ln(t)->0..1"""
    T=tex if tex is not None else undeveloped(); h,w=T.shape[:2]; A=f32(sl)*[W,H]; B=f32(sr)*[W,H]; D=f32(dn)*[W,H]
    def f(tx,t):
        k=ln(t)
        if k<=.01: return
        n=max(4,int(h*min(k,1))); src=T[h-n:]; q=f32([A,B,B+D*k,A+D*k]); P_=cv2.getPerspectiveTransform(f32([[0,0],[w,0],[w,n],[0,n]]),q); x0,y0=np.floor(q.min(0)).astype(int)-30; x1,y1=np.ceil(q.max(0)).astype(int)+40; x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1); Tm=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@P_; m=cv2.warpPerspective(np.ones((n,w),f32),Tm,(x1-x0,y1-y0),flags=cv2.INTER_AREA); p=cv2.warpPerspective(src,Tm,(x1-x0,y1-y0),flags=cv2.INTER_AREA); sh=np.roll(cv2.GaussianBlur(m,(0,0),10),(8,6),(0,1)); yy=np.arange(y0,y1)[:,None]; ly=(A[1]+B[1])/2; sh=sh*np.clip((yy-ly)/12,0,1); o=tx[y0:y1,x0:x1,:3].astype(f32)*(1-.4*np.clip(sh-m,0,1))[...,None]; p=p*(1-.5*np.exp(-np.clip(yy-ly,0,None)/14.))[...,None]; tx[y0:y1,x0:x1,:3]=np.clip(o*(1-m[...,None])+p*m[...,None],0,255).astype(np.uint8)
        if tx.shape[2]==4: tx[y0:y1,x0:x1,3]=np.maximum(tx[y0:y1,x0:x1,3],(m*255).astype(np.uint8))
    paint(s,nm,f)
def stroll(f=1.7,amp=9,sw=.010,t0=0,t1=99,piv=(.5,1.1)):
    e=lambda t:ss(t0,t0+.3,t)*(1-ss(t1-.5,t1,t)) if t0>0 else 1-ss(t1-.5,t1,t)
    return Mv(lambda t:amp*.5*sin(pi*f*t)*e(t),lambda t:-amp*abs(sin(pi*f*t))*e(t),lambda t:sw*sin(pi*f*t)*e(t),piv)
def legs(x,yh,yf,a=.10,f=1.7,w=.03,on=lambda t:1.):
    """saamne/peeche se chalte paon: dono taangein bari-bari"""
    cx=x*W
    def g(X,Y,t):
        v=ss(yh*H,yf*H,Y); s_=np.tanh((X-cx)/(w*W*.35))*(1-ss(w*W*1.6,w*W*2.4,np.abs(X-cx))); q=sin(pi*f*t)*on(t); return 0*X,v*(s_*q*a*(yf-yh)*H)
    return g
def crop(im,x0,y0,x1,y1): return im[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]
SH=dict(env='shop'); ST=dict(env='station'); RM=dict(env='room')
@shot(9)
def _(d):
    q=lambda t:1-back(seg(t,.02,.42),1.9); return Shot(9,d,src=1009,cam=(Cam(0,0,0,1.06,cx=.5,cy=.45),Cam(0,0,.10,1.10,cx=.52,cy=.40)),whip=('in',-1),env='station',blinks=[-.02,1.25,2.9],hairk=1.6,mouthk=lambda t:1+.35*ss(.35,.6,t)-.2*ss(.9,1.2,t),brow=lambda t:.05*ss(.3,.45,t),gaze=((0,-.5,0),(.30/d,0,0),(.9/d,.5,0),(2.1/d,-.6,0)),head_=((0,.001,-.06,-.28,0),(.03,.03+.42/d,.06,.28,0),(2./d,2.5/d,.02,-.12,.02)),acts=lambda s:[('fg',Mv(lambda t:-60*q(t),lambda t:12*abs(q(t)),lambda t:-.03*q(t),(.5,1.)))])
@shot(11)
def _(d): return strips.strip('p1',[('AARAV',1.5)],d,hold=1.2,cam=In(.08,(.5,.55),f=1.05))
@shot(13)
def _(d): return strips.strip('p1',[("DON'T LET",1.2),("HIM SEE YOU.",2.0)],d,hold=1.4,cam=(Cam(0,-.03,0,1.10,cx=.5,cy=.5),Cam(0,.0,.05,1.10,cx=.5,cy=.55)))
@shot(12)
def _(d): return Shot(12,d,fg='D.35',cam=In(.12,(.5,.5)),env='station',fogf=0,blinks=[],gaze=((.05,-.16,0),(.40,.0,0),(.65,.16,0)),brow=.02,hh=.002)
@shot(14)
def _(d):
    a=Su(Os(2,3),Bk(.35*d,.35*d+.35,120)); b=Su(Bk(.60*d,.60*d+.35,95)); up=lambda t0:lambda t:-34*sin(pi*seg(t,t0,t0+.35)); lm=lambda n,x0,x1:lambda p:M.dcut(p,n,(x0,0,x1,.92),.09)
    return Shot(14,d,fg='N',parts=[('bl2',lm('bl2',.585,.84)),('fl2',lm('fl2',.19,.53))],cam=St(1.06,(.5,.55),.05),face=False,lamps=[],fogf=.34,acts=lambda s:[('fl2',Mv(a,up(.35*d))),('bl2',Mv(b,up(.60*d))),('bg',Sw(.92,.8,.12,.25,7)),('bg',Sw(.18,.57,.13,.07,4))],hh=.0024)
@shot(15)
def _(d):
    s=Shot(15,d,src=1,cam=(Cam(0,0,.10,1.38,cx=.64,cy=.50),Cam(0,0,0,1.06,cx=.55,cy=.5)),env='station',lamps=[(1338,215,46,.62),(640,446,22,.4),(308,540,14,.5)],head_=((.55,.7,0,.0,-.12),),acts=lambda s:[('fg',Mv(Os(1.5,.6),Tr(2,2,.7*d)))]); lampoff(s,[.72*d,.46*d,.24*d],glob=(1.,.30)); return s
@shot(16)
def _(d):
    def im(p):
        x=p.im.astype(f32); g=x.mean(2,keepdims=True); o=(x*.35+g*.65)*f32([.26,.22,.15]); X,Y=np.meshgrid(np.arange(W),np.arange(H)); l=np.exp(-(((X-700)/330)**2+((Y-850)/300)**2)).astype(f32)[...,None]; L=np.exp(-(((X-700)/36)**2+((Y-846)/36)**2)).astype(f32)[...,None]; return np.clip(o+x*l*f32([.62,.56,.14])+L*f32([170,160,50])*.8,0,255).astype(np.uint8)
    return Shot(16,d,src=1009,imfn=im,cam=In(.12,(.48,.42),f=1.28,frm=(.46,.52)),env='station',lamps=[],teal=None,fogf=.10,gaze=((.45,.45,0),),head_=((.45,.6,0,.05,0),),blinks=[1.1],brow=.02,post=lambda s:[lambda o,t,c:add_glow(o,*proj(c,1.2,700,846),70*c.f,TEAL,.30+.05*sin(t*3)),steam(.535,.44,.05,.10,.30,(190,180,150),.05,1.,lambda t:ss(.2,.6,(t%2.2)/2.2)*(1-ss(.6,1,(t%2.2)/2.2)))],hh=.002)
@shot(17)
def _(d):
    def eye(tx,t): k=.20*ease(seg(t,.35*d,.35*d+.35)); warp_patch(tx,.302*W,.512*H,70,70,lambda u,v:(u*70*k*(1-ss(.35,1.,np.sqrt(u*u+v*v))),v*70*k*(1-ss(.35,1.,np.sqrt(u*u+v*v)))))
    s=Shot(17,d,fg='S',cam=In(.10,(.42,.5)),env='black',lamps=[],teal=False,face=False,acts=lambda s:[('fg',breath(700,5,2.2)),('fg',Mv(Tr(1.4,7),Tr(1.2,8))),('bg',Mv(Ez(0,d,-46),Os(3,.35),None,(.8,1.),lambda t:1+.07*t/d))],post=lambda s:[shade(lambda t:1-.97*ease(seg(t,d-.75,d-.25)))]); paint(s,'fg',eye); return s
@shot(18)
def _(d):
    s=Shot(18,d,fg='N',cam=In(.22,(.462,.585),f=1.04),env='black',face=False,lamps=[],teal=False); needle(s,'bg',.4625,.589,152,lambda t:-2*pi*(seg(t,.3,d)**2.2)*1.0); s.post.append(shade(lambda t:.35+.65*ss(0,.8,t))); return s

import clock as CK
def hands(s,nm,cx,cy,rx,ry,h,m,rect=None):
    """deewar ki ghadi ki suiyan chalana: pehle suiyan mitao, phir har frame banao"""
    CK.C['z']=(int(cx),int(cy),int(rx),int(ry)); T=s.L[nm].tex; x0,x1,y0,y1=int(cx-2*rx),int(cx+2*rx),int(max(0,cy-2*ry)),int(cy+2*ry); src=T[...,:3].copy()
    def f(tx,t): o=CK.clock(src,'z',h(t),m(t)); a=int(rx*1.05); b=int(ry*1.05); tx[int(cy)-b:int(cy)+b,int(cx)-a:int(cx)+a,:3]=o[int(cy)-b:int(cy)+b,int(cx)-a:int(cx)+a]
    paint(s,nm,f)
@shot(19)
def _(d):
    s=Shot(19,d,fg='N',cam=(Cam(0,0,.30,1.5,cx=.55,cy=.27),Cam(0,0,0,1.04,cx=.5,cy=.5)),env='dusk',face=False,eas=lambda u:ease(min(1,u*1.15)),acts=lambda s:[('bg',Pend(.782,.20,.16,.05,.6,.03))]); T=lambda t:-7.5*60*(1-ease(seg(t,0,.62*d))); hands(s,'bg',.5445*W,.2415*H,.0465*W,.103*H,lambda t:(607-T(t))//60%12+0,lambda t:(607-T(t))%60); return s
@shot(21)
def _(d):
    st=.62*d; e=lambda t:1-ease(seg(t,st-.6,st))
    return Shot(21,d,fg=lambda p:M.sam(p,'fg',[(.452,.47),(.447,.60),(.450,.80),(.447,.68)],[(.41,.55),(.50,.6),(.452,.40)],(.38,.40,.51,1.)),cam=(Cam(-.05,0,0,1.16,cx=.44,cy=.62),Cam(.0,0,.06,1.16,cx=.50,cy=.60)),env='dusk',acts=lambda s:[('fg',Mv(lambda t:-150*(1-ease(seg(t,0,st))**.9),lambda t:-7*abs(sin(pi*1.8*t))*e(t))),('fg',legs(.447,.69,.97,.055,1.8,.022,e)),('bg',Pend(.875,.26,.13,.05,.6,.02))],head_=((.60,.75,.02,.16,-.03),),gaze=((.6,.3,0),))
@shot(23)
def _(d): return Shot(23,d,fg="S",cam=In(.20,(.55,.45),f=1.05),env="shop",face=False,acts=lambda s:[("fg",Hd(.525,.22,.075,.12,Su(Tr(.02,.8),Ez(.2*d,.45*d,.05)),Ez(.3*d,.6*d,.12))),("fg",Mv(Ez(.35*d,d,26),lambda t:-6*abs(sin(pi*1.5*t))*ss(.35*d,.5*d,t),None,(.6,1),lambda t:1-.05*ease(seg(t,.35*d,d)))),("fg",P(.20,.70,130,Bk(.05*d,.3*d,-24),Os(2,.7))),("fg",breath(560,5,3.)),("bg",Pend(.717,.13,.17,.06,.7,.04))])
@shot(24)
def _(d): return Shot(24,d,fg='N',parts=[('fg',([(.665,.58),(.665,.36),(.66,.32),(.67,.42)],[(.5,.6),(.8,.5),(.66,.75)],(.55,.28,.78,.74)))],cam=Do(.02,-.07,1.09,.05,(.52,.52)),env='shop',blinks=[1.6],acts=lambda s:[('bg',Pend(.213,.19,.08,.10,1.,.02)),('bg',Pend(.39,.15,.08,.10,1.,.02,.4))])
@shot(25)
def _(d): return Shot(25,d,cam=In(.06,(.5,.42)),env='shop',say=0,head_=((-.9,-.8,0,0,.13),(.30,.55,0,0,-.13)),gaze=((0,0,.4),(.34,0,0)),blinks=[.35*d],talk_amp=.7)
@shot(26)
def _(d):
    fi=lambda s:0
    return Shot(26,d,fg='S',cam=Do(.05,0,1.08,.05,(.45,.45)),env='shop',say=0,head_=((.1,.3,.02,.08,-.03),),acts=lambda s:[('fg',P(.45,.65,75,Os(7,1.1),Su(Bk(.1,.5,-22),Os(5,1.3)))),('fg',P(.33,.67,60,Os(3,.9),Os(4,1.2,1)))])
@shot(27)
def _(d): return Shot(27,d,fg='S',cam=In(.12,(.5,.40),f=1.04),env='shop',say=0,talk_amp=.6,head_=((.05,.25,.035,0,.03),(.6,.8,-.03,.04,0)),hairk=.4)
@shot(29)
def _(d):
    s=Shot(29,d,fg='N',cam=In(.12,(.55,.42)),env='shop',face=False,lamps=[],dust=90); X=np.ones((H,W),f32); m=M.dcut(s.p,'cam',(.31,.26,.66,.80),.05); m=s.p.part('cs',lambda:s.p.sam()([(.47,.55),(.42,.45),(.38,.6),(.60,.62)],[(.2,.5),(.72,.65),(.5,.9)],(.31,.26,.65,.80))[0]); paint(s,'bg',sweep(m,.1*d,.75*d,.75,.09)); s.post.append(glint(.54,.52,.7*d)); return s
@shot(30)
def _(d):
    s=Shot(30,d,fg='N',cam=(Cam(0,0,0,1.42,cx=.42,cy=.38),Cam(0,0,.03,1.30,cx=.52,cy=.56)),env='shop',face=False,lamps=[],dust=70); m=s.p.part('cs',lambda:s.p.sam()([(.45,.3),(.55,.6),(.35,.6),(.65,.75),(.27,.35)],[(.05,.5),(.93,.6),(.5,.95),(.5,.08)],(.18,.14,.86,.90))[0]); paint(s,'bg',sweep(m,.05*d,.60*d,.7,.08)); s.post.append(glint(.543,.53,.68*d,20)); return s
@shot(31)
def _(d):
    s=Shot(31,d,fg='N',cam=(Cam(0,0,0,1.24,cx=.66,cy=.5),Cam(0,0,.10,1.24,cx=.44,cy=.52)),env='shop',face=False,lamps=[],dust=80); m=s.p.part('ks',lambda:s.p.sam()([(.43,.55),(.39,.42),(.40,.72),(.50,.56)],[(.6,.4),(.2,.5)],(.34,.30,.55,.80))[0]); paint(s,'bg',sweep(m,.45*d,.9*d,.9,.05)); s.post.append(glint(.395,.43,.72*d,18)); return s
@shot(32)
def _(d):
    s=Shot(32,d,fg='D.45',cam=Do(.12,0,1.06,.10,(.5,.52)),env='shop',face=False,lamps=[],dust=80,fgz=(.6,.72)); paint(s,'fg',sweep(cv2.resize((s.L['fg'].tex[...,3]>128).astype(f32),(W,H)),.1*d,.7*d,.5,.12)); return s
@shot(33)
def _(d): return Shot(33,d,cam=(Cam(0,.03,0,1.10,cx=.45,cy=.58),Cam(0,-.03,.05,1.10,cx=.52,cy=.42)),env='shop',say=0,gaze=((0,-.4,.3),(.55,.3,0)),acts=lambda s:[('fg',P(.41,.46,210,Bk(0,.5*d,10),lambda t:70*(1-back(seg(t,0,.5*d),1.2)),260)),('bg',Pend(.30,.17,.12,.05,1.,.03))])
@shot(34)
def _(d):
    q=lambda t:1-ss(.60*d,.80*d,t); return Shot(34,d,fg='D.62',cam=In(.05,(.5,.5)),env='shop',face=False,acts=lambda s:[('fg',P(.36,.52,190,lambda t:26*sin(t*3.1)*q(t),lambda t:5*sin(t*6.2)*q(t))),('fg',P(.66,.58,200,lambda t:-22*sin(t*3.1+.5)*q(t),lambda t:4*sin(t*6.2)*q(t))),('fg',breath(200,4,3.2))])
@shot(35)
def _(d): return Shot(35,d,fg='D.45',cam=In(.11,(.53,.42),f=1.03),env='shop',say=0,talk_amp=.55,head_=((.1,.4,-.02,-.03,.04),(.6,.85,.02,.05,-.03)),gaze=((.05,-.2,.3),(.65,.1,0)),hairk=.4)
@shot(36)
def _(d): return Shot(36,d,cam=St(1.10,(.52,.42),.08),env='shop',say=0,blinks=[],body=1.6,hh=.0040,acts=lambda s:[('fg',Mv(None or Z0,lambda t:-6*abs(sin(2*pi*2.3*t))*(1-.65*ss(.9,1.6,t)))),('fg',P(.50,.62,130,Os(5,.8),Os(5,1.1))),('bg',Pend(.325,.17,.13,.07,.6,.03)),('bg',Pend(.742,.17,.13,.07,.6,.03,1.))])
@shot(37)
def _(d): return Shot(37,d,fg='D.45',cam=In(.07,(.5,.42)),env='shop',blinks=[],body=.12,hairk=.3)

def keyturn(s,nm,x,y,r,t0,t1,n=1.,ry=None):
    """chaabi ka ghoomna: apni dhuri par chapta hokar palatna. x,y hisse mein, r pixel"""
    px,py=x*W,y*H; ry=ry or r; L=s.L[nm]
    def pt(tx,t):
        q=seg(t,t0,t1)
        if not 0<q<1: return
        a=2*pi*n*ease(q); k=cos(a); k=k if abs(k)>.12 else (.12 if k>=0 else -.12)
        def f(u,v): w=1-ss(.80,1.,np.sqrt(u*u+v*v)); return 0*u,v*ry*(1/k-1)*w
        warp_patch(tx,px,py,r,ry,f)
    paint(s,nm,pt)
def sam(name,pos,neg=(),box=None): return (name,(pos,neg,box))
@shot(38)
def _(d): return Shot(38,d,src=25,cam=(Cam(0,0,0,1.42,cx=.60,cy=.36),Cam(0,-.004,.12,1.46,cx=.62,cy=.33)),env='shop',say=0,head_=((.05,.35,.03,.02,.05),(.5,.7,-.02,.03,-.03)),talk_amp=.7,body=1.3,acts=lambda s:[('bg',Pend(.24,.20,.14,.06,.7,.03))],post=lambda s:[lambda o,t,c:add_glow(o,W*.12,H*.75,520,WARM,.10+.03*noise1(t*3))])
@shot(39)
def _(d):
    tap=lambda t:sum(ss(a,a+.14,t)*(1-ss(a+.22,a+.45,t)) for a in(1.0,))
    return Shot(39,d,fg='N',parts=[sam('hd',[(.10,.60),(.25,.40),(.36,.55),(.05,.8)],[(.6,.3),(.47,.35),(.30,.92)],(0,.2,.47,.96))],cam=In(.08,(.42,.48),f=1.06),env='shop',face=False,lamps=[],dust=50,acts=lambda s:[('hd',Mv(lambda t:-34+34*ss(.5,1.02,t)-14*ss(1.4,1.9,t)+Os(2.5,.7)(t),lambda t:16-16*ss(.5,1.02,t)+Os(2,.5)(t),lambda t:.012*sin(t*1.4),(0,.8))),('hd',P(.41,.52,90,lambda t:10*tap(t),lambda t:-8*tap(t)))],post=lambda s:[glint(.46,.42,1.0,26),lambda o,t,c:add_glow(o,W*.9,H*.15,500,WARM,.10+.03*noise1(t*4))])
@shot(40)
def _(d): return Shot(40,d,src=1040,cam=In(.10,(.5,.45),f=1.08),env='shop',say=0,brow=.03,head_=((.1,.5,.06,.05,-.02),),lamps=[])
@shot(41)
def _(d):
    st=1.2; k=lambda a,f,ph:(lambda t:a*sin(2*pi*f*min(t,st)+ph)*(1 if t<st else 1)); e=lambda t:(1-seg(t,st,st+.02))
    def w(x,y,l,a,f,ph=0.): v=a*sin(2*pi*f*st+ph); return Pend(x,y,l,lambda t:a*sin(2*pi*f*t+ph) if t<st else v+(-v)*back(seg(t,st,st+.25),1.),0,.02)
    return Shot(41,d,fg='S',cam=Out(.14,(.5,.5),f=1.05),env='shop',acts=lambda s:[('bg',w(.195,.24,.14,.16,1.)),('bg',w(.965,.25,.16,.14,1.,1.)),('bg',w(.462,.17,.20,.06,.8,.5)),('bg',w(.845,.20,.12,.08,.9,2.)),('bg',w(.775,.05,.17,.05,.8,.3))],post=lambda s:[shade(lambda t:1-.14*ss(st,st+.3,t))])
@shot(42)
def _(d):
    t1=2.1
    s=Shot(42,d,fg='N',parts=[sam('hd',[(.10,.20),(.30,.40),(.42,.35),(.45,.50),(.35,.47),(.33,.43)],[(.6,.7),(.2,.7),(.75,.2)],(0,0,.54,.62))],cam=(Cam(-.02,-.01,0,1.10,cx=.45,cy=.50),Cam(.0,.01,.06,1.10,cx=.52,cy=.52)),env='shop',face=False,lamps=[],acts=lambda s:[('hd',Mv(lambda t:-520*(1-ease(seg(t,.2,t1)))-620*ease(seg(t,d-1.5,d-.4)),lambda t:-250*(1-ease(seg(t,.2,t1)))-300*ease(seg(t,d-1.5,d-.4)),lambda t:-.10*(1-ease(seg(t,.2,t1))),(0,0)))]); return s
CUT[42]=lambda d:[(d*.56,(Cam(0,0,0,1.55,cx=.74,cy=.32),Cam(0,0,.10,1.55,cx=.76,cy=.33)))]
@shot(43)
def _(d): return Shot(43,d,fg='S',parts=[('fr',lambda p:np.clip(ss(.41,.49,p.d)*(np.arange(W)[None]>.58*W),0,1))],cam=Do(.05,0,1.10,.05,(.42,.45)),env='shop',blur=(0,0,0,0),gaze=((0,.3,.5),(.45,.5,.15)),blinks=[.40*d],head_=((.40,.62,.0,.06,-.06),),acts=lambda s:[('fr',breath(700,5,3.)),('bg',Pend(.735,.0,.30,.05,.7,.03))])
@shot(44)
def _(d): return Shot(44,d,cam=(Cam(.03,0,0,1.10,cx=.5,cy=.42),Cam(-.01,0,.08,1.12,cx=.50,cy=.36)),env='shop',head_=((0,.01,0,-.18,.02),(.12,.45,.0,.20,-.02)),gaze=((0,.7,0),(.15,-.45,0)),brow=.03,acts=lambda s:[('fg',P(.85,.68,120,Tr(3,5)))])
@shot(45)
def _(d): return Shot(45,d,fg='S',cam=In(.30,(.50,.38),f=1.06),env='shop',say=0,talk_amp=.6,body=.5,blinks=[],lamps=[(585,880,46,.5)],flick=None if False else None,acts=lambda s:[('bg',Pend(.90,.30,.16,.04,.5,.02))],post=lambda s:[shade(lambda t:1-.28*ss(.1*d,.9*d,t)),lambda o,t,c:add_glow(o,*proj(c,1.1,585,880),330*c.f,WARM,.16+.04*noise1(t*3.3))]) if False else Shot(45,d,fg='S',cam=In(.30,(.50,.38),f=1.06),env='shop',say=0,talk_amp=.6,body=.5,blinks=[],lamps=[(585,880,46,.5)],post=lambda s:[shade(lambda t:1-.28*ss(.1*d,.9*d,t)),lambda o,t,c:add_glow(o,*proj(c,1.1,585,880),330*c.f,WARM,.16+.04*noise1(t*3.3))])
@shot(46)
def _(d): return Shot(46,d,cam=(Cam(0,.0,0,1.14,cx=.5,cy=.42),Cam(0,0,-.10,1.14,cx=.5,cy=.46)),env='dusk',acts=lambda s:[('fg',stroll(1.75,13,.010)),('fg',P(.47,.62,90,Os(5,.8),Os(4,1.1)))],head_=((.05,.2,.02,0,.05),(.62,.8,0,.0,-.08)),mouthk=None,gaze=((0,0,.4),(.62,0,-.1)),hairk=1.4,post=lambda s:[leaf(2,.1,3.,.55,.9,9),leaf(5,1.2,2.8,.7,.95,11,(40,70,96))])
@shot(47)
def _(d):
    st=lambda t:1-.22*seg(t,0,d)
    s=Shot(47,d,fg='P',cam=St(1.06,(.5,.52),.03),env='dusk',face=False,acts=lambda s:[('fg',Mv(None or Z0,lambda t:-34*seg(t,0,d)-5*abs(sin(pi*1.8*t)),lambda t:.008*sin(pi*1.8*t),(.335,.97),st)),('fg',legs(.335,.76,.92,.05,1.8,.016)),('bg',Pend(.815,.20,.14,.05,.6,.03))]); lampoff(s,[1.0,1.35] if False else None or [1.0+.5*i for i in range(len(s.lamps))][::-1],glob=(1.,.90),rad=300) if s.lamps else None; return s
@shot(48)
def _(d):
    rub=lambda t:(1-ss(d-1.2,d-.7,t)); s=Shot(48,d,cam=(Cam(-.02,.03,0,1.40,cx=.50,cy=.74),Cam(.01,-.03,.04,1.10,cx=.54,cy=.48)),env='room',head_=((.0,.3,0,.0,.05),),gaze=((0,-.1,.5),),acts=lambda s:[('fg',P(.445,.71,95,lambda t:22*sin(t*8.5)*rub(t),lambda t:13*cos(t*8.5)*rub(t))),('bg',Cu(.0,.11,.0,.62,10)),('bg',Cu(.36,.46,.0,.70,14))]); paint(s,'fg',sweep(M.poly(s.p,'cam',[(.455,.87),(.455,.76),(.49,.70),(.54,.70),(.575,.77),(.575,.87)]),d-1.6,d-.5,.8,.05)); s.post.append(glint(.49,.84,d-1.,22)); return s
@shot(49)
def _(d): return Shot(49,d,cam=In(.14,(.46,.42),f=1.05),env='room',acts=lambda s:[('fg',Mv(Z0,Bk(0,.7,0))),('fg',P(.40,.30,190,Z0,lambda t:70*(1-back(seg(t,0,.65),1.2)))),('bg',Cu(.12,.19,.1,.64,12))],head_=((.0,.01,0,0,.06),(.05,.45,0,0,-.06)),post=lambda s:[flash(d-.35,.30,(230,225,150),9)])
@shot(50)
def _(d): return Shot(50,d,fg='N',cam=In(.06,(.45,.55),f=1.06),env='room',lamps=[],teal=lambda t:.05+1.6*ss(.15,.75,t)*(1-ss(.95,1.7,t)),face=False) if False else Shot(50,d,cam=In(.06,(.45,.55),f=1.06),env='room',teal=lambda t:.05+1.6*ss(.15,.75,t)*(1-ss(.95,1.7,t)),blinks=[1.15],gaze=((0,-.3,.4),))
@shot(51)
def _(d):
    def im(p):   # bani hui photo hatakar jhirri ke neeche ka badan
        x=p.im.copy(); a=x[int(.735*H):int(.80*H),int(.225*W):int(.30*W)].astype(f32).mean((0,1)); b=x[int(.735*H):int(.80*H),int(.63*W):int(.70*W)].astype(f32).mean((0,1)); X=np.linspace(0,1,int(.625*W)-int(.305*W))[None,:,None]; m=np.zeros((H,W),f32); m[int(.688*H):,int(.305*W):int(.625*W)]=1; from prep import lama; return lama(x,m)
    s=Shot(51,d,fg='N',imfn=im,cam=(Cam(0,-.05,0,1.18,cx=.48,cy=.38),Cam(0,.03,.05,1.18,cx=.48,cy=.60)),env='table',face=False,lamps=[],hh=.0018); needle(s,'bg',.479,.422,144,lambda t:.10*sin(t*38)*(1-ss(d-1.6,d-1.,t))+.2*noise1(t*4)*(1-ss(d-1.2,d-.6,t))); lo=lambda t:.02+.30*seg(t,.35,1.1)+.30*seg(t,1.5,2.4)+.38*seg(t,2.9,d-.9); eject(s,'bg',(.322,.690),(.612,.690),(.0,.62),lo); s.L['bg'].df=Def().add(Mv(lambda t:1.1*sin(t*52)*(1-ss(d-1.2,d-.9,t)))); return s
@shot(52)
def _(d): return Shot(52,d,cam=(Cam(0,.02,0,1.34,cx=.42,cy=.56),Cam(0,-.02,.02,1.12,cx=.54,cy=.42)),env='room',acts=lambda s:[('fg',P(.42,.55,150,lambda t:-14*sin(t*1.5),lambda t:40*(1-ease(seg(t,0,.8)))+5*sin(t*1.1))),('bg',Cu(.20,.31,.0,.68,12))],gaze=((0,-.3,.4),(.45,.1,0),(.7,-.3,.4)),head_=((.42,.55,0,.08,-.04),(.7,.85,0,-.06,.04)))
@shot(53)
def _(d): return Shot(53,d,fg=lambda p:M.uni(p,'fg',M.sam(p,'a',[(.15,.2),(.15,.85),(.30,.4),(.42,.65)],[(.6,.4),(.45,.15),(.55,.85)],(0,0,.52,1.)),M.poly(p,'b',[(.500,.228),(.722,.274),(.676,.762),(.455,.635)])),cam=In(.26,(.60,.46),f=1.05),env='room',face=False,blur=(0,3,0,0),acts=lambda s:[('fg',Hd(.20,.25,.17,.30,Su(Tr(.01,.8),Ez(.4*d,.6*d,.03)))),('fg',P(.44,.65,150,Os(3,.5),Os(4,.6))),('fg',breath(800,6,3.))])
@shot(54)
def _(d): return Shot(54,d,fg='N',parts=[('fg',lambda p:M.sam(p,'fg',[(.62,.62),(.63,.28),(.53,.42),(.70,.70),(.72,.55)],[(.32,.75),(.9,.5),(.4,.9)],(.46,.09,.80,1.))),sam('gl',[(.32,.75),(.32,.60),(.32,.88)],[(.15,.8),(.6,.6),(.45,.9)],(.23,.50,.41,.95))],cam=(Cam(.03,0,0,1.10,cx=.56,cy=.45),Cam(-.03,0,.10,1.16,cx=.42,cy=.58)),env='room',gaze=((0,-.2,.5),(.42,-.7,.5),(.75,-.1,.4)),head_=((.42,.58,.03,-.08,.05),),acts=lambda s:[('bg',Cu(.20,.29,.05,.72,12))],post=lambda s:[glint(.27,.58,.55*d,18)])
@shot(55)
def _(d): return Shot(55,d,cam=Do(.03,0,1.08,.05,(.5,.42)),env='room',say=0,head_=((.05,.2,.05,.03,-.03),(.25,.4,-.06,-.03,.02),(.5,.65,.05,.03,0)),acts=lambda s:[('fg',P(.37,.50,130,lambda t:26*sin(t*7.5),lambda t:6*sin(t*15))),('bg',Cu(.09,.18,.05,.80,12))],body=1.6)
@shot(56)
def _(d): return Shot(56,d,fg='N',parts=[('ph',lambda p:M.poly(p,'ph',[(.465,.468),(.659,.565),(.548,.918),(.336,.795)],1.2))],cam=(Cam(0,0,0,1.10,cx=.46,cy=.5),Cam(0,0,.04,1.10,cx=.52,cy=.52)),env='table',face=False,lamps=[],acts=lambda s:[('ph',Mv(lambda t:30*(1-ease(seg(t,0,.5)))+Tr(1.6,14,1.8)(t)+44*ease(seg(t,2.2,d+.6)),lambda t:160*(1-ease(seg(t,0,.5)))-18*ease(seg(t,2.2,d+.6)),lambda t:.10*(1-ease(seg(t,0,.5)))+.02*sin(t*21)*ss(1.8,2.,t)+.10*ease(seg(t,2.2,d+.6)),(.5,.7)))],post=lambda s:[dap(.5,2.2,60,seed=3),shade(lambda t:1-.06*ss(1.8,2.2,t)*(1+noise1(t*8)))])
@shot(57)
def _(d): return Shot(57,d,fg='S',parts=[sam('bk',[(.31,.835),(.30,.87)],[(.42,.8),(.2,.8)],(.255,.76,.36,.92))],cam=(Cam(-.05,0,0,1.10,cx=.40,cy=.5),Cam(.02,0,.05,1.10,cx=.46,cy=.55)),whip='in',env='room',acts=lambda s:[('bg',Cu(.27,.45,.12,.62,60,2.4)),('bk',Mv(lambda t:-40+40*seg(t,.35,1.5),lambda t:-85*(1-ease(seg(t,.35,.8)))+900*max(0,t-1.62)**2,lambda t:-.25+.25*seg(t,.35,1.2)+3.2*max(0,t-1.62),(.31,.84))),('bg',Sw(.24,.70,.08,.07,16,4.))],head_=((0,.2,.0,.10,0),(.35,.55,.02,-.12,.06)),hairk=2.2,post=lambda s:[leaf(3,.1,1.5,.5,.6,12,(200,215,225)),leaf(6,.5,1.6,.45,.7,14,(205,215,222))])
@shot(58)
def _(d):
    k=lambda t:ease(seg(t,.3,1.6))-.75*ease(seg(t,2.2,3.6))
    return Shot(58,d,cam=(Cam(0,.02,0,1.06,cx=.5,cy=.55),Cam(0,-.03,.06,1.08,cx=.46,cy=.48)),env='room',acts=lambda s:[('fg',Ro(.72,.50,lambda t:.10*(1-k(t)),.36,.56)),('fg',P(.44,.72,190,Z0,lambda t:-46*(1-k(t))))],gaze=((0,0,.5),(.6,-.4,.2)),post=lambda s:[lambda o,t,c:o],hairk=1.3)
CUT[58]=lambda d:[(3.7,(Cam(0,0,0,2.0,cx=.40,cy=.45),Cam(0,0,.10,2.1,cx=.38,cy=.42)))]
@shot(59)
def _(d): return Shot(59,d,fg='N',parts=[('fg',lambda p:M.sam(p,'fg',[(.78,.55),(.75,.20),(.45,.55),(.90,.70),(.55,.48),(.80,.90)],[(.30,.65),(.2,.3),(.6,.9),(.1,.1)],(.35,.0,1.,1.))),('gl',lambda p:M.sam(p,'gl',[(.32,.66),(.28,.55),(.36,.78)],[(.45,.55),(.2,.8),(.40,.95)],(.15,.38,.42,.90)))],cam=(Cam(0,-.05,0,1.10,cx=.42,cy=.45),Cam(0,.06,.04,1.12,cx=.38,cy=.60)),env='room',mouthk=lambda t:1+.25*sin(t*3),brow=.04,acts=lambda s:[('gl',Mv(lambda t:-26*t,lambda t:-120+26*t+44*t*t,lambda t:-.55+.30*t,(.32,.66))),('fg',P(.46,.55,200,lambda t:60*(1-ease(seg(t,.2,2.6))),lambda t:-26*(1-ease(seg(t,.2,2.6)))))],post=lambda s:[drops(.24,.50,.05,26,620,900,9,4,-2.2,1.5,slow=.42,life=2.),drops(.22,.47,.4,16,520,700,7,9,-1.9,1.2,slow=.40,life=2.)],hairk=.5)
@shot(60)
def _(d): return zoomjolt(Shot(60,d,fg='N',cam=(Cam(0,-.03,0,1.10,cx=.5,cy=.5),Cam(0,0,.03,1.12,cx=.5,cy=.55)),env='table',face=False,lamps=[],post=lambda s:[drops(.45,.72,.0,40,1500,2600,9,3,-pi/2,2.2,life=1.1),drops(.35,.75,.03,24,1100,2300,13,8,-2.2,1.5,(214,206,190),life=1.),shade(lambda t:1+.35*exp(-t*7))]),.0,.10,.03)
@shot(61)
def _(d): return Shot(61,d,cam=In(.10,(.53,.42),f=1.10),env='room',gaze=((0,-.3,.6),(.40,-.5,.1),(.75,-.2,.6)),head_=((.35,.5,0,-.05,-.04),(.72,.85,0,.04,.05)),brow=.03,acts=lambda s:[('fg',P(.48,.46,90,Tr(3,8),Tr(2.4,9)))],post=lambda s:[wetfloor(.75,.10)])
CUT[7]=None
BG=f32([11,8,5]); TL_=f32([196,208,63]); INKW=f32([232,238,236])
def raysart(cx=960,cy=430,R0=90,R1=330,n=17):
    """camera ke chehre wali kiranein: sirf lakeer ke upar"""
    a=np.zeros((H,W),np.uint8); T_=np.full((H,W),9.,f32)
    for i in range(n):
        th=pi+(i+.5)*pi/n; r1=R1*(1. if i%2 else .82); p=(cx+R0*cos(th),cy+R0*sin(th)*1.); q=(cx+r1*cos(th),cy+r1*sin(th)); m=np.zeros((H,W),np.uint8); cv2.line(m,(int(p[0]*8),int(p[1]*8)),(int(q[0]*8),int(q[1]*8)),255,4,cv2.LINE_AA,3); a=np.maximum(a,m); T_=np.where(m>0,abs(i-(n-1)/2)/((n-1)/2),T_)
    X,Y=np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32)); return a.astype(f32)/255,T_,np.sqrt((X-cx)**2+(Y-cy)**2)
def titlecard(d,tail=None,t_text=1.5,lines=(('THE CAMERA THAT',92,650),('PHOTOGRAPHED TOMORROW',118,770)),fadeout=.5,extra=None,cy=470):
    a,TT,RR=raysart(cy=cy); X=np.arange(W,dtype=f32); ln=np.zeros((H,W),f32); ln[cy-2:cy+2]=1; ln=cv2.GaussianBlur(ln,(0,0),.8); xm=1-ss(.55,1.,np.abs(X-960)/760); tx=[(textmask(t,s,y,tr),i) for i,(t,s,y,tr) in enumerate([(q[0],q[1],q[2],q[3] if len(q)>3 else 9) for q in lines])]; hd=np.zeros((H,W),f32); cv2.ellipse(hd,(960,cy),(78,78),0,180,360,1.,-1,cv2.LINE_AA)
    def f(t):
        k=ease(seg(t,.15,1.1)); L=ln*(xm*(np.abs(X-960)<=k*800))[None]; br=1+.12*sin(t*2.2); rr=ease(seg(t,.7,1.9)); A=a*(RR<90+260*np.clip(rr*1.7-TT*.7,0,1)); D=hd*ss(.6,1.1,t)*np.clip(((cy-np.arange(H,dtype=f32)[:,None])-(-2))/1.,0,1)*(np.arange(H)[:,None]>cy-80*ease(seg(t,.55,1.3))); m=np.clip(L+A*.85+D*.9,0,1); g=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9),(W,H),interpolation=cv2.INTER_LINEAR); o=BG+(TL_-BG)*(m*br)[...,None].clip(0,1)+TL_*(g*.55*br)[...,None]
        for q,i in tx:
            u=ease(seg(t,t_text+.35*i,t_text+.35*i+.9)); 
            if u>0: o=o*(1-(q*u)[...,None])+INKW*(q*u)[...,None]
        if extra: o=extra(o,t)
        z=1+.018*t/d; o=cv2.warpAffine(o.astype(f32),f32([[z,0,960*(1-z)],[0,z,540*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR); return o*(ss(0,.25,t)*(1-ss(d-fadeout,d,t)))
    return Card(f)
@shot(20)
def _(d): return titlecard(d)
@shot(28)
def _(d): return Shot(28,d,src=1028,cam=(Cam(0,.02,0,1.08,cx=.5,cy=.5),Cam(0,-.02,.10,1.14,cx=.5,cy=.44)),env='shop',lamps=[],gaze=((0,0,.2),(.18,.25,-.6)),blinks=[.5],head_=((.10,.45,.02,0,-.12),),brow=lambda t:.03*ss(.3,.9,t))
