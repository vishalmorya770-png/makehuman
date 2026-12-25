"""poore 25 s ke tukdon par whisper (apna loop, shabdon ki had nahi). python3 asr2.py naam k/n"""
import numpy as np,onnxruntime as ort,soundfile as sf,json,sys,base64,time
nm=sys.argv[1]; k,n_=map(int,sys.argv[2].split('/')); nt=int(sys.argv[3]) if len(sys.argv)>3 else 1
D='m/sherpa-onnx-whisper-turbo/turbo-'; o=ort.SessionOptions(); o.intra_op_num_threads=nt; o.inter_op_num_threads=1
E,G=[ort.InferenceSession(D+n+'.int8.onnx',o,providers=['CPUExecutionProvider']) for n in('encoder','decoder')]
TK={int(l.split()[1]):base64.b64decode(l.split()[0]) for l in open(D+'tokens.txt') if len(l.split())==2}
def melfb(sr=16000,nf=400,nm=128):
    def h2m(f): f=np.asarray(f,float); return np.where(f<1000,f/(200/3),15+np.log(np.maximum(f,1e-9)/1000)/(np.log(6.4)/27))
    def m2h(m): return np.where(m<15,m*200/3,1000*np.exp((np.log(6.4)/27)*(m-15)))
    fr=np.linspace(0,sr/2,nf//2+1); p=m2h(np.linspace(0,h2m(sr/2),nm+2)); d=np.diff(p); r=p[:,None]-fr[None]; w=np.maximum(0,np.minimum(-r[:-2]/d[:-1,None],r[2:]/d[1:,None])); return w*(2/(p[2:]-p[:-2]))[:,None]
FB=melfb(); WN=np.hanning(401)[:-1]
def mel(y):
    y=np.pad(y,200,mode='reflect'); X=np.lib.stride_tricks.sliding_window_view(y,400)[::160][:-1]*WN; P=np.abs(np.fft.rfft(X))**2; m=np.log10(np.maximum(FB@P.T,1e-10)); m=np.maximum(m,m.max()-8); return ((m+4)/4).astype(np.float32)[None]
x,sr=sf.read(f'vo/{nm}_16.wav',dtype='float32'); x=x*(.08/np.sqrt((x**2).mean())); x=np.clip(x,-.97,.97)
h=160; e=np.sqrt(np.convolve(x**2,np.ones(320)/320,'same')[::h]+1e-9); N=len(e); out=[]; a=0; em=np.convolve(e,np.ones(30)/30,'same')
while a<N:
    if N-a<=2650: out.append((a,N)); break
    m=a+1700+int(em[a+1700:a+2650].argmin()); out.append((a,m)); a=m
T=[]
for a,b in out[k::n_]:
    t0=time.time(); y=np.zeros(480000,np.float32); s=x[a*h:b*h]; y[:len(s)]=s; ck,cv=E.run(None,{'mel':mel(y)}); sk=np.zeros((4,1,448,1280),np.float32); sv=sk.copy(); off=0; tk=[50258,50276,50360,50364]; res=[]
    inp=np.array([tk],np.int64)
    while off+inp.shape[1]<447:
        lg,sk,sv=G.run(None,{'tokens':inp,'in_n_layer_self_k_cache':sk,'in_n_layer_self_v_cache':sv,'n_layer_cross_k':ck,'n_layer_cross_v':cv,'offset':np.array([off],np.int64)}); off+=inp.shape[1]; l=lg[0,-1]; l[50258:]=-1e9; j=int(l.argmax())
        if j==50257: break
        res.append(j); inp=np.array([[j]],np.int64)
        if len(res)>60 and res[-20:]==res[-40:-20]: break
    t=b''.join(TK[j] for j in res).decode('utf8','replace').strip(); T.append((a*.01,b*.01,t)); print(f'{a*.01:6.1f}-{b*.01:6.1f} ({time.time()-t0:.0f}s) {t}',flush=True); json.dump(T,open(f'vo/{nm}_asr_{k}.json','w'),ensure_ascii=False)
print('PURA')
