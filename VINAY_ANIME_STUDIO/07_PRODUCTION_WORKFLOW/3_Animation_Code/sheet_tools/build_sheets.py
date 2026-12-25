import numpy as np, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/'
def f(s,w='Medium'): return ImageFont.truetype(F+f'Inter-{w}.otf',s)
BG=(222,222,221); INK=(38,38,42); SUB=(98,98,104); LINE=(186,186,186)
P='/mnt/project-files/VINAY_ANIME_STUDIO/03_PROJECT_003_CAMERA/'
PACK=__import__('glob').glob('../pack/*/')[0]
def paste(c,im,xy,feather=22):
    """paste a picture so its own grey background melts into the sheet"""
    im=im.convert('RGB'); a=np.asarray(im).astype(float)
    e=np.concatenate([a[:6].reshape(-1,3),a[:, :6].reshape(-1,3),a[:,-6:].reshape(-1,3)]); a=a+(np.array(BG)-np.median(e,0))
    im=Image.fromarray(a.clip(0,255).astype('uint8'))
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rectangle([feather,feather,im.width-feather,im.height-feather],fill=255)
    c.paste(im,xy,m.filter(ImageFilter.GaussianBlur(feather/2.2)))
def head(d,W,t,s):
    d.text((60,40),t,font=f(54,'Bold'),fill=INK); d.text((62,108),s,font=f(27),fill=SUB)
    d.text((W-60,52),'VINAY ANIME STUDIO  ·  PROJECT 003',font=f(24,'SemiBold'),fill=SUB,anchor='ra')
    d.text((W-60,88),'WAITING FOR APPROVAL',font=f(24,'Bold'),fill=(160,82,20),anchor='ra')
def wrap(d,t,font,w):
    out=[];l=''
    for x in t.split():
        if d.textlength((l+' '+x).strip(),font=font)<=w: l=(l+' '+x).strip()
        else: out.append(l); l=x
    return out+[l]
