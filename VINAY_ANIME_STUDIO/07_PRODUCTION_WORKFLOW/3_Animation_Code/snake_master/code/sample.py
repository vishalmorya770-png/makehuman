"""renders and joins the sample up to the end of the shots that are written: sample.py FILM"""
import sys,os;from pathlib import Path
K='/home/user/sm/kit/kaala-chashma-film';sys.path[:0]=[K,K+'/engine'];F=Path(sys.argv[1]).resolve();os.environ['FILM_DIR']=str(F);sys.argv=['film.py','sample',str(F)]
import film
if __name__=='__main__':
    Q,C=film.shots(F);import check;print('FAIL',check.run(F,Q,C,whole=False,quiet=True));f1=int(round(min(C.END,Q[-1][1])*C.FPS))
    if film.pieces(F,f1,3000):film.join(F,f1,'sample');print('DONE')
