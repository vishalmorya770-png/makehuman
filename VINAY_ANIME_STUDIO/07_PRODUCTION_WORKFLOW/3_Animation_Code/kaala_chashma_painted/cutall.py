"""Cut out every character once and save it, with the running pose taken apart into joints."""
import cv2,numpy as np
from cut import cut
def rgba(im,out,bg):
    a=cv2.erode((~out).astype(np.uint8)*255,cv2.getStructuringElement(2,(7,7)));a=cv2.GaussianBlur(a,(0,0),1.5)
    return np.dstack([im,a])
def tidy(im,bg,out,skip):
    """small leftover bits of background caught between strands of hair or cloth"""
    n,l,st,_=cv2.connectedComponentsWithStats(((np.abs(im.astype(np.int16)-bg).max(2)<20)&~out).astype(np.uint8),connectivity=4)
    near=np.unique(l[cv2.dilate(out.astype(np.uint8),np.ones((15,15)))>0])
    for i in near:
        x,y,w,h,a=st[i]
        if i and 25<a<3000 and not skip(x+w/2,y+h/2):out|=cv2.dilate((l==i)[max(0,y-6):y+h+6,max(0,x-6):x+w+6].astype(np.uint8),np.ones((5,5))).astype(bool) if False else (l==i)
    return out
im=cv2.imread('/tmp/k/poses.png');bg,out,lab,_=cut(im,11)
for i in(72,73):out|=lab==i
n,l,st,_=cv2.connectedComponentsWithStats(((np.abs(im.astype(np.int16)-bg).max(2)<16)&~out).astype(np.uint8),connectivity=4)
for x,y,r in((2318,1438,60),(3434,2019,40)):
    for i in np.unique(l[y-r:y+r,x-r:x+r]):
        if i and st[i,4]>120:out|=l==i
out=tidy(im,bg,out,lambda x,y:(x<1900 and y>1950) or (1450<x<1560 and 420<y<520));a=rgba(im,out,bg);S={}
for k,(x,y,w,h) in dict(run=(217,198,1635,2262),back=(1977,160,1582,2284),shout=(3507,159,1704,2285)).items():
    q=a[y:y+h,x:x+w].copy();m=(q[...,3]>20).astype(np.uint8);_,L,s,_=cv2.connectedComponentsWithStats(m);q[L!=1+np.argmax(s[1:,4])]=0;S[k]=q
im=cv2.imread('/tmp/k/front.png');bg,out,lab,_=cut(im,11)
for i in(78,79):out|=lab==i
S['front']=rgba(im,tidy(im,bg,out,lambda x,y:y>4000),bg)
im=cv2.imread('/tmp/k/glasses.png');bg,out,_,_=cut(im,14);S['glasses']=rgba(im,out,bg)
# ---- running pose -> pieces
R=S.pop('run');h,w=R.shape[:2]
def piece(polys,caps=(),minus=()):
    m=np.zeros((h,w),np.uint8)
    for p in polys:cv2.fillPoly(m,[np.int32(p)],255,cv2.LINE_AA)
    for x,y,r in caps:cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
    for p in minus:cv2.fillPoly(m,[np.int32(p)],0,cv2.LINE_AA)
    q=R.copy();q[...,3]=(q[...,3].astype(np.uint16)*m//255).astype(np.uint8);return q
farleg=[(0,1290),(600,1275),(640,1330),(720,1380),(826,1436),(700,1700),(300,2262),(0,2262)]
thigh=[(690,1330),(700,1160),(960,1200),(1320,1480),(1262,1590),(1050,1600)]
S['r_thigh']=piece([thigh],[(790,1290,170),(1150,1570,100)],[farleg])
S['r_shin']=piece([[(1046,1590),(1258,1560),(1375,1920),(1378,2000),(1390,2042),(1330,2100),(1245,2134),(1180,2050)]],[(1150,1570,100)])
S['r_foot']=piece([[(1240,2130),(1300,2060),(1420,2030),(1635,2030),(1635,2262),(1240,2262)]],[(1320,2070,60)])
arm=[(0,380),(690,380),(655,640),(560,670),(430,860),(400,1080),(0,1080)]
S['r_upper']=piece([[(330,380),(800,380),(812,520),(770,640),(640,650),(520,665),(420,760),(300,700)]],[(420,600,105)])
m_=np.zeros((h,w),np.uint8);cv2.circle(m_,(735,520),138,255,-1,cv2.LINE_AA);m_[:,:650]=255;S['r_upper'][...,3]=np.minimum(S['r_upper'][...,3],m_)
S['r_fore']=piece([[(250,700),(300,560),(540,640),(430,860),(400,1080),(200,1080)]],[(420,600,105)])
far=[(1300,640),(1235,700),(1188,832),(1300,1000),(1635,1000),(1635,560)]
S['r_farm']=piece([far],[(1250,730,80)],[[(1000,400),(1170,560),(1172,850),(1000,900)]])
S['r_pelvis']=piece([[(590,1090),(1000,1100),(1000,1230),(960,1330),(790,1430),(640,1340),(600,1250)]],(),[farleg])
t=piece([[(0,0),(w,0),(w,1210),(1040,1210),(1003,1165),(900,1172),(800,1122),(640,1108),(600,1150),(440,1150)]],(),[arm,far])
m_=np.full((h,w),255,np.uint8);m_[370:510,600:765]=0;cv2.ellipse(m_,(765,510),(112,124),0,180,270,255,-1,cv2.LINE_AA);m_[510:,:]=255;t[...,3]=np.minimum(t[...,3],m_)
t[505:645,600:652,3]=0;cv2.ellipse(t,(765,510),(110,122),0,180,262,(18,14,16,255),9,cv2.LINE_AA);cv2.line(t,(655,510),(657,632),(18,14,16,255),9,cv2.LINE_AA)
S['r_body']=t
for k in S:
    q=S[k];a=q[...,3:].astype(np.uint16);q[...,:3]=(q[...,:3]*a+127)//255  # premultiplied
road=cv2.imread('/tmp/k/road.png');S['road']=cv2.resize(road,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
sky=road[160:1184,2240:3940];S['sky']=cv2.GaussianBlur(cv2.resize(sky,(1990,1199),interpolation=cv2.INTER_CUBIC),(0,0),2.5)
np.savez('/tmp/k/art.npz',**S);print({k:v.shape for k,v in S.items()})
o=[]
for k in('r_thigh','r_shin','r_foot','r_upper','r_fore','r_farm','r_pelvis','r_body'):
    q=S[k];o.append(cv2.resize((q[...,:3]+(255-q[...,3:])*np.array([.6,.2,.8])).astype(np.uint8),(400,553)))
cv2.imwrite('/tmp/k/pieces.png',np.vstack([np.hstack(o[:4]),np.hstack(o[4:])]))
f=S['front'][:1000];g=S['shout'][:900,300:1400];cv2.imwrite('/tmp/k/edge.png',np.hstack([(q[...,:3]+(255-q[...,3:])*np.array([.35,.2,.08])).astype(np.uint8)[:900] for q in(f,g)]))
