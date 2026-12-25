"""photo ke andar ki tasveerein -> PIX"""
from saaman import *
def _mk():
    cam=lambda x,y,h,**k:O('cam3',x,y,h,v=True,breathe=0,shadow=0,**k)
    P={}
    P['kamra']=shotpic(sc('B1',(.34,.62,.74),(.34,.62,.74),O('toota',.36,.93,.12,v=True,breathe=0,shadow=.2)),cx=.47)
    P['kamra0']=shotpic(sc('B1',(.34,.62,.74),(.34,.62,.74),O('gilas',.186,.60,.058,v=True,breathe=0,shadow=0)),cx=.47)
    P['khidki']=shotpic(sc('B3',(.5,.40,.62),(.5,.40,.62)),mul=(1.25,1.3,1.35))
    P['billi']=shotpic(sc('B3',(.5,.40,.62),(.5,.40,.62),O('billi',.505,.555,.20,v=True,breathe=0,shadow=0,lit='B3',rimx=1.6)),mul=(1.25,1.3,1.35))
    P['dost']=shotpic(sc('P4',(.42,.55,.6),(.42,.55,.6),F('dostS',.44,.34,.42,dh=0,blink=0.),O('phone',.735,.86,.26,rot=.7,breathe=0,shadow=0),blur=4))
    sad=dict(sat=.45,mul=(.98,1.0,1.03))
    P['sadak']=shotpic(sc('P4',(.42,.55,.86),(.42,.55,.86),O('chhaya',.63,.690,.150,v=True,lit='shadow',shadow=.3,a=.95),O('chal',.235,1.02,.60,v=True)),cx=.5,**sad)
    P['imarat']=shotpic(sc('B4',(.60,.5,.84),(.60,.5,.84),O('chhaya',.855,.735,.42,v=True,lit='shadow',shadow=.3,a=.95),O('chal',.50,1.0,.62,v=True)),cx=.62,**sad)
    P['peeche']=shotpic(sc('B12',(.46,.42,.66),(.46,.42,.66),F('chhayaP',.655,.27,.50,dh=0,lit='shadow'),F('shant',.44,.47,.50,dh=0,blink=0.,lit='B12'),blur=3,dim=.85),sat=.4,mul=(1.02,1.,1.))
    room=lambda *it:sc('B1',(.60,.42,.62),(.60,.42,.62),*it,blur=3,dim=.8)
    ar=F('shant',.42,.56,.50,dh=0,blink=0.,lit='B1');aa=lambda d:F('aaravM',.68,.34,.42,dh=0,dark=d,lit='B1',blink=0.)
    P['self0']=shotpic(room(ar),sat=.5);P['self1']=shotpic(room(aa(.30),ar),sat=.5)
    P['self2']=shotpic(room(F('chhayaP',.835,.20,.30,dh=0,lit='shadow',a=.93),aa(.30),ar),sat=.5)
    P['wall2']=shotpic(sc('B7',(.5,.48,.90),(.5,.48,.90),NISH(cam=1.,chashma=1.)),cx=.40,sat=.55,mul=(1.1,1.12,1.15))
    P['wall3']=shotpic(sc('B7',(.5,.46,.99),(.5,.5,.99),NISH(cam=1.,chashma=1.,teesra=1.)),cx=.56,sat=.55,mul=(1.1,1.12,1.15))
    P['st']=shotpic(sc('N1',(.52,.50,.90),(.52,.50,.90)),sat=.35,mul=(1.,1.03,1.08))
    P['st2']=shotpic(sc('N1',(.52,.52,.80),(.52,.52,.80),O('aaravF',.535,.745,.175,v=True,dark=.35,shadow=.5)),sat=.45,mul=(1.,1.03,1.08))
    old=sc('B7',(.50,.46,.62),(.50,.46,.62),NISH(cam=.0,chashma=.0),F('aarav',.185,.36,.30,dh=0,dark=.52,rimx=.5,lit='B7',blink=0.),GLOW(.18,.45,.16,.5,(-26,-24,-20),1.),F('jawan',.60,.30,.40,dh=0,blink=0.,lit='cut'),O('cam3',.60,.925,.30,breathe=0,shadow=0,lit='cut'),blur=1.5)
    P['old']=shotpic(old,cx=.46,sat=.0,mul=(.66,.88,1.06),con=1.05)
    oldb=sc('B7',(.50,.46,.62),(.50,.46,.62),NISH(cam=.0,chashma=.0),F('aarav',.185,.36,.30,dh=0,dark=.52,rimx=.5,lit='B7',blink=0.),GLOW(.18,.45,.16,.5,(-26,-24,-20),1.),F('boodha',.60,.30,.43,dh=0,blink=0.,lit='cut'),O('cam3',.60,.925,.30,breathe=0,shadow=0,lit='cut'),blur=1.5)
    P['oldb']=shotpic(oldb,cx=.46,sat=.0,mul=(.66,.88,1.06),con=1.05)
    P['dwar']=shotpic(sc('B8',(.5,.55,.70),(.5,.55,.70)),sat=.6,mul=(1.25,1.3,1.35))
    k=np.zeros((1040,1500,3),f32)+f32([16,14,15])+np.random.default_rng(1).normal(0,3,(1040,1500,1));P['kaala']=np.clip(k,0,255)
    P['click']=shotpic(sc('B4',(.45,.55,.75),(.45,.55,.75),O('chal',.45,.93,.55,v=True)),**sad)
    return {k:v.astype(np.uint8) for k,v in P.items()}
if not os.path.exists(D+'pix.npz'):np.savez(D+'pix.npz',**_mk())
_q=np.load(D+'pix.npz');PIX.update({k:_q[k].astype(f32) for k in _q.files})
if __name__=='__main__':
    L=[]
    for k in PIX:i=cv2.resize(np.clip(PIX[k],0,255).astype(np.uint8),(480,333),interpolation=cv2.INTER_AREA);cv2.putText(i,k,(6,20),0,.6,(0,255,255),2);L.append(i)
    while len(L)%4:L.append(L[0]*0)
    cv2.imwrite('/tmp/p.jpg',np.vstack([np.hstack(L[i:i+4]) for i in range(0,len(L),4)]))
