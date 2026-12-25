import glob,os,re
import json; C=json.load(open('cues.json')); O={g:d for g,a,d in C['O']}; done=[int(os.path.basename(f)[:-4]) for f in glob.glob('clips/[0-9]*.mp4') if '.t.' not in f]; T=sum(O.values()); D=sum(O[g] for g in done); import time; t0=min(os.path.getmtime(f) for f in glob.glob('clips/*.lock')); print(len(done),'shot',round(D/T*100,1),'%', 'max',max(done) if done else 0, 'aakaar MB',round(sum(os.path.getsize(f'clips/{g}.mp4') for g in done)/1e6))
print([l.strip()[:300] for f in glob.glob('log/ren?.log') for l in open(f) if 'FAIL' in l])
