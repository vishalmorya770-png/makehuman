"""fourth cleaning: inside these boxes nothing is white by nature, so every light grey or white pixel goes, and the thin threads left at the mouth of a gap"""
import cv2,numpy as np;from PIL import Image;from scipy import ndimage as nd
D='/home/user/sm/F/art/sprites/'
# name: (middle x, middle y, half width, half height) as parts of width, height
B=dict(raj_veer=[(.884,.563,.11,.045),(.075,.566,.075,.045)],raj_mudna=[(.921,.522,.078,.045)],raj_ghutna2=[(.20,.60,.13,.05)],raj_gira=[(.714,.964,.06,.05)],
 haath_khula=[(.5,.25,.5,.25)],d_babu=[(.945,.50,.054,.07)])
def load(n):
    a=np.array(Image.open(D+n+'.webp').convert('RGBA'));return a[...,:3].astype(np.float32),a[...,3].astype(np.float32)
def save(n,c,a):
    c=np.minimum(c,a[...,None]);c[a<1]=0;Image.fromarray(np.dstack([c,a]).clip(0,255).astype('u1'),'RGBA').save(D+n+'.webp',quality=95,method=4,exact=True)
for n,L in B.items():
    c,a=load(n);h,w=a.shape;bx=np.zeros((h,w),bool)
    for x,y,p,q in L:bx[max(0,int((y-q)*h)):int((y+q)*h),max(0,int((x-p)*w)):int((x+p)*w)]=1
    u=c*255/np.maximum(a,1)[...,None];sat=u.max(2)-u.min(2)
    k=bx&(a>0)&(u.min(2)>95)&(sat<42);k|=(cv2.dilate(k.astype('u1'),np.ones((5,5)))>0)&bx&(u.min(2)>62)&(sat<34)
    f=a.copy();f[k]=0
    # threads and crumbs: what is thinner than 5 pixels and light or half see-through
    o=cv2.morphologyEx((f>90).astype('u1'),cv2.MORPH_OPEN,np.ones((5,5)));keep=cv2.dilate(o,np.ones((5,5)))>0;hair=(u.max(2)<70)&(f>150)
    th=bx&~keep&~hair&(cv2.dilate(k.astype('u1'),np.ones((25,25)))>0);f[th]=0
    ne=cv2.dilate((k|th).astype('u1'),np.ones((5,5)))>0;f=np.where(ne,np.minimum(f,cv2.GaussianBlur(f,(0,0),1.)),f);save(n,c,f);print(n,int(k.sum()),int(th.sum()))
# loose crumbs beside the python-black snake, and the rod lines beside the two fists
c,a=load('sm_kala');o=cv2.dilate(cv2.morphologyEx((a>90).astype('u1'),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9))),np.ones((9,9)))>0;a[~o]=0;lb,k=nd.label(a>8);s=np.bincount(lb.ravel());s[0]=0;a[(lb!=s.argmax())]=0;save('sm_kala',c,a);print('sm_kala',k)
c,a=load('haath_pakad');h,w=a.shape;o=cv2.morphologyEx((a>90).astype('u1'),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(15,15)));keep=cv2.dilate(o,np.ones((7,7)))>0;z=np.zeros_like(keep);z[int(.08*h):int(.26*h)]=1;a[z&~keep]=0;save('haath_pakad',c,a)
