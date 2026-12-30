# scene 1: when each line is spoken + lip shapes (30 fps)
import json,numpy as np,scipy.io.wavfile as W
FPS=30
L=[('M','M.wav',.0,2.40,9.55,'हाय राम! चोर समझ के अभी मार देती!'),
('A','A.wav',.0,1.30,7.62,'मम्मी! बत्ती मत जलाना!'),
('A','A.wav',1.86,2.42,12.30,'सूँघो।'),
('M','M.wav',3.12,3.66,16.00,'...गैस।'),
('M','M.wav',4.35,5.40,19.75,'सुनिए! उठिए!'),
('P','P.wav',.06,2.28,21.25,'बिजली नहीं है। सो जाओ।'),
('M','M.wav',5.97,6.74,23.75,'गैस है!'),
('P','P.wav',2.80,4.26,24.75,'तो चाय बना दो।'),
('P','P.wav',4.75,5.52,28.35,'गैस है?!'),
('M','M.wav',7.54,8.52,29.45,'बत्ती मत जलाना!'),
('A','A.wav',3.07,3.80,29.60,'बत्ती मत जलाना!')]
VOW={'ा':'A','ि':'I','ी':'I','ु':'U','ू':'U','े':'E','ै':'E','ो':'O','ौ':'O','अ':'A','आ':'A','इ':'I','ई':'I','उ':'U','ऊ':'U','ए':'E','ऐ':'E','ओ':'O','औ':'O'}
SH={'A':(.85,.15,0),'a':(.45,.15,0),'I':(.30,.75,0),'U':(.28,0,.9),'E':(.45,.6,0),'O':(.55,0,.75),'M':(0,0,.1),'F':(.10,.2,0),'C':(.16,.25,.1)}
def vis(t):
    o=[];ch=[c for c in t]
    for i,c in enumerate(ch):
        n=ch[i+1] if i+1<len(ch) else ' '
        if 'क'<=c<='ह':
            o.append(('M' if c in 'मपबभ' else 'F' if c in 'फव' else 'C',.45))
            if n not in VOW and n!='्':o.append(('a',.6))
            if n in ' ।!?,.' and o[-1][0]=='a':o.pop()
        elif c in VOW:o.append((VOW[c],1.1 if VOW[c] in 'AIOEU' else .8))
        elif c in ' ':pass
    return o
R=[];fr=int(36*FPS)
lip={k:np.zeros((fr,4)) for k in 'PMA'}
for w,f,a,b,t0,t in L:
    sr,x=W.read('v/'+f);x=x.astype(float)/32768;x=x if x.ndim==1 else x.mean(1);x=x[int(a*sr):int(b*sr)];n=int(sr/FPS);m=int(np.ceil(len(x)/n));x=np.pad(x,(0,m*n-len(x)));e=np.sqrt((x.reshape(m,n)**2).mean(1));e/=np.percentile(e,96)+1e-9;e=np.clip(e,0,1.2)
    on=np.convolve(e>.10,np.ones(3),'same')>0;c=np.cumsum(on*(.35+e));c/=c[-1]
    v=vis(t);ww=np.array([q[1] for q in v]);cw=np.cumsum(ww)/ww.sum()
    s=np.zeros((m,4))
    for i in range(m):
        k=min(len(v)-1,int(np.searchsorted(cw,max(0,c[i]-1e-6))));q=SH[v[k][0]];g=on[i]*(.45+.85*min(1,e[i]))
        s[i]=[q[0]*g*1.3,q[1]*on[i],q[2]*on[i],e[i]*on[i]]
    s2=s.copy();s2[1:-1]=.25*s[:-2]+.5*s[1:-1]+.25*s[2:];i0=round(t0*FPS);lip[w][i0:i0+m]=np.maximum(lip[w][i0:i0+m],s2)
    R.append(dict(w=w,f=f,a=a,b=b,t=t0,d=round(b-a,2),x=t))
json.dump(dict(L=R,lip={k:np.round(v,3).tolist() for k,v in lip.items()}),open('e/s1.json','w'),ensure_ascii=False)
for r in R:print(r['w'],r['t'],round(r['t']+r['d'],2),r['x'])
