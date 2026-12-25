from psd_tools import PSDImage
from PIL import Image
import numpy as np,cv2,os
D='/mnt/project-files/character01-tavish/';OUT=D+'layers/';os.makedirs(OUT,exist_ok=True)
p=PSDImage.open('/tmp/st/dl/t.psd');N=3520
L={l.name:(l.topil().convert('RGBA'),l.bbox[:2]) for l in p.descendants() if not l.is_group()}
def full(ns):
    f=Image.new('RGBA',p.size)
    for n in ns:
        g=Image.new('RGBA',p.size);im,o=L[n];g.paste(im,o);f.alpha_composite(g)
    return np.asarray(f)
eyes=[a+'-'+b for a in('eyewhite','irides','eyelash','eyebrow') for b in 'rl']
G=[('back_hair',['back hair']),('trousers',['legwear']),('sash',['bottomwear']),('arm_right',['handwear-r']),('arm_left',['handwear-l']),('jacket_shirt',['topwear']),('neck',['neck']),('ears',['ears-r','ears-l']),('face',['face','nose','mouth']+eyes),('front_hair',['front hair'])]
b4=cv2.imread(D+'15_front_waist_4x.png');bg=b4[40:400,40:400].reshape(-1,3).mean(0)
O=np.full((N,N,3),bg,np.uint8);O[:,672:672+2176]=b4
# outer matte
lum=O.astype(np.float32).mean(2);bl=bg.mean()
solid=(np.abs(O.astype(np.int16)-bg.astype(np.int16)).max(2)>38).astype(np.uint8)
ff=np.zeros((N+2,N+2),np.uint8);s=solid.copy()
for q in((5,5),(N-5,5)):cv2.floodFill(s,ff,q,2)
bgm=(s==2).astype(np.uint8)
# enclosed grey gaps between arm/body and in the hands
n,lab,st,_=cv2.connectedComponentsWithStats((s==0).astype(np.uint8))
A7=np.zeros((768,768),np.float32)
for g,ns in G:A7=np.maximum(A7,full(ns)[...,3]/255.)
AU=cv2.resize(A7,(N,N),interpolation=cv2.INTER_LINEAR)
for i in range(1,n):
    if st[i,4]>150:
        m=lab==i
        if AU[m].mean()<.45:bgm[m]=1
band=cv2.dilate(bgm,np.ones((9,9),np.uint8))
soft=np.clip((bl-8-lum)/(bl-8-45),0,1)
matte=np.where(bgm>0,0,np.where(band>0,soft,1)).astype(np.float32)
# un-mix grey from edge pixels
mm=np.clip(matte,.15,1)[...,None];OC=np.where((matte[...,None]<1)&(matte[...,None]>0),np.clip((O-bg*(1-mm))/mm,0,255),O).astype(np.uint8)
al={};col={}
for g,ns in G:
    f=full(ns);a=f[...,3].astype(np.float32)/255
    # bleed colour outwards so that resizing leaves no dark rim
    rgb=f[...,2::-1].copy();hole=(a<.5).astype(np.uint8)
    near=(cv2.dilate(1-hole,np.ones((9,9),np.uint8))&hole)
    rgb=cv2.inpaint(rgb,near,3,cv2.INPAINT_TELEA)
    al[g]=np.clip((cv2.resize(a,(N,N),interpolation=cv2.INTER_CUBIC)-.5)*3+.5,0,1);col[g]=cv2.resize(rgb,(N,N),interpolation=cv2.INTER_CUBIC)
own=np.full((N,N),-1,np.int8)
for i,(g,_) in enumerate(G):own[al[g]>.5]=i
# character pixels nobody claimed go to the nearest layer
lost=((own<0)&(matte>0.02))
from scipy.ndimage import distance_transform_edt
idx=distance_transform_edt(own<0,return_distances=False,return_indices=True)
own=np.where(lost,own[idx[0],idx[1]],own)

