"""writes every cut-out so that no colour is left where it is see-through (a normal webp puts light blocks there: white dots beside the outline)"""
import cv2,numpy as np,os,sys,glob
from PIL import Image
from concurrent.futures import ProcessPoolExecutor as E
def one(p):
    q=cv2.imread(p,-1)
    if q is None or q.ndim<3 or q.shape[2]<4:return p,0,0
    b=int(((q[...,:3].max(2).astype(int)-q[...,3])>24).sum());q[...,:3]=np.minimum(q[...,:3],q[...,3:]);Image.fromarray(q[...,[2,1,0,3]]).save(p+'.tmp','webp',quality=96,exact=True);os.replace(p+'.tmp',p);r=cv2.imread(p,-1);return os.path.basename(p),b,int(((r[...,:3].max(2).astype(int)-r[...,3])>24).sum())
if __name__=='__main__':
    P=[p for d in sys.argv[1:] for p in glob.glob(d+'/*.webp')]
    with E(3) as e:R=list(e.map(one,P,chunksize=4))
    print(len(R),'files; bad points before',sum(r[1] for r in R),'after',sum(r[2] for r in R));print([r for r in R if r[2]>200])
