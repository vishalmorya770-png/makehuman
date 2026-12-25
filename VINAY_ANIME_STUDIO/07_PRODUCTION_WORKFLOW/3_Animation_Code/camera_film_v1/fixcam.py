import cv2,numpy as np,os,sys,shutil,glob
sys.path.insert(0,'/home/user/film'); from auto import *; import prep
def keep(g):
    if not os.path.exists(f'u0/{g}.jpg'): shutil.copy(f'u/{g}.jpg',f'u0/{g}.jpg')
    return cv2.resize(cv2.imread(f'u0/{g}.jpg'),(W,H))
def out(g,o):
    for f in glob.glob(f'c/{g}_*')+[f'c/{g}.npz',f'c/{g}.tag']:
        if os.path.exists(f) and not f.endswith('_m.npz'): os.remove(f)
    cv2.imwrite(f'u/{g}.jpg',np.clip(o,0,255).astype(np.uint8),[1,96])
p32=Pic(32); m32=ss(.41,.49,p32.d); X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H); m32=M.clean((m32*(X>.19)*(X<.722)*(Y>.05)).astype(f32)); Bx=(.205,.089,.718,.945)
def back(g,pts,neg,box,quad,col,per):
    im=keep(g); cv2.imwrite(f'u/{g}.jpg',im,[1,96]); p=Pic(g); p.src=g; c=M.clean(prep.Sam(im)(pts,neg,box)[0]); P_=fgmask(p,per); hole=cv2.dilate((c>.3).astype(np.uint8),np.ones((13,13),np.uint8)); hole=(hole*(1-((P_>.5)&(c<.3)).astype(np.uint8))).astype(f32); o=prep.lama(im,cv2.dilate(hole,np.ones((3,3),np.uint8)))
    x0,y0,x1,y1=Bx; T=cv2.getPerspectiveTransform(f32([[x0*W,y0*H],[x1*W,y0*H],[x1*W,y1*H],[x0*W,y1*H]]),f32(quad)*[W,H]) if False else cv2.getPerspectiveTransform(f32([[x0*W,y0*H],[x1*W,y0*H],[x1*W,y1*H],[x0*W,y1*H]]),(f32(quad)*f32([W,H])).astype(f32))
    k=.25; sm=cv2.GaussianBlur(p32.im,(0,0),2.); w=cv2.warpPerspective(sm,T,(W,H),flags=cv2.INTER_AREA).astype(f32)*f32(col); a=cv2.warpPerspective(cv2.GaussianBlur(m32,(0,0),2.),T,(W,H),flags=cv2.INTER_AREA); ln=np.clip(cv2.dilate((a>.5).astype(f32),np.ones((5,5),np.uint8))-(a>.5),0,1); ln=cv2.GaussianBlur(ln,(0,0),.8)[...,None]
    o=o*(1-a[...,None])+w*a[...,None]; o=o*(1-ln*.85)+f32([26,22,24])*ln*.85
    fr=((P_>.5)&(cv2.dilate((c>.4).astype(np.uint8),np.ones((3,3),np.uint8))==0)).astype(f32); fr=cv2.GaussianBlur(cv2.morphologyEx(fr,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)),(0,0),.8)[...,None]; o=o*(1-fr)+im*fr; out(g,o); return o
if len(sys.argv)<2:
    a=back(64,[(.485,.35),(.50,.42),(.455,.35),(.48,.32)],[(.44,.47),(.56,.36),(.53,.50)],(.43,.30,.545,.47),[(.452,.302),(.540,.306),(.538,.462),(.456,.458)],(.92,.90,.86),'P')
    b=back(73,[(.41,.375),(.41,.33),(.43,.32)],[(.455,.36),(.385,.35),(.44,.43)],(.38,.30,.46,.43),[(.386,.305),(.452,.305),(.450,.425),(.386,.422)],(1.12,1.06,.98),'S')
# 217: mez par sahi silver camera (140 se)
im=keep(217); cv2.imwrite('u/217.jpg',im,[1,96]); c=M.clean(prep.Sam(im)([(.215,.53),(.23,.50),(.20,.55),(.24,.54)],[(.30,.55),(.16,.6)],(.17,.44,.27,.61))[0]); hole=cv2.dilate((c>.3).astype(np.uint8),np.ones((25,25),np.uint8)).astype(f32); o=prep.lama(im,hole)
q=Pic(140); qc=M.clean(prep.Sam(q.im)([(.69,.68),(.665,.71),(.72,.65),(.74,.70)],[(.80,.75),(.6,.7),(.70,.85)],(.625,.59,.765,.79))[0]); _ct=np.vstack(cv2.findContours((qc>.5).astype(np.uint8),0,1)[0]); _h=np.zeros((H,W),np.uint8); cv2.fillPoly(_h,[cv2.convexHull(_ct)],1); qc=_h.astype(f32); k=.80; ax=f32([[k,0,.218*W-.695*W*k],[0,k,.578*H-.782*H*k]]); w=cv2.warpAffine(q.im,ax,(W,H),flags=cv2.INTER_AREA).astype(f32)*f32([.90,.84,.80]); a_=cv2.warpAffine(cv2.GaussianBlur(qc,(0,0),.8),ax,(W,H)); sh=np.roll(cv2.GaussianBlur(a_,(0,0),10),(8,16),(0,1)); o=o*(1-.45*np.clip(sh-a_,0,1))[...,None]; o=o*(1-a_[...,None])+w*a_[...,None]; out(217,o)
z=lambda im,x0,y0,x1,y1:cv2.resize(im[int(y0*H):int(y1*H),int(x0*W):int(x1*W)].astype(np.uint8),(640,480),interpolation=cv2.INTER_CUBIC)
cv2.imwrite('a.jpg',z(o,.10,.35,.36,.70))
