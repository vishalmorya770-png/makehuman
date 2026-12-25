import numpy as np,cv2,glob
from PIL import Image,ImageDraw
T='/root/.claude/projects/-home-user/0a360e45-61ec-5eae-b516-1973070b82eb/tool-results/mcp-remote-devices-blob-1798085109075-'
t=[np.array(Image.open(T+n+'.jpg').convert('RGB')) for n in ('n6aqmu','an7bwf','5srit0','f0tds2')]
full=np.vstack([np.hstack(t[:2]),np.hstack(t[2:])]); Image.fromarray(full).save('art_v3_2560.png')
a=full.astype(np.float32)/255; H,W=a.shape[:2]
R,G,B=a[...,0],a[...,1],a[...,2]
ss=lambda x,lo,hi:(lambda t:t*t*(3-2*t))(np.clip((x-lo)/(hi-lo),0,1))

def P(pts,blur,off=(0,0)):
    im=Image.new('L',(W,H),0); ImageDraw.Draw(im).polygon([(x+off[0],y+off[1]) for x,y in pts],fill=255)
    return cv2.GaussianBlur(np.array(im).astype(np.float32)/255,(0,0),blur)
BR=(1280,720)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
# painted form shadows (soft brush edges): outer cheek and jaw, temple, ear, neck, collar and shoulder
cheek=P([(1130,60),(1042,140),(1030,215),(1006,262),(968,310),(912,356),(850,396),(790,424),(830,460),(960,400),(1080,300),(1150,170)],9,BR)
temple=P([(2322,430),(2338,560),(2330,640),(2322,700),(2345,770),(2440,770),(2440,430)],14)
ear=P([(2378,640),(2440,640),(2500,640),(2500,890),(2372,890),(2372,760)],5)
neck=P([(700,372),(760,425),(840,440),(920,412),(1000,350),(1055,300),(1062,330),(1080,470),(1030,600),(985,628),(905,600),(930,520),(860,505),(760,470),(712,430)],10,BR)
coat=P([(1050,300),(1090,470),(1050,560),(1035,740),(1300,740),(1300,300)],16,BR)
form=1-(1-.62*cheek)*(1-.55*temple)*(1-.80*ear)*(1-.55*neck)*(1-.62*coat)
# light falls off smoothly with distance from the glasses, more on the far side
dist=np.sqrt(((xx-2010)/1.0)**2+((yy-860)/.92)**2)
fall=ss(dist,230,760)*(.34+.50*ss(xx,1980,2480))+.34*ss(xx,2090,2400)
m=np.clip(1-(1-form)*(1-np.clip(fall,0,1)),0,1)*.92
# right side of the figure below the hair
sil=np.maximum(P([(2000,300),(2230,370),(2300,470),(2362,560),(2388,640),(2396,662),(2420,665),(2470,655),(2500,690),(2500,722),(2000,722)],1.2),
  P([(700,0),(1217,-6),(1212,50),(1183,118),(1142,160),(1098,168),(1082,200),(1062,240),(1058,322),(1112,332),(1165,378),(1210,430),(1216,470),(1300,506),(1300,740),(700,740)],1.2,BR))
warm=((cv2.GaussianBlur(R-B,(0,0),1.5)>.075)).astype(np.uint8)
K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
warm=cv2.dilate(cv2.morphologyEx(warm,cv2.MORPH_CLOSE,K(16)),K(4)).astype(np.float32)
body=P([(1905,1290),(1960,1345),(2060,1400),(2180,1405),(2270,1370),(2318,1320),(2560,1200),(2560,1440),(1905,1440)],3)
eye=P([(2166,712),(2180,690),(2205,672),(2240,664),(2275,668),(2300,684),(2308,692),(2290,722),(2262,740),(2225,744),(2190,736)],2)
skin=P([(2070,640),(2360,640),(2360,770),(2070,770)],3)
warm=cv2.GaussianBlur(np.maximum(warm,np.maximum(body>.5,skin>.5).astype(np.float32)),(0,0),1.5)
glasses=P([(690,40),(812,70),(870,50),(1070,42),(1092,55),(1085,95),(1062,125),(1050,190),(1020,225),(960,242),(890,238),(838,205),(805,130),(785,100),(690,110)],2,BR)
wis=Image.new('L',(W,H),0); dw=ImageDraw.Draw(wis)
for pts,wd in [([(985,165),(1012,135),(1040,118),(1090,122),(1130,150),(1180,152),(1230,128),(1290,82)],22),([(960,200),(1000,245),(1060,262),(1110,255),(1150,235),(1200,230)],18),([(1000,250),(1050,295),(1100,292)],8)]:
    dw.line([(x+1280,y+720) for x,y in pts],fill=255,width=wd,joint='curve')
