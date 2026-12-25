from auto import *
import auto, json, importlib, wave
S={s['g']:s for s in json.load(open('/home/user/film/shots.json'))}
CU=json.load(open('/home/user/film/cues.json')); O={g:(t,d) for g,t,d in CU['O']}; ORD=[g for g,_,_ in CU['O']]
D={g:d for g,(t,d) in O.items()}; T0={g:t for g,(t,d) in O.items()}
BP={int(k):v for k,v in CU['BP'].items()}; Q={int(k):v for k,v in CU['Q'].items()}; WT={int(k):v for k,v in CU['WT'].items()}
def wt(g,i,df=None):
    """shot ke i-ve shabd ka samay"""
    try: return WT[g][i][1]
    except Exception: return df
# ---- awaaz se honth
def _env():
    f='/home/user/film/vo/env.npy'
    if os.path.exists(f): return np.load(f)
    w=wave.open('/home/user/film/vo/nar.wav'); sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768.; n=int(CU['T']*100)+100; e=np.zeros(n,f32); h=sr//100
    r=np.array([np.sqrt((a[i*h:i*h+h]**2).mean()) for i in range(len(a)//h)])
    for x,y,t in CU['P']: i0=int(x*100); k=int((y-x)*100); j=int(t*100); q=r[i0:i0+k]; e[j:j+len(q)]=q
    p=np.percentile(e[e>.005],85); e=np.clip((e/p-.10)/.9,0,1.15)**.8; e=np.convolve(e,[.15,.2,.3,.2,.15],'same').astype(f32); np.save(f,e); return e
ENVV=_env()
def _mk(g):
    t0=T0[g]; R_=Q.get(g,[])
    def f(t):
        x=t0+t
        if not any(a-.03<=x<=b+.03 for a,b in R_): return 0.
        return float(ENVV[min(len(ENVV)-1,int(x*100))])
    return f
for g in D: auto.MOUTH[g]=_mk(g)
R={}; CUT={}; XF={21:.7,48:.8,72:.6,86:.8,123:.7,142:.5,150:.8,174:.6,197:.8,217:.9,253:.8}
for m in('plan1','plan2','plan3','plan4','plan5'):
    if os.path.exists(f'/home/user/film/{m}.py'):
        q=importlib.import_module(m); R.update(q.R); CUT.update(getattr(q,'CUT',{})); XF.update(getattr(q,'XF',{}))
import s1
for i in range(1,11):
    if i not in R: R[i]=getattr(s1,f'sh{i}')
def recut(s,g,d,cuts):
    """ek hi shot mein lambe waqt par naya framing. cuts: [(t0,(CamA,CamB))]"""
    oc=s.camera; C=[(0,None)]+list(cuts)
    def cam(t):
        k=max(i for i,(a,_) in enumerate(C) if t>=a-1e-6); a,pr=C[k]
        if pr is None: return oc(t)
        e=C[k+1][0] if k+1<len(C) else d; c=lerp(pr[0],pr[1],s.ez((t-a)/max(.1,e-a))); c=shake(c,t+s.seed*3.1,s.hh) if s.hh else c; return s.keep(c)
    s.camera=cam; return s
def autocut(s,g,d):
    if g in CUT: 
        c=CUT[g]
        if c is None: return s
        c=c(d) if callable(c) else c; return recut(s,g,d,c)
    if d<4.4 or not isinstance(s,Scene) or str(getattr(s.p,'src','')).startswith('st_'): return s
    n=2 if d<7.6 else 3; F=s.F[0] if getattr(s,'F',None) else None; a,b=s.cam; f0=max(a.f*(1+a.tz),b.f*(1+b.tz)); c1=(F.c[0]/W,F.c[1]/H) if F is not None else (b.cx,b.cy); big=F is not None and F.sz>300
    bp=[x for x in BP.get(g,[]) if 1.3<x<d-1.3]; cs=[]; last=0
    for i in range(1,n):
        w=d*i/n; q=[x for x in bp if abs(x-w)<.9 and x-last>1.2]; t=min(q,key=lambda x:abs(x-w))-.04 if q else w; last=t
        if i%2: 
            if big: z=1.03; p=(Cam(0,0,0,z,cx=.5,cy=.5),Cam(0,0,.04,z,cx=.5,cy=.5))
            else: z=f0*1.42; p=(Cam(0,0,0,z,cx=c1[0],cy=c1[1]+.03),Cam(0,0,.07,z,cx=c1[0],cy=c1[1]))
        else: p=(Cam(0,0,0,f0*1.02,cx=b.cx,cy=b.cy),Cam(0,0,.05,f0*1.02,cx=b.cx,cy=b.cy))
        cs.append((t,p))
    return recut(s,g,d,cs)
class Seq:
    """ek shot mein kai chhote cut/dissolve: [(lambai,fn,xf)]"""
    def __init__(s,parts):
        s.P=[]; t=0
        for q in parts: d,fn=q[:2]; xf=q[2] if len(q)>2 else 0; s.P.append((t,d,fn(d+.8),xf)); t+=d
        s.F=[]
    def one(s,i,t,k): a,d,c,_=s.P[i]; f=c(max(0,t-a),k); return smear(f,c.whip(t-a)) if hasattr(c,'whip') else f
    def __call__(s,t,k):
        i=max(j for j,(a,*_) in enumerate(s.P) if t>=a-1e-6); a,d,c,xf=s.P[i]; f=s.one(i,t,k)
        if xf and i and t-a<xf: q=ease((t-a)/xf); f=(s.one(i-1,t,k).astype(f32)*(1-q)+f.astype(f32)*q).astype(np.uint8)
        return f
auto.Seq=Seq
def build(g,d=None):
    d=d or D.get(g,3.); s=R[g](d)
    if isinstance(s,Scene): s=autocut(s,g,d)
    return s,d
