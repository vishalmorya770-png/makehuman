import mediapipe as mp, cv2, numpy as np, json, glob, os, sys
from mediapipe.tasks import python as P
from mediapipe.tasks.python import vision as V
o=V.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path='/home/user/film/m/face_landmarker.task'),num_faces=4,min_face_detection_confidence=.2,min_face_presence_confidence=.2,output_facial_transformation_matrixes=False)
L=V.FaceLandmarker.create_from_options(o)
R={}
for f in sorted(glob.glob('/home/user/work/pdf/img/*.jpg'),key=lambda f:int(os.path.basename(f)[:-4])):
    im=cv2.imread(f); h,w=im.shape[:2]; big=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); out=[]
    # poori tasveer aur overlapping crops
    for (x0,y0,x1,y1) in [(0,0,1,1),(0,0,.6,.7),(.4,0,1,.7),(.2,0,.8,.7),(0,.3,.6,1),(.4,.3,1,1),(.2,.3,.8,1)]:
        a=big[int(y0*2*h):int(y1*2*h),int(x0*2*w):int(x1*2*w)]; a=np.ascontiguousarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))
        r=L.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=a))
        for fl in r.face_landmarks:
            p=np.array([[x0+q.x*(x1-x0),y0+q.y*(y1-y0),q.z*(x1-x0)] for q in fl]); c=p[:,:2].mean(0); s=np.ptp(p[:,0])
            if all(np.hypot(*(c-u['c']))>.35*max(s,u['s']) for u in out): out.append(dict(c=c,s=s,p=p))
    R[os.path.basename(f)[:-4]]=[u['p'].round(4).tolist() for u in out]
json.dump(R,open('/home/user/film/lm.json','w')); print(sum(1 for v in R.values() if v),'images with faces of',len(R))
