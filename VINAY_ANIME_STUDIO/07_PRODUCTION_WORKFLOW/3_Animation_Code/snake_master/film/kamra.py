"""THE SNAKE MASTER: the camera that really moves through the painted places, and the special pictures of the intro.
A place is seen as a room (floor, ceiling, walls, far wall): when the camera moves, near things move more than far ones."""
from pathlib import Path
from snakes import *
from core import zoomblur
class Box:
    """x,y: the point where all lines of the room meet; l r t b: from there to the left, right, top, bottom; q0: how near the far wall is (0..1); rnd: a round shaft seen from above"""
    def __init__(s,x=.5,y=.7,l=.5,r=.5,t=.7,b=.3,q0=.2,rnd=False):s.x,s.y,s.l,s.r,s.t,s.b,s.q0,s.rnd=x,y,l,r,t,b,q0,rnd
    def Q(s,dx,dy):
        if s.rnd:return np.maximum(np.hypot(dx/s.r,dy/s.b),s.q0)-s.q0
        q=np.maximum(np.maximum(-dx/s.l,dx/s.r),np.maximum(-dy/s.t,dy/s.b));return np.maximum(q,s.q0)-s.q0
BOX=dict(M1=Box(.5,.70,.5,.5,.7,.30,.22),M2=Box(.5,.17,30,30,30,.83,.0),M3=Box(.5,.62,.5,.5,.62,.38,.18),M4=Box(.30,.60,.35,.8,.6,.40,.15),M5=Box(.45,.52,.45,.55,.52,.48,.10),
    M6=Box(.5,.80,r=.62,b=1.05,q0=.30,rnd=True),M7=Box(.5,.70,r=.62,b=1.0,q0=.30,rnd=True),M8=Box(.45,.5,9,.55,9,9,.05),R1=Box(.605,.655,.605,.395,.655,.345,.03),R2=Box(.5,.45,.6,.6,.6,.55,.05))
