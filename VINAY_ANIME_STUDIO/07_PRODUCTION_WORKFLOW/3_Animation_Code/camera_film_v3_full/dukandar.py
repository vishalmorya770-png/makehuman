"""Dukandar ko Kaala Chashma wale jaisa: gehuan rang aur topi par bel-boota. sp_purana -> sp"""
import cv2,numpy as np
def sm(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def rang(n):
    s=cv2.imread(f'sp_purana/{n}.png',-1);A=s[...,3].astype(np.float32)/255;P=s[...,:3].astype(np.float32);q=np.clip(P/np.maximum(A[...,None],1/255),0,255);H,W=A.shape
    lab=cv2.cvtColor((q/255).astype(np.float32),cv2.COLOR_BGR2LAB);hsv=cv2.cvtColor((q/255).astype(np.float32),cv2.COLOR_BGR2HSV);h=hsv[...,0].copy();h[h>180]-=360;S=hsv[...,1]*255
    a,b=lab[...,1],lab[...,2];ang=np.degrees(np.arctan2(b,a))
    k=sm(6,11,a)*sm(12,18,b)*sm(38,46,ang)*sm(58,80,S)*(np.arange(H)[:,None]<H*.60)
    k=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.6)
    # rekhaon (gehri lines) ke kinare bhi halke se
    o=lab.copy();L=lab[...,0];o[...,0]=L+k*(L*.80-L)*sm(8,45,L);o[...,1]=a+k*2.5;o[...,2]=b+k*2.5
    q2=cv2.cvtColor(o,cv2.COLOR_LAB2BGR)*255
    # topi
    c=((h<8)&(h>-25)&(S>95)&(A>.9)&(a>18)).astype(np.uint8);c[int(H*.30):]=0;c=cv2.morphologyEx(c,cv2.MORPH_OPEN,np.ones((9,9)));_,lb,st,_=cv2.connectedComponentsWithStats(c);i=1+np.argmax(st[1:,4]);c=cv2.morphologyEx((lb==i).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((41,41)))
    x,y,w,hh=cv2.boundingRect(c);xs=np.arange(x+int(w*.12),x+int(w*.88));bot=np.array([y+hh-1-np.argmax(c[y:y+hh,X][::-1]) for X in xs]);top=np.array([y+np.argmax(c[y:y+hh,X]) for X in xs])
    fb=np.polyfit(xs-x-w/2,bot,2);ft=np.polyfit(xs-x-w/2,top,2)
    # topi ke dono kinare: neeche chaudi, upar patli
    def kin(Y):r=np.where(c[Y]>0)[0];return (r.min(),r.max()) if len(r) else None
    Y1,Y2=y+int(hh*.42),y+int(hh*.66);(l1,r1),(l2,r2)=kin(Y1),kin(Y2);dl,dr=(l2-l1)/(Y2-Y1),(r2-r1)/(Y2-Y1)
    cx=x+w/2;yB=lambda X:np.polyval(fb,X-cx);yT=lambda X:np.polyval(ft,X-cx)
    yl=lambda X0,m,Y0,Y:X0+m*(Y-Y0)
    def P_(u,v):
        # u: -1..1 topi ke gird kon, v: 0 neeche .. 1 upar
        t=(np.sin(np.clip(u,-1,1)*np.pi/2)*(1+.12*(np.abs(u)>.999))+1)/2;xb=(l2+dl*(y+hh-Y2))*(1-t)+(r2+dr*(y+hh-Y2))*t;xt=(l1+dl*(y+hh*.22-Y1))*(1-t)+(r1+dr*(y+hh*.22-Y1))*t
        X=xb*(1-v)+xt*v;hB=yB(xb);hT=yT(xt)+0.;return X,hB*(1-v)+hT*v
    SS=4;x0,y0=x-20,y-20;M=np.zeros(((hh+40)*2,(w+40)*2),np.uint8);u=np.linspace(-1,1,400);wl=max(2,int(round(w*.0085*2)))
    def ln(U,V,t=wl):X,Y=P_(np.asarray(U),np.asarray(V));cv2.polylines(M,[np.round(np.stack([(X-x0)*2,(Y-y0)*2],1)*8).astype(np.int32)],False,255,t,cv2.LINE_AA,3)
    ln(u,u*0+.075);ln(u,u*0+.235);ln(u,u*0+.80)
    n_=22;U=np.linspace(-.86,.86,n_*2+1);ln(U,[.095 if j%2 else .215 for j in range(len(U))],max(2,int(wl*.8)))
    n_=13;U=np.linspace(-.86,.86,n_*2+1);ln(U,[.62 if j%2 else .78 for j in range(len(U))],max(2,int(wl*.9)))
    for j in range(1,len(U),2):
        X,Y=P_(U[j],.735);cv2.circle(M,(int((X-x0)*2),int((Y-y0)*2)),max(2,int(w*.0075*2)),255,-1,cv2.LINE_AA)
    M=cv2.resize(M,((w+40),(hh+40)),interpolation=cv2.INTER_AREA).astype(np.float32)/255;m=np.zeros((H,W),np.float32);yy,xx=max(0,y0),max(0,x0);sub=M[yy-y0:yy-y0+min(H-yy,hh+40-(yy-y0)),xx-x0:xx-x0+min(W-xx,w+40-(xx-x0))];m[yy:yy+sub.shape[0],xx:xx+sub.shape[1]]=sub
    m*=cv2.GaussianBlur(cv2.erode(c,np.ones((7,7))).astype(np.float32),(0,0),1.5)*.72
    q2=q2+(np.minimum(q2*1.30+np.float32([26,28,30]),255)-q2)*m[...,None]
    out=np.dstack([np.clip(q2,0,255)*A[...,None],s[...,3:].astype(np.float32)]);out=np.clip(out+.5,0,255).astype(np.uint8);cv2.imwrite(f'sp/{n}.png',out);return out
if __name__=='__main__':
    L=[]
    for n in('boodha','boodhaC','boodhaD','boodhaS'):
        o=rang(n);a=o[...,3:]/255.;v=(o[...,:3]+200*(1-a)).astype(np.uint8)[:1500];L.append(cv2.resize(v,(int(v.shape[1]*1000/v.shape[0]),1000),interpolation=cv2.INTER_AREA))
    cv2.imwrite('/tmp/b2.jpg',np.hstack(L))
