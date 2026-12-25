"""haath jo photo pakdte hain (peeche ki ungliyan + aage ke angoothe) aur photo ke andar ki tasveer"""
from jod import *
from PIL import Image,ImageDraw,ImageFont
D='/home/user/kc/'
def light(q,k,side=-1,rim=(110,180,250),wd=26,rs=.7):
    A=q[...,3]/255;c=q[...,:3]*f32(k);w=cv2.warpAffine(A,f32([[1,0,-side*wd],[0,1,wd*.6]]),(q.shape[1],q.shape[0]),borderMode=cv2.BORDER_REPLICATE);e=(A*np.clip(1-cv2.GaussianBlur(w,(0,0),wd*.35),0,1))[...,None];return np.dstack([c+e*f32(rim)*.6*rs,q[...,3:]])
if __name__=='__main__':
    q=R('haath');T=260;q=np.vstack([np.zeros((T,*q.shape[1:]),f32),q]);sk=skin(q)
    body=poly(q.shape,[(735,T+150),(790,T+110),(1010,T+130),(1060,T+20),(1470,T+20),(1530,T+130),(1590,T+60),(1700,T+60),(1800,T+150),(1810,T+840),(1540,T+850),(1540,T+1060),(990,T+1060),(1000,T+850),(735,T+840)])&~(sk>0)
    strap=poly(q.shape,[(680,T+190),(790,T+190),(790,T+560),(680,T+560)],[(1760,T+190),(1850,T+190),(1850,T+560),(1760,T+560)])&~(sk>0);H=q*cv2.GaussianBlur((~(body|strap)).astype(f32),(0,0),1.2)[...,None];W('haathH',H)
    th=poly(q.shape,[(700,T+640),(760,T+400),(800,T+270),(930,T+270),(945,T+380),(860,T+560),(800,T+760),(760,T+800)],[(1850,T+640),(1790,T+400),(1740,T+270),(1600,T+270),(1590,T+380),(1690,T+560),(1740,T+760),(1780,T+800)]);W('haathT',lay(np.zeros_like(q),q,(sk>0)&th))
    # photo ke andar: platform, aryan, aur (alag) kaale chashme wala aadmi. 1500x1040
    w,h=1500,1040;bg=np.load(D+'bg.npz')['N1'];BH,BW=bg.shape[:2];x0,y0,cw=.15,.06,.66;ch=cw*BW*h/w/BH;c=cv2.resize(bg[int(y0*BH):int((y0+ch)*BH),int(x0*BW):int((x0+cw)*BW)],(w,h),interpolation=cv2.INTER_AREA).astype(f32);c=cv2.GaussianBlur(c,(0,0),2.2)*.95
    def put2(c,n,cx,top,hh,H0,cxs,k,**kw):
        q=light(R(n),k,**kw);z=hh/H0;q2=cv2.GaussianBlur(q,(0,0),max(.01,.45/z)) if z<.6 else q;L=cv2.warpAffine(q2,f32([[z,0,cx-cxs*z],[0,z,top]]),(w,h),flags=cv2.INTER_AREA);return c*(1-L[...,3:]/255)+L[...,:3],L
    c1,La=put2(c,'aageC',560,250,455,1100,1097,(.86,.74,.70))
    cA,Lm=put2(c,'aarav',985,45,430,765,722,(.42,.38,.40),rim=(120,190,250),side=1,rs=1.2);cA=cA*(1-La[...,3:]/255)+La[...,:3]
    m=Lm[...,3]/255*(1-La[...,3]/255)
    def grade(c):
        g=c.mean(2,keepdims=True);c=(c*.62+g*.38)*f32([.92,1.02,1.12]);yy,xx=np.mgrid[:h,:w];v=((xx/w-.5)**2*1.6+(yy/h-.5)**2*1.7);c=c*(1.12-1.1*v)[...,None];r=np.random.default_rng(3);return np.clip(c+cv2.GaussianBlur(r.normal(0,14,(h,w)).astype(f32),(0,0),1.1)[...,None]+6,0,255)
    shp=c1*(1-.86*cv2.GaussianBlur(m,(0,0),9)[...,None])
    np.savez(D+'photo.npz',bg=grade(c).astype(np.uint8),me=grade(c1).astype(np.uint8),shape=grade(shp).astype(np.uint8),two=grade(cA).astype(np.uint8),m=(m*255).astype(np.uint8))
    P=np.load(D+'photo.npz');cv2.imwrite('g7.jpg',np.vstack([np.hstack([P['me'],P['shape']]),np.hstack([P['two'],P['bg']])])[::2,::2],[1,88])
