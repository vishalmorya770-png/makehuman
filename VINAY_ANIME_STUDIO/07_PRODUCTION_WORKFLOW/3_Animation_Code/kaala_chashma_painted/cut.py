"""Cut the characters and the glasses out of their plain background (works on the 4x pictures)."""
import cv2,numpy as np,sys
def cut(im,tol,holes=1500,hv=9):
    h,w=im.shape[:2];bg=np.median(np.concatenate([im[:20].reshape(-1,3),im[:,:12].reshape(-1,3)]),0)
    d=np.abs(cv2.GaussianBlur(im,(0,0),1.2).astype(np.int16)-bg.astype(np.int16)).max(2)
    m=(d<tol).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(m,connectivity=4)
    B=np.zeros(n,bool);B[np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])]=True;B[0]=False
    cand=[]
    for i in range(1,n):
        if not B[i] and st[i,4]>holes:cand.append((i,*st[i],))
    return bg,B[lab],lab,cand
def rgba(im,out,bg):
    a=cv2.GaussianBlur((~out).astype(np.uint8)*255,(0,0),1.6).astype(np.float32)/255
    a=np.clip((a-.55)*2.2,0,1)  # pull the edge slightly inside the outline
    a=a[...,None];c=im.astype(np.float32)
    # take the grey out of the soft edge
    c=np.where(a>.02,(c-(1-a)*bg*.6)/np.maximum(1-(1-a)*.6,.2),0);return np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8)
if __name__=='__main__':
    for n,t in(('poses',11),('front',11),('glasses',14)):
        im=cv2.imread(f'/tmp/k/{n}.png');bg,out,lab,c=cut(im,t);print(n,im.shape,bg)
        v=im.copy();v[out]=(255,0,255)
        for q in c:
            v[lab==q[0]]=(0,200,0);x,y,w,h,a=q[1:];print(q);cv2.putText(v,str(q[0]),(int(x),int(y+h/2)),0,2.4,(0,0,255),6)
        s=1600/max(v.shape[:2]);cv2.imwrite(f'/tmp/k/v_{n}.png',cv2.resize(v,None,fx=s,fy=s,interpolation=cv2.INTER_AREA))
