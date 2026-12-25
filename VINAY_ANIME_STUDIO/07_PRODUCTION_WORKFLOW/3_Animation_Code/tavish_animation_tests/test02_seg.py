import cv2,numpy as np
S=cv2.imread('/mnt/project-files/character01-tavish/20_background_v1.png');H,W=S.shape[:2]
P=[(0,500),(20,495),(25,470),(45,450),(55,420),(55,135),(47,110),(35,100),(35,80),(90,74),(143,88),(143,108),(125,125),(122,150),(200,152),(203,143),(211,150),(200,160),(192,163),(192,185),(215,210),(205,255),(168,255),(158,210),(182,185),(182,160),(150,160),(130,205),(110,220),(118,300),(122,380),(127,440),(150,465),(185,460),(195,450),(215,430),(212,315),(240,312),(262,335),(262,430),(285,445),(288,457),(365,458),(370,485),(412,488),(415,512),(455,515),(458,535),(500,540),(505,562),(830,562),(832,536),(880,532),(882,514),(925,510),(927,487),(970,483),(975,457),(1075,455),(1080,440),(1097,425),(1097,248),(1130,232),(1148,235),(1150,425),(1168,440),(1168,460),(1195,462),(1195,450),(1222,430),(1225,160),(1250,152),(1288,170),(1290,440),(1318,465),(1344,490),(1344,756),(0,756)]
m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.array(P,np.int32)],1)
k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
g=np.where(m>0,3,2).astype(np.uint8);g[cv2.erode(m,k(17))>0]=1;g[cv2.dilate(m,k(17))==0]=0
b=np.zeros((1,65));f=np.zeros((1,65))
# local models: the left, middle and right thirds have very different colours
out=np.zeros_like(m)
for x0,x1 in((0,300),(230,560),(480,860),(790,1130),(1060,1344)):
    q=g[:,x0:x1].copy();cv2.grabCut(S[:,x0:x1],q,None,b*0,f*0,6,cv2.GC_INIT_WITH_MASK);r=((q==1)|(q==3)).astype(np.uint8)
    a=x0+ (0 if x0==0 else 35);e=x1-(0 if x1==W else 35);out[:,a:e]=r[:,a-x0:e-x0]
out=cv2.morphologyEx(out,cv2.MORPH_OPEN,k(3));n,l,st,_=cv2.connectedComponentsWithStats(out);out=np.isin(l,[i for i in range(1,n) if st[i,4]>400]).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(1-out)
for i in range(1,n):
    if st[i,4]<60:out[l==i]=1
cv2.imwrite('m.png',out*255);v=S.copy();v[out==0]=(v[out==0]*.25+np.array([200,60,200])*.75).astype(np.uint8);cv2.imwrite('v.png',v)
