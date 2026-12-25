import sys; sys.path.insert(0,'/home/user/film')
from up import *
import json
k,n=int(sys.argv[1]),int(sys.argv[2]); N=net('realesrgan-x4plus-anime')
F=sorted(glob.glob('/home/user/work/pdf/img/*.jpg'),key=lambda f:int(os.path.basename(f)[:-4]))
for f in F[k::n]:
    o='/home/user/film/u/'+os.path.basename(f)[:-4]+'.jpg'
    if os.path.exists(o): continue
    im=cv2.imread(f); im=cv2.resize(im,(480,int(round(480*im.shape[0]/im.shape[1]))),interpolation=cv2.INTER_AREA)
    r=up(N,im,T=240); cv2.imwrite(o+'.tmp.jpg',r,[1,95]); os.replace(o+'.tmp.jpg',o)
