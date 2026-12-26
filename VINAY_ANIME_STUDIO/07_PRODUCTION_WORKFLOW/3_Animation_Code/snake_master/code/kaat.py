"""cuts the sheets of this film. Same method as the kit's art.sheet, but white shoes, eyes and light shirts stay whole:
only areas that have exactly the colour of the sheet's background are emptied."""
import sys,os
sys.path.insert(0,'/home/user/sm/kit/kaala-chashma-film/engine')
import art,cv2,numpy as np
from pathlib import Path
from multiprocessing import Pool
F='/home/user/sm/F/art'
J=dict(C1=('raj_calm,raj_dar,raj_sharm',7),C2=('raj_hath,raj_peeth,raj_chal,raj_bhaag',7),C3=('raj_shock,raj_himmat,raj_shaant',7),C4=('raj_chaunk,raj_ghutna,raj_jhijhak',7),C7=('raj_w1,raj_w2,raj_r2,raj_jam',7),C8=('raj_r1,raj_mudna,raj_anjuli,raj_guru',7),
PE1=('p_kurta,p_babu,p_ladki,p_papa',5),PE2=('d_kurta,d_babu,d_dada,d_guard',5),SN5=('sm_kala,sm_ajgar,sm_sona',12),PE5=('s_kurta,s_babu,s_maa,s_dada,s_guard',5),
PE3=('t_pant,t_thaila,t_kurta',7),SN2=('ph_kala,ph_bhura,ph_kala2,ph_sona',8),SN3=('jh_hara,jh_kala,jh_ajgar,jh_sona',8),SN4=('sr_kala,sr_ajgar,sr_krait',10),SN6=('pp_kala,pp_kala_jhuk,pp_sona,pp_ajgar',8),
MA1=('mani_leta,mani_kundli,mani_chal,mani_face',7),MA2=('mani_dabaa,mani_khush,mani_ghayal,mani_khoya',7),OB1=('tehni,chhipkali,bhura_saanp,jhaadi',8),OB2=('nagmani,nagmani2,nagmani_bujhi',8),
NR1=('nr_saamne,nr_hamla,nr_face',7),NR2=('nr_jhuk,nr_gira,nr_side',7),KV1=('kv_khada,kv_hamla,kv_face',7),KV2=('br_khada,br_daud,br_face',7),KV3=('vk_face,vk_ghutna,vk_gira',7),KV4=('vb_ro,vb_face,pita',7),MM1=('maa,maa_mani,maa_face',7),NF1=('nf_parivar,nf_neel,nf_sona,nf_safed',6),OB3=('zanjeer,ch1,ch2,ch3',7),
C5=('haath_kaamp,haath_khula,haath_mani,haath_pakad',7),C6=('raj_kood,raj_gira,raj_ghutna2,raj_veer',7))
STAR=(.905,.835,.045)   # the maker's mark of every sheet: middle and half size, parts of the width / height
def cut(k,tol=None):
    nm,t=J[k];nm=nm.split(',');tol=tol or t;im=cv2.imread(f'/home/user/sm/big/{k}.png');bg,out,lab,hl=art._background(im,tol);H,W=out.shape;fg=(~out).astype(np.uint8)
    b_=im.astype(np.int16);nt=np.ptp(b_,2)<7
    x0,x1,y0,y1=int((STAR[0]-STAR[2])*W),int((STAR[0]+STAR[2])*W),int((STAR[1]-.075)*H),int((STAR[1]+.075)*H);z=np.zeros_like(out);z[y0:y1,x0:x1]=True;q=(z&nt&(b_.mean(2)>bg.mean()+1))|out;_,C=cv2.connectedComponents(q.astype(np.uint8),connectivity=4);out=np.isin(C,np.unique(C[out]))&q   # the mark on the empty paper is paper, a mark on a figure stays
    if k=='SN5':
        q=((np.ptp(b_,2)<14)&(b_.mean(2)>128)|out).astype(np.uint8);_,C=cv2.connectedComponents(q,connectivity=4);out=np.isin(C,np.unique(C[0]))&(q>0)   # the painted shadow is not part of the snake
    fg=(~out).astype(np.uint8);n,L,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((9,9))));big=sorted([i for i in range(1,n) if st[i,4]>.012*H*W],key=lambda i:st[i,0])
    if len(big)!=len(nm):return f'{k} FAIL found {[tuple(int(v) for v in st[i][:4]) for i in big]}'
    o=out.copy()
    for i,x,y,w,h,a in hl:
        m=(lab[y:y+h,x:x+w]==i).astype(np.uint8);m2=cv2.erode(m,np.ones((7,7)));m2=m2 if m2.sum()>60 else m;p=im[y:y+h,x:x+w][m2>0].astype(float)
        lim=(3.3,3.4)
        if k=='PE2':
            j=next((j for j in range(len(big)) if st[big[j],0]<=x and x+w<=st[big[j],0]+st[big[j],2]),None);xx=x-st[big[j],0]+14 if j is not None else 0;f=[(400,800),(520,1030),(400,850),(0,9999)][j] if j is not None else (0,9999);lim=(0,0) if (f[0]<xx<f[1]) or y-st[big[j],1]>750 else (9,7)
        if np.abs(p.mean(0)-bg).max()<lim[0] and p.std(0).max()<lim[1]:o|=lab==i
    r=[]
    for i,name in zip(big,nm):
        x,y,w,h=[int(v) for v in st[i][:4]];x0,y0,x1,y1=max(0,x-14),max(0,y-14),min(W,x+w+14),min(H,y+h+14);q=im[y0:y1,x0:x1];m=((~o[y0:y1,x0:x1])&(L[y0:y1,x0:x1]==i)).astype(np.uint8)
        c,C,S,_=cv2.connectedComponentsWithStats(m);m=(C==1+np.argmax(S[1:,4])).astype(np.uint8)
        # background between strands of hair
        hy=int(h*.30);d=np.abs(q.astype(np.int16)-bg.astype(np.int16)).max(2);c=((d<9)&(m>0)).astype(np.uint8);c[hy:]=0;c,C,S,_=cv2.connectedComponentsWithStats(c,connectivity=4);near=np.unique(C[cv2.dilate(1-m,np.ones((9,9)))>0])
        if k[0]=='C' and k not in('C5',) or k[0]=='P':
            for j in near:
                if j and 40<S[j,4]<3000 and np.abs(q[C==j].astype(float).mean(0)-bg).max()<5:m[C==j]=0
        a=cv2.GaussianBlur(cv2.erode(m*255,cv2.getStructuringElement(2,(7,7))),(0,0),1.5);g=np.dstack([(q.astype(np.uint16)*a[...,None]+127)//255,a]).astype(np.uint8);art.save_webp(Path(F)/'sprites'/f'{name}.webp',g);cv2.imwrite(f'{F}/grid_{name}.jpg',art.grid(g),[1,85]);r.append(f'{name}:{g.shape[1]}x{g.shape[0]}')
    return k+' ok '+' '.join(r)
def go(k):
    try:return cut(k)
    except Exception as e:return f'{k} ERR {e!r}'
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap_unordered(go,sys.argv[1:] or list(J)):print(r,flush=True)
