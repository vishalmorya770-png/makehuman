import cv2,numpy as np,json,sys
from cut import cut
G={}
def sheet(n,tol=10):
    if n not in G:im=cv2.imread(f'u/{n}.png');bg,out,lab,c=cut(im,tol,holes=700);G[n]=(im,bg,out,lab)
    return G[n]
def spr(n,box,holes=(),tol=10,er=7,cam=False,hy=900):
    im,bg,out,lab=sheet(n,tol);o=out.copy()
    for h in holes:o|=lab==h
    x,y,w,h=box;x0,y0,x1,y1=max(0,x-14),max(0,y-14),min(im.shape[1],x+w+14),min(im.shape[0],y+h+14);m=(~o[y0:y1,x0:x1]).astype(np.uint8)
    # chhote tukde (nishan, dhabbe) hatao
    k,L,S,_=cv2.connectedComponentsWithStats(m);m=(L==1+np.argmax(S[1:,4])).astype(np.uint8)
    q=im[y0:y1,x0:x1]
    if cam:
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(25,25)));a=cv2.GaussianBlur(cv2.erode(m*255,cv2.getStructuringElement(2,(5,5))),(0,0),1.3);return q.copy(),a
    # baalon ke beech bache bg ke tukde
    d=np.abs(q.astype(np.int16)-bg.astype(np.int16)).max(2);c=((d<18)&(m>0)).astype(np.uint8);k,L,S,_=cv2.connectedComponentsWithStats(c,connectivity=4);near=np.unique(L[cv2.dilate(1-m,np.ones((15,15)))>0]);n2=np.unique(L[:hy][cv2.dilate(1-m,np.ones((61,61)))[:hy]>0])
    for i in near:
        if i and 25<S[i,4]<3000:m[L==i]=0
    for i in n2:
        if i and 60<S[i,4]<9000 and S[i,1]+S[i,3]<hy:m[cv2.dilate((L==i).astype(np.uint8),np.ones((7,7)))>0]=0
    a=cv2.GaussianBlur(cv2.erode(m*255,cv2.getStructuringElement(2,(er,er))),(0,0),1.5);return q.copy(),a
def save(n,q,a):cv2.imwrite(f'sp/{n}.png',np.dstack([(q.astype(np.uint16)*a[...,None]+127)//255,a]).astype(np.uint8));print(n,q.shape[:2],flush=True)
if __name__=='__main__':
    J=dict(photo=('G1',(1812,309,1757,2715),(),),pichhe=('G1',(122,347,1686,2677),(460,476,478)),mud=('G1',(3647,351,1659,2673),(580,1054)),aaravF=('G2',(631,194,851,2697),(125,126,276,282,780)),aarav=('G2',(1978,177,1422,2847),(173,176,290,309)),aaravS=('G2',(3835,207,1102,2817),()),
    kadam=('G3',(347,217,1176,2672),(705,)),haath=('G3',(1436,1007,2504,1702),(591,593)),side2=('G3',(3764,340,1496,2027),()),side=('G4',(374,190,2471,2834),()),aage=('G4',(2969,241,2154,2783),()),
    chal=('A6',(739,201,876,2686),()),click=('A6',(2224,244,881,2644),(125,)),dekh=('A6',(3767,248,905,2642),()),peeth=('A2',(967,341,1389,4419),()),camF=('C1',(241,473,1400,1108),(431,433),4),camB=('C2',(407,473,1400,1108),(409,412),4),cam3=('C4',(244,320,998,895),(),4),cam3g=('C4',(1409,320,997,895),(),4))
    for i,k in enumerate(('uljhan','shock','dar','uljhan2','shock2','dar2')):J[k]=('E1b',(31+1664*(i%3),152+1663*(i//3),1616,1515),())
    for n in(sys.argv[1:] or J):save(n,*spr(*J[n][:3],tol=J[n][3] if len(J[n])>3 else 10,cam=n.startswith('cam'),hy=620 if J[n][0]=='A6' or n in('kadam','aaravF') else 900))
