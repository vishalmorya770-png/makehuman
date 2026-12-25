import cv2,numpy as np,sys,os,json
S=json.load(open('shots.json')); 
def sheet(gs,out,cols=3,w=640):
    h=w*9//16; T=[]
    for g in gs:
        f=f'u/{g}.jpg'
        if not os.path.exists(f):
            f2=f'/home/user/work/pdf/img/{g}.jpg'; f=f2 if os.path.exists(f2) else None
        im=cv2.resize(cv2.imread(f),(w,h),interpolation=cv2.INTER_AREA) if f else np.zeros((h,w,3),np.uint8)
        m=f'c/{g}_m.npz'
        if os.path.exists(m):
            q=np.load(m); p=cv2.resize(q['p'],(w,h)); c,_=cv2.findContours((p>127).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(im,c,-1,(0,255,0),1)
        for i in range(1,10): 
            c=(70,70,255) if i==5 else (170,170,170)
            for y in range(0,h,8): cv2.line(im,(w*i//10,y),(w*i//10,y+1),c,1)
            for x in range(0,w,8): cv2.line(im,(x,h*i//10),(x+1,h*i//10),c,1)
        cv2.putText(im,str(g),(4,20),0,.7,(0,0,0),4); cv2.putText(im,str(g),(4,20),0,.7,(0,255,255),2); T.append(im)
    while len(T)%cols: T.append(np.zeros((h,w,3),np.uint8))
    cv2.imwrite(out,np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]),[1,88])
if __name__=='__main__':
    gs=[int(x) for x in sys.argv[2].split(',')]; sheet(gs,sys.argv[1])
