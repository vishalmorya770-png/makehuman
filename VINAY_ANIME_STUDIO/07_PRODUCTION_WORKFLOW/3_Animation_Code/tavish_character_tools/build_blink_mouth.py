import cv2,numpy as np
D='/mnt/project-files/character01-tavish/'
A=cv2.imread(D+'11_expressions_MASTER.png');S=cv2.imread(D+'13_blink_mouth_v1_not_approved.png');print(S.shape)
if S.shape!=A.shape:S=cv2.resize(S,(A.shape[1],A.shape[0]),interpolation=cv2.INTER_AREA)
g=lambda i:cv2.cvtColor(i,cv2.COLOR_BGR2GRAY).astype(np.float32)
N=A[:416,:416];out=[N]
def feather(poly,s=2.5):
    m=np.zeros((416,416),np.uint8);cv2.fillPoly(m,[np.array(poly,np.int32)],255);return (cv2.GaussianBlur(m,(0,0),s)/255.)[...,None]
mouth=feather([(172,254),(248,254),(246,268),(228,287),(222,291),(198,291),(192,287),(174,268)])
eyes=feather([(141,180),(190,180),(206,204),(214,196),(221,184),(278,182),(274,214),(222,218),(200,214),(150,218)],2)
for i in range(6):
    c=S[(i//3)*416:(i//3+1)*416,(i%3)*416:(i%3+1)*416]
    m=np.zeros((416,416),np.uint8);m[:150]=255
    cc,W=cv2.findTransformECC(g(N),g(c),np.eye(2,3,dtype=np.float32),cv2.MOTION_TRANSLATION,(3,100,1e-5),m,5)
    d=[W[0,2],W[1,2]];c=cv2.warpAffine(c,W,(416,416),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
    skin=[c[240:250,185:235].mean((0,1)).round(),N[240:250,185:235].mean((0,1)).round()]
    print(i+1,round(cc,3),np.round(d,2),*skin)
    if i in(3,5):
        fx,fy=((.84,.62),0,(.74,.80))[i-3];cy=262
        c=cv2.warpAffine(c,np.float32([[fx,0,209.5*(1-fx)],[0,fy,cy*(1-fy)]]),(416,416),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    k=eyes if i<2 else mouth
    if i in(3,5):k=cv2.warpAffine(mouth,np.float32([[fx,0,209.5*(1-fx)],[0,fy,cy*(1-fy)]]),(416,416))[...,None]
    f=c.astype(np.float32)+(N[240:250,185:235].mean((0,1))-c[240:250,185:235].mean((0,1)))
    out.append(np.clip(N*(1-k)+f*k,0,255).astype(np.uint8))
b=lambda i:cv2.resize(i[120:310,105:315],None,fx=2.6,fy=2.6,interpolation=cv2.INTER_CUBIC)
import os;os.makedirs(D+'face_parts',exist_ok=True)
for n,x in zip('neutral eyes_half eyes_closed mouth_aa mouth_ee mouth_oo mouth_oh'.split(),out):cv2.imwrite(D+'face_parts/'+n+'.png',x)
L=[('HALF CLOSED',1),('BLINK',2),('AA',3),('EE',4),('OO',5),('OH',6)]
R=[]
for r in(0,3):
    q=[]
    for n,j in L[r:r+3]:
        t=cv2.resize(out[j][10:360,28:388],(640,622)[:2],interpolation=cv2.INTER_CUBIC)[:540].copy()
        cv2.putText(t,n,(16,44),cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,255),6,cv2.LINE_AA);cv2.putText(t,n,(16,44),cv2.FONT_HERSHEY_SIMPLEX,1,(30,30,30),2,cv2.LINE_AA);q.append(t)
    R.append(np.hstack(q))
cv2.imwrite(D+'14_blink_mouth_calm_face.png',np.vstack(R))
cv2.imwrite('bl.png',np.vstack([np.hstack([b(x) for x in out[1:4]]),np.hstack([b(x) for x in out[4:7]])]))
