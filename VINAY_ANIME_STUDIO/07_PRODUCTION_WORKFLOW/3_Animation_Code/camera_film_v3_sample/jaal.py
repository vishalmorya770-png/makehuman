import cv2,numpy as np,sys
def g(n,x0,y0,x1,y1,step=100,w=640):
    q=cv2.imread(f'sp/{n}.png',-1)[y0:y1,x0:x1];im=(q[...,:3].astype(float)+(255-q[...,3:])*np.array([.5,.7,.45])).astype(np.uint8).copy()
    for x in range((x0+step-1)//step*step,x1,step):cv2.line(im,(x-x0,0),(x-x0,y1-y0),(0,0,255) if x%500==0 else (255,255,0),3 if x%500==0 else 1);cv2.putText(im,str(x),(x-x0+3,28),0,.9,(0,0,255),3)
    for y in range((y0+step-1)//step*step,y1,step):cv2.line(im,(0,y-y0),(x1-x0,y-y0),(0,0,255) if y%500==0 else (255,255,0),3 if y%500==0 else 1);cv2.putText(im,str(y),(3,y-y0-4),0,.9,(0,0,255),3)
    s=w/im.shape[1];return cv2.resize(im,(w,int(im.shape[0]*s)),interpolation=cv2.INTER_AREA)
def row(L,h):
    L=[cv2.copyMakeBorder(i,0,max(0,h-i.shape[0]),0,8,0)[:h] for i in L];return np.hstack(L)
if __name__=='__main__':
    a=row([g('photo',450,0,1350,1000),g('mud',100,0,1000,1000),g('aage',550,0,1650,1100)],720);b=row([g('side',0,0,2499,2848,200),g('shock',300,0,1300,1000),g('dar',300,0,1300,1000)],720)
    cv2.imwrite('g1.jpg',np.vstack([a,b]),[1,88])
    a=row([g('aarav',200,0,1200,1000),g('aaravS',0,0,900,1000),g('uljhan',300,0,1300,1000)],720);b=row([g('haath',0,0,2532,1730,200,960),g('camB',0,0,1428,1136,100,960)],760)
    w=max(a.shape[1],b.shape[1]);p=lambda i:np.pad(i,((0,0),(0,w-i.shape[1]),(0,0)));cv2.imwrite('g2.jpg',np.vstack([p(a),p(b)]),[1,88])
    a=row([g('kadam',0,0,1204,2700,200,560),g('pichhe',0,0,1714,2691,200,900),g('peeth',0,0,1417,4447,200,440)],1420);cv2.imwrite('g3.jpg',a,[1,88])
