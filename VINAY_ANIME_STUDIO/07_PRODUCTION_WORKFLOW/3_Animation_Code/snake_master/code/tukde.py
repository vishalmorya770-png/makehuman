"""renders the pictures of the preview in pieces (no voice): tukde.py FILM"""
import sys,os;from pathlib import Path
K='/home/user/sm/kit/kaala-chashma-film';sys.path[:0]=[K,K+'/engine'];F=Path(sys.argv[1]).resolve();os.environ['FILM_DIR']=str(F);sys.argv=['film.py','sample',str(F)]
import film
if __name__=='__main__':
    Q,C=film.shots(F);print(film.pieces(F,int(C.END*C.FPS),3000))
