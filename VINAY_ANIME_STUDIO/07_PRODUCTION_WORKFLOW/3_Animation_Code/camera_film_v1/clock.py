import cv2,numpy as np
from math import sin,cos,pi
C={1:(917,344,40,43),2:(1469,300,84,83),3:(1213,219,73,70),9:(1365,145,74,74)}
def clock(im,n,h=11,m=47):
    """ghadi ko 11:47 par lana"""
    cx,cy,rx,ry=C[n]; S=4; f=im.astype(np.float32); Y,X=np.mgrid[0:im.shape[0],0:im.shape[1]]; e=((X-cx)/rx)**2+((Y-cy)/ry)**2
    y0,y1,x0,x1=cy-2*ry,cy+2*ry,cx-2*rx,cx+2*rx; y0=max(0,y0); q=f[y0:y1,x0:x1]; ee=e[y0:y1,x0:x1]; lum=q.mean(2); ins=ee<.93; med=np.median(lum[ins]); ok=(ins&(lum>med*.86)).astype(np.float32)
    s=rx*.22; n_=cv2.GaussianBlur(q*ok[...,None],(0,0),s); d=cv2.GaussianBlur(ok,(0,0),s)[...,None]; b=n_/np.maximum(d,1e-3); a=np.clip((.955-ee)*12,0,1)[...,None]; q=q*(1-a)+b*a
    L=np.zeros((q.shape[0]*S,q.shape[1]*S),np.uint8); ox,oy=(cx-x0)*S,(cy-y0)*S
    P=lambda ang,r:(int(ox+sin(ang)*rx*r*S),int(oy-cos(ang)*ry*r*S))
    for i in range(12): cv2.line(L,P(i*pi/6,.80),P(i*pi/6,.90 if i%3 else .92),255,int(rx*(.05 if i%3 else .075)*S),cv2.LINE_AA)
    am=m*pi/30; ah=(h+m/60)*pi/6
    def hand(a,r,w):
        u=np.array([sin(a)*rx,-cos(a)*ry]); v=np.array([cos(a)*rx,sin(a)*ry]); o=np.array([ox,oy]); pts=np.array([o-u*.14*S-v*w*.5*S,o+u*r*.55*S-v*w*S,o+u*r*S,o+u*r*.55*S+v*w*S,o-u*.14*S+v*w*.5*S]); cv2.fillPoly(L,[pts.astype(np.int32)],255,cv2.LINE_AA)
    hand(ah,.50,.055); hand(am,.76,.035); cv2.circle(L,(ox,oy),int(rx*.075*S),255,-1,cv2.LINE_AA)
    l=cv2.resize(L,(q.shape[1],q.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255*.92; q=q*(1-l)+np.float32([26,22,24])*l; f[y0:y1,x0:x1]=q; return f.clip(0,255).astype(np.uint8)
