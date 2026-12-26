"""fifth cleaning, for the brighter picture: paper-white left between the edge of the cut-out and its black outline goes away (reached from outside through light pixels only, the outline stops it)"""
import cv2,numpy as np,sys;from PIL import Image;from multiprocessing import Pool
S='film/sprites_v1/';D='film/art/sprites/'
def do(n,deep=60,lo=88):
    a=np.array(Image.open(S+n+'.webp').convert('RGBA')).astype(np.float32);c,al=a[...,:3],a[...,3];u=np.clip(c*255/np.maximum(al,1)[...,None],0,255);mn=u.min(2);sat=u.max(2)-mn
    light=((mn>lo)&(sat<48))|(al<40);r=(al<40).astype(np.uint8);r[0,:]=r[-1,:]=1;r[:,0]=r[:,-1]=1;K=np.ones((3,3),np.uint8);L=light.astype(np.uint8)
    # little closed holes of white, all round black line: only real paper (very light), small
    for _ in range(deep):r=cv2.dilate(r,K)&(L|r)
    gone=(r>0)&(al>=40)&light;f=al.copy();f[gone]=0
    near=cv2.dilate(((r>0)&light).astype(np.uint8),np.ones((7,7),np.uint8))>0;e=near&~gone&(al>0)&(sat<56);k=np.clip((lo+4-mn)/(lo-34.),0,1);f[e]=np.minimum(f[e],al[e]*k[e]);u2=u.copy();u2[e]=u[e]*np.clip(k[e],.15,1)[:,None]
    ne=cv2.dilate(gone.astype(np.uint8),np.ones((5,5),np.uint8))>0;f=np.where(ne,np.minimum(f,cv2.GaussianBlur(f,(0,0),1.1)),f)
    o=u2*(f/255)[...,None];o[f<1]=0;Image.fromarray(np.dstack([o,f]).clip(0,255).astype(np.uint8),'RGBA').save(D+n+'.webp',quality=95,method=2,exact=True)
    # before and after on violet, and what went
    def on(c,al):q=c+np.float32([150,60,255])*(1-al/255)[...,None];h=900;return cv2.resize(q,(int(q.shape[1]*h/q.shape[0]),h),interpolation=cv2.INTER_AREA)
    m=on(o,f).copy();g=cv2.resize(gone.astype(np.float32),(m.shape[1],900),interpolation=cv2.INTER_AREA)[...,None];cv2.imwrite(f'saf/{n}.jpg',np.hstack([on(c,al),m,m*(1-np.minimum(g*3,1))+np.float32([0,255,0])*np.minimum(g*3,1)])[...,::-1],[1,88]);return n,int(gone.sum())
N='br_daud br_face br_khada kv_face kv_hamla kv_khada nf_neel nf_parivar nf_sona nr_face nr_gira nr_hamla nr_saamne ph_kala2 ph_sona raj_calm raj_dar raj_gira raj_guru raj_himmat raj_jam raj_mudna raj_peeth raj_sharm raj_veer raj_ghutna raj_ghutna2 raj_w1 raj_w2 raj_kood haath_khula'.split()
if __name__=='__main__':
    import os;os.makedirs('saf',exist_ok=True)
    with Pool(4) as p:print(p.map(do,sys.argv[1:] or N,chunksize=1))
