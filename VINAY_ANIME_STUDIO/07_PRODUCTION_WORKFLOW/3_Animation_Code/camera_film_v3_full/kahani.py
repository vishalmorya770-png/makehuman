"""poori film: shuruaat (manzoor namuna, naye samay par) + hissa 1 + hissa 2"""
import eng as E_,json,os,numpy as np
import shots as sh_,bhaag1,bhaag2
from samay import naya,purana,N0
END=E_.END
def _naya(f,a):
    def g(t,u,T_):
        T0=purana(T_) if T_<=N0 else 75.62+T_-N0;E_.MT=T_
        try:return f(max(0.,T0-a),u,T0)
        finally:E_.MT=None
    return g
A=[(naya(q[0]),_naya(q[2],q[0]),q[3]) for q in sh_.SHOTS_]
B=sorted([tuple(q) for q in bhaag1.S1],key=lambda q:q[0]);C=sorted([tuple(q) for q in bhaag2.S2],key=lambda q:q[0])
L=A+B+C
SHOTS=[(q[0],L[i+1][0] if i+1<len(L) else END,q[1],q[2]) for i,q in enumerate(L)]
for q in SHOTS:assert q[1]>q[0]+.2,q[:2]
E_.SHOTS=SHOTS;E_.STA=np.array([q[0] for q in SHOTS]);D=E_.D
E_.CAPS=[tuple(c) for c in json.load(open(D+'caps_full.json'))] if os.path.exists(D+'caps_full.json') else []
if __name__=='__main__':print(len(SHOTS),len(A),len(B),len(C),END,max(q[1]-q[0] for q in SHOTS))
