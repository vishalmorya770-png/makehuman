"""lagataar frame: python3 patti.py video out.jpg shuru ant kadam [n]"""
import subprocess,sys,numpy as np,cv2
v,o,a,b,st=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:6]);n=int(sys.argv[6]) if len(sys.argv)>6 else 6;w=1920//n;h=w*9//16
r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',v,'-t',str(b-a),'-vf',f'fps={1/st:.5f},scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout;I=np.frombuffer(r,np.uint8).reshape(-1,h,w,3);I=[i.copy() for i in I]
for k,i in enumerate(I):cv2.putText(i,f'{a+k*st:.2f}',(4,14),0,.42,(0,255,255),1,cv2.LINE_AA)
while len(I)%n:I.append(I[-1]*0)
cv2.imwrite(o,np.vstack([np.hstack(I[k:k+n]) for k in range(0,len(I),n)]),[1,84])
