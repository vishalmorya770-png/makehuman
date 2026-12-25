"""film ki samay-rekha: dur.json (shot ki lambai), cues.json (awaaz ke tukde, vaakya, samvaad)"""
import json,re,numpy as np
D=json.load(open('vo/marks.json')); W,wt,M,G=D['W'],D['wt'],D['M'],D['gaps']; SH={s['g']:s for s in json.load(open('shots.json'))}; VO=921.55
def gap(i):
    t=wt[i]; c=[g for g in G if g[0]-.05<=t<=g[1]+.02 or 0<=t-g[1]<.15]
    if c: g=max(c,key=lambda g:g[1]-g[0]); return g[0],g[1]
    return t,t
for i in range(len(wt)):
    for g in G:
        if g[0]-.03<=wt[i]<g[1] and g[1]-g[0]>.15: wt[i]=g[1]; break
SIL=dict((g,s['dur']) for g,s in SH.items()); SIL.update({5:1.7,20:4.6,44:1.8,37:1.7,66:1.8,60:1.5,126:1.7,238:1.6,252:4.6,251:3.0,259:7.5,175:4.6,182:3.0})
CH={11:5,13:22,111:5,113:35,120:57,142:11,143:21,146:27,165:35,166:19,185:34,191:15,230:36,231:29,234:15,235:15,243:19,244:19}
MIN={g:.9+c/15+2.3 for g,c in CH.items()}; MIN.update({232:3.4,142:4.2,234:4.6})
T=0.; O=[]; P=[]; n=len(M); i=0
def pc(a,b,t):
    if b>a+.01: P.append([round(a,3),round(b,3),round(t,3)])
cut={}
for k,m in enumerate(M):
    if m['w0'] is not None: a,b=gap(m['w0']); cut[k]=(a,b,max(a+.12,b-.28) if m['w0'] else 0.)
while i<n:
    m=M[i]
    if m['w0'] is None:                       # shuru mein koi nahi
        O.append((m['g'],T,SIL[m['g']])); T+=SIL[m['g']]; i+=1; continue
    j=i+1
    while j<n and M[j]['w0'] is None: j+=1
    c0=cut[i][2]; a1,b1,c1=cut[j] if j<n else (VO,VO,VO); sil=[M[z]['g'] for z in range(i+1,j)]
    if sil:
        e=min(a1+.30,c1); pc(c0,e,T); d=e-c0; ex=max(0,MIN.get(m['g'],0)-d); O.append((m['g'],T,d+ex)); T+=d+ex; tot=sum(SIL[g] for g in sil); 
        for g in sil: O.append((g,T,SIL[g])); T+=SIL[g]
        rest=c1-e
        if rest>0: pc(e,c1,T-min(rest,tot)) if rest<=tot else pc(c1-tot,c1,T-tot)
    else:
        pc(c0,c1,T); d=c1-c0; ex=max(0,MIN.get(m['g'],0)-d); O.append((m['g'],T,d+ex)); T+=d+ex
    i=j
# awaaz ka samay -> film ka samay
def ft(v):
    for a,b,t in P:
        if a-1e-6<=v<=b+1e-6: return t+v-a
    q=[(abs(v-a),t) for a,b,t in P]; return min(q)[1]
st={g:(t,d) for g,t,d in O}; BP={}; Q={}; WT={}
for m in M:
    if m['w0'] is None: continue
    g=m['g']; t0=st[g][0]; I=range(m['w0'],m['w1']); loc=[round(ft(wt[z])-t0,3) for z in I]; WT[g]=[[W[z][0],l] for z,l in zip(I,loc)]
    BP[g]=[loc[0]]+[loc[z] for z in range(1,len(loc)) if re.search(r'[।?!]|\.\.\.',W[m['w0']+z-1][3])]
    # samvaad: uddharan ke andar
inq=False; q0=None; owner=None
S='\n\n'.join(open(f'vo/p{k}.txt').read().strip() for k in range(1,6)); g_of={}
for m in M:
    if m['w0'] is not None:
        for z in range(m['w0'],m['w1']): g_of[z]=m['g']
cnt=0; qs=[]
for z,w in enumerate(W):
    pre=S[(W[z-1][2] if z else 0):w[1]]; k=len(re.findall('[“”"]',pre)); 
    if k%2: inq=not inq
    qs.append(inq)
z=0
while z<len(W):
    if qs[z]:
        e=z
        while e+1<len(W) and qs[e+1] and g_of[e+1]==g_of[z]: e+=1
        g=g_of[z]; end=gap(e+1)[0] if e+1<len(W) else VO; Q.setdefault(g,[]).append([round(ft(wt[z]),3),round(ft(end),3)]); z=e
    z+=1
json.dump({g:round(d,3) for g,_,d in O},open('dur.json','w')); json.dump(dict(T=T,O=O,P=P,BP=BP,Q=Q,WT=WT),open('cues.json','w'),ensure_ascii=False)
dd=[d for *_,d in O]; print('film',round(T,1),'s','shots',len(O),'lambe',[(g,round(d,1)) for g,_,d in O if d>6],'chhote',[(g,round(d,2)) for g,_,d in O if d<1.1]); print('samvaad',{g:[[round(a-st[g][0],1),round(b-st[g][0],1)] for a,b in v] for g,v in Q.items()})
