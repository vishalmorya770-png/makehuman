import numpy as np,soundfile as sf,sys
x,sr=sf.read(sys.argv[1]);h=sr//200;m=len(x)//h;w=sr*15//1000;e=np.sqrt(np.convolve(x**2,np.ones(w)/w,'same')[::h][:m]+1e-12);db=20*np.log10(e);r=np.percentile(db,90)
sil=db<r-32;o=[];i=0
while i<m:
    if sil[i]:
        j=i
        while j<m and sil[j]:j+=1
        if (j-i)*.005>=.10:o.append((round(i*.005,2),round(j*.005,2)))
        i=j
    else:i+=1
p=0
for a,b in o+[(len(x)/sr,0)]:
    if a>p:print(f'{p:6.2f} - {a:6.2f}  ({a-p:.2f})   chup {b-a:.2f}')
    p=b
