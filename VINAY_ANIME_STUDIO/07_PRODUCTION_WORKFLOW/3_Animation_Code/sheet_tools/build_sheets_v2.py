# Builds the V2 sheets. V1 sheets are never touched.
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from build_sheets import f, wrap, paste, BG, INK, SUB, LINE
TEAL=(14,120,120)
def head2(d,W,t,s,note='V2  ·  FOR REVIEW'):
    d.text((60,44),t,font=f(58,'Bold'),fill=INK); d.text((62,118),s,font=f(29),fill=SUB)
    d.text((W-60,54),'VINAY ANIME STUDIO  ·  PROJECT 003',font=f(26,'SemiBold'),fill=SUB,anchor='ra')
    d.text((W-60,94),note,font=f(26,'Bold'),fill=(160,82,20),anchor='ra')
def sharp(src,upf,box,size):
    """4x enlarged part of an approved V1 picture. Colours and brushed-metal texture come from the V1 original."""
    a=Image.open(src).convert('RGB').crop(box); W,H=(box[2]-box[0])*4,(box[3]-box[1])*4
    u=Image.open(upf).convert('RGB').crop([v*4 for v in box]); l=a.resize((W,H),3)
    U=np.asarray(u).astype(float); L=np.asarray(l).astype(float); g=lambda i:np.asarray(i.filter(ImageFilter.GaussianBlur(28))).astype(float)
    o=.68*(U+g(l)-g(u))+.32*L
    return Image.fromarray(o.clip(0,255).astype('uint8')).resize(size,3)
def panel(c,d,im,x,y,t,lines,col=INK):
    w,h=im.size; m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w*2-1,h*2-1],36,fill=255)
    c.paste(im,(x,y),m.resize((w,h),3)); d.rounded_rectangle([x,y,x+w-1,y+h-1],18,outline=LINE,width=2)
    d.text((x+2,y+h+22),t,font=f(38,'Bold'),fill=col); Y=y+h+76
    for l in lines:
        for q in wrap(d,l,f(28),w-10): d.text((x+2,Y),q,font=f(28),fill=(64,64,70)); Y+=36
        Y+=8
    return Y
