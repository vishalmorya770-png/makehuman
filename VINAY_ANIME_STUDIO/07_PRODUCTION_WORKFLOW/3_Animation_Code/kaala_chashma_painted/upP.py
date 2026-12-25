import sys,cv2,glob,os;sys.argv=['x'];exec(open('/tmp/up/up.py').read().split("if __name__")[0])
for f in sorted(glob.glob('/mnt/project-files/film03-kaala-chashma/tavish-style/originals/P*.png')):
    o='/tmp/k/u/'+os.path.basename(f).split('_')[0]+'.png'
    if os.path.exists(o):continue
    i=cv2.imread(f)[:758];cv2.imwrite(o,cv2.resize(up(i),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA));print(o,flush=True)
