import json,re,difflib,sys
T=sorted(sum([json.load(open(f'vo/full_asr_{k}.json')) for k in(0,1)],[])); S='\n\n'.join(open(f'vo/p{k}.txt').read().strip() for k in range(1,6))
def sk(w):
    w=w.replace('़','').replace('ँ','ं').replace('क़','क')
    for a,b in(('ी','ि'),('ू','ु'),('ै','े'),('ौ','ो'),('ं',''),('्',''),('ण','न'),('श','स'),('ष','स'),('ढ','ड'),('ठ','ट'),('थ','त'),('ध','द'),('भ','ब'),('ख','क'),('घ','ग'),('छ','च'),('झ','ज'),('फ','प'),('यि','इ'),('ये','ए'),('यी','ई'),('ई','इ'),('ऊ','उ'),('ऐ','ए'),('औ','ओ')): w=w.replace(a,b)
    return w
n=lambda s:re.sub(r'[^\u0900-\u097f\w ]',' ',s).split()
A=n(S); B=[]; BT=[]
for a,b,t in T: w=n(t); B+=w; BT+=[a]*len(w)
m=difflib.SequenceMatcher(None,[sk(w) for w in A],[sk(w) for w in B],False); print(len(A),len(B),'milan',round(m.ratio(),3))
for o,i1,i2,j1,j2 in m.get_opcodes():
    if o!='equal' and sk(''.join(A[i1:i2]))!=sk(''.join(B[j1:j2])):
        r=difflib.SequenceMatcher(None,sk(''.join(A[i1:i2])),sk(''.join(B[j1:j2]))).ratio()
        if r<.72: print(round(BT[min(j1,len(BT)-1)]),' '.join(A[max(0,i1-2):i1]),'[',' '.join(A[i1:i2]),'] ->[',' '.join(B[j1:j2]),']')
