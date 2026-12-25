import cv2,numpy as np
P='/mnt/project-files/character01-tavish/'
src=cv2.imread(P+'03_front_APPROVED.png')
o=src.astype(np.float32); H,W=o.shape[:2]; S=16
def mask(pts,soft=0.0):
    m=np.zeros((80*S,140*S),np.uint8)
    q=((np.array(pts,float)-[440,90]+.0)*S).round().astype(np.int32)
    cv2.fillPoly(m,[q],255)
    m=cv2.resize(m,(140,80),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    if soft:m=cv2.GaussianBlur(m,(0,0),soft)
    f=np.zeros((H,W),np.float32);f[90:170,440:580]=m;return f[...,None]
def fill(pts,rgb,soft=0.0):
    global o
    m=mask(pts,soft);o=o*(1-m)+np.array(rgb[::-1],np.float32)*m
def stroke(pts,w0,w1,rgb,soft=0):
    p=np.array(pts,float);n=np.gradient(p,axis=0);n=np.stack([-n[:,1],n[:,0]],1);n/=np.linalg.norm(n,axis=1)[:,None]
    w=np.linspace(w0,w1,len(p))[:,None]/2
    fill(np.vstack([p+n*w,(p-n*w)[::-1]]),rgb,soft)
SKIN=(246,209,178);LID=(244,206,175);CREASE=(178,124,92);BROW=(38,34,36)
# brow on the right of the picture
fill([(513,134),(513,119),(520,117),(530,115.6),(540.6,113.5),(541.5,122.6),(547,119),(551,119),(551,123),(540,125.6),(531,126.2),(525,130),(520.5,134)],SKIN,.35)
stroke([(526,127.6),(531,125.2),(537,123.9),(543,123.4),(550,123.6)],.5,1.1,CREASE)
fill([(515.6,122.4),(517.6,120.3),(522,118.5),(531,116.6),(541,115.3),(549,115.2),(555,116.4),(549,117.8),(543,119),(537,120.2),(531,121.3),(523,123.2),(518,124.5)],BROW)
# brow on the left
fill([(468,118.3),(481,118),(492,118),(493,127),(489.6,131.6),(486.6,128.6),(484,126.4),(478,125),(465,124.6),(465.4,119)],LID,.3)
stroke([(466,124.6),(473,123.7),(480,123.9),(486,125.4),(490,128)],1.1,.5,CREASE)
fill([(462,116.4),(470,115.4),(480,115.8),(495,117.8),(496,122.6),(488,121.6),(480,119.8),(470,118.2)],BROW)
# loose strand beside the inner corner of the eye
fill([(490,126),(493,125.6),(496.3,129),(499.3,134),(503.6,139),(507,142.5),(502,144.5),(495.5,142.5),(492.2,135.6),(490.4,131)],LID,.3)
stroke([(491,122),(494,126),(497.2,131),(501,136),(505.5,140.5),(510,144.4)],2.0,.8,(22,20,23))
# irises: grey -> grey-green
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
for cx,cy in((478.5,134),(536.5,133)):
    m=(1-np.clip((np.sqrt(((X-cx)/6.6)**2+((Y-cy)/7.2)**2)-.85)/.2,0,1))
    L=o@np.array([.114,.587,.299],np.float32)
    m*=np.clip((L-35)/35,0,1)*np.clip((Y-(cy-.8))/1.6,0,1)
    g=L[...,None]*np.array([.90,1.03,.86],np.float32);m=m[...,None];o=o*(1-m)+g*m
out=np.clip(o+.5,0,255).astype(np.uint8)
cv2.imwrite(P+'06_front_fixed_not_approved.png',out)
c=lambda m:cv2.resize(m[45:225,410:600],None,fx=4.7,fy=4.7,interpolation=cv2.INTER_CUBIC)
cv2.imwrite('cmp.png',np.hstack([c(src),c(out)]))
z=lambda m:cv2.resize(m[98:152,455:565],None,fx=14,fy=14,interpolation=cv2.INTER_CUBIC)
cv2.imwrite('z.png',np.vstack([z(src),z(out)]))
