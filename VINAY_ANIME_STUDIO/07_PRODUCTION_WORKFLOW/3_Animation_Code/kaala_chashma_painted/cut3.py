"""Cut every figure out of the picture sheets -> sp/*.png (premultiplied BGRA) + face crops"""
import cv2,numpy as np,sys,os,json
sys.path.insert(0,'/tmp/k/src')
from cut import cut
from multiprocessing import Pool
os.makedirs('/tmp/k/sp',exist_ok=True)
SH={'C1':dict(n=['glcalm','glwow','glhands'],holes=[]),'C2':dict(n=['laugh','walkback','sit'],holes=[40,41]),'C3':dict(n=['rich','richcash','richdrive'],holes=[]),
'C4':dict(n=['angry','phone','lying'],holes=[33],sh=(3100,1900)),'C5':dict(n=['old','oldgive','oldeyes'],holes=[]),'C6':dict(n=['mom','momcough','mompray'],holes=[2,3,5,6,7,12,14]),
'C7':dict(n=['biz','biztalk','bizback'],holes=[14,15,16,23]),'C8':dict(n=['family','doc','doccry'],holes=[1823,8738,8750,2192],sh=(0,2500)),
'C9':dict(n=['man','bike','manshock','kid'],holes=[159,175,177,183,186,188,189,190,192,193,196,197,198,201,202]),'C12':dict(n=['broken','car','cash'],holes=[])}
def go(n):
    c=SH[n];im=cv2.imread(f'/tmp/k/u/{n}.png');bg,out,lab,_=cut(im,10 if n!='C8' else 6,holes=900)
    for i in c['holes']:out|=lab==i
    if 'sh' in c:  # painted floor shadow under a figure: neutral, a bit darker than the paper
        x0,y0=c['sh'];q=im.astype(np.int16);d=bg.astype(np.int16)-q;m=(np.ptp(q,2)<26)&(d.max(2)<75);m[:y0]=0;m[:,:x0]=0
        if n=='C8':m[:,1800:]=0
        k,l=cv2.connectedComponents((m|out).astype(np.uint8),connectivity=4);ok=np.unique(l[(cv2.dilate(out.astype(np.uint8),np.ones((3,3)))>0)&(m|out)]);out|=np.isin(l,ok[ok>0])&m
    a=cv2.erode((~out).astype(np.uint8)*255,cv2.getStructuringElement(2,(7,7)));a=cv2.GaussianBlur(a,(0,0),1.5)
    m,L,S,_=cv2.connectedComponentsWithStats((a>20).astype(np.uint8));B=sorted([i for i in range(1,m) if S[i,4]>60000],key=lambda i:S[i,0]+S[i,2]/2)
    res=[]
    if n=='C12':  # the broken glasses are several pieces
        g=[i for i in range(1,m) if S[i,0]+S[i,2]<1500 and S[i,4]>60];L=np.where(np.isin(L,g),9999,L);B=[9999]+B[2:]
    for nm,i in zip(c['n'],B):
        M=L==i;ys,xs=np.where(M.any(1))[0],np.where(M.any(0))[0];x,y,X,Y=xs[0],ys[0],xs[-1]+1,ys[-1]+1
        q=np.dstack([im,np.where(cv2.dilate(M.astype(np.uint8),np.ones((3,3)))>0,a,0)])[y:Y,x:X].copy()
        if nm=='bike':  # the rider is someone else: dark red shirt
            h=cv2.cvtColor(q[...,:3],cv2.COLOR_BGR2HSV);b=(h[...,0]>100)&(h[...,0]<118)&(h[...,1]>95);b&=np.arange(q.shape[0])[:,None]<850;h[...,0]=np.where(b,4,h[...,0]);h[...,2]=np.where(b,h[...,2]*.75,h[...,2]).astype(np.uint8);q[...,:3]=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
        al=q[...,3:].astype(np.uint16);q[...,:3]=(q[...,:3]*al+127)//255;cv2.imwrite(f'/tmp/k/sp/{nm}.png',q,[1,1]);res.append((nm,q.shape[1],q.shape[0],int(x),int(y)))
    return res
if __name__=='__main__':
    with Pool(4) as p:r=[q for z in p.imap(go,SH) for q in z]
    for q in r:print(q)
    json.dump(r,open('/tmp/k/sp/boxes.json','w'))
