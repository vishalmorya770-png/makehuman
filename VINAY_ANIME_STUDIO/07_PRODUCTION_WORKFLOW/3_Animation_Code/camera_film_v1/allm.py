import cv2,numpy as np,os,prep,sys
"""sab shots ke liye person matte aur depth (asli panel se, 960 par)"""
for g in range(11,260):
    f=f'../work/pdf/img/{g}.jpg'; o=f'c/{g}_m.npz'
    if not os.path.exists(f) or os.path.exists(o): continue
    im=cv2.resize(cv2.imread(f),(1376,774),interpolation=cv2.INTER_CUBIC); np.savez_compressed(o,p=(prep.person(im)*255).astype(np.uint8),d=(prep.depth(im)*255).astype(np.uint8)); print(g,flush=True)
