import sys,os,numpy as np,torch
torch.set_num_threads(int(os.environ.get('NT','3'))); L=torch.jit.load('/home/user/film/m/big-lama.pt',map_location='cpu').eval(); print('ready',flush=True)
for l in sys.stdin:
    f=l.strip(); z=np.load(f); 
    with torch.inference_mode(): o=L(torch.from_numpy(z['a']),torch.from_numpy(z['m']))[0].numpy()
    np.save(f+'.o.npy',o); print('ok',flush=True)
