import cv2,numpy as np,os,sys
a,b=int(sys.argv[1]),int(sys.argv[2]); R=[]
for g in range(a,b+1):
    f=f'clips/{g}.jpg'
    if os.path.exists(f): m=cv2.imread(f); cv2.putText(m,str(g),(6,28),0,.9,(0,255,255),2); R.append(m)
if len(R)%2: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[3],np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]),[1,85]); print(len(R))
