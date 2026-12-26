"""cleans the second half of the cut-outs: paper in closed gaps of hair, cloaks and coils; the chain gets its real shape; the hole in the turquoise mother is closed"""
import cv2,numpy as np,glob;from PIL import Image;from scipy import ndimage as nd
D='/home/user/sm/F/art/sprites/'
# boxes in which white is teeth, eyes, tears (parts of width, height)
KEEP=dict(br_khada=[(.40,.03,.62,.20),(.18,.20,.40,.36),(.62,.20,.84,.36),(0,.44,.30,.62),(.72,.44,1,.62),(.12,.90,.90,1)],br_daud=[(.04,.42,.30,.58),(.38,.24,.66,.44),(0,.70,.20,.88),(.30,.72,.55,.9),(.50,.86,1,1)],br_face=[(.30,.52,.70,.80),(.24,.30,.76,.62)],
 kv_khada=[(.42,.06,.60,.14),(.10,.16,.36,.30),(.62,.16,.92,.30),(.1,.92,.9,1)],kv_hamla=[(.30,.06,.40,.13),(.42,.10,.62,.24),(0,.16,.18,.32),(.24,.36,.42,.46),(.08,.92,.36,1),(.76,.90,1,1)],kv_face=[(.25,.36,.72,.50)],
 vk_face=[(.33,.28,.65,.36),(.42,.42,.58,.50)],vk_ghutna=[(.08,.10,.24,.30),(.20,.18,.48,.42),(.30,.66,.45,.80),(.08,.86,.36,1)],vk_gira=[(.70,.04,.92,.18),(.84,.22,1,.42),(.70,.50,.92,.70),(.32,.10,.50,.22),(0,.54,.2,.70),(.20,.86,.45,1)],vb_ro=[(.60,.26,.90,.44)],vb_face=[(.22,.48,.78,.80)],pita=[(.52,.06,.72,.24)],
 maa=[(.02,.02,.60,.22)],maa_mani=[(.2,.3,.45,.6)],nr_gira=[(.80,.60,.95,.9)],nr_hamla=[(.62,.02,1,.28)],nr_jhuk=[(.1,.05,.45,.4)],nr_side=[(0,0,1,.45)],nr_face=[(.1,0,.9,.5)],nf_sona=[(0,.1,.5,.25)])
def load(n):a=np.array(Image.open(D+n+'.webp').convert('RGBA'));return a[...,:3].astype(np.float32),a[...,3].astype(np.float32)
def save(n,c,a):
    c=np.minimum(c,a[...,None]);c[a<1]=0;Image.fromarray(np.dstack([c,a]).clip(0,255).astype('u1'),'RGBA').save(D+n+'.webp',quality=95,method=4,exact=True)
for n,L in KEEP.items():
    c,a=load(n);h,w=a.shape;u=c*255/np.maximum(a,1)[...,None];sat=u.max(2)-u.min(2);li=(u.min(2)>172)&(sat<16)&(a>90)
    ok=np.zeros((h,w),bool)
    for x0,y0,x1,y1 in L:ok[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]=1
    lb,k=nd.label(li);ar=np.bincount(lb.ravel());ar[0]=0;kill=np.isin(lb,np.nonzero(ar>14)[0])&~ok
    for _ in range(2):near=cv2.dilate(kill.astype('u1'),np.ones((5,5)))>0;kill|=near&(u.min(2)>84)&(sat<34)&~ok
    f=a.copy();f[kill]=0;ne=cv2.dilate(kill.astype('u1'),np.ones((5,5)))>0;f=np.where(ne,np.minimum(f,cv2.GaussianBlur(f,(0,0),1.)),f);e=ne&(f>0)&(u.min(2)>60)&(sat<40);c[e]=np.minimum(c[e],34);save(n,c,f);print(n,int(kill.sum()),end='; ')
# chain: dark links only
im=cv2.imread('/home/user/sm/big/OB3.png').astype(np.float32);q=im[2195:2572,105:5385];lum=q.mean(2);m=np.clip((150-lum)/36,0,1);m=cv2.GaussianBlur(m,(0,0),.8);bg=np.array([216,216,214.]);col=np.clip((q-bg*(1-m[...,None]))/np.maximum(m[...,None],.15),0,255);a=m*255
lb,k=nd.label(a>60);s=np.bincount(lb.ravel());s[0]=0;a[~np.isin(lb,np.nonzero(s>4000)[0])&(a>0)]*=(cv2.dilate(np.isin(lb,np.nonzero(s>4000)[0]).astype('u1'),np.ones((5,5)))>0)[~np.isin(lb,np.nonzero(s>4000)[0])&(a>0)];save('zanjeer',col[...,::-1]*m[...,None],a)
# turquoise mother
g=cv2.imread('/home/user/sm/big/NF1.png');c,a=load('nf_parivar');h,w=a.shape
t=cv2.matchTemplate(cv2.resize(g,None,fx=.25,fy=.25),cv2.resize(np.dstack([c[...,2],c[...,1],c[...,0]]).astype('u1')[300:900,250:700],None,fx=.25,fy=.25),cv2.TM_CCOEFF_NORMED);_,v,_,(x,y)=cv2.minMaxLoc(t);X,Y=x*4-250,y*4-300;best=None
for dx in range(-6,7):
    for dy in range(-6,7):
        s=g[Y+dy+300:Y+dy+900:3,X+dx+250:X+dx+700:3,::-1].astype(float);e=np.abs(s-c[300:900:3,250:700:3])[a[300:900:3,250:700:3]>250].mean()
        if best is None or e<best[0]:best=(e,dx,dy)
X+=best[1];Y+=best[2];print('\nmatch',v,best);hole=nd.binary_fill_holes(a>200)&(a<=250);lb,k=nd.label(cv2.dilate(hole.astype('u1'),np.ones((7,7))));s=np.bincount(lb.ravel());s[0]=0;M=np.isin(lb,np.nonzero(s>400)[0])&nd.binary_erosion(nd.binary_fill_holes(a>200),iterations=9);src=g[Y:Y+h,X:X+w,::-1].astype(np.float32);c[M]=src[M];a[M]=255;save('nf_parivar',c,a);print(int(M.sum()))
