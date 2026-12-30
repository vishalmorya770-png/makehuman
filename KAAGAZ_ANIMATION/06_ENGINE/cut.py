# split each character's file into its lines: longest silences between consecutive lines guided by whisper-free energy
import json,numpy as np,sys,scipy.io.wavfile as W
L=json.load(open('lines.json'))
out={}
def env(x,sr,h=.01):
    n=int(sr*h);m=len(x)//n;return np.sqrt((x[:m*n].reshape(m,n)**2).mean(1)+1e-12)
def segs(f,mn):
    sr,x=W.read(f);x=x.astype(float)/32768;x=x if x.ndim==1 else x.mean(1);e=env(x,sr);db=20*np.log10(e/np.percentile(e,97));on=db>-34
    s=[];i=0
    while i<len(on):
        if on[i]:
            j=i;g=0
            while j<len(on) and g<mn*100:
                g=0 if on[j] else g+1;j+=1
            j-=g
            if j-i>=6:s.append([i/100,j/100])
            i=j+1
        else:i+=1
    return s,x,sr
for w in 'PMA':
    ln=[l for l in L if l['w']==w]
    for mn in np.arange(.70,.20,-.01):
        s,x,sr=segs(f'v/{w}.wav',mn)
        if len(s)>=len(ln):break
    print(w,len(ln),len(s),round(mn,2))
    for a,b in zip(ln,s[:12]):print('  ',a['s'],b,a['t'])
print('=== DP')
def align(ln,f,mn=.22):
    s,x,sr=segs(f,mn);n=len(ln);m=len(s)
    w=np.array([max(3,sum(1 for c in l['t'] if '\u0915'<=c<='\u0939' or '\u0904'<=c<='\u0914'))+1.5*l['t'].count(' ') for l in ln],float)
    voiced=sum(b-a for a,b in s);rate=voiced/w.sum()
    INF=1e9;D=np.full((n+1,m+1),INF);D[0,0]=0;B={}
    for i in range(n):
        for j in range(m):
            if D[i,j]>=INF:continue
            for k in range(j+1,min(m,j+9)+1):
                v=sum(b-a for a,b in s[j:k]);r=np.log((v+.15)/(w[i]*rate+.15));gap=(s[k][0]-s[k-1][1]) if k<m else 1
                c=D[i,j]+r*r*1.5+3*max(0,.62-gap)**1*2
                inn=max([s[q+1][0]-s[q][1] for q in range(j,k-1)] or [0]);c+=2.5*max(0,inn-.5)
                if c<D[i+1,k]:D[i+1,k]=c;B[i+1,k]=j
    k=m;o=[]
    for i in range(n,0,-1):
        j=B[i,k];o.append((s[j][0],s[k-1][1]));k=j
    return o[::-1]
R={}
for w in 'PMA':
    ln=[l for l in L if l['w']==w]
    for l,(a,b) in zip(ln,align(ln,f'v/{w}.wav')):R[l['i']]=[f'{w}.wav',round(a-.02,2),round(b+.05,2)];print(w,l['s'],round(a,2),round(b,2),l['t'])
s,x,sr=segs('v/DK.wav',.22)
dk=[l for l in L if l['w'] in 'DK']
for l,(a,b) in zip(dk,align(dk,'v/DK.wav')):R[l['i']]=['DK.wav',round(a-.02,2),round(b+.05,2)];print(l['w'],l['s'],round(a,2),round(b,2),l['t'])
br=[l for l in L if l['w'] in 'BRT'];br=sorted(br,key=lambda l:l['i'])
print([ (l['w'],l['t']) for l in br])
json.dump(R,open('cuts.json','w'))
