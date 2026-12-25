"""awaaz sunkar likhna: python3 asr.py naam hissa/kul -> vo/naam_asr_k.json. phir milan.py"""
import sys,numpy as np,sherpa_onnx as so,soundfile as sf,json
nm=sys.argv[1]; k,n_=map(int,sys.argv[2].split('/'))
x,sr=sf.read(f'vo/{nm}_16.wav',dtype='float32'); D='m/sherpa-onnx-whisper-turbo/turbo-'; x=x*(.08/np.sqrt((x**2).mean())); x=np.clip(x,-.95,.95)
h=160; e=np.sqrt(np.convolve(x**2,np.ones(400)/400,'same')[::h]+1e-9); q=e<max(.004,np.percentile(e,75)*.10); cuts=[]; N=len(e); i=0
while i<N:
    if q[i]:
        j=i
        while j<N and q[j]: j+=1
        if j-i>=25: cuts.append((i+j)//2)
        i=j
    else: i+=1
s=0; out=[]
for c in cuts+[N]:
    if (c-s)*.01>=3.5 or c==N: out.append((s,c)); s=c
# bahut lambe tukde beech ki sabse shaant jagah par
o2=[]
for a,b in out:
    while (b-a)*.01>9.5: m=a+350+int(e[a+350:min(b-150,a+850)].argmin()); o2.append((a,m)); a=m
    o2.append((a,b))
R=so.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',language='hi',task='transcribe',num_threads=1); T=[]
for a,b in o2[k::n_]:
    y=x[a*h:b*h]
    if len(y)<3000 or np.abs(y).max()<.02: continue
    st=R.create_stream(); st.accept_waveform(16000,np.concatenate([np.zeros(3200,np.float32),y,np.zeros(max(6400,int(29.2*16000)-len(y)-3200),np.float32)])); R.decode_stream(st); T.append((a*.01,b*.01,st.result.text.strip())); json.dump(T,open(f'vo/{nm}_asr_{k}.json','w'),ensure_ascii=False)
print('pura',len(T))