def closeups():
    W,H=2680,2420; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c); pw,ph=820,770; xs=[60,930,1800]; ys=[190,1270]
    def sq(cx,cy,w): h=w*ph/pw; return [round(cx-w/2),round(cy-h/2),round(cx-w/2)+w,round(cy-h/2)+round(h)]
    A=sharp('C1.png','UC1.png',sq(512,552,352),(pw,ph)); B=sharp('C2.png','UC2.png',sq(512,556,284),(pw,ph)); E=sharp('C2.png','UC2.png',sq(512,317,166),(pw,ph))
    hw=pw//2-8
    def half(cx,cy,w,s,u): h=w*ph/hw; b=[round(cx-w/2),round(cy-h/2)]; return sharp(s,u,b+[b[0]+w,b[1]+round(h)],(hw,ph))
    K=Image.new('RGB',(pw,ph),BG); K.paste(half(180,556,132,'C1.png','UC1.png'),(0,0)); K.paste(half(907,417,132,'C3.png','UC3.png'),(pw-hw,0)); kd=ImageDraw.Draw(K)
    for q,t in [(164,'Seen from the front'),(pw-hw//2,'Seen from its end')]:
        w=kd.textlength(t,font=f(26,'SemiBold')); kd.rounded_rectangle([q-w/2-16,24,q+w/2+16,68],12,fill=(250,250,250)); kd.text((q,46),t,font=f(26,'SemiBold'),fill=INK,anchor='mm')
    S=sharp('C4_fixed.png','UC4.png',[96,132,96+544,132+511],(pw,ph)); T=sharp('C4_fixed.png','UC4.png',[678,132,678+544,132+511],(pw,ph))
    panel(c,d,A,xs[0],ys[0],'1  FRONT LENS',['About 7 cm wide, half the width of the body. Three stepped silver rings, black inner barrel.','Black glass with a faint teal reflection. Thin dark sun rays only above the horizon line.'])
    panel(c,d,B,xs[1],ys[0],'2  BACK DIAL',['About 5.5 cm wide, on the horizon line. One dark hand, rests pointing straight up.','12 thin ticks. Never add numbers, letters or a second hand.'])
    panel(c,d,E,xs[2],ys[0],'3  EYEPIECE',['About 2 cm wide, at the top of the arch on the back. It sits exactly behind the front viewfinder.','Same black glass as the lens, one thick silver ring.'])
    panel(c,d,K,xs[0],ys[1],'4  SIDE KEY',['A crescent moon about 3 cm tall. From its end it looks like a slim upright bar.','Only one key. Front view: LEFT of the picture. Back view: RIGHT.'])
    panel(c,d,S,xs[1],ys[1],'5  SLEEPING',['Normal state in almost every shot. No light anywhere, rays and horizon line stay dark.'])
    panel(c,d,T,xs[2],ys[1],'6  AWAKE',['Only while it shows tomorrow. Teal light in the lens, viewfinder, rays and horizon line.','The light stays close to the metal: no smoke, sparks or beams.'],TEAL)
    d.line([(60,2334),(W-60,2334)],fill=LINE,width=2)
    d.text((60,2356),'Every panel is an enlarged part of the approved V1 pictures. The design is unchanged. Sizes are for a body 14 cm wide.',font=f(27),fill=SUB)
    head2(d,W,'THE SILVER CAMERA  ·  CLOSE-UPS','Six details that must stay the same in every shot'); return c
def expressions(new,unew,pick):
    """pick: {label:(src,upscaled,col,row,dx,dy,scale)}"""
    G=26; C=640; W=60*2+4*C+3*G; H=190+2*(C+92)+70; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    for i,(t,n,src,u,col,row) in enumerate(pick):
        im=sharp(src,u,[col*416,row*416,col*416+416,row*416+416 if row==0 else 832],(C,C))
        x=60+(i%4)*(C+G); y=190+(i//4)*(C+92); m=Image.new('L',(C*2,C*2),0); ImageDraw.Draw(m).rounded_rectangle([0,0,C*2-1,C*2-1],36,fill=255); c.paste(im,(x,y),m.resize((C,C),3))
        d.rounded_rectangle([x,y,x+C-1,y+C-1],18,outline=LINE,width=2); d.text((x+4,y+C+18),t,font=f(34,'Bold'),fill=INK)
        d.text((x+C-4,y+C+24),n,font=f(25),fill=SUB,anchor='ra')
    head2(d,W,'ARYAN  \u00b7  EXPRESSIONS','Same face, hair and clothes. Only eyebrows, eyes and mouth change'); return c
def poses(items,title='ARYAN  \u00b7  ACTION POSES',sub='Same face, clothes, bag side and camera as the approved V1 sheets'):
    """items: (label, note, png, scale to sheet pixels, extra x shift). Feet stand on one line."""
    colw=600; W=60*2+len(items)*colw; base=1390; H=1600; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    for i,(t,n,src,k,dx) in enumerate(items):
        im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(int); m=np.abs(a-np.median(a[:8].reshape(-1,3),0)).max(-1)>26
        m[int(im.height*.86):int(im.height*.96),int(im.width*.78):]&=False
        ys=np.where(m.sum(1)>3)[0]; xs=np.where(m.sum(0)>3)[0]; im=im.resize((round(im.width*k),round(im.height*k)),3)
        cx=(xs[0]+xs[-1])/2*k; y0=base-round(ys[-1]*k); x0=round(60+i*colw+colw/2-cx+dx); L=max(0,60+i*colw-20-x0); R=min(im.width,60+(i+1)*colw+20-x0)
        paste(c,im.crop((L,max(0,170-y0),R,min(im.height,H-150-y0))),(x0+L,max(y0,170)))
    for i,(t,n,*_) in enumerate(items):
        x=60+i*colw+colw/2; d.text((x,base+48),t,font=f(34,'Bold'),fill=INK,anchor='ma')
        for j,q in enumerate(wrap(d,n,f(25),colw-60)): d.text((x,base+98+j*32),q,font=f(25),fill=SUB,anchor='ma')
    head2(d,W,title,sub); return c
if __name__=='__main__':
    if 'cam' in sys.argv: closeups().save('S4_V2.png')
