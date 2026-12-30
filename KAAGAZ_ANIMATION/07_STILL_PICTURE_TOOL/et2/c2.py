from c1 import *
q=copy.deepcopy(T3);q['cast']={'pinky':q['cast']['pinky']};q['ns']=1
J={'x_full':{**q,'set':1,'full':1},'x_bg':{**{k:v for k,v in q.items() if k!='cast'},'cast':{},'set':1},'x_cyl':{**{k:v for k,v in T1.items() if k not in('cast','plate')},'cast':{}}}
mk.run(J,'2560x1440')
f=lambda k:cv2.resize(cv2.imread(f'/tmp/tb/{k}.png',-1),(1920,1080),interpolation=cv2.INTER_AREA)
d=np.abs(f('x_full')[...,:3].astype(int)-f('x_bg')[...,:3]).max(2)>7
a=cv2.imread('/home/claude/g/a/T3_pinky.png',-1);m=cv2.morphologyEx((d&(a[...,3]>10)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)));m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.9)
a[...,3]=(a[...,3]*m).astype(np.uint8);cv2.imwrite('/home/claude/g/a/T3_arm.png',a);cv2.imwrite('/home/claude/g/a/T1_cyl.png',f('x_cyl'))
