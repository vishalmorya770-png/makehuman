"""takes the faint see-through star off a trouser leg / boot: the colour below it is computed back"""
import cv2,numpy as np
from scipy.optimize import differential_evolution as DE
D='/home/user/sm/F/art/sprites/'
for n,(x0,y0,x1,y1),lim in(('raj_jam',(280,2130,480,2460),((421.5,),(2293.,),(96,112),(96,112),(.80,1.0),(.22,.40),(1,5))),('s_guard',(130,2120,460,2580),((274.,),(2268.5,),(96,112),(96,112),(.80,1.0),(.22,.40),(1,5)))):
    i=cv2.imread(D+n+'.webp',-1);c=i[y0:y1,x0:x1].astype(np.float32);A=c[...,3]>245;A=cv2.erode(A.astype('u1'),np.ones((9,9)))>0;yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);z=2
    g=c[::z,::z,:3].mean(2);A_=A[::z,::z];X,Y=xx[::z,::z],yy[::z,::z]
    def al(p,X,Y):
        ax,ay=np.abs(X-p[0]),np.abs(Y-p[1])*p[2]/p[3];d=np.hypot(ax-p[2],ay-p[2])-p[2]*p[4];d=np.where((ax<p[2]+2)&(ay<p[2]+2),d,-9);return p[5]*np.clip(.5+d/p[6],0,1)
    def loss(p):
        a=al(p,X,Y);u=(g-255*a)/(1-a);dx=np.minimum(np.abs(np.diff(u,axis=1)),40)*(A_[:,1:]&A_[:,:-1]);dy=np.minimum(np.abs(np.diff(u,axis=0)),40)*(A_[1:]&A_[:-1]);return (dx.sum()+dy.sum())/A_.sum()
    r=type('R',(),{})();r.x=min(([cx,cy,q,q,k,a,2.] for cx in lim[0] for cy in lim[1] for q in(101.5,) for k in(.918,) for a in(.295,)),key=loss);r.x=np.array(r.x);r.fun=loss(r.x);print(n,r.x.round(3),r.fun,loss([0,0,1,1,.6,0,2]));a=al(r.x,xx,yy)[...,None];u=np.clip((c[...,:3]-255*a)/(1-a),0,255);b=c.copy();b[...,:3]=u
    m=(a[...,0]>.01).astype('u1');e=cv2.dilate(m,np.ones((9,9)))-cv2.erode(m,np.ones((9,9)));X_=np.hypot(np.abs(xx-r.x[0])-101,yy-r.x[1])<13;Y_=np.hypot(xx-r.x[0],np.abs(yy-r.x[1])-101)<13;e|=((X_|Y_)).astype('u1');q=b[...,:3].astype('u1');b[...,:3]=cv2.inpaint(q,e*(c[...,3]>30).astype('u1'),5,cv2.INPAINT_TELEA);i[y0:y1,x0:x1]=b.astype('u1');cv2.imwrite('/tmp/w/st_'+n+'.png',i);v=i[y0-60:y1+60,max(0,x0-60):x1+60,:3];cv2.imwrite('/tmp/w/y_'+n+'.jpg',cv2.resize(v,None,fx=1.6,fy=1.6))