_GX,_GY=np.meshgrid(np.arange(0,W//8+2)*8.-W/2,np.arange(0,H//8+2)*8.-H/2);_UX,_UY=((U+W/2)/8).astype(f32),((V+H/2)/8).astype(f32)
STARS_SEEN=[]
def deep(bg,cam,trk=(0,0,0),*items,blur=0,dim=1.,lit=None,ang=0.,box=None,rush=0.):
    """cam(t): (middle x, middle y, width) as in shc. trk: how far the camera goes: (to the side, down, forward), parts, numbers or f(t). ang: turn of the camera in radians. rush: motion blur from the middle"""
    cam=cam if callable(cam) else (lambda t,c=cam:c);bx=box or BOX[bg]
    def view(t):
        x,y,w=cam(t);tx,ty,tz=(trk(t) if callable(trk) else trk);tx+=.0010*sin(t*1.1);ty+=.0008*sin(t*1.4+2);r=val(ang,t);c,q_=cos(r),sin(r);v=type('V',(),{})()
        def p(a,b):
            dx,dy=np.asarray(a,float)-bx.x,np.asarray(b,float)-bx.y;q=bx.Q(dx,dy);den=np.maximum(1-tz*q,.06);X=((dx+tx*q)/den+bx.x-x)/w*W;Y=((dy+ty*q)/den+bx.y-y)/w*H;return X*c-Y*q_+W/2,X*q_+Y*c+H/2
        v.p=p;v.s=lambda a,b:1/np.maximum(1-tz*bx.Q(np.asarray(a,float)-bx.x,np.asarray(b,float)-bx.y),.06);v.w=w;v.x,v.y,v.X,v.Y=x,y,x,y;v.ang=r
        gx,gy=_GX*c+_GY*q_,-_GX*q_+_GY*c;ex,ey=gx/W*w+x-bx.x,gy/H*w+y-bx.y;dx,dy=ex.copy(),ey.copy()
        for _ in range(14):q=bx.Q(dx,dy);k=np.maximum(1-tz*q,.06);dx,dy=ex*k-tx*q,ey*k-ty*q
        return v,dx+bx.x,dy+bx.y
    def f(t,u,T_):
        v,a,b=view(t);BH,BW=BG[bg][0].shape[:2];s0=v.w*BW/W;l=1 if s0>1.6 else 0;k=2**l;X=cv2.remap((a*BW).astype(f32),_UX,_UY,cv2.INTER_LINEAR);Y=cv2.remap((b*BH).astype(f32),_UX,_UY,cv2.INTER_LINEAR)
        im=cv2.remap(BG[bg][l],((X+.5)/k-.5),((Y+.5)/k-.5),cv2.INTER_LINEAR if s0/k>.75 or blur>2 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(f32)
        if blur:im=soft(im,blur)
        im=im*dim;key=lit or bg;keep=im.copy() if any(getattr(i,'needbg',0) for i in items) else None
        for i in items:
            if getattr(i,'needbg',0):i.bg=keep
            im=i(im,t,u,T_,key,v) if getattr(i,'view',0) else i(im,t,u,T_,key)
        rb=val(rush,t);return zoomblur(im,rb) if rb>.004 else im
    f.look=lambda t:view(t);f.bg=bg;f.items=items;f.key=lit or bg;f.snd=[q for i in items for q in getattr(i,'snd',())];return f
def way(*pts):
    """like go(), for any number of values: (second, a, b, c ...), softly from one to the next"""
    T0=[p[0] for p in pts]
    def g(t):
        i=int(np.clip(np.searchsorted(T0,t)-1,0,len(pts)-2));a,b=pts[i],pts[i+1];e=float(s(a[0],b[0],t));return tuple(p+(q-p)*e for p,q in zip(a[1:],b[1:]))
    return g
def line_(*pts):
    """like way(), but with even speed (a camera that is already moving when the shot begins)"""
    T0=[p[0] for p in pts];return lambda t:tuple(float(np.interp(t,T0,[p[j] for p in pts])) for j in range(1,len(pts[0])))
def TILT(fn,ang):
    """the whole picture turned (Dutch angle), enlarged just enough that no corner is seen"""
    def f(t,u,T_):
        a=val(ang,t);k=abs(cos(a))+abs(sin(a))*W/H;return cv2.warpAffine(fn(t,u,T_).astype(f32),cv2.getRotationMatrix2D((W/2,H/2),np.degrees(a),k),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    for q in('bg','items','key','snd','actor','amb'):
        if hasattr(fn,q):setattr(f,q,getattr(fn,q))
    return f
def CLOUDS(v=.5,speed=.55,col=(96,78,70),n=4,to=99.):
    """mist through which the camera flies: it comes nearer and goes past"""
    def f(im,t,u,T_,key):
        for i in range(n):
            q=(t*speed+i/n)%1;z=.35*np.exp(q*2.6);a=sin(pi*q)**1.3*v*max(0.,1-max(0,t-to)*2.5)
            if a<.01:continue
            m=wrap(MIST,U[::4,::4]/z*.8+i*330,V[::4,::4]/z*1.5+i*170);m=np.clip(m*1.25-.42,0,1)*a;m=cv2.resize(m.astype(f32),(W,H))[...,None];im=im*(1-m)+f32(col)*m
        return im
    f.fx='CLOUDS';return f
def BEACONS(*pts,col=(60,60,255)):
    """red lamps on high towers"""
    def f(im,t,u,T_,key,view=None):
        L=np.zeros((H//4,W//4),f32)
        for i,(a,b) in enumerate(pts):
            x,y=view.p(a,b);k=max(0.,sin(t*3.1+i*1.9))**3
            if 0<x<W and 0<y<H:L+=(np.exp(-((np.arange(W//4)[None]*4-x)**2+(np.arange(H//4)[:,None]*4-y)**2)/(2*(9/view.w*.6)**2))*k).astype(f32)
        return im+cv2.resize(L,(W,H))[...,None]*f32(col)*.9
    f.view=True;f.fx='BEACONS';return f
def STREAKS(v=1.,col=(235,215,190),n=70,r0=.30,cx=.5,cy=.5):
    """lines of speed from the middle outwards"""
    R=np.random.default_rng(5).random((n,4))
    def f(im,t,u,T_,key):
        a_=val(v,t)
        if a_<=.01:return im
        L=np.zeros((H,W),np.uint8)
        for a,b,c,d in R:
            q=(b+t*(1.6+c))%1;r1=W*(r0+.55*q*q);r2=r1+W*(.05+.16*q);an=a*6.283;cv2.line(L,(int((cx*W+cos(an)*r1)*16),int((cy*H+sin(an)*r1)*16)),(int((cx*W+cos(an)*r2)*16),int((cy*H+sin(an)*r2)*16)),int(90+120*d),int(1+3*q+d),cv2.LINE_AA,4)
        return im+cv2.GaussianBlur(L,(0,0),1.2).astype(f32)[...,None]/255*f32(col)*.55*a_
    f.fx='STREAKS';return f
# ---------- the red balloon: it leads the eye from the child to Raj ----------
def BALLOON(X,Y,h,foot=None,swing=1.,hand=None,col=(46,42,206),lit=None):
    """X,Y the middle of the balloon, h its height, parts of the screen (numbers or f(t)). foot=(a,b): then X is a small move to the side, Y the height above that place of the floor, h: all in parts of the place height. hand(t)=(x,y): where the string is held"""
    def f(im,t,u,T_,key,view=None):
        if foot is not None:k=H/view.w*float(near(view,*foot));px,py=view.p(*foot);x=float(px)+val(X,t)*k*16/9;y=float(py)-val(Y,t)*k;hh=val(h,t)*k
        else:x,y,hh=val(X,t)*W,val(Y,t)*H,val(h,t)*H
        x+=hh*.10*sin(t*1.3+.6)*swing;r=.10*sin(t*1.3+2.)*swing;L=max(hh*2.3,1);kl=f32(LIT[lit or key][0])
        if y<-hh*3.2 or y>H+hh or x<-hh or x>W+hh:return im
        c,q=cos(r),sin(r);P=lambda a,b:(x+(a*c-b*q)*hh,y+(a*q+b*c)*hh);wd=max(1,int(round(hh*.012)))
        e=hand(t) if hand else None;b0=np.array(P(0,.60));n=26;k_=np.linspace(0,1,n);st_=[]
        for j in k_:
            if e is not None:tp=b0+(np.array([e[0]*W,e[1]*H])-b0)*j;tp=tp+np.array([hh*.05*sin(j*5+t*2)*sin(pi*j),hh*.10*sin(pi*j)*0])
            else:tp=b0+np.array([hh*.13*sin(j*5.2-t*2.4)*j-hh*.10*sin(t*1.3)*j,L*.62*j])
            st_.append(tp)
        cv2.polylines(im,[np.int32(np.array(st_)*16)],False,(210,214,222),wd,cv2.LINE_AA,4)
        m=int(hh*.75)+6;x0,x1,y0,y1=[int(v_) for v_ in(np.clip(x-m,0,W),np.clip(x+m,0,W),np.clip(y-m,0,H),np.clip(y+m,0,H))]
        if x1-x0<3 or y1-y0<3:return im
        gx,gy=U[y0:y1,x0:x1]+W/2-x,V[y0:y1,x0:x1]+H/2-y;a=(gx*c+gy*q)/hh;b=(-gx*q+gy*c)/hh;px_=1/hh;wx=.415*(1-.16*np.clip(b/.5,0,1)**1.6*1.25);d=np.hypot(a/wx,b/.5)-1;d=d*.43
        kn=np.maximum(np.abs(a)-(.02+.5*np.clip(b-.49,0,.075)),np.abs(b-.53)-.036);dd=np.minimum(d,kn);A=np.clip(.5-(dd-.012)/px_,0,1);inn=np.clip(.5-(dd+.010)/px_,0,1)
        C=f32(col)[None,None]*np.ones(a.shape+(1,),f32);sh_=np.clip(.5+(np.hypot((a+.10)/wx,(b+.10)/.5)-.98)/(px_*3),0,1)[...,None];C=C*(1-.36*sh_);li=np.clip(.5-(np.hypot((a+.16)/.40,(b+.16)/.46)-.62)/(px_*4),0,1)[...,None];C=C+(f32([110,112,246])-C)*li*.55
        hl=np.clip(.5-(np.hypot(((a+.19)*.86+(b+.24)*.5)/.055,(-(a+.19)*.5+(b+.24)*.86)/.105)-1)*.06/px_,0,1)[...,None];C=C+(f32([240,240,255])-C)*hl*.92;C=C*inn[...,None]+f32([26,18,44])*(1-inn[...,None]);o=im[y0:y1,x0:x1];im[y0:y1,x0:x1]=o*(1-A[...,None])+C*kl*A[...,None];return im
    f.view=True;f.fx='BALLOON';f.actor='gubbara';return f
# ---------- the wave of light on the floor ----------
def RING(surf,X0,Z0,R,v=1.,w=.10,col=(255,205,120),gold=(120,205,255)):
    """a ring of blue and golden light that runs over the floor away from X0,Z0. R(t): its size on the floor"""
    def f(im,t,u,T_,key,view=None):
        r=val(R,t);v_=val(v,t)
        if r<=0 or v_<=0:return im
        L=np.zeros((H//2,W//2),f32);G=np.zeros((H//2,W//2),f32);a=np.linspace(0,2*pi,220)
        for j,(dr,al) in enumerate(((0,1.),(-w*.5,.55),(-w*1.1,.30),(-w*1.9,.16),(-w*3,.08))):
            q=r+dr
            if q<=.02:continue
            X,Z=X0+cos(a)*q,Z0+sin(a)*q;ok=Z>.5;A,B,K=surf.p(X,np.maximum(Z,.5));px,py=view.p(A,B);P=np.stack([px,py],1)
            for i in range(len(a)-1):
                if ok[i] and ok[i+1] and -W<px[i]<2*W and -H<py[i]<2*H:
                    th=max(1,int(min(60,K[i]*W/view.w*w*.10)));cv2.line(L if j else G,tuple(np.int32(P[i]/2*16)),tuple(np.int32(P[i+1]/2*16)),al,th,cv2.LINE_AA,4)
        g=cv2.GaussianBlur(L+G*.8,(0,0),5)+cv2.GaussianBlur(L+G,(0,0),18)*1.3;im=im*(1+cv2.resize(g,(W,H))[...,None]*f32([.55,.40,.22])*v_);return im+cv2.resize(cv2.GaussianBlur(G,(0,0),1.3),(W,H))[...,None]*f32(gold)*.55*v_+cv2.resize(g,(W,H))[...,None]*f32(col)*.34*v_
    f.view=True;f.fx='RING';return f
# ---------- what the eye sees ----------
def MIRROR(k=0,v=.8,z0=1.,z1=1.12,cy=.5,cx=.5):
    """little snakes crawl over the dark of both eyes: what this person sees (use with EYES of the same numbers)"""
    r=np.random.default_rng(12).random((15,5))
    def f(im,t,u,T_,key):
        P,E=EYP[k];h,w=P[0].shape[:2];e=ease(u);z=W/w*(z0+(z1-z0)*e);dk=np.clip((92-im.max(2))/46,0,1);L=np.zeros((H,W),f32)
        for a,b,c,d in E:
            x,y=(a-w*cx)*z+W/2,(b-h*cy)*z+H/2;R_=d*z*1.02;M=np.zeros((H,W),np.uint8)
            for i,(p,q,s_,l,j) in enumerate(r):
                fy=(q+t*(.28+.25*s_))%1.25-.12;x0=(p-.5)*1.7;n=18;kk=np.linspace(0,1,n);yy=fy*2-1-kk*(.55+.35*l);per=.45+.55*np.clip((yy+1)/2,0,1);xx=(x0+.13*sin(kk*9+t*6+j*6))*per;pt=np.stack([x+xx*R_,y+yy*R_],1);wd=max(2,int(R_*.075*(.4+.6*float(np.clip((fy*2)/2,0,1)))))
                cv2.polylines(M,[np.int32(pt[:12]*16)],False,int(150+100*s_),wd,cv2.LINE_AA,4);cv2.polylines(M,[np.int32(pt[11:]*16)],False,int(120+80*s_),max(1,wd//2),cv2.LINE_AA,4)
            m=np.clip(1.06-np.hypot((U+W/2-x)/R_,(V+H/2-y)/R_),0,.12)/.12;L=np.maximum(L,M.astype(f32)/255*m)
        L=cv2.GaussianBlur(L,(0,0),1.1)*dk*val(v,t);return im+L[...,None]*f32([172,196,150])
    f.fx='MIRROR';return f
def IRIS(f1,f2,at,d,X,Y,r0):
    """the camera goes through the pupil: the next picture grows out of the black of the eye"""
    def f(t,u,T_):
        if t<at:return f1(t,u,T_)
        e=np.clip((t-at)/d,0,1);b=f2(t-at,u,T_)
        if e>=1:return b
        r=r0*np.exp(e**1.25*np.log(W*.75/r0));a=f1(t,u,T_);x,y=X(t),Y(t);m=np.clip((r-np.hypot(U+W/2-x-(W/2-x)*e,V+H/2-y-(H/2-y)*e))/(6+r*.10)+.5,0,1)[...,None];return a*(1-m)+b*m
    f.key=getattr(f2,'key','dark');f.bg=getattr(f2,'bg',None);f.actor='aankhen';f.items=();f.snd=();return f
# ---------- wind from the stone ----------
def hawa(name='raj_hath',v=1.):
    """hair, open shirt and trouser legs move in the wind that comes from the stone"""
    q=S[name][0];h,w=q.shape[:2];c=dict(raj_hath=.62).get(name,.5)*w
    def g(x,y,t):
        k=y/h;hair=np.clip((.085-k)/.085,0,1);hem=np.clip((k-.22)/.24,0,1)*np.clip((.56-k)/.05,0,1)*np.clip(np.abs(x-c)/(w*.16)-.35,0,1)*(x>c-w*.30);leg=np.clip((k-.70)/.25,0,1)*np.clip((.965-k)/.05,0,1)
        a=v*h*.010;return x+a*(1.6*hair*(sin(t*7.5+y*.02)+.5*sin(t*12+x*.02)-.5)+1.25*hem*(sin(t*8.5-y*.010)+.45*sin(t*14+y*.02)-.6)+.45*leg*sin(t*9+y*.012)),y+a*.5*hem*sin(t*8+x*.012)
    return g
def AURA(name='ph_kala',X=.5,Y=.98,h=1.2,at=0.,rise=.7,v=1.,flip=False):
    """a great serpent of blue and golden light rises behind him: the guardian that he will become"""
    def f(im,t,u,T_,key):
        b=t-at
        if b<=0:return im
        e=float(np.clip(b/rise,0,1));e=1-(1-e)**3;P=S[name];sh_,sw=P[0].shape[:2];hh=val(h,t)*H;z=hh/sh_;xs=(U+W/2-X*W-14*sin(t*1.3)*(H/2-V)/H*1.4)/z*(-1 if flip else 1)+sw/2;ys=(V+H/2-(Y+(1-e)*.55)*H)/z+sh_;c=tex(P,xs,ys,z).astype(f32);A=c[...,3]/255;lum=c[...,:3].mean(2)/255
        ed=np.clip(A-cv2.GaussianBlur(A,(0,0),9),0,1)*2.2+np.clip(cv2.GaussianBlur(A,(0,0),2)-cv2.erode(A,np.ones((5,5))),0,1)*.9;glow=cv2.resize(cv2.GaussianBlur(cv2.resize(A,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9),(W,H));n=wrap(MIST,U*.5,V*.5+t*90)
        k=e*val(v,t)*(1+.10*sin(t*6));L=(A*(.10+.55*lum)*(.65+.6*n)+glow*.16)[...,None]*f32([255,170,60])+(ed*.75+A*np.clip(lum-.45,0,1)*1.2)[...,None]*f32([130,215,255]);return im+L*k
    f.fx='AURA';f.actor=name;return f
def NAAM(st,X=.25,Y=.30,size=300,at=0.,col=(92,214,255)):
    """a name in gold: it slams in with light and sparks, a gleam runs over it"""
    base_=TEXT(st,X,Y,size,col,at=at,ew=max(8,size//22));R=np.random.default_rng(3).random((46,4))
    def f(im,t,u,T_,key):
        b=t-at
        if b<0:return im
        g=np.exp(-(((U+W/2-X*W)/(size*1.15))**2+((V+H/2-Y*H)/(size*.62))**2));im=im+(g*(.55*np.exp(-b*5)+.20))[...,None]*f32([120,190,255])
        z=np.zeros((H,W,3),f32);a=base_(z.copy(),t,u,T_,key);m=np.clip(a.max(2)/235,0,1);im=base_(im,t,u,T_,key);xx=(U+W/2-X*W+(V+H/2-Y*H)*.5)/size;p=(b*1.7)%2.6-.9;im=im+(np.exp(-((xx-p*1.4)/.10)**2)*m)[...,None]*f32([150,200,230])*.8
        P=np.zeros((H,W),f32)
        for q,w_,c,d in R:
            l=b/(.35+.5*c)
            if l<1:an=q*6.283;rd=size*(.5+1.5*w_)*(1-(1-l)**2.5);dot(P,X*W+cos(an)*rd*1.25,Y*H+sin(an)*rd*.75+size*.5*l*l,1.6+2.6*d,(1-l)*1.1)
        return im+P[...,None]*f32([150,215,255])
    f.fx='NAAM';f.snd=();return f
def RIM(X,Y,r,v=1.,col=(255,190,95)):
    """a soft lamp behind somebody"""
    def f(im,t,u,T_,key):_,_,R_=glowmap(val(X,t)*W,val(Y,t)*H,val(r,t)*W);return im+cv2.resize((np.exp(-R_**2)*val(v,t)).astype(f32),(W,H))[...,None]*f32(col)
    f.fx='RIM';return f
def CRUMBS(X,Y,n=26,at=0.,seed_=2,spread=.05,col=(168,178,184)):
    """plaster that falls from the wall"""
    R=np.random.default_rng(seed_).random((n,5))
    def f(im,t,u,T_,key):
        for a,b,c,d,e in R:
            q=t-at-b*.9
            if q<0:continue
            x=(X+(a-.5)*spread*2+(c-.5)*.10*q)*W;y=(Y+.9*q*q)*H;s_=2+7*d*d
            if y>H+20:continue
            an=e*6+q*9;p=np.array([(cos(an+k)*s_*(1 if k%2 else .7),sin(an+k)*s_) for k in(0,1.4,2.9,4.6)])+[x,y];cv2.fillPoly(im,[np.int32(p*16)],tuple(float(v)*(.6+.5*e) for v in col),cv2.LINE_AA,4)
        return im
    f.fx='CRUMBS';return f
def EYEDIVE(k=0,which=0,go_=.9,end=1.75,z0=1.,z1=1.08,v=.8):
    """fear in the eyes, the snakes are mirrored in them; then the camera falls into the black of one pupil"""
    e_=EYES(k,z0,z1,wide=lambda t:.80+.24*s(.12,.30,t));m_=MIRROR(k,v,z0,z1)
    def f(t,u,T_):
        im=e_(t,u,T_);im=m_(im,t,u,T_,'dark')
        if t<=go_:return im
        P,E=EYP[k];h,w=P[0].shape[:2];z=W/w*(z0+(z1-z0)*ease(u));a,b,c,d=E[which];x,y=(a-w*.5)*z+W/2,(b-h*.5)*z+H/2;q=float(np.clip((t-go_)/(end-go_),0,1));S_=np.exp(q**1.7*np.log(46.));g=min(1.,q*1.25);g=g*g*(3-2*g);cx,cy=x+(W/2-x)*g,y+(H/2-y)*g
        o=cv2.warpAffine(im.astype(f32),f32([[S_,0,cx-S_*x],[0,S_,cy-S_*y]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);o=zoomblur(o,.10*q) if .05<q<.98 else o;r=np.hypot(U+W/2-cx,V+H/2-cy);R_=d*z*.36*S_;return o*(1-s(.45,.9,q)*np.clip(1.15-r/R_,0,1).clip(0,.35)[...,None]/.35)
    f.key='dark';f.actor='aankhen';f.items=();f.snd=();return f
def BLACK(t,u,T_):return np.zeros((H,W,3),f32)
_KN={}
def PEECHE(n,item,glass=.20):
    """item stands on the balcony of the place n BEHIND the knee-high glass: rail, posts and the golden edge are in front of it, the glass lets it be seen"""
    if n not in _KN:_KN[n]=dict(np.load(Path(__file__).parent/'art'/f'kaanch_{n}.npz'))
    q=_KN[n];x,bar,lip,b=q['x'][::12],q['bar'][::12],q['lip'][::12],float(q['b']);band=lambda a,c:(np.r_[x,x[::-1]],np.r_[a,c[::-1]]);hard=[band(bar,bar+b),band(lip,lip+.12)]+[(p[:,0],p[:,1]) for p in q['posts']];gl=band(bar+b*.8,lip+.001)
    def f(im,t,u,T_,key,view=None):
        a=im.copy();im=item(im,t,u,T_,key,view) if getattr(item,'view',0) else item(im,t,u,T_,key);M=np.zeros((H,W),np.uint8)
        def P(xy,c):px,py=view.p(*xy);cv2.fillPoly(M,[np.int32(np.clip(np.stack([px,py],1),-9000,9000)*16)],c,cv2.LINE_AA,4)
        P(gl,int(255*glass))
        for h_ in hard:P(h_,255)
        m=(cv2.GaussianBlur(M,(0,0),.7).astype(f32)/255)[...,None];return im*(1-m)+a*m
    f.view=True;f.actor=getattr(item,'actor',None);f.fx=getattr(item,'fx','RAJ');f.snd=getattr(item,'snd',());return f
_LED={}
def LEDGE(y0=.80,sag=.055,ty=0.,rail=.15):
    """the front edge of the upper floor, seen from behind the boy: marble, a golden edge; below it is the hall. ty(t): it sinks a little when the camera rises"""
    def make():
        A=np.zeros((H*2,W*2,4),np.uint8);xs=np.linspace(-.1,1.1,140);ye=y0+sag*((xs-.5)/.5)**2;P=lambda dy:[(int(x*2*W),int((y+dy*(1-.25*abs(x-.5)))*2*H)) for x,y in zip(xs,ye)];F_=lambda dy,c:cv2.fillPoly(A,[np.int32(P(dy)+[(int(1.1*2*W),4*H),(int(-.1*2*W),4*H)])],c+(255,),cv2.LINE_AA)
        F_(0,(26,20,16));F_(.004,(96,150,186));F_(.020,(26,20,16));F_(.0235,(176,176,172));B=A[...,:3].astype(f32);yy,xx=np.mgrid[0:2*H,0:2*W].astype(f32);yy/=2*H;xx/=2*W;d=yy-(y0+sag*((xx-.5)/.5)**2);m=(d>.0245);B[m]=(f32([190,190,186])*(1.10-.55*np.clip(d,0,.3)/.3)[...,None])[m]
        for a in np.linspace(-2.2,2.2,23):cv2.line(B,(int((.5+a*.36)*2*W),int((y0+.0245+sag*min(1,(a*.36/.5)**2))*2*H)),(int((.5+a*1.25)*2*W),int(1.55*2*H)),(140,138,132),3,cv2.LINE_AA)
        for dy in(.045,.085,.150,.26):cv2.polylines(B,[np.int32(P(dy))],False,(140,138,132),3,cv2.LINE_AA)
        n=wrap(MIST,np.float32(xx*900),np.float32(yy*1500));B=B*(.90+.20*n)[...,None];e=A[...,3:].astype(f32)/255;B=np.where(m[...,None],B,A[...,:3]);B=np.dstack([B*e,A[...,3].astype(f32)])
        if rail:   # knee-high clear glass on the far edge
            G=np.zeros((2*H,2*W,4),f32);pt=lambda dy:[(int(x*2*W),int((y+dy)*2*H)) for x,y in zip(xs,ye)];bd=lambda a,b_,c,al:cv2.fillPoly(G,[np.int32(pt(a)+pt(b_)[::-1])],tuple(v*al for v in c)+(255.*al,),cv2.LINE_AA)
            bd(-rail,.004,(214,206,182),.13)
            for x_ in(-.02,.20,.42,.58,.80,1.02):
                y_=y0+sag*((x_-.5)/.5)**2;l=(x_-.5)*.05
                for w_,c in((.0052,(34,30,30)),(.0036,(120,140,150)),(.0012,(190,204,210))):cv2.fillPoly(G,[np.int32([((x_+l-w_)*2*W,(y_-rail)*2*H),((x_+l+w_)*2*W,(y_-rail)*2*H),((x_+w_)*2*W,(y_+.004)*2*H),((x_-w_)*2*W,(y_+.004)*2*H)])],c+(255.,),cv2.LINE_AA)
            bd(-rail-.012,-rail+.012,(34,30,30),1.);bd(-rail-.009,-rail+.009,(96,130,150),1.);bd(-rail-.008,-rail-.001,(150,190,208),1.);g=1-B[...,3:]/255;B=B+G*g
        return cv2.resize(B,(W,H),interpolation=cv2.INTER_AREA)
    def f(im,t,u,T_,key):
        k=(y0,sag,rail)
        if k not in _LED:_LED[k]=make()
        q=_LED[k];d=val(ty,t)*H
        if abs(d)>.01:q=cv2.warpAffine(q,f32([[1,0,0],[0,1,d]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        return im*(1-q[...,3:]/255)+q[...,:3]*f32(LIT[key][0])
    f.fx='LEDGE';return f
def SHINE_(X,Y,r,v=1.):
    def f(im,t,u,T_,key):return SHINE(X*W,Y*H,r,v,.8,1.)(im,t)
    f.fx='SHINE';return f
def RAJPEETH(Y,h=.60,X=.5):
    """Raj from behind on the edge of the upper floor: the light of the stone in his hand stands around his arm"""
    def f(im,t,u,T_,key):
        y=val(Y,t);im=SHINE((X+.055*h/.6)*W,(y-h*.62)*H,38,.8,1.,.6)(im,t);return O('raj_peeth',X,y,h,lit='mani',shadow=.45,breathe=4)(im,t,u,T_,key)
    f.actor='raj_peeth';f.fx='RAJ';return f
