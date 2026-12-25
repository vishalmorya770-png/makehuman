import cv2,numpy as np,sys
sys.path.insert(0,'/tmp/k/src')
from cut import cut
from multiprocessing import Pool
def go(n):
    im=cv2.imread(f'/tmp/k/u/{n}.png');bg,out,lab,c=cut(im,10 if n!='C8' else 6,holes=900);v=im.copy();v[out]=(255,0,255)
    r=[]
    for q in c:
        v[lab==q[0]]=(0,200,0);x,y,w,h,a=q[1:];r.append(tuple(int(z) for z in q));cv2.putText(v,str(q[0]),(int(x),int(y+h/2)),0,3,(0,0,255),7)
    m,L,S,_=cv2.connectedComponentsWithStats((~out).astype(np.uint8));B=[tuple(int(z) for z in S[i]) for i in range(1,m) if S[i,4]>60000]
    cv2.imwrite(f'v_{n}.jpg',cv2.resize(v,(1100,620),interpolation=cv2.INTER_AREA));return n,bg.tolist(),B,r
if __name__=='__main__':
    with Pool(4) as p:
        for q in p.imap(go,['C1','C2','C3','C4','C5','C6','C7','C8','C9','C12']):print(q)
    ims=[cv2.imread(f'v_{n}.jpg') for n in ['C1','C2','C3','C4','C5','C6','C7','C8','C9','C12']]
    cv2.imwrite('v1.jpg',np.vstack([np.hstack(ims[i:i+2]) for i in(0,2,4)]));cv2.imwrite('v2.jpg',np.vstack([np.hstack(ims[i:i+2]) for i in(6,8)]))
