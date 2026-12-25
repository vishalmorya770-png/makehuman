import sys,time,glob,ncnn,numpy as np,cv2
net=ncnn.Net();net.opt.num_threads=4
p=[x for x in glob.glob('/tmp/up/m/*.param')][0];net.load_param(p);net.load_model(p[:-5]+'bin')
def up(img,T=160,pad=12):
    h,w=img.shape[:2];o=np.zeros((h*4,w*4,3),np.uint8)
    src=cv2.copyMakeBorder(img,pad,pad,pad,pad,cv2.BORDER_REFLECT_101)
    for y in range(0,h,T):
        for x in range(0,w,T):
            hh,ww=min(T,h-y),min(T,w-x);t=src[y:y+hh+2*pad,x:x+ww+2*pad]
            a=np.ascontiguousarray(t[...,::-1].transpose(2,0,1).astype(np.float32)/255)
            ex=net.create_extractor();ex.input(net.input_names()[0],ncnn.Mat(a));_,r=ex.extract(net.output_names()[0])
            r=np.clip(np.array(r)*255+.5,0,255).astype(np.uint8).transpose(1,2,0)[...,::-1]
            o[y*4:(y+hh)*4,x*4:(x+ww)*4]=r[pad*4:(pad+hh)*4,pad*4:(pad+ww)*4]
    return o
if __name__=='__main__':
    i=cv2.imread(sys.argv[1]);b=list(map(int,sys.argv[3].split(',')))
    i=i[b[1]:b[3],b[0]:b[2]];t=time.time();r=up(i);print(i.shape,r.shape,round(time.time()-t,1),'s');cv2.imwrite(sys.argv[2],r)
