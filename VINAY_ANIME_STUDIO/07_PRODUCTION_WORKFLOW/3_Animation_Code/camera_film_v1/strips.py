"""photo ki safed patti ke paas wale shots aur unpar ubharti syahi"""
from auto import *
from PIL import Image,ImageDraw,ImageFont
FT='/home/user/film/font/'
QD={'p1':(7,[[615,306],[1086,234],[1170,714],[726,780]]),'p6':(96,[[468,192],[1384,100],[1432,792],[520,868]]),'wall':(118,[[456,160],[1412,92],[1468,792],[508,864]]),'stn':(142,[[560,180],[1344,88],[1432,760],[640,888]]),'ar':(162,[[500,116],[1408,116],[1408,864],[500,864]]),'old':(181,[[248,92],[1684,92],[1684,1000],[248,1000]]),'three':(230,[[468,180],[1392,104],[1448,800],[524,868]]),'door':(234,[[472,180],[1392,104],[1448,800],[524,872]]),'cat':(65,[[596,164],[1220,72],[1300,640],[690,740]]),'st1':(87,[[0,0],[1,0],[1,1],[0,1]])}
def rect(key,w=1600,h=1280):
    n,q=QD[key]; im=cv2.imread(f'u/{n}.jpg'); return cv2.warpPerspective(im,cv2.getPerspectiveTransform(f32(q),f32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC)
PW,PH,SY=2000,1960,1420   # photo ka naap, patti yahan se
def base(key,dark=False,aged=False):
    """142 wale haath mein nayi badi photo"""
    f=f'u/st_{key}.jpg'; a142=cv2.imread('u/142.jpg'); quad=f32([[503,130],[1382,27],[1489,891],[610,1006]])
    A=cv2.getRotationMatrix2D((1050,880),-5.2,2.02); A[0,2]+=960-1050; A[1,2]+=640-880; A3=np.vstack([A,[0,0,1]]); H_=A3@cv2.getPerspectiveTransform(f32([[0,0],[PW,0],[PW,PH],[0,PH]]),quad)
    if not os.path.exists(f):
        r=np.random.default_rng(4); pap=np.full((PH,PW,3),f32([196,209,214]),f32) if not aged else np.full((PH,PW,3),f32([168,204,222]),f32); n=cv2.resize(r.normal(0,1,(PH//3,PW//3)).astype(f32),(PW,PH),interpolation=cv2.INTER_CUBIC); pap+=n[...,None]*(1.6 if not aged else 4); pap*=(1-.06*(np.linspace(0,1,PH)[:,None,None]))
        if aged: q=cv2.resize(FOG,(PW,PH)); pap*=(1-.28*ss(.45,.9,q))[...,None]
        pic=np.zeros((1280,1800,3),np.uint8)+np.uint8([14,10,8]) if dark else cv2.resize(rect(key),(1800,1280),interpolation=cv2.INTER_CUBIC); pic=cv2.GaussianBlur(pic,(0,0),2.2)
        y0=SY-1280; pap[y0:SY,100:1900]=pic; cv2.rectangle(pap,(97,y0-3),(1903,SY+3),(150,160,165),4,cv2.LINE_AA)
        bg=cv2.warpAffine(a142,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); bg=cv2.GaussianBlur(bg,(0,0),1.6).astype(f32); m=cv2.warpPerspective(np.ones((PH,PW),f32),H_,(W,H),flags=cv2.INTER_AREA); ph=cv2.warpPerspective(pap,H_,(W,H),flags=cv2.INTER_AREA)
        sh=cv2.GaussianBlur(m,(0,0),16); sh=np.roll(sh,(14,8),(0,1)); bg*=(1-.45*np.clip(sh-m,0,1))[...,None]; o=bg*(1-m[...,None])+ph*m[...,None]; hd=hands(A); hs=np.roll(cv2.GaussianBlur(hd,(0,0),12),(10,10),(0,1)); o*=(1-.35*np.clip(hs,0,1)*(1-hd))[...,None]; sk=cv2.GaussianBlur(cv2.warpAffine(a142,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),(0,0),1.); o=o*(1-hd[...,None])+sk*hd[...,None]; cv2.imwrite(f,np.clip(o,0,255).astype(np.uint8),[1,96])
    return H_,A
def hands(A=None):
    p=Pic(142); a=M.sam(p,'hl',[(.10,.80),(.28,.76),(.33,.72)],[(.6,.9),(.7,.5),(.45,.88)],(.07,.55,.40,1.)); b=M.sam(p,'hr',[(.86,.75),(.76,.72),(.72,.70)],[(.5,.9),(.5,.5),(.62,.85)],(.62,.45,1.,1.)); m=np.maximum(a,b); m=np.where(m>.5,1.,0.).astype(f32); m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),(0,0),1.); return m if A is None else cv2.warpAffine(m,A,(W,H),flags=cv2.INTER_LINEAR)
class Ink:
    """syahi ki tarah ubharte akshar. H_: photo-naap se tasveer tak"""
    def __init__(s,lines,H_,cy=None,size=None,col=(62,50,14),glow=True,cps=15.,w=PW,maxw=1520,y0=SY+20,y1=PH-60,align=1.):
        s.it=[]; s.col=f32(col); s.glow=glow; n=len(lines); sz=size or 170
        while True:
            F=ImageFont.truetype(FT+'elite.ttf',sz)
            if max(F.getlength(q[0]) for q in lines)<=maxw and n*sz*1.12<=(y1-y0): break
            sz-=4
        lh=sz*1.14; top=(y0+y1)/2-lh*n/2
        for i,(tx,t0) in enumerate(lines):
            im=Image.new('L',(w,int(lh)+40),0); dr=ImageDraw.Draw(im); x=(w-F.getlength(tx))/2; tm=np.full((int(lh)+40,w),t0,f32)
            for j,ch in enumerate(tx): dr.text((x,20),ch,font=F,fill=255); wd=F.getlength(ch); a,b=int(x),int(x+wd)+1; tm[:,a:b]=t0+j/cps; x+=wd
            tm[:,int(x):]=t0+len(tx)/cps; Tm=np.array([[1,0,0],[0,1,top+i*lh-20],[0,0,1.]]); HH=H_@Tm; g=cv2.warpPerspective(np.asarray(im).astype(f32)/255,HH,(W,H),flags=cv2.INTER_AREA); 
            ys,xs=np.where(g>.02); 
            if not len(ys): continue
            a,b,c,d=max(0,ys.min()-16),min(H,ys.max()+16),max(0,xs.min()-16),min(W,xs.max()+16); tw=cv2.warpPerspective(tm,HH,(W,H),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE); g=g[a:b,c:d]; s.it.append((a,b,c,d,g,cv2.GaussianBlur(g,(0,0),2.2),cv2.GaussianBlur(g,(0,0),8),tw[a:b,c:d],t0))
    def __call__(s,tx,t):
        for a,b,c,d,g,g2,g8,tw,t0 in s.it:
            if t<t0: continue
            u=np.clip((t-tw)/.38,0,1); B=.55*g+.45*np.clip(g2*1.5,0,1); al=np.clip((B+u*1.25-1.12)/.30,0,1)*np.clip(g*3,0,1); q=tx[a:b,c:d,:3].astype(f32); fr=(1-np.clip((t-tw)/1.3,0,1))*(u>0)
            if s.glow: q+=(cv2.GaussianBlur(fr*al,(0,0),6)*.9)[...,None]*f32([90,82,10])
            col=s.col+(f32([170,160,40])-s.col)*(fr[...,None]*.6 if s.glow else 0); tx[a:b,c:d,:3]=np.clip(q*(1-al[...,None])+col*al[...,None],0,255).astype(np.uint8)
def strip(key,lines,d,cam=None,dark=False,aged=False,hold=1.,env='table',col=None,**k):
    H_,A=base(key,dark,aged); ink=Ink(lines,H_,col=col or ((62,50,14) if not dark else (232,240,240)),**({'cy':None})) if not dark else Ink(lines,H_,col=(228,238,240),glow=False,cps=1e6,y0=SY-900,y1=SY-420,maxw=1500)
    s=Shot(k.pop('g',11),d,src=f'st_{key}',fg=lambda p:hands(A),cam=cam or In(.06,(.5,.56),f=1.05),env=env,face=False,lamps=[],teal=False,bgz=(.62,.66),fgz=(.68,.72),hh=.0022*hold,**k); 
    s.L['bg'].paint=ink; w=Su(Tr(2.2*hold,1.1),Tr(1.*hold,6.)); wy=Tr(2.6*hold,.9)
    for nm in('bg','fg'): s.L[nm].df=Def().add(Mv(w,wy,lambda t:.0022*hold*noise1(t*.9),(.5,1.1)))
    s.L['fg'].df.add(P(.06,.75,150,Os(2.5,.35),Os(3.5,.42))); return s