hf=cv2.cvtColor(OC,cv2.COLOR_BGR2HSV);R=OC[...,2].astype(int);Bc=OC[...,0].astype(int);lumi=OC.mean(2)
ix={g:i for i,(g,_) in enumerate(G)}
skin=(R>140)&(R-Bc>35);dark=lumi<105
# features that must stay on the face
fe=np.zeros((N,N),np.uint8)
def P(q):cv2.fillPoly(fe,[(np.array(q)+[1240,60]).astype(np.int32)],1)
P([(318,396),(398,399),(398,404),(430,407),(430,400),(446,406),(462,436),(450,470),(445,512),(318,512),(300,455)]);P([(526,406),(620,392),(622,399),(648,396),(650,388),(694,386),(690,440),(662,508),(550,505)]);
fh=own==ix['front_hair'];fc=own==ix['face']
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31))
near=cv2.dilate(fh.astype(np.uint8),k)>0
own[fc&near&dark&(fe==0)&(np.arange(N)[:,None]<620)]=ix['front_hair']
own[(own==ix['front_hair'])&skin&(al['face']>.3)]=ix['face']
own[(own==ix['front_hair'])&skin&(al['ears']>.3)]=ix['ears']
own[(own==ix['back_hair'])&skin&(al['ears']>.02)]=ix['ears']
ne=cv2.dilate(((own==ix['front_hair'])|(own==ix['back_hair'])).astype(np.uint8),k)>0
# hidden face: skin only, no smeared eyes
f=full(['face']);rgb=f[...,2::-1].copy();a=f[...,3]/255.
hole=(a<.5).astype(np.uint8);rgb=cv2.inpaint(rgb,(cv2.dilate(1-hole,np.ones((9,9),np.uint8))&hole),3,cv2.INPAINT_TELEA)
col['face']=cv2.resize(rgb,(N,N),interpolation=cv2.INTER_CUBIC)
for i,(g,_) in enumerate(G):
    m=own==i
    if g=='front_hair': # drop unowned skin-coloured fringe
        a=al[g]*(cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8)))
        a=np.minimum(a,cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0)*1.6);a=np.where(m,1,a)
        a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.9);c=OC.copy()
        # take the colour at the rim from inside the hair
        ins=cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8));I2=distance_transform_edt(ins==0,return_distances=False,return_indices=True);c=c[I2[0],I2[1]]
        a=np.where((bgm>0)|(band>0),np.minimum(a,matte),a)
    else:
        v=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)[...,None]
        c=np.where(m[...,None],OC,col[g]*(1-v)+OC*v) if g!='face' else np.where(m[...,None],OC,col[g])
        if g=='face':
            q=np.s_[280:880,1480:2010];hm=((own==ix['front_hair'])&(al['face']>.5))[q].astype(np.uint8);e=np.ones((9,9),np.uint8)
            bd=(cv2.dilate(hm,e)&cv2.dilate(m[q].astype(np.uint8),np.ones((7,7),np.uint8)));bd=(bd&~((fe[q]>0)&dark[q])).astype(np.uint8)
            c=np.clip(c,0,255).astype(np.uint8).copy();c[q]=cv2.inpaint(c[q].copy(),bd,4,cv2.INPAINT_TELEA)
        a=np.maximum(al[g],m.astype(np.float32));a=np.where(m|(bgm>0)|(band>0),np.minimum(a,matte),a)
    if g in('back_hair','front_hair'):
        bad=(m&skin).astype(np.uint8)
        if bad.any():
            bad=cv2.dilate(bad,np.ones((5,5),np.uint8));yy,xx=np.where(bad);s_=np.s_[yy.min()-20:yy.max()+20,xx.min()-20:xx.max()+20]
            c=np.clip(c,0,255).astype(np.uint8).copy();c[s_]=cv2.inpaint(c[s_].copy(),bad[s_].copy(),4,cv2.INPAINT_TELEA)
        gap=m&(lumi>140)&~skin;a=np.where(gap,0,a)
    np.save(f'/tmp/an/L_{g}.npy',np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8))
np.save('/tmp/an/own.npy',own)
x0,y0,x1,y1=1300,0,2160,900
t=lambda g:np.load(f'/tmp/an/L_{g}.npy')[y0:y1,x0:x1].astype(float)
q=[]
for g in('front_hair','face','back_hair','ears'):
    z=t(g);q.append(z[...,:3]*z[...,3:]/255+np.array([90,170,90])*(1-z[...,3:]/255))
cv2.imwrite('/tmp/an/chk.png',cv2.resize(np.vstack([np.hstack(q[:2]),np.hstack(q[2:])]),None,fx=.85,fy=.85,interpolation=cv2.INTER_AREA))
