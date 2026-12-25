"""galat camere hatakar manzoor kiya hua camera lagana, aur haath/pair ko alag parat banana"""
import cv2,numpy as np
f32=np.float32
R=lambda n:cv2.imread(f'sp/{n}.png',-1).astype(f32)
def W(n,q):cv2.imwrite(f'sp/{n}.png',np.clip(q,0,255).astype(np.uint8));print(n,q.shape)
def put(dst,src,s,x,y,rot=0.,sx=1.,mul=(1,1,1)):
    """src ka (0,0) dst ke (x,y) par, s guna"""
    c,z=np.cos(rot),np.sin(rot);h,w=src.shape[:2];M=f32([[s*sx*c,-s*z,x],[s*sx*z,s*c,y]]);k=max(1.,1/s);q=cv2.GaussianBlur(src,(0,0),.42*k) if k>1.2 else src
    L=cv2.warpAffine(q,M,(dst.shape[1],dst.shape[0]),flags=cv2.INTER_LINEAR);L[...,:3]*=f32(mul);return dst*(1-L[...,3:]/255)+L
def poly(shape,*P):
    m=np.zeros(shape[:2],np.uint8)
    for p in P:cv2.fillPoly(m,[np.int32(p)],255)
    return m>0
def skin(q,grow=11):
    """twacha aur uski kaali outline"""
    b,g,r,a=[q[...,i] for i in range(4)];m=((r-b>48)&(r>g)&(g>b)&(r>95)&(a>100)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9)));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(31,31)));return cv2.dilate(m,cv2.getStructuringElement(2,(grow,grow)))
def lay(dst,src,m,s=1.2):
    m=(cv2.GaussianBlur(m.astype(f32),(0,0),s))[...,None];L=src*m;return dst*(1-L[...,3:]/255)+L
if __name__=='__main__':
    # 1. dono haath + camera ka pichhla hissa
    q=R('haath');T=260;q=np.vstack([np.zeros((T,*q.shape[1:]),f32),q]);sk=skin(q);H=q.copy()
    body=poly(q.shape,[(735,T+150),(790,T+110),(1010,T+130),(1060,T+20),(1470,T+20),(1530,T+130),(1590,T+60),(1700,T+60),(1800,T+150),(1810,T+840),(1540,T+850),(1540,T+1060),(990,T+1060),(1000,T+850),(735,T+840)])&~(sk>0)
    strap=poly(q.shape,[(680,T+190),(790,T+190),(790,T+560),(680,T+560)],[(1760,T+190),(1850,T+190),(1850,T+560),(1760,T+560)])&~(sk>0);H[body|strap]=0
    H[...,:]=H*cv2.GaussianBlur((~(body|strap)).astype(f32),(0,0),1.2)[...,None]
    th=poly(q.shape,[(700,T+640),(760,T+400),(800,T+270),(930,T+270),(945,T+380),(860,T+560),(800,T+760),(760,T+800)],[(1850,T+640),(1790,T+400),(1740,T+270),(1600,T+270),(1590,T+380),(1690,T+560),(1740,T+760),(1780,T+800)],[(540,T-10),(945,T-10),(945,T+140),(800,T+160),(700,T+200),(560,T+200)],[(1585,T-10),(1990,T-10),(1990,T+200),(1850,T+200),(1740,T+160),(1585,T+140)])
    m=(sk>0)&th;cb=R('camB');s=.90;X,Y=1270-625*s,T-150;o=np.zeros_like(q);o=lay(o,H,np.ones(q.shape[:2]));sd=np.zeros_like(q);o=put(o,cb,s,X,Y)
    sh=cv2.GaussianBlur(m.astype(f32),(0,0),22)[...,None]*.38;ca=np.clip(o[...,3:]/255,0,1);o[...,:3]*=1-sh*ca*np.array([1,1,.95]);o=lay(o,q,m);W('haathC',o);print('slot y',Y+985*s,'x',X+330*s,X+940*s)
    # 2. saamne se, seene par camera pakde
    q=R('aage');sk=skin(q);cb=R('camF');s=.60;X,Y=611,1512;lx,ly,lr=X+792*s,Y+643*s,296*s;hd=poly(q.shape,[(560,1590),(1030,1590),(1030,2180),(560,2180)],[(1200,1740),(1480,1740),(1600,2400),(900,2400),(900,1900),(1200,1960)])
    yy,xx=np.mgrid[:q.shape[0],:q.shape[1]];m=(sk>0)&hd&((xx-lx)**2+(yy-ly)**2>lr**2);c=put(np.zeros_like(q),cb,s,X,Y);ca=c[...,3:]/255
    sh=cv2.GaussianBlur(m.astype(f32),(0,0),16)[...,None]*.35;c[...,:3]*=1-sh;o=q*(1-ca)+c;o=lay(o,q,m)
    # lens ki parchhai haath par
    d=np.sqrt((xx-lx)**2+(yy-ly-14)**2);g=(np.clip(1-(d-lr)/42,0,1)*.38*m)[...,None].astype(f32);o[...,:3]*=1-g;W('aageC',o)
    # 3. peeche se: camera wala haath alag parat
    q=R('pichhe');sk=skin(q);A=poly(q.shape,[(1062,462),(1190,462),(1230,430),(1714,430),(1714,1430),(1560,1500),(1392,1352),(1362,1255),(1290,1060),(1255,1010),(1180,1000),(1000,1010),(985,900),(1022,765),(1062,765)])|poly(q.shape,[(1085,990),(1275,990),(1275,1062),(1172,1054),(1112,1022)])
    arm=lay(np.zeros_like(q),q,A);rem=poly(q.shape,[(1008,640),(1080,640),(1080,800),(1008,800)])&~(skin(q,7)>0);bd=lay(np.zeros_like(q),q,~(A|rem));slr=poly(q.shape,[(1050,450),(1345,455),(1350,800),(1050,800)])&(arm[...,3]>0);fg=(sk>0)&poly(q.shape,[(1228,430),(1560,430),(1560,1000),(1300,1000),(1228,800)]);lf=(sk>0)&poly(q.shape,[(1000,775),(1262,775),(1262,1010),(1000,1010)]);a2=arm.copy();a2[slr&~fg]=0
    cb=R('camB');s=.285;a2=put(a2,cb,s,1062,470,rot=.05);a2=lay(a2,q,fg|(lf&poly(q.shape,[(1000,790),(1262,800),(1262,1010),(1000,1010)])));W('armC',a2);W('bodyB',bd);W('pichheC',lay(bd,a2,np.ones(q.shape[:2])))
    # 4. peeche kadam: chhota camera
    q=R('kadam');sk=skin(q,7);cb=R('camF');s=.25;m=(sk>0)&poly(q.shape,[(560,680),(835,700),(835,960),(560,960)],[(820,915),(1000,905),(1030,1100),(800,1100)]);o=put(q,cb,s,680,686,sx=.95);o=lay(o,q,m);W('kadamC',o)
