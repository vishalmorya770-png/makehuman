import cv2,numpy as np,eng,masks as M,shutil,time
from eng import *
for n in (1,2,3,9):
    import os
    if not os.path.exists(f'u/{n}_orig.jpg'): shutil.copy(f'u/{n}.jpg',f'u/{n}_orig.jpg'); cv2.imwrite(f'u/{n}.jpg',cv2.imread(f'u/{n}_c.png'),[1,96])
T=[]
def show(p,*ms):
    o=p.im.astype(f32)*.45
    for m,c in zip(ms,[(0,0,255),(0,255,0),(255,60,0),(0,220,255)]): o=o*(1-m[...,None]*.55)+f32(c)*m[...,None]*.55
    T.append(cv2.resize(o.clip(0,255).astype(np.uint8),(640,360),interpolation=cv2.INTER_AREA))
t=time.time()
p=Pic(2); fg=M.person(p,.42,join=True); cam=M.sam(p,'cam',[(.315,.37),(.35,.47)],[(.50,.4),(.27,.45),(.42,.55)],(.295,.32,.51,.58)); show(p,fg,cam)
arm=M.sam(p,'armL',[(.46,.62),(.60,.92),(.43,.53)],[(.62,.75),(.5,.9),(.35,.47)],(.36,.46,.66,1.)); 
armr=M.sam(p,'armR',[(.27,.5),(.25,.7),(.27,.37)],[(.35,.47),(.4,.8)],(.2,.31,.37,.95)); show(p,arm,armr)
p=Pic(9); fg=M.person(p); cam=M.sam(p,'cam',[(.37,.76),(.36,.78),(.37,.70)],[(.5,.8),(.43,.79)],(.32,.66,.46,.86)); arm=M.sam(p,'armL',[(.5,.83),(.42,.80),(.62,.88)],[(.37,.77),(.55,.65)],(.38,.70,.70,.97)); show(p,fg,cam,arm)
p=Pic(7); fg=M.sam(p,'fg',[(.85,.2),(.93,.45),(.9,.85),(.78,.85),(.7,.1)],[(.5,.4),(.68,.7),(.4,.9)],(.64,0,1.,1.)); ph=M.sam(p,'photo',[(.345,.3),(.4,.5),(.56,.3)],[(.33,.9),(.65,.83)],(.29,.17,.645,.84)); hl=M.sam(p,'handL',[(.29,.75),(.35,.71)],[(.45,.6),(.45,.74)],(.23,.63,.45,1.)); hr=M.sam(p,'handR',[(.68,.78),(.62,.66)],[(.5,.6),(.85,.8)],(.58,.51,.78,.98)); show(p,fg,ph,hl,hr)
p=Pic(8); a=M.sam(p,'fg',[(.05,.3),(.1,.1),(.22,.75),(.05,.9),(.15,.55)],[(.42,.6),(.36,.9),(.3,.3)],(0,0,.335,1.)); ar=M.sam(p,'ar',[(.42,.63),(.38,.85),(.48,.85),(.42,.42)],[(.1,.4),(.2,.8),(.65,.6)],(.27,.15,.64,1.)); show(p,a,ar)
p=Pic(4); a=M.person(p,.42); hood=M.sam(p,'hood',[(.3,.75),(.5,.75),(.2,.8)],[(.4,.3),(.65,.95)],(.09,.53,.71,1.)); show(p,a,hood)
print(time.time()-t); T+=[np.zeros((360,640,3),np.uint8)]*((-len(T))%3); cv2.imwrite('a.jpg',np.vstack([np.hstack(T[i:i+3]) for i in range(0,len(T),3)]))
