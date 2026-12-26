"""Clean edges for the camera shorts: paper-white between cut-out and outline goes away, and no colour is left where the picture is transparent (saved without loss: no blocks round the hair)."""
import cv2,numpy as np,sys,os;from PIL import Image;from multiprocessing import Pool
K_='kit/kaala-chashma-film/assets/sprites/';D='camsp/'
SAFE='armC pahunch haathC haathH haathT camF cam3 cam3g chhaya chhayaP'.split()          # only the invisible rest, no white search
def rd(n):
    p=K_+n+'.webp';p=p if os.path.exists(p) else f'camera_art/{n}.png';a=Image.open(p).convert('RGBA');a=np.array(a).astype(np.float32)
    return a
def do(n,deep=70,lo=100):
    a=rd(n);c,al=a[...,:3],a[...,3].copy();c=np.minimum(c,al[...,None]);u=np.clip(c*255/np.maximum(al,1)[...,None],0,255);mn=u.min(2);sat=u.max(2)-mn;f=al.copy();u2=u.copy();gone=np.zeros(al.shape,bool);K=np.ones((3,3),np.uint8)
    if n not in SAFE:
        light=((mn>lo)&(sat<44))|(al<40);r=(al<40).astype(np.uint8);r[0,:]=r[:,0]=r[:,-1]=1;L=light.astype(np.uint8);lim=int(a.shape[0]*{'aaravF':.90,'bodyB':.40}.get(n,1.))-150;L[lim:]=0;r[lim:]=0;light[lim:]=False
        for _ in range(deep):r=cv2.dilate(r,K)&(L|r)
        gone=(r>0)&(al>=40)&light
        # small closed white holes near the border of the hair, all round dark line
        hh=int(a.shape[0]*(.5 if a.shape[0]<2200 else .35));w=((mn>165)&(sat<34)&(al>200)).astype(np.uint8);w[hh:]=0;q,C,S,_=cv2.connectedComponentsWithStats(w,connectivity=4);near=cv2.dilate((al<40).astype(np.uint8),np.ones((41,41),np.uint8))>0
        for j in range(1,q):
            if 30<S[j,4]<2600:
                x,y,ww,h=S[j,:4];m=C[y:y+h,x:x+ww]==j
                if near[y:y+h,x:x+ww][m].mean()>.6:
                    ring=cv2.dilate(m.astype(np.uint8),np.ones((15,15),np.uint8))
                    y0,y1,x0,x1=max(0,y-9),y+h+9,max(0,x-9),x+ww+9;M=(C[y0:y1,x0:x1]==j).astype(np.uint8);R=(cv2.dilate(M,np.ones((17,17),np.uint8))>0)&(M==0)&(al[y0:y1,x0:x1]>200)
                    if R.any() and np.median(mn[y0:y1,x0:x1][R])<90:gone[y0:y1,x0:x1]|=(cv2.dilate(M,K)>0)&(mn[y0:y1,x0:x1]>90)
        if n in('shock','shock2','dar','dar2','ar_calm'):          # the paper between the hair and the hood, left and right of the neck
            y0,y1=int(a.shape[0]*.52),int(a.shape[0]*.70);w=((mn>222)&(sat<16)&(al>200)).astype(np.uint8);w[:y0]=0;w[y1:]=0;q,C,S,_=cv2.connectedComponentsWithStats(w,connectivity=4)
            for j in range(1,q):
                x,y,ww,h=S[j,:4]
                if 150<S[j,4]<9000 and (x+ww<a.shape[1]*.40 or x>a.shape[1]*.60):
                    print(n,S[j],flush=True);m=cv2.dilate((C==j).astype(np.uint8),K,iterations=6)>0;gone|=m&(mn>110)&(sat<48)
        f[gone]=0;ne=cv2.dilate(gone.astype(np.uint8),np.ones((7,7),np.uint8))>0;e=ne&~gone&(al>0)&(sat<56);k=np.clip((lo+4-mn)/(lo-34.),0,1);f[e]=np.minimum(f[e],al[e]*k[e]);u2[e]=u[e]*np.clip(k[e],.15,1)[:,None]
        ne=cv2.dilate(gone.astype(np.uint8),np.ones((5,5),np.uint8))>0;f=np.where(ne,np.minimum(f,cv2.GaussianBlur(f,(0,0),1.1)),f)
    if n=='aaravF':          # his white shoes had holes: closed and white again
        y0=int(a.shape[0]*.90);A_=(al[y0:]>60).astype(np.uint8);A_=np.pad(A_,40);M=cv2.morphologyEx(A_,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(61,61)));q,C,S,_=cv2.connectedComponentsWithStats(1-M,connectivity=4)
        for j in range(1,q):
            if j!=C[0,0]:M[C==j]=1
        M=M[40:-40,40:-40];new=np.clip(cv2.GaussianBlur(M.astype(np.float32)*255,(0,0),1.2),0,255);old=al[y0:]/255;W_=np.float32([214,212,210]);u2[y0:]=c[y0:]*1.+W_*(1-old)[...,None];f[y0:]=np.maximum(new,al[y0:])
    f[f<6]=0;o=u2*(f/255)[...,None];o[f<1]=0;Image.fromarray(np.dstack([o,f]).clip(0,255).astype(np.uint8),'RGBA').save(D+n+'.webp',lossless=True,quality=30,method=2,exact=True)
    def on(c,al):q=c+np.float32([150,60,255])*(1-al/255)[...,None];h=900;return cv2.resize(q,(int(q.shape[1]*h/q.shape[0]),h),interpolation=cv2.INTER_AREA)
    m=on(o,f).copy();g=cv2.resize(gone.astype(np.float32),(m.shape[1],900),interpolation=cv2.INTER_AREA)[...,None];cv2.imwrite(f'saf/{n}.jpg',np.hstack([on(c,al),m*(1-np.minimum(g*3,1))+np.float32([0,255,0])*np.minimum(g*3,1)])[...,::-1],[1,88]);return n,int(gone.sum())
N='shock shock2 dar dar2 aarav aaravF aageC photoP mud peeth bodyB armC click chal ar_calm haathC haathH haathT camF cam3 cam3g chhaya chhayaP pahunch'.split()
if __name__=='__main__':
    with Pool(4) as p:print(p.map(do,sys.argv[1:] or N,chunksize=1))
