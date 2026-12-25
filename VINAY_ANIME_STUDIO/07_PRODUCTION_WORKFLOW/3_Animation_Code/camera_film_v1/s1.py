"""Shuruaati shots 1-10"""
from scn import *
def seg_(t,a,b): return ease(seg(t,a,b))
def sh1(d):
    p=Pic(1); m=M.person(p); s=Scene(1,d,cam=(Cam(.0,-.035,0,1.10,cx=.55,cy=.5),Cam(.012,.018,.10,1.16,cx=.6,cy=.55)),parts=[('fg',m)],lamps=[(1338,215,46,.62),(640,446,22,.4),(308,540,14,.5)],fog=(.40,NIGHT),seed=1,dust=50)
    F=s.F[0] if s.F else None; g=s.p.im.astype(f32); gm=cv2.GaussianBlur(ss(2,16,g[...,1]-np.maximum(g[...,2],g[...,0]*.96))*(np.arange(H)[:,None]>620).astype(f32),(0,0),7)
    gs=cv2.resize(gm,(W//G+1,H//G+1)); 
    def grass(x,y): return cv2.remap(gs,(x/G).astype(f32),(y/G).astype(f32),cv2.INTER_LINEAR)
    s.L['bg'].df=Def().add(sway(grass,6,1.5))
    df=Def().add(breath(620,2.6,3.0)).add(move(rot=lambda t:.006*noise1(t*.8),piv=(1325,890)))
    if F: df.add(hair(F,3.2,1.4)).add(head(F,lambda t:-.03+.035*seg_(t,.6,1.6)+.008*noise1(t),yaw=lambda t:.05*noise1(t*.7)))
    # kamar se latka bag aur jacket ka kinara
    df.add(pull(1378,625,34,lambda t:3.2*sin(t*2.1),lambda t:0,50)).add(pull(1290,600,26,lambda t:2.6*sin(t*2.6+1),0,60)); s.L['fg'].df=df
    s.post+=[leaf(1,.3,2.6,.52,.90,10),leaf(4,1.5,2.4,.70,.95,8,(38,66,80)),leaf(7,2.2,2.2,.45,.80,7)]; s.mid['bg']=[lambda o,t,c:moths(*proj(c,s.zat(1338,215),1338,215),6,3,40)(o,t,c)]; return s
def sh2(d):
    p=Pic(2); m=M.person(p,.42,join=True); aL=M.sam(p,'armL',[(.46,.62),(.60,.92),(.43,.53)],[(.62,.75),(.5,.9),(.35,.47)],(.36,.46,.66,1.)); X=np.arange(W)[None]/W; Y=np.arange(H)[:,None]/H; D=ss(.60,.66,p.d); hi=D*(X<.53)*(1-ss(.60,.63,Y)); lo=D*(1-ss(.36,.385,X))*ss(.58,.61,Y)
    prop=p.part('prop',lambda:M.clean(np.maximum(np.maximum(aL,hi),lo)))*m; s=Scene(2,d,cam=(Cam(0,.012,0,1.05,cx=.5,cy=.5),Cam(-.01,-.01,.12,1.10,cx=.47,cy=.45)),parts=[('fg',m),('prop',prop)],fgz=(.62,.9),lamps=[(1448,548,16,.6)],fog=(.5,NIGHT),fogf=.2,seed=2)
    F=s.F[0]; up=lambda t:1-back(seg(t,.05,.85),1.5); trem=lambda t:1.6*sin(t*31)*exp(-((t-1.4)/.9)**2)
    b=breath(760,6,2.8,1.); s.L['fg'].df=Def().add(head(F,lambda t:.05*up(t)-.012*noise1(t*.9),yaw=lambda t:.10*up(t)+.02*noise1(t),pitch=lambda t:.05*up(t))).add(hair(F,7,1.)).add(b)
    s.L['prop'].df=Def().add(move(lambda t:-26*up(t)+trem(t),lambda t:95*up(t)+trem(t+.3)+3*noise1(t),lambda t:.10*up(t),(1180,1080))).add(b)
    def pnt(x,t): warp_patch(x,1385,420,150,80,lambda u,v:(0*u,-7*seg_(t,.9,1.2)*(1-ss(.3,1,np.sqrt(u*u+v*v)))))
    s.L['fg'].paint=pnt
    def glint(o,t,c):
        q=seg(t,1.15,1.7)
        if 0<q<1: X,Y=proj(c,1.3,772+26*(q-.5),500-20*(q-.5)); o=add_glow(o,X,Y,17,(235,240,235),1.0*sin(pi*q)); o=add_glow(o,X,Y,60,(220,225,210),.25*sin(pi*q))
        return o
    s.post.append(glint); return s
def sh3(d):
    p=Pic(3); m=M.person(p); s=Scene(3,d,cam=(Cam(-.02,0,.0,1.07,cx=.46),Cam(.022,0,.07,1.09,cx=.56,cy=.48)),parts=[('fg',m)],fgz=(.5,.8),blur=(5,0,0,4.5),lamps=[(1262,386,24,.8),(1115,365,14,.4)],fog=(.62,NIGHT),fogf=.22,seed=3,flick=.35)
    c=(700,330); s.L['fg'].df=Def().add(breath(620,5,2.7)).add(lambda x,y,t:rot_about(x,y,700,460,.022*noise1(t*.8),1-ss(430,560,y))).add(sway(lambda x,y:(1-ss(270,470,y))*ss(230,300,y+60),5,1.6)).add(pull(840,980,90,lambda t:4*sin(t*2),0,120)); s.post+=[leaf(2,.2,2.1,.66,.92,11)]; return s
def sh4(d):
    p=Pic(4); m=M.person(p,.42); hood=M.sam(p,'hood',[(.3,.75),(.5,.75),(.2,.8)],[(.4,.3),(.65,.95)],(.09,.53,.71,1.)); hood=np.maximum(hood,cv2.dilate(hood,np.ones((9,9),np.uint8)))*m
    # neeche ka badan bhi hood ke saath
    yy=np.arange(H)[:,None]; body=np.maximum(hood,m*ss(840,900,yy*np.ones((1,W)))); s=Scene(4,d,cam=(Cam(.02,0,0,1.05,cx=.5),Cam(-.012,.0,.14,1.10,cx=.42,cy=.52)),parts=[('fg',m)],fgz=(.6,.8),blur=(2.5,6,0,0),lamps=[(1690,385,40,.7),(1848,565,20,.5)],fog=(.45,NIGHT),fogf=.12,seed=4)
    gust=lambda t:.5+.5*sin(t*2.6-1.2); hs=cv2.resize(cv2.GaussianBlur(hood,(0,0),14),(W//G+1,H//G+1))
    def hd(x,y,t):
        w=cv2.remap(hs,(x/G).astype(f32),(y/G).astype(f32),cv2.INTER_LINEAR)*(1-ss(500,1250,x)); q=gust(t); return -w*q*(7+6*np.sin(t*9+y*.02-x*.012)),-w*q*(9*np.sin(t*8+x*.016)+5)
    nape=lambda x,y:np.exp(-(((x-690)/170)**2+((y-560)/110)**2))
    s.L['fg'].df=Def().add(lambda x,y,t:rot_about(x,y,1050,700,-.018*seg_(t,1.5,2.3)+.006*noise1(t),1-ss(640,820,y+(x-1000)*.12))).add(lambda x,y,t:(nape(x,y)*gust(t)*(9*np.sin(t*7+y*.05)-10),nape(x,y)*gust(t)*(16*ss(.8,2.2,t)))).add(sway(lambda x,y:(1-ss(300,520,y))*(1-ss(900,1500,x)*.4)*.8,5,1.3)).add(breath(860,7,2.4)).add(hd)
    E_=dict(x=np.arange(1282,1338),c=(1305,475))
    def pnt(x,t):
        k=seg_(t,1.5,1.72)*(1-.25*seg_(t,2.9,3.1)); r=42; warp_patch(x,1304,476,r,r*1.05,lambda u,v:(13*k*(1-ss(.25,1.,np.sqrt(u*u+v*v))),0*v)); warp_patch(x,1310,395,130,60,lambda u,v:(0*u,8*k*(1-ss(.3,1,np.sqrt(u*u+v*v))))); q=.5+.5*sin(t*4); warp_patch(x,1290,640,70,50,lambda u,v:(0*u,-4*q*(v>0)*(1-ss(.2,1,np.sqrt(u*u+v*v)))))
    s.L['fg'].paint=pnt
    def br(o,t,c):
        """kisi aur ki saans"""
        w,h=W//4,H//4; X,Y=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); q=(t*2.6/(2*pi)-.05)%1; f=1.0*ss(0,.25,q)*(1-ss(.55,1.,q)); head_=-20+260*q; y0=128+8*np.sin(X*.05-t*3)+4*np.sin(X*.11-t*5); wd=5+X*.10; n=scroll(FOG,1.6,3.2,-t*70,0,w,h); a=np.exp(-((Y-y0)/wd)**2)*ss(.30,.75,n)*(1-ss(head_-70,head_,X))*(1-ss(150,215,X))*f; a=cv2.resize(cv2.GaussianBlur(a.astype(f32),(0,0),1.5),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*.62; return o*(1-a)+f32([225,215,200])*a
    s.L['bg'].df=Def().add(lambda x,y,t:(lambda w:(w*(10*np.sin(x*.016+t*3.1)+14*np.sin(t*.9)),w*(13*np.sin(x*.014+t*3.6)+6*np.sin(x*.031+t*5))))((1-ss(560,800,x))*np.exp(-((y-530)/110)**2)))
    s.post.append(br); return s
def sh5(d):
    p=Pic(5); s=Scene(5,d,cam=(Cam(0,0,0,1.04),Cam(0,0,0,1.04)),blur=(0,0,0,0),fog=None,fogf=.07,dust=25,seed=5,handheld=.0011); im=s.p.im.astype(f32); T=cv2.GaussianBlur(teal(s.p.im),(0,0),1.2)[...,None]; g=im.mean(2,keepdims=True); off=im*(1-T)+(g*.80+f32([4,2,0]))*T; lit=np.clip(im*(1+.18*T)+T*f32([26,24,4]),0,255); K=.42
    lens=np.exp(-(((np.arange(W)[None]-956)/170)**2+((np.arange(H)[:,None]-610)/170)**2)).astype(f32)[...,None]
    base=s.L['bg'].tex
    def glow(t): 
        if t<K: return 0.
        q=t-K; return .62*(1-exp(-q*9))+.75*exp(-q*3.2)*(1-exp(-q*24))
    def draw(tx,t):
        k=glow(t); tx[:]=np.clip(off*(1-min(1,k))+lit*min(1,k)+T*30*max(0,k-1),0,255).astype(np.uint8)
        pr=14*seg_(t,K-.17,K-.02)*(1-seg_(t,K+.12,K+.4)); warp_patch(tx,1395,215,150,95,lambda u,v:(0*u,-pr*(1-ss(.35,1.,np.sqrt(u*u+v*v)))))
        a=-.5*seg_(t,K,K+.5); warp_patch(tx,955,610,142,142,lambda u,v:(lambda w,X,Y:(w*(X*cos(a)+Y*sin(a)-X),w*(-X*sin(a)+Y*cos(a)-Y)))(1-ss(.72,1.,np.sqrt(u*u+v*v)),u*142,v*142))
    s.L['bg'].paint=draw; s.L['bg'].df=Def().add(breath(300,3,2.6))
    oc=s.camera
    def cam(t): c=oc(t); q=t-K; c.f*=1+.055*seg_(t,K-.03,K+.10)+.03*seg(t,K,d); c.ty+=.007*spring(q,7,9); c.r+=.006*spring(q,6,8); return c
    s.camera=cam
    def gl(o,t,c): 
        k=glow(t); X,Y=proj(c,s.zat(955,610),955,610); o=add_glow(o,X,Y,95,TEAL,.55*k); return add_glow(o,X,Y,330,TEAL,.16*k)
    s.post.append(gl); return s
def sh6(d):
    p=Pic(6); im=p.im; X,Y=np.meshgrid(np.arange(W),np.arange(H)); sl0,sl1=(1286-960)*2,(1552-960)*2; yb=lambda x:((870-480)*2-6)+(x-650)*(-28/530.)
    ph=((X>642)&(X<1226)&(Y>yb(X)+6)&(X>650+(Y-790)*.055-10)&(X<1188+(Y-750)*.055+8)).astype(f32); key=M.sam(p,'key',[(.79,.395),(.757,.4),(.795,.36),(.80,.44)],[(.70,.35),(.85,.4)],(.735,.29,.82,.49))
    nd=np.zeros((H,W),f32); cv2.fillPoly(nd,[np.array([[882,452],[884,390],[883,346],[889,344],[896,372],[907,452],[896,480]])],1.,cv2.LINE_AA); cv2.circle(nd,(896,464),23,1.,-1,cv2.LINE_AA)
    s=Scene(6,d,cam=(Cam(0,-.06,0,1.13,cx=.44),Cam(0,.06,.03,1.13,cx=.44)),parts=[('nd',nd),('key',key),('ph',ph)],fgz=(.6,.62),fog=None,fogf=.05,dust=25,seed=6,handheld=.0013); s.L['nd'].Z=1.25
    # photo ke peeche camera ka asli badan
    b=s.L['bg'].tex; q_=np.linspace(0,1,46)[None,:,None]; b[342:444,868:914]=(b[342:444,866:868].mean(1,keepdims=True)*(1-q_)+b[342:444,914:916].mean(1,keepdims=True)*q_).astype(np.uint8); a0=im[:,628].astype(f32); a1=im[:,1262].astype(f32)
    for x in range(640,1250):
        u=(x-628)/634.; o0=int(round((628-x)*-.0545)); o1=int(round((1262-x)*-.0545)); yy=np.arange(max(700,int(yb(x))+4),960); c0=a0[np.clip(yy+o0*-1*-1,0,H-1)]; c1=a1[np.clip(yy+o1,0,H-1)]; q=c0*(1-u)+c1*u; y2=yy<(906-(x-628)*.0545); b[yy[y2],x]=q[y2]
    for x in range(646,1200): y_=int(yb(x))+4; b[y_:y_+13,x]=im[y_-52:y_-39,x] if False else (b[y_:y_+13,x]*.5+f32([172,165,158])*.5).astype(np.uint8); b[y_+13:y_+16,x]=(28,24,22)
    bg=s.L['bg']; bg.Z=1.25; s.L['ph'].Z=1.25; s.L['key'].Z=1.25
    out=lambda t:64+266*(1-(.30*seg_(t,.15,.55)+.32*seg_(t,.8,1.2)+.38*seg_(t,1.45,1.9))); jit=lambda t:1.4*sin(t*50)*(1-seg(t,1.7,2.0))
    pt=s.L['ph'].tex; xx,yy=X,Y; low=ss(0,3,yy-(1022-(xx-650)*.052)); pt[...,:3]=(pt[...,:3]*(1-low[...,None])+f32([218,206,190])*low[...,None]).astype(np.uint8); pt[...,3]=(pt[...,3]*(1-ss(0,2,yy-(1076-(xx-650)*.052)))).astype(np.uint8)
    s.L['ph'].df=Def().add(lambda x,y,t:(0*x+.055*out(t)+jit(t),0*y+out(t)))
    clip=ph.copy()
    lay=s.L['ph']; od=lay.draw
    def drw(o,c,t,b=0,g=None):
        q=od(None if False else np.zeros_like(o),c,t,b,g); x,y=view(c,lay.Z); a=cv2.remap(s.L['ph'].tex[...,3],full((x+.055*out(t)).astype(f32)),full((y+out(t)).astype(f32)),cv2.INTER_LINEAR).astype(f32)/255; k=cv2.remap(clip,full(x.astype(f32)),full(y.astype(f32)),cv2.INTER_LINEAR); sh=np.clip((full(y.astype(f32))-yb(full(x.astype(f32))))/60,.35,1); a=(a*k)[...,None]; q2=cv2.remap(s.L['ph'].tex[...,:3],full((x+.055*out(t)).astype(f32)),full((y+out(t)).astype(f32)),cv2.INTER_LINEAR).astype(f32)*sh[...,None]; return o*(1-a)+q2*a
    lay.draw=drw
    s.L['key'].df=Def().add(lambda x,y,t:(0*x,(y-(692-480)*2)*(1/max(.12,abs(cos(pi*seg_(t,.1,2.2))))-1)))
    s.L['nd'].df=Def().add(move(rot=lambda t:-(.10*sin(t*38)*(1-.5*seg(t,1.9,2.4))+.16*noise1(t*4)),piv=(896,464)))
    def gl(o,t,c): X_,Y_=proj(c,1.25,(1394-960)*2,(512-480)*2); return add_glow(o,X_,Y_,40,TEAL,.5+.12*sin(t*3))
    s.post.append(gl); return s
def sh7(d):
    p=Pic(7); a=M.sam(p,'fg',[(.85,.2),(.93,.45),(.9,.85),(.78,.85),(.7,.1)],[(.5,.4),(.68,.7),(.4,.9)],(.64,0,1.,1.)); D=ss(.50,.56,p.d)*(np.arange(W)[None]>1180); a=M.clean(np.maximum(a,D)); hl=M.sam(p,'handL',[(.29,.75),(.35,.71),(.27,.88)],[(.45,.6),(.45,.74)],(.23,.63,.45,1.)); hr=M.sam(p,'handR',[(.68,.78),(.62,.66)],[(.5,.6),(.85,.8)],(.58,.51,.78,.98)); q=np.zeros((H,W),f32); cv2.fillPoly(q,[np.array([[574,280],[1114,190],[1219,808],[716,908]])],1.,cv2.LINE_AA)
    X=np.arange(W)[None]/W; Y=np.arange(H)[:,None]/H; hd=ss(.33,.39,p.d)*(X>.22)*(X<.82)*(Y>.49); hold=p.part('hold',lambda:M.clean(np.maximum(np.maximum(np.maximum(hl,hr),hd),q)*(1-a))); s=Scene(7,d,cam=(Cam(-.03,.02,0,1.05,cx=.52,cy=.5),Cam(-.025,-.012,.26,1.10,cx=.47,cy=.5)),parts=[('hold',hold),('fg',a)],fgz=(.62,.9),blur=(1,7,0,1.5),lamps=[(418,66,26,.6),(390,232,16,.5)],fog=(.42,NIGHT),fogf=.12,seed=7)
    up=lambda t:1-back(seg(t,0,.8),1.2)
    s.L['hold'].df=Def().add(move(lambda t:2.2*noise1(t*2.1)+1.2*sin(t*27)*exp(-((t-2.0)/.5)**2),lambda t:150*up(t)+3*noise1(t*1.7+2),lambda t:-.09*up(t)+.007*noise1(t),(900,1000))).add(pull(735,735,60,lambda t:0,lambda t:46*(1-seg_(t,1.3,1.75))-46*0,60) if False else (lambda x,y,t:(0*x,0*y)))
    s.L['fg'].df=Def().add(lambda x,y,t:rot_about(x,y,1700,560,-.028*seg_(t,1.2,2.2)+.006*noise1(t),1-ss(560,760,y))).add(sway(lambda x,y:(1-ss(250,480,y))*(1-ss(1500,1900,x)*.5),6,1.4)).add(breath(860,7,2.9))
    return s
def sh8(d):
    p=Pic(8); a=M.sam(p,'fg',[(.05,.3),(.1,.1),(.22,.75),(.05,.9),(.15,.55)],[(.42,.6),(.36,.9),(.3,.3)],(0,0,.335,1.)); a=M.clean(np.maximum(a,ss(.60,.66,p.d)*(np.arange(W)[None]<620)*(np.arange(H)[:,None]>500))); r=M.sam(p,'ar',[(.42,.63),(.38,.85),(.48,.85),(.42,.42)],[(.1,.4),(.2,.8),(.65,.6)],(.27,.15,.64,1.)); r=M.clean(np.maximum(r,M.person(Pic(8),None) if False else r)); X=np.arange(W)[None]/W; Y=np.arange(H)[:,None]/H; r=np.maximum(r,cv2.dilate((r>.5).astype(f32),np.ones((61,61),np.uint8))*p.part('per',lambda:M.prep.person(p.im))*(X>.255)*(X<.64)*(1-(Y<.42)*(X>.53))*(Y>.15)*(1-(X<.355)*(Y<.52))); r=M.clean(r); k=np.ones((13,13),np.uint8); r=cv2.erode(cv2.dilate(r,k),k); a=cv2.erode(cv2.dilate(a,k),k); r=np.maximum(r*(1-a),cv2.dilate(r,np.ones((121,121),np.uint8))*a*ss(0,4,np.arange(H)[:,None]-(715+(564-np.arange(W)[None])*.6)))
    both=M.clean(np.maximum(a,r*(1-(cv2.dilate(r,np.ones((121,121),np.uint8))*a>.5)))); both=cv2.morphologyEx(np.maximum(both,a),cv2.MORPH_CLOSE,np.ones((61,61),np.uint8)); both=both*(1-ss(0,3,(700+(564-np.arange(W)[None])*.62)-np.arange(H)[:,None])*(np.arange(W)[None]>500)*(np.arange(W)[None]<610)*(a<.5)*(r<.5))
    s=Scene(8,d,cam=(Cam(-.05,0,0,1.05,cx=.42),Cam(.0,-.02,.36,1.12,cx=.425,cy=.45)),parts=[('fg',both)],fgz=(.35,1.0),bgz=(.34,.62),lamps=[(480,300,38,.7),(350,490,18,.4)],fog=(.5,NIGHT),fogf=.14,seed=8,vig=1.15)
    sm=cv2.GaussianBlur(cv2.resize(a,(W//G+1,H//G+1),interpolation=cv2.INTER_AREA),(0,0),5); s.L['fg'].Z=(1.55-.30*sm).astype(f32)
    def lev(m,sg): q=cv2.resize(s.p.im.astype(f32)*m[...,None],(W//2,H//2),interpolation=cv2.INTER_AREA); w=cv2.resize(m,(W//2,H//2),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),sg/2)/np.maximum(cv2.GaussianBlur(w,(0,0),sg/2),1e-3)[...,None],(W,H))
    ma=cv2.GaussianBlur(a,(0,0),2.5)[...,None]; A_=[s.p.im.astype(f32),lev(a,4),lev(a,11)]; R_=[s.p.im.astype(f32),lev(np.maximum(r,both-a).clip(0,1),3.5),lev(np.maximum(r,both-a).clip(0,1),7)]
    def rack(L_,k): k=min(1.,max(0.,k))*2; i_=min(1,int(k)); return L_[i_]*(1-(k-i_))+L_[i_+1]*(k-i_)
    s.L['bg'].df=Def(); f=lambda t:seg_(t,.9,1.9); FA=[q for q in s.F if q.c[0]<500]; FR=[q for q in s.F if q.c[0]>=500]
    d1=Def().add(breath(860,5,2.0)); pf=lambda x,t:None
    if FA: F=FA[0]; d1.add(head(F,lambda t:.012*noise1(t*2),yaw=lambda t:.08*seg_(t,1.5,2.0),neck=(80,560))).add(hair(F,5,1.)); pf=lambda x,t:([lids(x,e,blink_curve(t,[.55,1.75])) for e in F.eyes],[iris(x,e,8*seg_(t,1.0,1.12),0) for e in F.eyes])
    d2=d1
    if FR: F2=FR[0]; d2.add(hair(F2,6,1.)).add(head(F2,lambda t:.05*seg_(t,2.6,3.3),pitch=lambda t:.03*seg_(t,2.6,3.3)))
    g=s.p.im; gx0,gx1,gy0,gy1=640,960,380,520; gg=g[gy0:gy1,gx0:gx1,:3].astype(f32); gm=(gg.max(2)<62).astype(np.uint8); n_,La,st_,_=cv2.connectedComponentsWithStats(gm); gm=np.isin(La,[i for i in range(1,n_) if st_[i,4]>1500]).astype(f32); gm=cv2.GaussianBlur(cv2.erode(gm,np.ones((5,5),np.uint8)),(0,0),1.5); xx,yy=np.meshgrid(np.arange(gx0,gx1),np.arange(gy0,gy1))
    def glass(tx,t):
        q=seg(t,2.5,3.5)
        if 0<q<1: sw_=xx*.92+yy*.55-(760+420*q); b_=(np.exp(-(sw_/15)**2)+.55*np.exp(-((sw_+44)/7)**2))*gm*sin(pi*q); tx[gy0:gy1,gx0:gx1,:3]=np.clip(gg+b_[...,None]*f32([215,200,70])*.85,0,255).astype(np.uint8)
    def pnt(tx,t):
        q=s.p.im.copy() if not hasattr(s,'_c') else s._c.copy(); glass(q,t); pf(q,t); A_[0]=q.astype(f32); R_[0]=A_[0]; tx[...,:3]=np.clip(rack(A_,f(t))*ma+rack(R_,1-f(t))*(1-ma),0,255).astype(np.uint8)
    s.L['fg'].paint=pnt; s.L['fg'].df=d1; o2=s.L['bg'].draw; s.L['bg'].draw=lambda o,c,t,b=0,g=None:o2(o,c,t,5+3*f(t),g)
    def gl(o,t,c): 
        X,Y=proj(c,1.25,38,1000); return add_glow(o,X,Y,110,TEAL,(.32+.1*sin(t*3))*(1-.4*f(t)))
    s.mid['fg']=[gl]; return s
def sh9(d):
    p=Pic(9); m=M.person(p); s=Scene(9,d,cam=(Cam(0,0,0,1.10,cx=.5,cy=.45),Cam(0,0,.10,1.14,cx=.5,cy=.40)),parts=[('fg',m)],fgz=(.55,.9),blur=(0,3,0,0),lamps=[(1582,150,36,.8),(1378,378,18,.5),(100,405,15,.5)],fog=(.42,NIGHT),fogf=.12,seed=9)
    F=s.F[0]; q=lambda t:1-back(seg(t,.02,.42),1.9); sw=lambda t:spring(t-.22,2.0,3.4) if t>.22 else -seg(t,0,.22)
    hr=lambda x,y,t:(lambda w:(-w*34*sw(t),w*10*abs(sw(t))))(ss(.75,1.6,np.sqrt(((x-F.c[0])/F.rx)**2+((y-F.c[1])/F.ry)**2))*(1-ss(F.c[1]+20,F.c[1]+F.ry*1.1,y))*(1-ss(2.0,2.7,np.sqrt(((x-F.c[0])/F.rx)**2+((y-F.c[1])/F.ry)**2))))
    s.L['fg'].df=Def().add(head(F,lambda t:-.07*q(t)+.008*noise1(t*2),yaw=lambda t:-.30*q(t),pitch=lambda t:.02*q(t))).add(hr).add(hair(F,4,1.)).add(move(lambda t:-60*q(t),lambda t:12*abs(q(t)),lambda t:-.035*q(t),(970,1080))).add(breath(620,9,1.1)).add(pull(690,900,110,lambda t:7*spring(t-.3,3,5) if t>.3 else 0,lambda t:-9*spring(t-.3,3,5) if t>.3 else 0))
    def pnt(x,t):
        for e in F.eyes: iris(x,e,-9*(1-seg_(t,.30,.40))+7*seg_(t,.85,.93),0); lids(x,e,blink_curve(t,[-.02,1.12],.26))
        mouth(x,F,1+.45*seg_(t,.35,.6)-.25*seg_(t,.9,1.2)); brows(x,F,.05*seg_(t,.3,.45))
    s.L['fg'].paint=pnt; oc=s.camera
    def cam(t): c=oc(t); u=1-(1-seg(t,0,.40))**3; c.tx+=-.55*(1-u)+.012*spring(t-.40,3.,6) if t>.0 else -.55; return c
    s.camera=cam; base=s.__call__; s.whip=lambda t:340*(1-seg(t,0,.40))**2; return s
def sh10(d):
    s=Scene(10,d,cam=(Cam(-.012,0,0,1.06),Cam(.004,0,.05,1.07)),lamps=[],fog=(.7,NIGHT),fogf=.25,seed=10,flick=.2); L=s.L['bg']; lx,ly=1160,20 
    a=lambda t:.10*sin(t*2.3+.4); w=lambda x,y:np.exp(-((x-1188)/125)**4)*ss(-10,60,y)*(1-ss(205,250,y))
    L.df=Def().add(lambda x,y,t:rot_about(x,y,1188,0,a(t),w(x,y)))
    def gl(o,t,c): X,Y=proj(c,s.zat(1188,180),1188+178*sin(a(t)),180); f=s.lampf(t,0); o=add_glow(o,X,Y,40,WARM,.7*f); return add_glow(o,X+90*sin(a(t)),Y+140,170,WARM,.17*f)
    s.mid['bg']=[gl]; s.post+=[leaf(3,.0,1.6,.72,.93,11)]; return s
SH=[(sh1,4.0),(sh2,2.8),(sh3,2.2),(sh4,3.8),(sh5,1.8),(sh6,2.7),(sh7,3.4),(sh8,4.2),(sh9,1.6),(sh10,1.5)]
