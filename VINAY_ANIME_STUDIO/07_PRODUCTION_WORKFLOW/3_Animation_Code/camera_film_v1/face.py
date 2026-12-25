"""har tasveer se chehre kaatkar ek sheet: kaun sa chehra kahan"""
import json,cv2,numpy as np,sys,os
L=json.load(open('lm.json')); S={s['g']:s for s in json.load(open('shots.json'))}
W,H=1920,1080; T=[]
for k in sorted(L,key=lambda k:int(k)):
    if not L[k] or not os.path.exists(f'u/{k}.jpg'): continue
    im=cv2.imread(f'u/{k}.jpg'); h,w=im.shape[:2]
    for i,p in enumerate(L[k]):
        p=np.array(p); x=p[:,0]*w; y=p[:,1]*h; s=max(np.ptp(x),np.ptp(y)); 
        if s<70: continue
        cx,cy=x.mean(),y.mean()-s*.12; r=s*1.05; a=np.float32([[220/(2*r),0,110-cx*220/(2*r)],[0,220/(2*r),110-cy*220/(2*r)]]); c=cv2.warpAffine(im,a,(220,220),flags=cv2.INTER_AREA,borderValue=(40,40,40)); cv2.putText(c,f'{k}.{i}',(4,20),0,.6,(0,0,0),4); cv2.putText(c,f'{k}.{i}',(4,20),0,.6,(0,255,255),2); T.append((int(k),i,s,c))
print(len(T)); n=9
for j in range(0,len(T),45):
    q=[t[3] for t in T[j:j+45]]; q+= [np.zeros((220,220,3),np.uint8)]*((-len(q))%n); cv2.imwrite(f'f{j//45}.jpg',np.vstack([np.hstack(q[i:i+n]) for i in range(0,len(q),n)]),[1,90])
