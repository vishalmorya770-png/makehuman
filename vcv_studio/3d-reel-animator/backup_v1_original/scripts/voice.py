"""script.json -> narration.wav + timing.json (line and caption-chunk times). Local Kokoro (kokoro-onnx), Hindi voices hm_omega/hm_psi/hf_alpha/hf_beta."""
import sys, json, re, numpy as np, soundfile as sf, os
from kokoro_onnx import Kokoro
proj=sys.argv[1]; S=json.load(open(f'{proj}/script.json'))
KD=os.environ.get('KOKORO_DIR',os.path.expanduser('~/kokoro'))
k=Kokoro(f'{KD}/kokoro-v1.0.onnx',f'{KD}/voices-v1.0.bin')
def trim(x,thr=0.01):
    i=np.where(np.abs(x)>thr)[0]; return x[max(0,i[0]-240):min(len(x),i[-1]+700)] if len(i) else x
SR=24000; out=[np.zeros(int(S['lead']*SR),np.float32)]; t=S['lead']; T={'lines':[]}
for L in S['lines']:
    a,sr=k.create(L['text'],voice=S['voice'],speed=S['speed'],lang=S.get('lang','hi')); a=trim(np.asarray(a,np.float32))
    d=len(a)/SR; caps=L['caps']; w=[len(re.sub(r'\s','',c)) for c in caps]; tot=sum(w); cs=[]; acc=t
    for c,n in zip(caps,w): cs.append({'text':c,'start':round(acc,3)}); acc+=d*n/tot
    T['lines'].append({'text':L['text'],'start':round(t,3),'end':round(t+d,3),'caps':cs})
    out+= [a,np.zeros(int(L.get('gap',S['gap'])*SR),np.float32)]; t+=d+L.get('gap',S['gap'])
out.append(np.zeros(int(S['tail']*SR),np.float32)); x=np.concatenate(out); x=x/max(1e-6,np.abs(x).max())*0.89
sf.write(f'{proj}/narration.wav',x,SR); T['duration']=round(len(x)/SR,3); json.dump(T,open(f'{proj}/timing.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(T,ensure_ascii=False,indent=1))
