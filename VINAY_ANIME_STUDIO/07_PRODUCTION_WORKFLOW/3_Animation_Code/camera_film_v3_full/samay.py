"""shuruaat (0-75.62, manzoor namuna) ka samay -> poori film ka samay"""
import json,re,numpy as np
from scipy.interpolate import PchipInterpolator
_o=json.load(open('/home/user/kc/namuna/lines.json'));_n=json.load(open('/home/user/kc/lines.json'))
W_=[w for l in _n['lines'][:15] for w in l['w']];N0=77.28;P=[(0.,0.)];k=0
for a,b,t in _o['lines']:
    n=len(t.split());c=lambda q:re.sub(r'[^\u0900-\u097f]','',q)
    assert c(W_[k][0])==c(t.split()[0]) and c(W_[k+n-1][0])==c(t.split()[-1]),(t,W_[k],W_[k+n-1]);P+=[(a,W_[k][1]),(b,W_[k+n-1][2])];k+=n
assert k==len(W_),(k,len(W_));P[-1]=(75.62,N0);P=np.array(P)
Q=[P[0]]
for p in P[1:]:
    if p[0]-Q[-1][0]>.25 and p[1]-Q[-1][1]>.12:Q.append(p)
Q=np.array(Q);aage=PchipInterpolator(Q[:,0],Q[:,1]);peeche=PchipInterpolator(Q[:,1],Q[:,0])
naya=lambda t:float(aage(min(75.62,max(0.,t)))+max(0.,t-75.62));purana=lambda t:float(peeche(min(N0,max(0.,t)))+max(0.,t-N0))
if __name__=='__main__':
    for (a,b),(c,d) in zip(Q,Q[1:]):print(f'{a:.2f}-{c:.2f} -> {b:.2f}-{d:.2f}  x{(d-b)/(c-a):.2f}')
