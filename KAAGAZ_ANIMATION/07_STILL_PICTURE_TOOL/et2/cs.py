import mk,cv2,numpy as np,sys,copy
L_=dict(mode='day',ns=1,sun=[0xfff4e2,1.7,[2.2,4.5,6]],hemi=[0xffffff,0xb9b4c8,1.35],gain=1.55,rim=[.55,.6,.7],fi=.9,key=[-.5,1,1.2])
HT=dict(papa=1.60,maa=1.58,ankur=1.70,pinky=1.06,dadi=1.40,mama=1.63)
H0=dict(papa=.262,maa=.243,ankur=.248,pinky=.236,dadi=.236,mama=.258)
RL=[{'p':[.10,-.90,.05],'h':'relax'}]*2
def arm(**k):return k
HIP={'p':[.20,-.36,.02],'h':'fist','e':[1,-.2,-.5],'d':[-.8,-.5,.3],'pn':[0,0,1]}
def halt(x,y,z):return {'p':[x,y,z],'h':'spread','e':[.8,-.8,0],'d':[0,1,.1],'pn':[0,0,1]}
EX={ # six expressions each: key->(label, ex, head)
'dadi':[('शांत',dict(open=.88,sm=.25)),('प्यार',dict(open=.66,sm=1.15,brow=.4)),('हैरान',dict(open=1.35,brow=1.1,oo=.5,mo=.6)),('ज़िद',dict(open=.72,ang=.6,sm=-.3)),('दुखी',dict(open=.70,wor=1,brow=.2,sm=-.5)),('प्रार्थना',dict(open=0,sm=.4,brow=.3))],
'papa':[('शांत',dict(open=.88,sm=.1)),('गर्व',dict(open=.72,sm=.75,brow=.4)),('घबराया',dict(open=1.4,brow=1.2,wor=.6,pup=.65,mo=.9,oo=.2,sweat=1)),('शर्मिंदा',dict(open=.72,wor=.9,sm=-.35,gy=.4)),('ज़ोर लगाता',dict(open=.16,ang=.85,wor=.3,wide=.8,mo=.16,sm=-.4,sweat=.6)),('नींद में',dict(open=.22,sm=-.05,brow=.3))],
'maa':[('शांत',dict(open=.88,sm=.15)),('मुस्कान',dict(open=.80,sm=.8,brow=.3)),('डरी',dict(open=1.4,brow=1.2,wor=.7,pup=.65,mo=1.0,oo=.2,sweat=1)),('ग़ुस्सा',dict(open=1.0,ang=1,sm=-.5)),('शक',dict(open=.62,ang=.4,asym=-.8,sm=-.25)),('चिंता',dict(open=1.08,wor=.9,brow=.3,sm=-.4))],
'ankur':[('शांत',dict(open=.9,sm=.1)),('मुस्कान',dict(open=.78,sm=.9,brow=.3)),('चीख',dict(open=1.45,brow=1.3,wor=.6,pup=.62,mo=1.25,mk=1.7,sweat=1)),('चिढ़ा',dict(open=.62,ang=.7,sm=-.35,gx=.4)),('सोच में',dict(open=.85,asym=.7,sm=-.1,gx=.5,gy=-.4)),('पछतावा',dict(open=.72,wor=1,sm=-.45,gy=.4))],
'pinky':[('मासूम',dict(open=1.05,sm=.2)),('हँसी',dict(open=.15,sm=1,brow=.5,mo=.9,wide=.5)),('हैरान',dict(open=1.4,brow=1.2,oo=.6,mo=.8)),('डरी',dict(open=1.35,wor=1,brow=.9,sm=-.5,pup=.7,mo=.35)),('सवाल',dict(open=1.1,asym=.8,brow=.5,sm=-.05)),('रूठी',dict(open=.7,ang=.6,sm=-.7))],
'mama':[('शांत',dict(open=.9,sm=.15)),('हँसी',dict(open=.14,sm=1,brow=.5,mo=.9,wide=.6)),('भूत देखा!',dict(open=1.5,brow=1.4,wor=.6,pup=.55,mo=1.3,mk=1.8,wide=.2,sweat=1)),('उलझन',dict(open=1.05,asym=.9,brow=.5,oo=.2,sm=-.15)),('चालाक',dict(open=.62,sm=.7,asym=.6,gx=.45)),('थका',dict(open=.40,sm=-.25,wor=.4))]}
Z=dict(open=1,sm=0,brow=0,wor=0,ang=0,asym=0,mo=0,oo=0,wide=0,pup=1,sweat=0,tear=0,gx=0,gy=0,mk=1.35,my=0)
J={}
for n in HT:
    for k,y in dict(f=0,q=.72,s=1.5708,b=3.1416).items():
        J[f'cs_{n}_{k}']={**L_,'p':[0,.88,8],'l':[0,.88,0],'fov':13.6,'gl':0,'nopal':k in 'fq','cast':{n:{'yaw':y,'ex':{**Z,'open':.92,'sm':.45},'a':RL}}}
F={}
for n in HT:
    c=HT[n]-H0[n]*.47
    for i,(lb,ex) in enumerate(EX[n]):
        F[f'cs_{n}_e{i}']={**L_,'p':[.0,c,3.2],'l':[0,c,0],'fov':8.2,'nopal':1,'cast':{n:{'yaw':.16 if i%2 else -.16,'ex':{**Z,**ex},'a':RL}}}
if __name__=='__main__':
    t=sys.argv[1]
    if t=='test':
        A={k:J[k] for k in('cs_mama_q','cs_dadi_f','cs_pinky_s','cs_maa_b')};mk.run(A,'700x1300')
        cv2.imwrite('/tmp/tb/s.png',np.hstack([mk.flat(k,(225,235,240)) for k in A]))
        B=F;mk.run(B,'300x300');X=[mk.flat(k,(225,235,240)) for k in B]
        cv2.imwrite('/tmp/tb/s2.png',np.vstack([np.hstack(X[i:i+6]) for i in range(0,36,6)]))
    else:
        mk.run(J,'1400x2600');mk.run(F,'960x960')
        for k in {**J,**F}:
            q=cv2.imread(f'/tmp/tb/{k}.png',-1);h,w=q.shape[:2];cv2.imwrite(f'/home/claude/ba/cs/{k}.png',cv2.resize(q,(w//2,h//2),interpolation=cv2.INTER_AREA))
