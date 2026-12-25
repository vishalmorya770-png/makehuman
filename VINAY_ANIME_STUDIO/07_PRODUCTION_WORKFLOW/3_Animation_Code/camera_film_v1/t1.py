from prep import *; import time
for s in (2,4,8):
    im=cv2.imread(f'u/{s}.jpg'); t=time.time(); m=person(im); t1=time.time(); d=depth(im); t2=time.time(); print(s,round(t1-t,1),round(t2-t1,1),flush=True); cv2.imwrite(f't_m{s}.jpg',np.hstack([cv2.resize(q,(640,360)) for q in (im,cv2.cvtColor((m*255).astype(np.uint8),8),cv2.applyColorMap((d*255).astype(np.uint8),2))]))
t=time.time(); im=cv2.imread('u/2.jpg'); sm=Sam(im); print('sam enc',time.time()-t); m,c=sm([(.41,.45),(.40,.36)]); print(c)
cv2.imwrite('t_sam.jpg',cv2.resize((im*(.3+.7*m[...,None])).astype(np.uint8),(960,540)))
