# python3 pv.py s2 step cols width [from to]  -> quick picture sheet of a scene
import sys,subprocess,glob,cv2,numpy as np,json,os
s,dt,c,w=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);D=json.load(open(s+'.json'));a=float(sys.argv[5]) if len(sys.argv)>5 else .05;z=float(sys.argv[6]) if len(sys.argv)>6 else D['end']
wh=os.environ.get('WH','640x360');d=f'/tmp/pv_{s}/';subprocess.run(f'rm -rf {d};mkdir -p {d}',shell=True)
r=subprocess.run(['node','pv.js',s,wh,str(dt),d,str(a),str(z)],capture_output=True,text=True);print('\n'.join(l for l in (r.stdout+r.stderr).split('\n') if l and 'GL' not in l)[:1500])
f=sorted(glob.glob(d+'*.jpg'));H=int(w*int(wh.split('x')[1])/int(wh.split('x')[0]));im=[cv2.resize(cv2.imread(x),(w,H),interpolation=cv2.INTER_AREA) for x in f]
for i,x in enumerate(im):cv2.putText(x,f'{a+i*dt:.1f}',(6,20),0,.6,(0,255,255),2)
while len(im)%c:im.append(np.zeros_like(im[0]))
cv2.imwrite('/tmp/a.png',np.vstack([np.hstack(im[i:i+c]) for i in range(0,len(im),c)]));print(len(f))
