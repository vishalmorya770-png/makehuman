"""clips jodo -> poori film. python3 join.py chunk i | final"""
import sys,os,subprocess,json,glob
import plan; ORD=plan.ORD; F=lambda g:f'clips/{g}.mp4'
E='-c:v libx264 -preset veryfast -tune animation -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv'.split()
K=8; n=len(ORD); part=[ORD[i*n//K:(i+1)*n//K] for i in range(K)]
if sys.argv[1]=='chunk':
    i=int(sys.argv[2]); open(f'clips/l{i}.txt','w').write(''.join(f"file '{g}.mp4'\n" for g in part[i]))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'clips/l{i}.txt','-filter_complex','[0:v]split=2[a][b];[b]scale=1280:720:flags=lanczos[c]','-map','[a]',*E,'-crf','19','-maxrate','9M','-bufsize','18M','-g','48','-threads','2',f'clips/A{i}.mp4','-map','[c]',*E,'-crf','23','-maxrate','2.2M','-bufsize','4.4M','-g','48','-threads','2',f'clips/B{i}.mp4'],check=True); print('hissa',i)
else:
    for X,o,ab in(('A','film_full.mp4','256k'),('B','film_phone.mp4','160k')):
        open(f'clips/{X}.txt','w').write(''.join(f"file '{X}{i}.mp4'\n" for i in range(K)))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'clips/{X}.txt','-i','fmix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a',ab,'-ar','48000','-shortest','-movflags','+faststart','-metadata','title=The Camera That Photographed Tomorrow',o],check=True); print(o,os.path.getsize(o)/1e6)
