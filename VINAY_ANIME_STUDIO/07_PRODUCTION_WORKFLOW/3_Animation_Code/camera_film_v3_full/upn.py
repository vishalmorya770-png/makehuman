import sys; sys.path.insert(0,'/home/user/film')
from up import *
N=net('realesr-animevideov3-x4')
for n in sys.argv[1:]:
    i=cv2.imread(f'pics/src/{n}.jpg');r=up(N,i)
    if n[0]=='B':r=cv2.resize(r,(4013,2258),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'u/{n}.png',r,[cv2.IMWRITE_PNG_COMPRESSION,3]);print(n,i.shape,r.shape,flush=True)
