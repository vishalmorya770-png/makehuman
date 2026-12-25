import cv2,numpy as np,sys,os
sys.argv=['x']; from auto import *
g=[int(f[:-4]) for f in os.listdir('u') if f[:-4].isdigit() and os.path.exists(f'c/{f[:-4]}_m.npz')]; g.sort(); R=[]; import json
from concurrent.futures import ThreadPoolExecutor
def one(k):
    q=np.load(f'c/{k}_m.npz')['p'].astype(np.float32)/255; q=cv2.resize(q,(320,180),interpolation=cv2.INTER_AREA); im=cv2.resize(cv2.imread(f'u/{k}.jpg'),(320,180),interpolation=cv2.INTER_AREA).astype(np.float32); o=im*q[...,None]+np.float32([200,40,200])*(1-q[...,None]); o=o.clip(0,255).astype(np.uint8); cv2.putText(o,str(k),(4,20),0,.65,(0,0,0),4); cv2.putText(o,str(k),(4,20),0,.65,(0,255,255),2); return q.mean(),o
with ThreadPoolExecutor(2) as ex: L=list(ex.map(one,g))
L=[o for m,o in L if m>.015]; print(len(L))
for j in range(0,len(L),48):
    q=L[j:j+48]; q+=[np.zeros((180,320,3),np.uint8)]*((-len(q))%6); cv2.imwrite(f'k{j//48}.jpg',np.vstack([np.hstack(q[i:i+6]) for i in range(0,len(q),6)]),[1,85])
