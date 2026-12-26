"""straight snakes of sheet SN1 -> strips (tail left, head right, middle line in the middle row)"""
import cv2,numpy as np,sys
sys.path.insert(0,'/home/user/sm/kit/kaala-chashma-film/engine')
import art
im=cv2.imread('/home/user/sm/big/SN1.png');bg,out,lab,hl=art._background(im,10);fg=(~out).astype(np.uint8);n,L,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((9,9))));big=sorted([i for i in range(1,n) if st[i,4]>.004*fg.size],key=lambda i:st[i,1]);print([tuple(int(v) for v in st[i]) for i in big])
for i,nm in zip(big,('kala','ajgar','sona','hara','krait')):
    x,y,w,h=[int(v) for v in st[i][:4]];p=30;q=im[y-p:y+h+p,x-p:x+w+p];m=(L[y-p:y+h+p,x-p:x+w+p]==i).astype(np.uint8);a=cv2.GaussianBlur(cv2.erode(m*255,cv2.getStructuringElement(2,(7,7))),(0,0),1.5);yy=np.arange(m.shape[0])[:,None];c=(m*yy).sum(0)/np.maximum(m.sum(0),1);ok=m.sum(0)>0;xs=np.arange(m.shape[1]);c=np.interp(xs,xs[ok],c[ok]);c=cv2.GaussianBlur(c.astype(np.float32)[None],(0,0),25)[0]
    R=np.dstack([(q.astype(np.uint16)*a[...,None]+127)//255,a]).astype(np.uint8);hh=(h//2+20)//8*8;X,Y=np.meshgrid(xs.astype(np.float32),np.arange(-hh,hh,dtype=np.float32));T=cv2.remap(R,X,Y+c[None].astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);T=T[:,:T.shape[1]//16*16];art.save_webp(f'/home/user/sm/F/art/saanp/{nm}.webp',T);print(nm,T.shape,'half width',round(float(m.sum(0).max()/2)))
