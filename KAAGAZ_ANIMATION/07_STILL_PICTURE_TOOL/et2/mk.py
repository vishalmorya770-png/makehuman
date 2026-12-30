import json,subprocess,sys,cv2,numpy as np,os
def run(L,wh='1280x720'):
    json.dump(L,open('/tmp/tb/j.json','w'));r=subprocess.run(['node','tb_run.js','/tmp/tb/j.json',wh],cwd='/home/claude/ba/et2',capture_output=True,text=True);print('\n'.join(l for l in (r.stdout+r.stderr).split('\n') if l and 'GL' not in l)[:1500])
    for k,o in L.items():
        a=cv2.imread(f'/tmp/tb/{k}_0.png').astype(np.float32)
        if o.get('set'):cv2.imwrite(f'/tmp/tb/{k}.png',a);continue
        b=cv2.imread(f'/tmp/tb/{k}_1.png').astype(np.float32);al=np.clip(1-(b-a).mean(2)/255,0,1);c=np.where(al[...,None]>.004,a/np.maximum(al[...,None],.004),0);cv2.imwrite(f'/tmp/tb/{k}.png',np.dstack([np.clip(c,0,255),al*255]).astype(np.uint8))
def flat(k,bg=(60,120,60)):
    q=cv2.imread(f'/tmp/tb/{k}.png',-1).astype(np.float32)
    if q.shape[2]==3:return q
    a=q[...,3:]/255;return q[...,:3]*a+np.array(bg)*(1-a)
