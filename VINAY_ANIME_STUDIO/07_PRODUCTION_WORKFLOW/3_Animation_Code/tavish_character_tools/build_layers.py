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
comp=np.full((N,N,3),bg,np.float32);meta={}
for i,(g,_) in enumerate(G):
    m=(own==i)
    v=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)[...,None]
    c=np.where(m[...,None],OC,col[g]*(1-v)+OC*v)
    a=np.maximum(al[g],m.astype(np.float32));a=np.where(m|(bgm>0)|(band>0),np.minimum(a,matte),a)
    im=np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8)
    ys,xs=np.where(a>.02);b=(xs.min(),ys.min(),xs.max()+1,ys.max()+1);meta[g]=[int(x) for x in b]
    cv2.imwrite(OUT+f'{i:02d}_{g}.png',im[b[1]:b[3],b[0]:b[2]],[cv2.IMWRITE_PNG_COMPRESSION,3])
    comp=comp*(1-a[...,None])+c*a[...,None]
import json;json.dump({'canvas':N,'order':[g for g,_ in G],'boxes':meta},open(OUT+'layers.json','w'),indent=1)
d=np.abs(comp-O).max(2);print('diff',d.mean(),(d>40).mean());cv2.imwrite('comp.png',comp.astype(np.uint8)[60:1100,1240:2280]);print(meta)
