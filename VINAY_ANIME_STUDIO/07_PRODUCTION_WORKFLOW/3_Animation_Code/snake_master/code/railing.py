"""the balcony of Raj in M1 and M3: the high railing becomes knee-high clear glass; what was behind the upper glass is seen freely"""
import cv2,numpy as np
D='/home/user/sm/F/art/places/';f=np.float32
def curve(P,x):P=np.array(P,float);c=np.median([2005]);q=np.polyfit((P[:,0]-c)/500,P[:,1],6);return np.polyval(q,(x-c)/500)
SPEC=dict(
M1=dict(gap=4,ns=.0,x=(1561,2452),knee=39,bar=8.5,top=[(1544,1276),(1580,1267),(1608,1262),(1641,1256),(1713,1250),(1766,1245),(1836,1242),(1919,1240.5),(2002,1239.5),(2106,1241.5),(2192,1244.5),(2247,1248.4),(2297,1251),(2352,1256),(2404,1263),(2464,1275)],
 bot=[(1547,1283),(1580,1274.5),(1641,1266),(1713,1260),(1836,1252),(1919,1249.5),(2002,1248),(2106,1250),(2192,1254),(2247,1257),(2297,1261),(2352,1265),(2404,1271),(2464,1281)],
 lip=[(1541,1353),(1605,1344),(1662,1336.7),(1713,1333),(1766,1329.5),(1836,1326),(1919,1324),(2002,1323),(2106,1325),(2192,1328),(2247,1330),(2297,1333),(2352,1337.6),(2404,1343),(2464,1351)],
 posts=[[(1631,0),(1650,0),(1649,1),(1631,1)],[(1724,0),(1745,0),(1744,1),(1724,1)],[(1826,0),(1848,0),(1846,1),(1825,1)],[(1939,0),(1959,0),(1957,1),(1941,1)],[(2054,0),(2075,0),(2077,1),(2055,1)],[(2164,0),(2187,0),(2188,1),(2166,1)],[(2269,0),(2289,0),(2290,1),(2271,1)],[(2363,0),(2382,0),(2384,1),(2365,1)]],clamps=[]),
M3=dict(gap=7,ns=1.,x=(1062,2952),knee=73,bar=15,top=[(1034,1139),(1119,1118),(1233,1101.7),(1367,1083),(1494,1069.4),(1678,1056.7),(1889,1051.7),(2005,1051),(2120,1052),(2323,1059.5),(2518,1070),(2645,1083.3),(2779,1102),(2879,1119.4),(2976,1140.5)],
 bot=[(1034,1151.7),(1119,1130.5),(1233,1117.8),(1367,1100),(1494,1087.8),(1678,1074),(1889,1066.7),(2005,1065.5),(2120,1066.7),(2323,1075),(2518,1086.5),(2645,1100),(2779,1119),(2879,1136),(2976,1152)],
 lip=[(1000,1304),(1119,1283),(1205,1270.5),(1311,1255.5),(1417,1244.4),(1639,1229),(1875,1222),(2005,1221),(2120,1222),(2362,1229.4),(2595,1245),(2701,1256.7),(2807,1268),(2901,1281),(3001,1299)],
 posts=[[(1221,0),(1240,0),(1216,1),(1193,1)],[(1424,0),(1443,0),(1427,1),(1404,1)],[(1646,0),(1665,0),(1652,1),(1631,1)],[(1870,0),(1892,0),(1887,1),(1864,1)],[(2111,0),(2130,0),(2136,1),(2113,1)],[(2341,0),(2362,0),(2373,1),(2352,1)],[(2568,0),(2589,0),(2607,1),(2585,1)],[(2772,0),(2793,0),(2817,1),(2795,1)]],
 clamps=[(1203,1138,1250,1162),(1407,1115,1456,1140),(1626,1097,1677,1121),(1853,1088,1906,1110),(2094,1086,2148,1108),(2327,1096,2380,1120),(2556,1116,2604,1144),(2762,1135,2810,1166)]))
