"""kamzor matte wale shots: 3 tareeke ek saath dekhna"""
import sys,cv2,numpy as np,os
cv2.setNumThreads(1)
from auto import *
def low(p,th=.13,r=25):
    q=np.load(f'c/{p.src}_m.npz')['p'].astype(f32)/255; q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1); b=(q>th).astype(np.uint8); n,L,st,_=cv2.connectedComponentsWithStats(b)
    if n>1: b=np.isin(L,[i for i in range(1,n) if st[i,4]>max(9000,.12*st[1:,4].max())]).astype(np.uint8)
    b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(2*r+1,)*2)); return b.astype(f32),q
def samauto(p,th=.13):
    b,q=low(p,th); n,L,st,_=cv2.connectedComponentsWithStats(b.astype(np.uint8)); O=np.zeros((H,W),f32)
    for i in range(1,n):
        m=(L==i).astype(np.uint8); x,y,w,h,a=st[i]; dt=cv2.distanceTransform(m,2,5); pts=[]
        for _ in range(6):
            j=np.unravel_index(dt.argmax(),dt.shape)
            if dt[j]<12: break
            pts.append((j[1]/W,j[0]/H)); yy,xx=np.ogrid[:H,:W]; dt[(yy-j[0])**2+(xx-j[1])**2<(dt[j]*1.6)**2]=0
        if pts: s,_=p.sam()(pts,(),(x/W,y/H,(x+w)/W,(y+h)/H)); O=np.maximum(O,s)
    return M.clean(O)
if __name__=='__main__':
    R=[]
    for g in [int(x) for x in sys.argv[1].split(',')]:
        p=Pic(g); p.src=g; b,q=low(p); s=samauto(p); D=ss(.41,.49,p.d); o=[]
        for m in(q,b,s,D):
            im=cv2.resize(p.im,(480,270),interpolation=cv2.INTER_AREA).astype(f32); k=cv2.resize(m,(480,270))[...,None]; o.append(np.clip(im*(.25+.75*k)+f32([0,60,0])*(1-k),0,255).astype(np.uint8))
        cv2.putText(o[0],str(g),(6,26),0,.9,(0,255,255),2); R.append(np.hstack(o)); print(g,flush=True)
    cv2.imwrite(sys.argv[2],np.vstack(R),[1,82])