wis=cv2.GaussianBlur(np.array(wis).astype(np.float32)/255,(0,0),5)
sil=np.maximum(sil,P([(560,2000),(560,0),(0,0),(0,2000)],1,BR)*0+(xx<2010)*1.0)
w=m*sil*warm*(1-glasses)*(1-.92*np.clip(wis*1.25,0,1))*(1-.55*eye)
bounce=np.exp(-(((xx-2205)/140)**2+((yy-975)/62)**2)); w=w*(1-.55*bounce)
lum=(R*.35+G*.5+B*.15)[...,None]
sh=a*np.array([.32,.325,.49])*.82+lum*np.array([.028,.058,.135])
out=a*(1-w[...,None])+sh*w[...,None]
# cold blue rim light where the drawing already has a pale edge
rim=ss(lum[...,0],.55,.72)*(1-ss(R-B,.20,.34))*ss(xx,2290,2330)*((yy>850)|(xx>2400))*(1-glasses)*(1-np.clip(wis*1.6,0,1))*(yy<1300)
rim=cv2.GaussianBlur(rim.astype(np.float32),(0,0),1.2)[...,None]
out=out*(1-rim)+np.array([.42,.68,1.])*rim*.72
# --- golden key light on the hand and the left of the face
gl=np.exp(-(((xx-1830)/330)**2+((yy-860)/300)**2))*(1-.8*m)*(1-ss(xx,2060,2260))
lit=gl*ss(R-B,.12,.35)
out=1-(1-out)*(1-np.clip(lit[...,None]*np.array([.40,.235,.03])*.62,0,1))
# --- bloom from the energy
br=np.clip(ss(R,.8,1)*ss(G,.6,.85)*ss(R-B,.22,.5),0,1)
near=np.exp(-(((xx-2010)/700)**2+((yy-860)/420)**2)); br=br*near
src=a*br[...,None]
bl=sum(cv2.GaussianBlur(src,(0,0),s)*k for s,k in ((10,.45),(34,.75),(95,1.15)))
out=1-(1-np.clip(out,0,1))*(1-np.clip(bl*np.array([1,.74,.26]),0,1))
# --- backdrop: deeper navy, with a vignette
bgm=1-ss(R-B,-.02,.14); dk=.98+.02*ss(xx,900,2100)
out=out*(1-(1-dk)*bgm)[...,None]
v=1-.26*np.clip((((xx-1500)/1650)**2+((yy-700)/1000)**2)-.35,0,1); out*=v[...,None]
# --- colour finish: contrast and saturation
g=out.mean(-1,keepdims=True); out=g+(out-g)*1.12
out=np.clip(out,0,1); out=out*.55+(out*out*(3-2*out))*.45
# light sharpen
out=np.clip(out+(out-cv2.GaussianBlur(out,(0,0),2.2))*.55,0,1)
# --- extra floating particles, kept off the face
rng=np.random.default_rng(12); p=np.zeros((H,W),np.float32); d=np.zeros((H,W),np.float32)
for i in range(95):
    x=rng.uniform(30,2540); y=rng.uniform(40,1420); r=rng.choice([2,2.6,3.4,5,8],p=[.36,.28,.2,.12,.04])
    if 1480<x<2470 and y>30 and not(x<1750 and y<560): continue
    cv2.circle(p,(int(x*8),int(y*8)),int(r*8),float(rng.uniform(.5,1)),-1,cv2.LINE_AA,3)
halo=cv2.GaussianBlur(p,(0,0),9)*2.2; core=cv2.GaussianBlur(p,(0,0),1.3)
out=1-(1-out)*(1-np.clip(halo[...,None]*np.array([1,.58,.12])*.8,0,1))*(1-np.clip(core[...,None]*np.array([1,.86,.45]),0,1))
Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8)).save('art_graded2.png')
Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8)).resize((1280,720),Image.LANCZOS).save('art_graded2_s.png')
