import sys,os,glob,time
sys.path.insert(0,'/home/user/sm/kit/kaala-chashma-film/engine')
import art,cv2
first='SN6 C3 C4 C7 C8 PE1 PE2 SN5 PE5 PE3 SN1 SN2 SN3 SN4 MA1 MA2 OB1 OB2 PE6 C5 C6 NR1 NR2 KV1 KV2 KV3 KV4 MM1 NF1 OB3 SP1 C1 C2'.split()
for n in first:
    f=glob.glob(f'/home/user/sm/png/{n}_*.png')[0];o=f'/home/user/sm/big/{n}.png'
    if os.path.exists(o):continue
    t=time.time();im=art.upscale(art.read(f)[...,:3]);cv2.imwrite(o+'.tmp.png',im);os.rename(o+'.tmp.png',o);print(n,round(time.time()-t),flush=True)
