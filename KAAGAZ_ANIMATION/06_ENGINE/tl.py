# builds sN.json from a list: (line, gap, face, to, extra) or ('@mark', seconds)
import json,numpy as np,scipy.io.wavfile as W,sys
sys.path.insert(0,'/home/claude/ba')
src=open('/home/claude/ba/s1.py').read();exec(src[src.index('VOW='):src.index('R=[];')])
FPS=30
NM={'P':'papa','M':'maa','A':'ankur','K':'pinky','D':'dadi','B':'mama','R':'mistri','T':'tv'}
LN=json.load(open('/home/claude/ba/lines.json'));CUT=json.load(open('/home/claude/ba/cuts.json'))
def lips(x,sr,t):
    n=int(sr/FPS);m=int(np.ceil(len(x)/n));x=np.pad(x,(0,m*n-len(x)));e=np.sqrt((x.reshape(m,n)**2).mean(1));e/=np.percentile(e,96)+1e-9;e=np.clip(e,0,1.2)
    on=np.convolve(e>.10,np.ones(3),'same')>0;c=np.cumsum(on*(.35+e));c/=c[-1]+1e-9;v=vis(t);ww=np.array([q[1] for q in v]);cw=np.cumsum(ww)/ww.sum();s=np.zeros((m,4))
    for i in range(m):
        k=min(len(v)-1,int(np.searchsorted(cw,max(0,c[i]-1e-6))));q=SH[v[k][0]];g=on[i]*(.45+.85*min(1,e[i]));s[i]=[q[0]*g*1.3,q[1]*on[i],q[2]*on[i],e[i]*on[i]]
    s2=s.copy();s2[1:-1]=.25*s[:-2]+.5*s[1:-1]+.25*s[2:];return s2
def build(name,scene,items,t0=0.,tail=0.):
    ids=[l['i'] for l in LN if l['s']==scene];L=[];M={};t=t0;lip={}
    for it in items:
        if isinstance(it[0],str):M[it[0][1:]]=round(t,3);t+=it[1];continue
        k,gap,f,to,*ex=it;ex=ex[0] if ex else {};i=ids[k];l=LN[i];fn,a,b=CUT[str(i)];a=ex.pop('a',a);b=ex.pop('b',b);t+=gap;d=b-a
        r=dict(i=i,w=l['w'],x=ex.pop('x',l['t']),t=round(t,3),d=round(d,3),file=fn,a=a,b=b,f=f);
        if to:r['to']=to
        r.update(ex);L.append(r);sr,x=W.read('/home/claude/ba/v/'+fn);x=x.astype(float)/32768;x=x if x.ndim==1 else x.mean(1);s=lips(x[int(a*sr):int(b*sr)],sr,l['t'])
        q=lip.setdefault(NM[l['w']],{});j0=round(t*FPS)
        for j,v in enumerate(s):q[j0+j]=v
        t+=d
    end=round(t+tail,3);n=int(end*FPS)+4;LP={}
    for w,q in lip.items():
        z=np.zeros((n,4))
        for j,v in q.items():
            if j<n:z[j]=np.maximum(z[j],v)
        LP[w]=np.round(z,3).tolist()
    json.dump(dict(L=L,m=M,lip=LP,end=end),open(f'/home/claude/ba/e/{name}.json','w'),ensure_ascii=False);print(name,'end',end,M);[print(' ',i,r['w'],r['t'],round(r['t']+r['d'],2),r['x']) for i,r in enumerate(L)]
