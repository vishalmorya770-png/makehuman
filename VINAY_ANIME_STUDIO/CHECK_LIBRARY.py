"""python3 CHECK_LIBRARY.py : MANIFEST.csv se har file milata hai. Kuch bhi badalta nahi."""
import csv,hashlib,os,sys
R=os.path.dirname(os.path.abspath(__file__));bad=0;n=0;known=set()
for r in csv.DictReader(open(os.path.join(R,'MANIFEST.csv'),encoding='utf-8')):
    p=os.path.join(R,r['path']);known.add(r['path']);n+=1
    if not os.path.exists(p): print('GAYAB:',r['path']);bad+=1;continue
    if hashlib.sha256(open(p,'rb').read()).hexdigest()!=r['sha256']: print('BADLI HUI:',r['path']);bad+=1
for d,ds,fs in os.walk(R):
    ds[:]=[x for x in ds if x not in('.git','__pycache__')]
    for f in fs:
        q=os.path.relpath(os.path.join(d,f),R).replace(os.sep,'/')
        if q not in known and q!='MANIFEST.csv': print('Nayi file, list mein nahi:',q)
print(f'{n-bad} / {n} files sahi hain');sys.exit(bool(bad))
