"""script ke har shabd ka samay: python3 jodi.py take/r1b.wav rec1.txt r1b out.json
silence gaps + akshar ginti + whisper chunk seemaen, DP"""
import numpy as np,soundfile as sf,sys,json,re,glob,difflib
wav,txt,nm,out=sys.argv[1:5]
x,sr=sf.read(wav);h=sr//200;m=len(x)//h;w=sr*15//1000;e=np.sqrt(np.convolve(x**2,np.ones(w)/w,'same')[::h][:m]+1e-12);db=20*np.log10(e);r=np.percentile(db,90)
sil=db<r-32;G=[];i=0
while i<m:
    if sil[i]:
        j=i
        while j<m and sil[j]:j+=1
        if (j-i)*.005>=.09:G.append([i*.005,j*.005])
        i=j
    else:i+=1
if G[0][0]>.05:G.insert(0,[0.,0.])
if G[-1][1]<len(x)/sr-.05:G.append([len(x)/sr]*2)
# chhoti awaaz (<70ms) chuppi mein mila do
q=[G[0]]
for g in G[1:]:
    if g[0]-q[-1][1]<.07:q[-1][1]=g[1]
    else:q.append(g)
G=q
L=[l.strip() for l in open(txt) if l.strip()];W=[];
for li,l in enumerate(L):
    ws=l.split()
    for k,a in enumerate(ws):W.append((li,a,k==len(ws)-1))
NUM={'2':'दो'}
IND='अआइईउऊऋएऐओऔऑऍ';MAT='ािीुूृेैोौॉॅ'
def syl(a):
    a=re.sub(r'[^\u0900-\u097F0-9]','',a);a=NUM.get(a,a);n=0;c=list(a);k=0;U=[]
    # vyanjan jinke baad maatra/halant nahi: antim a gira do
    for i,ch in enumerate(c):
        if ch in IND or ch in MAT:n+=1;U.append(1.12 if ch in 'आईऊएऐओऔािीूेैोौ'and ch!='ि' else .9)
        elif '\u0915'<=ch<='\u0939' or ch in 'क़ख़ग़ज़ड़ढ़फ़':
            nx=c[i+1] if i+1<len(c) else ''
            if nx=='़':nx=c[i+2] if i+2<len(c) else ''
            if nx=='' :U.append(.35) if n else U.append(.8)
            elif nx in MAT or nx=='्':
                if nx=='्':U.append(.28)
            else:U.append(.75)
            n+=0
    return max(.7,sum(U))
Wt=np.array([syl(a) for _,a,_ in W]);C=np.concatenate([[0],np.cumsum(Wt)]);n=len(W)
def pun(a):return 3 if re.search(r'[।?!]"?$|…$|\.\.\."?$',a) else 2 if re.search(r'[,:]"?$',a) else 0
Pn=[0]+[pun(a) for _,a,_ in W]
# whisper seemaen
A=[]
for f in sorted(glob.glob(f'/home/user/film/vo/{nm}_asr_*.json')):A+=json.load(open(f))
A.sort();cl=lambda a:re.sub(r'[^\u0900-\u097F0-9]','',a).replace('़','').replace('ँ','ं');hw=[];hb=[]
for a,b,t in A:
    ws=[cl(q) for q in t.split() if cl(q)];hw+=ws;hb.append((b,len(hw)))
sw=[cl(a) for _,a,_ in W];sm=difflib.SequenceMatcher(None,hw,sw,autojunk=False);mp={}
for a,b,k in sm.get_matching_blocks():
    for i in range(k):mp[a+i]=b+i
def near(i):
    lo=[mp[j]+(i-1-j) for j in range(i-1,i-6,-1) if j in mp][:1];hi=[mp[j]-(j-i)-1 for j in range(i,i+5) if j in mp][:1];z=(lo+hi);return (sum(z)/len(z)+1) if z else None
AN=[(b,near(k)) for b,k in hb[:-1]];AN=[(t,k) for t,k in AN if k]
K=len(G);dur=np.array([G[k+1][0]-G[k][1] for k in range(K-1)]);rate=C[-1]/dur.sum();print('gaps',K,'shabd',n,'rate',round(rate,2),'milan',round(sm.ratio(),3))
def solve(rate):
    INF=1e18;D=np.full((K,n+1),INF);B=np.zeros((K,n+1),int);D[0,0]=0;
    for k in range(1,K):
        d=dur[k-1];gl=G[k][1]-G[k][0];an=[a for t,a in AN if G[k][0]-.05<=t<=G[k][1]+.05];tc=(G[k][0]+G[k][1])/2;ex=np.interp(tc,[0]+[t for t,_ in AN]+[len(x)/sr],[0]+[a for _,a in AN]+[n])
        for j in range(max(0,int(ex-34)),min(n,int(ex+34))+1):
            i0=max(0,j-22);i=np.arange(i0,j+1);exd=(C[j]-C[i])/rate;c=D[k-1,i]+((d-exd)/(.10+.10*np.maximum(exd,d)))**2
            # beech ke viram bina ruke nikal gaye
            c=c+np.array([sum(1.6 if Pn[q]==3 else .5 if Pn[q]==2 else 0 for q in range(a+1,j)) for a in i]);c[i==j]+=3.
            b=int(c.argmin());v=c[b]+({3:0.,2:.25,0:1.+gl*9}[Pn[j]] if k<K-1 else 0)+(2*abs(j-an[0]) if an else 0)
            D[k,j]=v;B[k,j]=i[b]
    j=n;o=[n]
    for k in range(K-1,0,-1):j=B[k,j];o.append(j)
    return o[::-1],D[K-1,n]
for _ in range(2):
    o,c=solve(rate);print('daam',round(c,1))
T=[None]*n
for k in range(K-1):
    a,b=o[k],o[k+1]
    if b>a:
        t0,t1=G[k][1],G[k+1][0]
        # khaali tukde (saans) chhodo
        for q in range(a,b):T[q]=(t0+(C[q]-C[a])/(C[b]-C[a])*(t1-t0),t0+(C[q+1]-C[a])/(C[b]-C[a])*(t1-t0))
R=[];bad=0
for li,l in enumerate(L):
    z=[(a,t) for (i,a,_),t in zip(W,T) if i==li];R.append(dict(i=li,a=round(z[0][1][0],3),b=round(z[-1][1][1],3),t=l,w=[[a,round(t[0],3),round(t[1],3)] for a,t in z]))
json.dump(R,open(out,'w'),ensure_ascii=False)
for k in range(K-1):
    a,b=o[k],o[k+1];ex=(C[b]-C[a])/rate
    if abs(dur[k]-ex)>.45*max(.4,ex) or (b>a and Pn[b]==0 and G[k+1][1]-G[k+1][0]>.3):print(f'?? {G[k][1]:.2f}-{G[k+1][0]:.2f} asli {dur[k]:.2f} andaza {ex:.2f} gap {G[k+1][1]-G[k+1][0]:.2f}',' '.join(a_ for _,a_,_ in W[a:b]))
print('antim',R[-1]['a'],R[-1]['b'])
