import sys,os;from pathlib import Path
K='/home/user/sm/kit/kaala-chashma-film';sys.path[:0]=[K,K+'/engine'];F=Path(sys.argv[1]).resolve();os.environ['FILM_DIR']=str(F);sys.argv=['film.py','check',str(F)]
import film;Q,C=film.shots(F)
for k,(a,b,f,cut,snd,li) in enumerate(Q):print(k,'line',li,f'{a:.2f}-{b:.2f}',f'{b-a:.2f}',cut,getattr(f,'bg','?'))
