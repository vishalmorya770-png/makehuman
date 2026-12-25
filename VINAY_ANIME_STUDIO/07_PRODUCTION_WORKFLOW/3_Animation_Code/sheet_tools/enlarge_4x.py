import sys,time; sys.path.insert(0,'../vp')
import ncnn, numpy as np
from PIL import Image
R='../mdl/sr_vulkan_model_realesrgan/models/'
def net(name='REALESRGAN_X4PLUSANIME_UP4X'):
    n=ncnn.Net(); n.opt.use_vulkan_compute=False; n.opt.num_threads=4
    n.load_param(R+name+'.param'); n.load_model(R+name+'.bin'); return n
N=net()
def up(im,tile=200,pad=12,s=4):
    a=np.asarray(im.convert('RGB')).astype(np.float32)/255; H,W,_=a.shape
    p=np.pad(a,((pad,pad),(pad,pad),(0,0)),'reflect'); out=np.zeros((H*s,W*s,3),np.float32)
    for y in range(0,H,tile):
        for x in range(0,W,tile):
            h=min(tile,H-y); w=min(tile,W-x)
            t=np.ascontiguousarray(p[y:y+h+2*pad,x:x+w+2*pad].transpose(2,0,1))
            ex=N.create_extractor(); ex.input('data',ncnn.Mat(t).clone()); r,o=ex.extract('output')
            o=np.array(o).transpose(1,2,0)
            out[y*s:(y+h)*s,x*s:(x+w)*s]=o[pad*s:(pad+h)*s,pad*s:(pad+w)*s]
    return Image.fromarray((out.clip(0,1)*255+.5).astype('uint8'))
if __name__=='__main__':
    f,o,box=sys.argv[1],sys.argv[2],[int(v) for v in sys.argv[3].split(',')]
    t=time.time(); im=Image.open(f).convert('RGB').crop(box); u=up(im); u.save(o)
    d=np.abs(np.asarray(u.resize(im.size,Image.BOX)).astype(int)-np.asarray(im).astype(int)); print(o,u.size,round(time.time()-t,1),'s mean diff',d.mean().round(2),'max',d.max())
