"""saaf galat tasveerein sudharna aur naye crop banana (sab local)"""
import cv2,numpy as np,os,json,shutil,sys
sys.path.insert(0,'/home/user/film'); os.chdir('/home/user/film')
import eng; from eng import *; import masks as M, prep, clock as CK
from up import net,up
LMF=json.load(open('lm.json')); N=[None]
def keep(g):
    if not os.path.exists(f'u0/{g}.jpg'): shutil.copy(f'u/{g}.jpg',f'u0/{g}.jpg')
    return cv2.resize(cv2.imread(f'u0/{g}.jpg'),(W,H))
def save(g,im,wipe=True):
    cv2.imwrite(f'u/{g}.jpg',np.clip(im,0,255).astype(np.uint8),[1,96])
    if wipe:
        import glob
        for f in glob.glob(f'c/{g}.npz')+glob.glob(f'c/{g}_*')+glob.glob(f'c/{g}.tag')+glob.glob(f'c/{g}i*'):
            if not f.endswith('_m.npz') or g in FLIP: os.remove(f)
FLIP={23,149,3}
def crop(new,src,x0,y0,x1,y1,im=None):
    im=im if im is not None else cv2.imread(f'u/{src}.jpg'); h,w=im.shape[:2]; q=im[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]; q=cv2.resize(q,(480,270),interpolation=cv2.INTER_AREA)
    if N[0] is None: N[0]=net('realesrgan-x4plus-anime')
    save(new,up(N[0],q,T=240))
    if str(src) in LMF: LMF[str(new)]=[[[(p[0]-x0)/(x1-x0),(p[1]-y0)/(y1-y0),p[2]] for p in f] for f in LMF[str(src)] if x0-.05<np.mean([p[0] for p in f])<x1+.05 and y0-.1<np.mean([p[1] for p in f])<y1+.05]
    print('crop',new,flush=True)
def pic(g): 
    p=Pic(g); p.src=g; return p
def sat_tint(im,m,col,k): # m ke andar rang badalna, chamak wahi
    f=im.astype(f32); l=f.mean(2,keepdims=True); c=f32(col)/np.mean(col); t=l*c; return f*(1-m[...,None]*k)+t*m[...,None]*k
part=set(sys.argv[1].split(','))
if 'clock' in part:
    for g,(cx,cy,rx,ry,m) in {150:(534,234,86,87,47),152:(993,588,252,265,47),155:(1464,153,86,86,47),156:(1536,174,124,126,47),158:(1464,171,98,100,47),175:(519,255,70,72,47),178:(516,165,82,82,47),187:(474,159,82,82,47),193:(960,231,106,108,48),142:(1101,321,60,60,47)}.items():
        im=keep(g); CK.C['q']=(cx,cy,rx,ry); save(g,CK.clock(im,'q',11,m))
if 'flip' in part:
    for g in(23,149):
        save(g,keep(g)[:,::-1])
        if str(g) in LMF and not os.path.exists(f'u0/{g}.f'):
            LMF[str(g)]=[]; open(f'u0/{g}.f','w').write('1')
        q=np.load(f'c/{g}_m.npz') if os.path.exists(f'c/{g}_m.npz') else None
    # shot 3: Aryan ka hissa ulta karna taaki patti sahi kandhe par aaye
    im=keep(3); save(3,im); p=Pic(3); m=M.person(p); hole=cv2.dilate((m>.04).astype(np.uint8),np.ones((25,25),np.uint8)).astype(f32); bg=prep.lama(p.im,hole); xs=np.where((m>.5).any(0))[0]; c=(xs.min()+xs.max()); a=cv2.GaussianBlur(m,(0,0),1.); 
    A=f32([[-1,0,c],[0,1,0]]); f_=cv2.warpAffine(p.im,A,(W,H),borderMode=cv2.BORDER_REFLECT); a_=cv2.warpAffine(a,A,(W,H)); hair=a_*ss(0,1,(430-np.arange(H,dtype=f32)[:,None])/40)*(f_.mean(2)<95); hair=cv2.GaussianBlur(hair.astype(f32),(0,0),1.5); f2=sat_tint(f_,hair,(48,60,79),.75)*(1+.10*hair[...,None]); f2=f2*f32([1.,.97,.95]); o=bg*(1-a_[...,None])+f2*a_[...,None]; save(3,o)