def turnaround():
    W,H=2680,1470; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    top,bot=208,208+1107
    for i,(k,l,s) in enumerate([('A1','FRONT',''),('A2','BACK',''),(A3,'LEFT SIDE','90°'),(A4,'RIGHT SIDE','90°')]):
        im=Image.open(k+'.png').convert('RGB'); a=np.asarray(im).astype(int); m=np.abs(a-a[5,5]).max(-1)>26; m[1080:1175,670:755]=0
        ys=np.where(m.sum(1)>3)[0]; xs=np.where(m.sum(0)>3)[0]; cx=(xs[0]+xs[-1])//2
        s=1107/(ys[-1]-ys[0]); im=im.resize((round(im.width*s),round(im.height*s)),3)
        x0=int(cx*s)-225; y0=int(ys[0]*s)-40; cr=im.crop((x0,y0,x0+450,y0+1190))
        X=40+i*470; paste(c,cr,(X,top-40)); d.text((X+225,bot+44),l,font=f(30,'Bold'),fill=INK,anchor='ma')
        if s!='' : d.text((X+225,bot+82),'90 degree view' if i>1 else ('Master reference' if i==0 else 'Direct from behind'),font=f(23),fill=SUB,anchor='ma')
    for y,t in [(top,'top of hair'),(top+182,'chin'),(top+565,'waist'),(bot,'ground')]:
        for x in range(30,1930,22): d.line([(x,y),(x+7,y)],fill=(150,150,152),width=1)
    head(d,W,'ARYAN','Character reference sheet  ·  18 years  ·  5\'8"  ·  lean build')
    x=1975; y=205
    def blk(t,ls,y):
        d.text((x,y),t,font=f(26,'Bold'),fill=INK); y+=38
        for l in ls:
            for k,q in enumerate(wrap(d,l,f(23),640)): d.text((x+(0 if k==0 else 0),y),q,font=f(23),fill=(70,70,76)); y+=31
            y+=5
        return y+20
    y=blk('Never change',['Chocolate-brown wavy hair, side part, covers the tops of the ears','Thick eyebrows, amber-hazel eyes','Tiny mole under his LEFT eye (right side of a front picture)','Blue denim overshirt, sleeves rolled, over a light-grey hoodie','Khaki cargo trousers, one pocket on each thigh','Brown high-top canvas shoes, off-white soles','Plain brown leather bag on his LEFT hip, strap from his RIGHT shoulder'],y)
    y=blk('Left and right check',['Left side view: mole and bag visible','Right side view: no mole, bag hidden, strap on the near shoulder','Back view: bag on the left of the picture'],y)
    d.text((x,y),'Colours',font=f(26,'Bold'),fill=INK); y+=44
    for i,(n,h) in enumerate(PAL):
        X=x+(i%2)*325; Y=y+(i//2)*78
        d.rounded_rectangle([X,Y,X+58,Y+58],8,fill=h,outline=(120,120,120)); d.text((X+72,Y+4),n,font=f(22,'SemiBold'),fill=INK); d.text((X+72,Y+32),h,font=f(21),fill=SUB)
    return c
PAL=[('Hair','#4F3C30'),('Skin','#E1AE86'),('Overshirt','#53687F'),('Hoodie','#BFBCB6'),('Trousers','#BBA586'),('Bag, strap','#82563E'),('Shoes','#5E4B40'),('Soles','#DCD0BA')]
def expr():
    W,H=2000,1480; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    im=Image.open('A5.png').resize((1872,1248),3)
    L=['1  CALM','2  HAPPY','3  CURIOUS','4  SAD','5  FRIGHTENED','6  DETERMINED']
    c.paste(im,(64,180)); d.rectangle([64,180,1936,1428],outline=LINE,width=2)
    for i,l in enumerate(L):
        X=64+(i%3)*624+18; Y=180+(i//3)*624+16; w=d.textlength(l,font=f(25,'Bold'))
        d.rounded_rectangle([X,Y,X+w+28,Y+44],10,fill=(250,250,250)); d.text((X+14,Y+22),l,font=f(25,'Bold'),fill=INK,anchor='lm')
    head(d,W,'ARYAN  ·  EXPRESSIONS','Same face, same position. Only eyebrows, eyes and mouth change')
    return c
def poses(files,labels,title='ARYAN  \u00b7  BODY POSES'):
    n=len(files); W,H=1700,190+n*900; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c); q=1.25
    for r,k in enumerate(files):
        im=Image.open(k+'.png').convert('RGB').crop((60,30,1198,740)); im=im.resize((int(im.width*q),int(im.height*q)),3)
        X=(W-im.width)//2; y=165+r*900; paste(c,im,(X,y))
        for i,l in enumerate(labels[r]): d.text((X+(POSX[k][i]-60)*q,y+im.height-8),l,font=f(26,'Bold'),fill=INK,anchor='ma')
    head(d,W,title,'Face, clothes, bag side and camera match the reference sheets'); return c
POSX={'A6':(293,665,1050),'A7':(265,675,1096),'A7b':(265,675,1096)}
def camera():
    W,H=2680,2020; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    k=1.0
    a=Image.open('C1.png').crop((100,200,850,830)); paste(c,a,(120,190)); b=Image.open('C2.png').crop((180,200,930,830) if False else (180,200,870+60,830)); 
    b=b.crop((0,0,750,630)); bm=b; paste(c,bm,(1010,190))
    s=550/431; q=Image.open('C3.png').convert('RGB'); q=q.resize((round(1344*s),round(756*s)),3)
    y0=round(167*s)-38
    l=q.crop((round(150*s),y0,round(150*s)+640,y0+630)); r=q.crop((round(1190*s)-640,y0,round(1190*s),y0+630))
    paste(c,l,(100,960)); paste(c,r,(1080,960))
    for x,y,t,u in [(500,838,'FRONT','Lens is a rising sun over a horizon line'),(1340,838,'BACK','Eyepiece, one-hand dial, photo slot'),(420,1604,'SIDE, NO KEY','Lens points left'),(1400,1604,'SIDE, WITH KEY','Lens points right, key seen from its end')]:
        d.text((x,y),t,font=f(30,'Bold'),fill=INK,anchor='ma'); d.text((x,y+40),u,font=f(24),fill=SUB,anchor='ma')
    t=Image.open('C4_fixed.png'); A=t.crop((100,140,640,630)); B=t.crop((684,140,1224-34,630)); B=t.crop((684,140,1240,618))
    paste(c,A.resize((670,608),3),(1940,190)); paste(c,B.resize((690,593),3),(1940,905))
    d.text((2275,800),'ASLEEP',font=f(30,'Bold'),fill=INK,anchor='ma'); d.text((2275,838),'Normal state in almost every shot',font=f(24),fill=SUB,anchor='ma')
    d.text((2275,1515),'AWAKE',font=f(30,'Bold'),fill=(14,120,120),anchor='ma'); d.text((2275,1553),'Teal light only when it shows tomorrow',font=f(24),fill=SUB,anchor='ma')
    d.line([(1890,190),(1890,1650)],fill=LINE,width=2); d.line([(60,1712),(W-60,1712)],fill=LINE,width=2)
    cols=[('Shape to remember','One smooth low arch, round lens in the middle, crescent-moon key. It must read as this camera even as a black silhouette.'),
          ('Front','Sun rays only above the horizon line. Plain silver below it. One small round viewfinder above the lens.'),
          ('Key side','Front view: key on the LEFT of the picture. Back view: key on the RIGHT. Only one key.'),
          ('Back dial','One hand, 12 small ticks, no numbers. Its meaning is a story secret.'),
          ('Colours','Silver #9F9D97, rim #96938C, glass #17191C, awake light teal. No text or brand anywhere.')]
    for i,(h,t) in enumerate(cols):
        X=60+i*525; d.text((X,1745),h,font=f(26,'Bold'),fill=INK)
        for j,l in enumerate(wrap(d,t,f(23),480)): d.text((X,1786+j*32),l,font=f(23),fill=(70,70,76))
    head(d,W,'THE SILVER CAMERA','Supernatural artifact reference sheet  ·  about 14 cm wide, 13.5 cm tall, 7 cm deep plus lens'); return c
def lineup():
    W,H=1900,1330; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    it=[(PACK+'01_CHARACTERS/01_Tavish/1_Front_Side_Back/tavish_front_MASTER.png','TAVISH','The Three Golden Lines',69/69),(PACK+'01_CHARACTERS/02_Aarav/1_Front_Reference/aarav_front_MASTER.png','AARAV','Kaala Chashma',68.5/69),('A1.png','ARYAN','Project 003, new',68/69)]
    for i,(p,n,t,k) in enumerate(it):
        im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int); m=np.abs(a-a[5,5]).max(-1)>30; h=im.height; m[int(h*.86):int(h*.95),int(im.width*.8):]=0
        ys=np.where(m.sum(1)>3)[0]; xs=np.where(m.sum(0)>3)[0]; s=930*k/(ys[-1]-ys[0]); im=im.resize((round(im.width*s),round(im.height*s)),3)
        cx=int((xs[0]+xs[-1])/2*s); y1=int(ys[-1]*s)+30; cv=Image.new('RGB',(im.width+600,im.height+600),tuple(np.median(a.reshape(-1,3)[:im.width*4],0).astype(int))); cv.paste(im,(300,300)); cr=cv.crop((cx-255+300,y1-1000+300,cx+255+300,y1+300)); X=70+i*620; paste(c,cr,(X+60,185))
        d.text((X+315,1200),n,font=f(32,'Bold'),fill=INK,anchor='ma'); d.text((X+315,1242),t,font=f(24),fill=SUB,anchor='ma')
    head(d,W,'HERO LINE-UP','Hair colour, outfit colour and outline are different for each hero'); return c
if __name__=='__main__':
    A3,A4=(sys.argv[2],sys.argv[3]) if len(sys.argv)>3 else ('A3','A4')
    w=sys.argv[1]
    if w in('all','turn'): turnaround().save('S1.png')
    if w in('all','expr'): expr().save('S2.png')
    if w in('all','cam'): camera().save('S4.png')
    if w=='poses': poses(sys.argv[4].split(','),[['WALKING','TAKING A PHOTO','SHOCKED BY THE PHOTO'],['RUNNING, AFRAID','STUDYING THE CAMERA','LOOKING BACK, WORRIED']]).save('S3.png')
    if w in('all','line'): lineup().save('S5.png')
