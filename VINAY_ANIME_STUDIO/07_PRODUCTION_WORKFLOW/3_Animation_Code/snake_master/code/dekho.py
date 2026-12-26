"""see.py a b n [cols] | see.py @ t1 t2 ...  -> /tmp/w/y.jpg"""
import sys,os;from pathlib import Path
K='/home/user/sm/kit/kaala-chashma-film';sys.path[:0]=[K,K+'/engine'];F=Path('/home/user/sm/F');os.environ['FILM_DIR']=str(F);A=sys.argv[1:]
if A[0]=='@':T=[float(x) for x in A[1:]];cols=3
else:a,b,n=float(A[0]),float(A[1]),int(A[2]);T=[a+(b-a)*k/n for k in range(n)];cols=int(A[3]) if len(A)>3 else 4
sys.argv=['film.py','check',str(F)]
import film
if __name__=='__main__':
    Q,C=film.shots(F);film.look(F,[int(x*C.FPS) for x in T],[f'{x:.2f}' for x in T],Path('/tmp/w/y.jpg'),cols,{3:660,4:480,5:400,2:960}.get(cols,480))