if 'mole' in part:
    for g,x,y,r,add in((161,.558,.381,16,None),(223,.445,.444,16,(.612,.446,5))):
        im=keep(g); m=np.zeros((H,W),np.uint8); cv2.circle(m,(int(x*W),int(y*H)),r,255,-1); im=cv2.inpaint(im,m,5,cv2.INPAINT_TELEA)
        if add: cv2.circle(im,(int(add[0]*W*16),int(add[1]*H*16)),add[2]*16,(34,30,52),-1,cv2.LINE_AA,4)
        save(g,im)
    im=keep(155); p=pic(155); X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H); m=((p.d>.40)&(im.mean(2)<82)&(X<.48)&(Y<.56)).astype(f32); m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),(0,0),2.5); save(155,np.clip(sat_tint(im,m,(44,58,80),.8)*(1+.22*m[...,None]),0,255))
    im=keep(194); X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H); hs=im.astype(f32); m=((X>.40)&(X<.58)&(Y>.07)&(Y<.33)&(hs.mean(2)<110)).astype(f32)*(cv2.resize(np.load('c/194_m.npz')['p'].astype(f32)/255,(W,H))>.5); m=cv2.GaussianBlur(m,(0,0),2.5); save(194,sat_tint(im,m,(48,60,79),.5)*(1-.16*m[...,None]))
if 'crop1' in part:
    crop(1009,178,.20,.0,.76,.56); crop(1028,33,.42,0,.92,.5); crop(1040,26,.08,.08,.58,.58); crop(1063,104,.30,0,.88,.58); crop(1134,129,0,.05,.55,.60)
if 'crop2' in part:
    crop(1168,170,.58,.0,1.,.42); crop(1208,207,.32,.18,.68,.54); crop(1210,209,.0,.10,.50,.60)
    im=cv2.imread('u/65.jpg'); q=f32([[612,186],[1188,102],[1276,634],[700,730]]); w=1600; h=1500; r=cv2.warpPerspective(im,cv2.getPerspectiveTransform(q,f32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC); r=r[540:1440]; crop(1068,'x',0,0,1,1,r)
    im=cv2.imread('u/87.jpg'); q=f32([[147,92],[334,116],[265,304],[68,272]])*1920/900; r=cv2.warpPerspective(im,cv2.getPerspectiveTransform(q,f32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC); r=r[380:1280]; crop(1085,'x',0,0,1,1,r)
if '194' in part:
    im=keep(194); X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H); hs=im.astype(f32); m=((X>.40)&(X<.58)&(Y>.07)&(Y<.33)&(hs.mean(2)<110)).astype(f32)*(cv2.resize(np.load('c/194_m.npz')['p'].astype(f32)/255,(W,H))>.5); m=cv2.GaussianBlur(m.astype(f32),(0,0),2.); save(194,sat_tint(im,m,(48,60,79),.5)*(1-.16*m[...,None]))
if '1124' in part:
    crop(1124,'x',.07,.34,.61,.88,cv2.imread('log/b125.jpg'))
if 'comp' in part:
    p=pic(90); s,_=p.sam()([(.05,.64),(.15,.62),(.28,.66),(.42,.52),(.52,.46),(.50,.60),(.10,.72)],[(.7,.55),(.6,.8),(.3,.2)],(0,.38,.62,.96)); s=np.maximum(M.clean(s),0); cv2.imwrite('log/a90.png',s*255); hole=cv2.dilate((s>.05).astype(np.uint8),np.ones((41,41),np.uint8)).astype(f32); o=prep.lama(p.im,hole); save(1099,o)
    p=pic(125); q=np.load('c/125_m.npz')['p'].astype(f32)/255; m=cv2.resize(q,(W,H)); X=np.arange(W)[None]/W; hole=cv2.dilate((m>.1).astype(np.uint8),np.ones((61,61),np.uint8)).astype(f32); hole=np.maximum(hole,((X>.40)&(X<.56)&(np.arange(H)[:,None]>.30*H)&(np.arange(H)[:,None]<.70*H)&(m>-1)&False).astype(f32)); o=prep.lama(p.im,hole); cv2.imwrite('log/b125.jpg',o); crop(1124,'x',.07,.34,.61,.88,o)
json.dump(LMF,open(f'log/lm_{sys.argv[1].replace(",","_")}.json','w'))