def make(n,s,show=None):
    im=cv2.imread('/home/user/sm/art/old/'+n+'.webp').astype(f);H,W=im.shape[:2];x0,x1=s['x'];X=np.arange(x0,x1);tp,bt,lp=(curve(s[k],X) for k in('top','bot','lip'));e=np.clip(np.minimum(X-x0,x1-1-X)/1.,0,1);nb=lp-s['knee'];yy=np.arange(H)[:,None]
    # posts above the new bar
    PM=np.zeros((H,W),np.uint8)
    for P in s['posts']:
        k=[min(max(int(p[0]-x0),0),len(X)-1) for p in P];cv2.fillPoly(PM,[np.int32([(p[0],bt[j]-4 if p[1]==0 else lp[j]) for p,j in zip(P,k)])],1)
    for a,b,c,d in s['clamps']:PM[b:d,a:c]=1
    sub=im[:,x0:x1];pm=cv2.dilate(PM,np.ones((3,3)))[:,x0:x1]>0;I=np.arange(len(X));g=lambda y:sub[np.clip(np.round(y).astype(int),0,H-1),I]
    sm=lambda v:cv2.GaussianBlur(v[None],(0,0),2.)[0];ok=~(pm[np.clip(np.round(bt+7).astype(int),0,H-1),I]);A=np.mean([g(tp-k) for k in(4,6,8)],0);B=np.mean([g(bt+k) for k in(4,6,8)],0);co=[]
    for c in range(3):
        w=ok.astype(float)
        for _ in range(25):
            M=np.stack([B[:,c],np.ones(len(B))],1);q=np.linalg.lstsq(M*w[:,None],A[:,c]*w,rcond=None)[0];r=np.abs(M@q-A[:,c]);w=ok/np.sqrt(1+(r/8)**2)
        co.append(q)
    print(n,'glass taken away: gain, add',np.round(co,2).tolist())
    q=np.array(co,f);det=sub*q[:,0]+q[:,1];ga=s.get('gap',4);T=np.floor(tp-ga).astype(int);Bo=np.ceil(bt+ga).astype(int)
    # what is left over between the two sides of the old bar is evened out softly downwards
    res=A-(B*q[:,0]+q[:,1]);w_=ok.astype(f)[:,None];bl=lambda v:cv2.GaussianBlur(v.astype(f),(0,0),sigmaX=.01,sigmaY=22.) if 0 else np.stack([cv2.GaussianBlur(v[:,c][None].astype(f),(0,0),22.)[0] for c in range(v.shape[1])],1)
    res=np.clip(bl(np.clip(res,-40,40)*w_)/np.maximum(bl(w_),.05),-26,26);fall=np.clip(1-(yy-bt)/(nb-bt),0,1)[...,None];det=det+res[None]*fall
    zone=(yy>=bt-1)&(yy<nb+2);out=np.where(zone[...,None],np.clip(det,0,255),sub)
    # posts first, from the bar downwards
    m=(pm&(yy<nb+2)&(yy>bt-2)).astype(np.uint8);y0,y1=int(T.min())-6,int(nb.max())+6;u=np.clip(out[y0:y1],0,255).astype(np.uint8);mm=m[y0:y1];bad=((yy<bt+2)&(yy>tp-2))[y0:y1]
    v=cv2.inpaint(u,mm,7,cv2.INPAINT_TELEA).astype(f);lin=u.astype(f).copy()
    for y in range(mm.shape[0]):
        r=mm[y].astype(bool);gd=~r&~bad[y]
        if r.any() and gd.sum()>9:
            for c in range(3):lin[y,r,c]=np.interp(I[r],I[gd],cv2.GaussianBlur(u[y:y+1,:,c].astype(f),(0,0),1.)[0][gd])
    k=mm.astype(f)[...,None];out[y0:y1]=u*(1-k)+(.25*v+.75*lin)*k
    # then the old bar: from the picture above it to the cleared picture under it, along the direction in which the lines run
    z0,z1=int(T.min())-20,int(Bo.max())+20;u=np.clip(out[z0:z1],0,255).astype(np.uint8);bm=((yy>T)&(yy<Bo))[z0:z1].astype(np.uint8);v=cv2.inpaint(u,bm,9,cv2.INPAINT_NS).astype(f)
    h1=lambda v,g_:np.stack([cv2.GaussianBlur(v[:,c][None].astype(f),(0,0),g_)[0] for c in range(3)],1)
    up=np.mean([out[T-k,I] for k in range(3)],0);dn=np.mean([out[Bo+k,I] for k in range(3)],0);sl=s.get('slant')
    L=np.zeros_like(v)
    for y in range(z0,z1):
        t=np.clip((y-T)/(Bo-T),0,1)[:,None];L[y-z0]=up*(1-t)+dn*t
    k=bm.astype(f)[...,None];o2=u*(1-k)+(L*(1-s['ns'])+v*s['ns'])*k;out[z0:z1]=o2
    if s['ns']:   # a touch of softness, only where the bar was
        g_=cv2.GaussianBlur(o2.astype(f),(0,0),2.2);k=cv2.GaussianBlur(bm.astype(f),(0,0),1.5)[...,None]*.8;out[z0:z1]=o2*(1-k)+g_*k
    # the new low bar: ink line, steel, ink line; soft edges by drawing four times larger
    sc=4;b=s['bar'];ink=max(1.6,b*.16);y0,y1=int(nb.min())-8,int(nb.max()+b)+10;big=np.zeros(((y1-y0)*sc,len(X)*sc,4),np.uint8);xs=np.arange(0,len(X))*sc
    def st(off0,off1,col):P=np.r_[np.stack([xs,(nb+off0-y0)*sc],1),np.stack([xs,(nb+off1-y0)*sc],1)[::-1]];cv2.fillPoly(big,[np.int32(P)],col+(255,))
    gold=n=='M3';st(0,b,(38,36,38));st(ink,b-ink,(96,122,140) if gold else (150,156,160));st(ink,ink+(b-2*ink)*.42,(150,186,204) if gold else (196,200,202))
    q=cv2.resize(big,(len(X),y1-y0),interpolation=cv2.INTER_AREA).astype(f);a=q[...,3:]/255;out[y0:y1]=out[y0:y1]*(1-a)+q[...,:3]*a
    im[:,x0:x1]=out;im=np.clip(im,0,255).astype(np.uint8);cv2.imwrite(D+n+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,96])
    Q=[]
    for P in s['posts']:
        g_=lambda x,c:float(np.interp(x,X,c));x=lambda p,q,y:p[0]+(q[0]-p[0])*np.clip((y-g_(p[0],bt))/(g_(q[0],lp)-g_(p[0],bt)),0,1);L,R=P[0],P[1];r,l=P[2],P[3];yl,yr=g_(l[0],nb),g_(r[0],nb);Q.append([(x(L,l,yl)/W,yl/H),(x(R,r,yr)/W,yr/H),(r[0]/W,g_(r[0],lp)/H),(l[0]/W,g_(l[0],lp)/H)])
    np.savez('/home/user/sm/F/art/kaanch_'+n+'.npz',x=X/W,bar=nb/H,lip=lp/H,b=b/H,posts=np.array(Q));return im
if __name__=='__main__':
    a=make('M1',SPEC['M1'])[1215:1385,1500:2510];b=make('M3',SPEC['M3'])[1030:1320,980:3030]
    a=cv2.resize(a,(1900,int(1900*a.shape[0]/a.shape[1])));b=cv2.resize(b,(1900,int(1900*b.shape[0]/b.shape[1])));cv2.imwrite('/tmp/w/z.jpg',np.vstack([a,b]))
