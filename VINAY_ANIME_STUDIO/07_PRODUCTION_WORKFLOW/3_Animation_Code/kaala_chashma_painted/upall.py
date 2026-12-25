import sys,cv2,glob,os,time;sys.argv=['x'];exec(open('/tmp/up/up.py').read().split("if __name__")[0])
for f in sorted(glob.glob('/mnt/project-files/film03-kaala-chashma/tavish-style/originals/*.png')):
    o='/tmp/k/u/'+os.path.basename(f).split('_')[0]+'.png'
    if os.path.exists(o) or os.path.basename(f)[0]!="C":continue
    t=time.time();i=cv2.resize(cv2.imread(f),(1344,756),interpolation=cv2.INTER_AREA);cv2.imwrite(o,up(i));print(o,round(time.time()-t),flush=True)
