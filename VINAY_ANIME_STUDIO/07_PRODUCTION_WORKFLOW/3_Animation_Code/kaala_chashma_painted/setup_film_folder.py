"""Kaala Chashma ki painted film ka kaam karne wala folder library se dobara banata hai.

python3 setup_film_folder.py NAYA_FOLDER

Banta hai: NAYA_FOLDER/sp (kati tasveerein), /u (badi jagahein), /sound (awaaz, timeline), aur saara code.
Phir:  cd NAYA_FOLDER && python3 film.py stills dekho.jpg 38.8 47.4
Chahiye: python3, ffmpeg, aur  pip install numpy scipy pillow opencv-python-headless
Cut-outs library mein normal transparent PNG hain. Film ka code premultiplied PNG padhta hai, ye script wahi banati hai."""
import json,os,re,shutil,sys
import numpy as np
from PIL import Image
if len(sys.argv)!=2: sys.exit(__doc__)
H=os.path.dirname(os.path.abspath(__file__));LIB=os.path.abspath(os.path.join(H,'..','..','..'))
K=os.path.abspath(sys.argv[1]);M=json.load(open(os.path.join(H,'film_files_map.json')))
for d in('sp','u','sound','snd','tavish-style'):os.makedirs(os.path.join(K,d),exist_ok=True)
for n,p in M['sprites'].items():
    q=np.array(Image.open(os.path.join(LIB,p)).convert('RGBA'));a=q[...,3:].astype(np.uint16)
    q[...,:3]=(q[...,:3]*a+127)//255;Image.fromarray(q).save(os.path.join(K,'sp',n+'.png'),compress_level=1)
for n in('boxes','burnt'):shutil.copy(os.path.join(H,f'sprite_{n}.json'),os.path.join(K,'sp',n+'.json'))
for n,p in M['places'].items():shutil.copy(os.path.join(LIB,p),os.path.join(K,'u',n+'.png'))
shutil.copy(os.path.join(LIB,'06_AUDIO/1_Narration/kaala_chashma_narration_final.mp3'),os.path.join(K,'sound','narration.mp3'))
shutil.copy(os.path.join(LIB,'05_STORY_AND_STORYBOARD/1_Kaala_Chashma/Script/kaala_chashma_timeline.json'),os.path.join(K,'sound','timeline.json'))
shutil.copy(os.path.join(H,'art.npz'),K)
F=os.path.join(H,'..','caption_font','mukta.ttf')
os.makedirs(os.path.join(K,'source'),exist_ok=True);shutil.copy(F,os.path.join(K,'source','mukta.ttf'))
for f in os.listdir(H):
    if f.endswith('.py') and f!=os.path.basename(__file__):
        s=open(os.path.join(H,f),encoding='utf-8').read().replace('/mnt/project-files/film03-kaala-chashma/',K+'/').replace('/tmp/k/',K+'/').replace("'/tmp/k'",repr(K))
        open(os.path.join(K,f),'w',encoding='utf-8').write(s)
print('Taiyaar:',K)
