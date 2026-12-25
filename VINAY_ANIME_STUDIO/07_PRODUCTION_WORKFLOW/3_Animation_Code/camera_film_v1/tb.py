"""har shot mein aawaz/sangeet/asar ka star (dB, aawaz ke ausat se)"""
import numpy as np,json; C=json.load(open('cues.json')); z=np.load('stem.npz'); pk=np.load('stempk.npz'); v,m,s,d=z['v'],z['m'],z['s'],z['d']; sp=d>.9; V=10*np.log10((v[sp]**2).mean()); L=lambda x:10*np.log10((x**2).mean()+1e-9)-V; o=[]
for g,a,dd in C['O']:
    i,j=int(a*4),max(int(a*4)+1,int((a+dd)*4)); q=sp[i:j]; vv=L(v[i:j][q]) if q.any() else -60; o.append((g,round(q.mean()*100),round(vv,0),round(L(m[i:j][q])if q.any() else -60,0),round(L(m[i:j][~q]) if (~q).any() else -60,0),round(L(s[i:j]),0),round(float((pk['v'][i:j]+0).max()),2),round(float(pk['m'][i:j].max()),2),round(float(pk['s'][i:j].max()),2)))
print('shot bol% aawaz|sangeet(bolte) (chup)|asar|shikhar v m s')
for k in range(0,len(o),3): print('   '.join(f'{x[0]:3d} {x[1]:3d}% {x[2]:4.0f}|{x[3]:4.0f} {x[4]:4.0f}|{x[5]:4.0f}|{x[6]:.2f} {x[7]:.2f} {x[8]:.2f}' for x in o[k:k+3]))
