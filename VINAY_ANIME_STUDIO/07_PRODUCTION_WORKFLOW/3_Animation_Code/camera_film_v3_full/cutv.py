import cv2,sys,numpy as np
from cut import cut
from multiprocessing import Pool
def go(n):
    im=cv2.imread(f'u/{n}.png');bg,out,lab,c=cut(im,10,holes=700);v=im.copy();v[out]=(255,0,255);r=[]
    for q in c:
        v[lab==q[0]]=(0,200,0);x,y,w,h,a=q[1:];r.append(tuple(int(z) for z in q));cv2.putText(v,str(q[0]),(int(x),int(y+h/2)),0,2.6,(0,0,255),7)
    m,L,S,_=cv2.connectedComponentsWithStats((~out).astype(np.uint8));B=[tuple(int(z) for z in S[i]) for i in range(1,m) if S[i,4]>60000]
    s=1300/v.shape[1];cv2.imwrite(f'v_{n}.jpg',cv2.resize(v,None,fx=s,fy=s,interpolation=cv2.INTER_AREA));return n,im.shape,bg.tolist(),B,r
if __name__=='__main__':
    with Pool(4) as p:
        for q in p.imap(go,sys.argv[1:]):print(q)
