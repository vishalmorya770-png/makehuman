"""bina khinchi awaaz: vo_G1.wav (asli recording) -> vo_final.wav, lines.json. shabd jaise bole gaye waise hi; sirf beech ki chuppi badalti hai.
rang: bas do halke tone knob (3.6 kHz se upar +4.5 dB, 300 Hz se neeche +3 dB), koi FIR/EQ match nahi, koi tempo badlaav nahi."""
import numpy as np,soundfile as sf,json
from scipy.signal import resample_poly,lfilter
x,sr=sf.read('vo_G1.wav');x=resample_poly(x,2,1);sr=48000
def shelf(f,g,S=.7):
    A=10**(g/40);w=2*np.pi*f/sr;c=np.cos(w);al=np.sin(w)/2*np.sqrt((A+1/A)*(1/S-1)+2);r=2*np.sqrt(A)*al
    b=[A*((A+1)+(A-1)*c+r),-2*A*((A-1)+(A+1)*c),A*((A+1)+(A-1)*c-r)];a=[(A+1)-(A-1)*c+r,2*((A-1)-(A+1)*c),(A+1)-(A-1)*c-r];return np.array(b)/a[0],np.array(a)/a[0]
def low(f,g,S=.7):
    A=10**(g/40);w=2*np.pi*f/sr;c=np.cos(w);al=np.sin(w)/2*np.sqrt((A+1/A)*(1/S-1)+2);r=2*np.sqrt(A)*al
    b=[A*((A+1)-(A-1)*c+r),2*A*((A-1)-(A+1)*c),A*((A+1)-(A-1)*c-r)];a=[(A+1)+(A-1)*c+r,-2*((A-1)+(A+1)*c),(A+1)+(A-1)*c-r];return np.array(b)/a[0],np.array(a)/a[0]
y=lfilter(*shelf(3600,4.5),x);y=lfilter(*low(300,3.),y);y*=np.sqrt((x**2).mean()/(y**2).mean());x=y
O=json.load(open('lines_old.json'))['lines']
R=[(.32,2.29),(2.73,5.28),(6.,7.87),(8.25,10.48),(11.15,13.66),(14.33,15.99),(16.66,18.23),(18.93,20.18),(20.75,21.89),(22.92,24.57),(25.16,26.12),(26.72,27.84),(28.66,29.55),(30.21,32.),(32.84,35.75),(36.38,36.81),(37.40,39.30),(39.91,41.79),(42.34,44.41),(44.55,48.22),(48.99,52.20),(53.,55.69),(56.08,61.20),(61.53,66.63),(67.14,70.11),(70.40,73.32)]
e=np.convolve(x**2,np.ones(960)/960,'same');i0,i1=int(71.93*sr),int(72.01*sr);q=(i0+int(e[i0:i1].argmin()))/sr;print('comma',round(q,2))
END=75.62;Y=np.zeros(int(END*sr));L=[];S=[];p=0.
for i,((a,b),(ta,tb,t)) in enumerate(zip(R,O)):
    cont=i>0 and a-R[i-1][1]<.2                       # ek hi saans mein bola: jodkar rakho
    s=L[-1][1]+a-R[i-1][1] if cont else max(ta,(L[-1][1]+.26) if L else 0);L.append([round(s,2),round(s+b-a,2),t]);S.append((a,b,s,cont))
c=S[-1];C=.50;S[-1]=(c[0],q,c[2],c[3]);S.append((q,c[1],c[2]+q-c[0]+C,False));L[-1][1]=round(L[-1][1]+C,2)
for k,(a,b,s,cont) in enumerate(S):
    n=S[k+1] if k+1<len(S) else (1e9,0,END,False);pre=0. if cont else min(.09,(a-S[k-1][1])/2 if k else .09);pre=0. if k==len(S)-1 else pre
    post=n[0]-b if n[3] else min(.30,n[0]-b-.09 if k<len(S)-2 else (.0 if k==len(S)-2 else .3),n[2]-.09-(s+b-a));post=max(post,0.)
    z=x[int((a-pre)*sr):int((b+post)*sr)].copy()
    if not cont:f=int(.008*sr);z[:f]*=np.linspace(0,1,f)
    if not n[3]:f=int(min(.05,post if post>.02 else .008)*sr);z[-f:]*=np.linspace(1,0,f)
    j=int(round((s-pre)*sr));z=z[:len(Y)-j];Y[j:j+len(z)]+=z
Y*=min(1,.93/np.abs(Y).max());sf.write('vo_final.wav',Y,sr,subtype='PCM_24')
cm=S[-1][2];json.dump(dict(lines=L,end=END,comma=[round(cm-C,2),round(cm,2)]),open('lines.json','w'),ensure_ascii=False)
for (a,b,t),o in zip(L,O):print(f'{a:6.2f} {b:6.2f}  pehle {o[0]:6.2f} {o[1]:6.2f}  chup baad',t[:22])
print('peak',np.abs(Y).max(),'comma',cm-C,cm)
