"""more sprites made from the cut ones: worried Aarav in the black blazer, his back in the blazer, and Aarav under a hospital sheet"""
import cv2,numpy as np
D='/tmp/k/sp/'
def black(src,dst,y0,bl):
    q=cv2.imread(D+src,-1).astype(np.float32);a=q[...,3:]/255;c=np.where(a>0,q[...,:3]/np.maximum(a,1e-3),0);b,g,r=c[...,0],c[...,1],c[...,2];h=cv2.cvtColor(np.clip(c,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32)
    yy=np.arange(q.shape[0])[:,None]
    # jacket: red-brown, skin is yellower
    cb=cv2.bilateralFilter(np.clip(c,0,255).astype(np.uint8),7,40,5).astype(np.float32);b_,g_,r_=cb[...,0],cb[...,1],cb[...,2];k=(r_-2*g_+b_)/np.maximum(r_,1);xx=np.arange(q.shape[1])[None]
    m=((k>.195)&(r_>45)&(r_>1.25*g_)&(yy>y0)&~((abs(xx-750)<145)&(yy<840)&(src=='glhands.png'))&(yy<2400)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)))
    n,l,st,_=cv2.connectedComponentsWithStats(m);big=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>700:big[l==i]=1
    near=cv2.dilate(big,np.ones((45,45)));big=big|(near&(k>.165)&(r_>1.38*g_)&(r_>45)&(yy>y0)&~((abs(xx-750)<145)&(yy<840)&(src=='glhands.png'))).astype(np.uint8);m=cv2.morphologyEx(big,cv2.MORPH_CLOSE,np.ones((13,13)));m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6)[...,None];lu=(r*.45+g*.4+b*.15)[...,None]
    n_=np.clip((lu-95)/80,0,1.2)*np.float32([26,22,24])*bl+np.float32([26,24,28]);c=c*(1-m)+n_*m;q[...,:3]=np.clip(c,0,255)*a;cv2.imwrite(D+dst,np.clip(q,0,255).astype(np.uint8))
black('glhands.png','richfear.png',690,1.35);black('walkback.png','walkrich.png',385,1.35)
# hospital sheet over the legs: follows the outline of the body
q=cv2.imread(D+'lying.png',-1);H,W=q.shape[:2];P=np.zeros((H+160,W+200,4),np.float32);P[40:40+H,40:40+W]=q;H,W=P.shape[:2];a=P[...,3]>128;x0=1000
cols=np.arange(W);top=np.array([np.argmax(a[:,x]) if a[:,x].any() else np.nan for x in cols]);g=~np.isnan(top);top=np.interp(cols,cols[g],top[g]);bot=np.array([H-1-np.argmax(a[::-1,x]) if a[:,x].any() else np.nan for x in cols]);bot=np.interp(cols,cols[g],bot[g])
e=np.clip((cols-(W-215))/200,0,1);top=cv2.GaussianBlur(top[None].astype(np.float32),(0,0),45)[0]-26;bot=np.full(W,np.float32(np.max(bot[g])+30));top=top*(1-e**2)+bot*e**2
yy=np.arange(H)[:,None].astype(np.float32);xx=cols[None].astype(np.float32);edge=x0-.32*(yy-300)+18*np.sin(yy*.02)
m=np.clip(yy-top+.5,0,1)*np.clip(bot-yy+.5,0,1)*np.clip(xx-edge+.5,0,1);m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)
d=(yy-top)/np.maximum(bot-top,1);f=np.sin(xx*.012+yy*.018)*.5+np.sin(xx*.027-yy*.011+1)*.35+np.sin(xx*.007+yy*.03)*.3;lit=np.clip(1.02-.30*d+.075*f,0,1.08);lit[(np.abs(yy-top)<4)&(m>.2)]=.45;lit=np.where(np.abs(xx-edge)<4,.5,lit);lit=np.where((np.abs(xx-edge-46)<2),.80*np.minimum(lit,1),lit);lit=cv2.GaussianBlur(lit.astype(np.float32),(0,0),1.)
c=np.float32([236,228,222])*lit[...,None];P[...,:3]=P[...,:3]*(1-m[...,None])+c*m[...,None];P[...,3]=P[...,3]*(1-m)+255*m
cv2.imwrite(D+'bedman.png',np.clip(P,0,255).astype(np.uint8));print(P.shape)
def show(n):
    q=cv2.imread(D+n,-1).astype(np.float32);return cv2.resize(q[...,:3]+150*(1-q[...,3:]/255),None,fx=640/q.shape[0] if n!='bedman.png' else .4,fy=640/q.shape[0] if n!='bedman.png' else .4,interpolation=3)
A=[show('richfear.png'),show('walkrich.png'),show('bedman.png')];h=max(i.shape[0] for i in A);cv2.imwrite('/tmp/k/ex.jpg',np.hstack([np.pad(i,((0,h-i.shape[0]),(0,10),(0,0))) for i in A]).astype(np.uint8))
