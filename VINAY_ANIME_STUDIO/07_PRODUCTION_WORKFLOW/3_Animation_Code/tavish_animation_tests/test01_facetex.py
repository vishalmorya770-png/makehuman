import cv2,numpy as np
z=np.load('faces_raw.npz');own=z['own'];base=z['base'].astype(np.float32);h,w=own.shape
Y,X=np.mgrid[0:h,0:w]
ow=(own==8).astype(np.uint8);ow[:60]=0
core=cv2.GaussianBlur(cv2.erode(ow,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))).astype(np.float32),(0,0),1.5)
s=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
zone=np.maximum(s(120,140,Y)*(1-s(296,312,Y))*s(60,72,X)*(1-s(444,456,X)), s(425,440,Y)*(1-s(496,510,Y))*s(180,200,X)*(1-s(345,365,X)))
M=(core*zone)[...,None]
def tone(v):
    v=v.astype(np.float32);r=np.s_[350:420,110:200];return v+(base[r].mean((0,1))-v[r].mean((0,1)))
n,ha,cl,de=[tone(z[k]) for k in('neutral','eyes_half','eyes_closed','determined')]
gx,gy=X.astype(np.float32),Y.astype(np.float32);yy=gy-100
R=(gx>250)
d=np.where(R,37*np.clip((445-gx)/145,0,1.05)*s(270,290,gx),34*np.clip((gx-95)/110,0,1.05)*(1-s(222,240,gx)))
yn=np.where(R,107-17*(gx-300)/145,90+14*(gx-95)/105)
def field(t):
    yc=yn+d*t;return d*s(-55,-14,yy-yc)*(1-s(12,30,yy-yc))
mp=lambda im,dy:cv2.remap(im,gx,(gy+dy).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
out=[n,ha,cl]
for i in range(1,13):
    t=(i/12)**2*(3-2*i/12);w=field(t);q=float(t>.49);out.append(mp(n,-w*t)*(1-q)+mp(de,w*(1-t))*q)
out[-1]=de
bm=np.zeros(own.shape,np.uint8)
for q in([(80,176),(205,186),(222,222),(80,206)],[(285,190),(456,172),(456,206),(290,224)]):cv2.fillPoly(bm,[np.array(q,np.int32)],1)
bm=cv2.dilate((bm&(base.mean(2)<135)).astype(np.uint8),np.ones((7,7),np.uint8))
clean=cv2.inpaint(base.astype(np.uint8),bm,5,cv2.INPAINT_TELEA).astype(np.float32)
T=np.stack([np.clip((base if i<3 else clean)*(1-M)+o*M,0,255).astype(np.uint8) for i,o in enumerate(out)]);

st=np.zeros((own.shape[0]*4,own.shape[1]*4),np.uint8)
for q in([(163,166),(188,172),(187,186),(181,214),(175,214),(165,186)],[(392,162),(406,162),(404,182),(398,202),(395,194)]):cv2.fillPoly(st,[np.array(q,np.int32)*4],255)
st=cv2.resize(st,own.shape[::-1],interpolation=cv2.INTER_AREA)[...,None]/255.
bl=np.zeros(own.shape,np.uint8);cv2.fillPoly(bl,[np.array([(153,181),(172,181),(176,205),(156,207)],np.int32)],1);cv2.fillPoly(bl,[np.array([(376,164),(394,164),(394,196),(384,194)],np.int32)],1)
for i in range(3,15):T[i]=cv2.inpaint(T[i],bl,4,cv2.INPAINT_TELEA)
T[3:]=(T[3:]*(1-st)+np.array([38,33,34])*st).astype(np.uint8);np.save('facetex.npy',T)
