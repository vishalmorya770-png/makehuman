import cv2,numpy as np,onnxruntime as ort,sys,os,json
D='/home/user/film/m/'; so=ort.SessionOptions(); so.intra_op_num_threads=int(os.environ.get('NT','3')); _S={}; so.enable_cpu_mem_arena=False; so.enable_mem_pattern=False
def S(n):
    if n not in _S: _S[n]=ort.InferenceSession(D+n,so,providers=['CPUExecutionProvider'])
    return _S[n]
def person(im):
    """anime person matte 0..1"""
    h,w=im.shape[:2]; s=1024; k=s/max(h,w); a=cv2.resize(im,(int(w*k),int(h*k)),interpolation=cv2.INTER_AREA); c=np.zeros((s,s,3),np.float32); y0=(s-a.shape[0])//2;x0=(s-a.shape[1])//2; c[y0:y0+a.shape[0],x0:x0+a.shape[1]]=a[...,::-1]/255.
    n=S('isnet-anime.onnx'); i=n.get_inputs()[0]; c=(c-np.array([.485,.456,.406],np.float32))/1.0
    m=n.run(None,{i.name:c.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]; m=(m-m.min())/(m.max()-m.min()+1e-6)
    return cv2.resize(m[y0:y0+a.shape[0],x0:x0+a.shape[1]],(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
def depth(im):
    n=S('depth_anything_v2_vits.onnx'); a=cv2.resize(im,(518,518),interpolation=cv2.INTER_AREA)[...,::-1]/255.; a=(a-np.array([.485,.456,.406]))/np.array([.229,.224,.225])
    d=np.squeeze(n.run(None,{n.get_inputs()[0].name:a.transpose(2,0,1)[None].astype(np.float32)})[0]); d=(d-np.percentile(d,1))/(np.percentile(d,99)-np.percentile(d,1)+1e-6); return cv2.resize(d.astype(np.float32),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)
class Sam:
    def __init__(s,im,cache=None):
        s.h,s.w=im.shape[:2]; k=1024/max(s.h,s.w); s.k=k; a=cv2.resize(im,(round(s.w*k),round(s.h*k)),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32)
        b=np.zeros((684,1024,3),np.float32); b[:a.shape[0],:a.shape[1]]=a; s.sz=a.shape[:2]; a=b; f=cache and f'/home/user/film/c/{cache}_emb.npy'
        if f and os.path.exists(f): s.e=np.load(f).astype(np.float32); return
        e=S('sam_vit_b_01ec64.encoder.onnx'); s.e=e.run(None,{e.get_inputs()[0].name:a})[0]
        if f: np.save(f,s.e.astype(np.float16))
    def __call__(s,pos,neg=(),box=None,which=None):
        P=[(x*s.w*s.k,y*s.h*s.k) for x,y in pos]+[(x*s.w*s.k,y*s.h*s.k) for x,y in neg]; L=[1]*len(pos)+[0]*len(neg)
        if box: P+=[(box[0]*s.w*s.k,box[1]*s.h*s.k),(box[2]*s.w*s.k,box[3]*s.h*s.k)]; L+=[2,3]
        else: P+=[(0,0)];L+=[-1]
        d=S('sam_vit_b_01ec64.decoder.onnx'); r=d.run(None,dict(image_embeddings=s.e,point_coords=np.array(P,np.float32)[None],point_labels=np.array(L,np.float32)[None],mask_input=np.zeros((1,1,256,256),np.float32),has_mask_input=np.zeros(1,np.float32),orig_im_size=np.array([684,1024],np.float32)))
        m,sc=r[0],r[1]; j=int(np.argmax(sc[0])) if which is None else which; l=cv2.resize(m[0,j][:s.sz[0],:s.sz[1]],(s.w,s.h),interpolation=cv2.INTER_CUBIC); return 1/(1+np.exp(-l.clip(-20,20))).astype(np.float32),float(sc[0,j])
_L=None
def lama(im,mask,W=960):
    """fill mask (0/1) with believable background"""
    global _L; import subprocess,tempfile
    if _L is None: _L=subprocess.Popen(['/home/user/mm/root/envs/l/bin/python','/home/user/film/lamaw.py'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True); _L.stdout.readline()
    h,w=im.shape[:2]; k=W/w; hh=int(round(h*k/8))*8; ww=int(round(W/8))*8
    a=cv2.resize(im,(ww,hh),interpolation=cv2.INTER_AREA)[...,::-1]/255.; m=(cv2.resize(mask.astype(np.float32),(ww,hh),interpolation=cv2.INTER_AREA)>.02).astype(np.float32)
    f=tempfile.mktemp(suffix='.npz'); np.savez(f,a=a.transpose(2,0,1)[None].astype(np.float32),m=m[None,None]); _L.stdin.write(f+'\n'); _L.stdin.flush(); _L.stdout.readline(); o=np.load(f+'.o.npy').transpose(1,2,0)[...,::-1]; os.remove(f); os.remove(f+'.o.npy')
    o=cv2.resize((o*255).clip(0,255).astype(np.uint8),(w,h),interpolation=cv2.INTER_CUBIC); q=cv2.GaussianBlur((mask>.02).astype(np.float32),(0,0),2)[...,None]; return (im*(1-q)+o*q).astype(np.uint8)
