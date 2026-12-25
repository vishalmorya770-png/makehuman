"""Hindi narration with Kokoro v1.0 (Apache 2.0). python3 voice.py MODEL_DIR OUT_DIR [voice] [speed]
MODEL_DIR is kokoro-multi-lang-v1_0 from the sherpa-onnx "tts-models" release on GitHub.
Male Hindi voices: 33 hm_omega, 34 hm_psi."""
import sys,os,numpy as np,onnxruntime as ort,espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
from phonemizer.backend import EspeakBackend
from scipy.io import wavfile
from voice_lines import LINES
EspeakWrapper.set_library(espeakng_loader.get_library_path());EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
_b=EspeakBackend('hi',preserve_punctuation=True,with_stress=True,tie='^')
JOIN={'a^ɪ':'I','a^ʊ':'W','d^z':'ʣ','d^ʒ':'ʤ','e^ɪ':'A','o^ʊ':'O','ə^ʊ':'Q','t^s':'ʦ','t^ʃ':'ʧ','ɔ^ɪ':'Y'}
def sounds(t):
    p=_b.phonemize([t.replace('।','.')])[0].strip()
    for a,b in JOIN.items():p=p.replace(a,b)
    return p.replace('^','').replace('-','')
class Voice:
    def __init__(v,d,sid=34):
        o=ort.SessionOptions();o.intra_op_num_threads=4;v.m=ort.InferenceSession(d+'/model.onnx',o);v.id={}
        for l in open(d+'/tokens.txt',encoding='utf-8'):
            l=l.rstrip('\n');k,n=l.rsplit(' ',1);v.id[k or ' ']=int(n)
        v.style=np.fromfile(d+'/voices.bin',np.float32).reshape(-1,510,1,256)[sid]
    def say(v,t,speed=.85):
        p=sounds(t);ids=[v.id[c] for c in p if c in v.id];lost=set(c for c in p if c not in v.id)
        n={i.name:i.type for i in v.m.get_inputs()};a={'tokens':np.array([[0]+ids+[0]],np.int64),'style':v.style[len(ids)],'speed':np.array([speed],np.float32)}
        x=v.m.run(None,{k:a[k] for k in n})[0].ravel();on=np.where(np.abs(x)>.012)[0];x=x[max(0,on[0]-2400):on[-1]+2400].copy();x[:240]*=np.linspace(0,1,240);return p,lost,x  # keep the soft start of each word
if __name__=='__main__':
    d,out=sys.argv[1:3];sid=int(sys.argv[3]) if len(sys.argv)>3 else 34;sp=float(sys.argv[4]) if len(sys.argv)>4 else .85;V=Voice(d,sid);os.makedirs(out,exist_ok=True)
    # scene 5 is a little faster: he has decided
    for n,q in LINES.items():
        for j,(t,at) in enumerate(q):
            p,lost,x=V.say(t,sp+(.08 if n==5 else 0));wavfile.write(f'{out}/v{n}_{j}.wav',24000,np.clip(x*32767,-32767,32767).astype(np.int16));f=np.fft.rfft(x*np.hanning(len(x)));print(n,j,f'{len(x)/24000:.2f}s starts {at}',p,'missing:',lost or '-')
