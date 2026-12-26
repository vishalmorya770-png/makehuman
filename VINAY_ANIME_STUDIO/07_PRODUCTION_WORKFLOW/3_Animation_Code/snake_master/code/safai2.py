"""the closed holes (between fingers, between arm and shirt) where the white paper is still seen: named one by one"""
import cv2,numpy as np;from scipy import ndimage as nd
D='/home/user/sm/F/art/sprites/'
H=dict(raj_hath=[(.10,.32),(.85,.39),(.91,.58)],s_maa=[(.68,.91)],raj_chaunk=[(.92,.22),(.60,.52)],p_kurta=[(.84,.36),(.82,.37),(.80,.38),(.52,.10)],p_ladki=[(.36,.07)],raj_w1=[(.82,.56)],raj_w2=[(.31,.45)],s_kurta=[(.83,.52)],jhaadi='all')
for n,L in H.items():
    i=cv2.imread(D+n+'.webp',-1);h,w=i.shape[:2];c=i[...,:3].astype(int);a=i[...,3];li=(c.min(2)>150)&(c.max(2)-c.min(2)<26)&(a>120);lb,k=nd.label(li);ar=np.bincount(lb.ravel());cc=nd.center_of_mass(li,lb,range(1,k+1));kill=np.zeros((h,w),bool);m=0
    for j in range(1,k+1):
        x,y=cc[j-1][1]/w,cc[j-1][0]/h
        if (L=='all' and ar[j]>8) or (L!='all' and ar[j]>100 and any(abs(x-p)<.012 and abs(y-q)<.012 for p,q in L)):kill|=lb==j;m+=1
    k2=cv2.dilate(kill.astype('u1'),np.ones((9,9)))>0;kill|=k2&(c.min(2)>80)&(c.max(2)-c.min(2)<40);al=a.astype(np.float32);al[kill]=0;sm=cv2.GaussianBlur(al,(0,0),1.);ne=cv2.dilate(kill.astype('u1'),np.ones((7,7)))>0;i[...,3]=np.where(ne,np.minimum(al,sm),al).astype('u1');e=ne&(i[...,3]>0)&(c.min(2)>70)&(c.max(2)-c.min(2)<46);i[...,:3][e]=np.minimum(i[...,:3][e],40);cv2.imwrite(D+n+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,95]);print(n,m,end=' ')
# the see-through star that lies on a trouser leg: the cloth beside it is put over it
for n,(cx,cy,r),dx in(('raj_jam',(.62,.858,.11),0),('s_guard',(.5,.86,.1),0)):
    i=cv2.imread(D+n+'.webp',-1);h,w=i.shape[:2];print(n,i.shape)
