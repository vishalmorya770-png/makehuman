"""script ke har shot ka samay asli awaaz se: vo/marks.json, dur.json"""
import json,re,difflib,numpy as np,soundfile as sf
exec(open('milan.py').read().split("m=difflib")[0].replace("print","0 and print"))
SH=json.load(open('shots.json')); x,sr=sf.read('vo/full_16.wav'); h=80; n_=len(x)//h; e=np.sqrt(np.convolve(x**2,np.ones(240)/240,'same')[::h][:n_]+1e-12); db=20*np.log10(e); 
# sthaniya had: aas paas ke star se 24 dB neeche = khamoshi
from scipy.ndimage import maximum_filter1d
loc=maximum_filter1d(db,int(6/.005)); sil=db<np.maximum(loc-27,-62); dt=.005
gaps=[]; i=0
while i<n_:
    if sil[i]:
        j=i
        while j<n_ and sil[j]: j+=1
        if (j-i)*dt>=.07: gaps.append((i*dt,j*dt))
        i=j
    else: i+=1
# shabd -> tukda
W=[]; 
_m=list(re.finditer(r'[\u0900-\u097f\w]+',S))
for i,m in enumerate(_m): W.append([re.sub(r'[^\u0900-\u0963\u0966-\u097f\w]','',m.group()),m.start(),m.end(),S[m.start():_m[i+1].start() if i+1<len(_m) else len(S)]])
assert len(W)==len(A),(len(W),len(A))
sm=difflib.SequenceMatcher(None,[sk(w) for w in A],[sk(w) for w in B],False); ci=[None]*len(A); starts=[t[0] for t in T]
for o,i1,i2,j1,j2 in sm.get_opcodes():
    if o=='equal' or (i2-i1)==(j2-j1):
        for a,b in zip(range(i1,i2),range(j1,j2)): ci[a]=BT[b]
for i in range(len(ci)):
    if ci[i] is None: ci[i]=ci[i-1] if i else starts[0]
ci=list(np.maximum.accumulate(ci))
def vol(w):
    c=len(re.sub(r'[ािीुूृेैोौं्ँ़]','',w)); m=len(re.findall(r'[ािीुूृेैोौ]',w)); return c+.55*m+.6
wt=[0]*len(W); act=np.cumsum(~sil)*dt; A_=lambda t:act[min(n_-1,max(0,int(t/dt)))]
for t in T:
    a,b=t[0],t[1]; I=[i for i in range(len(W)) if ci[i]==a]
    if not I: continue
    g=[q for q in gaps if a-.4<=q[0] and q[1]<=b+.4]; v=np.array([vol(W[i][0]) for i in I]); tot=A_(b)-A_(a); cum=np.concatenate([[0],np.cumsum(v)])/v.sum()*tot
    # viram wale jod: (I ka index k: shabd k se pehle)
    J=[k for k in range(1,len(I)) if re.search(r'[।?!,"…]|\.\.\.',W[I[k-1]][3])]; G=[(q,A_((q[0]+q[1])/2)-A_(a),q[1]-q[0]) for q in g if q[0]>a+.15 and q[1]<b-.05]
    # DP
    INF=1e9; K,M=len(J),len(G); cost=np.full((K+1,M+1),INF); bk={}; cost[0,:]=0
    for k in range(1,K+1):
        full=not W[I[J[k-1]-1]][3].strip().rstrip('"').endswith(','); best=INF; bi=None
        for m_ in range(1,M+1):
            c=cost[k-1,m_-1]+abs(G[m_-1][1]-cum[J[k-1]])**1.3-(.9 if full else .45)*min(G[m_-1][2],.7)*1.6
            if c<best: best=c; bi=m_
            cost[k,m_]=best; bk[k,m_]=bi
    mark={0:a}; 
    if K and M>=K:
        m_=M
        for k in range(K,0,-1): m_=bk[k,m_]; mark[J[k-1]]=G[m_-1][0]; m_-=1
    elif K:
        for k in J: mark[k]=None
    ks=sorted(k for k in mark if mark[k] is not None); 
    for z,k0 in enumerate(ks):
        k1=ks[z+1] if z+1<len(ks) else len(I); s0=mark[k0][1] if k0 else a; s1=mark[k1][0] if z+1<len(ks) else b; cc=np.concatenate([[0],np.cumsum(v[k0:k1])])/v[k0:k1].sum()
        # is tukde mein sakriya samay ke hisaab se
        t0,t1=int(s0/dt),min(n_-1,int(s1/dt)); ac=act[t0:t1+1]-act[t0]; 
        for q,i in enumerate(range(k0,k1)): wt[I[i]]=(t0+int(np.searchsorted(ac,cc[q]*ac[-1])))*dt
# shabd ka shuruaati aur viram ka samay
def gap_before(i):
    """shabd i se pehle ki khamoshi (shuru, ant)"""
    t=wt[i]; c=[g for g in gaps if g[0]-.05<=t<=g[1]+.30 or abs(g[1]-t)<.12]
    return max(c,key=lambda g:g[1]-g[0]) if c else (t,t)
# shot -> pehla shabd
nn=lambda s:re.sub(r'[^\u0900-\u0963\u0966-\u097f\w]','',s); full=''.join(w[0] for w in W); pos=np.cumsum([0]+[len(w[0]) for w in W]); p=0; M=[]
for s in SH:
    q=nn(s['text']); 
    if not q: M.append(dict(g=s['g'],w0=None)); continue
    k=full.find(q,p); 
    if k<0 or k-p>3: print('!!',s['g'],k,p,s['text'][:60],'|',full[p:p+40]); k=k if k>=0 else p
    p=k+len(q); w0=int(np.searchsorted(pos,k)); w1=int(np.searchsorted(pos,p)); M.append(dict(g=s['g'],w0=w0,w1=w1))
print('ant',p,len(full))
json.dump(dict(W=W,wt=[float(v) for v in wt],M=M,gaps=gaps),open('vo/marks.json','w'),ensure_ascii=False)
for m in M[:24]:
    if m['w0'] is not None: g=gap_before(m['w0']); print(m['g'],round(wt[m['w0']],2),[round(v,2) for v in g],W[m['w0']][3])
