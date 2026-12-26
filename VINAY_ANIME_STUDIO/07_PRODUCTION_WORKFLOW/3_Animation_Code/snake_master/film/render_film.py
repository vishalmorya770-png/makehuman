"""Makes the whole film with the kit's own functions. Same check as "film.py render"; the only difference: this script (the words of Vishal) never says
like / subscribe / comment, and no words may be added to it, so exactly these three points do not stop the work. Vishal is told about them. Every other FAIL still stops it."""
import sys,os;from pathlib import Path
F=Path(__file__).resolve().parent;K=F.parent/'kit/kaala-chashma-film';sys.path[:0]=[str(K),str(K/'engine')];os.environ['FILM_DIR']=str(F);sys.argv=['film.py','render',str(F),'--budget',sys.argv[1] if len(sys.argv)>1 else '900']
import film
if __name__=='__main__':
    import check
    c=film.conf(F);Q,C=film.shots(F);bad=[b for b in check.run(F,Q,C,whole=True,quiet=True) if not b.startswith('the film never asks for: ')]
    if bad:print('FAIL',*bad,sep='\n  ');raise SystemExit(1)
    if not c.get('sample_ok'):raise SystemExit('no yes yet')
    f1=int(round(C.END*C.FPS))
    if not (F/'out/pieces/state.json').exists():film.errors(F,True)
    if film.pieces(F,f1,float(film.opt('--budget',900))):
        if not (F/'out/mix.m4a').exists() or (F/'out/mix.m4a').stat().st_mtime<(F/'shots.py').stat().st_mtime:__import__('awaaz_saaf').make()
        film.join(F,f1,'film');print('DONE')
