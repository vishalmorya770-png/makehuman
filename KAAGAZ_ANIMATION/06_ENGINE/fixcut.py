import json,re
L=json.load(open('lines.json'));C={}
src=open('cut.py').read().split("print('=== DP')")
import subprocess
o=subprocess.run(['python3','cut.py'],capture_output=True,text=True).stdout
o=o[o.index('=== DP'):]
for w in 'MA':
    ln=[l for l in L if l['w']==w];r=re.findall(rf'^{w} \d+ ([\d.]+) ([\d.]+) ',o,re.M)
    for l,(a,b) in zip(ln,r):C[l['i']]=[w+'.wav',float(a),float(b)]
A=[l['i'] for l in L if l['w']=='A'];C[A[2]]=['A.wav',3.10,3.74];C[A[3]]=['A.wav',4.22,6.52]
P=[l['i'] for l in L if l['w']=='P']
pt=[(.09,2.22),(2.83,4.2),(4.78,5.48),(6.04,9.9),(10.30,12.68),(13.28,13.87),(14.40,14.91),(15.45,16.27),(16.65,17.67),(18.28,18.92),(19.42,20.64)]
r=re.findall(r'^P \d+ ([\d.]+) ([\d.]+) ',o,re.M)
for i,q in enumerate(P):
    a,b=pt[i] if i<len(pt) else map(float,r[i]);C[q]=['P.wav',a,b]
D=[l['i'] for l in L if l['w']=='D'];K=[l['i'] for l in L if l['w']=='K']
d=[(.03,3.61),(6.33,9.9),(12.3,16.02),(19.98,22.41),(26.24,31.44),(35.98,37.95),(41.89,48.65),(50.61,60.39),(63.85,66.38),(70.22,74.71),(77.16,79.24),(85.07,86.02),(89.18,91.93),(95.0,96.13)]
k=[(4.34,5.62),(10.84,11.59),(16.74,19.32),(23.02,25.52),(31.93,35.34),(38.62,41.29),(49.23,50.0),(61.23,63.2),(67.08,69.52),(75.74,76.49),(80.18,84.51),(86.78,88.6),(92.47,94.28)]
# order in the file is not script order for Pinky/Dadi inside a scene: match by script order of each voice
for i,q in zip(D,d):C[i]=['DK.wav',*q]
for i,q in zip(K,k):C[i]=['DK.wav',*q]
B=[l['i'] for l in L if l['w']=='B'];Rr=[l['i'] for l in L if l['w']=='R'];TT=[l['i'] for l in L if l['w']=='T']
for i,q in zip(B,[(.02,1.16),(3.46,5.87),(10.04,12.18),(19.27,20.97),(26.21,28.34)]):C[i]=['BR.wav',*q]
for i,q in zip(Rr,[(1.57,2.78),(6.28,9.64),(12.79,18.75),(21.59,25.72)]):C[i]=['BR.wav',*q]
C[TT[0]]=['BR.wav',29.10,31.30]
C={str(k):[v[0],round(max(0,v[1]-.04),2),round(v[2]+.07,2)] for k,v in C.items()}
json.dump(C,open('cuts.json','w'))
import os,scipy.io.wavfile as W,numpy as np
os.makedirs('/tmp/cl',exist_ok=True)
for l in L:
    f,a,b=C[str(l['i'])];sr,x=W.read('v/'+f);y=x[int(a*sr):int(b*sr)];W.write(f'/tmp/cl/{l["i"]:03d}.wav',sr,np.concatenate([np.zeros(sr//5,x.dtype),y,np.zeros(sr//3,x.dtype)]))
