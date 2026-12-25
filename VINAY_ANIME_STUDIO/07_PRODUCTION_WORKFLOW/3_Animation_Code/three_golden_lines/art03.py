"""Prepares scene 3 pictures from approved art: back and side views, four trapped faces, and the shocked eyes.
Inputs are 4x enlargements made with character01-tavish/scripts/upscale.py. Writes art03.npz."""
import cv2,numpy as np,os
S=os.path.dirname(os.path.abspath(__file__))+'/';X=S+'x_'
def cut(im):
    """remove the flat grey background, joined to the picture edge or enclosed by an arm"""
    bg=np.median(im[:40,:40].reshape(-1,3),0);d=np.abs(im.astype(np.float32)-bg).max(2);free=(d<20).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(free);out=np.zeros(free.shape,np.uint8);edge=set(l[0])|set(l[:,0])|set(l[:,-1])
    for i in range(1,n):
        if i in edge or st[i,4]>2500 and np.abs(im[l==i].mean(0)-bg).max()<7:out[l==i]=1
    near=cv2.dilate(out,np.ones((7,7),np.uint8));lum=im.mean(2)
    a=np.where(out>0,0,np.where(near>0,np.clip((bg.mean()-6-lum)/(bg.mean()-60),0,1),1)).astype(np.float32);a=cv2.GaussianBlur(a,(0,0),1.)
    mm=np.clip(a,.2,1)[...,None];c=np.where((near>0)[...,None],np.clip((im-bg*(1-mm))/mm,0,255),im);return np.dstack([c*a[...,None],a*255]).astype(np.uint8)
if __name__=='__main__':
    o={}
    b=cut(cv2.imread(X+'back.png'));o['back']=cv2.resize(b,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    a=cut(cv2.imread(X+'side.png'));k=1500/1225/2;o['side']=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    for n in('shock','angry','worried'):
        e=cut(cv2.imread(X+n+'.png'));o[n]=cv2.resize(e,(832,832),interpolation=cv2.INTER_AREA)
    # shocked eyes and brows, placed on the master face the same way as the mouths
    P='/mnt/project-files/character01-tavish/animation_test01/source/';T=np.load(P+'facetex.npy',mmap_mode='r');base=np.array(T[0]);h,w=base.shape[:2]
    z=np.load(P+'clean_layers.npz');fh=z['front_hair'][280:880,1480:2010,3];fc=z['face'][280:880,1480:2010,3]
    g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(0,0),2).astype(np.float32);k=1.38;q=1/k
    A=np.float32([[q,0,((100-59)/k+400-240)*4+672-1480],[0,q,((130-19)/k+5)*4-280]]);m=np.zeros((h,w),np.uint8);m[330:540,170:360]=255
    _,A=cv2.findTransformECC(g(cv2.imread(P+'neutral.4x.png')),g(base),A,cv2.MOTION_AFFINE,(3,300,1e-7),m,5)
    big=cv2.imread(X+'shock.png');A2=A@np.float32([[1,0,-400],[0,1,-520],[0,0,1]])
    m[:]=0;m[260:420,190:300]=255
    v=cv2.warpAffine(big,A2.astype(np.float32),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    ss=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1));Yy,Xx=np.mgrid[0:h,0:w]
    own=((fc>128)&(fh<20)).astype(np.uint8);own[:60]=0;core=cv2.GaussianBlur(cv2.erode(own,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))).astype(np.float32),(0,0),1.5)
    M=(core*np.maximum(ss(70,90,Yy)*(1-ss(296,312,Yy))*ss(60,72,Xx)*(1-ss(444,456,Xx)),ss(415,430,Yy)*(1-ss(515,530,Yy))*ss(165,185,Xx)*(1-ss(350,370,Xx))))[...,None]
    r=np.s_[350:420,110:200];v=v.astype(np.float32);v+=base[r].mean((0,1))-v[r].mean((0,1))
    o['shockface']=np.clip(base*(1-M)+v*M,0,255).astype(np.uint8)
    np.savez_compressed(S+'art03.npz',**o)
    print({k:v.shape for k,v in o.items()})
