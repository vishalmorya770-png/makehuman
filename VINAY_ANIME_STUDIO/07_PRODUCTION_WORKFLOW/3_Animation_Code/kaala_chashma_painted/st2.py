import sys;sys.path.insert(0,'/tmp/k')
import cv2,numpy as np,glob
from stitch import B,O
def st(name,l,r):
    a,b=(cv2.imread(glob.glob(B+x+'*')[0]) for x in(l,r));w=a.shape[1]
    d=min(range(50,140),key=lambda d:np.abs(a[::3,d+20:w-10].astype(int)-b[::3,20:w-10-d]).mean());o=np.zeros((a.shape[0],w+d,3),np.uint8);o[:,:w]=a;m=w//2+100;o[:,m:]=b[:,m-d:]
    print(name,o.shape,d,round(np.abs(a[:,d+20:w-10].astype(int)-b[:,20:w-10-d]).mean(),2));cv2.imwrite(O+name+'.png',o)
if __name__=='__main__':
    for q in [x.split('=') for x in sys.argv[1:]]:st(q[0],*q[1].split(','))
