import sys,time,ncnn,numpy as np,cv2,glob,os
D='/home/user/film/m/esr/models/'
def net(n):
    N=ncnn.Net();N.opt.use_vulkan_compute=False;N.opt.num_threads=int(os.environ.get('NT','4'));N.load_param(D+n+'.param');N.load_model(D+n+'.bin');return N
def up(N,img,T=200,pad=12,s=4):
    h,w=img.shape[:2];o=np.zeros((h*s,w*s,3),np.uint8);src=cv2.copyMakeBorder(img,pad,pad,pad,pad,cv2.BORDER_REFLECT_101)
    for y in range(0,h,T):
        for x in range(0,w,T):
            hh,ww=min(T,h-y),min(T,w-x);t=src[y:y+hh+2*pad,x:x+ww+2*pad];a=np.ascontiguousarray(t[...,::-1].transpose(2,0,1).astype(np.float32)/255)
            ex=N.create_extractor();ex.input(N.input_names()[0],ncnn.Mat(a).clone());_,r=ex.extract(N.output_names()[0]);r=np.clip(np.array(r)*255+.5,0,255).astype(np.uint8).transpose(1,2,0)[...,::-1]
            o[y*s:(y+hh)*s,x*s:(x+ww)*s]=r[pad*s:(pad+hh)*s,pad*s:(pad+ww)*s]
    return o
