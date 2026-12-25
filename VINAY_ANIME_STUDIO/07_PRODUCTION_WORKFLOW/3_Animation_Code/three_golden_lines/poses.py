"""Lines the pose sheet up with the master layers. Writes poses.npz (three pictures on the 3520 canvas, half size)."""
import cv2,numpy as np,os
from art03 import cut
S=os.path.dirname(os.path.abspath(__file__))+'/';P='/mnt/project-files/character01-tavish/'
im=cv2.imread(S+'x_poses.png');b4=cv2.imread(P+'15_front_waist_4x.png');M=np.full((1760,1760,3),b4[40:400,40:400].reshape(-1,3).mean(0),np.uint8);M[:,336:336+1088]=cv2.resize(b4,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(0,0),3).astype(np.float32)
o={}
for n,x0,x1 in(('fists',830,1248),('neck',0,425),('collar',425,830)):
    c=cut(im[:,x0*4:x1*4]);d=c[...,3];hd=np.where(d[:560].max(1)>128)[0][0];xs=np.where(d[200:560].max(0)>128)[0];mx=(xs[0]+xs[-1])/2
    k=.61;A=np.float32([[k,0,863-k*mx],[0,k,18-k*hd]])  # hair of the master spans 1322..2130 on the canvas
    grey=(c[...,:3]+M[2,2]*(1-c[...,3:]/255.)).astype(np.uint8);sm=cv2.resize(grey,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);Ms=cv2.resize(M,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
    W=cv2.invertAffineTransform(A).astype(np.float32);W[:,2]/=4
    m=np.zeros(Ms.shape[:2],np.uint8);m[2:430,150:290]=255 # head, shirt and sash
    W2=cv2.invertAffineTransform(W);G=cv2.GaussianBlur
    q=cv2.warpAffine(sm,W2,(440,440),borderValue=M[2,2].tolist())
    if n!='fists':  # raised arms would pull the fit sideways, so keep the size found for the fists drawing
        W=cv2.invertAffineTransform(np.float32([[1/SC,0,0],[0,1/SC,0]]));W[:,2]=[(mx-SC*863)/4,(hd-SC*18)/4];q=cv2.warpAffine(sm,cv2.invertAffineTransform(W),(440,440),borderValue=M[2,2].tolist())
    cc,R=cv2.findTransformECC(g(Ms),g(q),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE if n=='fists' else cv2.MOTION_TRANSLATION,(3,300,1e-6),m,3)
    R3=np.vstack([R,[0,0,1]]);T=(np.vstack([W,[0,0,1]])@R3)[:2];T[:,2]*=4
    if n=='fists':SC=(T[0,0]+T[1,1])/2
    o[n]=cv2.warpAffine(c,T.astype(np.float32),(1760,1760),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP);print(n,'match',round(cc,4),np.round(T,3).tolist())
# bodies: jacket and arms only; the head, sash and trousers stay with the moving master layers
z=np.load(P+'animation_test01/source/clean_layers.npz');top=np.zeros((1760,1760),np.int8)
for i,l in enumerate(('back_hair','trousers','sash','arm_right','arm_left','jacket_shirt','neck','ears','face','front_hair')):top[cv2.resize(z[l][...,3],(1760,1760),interpolation=cv2.INTER_AREA)>110]=i+1
keep=np.isin(top,(1,2,3,7,8,9,10)).astype(np.uint8);out={}
for n in('collar','fists'):
    k=keep.copy()
    if n=='collar':k[440:]=np.isin(top[440:],(2,3,7))  # hands lie in front of the shirt
    a=1-cv2.GaussianBlur(k.astype(np.float32),(0,0),1.);b=o[n].astype(np.float32)*a[...,None];b[:36*2]=0
    if n=='collar':b[1112:]=0
    b[:388]=0;solid=(b[...,3]>128).astype(np.uint8);el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
    k2,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(solid,cv2.MORPH_OPEN,el(11)));big=np.isin(lab,[i for i in range(1,k2) if st[i,4]>3000]).astype(np.uint8)
    b*=cv2.dilate(big,el(13))[...,None]  # drop thin leftover slivers
    out[n]=b.astype(np.uint8)
# the hand that touches the neck, traced along its outline (quarter pixels from 880,390)
H=[(300,118),(303,92),(320,87),(345,100),(400,116),(440,126),(520,166),(582,193),(628,240),(668,288),(718,350),(778,425),(793,490),(838,600),(883,715),(948,870),(1013,990),(1093,1130),(1128,1200),(1340,1600),(920,1600),
 (768,1200),(712,1057),(688,1032),(598,967),(557,917),(517,832),(437,687),(418,667),(368,642),(325,622),(270,643),(230,657),(193,642),(183,615),(213,578),(258,538),(343,518),(395,528),(480,566),(490,560),
 (355,466),(280,470),(205,490),(163,477),(140,445),(153,423),(200,402),(270,376),(378,370),(510,460),(570,475),(578,466),(437,378),(395,348),(285,323),(210,324),(168,302),(150,265),(158,240),(210,241),(285,230),(447,256),(590,364),(572,338),(525,274),(400,202),(325,158)]
np.savez_compressed(S+'poses.npz',**out,neck=o['neck'],trace=np.float32(H))
