"""paiband.txt ki har range dobara render karke hisse mein jodna. do kaam: render | jodo"""
import sys,math,subprocess,os
S=1155;R=[tuple(map(float,l.split())) for l in open(sys.argv[2] if len(sys.argv)>2 else 'paiband.txt') if l.strip()];J=[]
for a,b in R:
    f0=int(math.floor(a*24))-1;f1=int(math.ceil(b*24))+8
    while f0<f1:e=min(f1,(f0//S+1)*S);J.append((f0,e,f'seg/p_{f0}_{e}.mp4'));f0=e
if sys.argv[1]=='render':
    for f0,f1,o in J:
        if not os.path.exists(o):subprocess.run(['python3','kc.py','seg','seg/ptmp.mp4',str(f0),str(f1)],check=True);os.rename('seg/ptmp.mp4',o)
else:
    for k in sorted({j[0]//S for j in J}):
        q=sorted(j for j in J if j[0]//S==k);src=f'seg/s{k:02d}.mp4';dst=f'seg/j{k:02d}.mp4';F=[];inp=['-i',src];p=0;n=0;lab=''
        cnt=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().strip(','))
        for i,(f0,f1,o) in enumerate(q):
            inp+=['-i',o];a=f0-k*S;b=f1-k*S
            F.append(f'[0:v]trim=start_frame={p}:end_frame={a},setpts=PTS-STARTPTS[v{n}]');F.append(f'[{i+1}:v]setpts=PTS-STARTPTS[v{n+1}]');lab+=f'[v{n}][v{n+1}]';n+=2;p=b
        if p<cnt:F.append(f'[0:v]trim=start_frame={p}:end_frame={cnt},setpts=PTS-STARTPTS[v{n}]');lab+=f'[v{n}]';n+=1
        F.append(f'{lab}concat=n={n}:v=1:a=0,fps=24[o]')
        subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(F),'-map','[o]','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',dst],check=True)
        c2=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',dst],capture_output=True,text=True).stdout.strip().strip(','));print(k,cnt,c2,'theek' if cnt==c2 else 'GADBAD')
