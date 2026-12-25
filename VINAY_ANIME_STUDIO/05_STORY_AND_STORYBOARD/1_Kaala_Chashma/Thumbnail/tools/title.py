import sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt as edt
S=3; W,H=1280,720; FAT=3
def line_mask(font,text,x,y,w,h,track=0):
    """text drawn to fill the box x,y,w,h (final px), returns mask at S scale"""
    f=ImageFont.truetype(font,600)
    adv=0; pos=[]
    for i,c in enumerate(text):
        pos.append(adv); adv+=f.getlength(text[i:i+2])-f.getlength(text[i+1:i+2]) if i+1<len(text) else f.getlength(c); adv+=track
    im=Image.new('L',(int(adv)+400,1000),0); d=ImageDraw.Draw(im)
    for p,c in zip(pos,text): 
        t=Image.new('L',im.size,0); ImageDraw.Draw(t).text((200+p,150),c,font=f,fill=255); im=Image.fromarray(np.maximum(np.array(im),np.array(t)))
    im=im.crop(im.getbbox()).resize((w*S,h*S),Image.LANCZOS)
    M=Image.new('L',(W*S,H*S),0); M.paste(im,(x*S,y*S)); M=Image.fromarray(cv2.GaussianBlur(cv2.dilate(np.array(M),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*FAT*S//2+1,2*FAT*S//2+1))),(0,0),.8)); return np.array(M).astype(np.float32)/255
def grad(t,stops):
    xs=[s[0] for s in stops]; c=np.array([s[1] for s in stops],float)
    return np.stack([np.interp(t,xs,c[:,k]) for k in range(3)],-1)
GOLD=[(0,(255,250,205)),(.22,(255,226,96)),(.50,(255,196,28)),(.56,(236,142,10)),(.66,(246,160,14)),(.88,(255,208,60)),(1,(255,234,130))]
def render(bg,lines):
    """bg float RGB 0..1 HxW at final size"""
    out=cv2.resize(bg,(W*S,H*S),interpolation=cv2.INTER_CUBIC)
    allm=np.zeros((H*S,W*S),np.float32); col=np.zeros((H*S,W*S,3),np.float32)
    for (m,x,y,w,h) in lines:
        yy=(np.arange(H*S)/S-y)/h; g=grad(np.clip(yy,0,1),GOLD)/255
        col=np.where((m>0)[...,None],g[:,None,:],col); allm=np.maximum(allm,m)
    d=edt(allm>.5)
    # bevel
    b=np.clip(d/(5.0*S),0,1); b=cv2.GaussianBlur(b.astype(np.float32),(0,0),1.2*S)
    gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=5); gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=5)
    l=(-gx*.6-gy*.9); l=l/ (np.abs(l).max()+1e-6)
    rng=np.random.default_rng(4)
    n=cv2.GaussianBlur(rng.random((H*S,W*S)).astype(np.float32),(0,0),2.2*S); n=(n-n.mean())/n.std()
    col=col*(1+0.018*np.clip(n,-2,2))[...,None]
    hi=np.clip(l,0,1)[...,None]; lo=np.clip(-l,0,1)[...,None]
    col=col+(np.array([1,.98,.82])-col)*np.clip(hi*1.5,0,.95); col=col*(1-np.clip(lo*1.25,0,.72)); col=np.clip(col,0,1)
    out_d=edt(allm<=.5)
    aa=lambda dist,r: np.clip((r*S-dist)/1.5+.5,0,1).astype(np.float32)
    # glow behind
    halo=cv2.GaussianBlur(aa(out_d,10),(0,0),26*S); halo2=cv2.GaussianBlur(aa(out_d,9),(0,0),9*S)
    dark=cv2.GaussianBlur(aa(out_d,26),(0,0),30*S)
    out=out*(1-.62*dark[...,None])
    out=1-(1-out)*(1-np.clip(halo[...,None]*np.array([1.,.50,.06])*.62,0,1))
    out=1-(1-out)*(1-np.clip(halo2[...,None]*np.array([1.,.62,.12])*.80,0,1))
    # extrusion + outline
    ext=np.zeros_like(allm); o=aa(out_d,7)
    for k in range(0,9*S+1,2):
        ext=np.maximum(ext,np.roll(np.roll(o,k,0),-k//3,1))
    out=out*(1-ext[...,None])+np.array([.055,.022,.012])*ext[...,None]
    ex2=np.zeros_like(allm); o2=aa(out_d,1.5)
    for k in range(0,6*S+1,2): ex2=np.maximum(ex2,np.roll(np.roll(o2,k,0),-k//3,1))
    out=out*(1-ex2[...,None])+np.array([.40,.17,.02])*ex2[...,None]
    out=out*(1-allm[...,None])+col*allm[...,None]
    return cv2.resize(np.clip(out,0,1).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)
def comp(bgpath,font,boxes,outp,crop=.885):
    b=np.array(Image.open(bgpath).convert('RGB')).astype(np.float32)/255
    h,w=b.shape[:2]; cw,ch=int(w*crop),int(h*crop)
    b=cv2.resize(b[:ch,:cw],(W,H),interpolation=cv2.INTER_AREA if cw>W else cv2.INTER_LANCZOS4)
    ls=[(line_mask(font,t,x,y,ww,hh,tr),x,y,ww,hh) for t,x,y,ww,hh,tr in boxes]
    r=render(np.clip(b,0,1),ls); Image.fromarray((r*255+.5).astype(np.uint8)).save(outp)
if __name__=='__main__':
    for f in ['Rakkas-Regular','NewRocker-Regular','Almendra-Bold','YatraOne-Regular']:
        comp('art_v1_1280.jpg',f'fonts/{f}.ttf',[("KAALA",50,70,560,200,14),("CHASHMA",50,305,640,175,10)],f'try_{f}.png')
    ims=[Image.open(f'try_{f}.png').resize((960,540)) for f in ['Rakkas-Regular','NewRocker-Regular','Almendra-Bold','YatraOne-Regular']]
    s=Image.new('RGB',(1920,1080)); [s.paste(i,((k%2)*960,(k//2)*540)) for k,i in enumerate(ims)]; s.save('tries.jpg',quality=88)
