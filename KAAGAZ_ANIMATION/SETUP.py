# Rebuilds the full working folder of the film from this library.
#   python3 SETUP.py /path/to/NEW_FOLDER
# Needs: python3 (numpy scipy opencv-python), node + "npm i playwright" (chromium), ffmpeg. GIMP 2.10 only for the still pictures.
import sys,os,shutil,glob
H=os.path.dirname(os.path.abspath(__file__));D=os.path.abspath(sys.argv[1])
if os.path.exists(D) and os.listdir(D):sys.exit('Folder is not empty: '+D)
os.makedirs(D,exist_ok=True);j=os.path.join;E=j(H,'06_ENGINE')
for f in os.listdir(E):
    s=j(E,f);(shutil.copytree if os.path.isdir(s) else shutil.copy)(s,j(D,f))
shutil.copytree(j(D,'e4'),j(D,'e'));shutil.copytree(j(H,'07_STILL_PICTURE_TOOL','et2'),j(D,'et2'));shutil.copytree(j(H,'07_STILL_PICTURE_TOOL','gimp'),j(D,'gimp'))
os.makedirs(j(D,'cs'));shutil.copy(j(H,'07_STILL_PICTURE_TOOL','character_sheet.py'),j(D,'cs','mk.py'))
shutil.copytree(j(H,'03_VOICE','full_recordings'),j(D,'v'));shutil.copy(j(H,'05_STORY','script.txt'),D)
for q in('out/p','out/q','out/final'):os.makedirs(j(D,q))
os.makedirs('/tmp/tb',exist_ok=True);os.makedirs(j(D,'gimp','a'))
for f in glob.glob(D+'/**/*',recursive=True):
    if f.endswith(('.py','.sh','.js','.scm')) and os.path.isfile(f) and not f.endswith('three.js'):
        t=open(f,encoding='utf8').read();n=t.replace('/home/claude/ba',D).replace('/home/claude/g/',D+'/gimp/')
        if n!=t:open(f,'w',encoding='utf8').write(n)
print('Ready:',D);print('Try one second:  cd',j(D,'e4'),'&& node render.js s2 1600x900 0 24 ../out/test.mp4')
