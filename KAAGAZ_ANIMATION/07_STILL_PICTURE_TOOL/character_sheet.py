import sys,asyncio,os
sys.path.insert(0,'/home/claude/ba/et2');os.chdir('/home/claude/ba/et2')
from cs import EX,HT
from playwright.sync_api import sync_playwright
D=[('dadi','दादी','पापा की माँ, घर की सबसे बड़ी','#4a78b8','#e4ebf4',
 'शांत और प्यारी, पर अपनी बात की पक्की। चालीस साल से रोज़ सुबह चार बजे दीया जलाती हैं।','चालीस साल में एक दिन नहीं छूटा।',
 ['सफेद साड़ी, नीली पट्टी','सफेद बाल, पीछे जूड़ा','दोनों हाथ में एक-एक कड़ा','माथे और गालों पर झुर्रियाँ'],
 [('त्वचा','#b87c55'),('बाल','#d9dce4'),('साड़ी','#f2ecdd'),('पट्टी','#4a78b8'),('कड़ा','#8a8f99')]),
('papa','पापा','नाम: दिनेश','#b8622e','#f6e6d6',
 'सीधे और नरम दिल। घर की हर चीज़ खुद ठीक करते हैं, और हर बार टेप से।','पक्का काम किया है।',
 ['नारंगी स्वेटर, बर्फी डिज़ाइन की दो लाइनें','नीचे क्रीम कुर्ता और कॉलर','मोटी काली मूँछ, हल्की दाढ़ी','स्लेटी पैंट, भूरे जूते'],
 [('त्वचा','#c08157'),('बाल','#26242a'),('स्वेटर','#b8622e'),('कुर्ता','#ece0bf'),('पैंट','#7f8288'),('जूते','#6b4027')]),
('maa','मम्मी','बबलू मामा की दीदी','#a2384f','#f6e0e4',
 'घर की असली कमान इन्हीं के हाथ में है। तेज़ दिमाग, तेज़ ज़ुबान, और हर बात पर ताना तैयार।','सब बाहर। अभी।',
 ['लाल-मैरून सूट, सुनहरी बूटी','पीला दुपट्टा, गले में और पीछे','लाल बिंदी, सिंदूर, पीछे जूड़ा','सुनहरी और लाल चूड़ियाँ'],
 [('त्वचा','#bd7f55'),('बाल','#2a1a17'),('सूट','#a2384f'),('बूटी','#d98a5a'),('दुपट्टा','#d9a13c'),('सलवार','#8c2c42')]),
('ankur','अंकुर','बड़ा बेटा','#3b8050','#def0e2',
 'खतरा सबसे पहले यही पहचानता है। डर लगता है, फिर भी दिमाग चलाता है और सबको बचाने में जुट जाता है।','चादर लाओ! गैस नीचे बैठती है।',
 ['हरी जैकेट, पीली किनारी','अंदर काली टी-शर्ट','काली पैंट, साइड में स्लेटी पट्टी','बिखरे काले बाल, सफेद जूते'],
 [('त्वचा','#c08258'),('बाल','#1b1a20'),('जैकेट','#4d9a63'),('किनारी','#f2d27a'),('पैंट','#34363f'),('जूते','#f4f3ee')]),
('pinky','पिंकी','छोटी बेटी','#cc4f80','#fbe1ec',
 'मासूम चेहरा, सीधे सवाल। बड़े जो बात छुपाते हैं, वही बात यह सबके सामने पूछ लेती है।','पापा... दरवाज़ा नहीं आया।',
 ['गुलाबी स्वेटर, बीच में क्रीम सितारा','दो चोटियाँ, लाल रिबन','फ़िरोज़ी पैंट','लाल जूते, सफेद मोज़े'],
 [('त्वचा','#c68a5f'),('बाल','#2b1813'),('स्वेटर','#e8709c'),('सितारा','#fff6dc'),('पैंट','#2f7f86'),('रिबन','#d6283a')]),
('mama','मामा','नाम: बबलू, मम्मी के भाई','#5a3a26','#f0e4d8',
 'खुशमिज़ाज, ज़ोर से बोलने वाले और जल्दी डर जाने वाले। घंटी पर हाथ रखकर भूल जाते हैं।','भूऽऽत!',
 ['भूरी सदरी, नीचे चेक की शर्ट','लाल मफ़लर','कंधे पर नीला सफ़री बैग','पतली मूँछ, एक तरफ़ झुके बाल'],
 [('त्वचा','#bf7f56'),('बाल','#17161b'),('सदरी','#5a3a26'),('शर्ट','#ecd6a8'),('मफ़लर','#c62f2f'),('बैग','#3c628e')])]
CSS='''@page{size:1920px 1080px;margin:0}*{box-sizing:border-box;margin:0}body{width:1920px;font-family:MuktaX;color:#26211d;background:#fbf8f1}
.s{width:1920px;height:1080px;position:relative;overflow:hidden;background:#fbf8f1;page-break-after:always}
h1{font-family:Baloo2X;font-weight:800;line-height:1.15}.a{position:absolute}
.nm{left:64px;top:44px;font-size:108px}.rl{left:68px;line-height:1.35;top:182px;font-size:32px;font-weight:600}
.tx{left:68px;top:286px;width:480px;font-size:27px;line-height:1.42}
.qt{left:68px;top:492px;width:470px;padding:14px 22px;border-radius:14px;color:#fff;font-family:Baloo2X;font-weight:700;font-size:30px;line-height:1.35}
.hd{font-family:Baloo2X;font-weight:700;font-size:28px}
.wear{left:68px;top:620px;width:480px}.wear li{list-style:none;font-size:26px;line-height:1.5;padding-left:26px;position:relative}.wear li:before{content:"";position:absolute;left:0;top:15px;width:11px;height:11px;border-radius:3px;background:var(--c)}
.pal{left:68px;top:868px;width:500px;display:flex;gap:12px}.pal div{width:72px;text-align:center;font-size:21px;line-height:1.3}.pal i{display:block;width:72px;height:72px;border-radius:12px;border:2px solid rgba(0,0,0,.18);margin-bottom:6px}
.stage{left:600px;top:0;width:1320px;height:722px;background:var(--b)}.fl{left:600px;top:640px;width:1320px;height:82px;background:rgba(0,0,0,.07)}
.v{font-size:26px;font-weight:600;text-align:center;width:300px;top:672px}
.sh{height:22px;border-radius:50%;background:rgba(40,25,10,.20)}
.ex{top:742px;width:206px;text-align:center;font-size:26px;font-weight:600}.ex div{width:206px;height:246px;border-radius:18px;overflow:hidden;background:var(--b);margin-bottom:6px;position:relative}.ex img{position:absolute;left:-20px;top:0;width:246px}
'''
EN=dict(dadi='DADI',papa='PAPA · DINESH',maa='MUMMY',ankur='ANKUR',pinky='PINKY',mama='MAMA · BABLU')
FULL=dict(dadi='दादी',papa='दिनेश',maa='मम्मी',ankur='अंकुर',pinky='पिंकी',mama='बबलू')
REL=dict(dadi='पापा की माँ',papa='पापा',maa='बबलू मामा की दीदी',ankur='बड़ा बेटा',pinky='छोटी बेटी',mama='मामा, मम्मी के भाई')
def sheet(d):
    d=(d[0],FULL[d[0]],REL[d[0]])+d[3:]
    n,nm,rl,c,b,tx,q,w,p=d
    # scale so character fills the stage
    pxm=min(570/HT[n],400); H=1.908*pxm; W=H*700/1300; g=656
    o=f'<section class="s" style="--c:{c};--b:{b}"><div class="a stage"></div><div class="a fl"></div><h1 class="a nm" style="color:{c}">{nm}</h1><div class="a rl">{EN[n]}<br>{rl}</div><p class="a tx">{tx}</p><div class="a qt" style="background:{c}">“{q}”</div><div class="a wear"><div class="hd">हमेशा यही पहनावा</div><ul style="padding:0">{"".join(f"<li>{x}</li>" for x in w)}</ul></div>'
    o+='<div class="a pal">'+''.join(f'<div><i style="background:{h}"></i>{l}</div>' for l,h in p)+'</div>'
    for i,(k,l) in enumerate([('f','सामने'),('q','तिरछा'),('s','बगल से'),('b','पीछे')]):
        cx=600+1320*(i+.5)/4; o+=f'<div class="a sh" style="left:{cx-.27*pxm}px;width:{.54*pxm}px;top:{g-12}px"></div><img class="a" src="cs_{n}_{k}.png" style="height:{H}px;left:{cx-W/2}px;top:{g-H*(1-.0388)}px"><div class="a v" style="left:{cx-150}px;top:678px">{l}</div>'
    for i,(l,_) in enumerate(EX[n]):
        o+=f'<div class="a ex" style="left:{612+i*216}px"><div><img src="cs_{n}_e{i}.png"></div>{l}</div>'
    return o+'</section>'
def family():
    pxm=408;H=1.908*pxm;W=H*700/1300;g=880
    o='<section class="s" style="background:#f3ead9"><h1 class="a" style="left:64px;top:34px;font-size:84px;color:#8a3d1c">बत्ती मत जलाना!</h1><div class="a" style="left:68px;top:138px;font-size:34px;font-weight:600">परिवार की कैरेक्टर शीट</div>'
    o+=f'<div class="a" style="left:0;top:{g-34}px;width:1920px;height:{1080-g+34}px;background:#e2cfae"></div>'
    for m,l in((.5,'50 सेमी'),(1,'1 मीटर'),(1.5,'1.5 मीटर')):o+=f'<div class="a" style="left:150px;right:0;top:{g-m*pxm}px;border-top:2px dashed rgba(110,70,30,.28)"></div><div class="a" style="left:28px;top:{g-m*pxm-17}px;font-size:24px;color:#7a5a38">{l}</div>'
    xs=[290,585,885,1175,1440,1700]
    order=['dadi','papa','maa','ankur','pinky','mama'];rel=dict(dadi='पापा की माँ',papa='दिनेश',maa='घर की कमान',ankur='बड़ा बेटा',pinky='छोटी बेटी',mama='बबलू, मम्मी के भाई')
    for x,n in zip(xs,order):
        d=[q for q in D if q[0]==n][0]
        o+=f'<div class="a sh" style="left:{x-115}px;width:230px;top:{g-13}px"></div><img class="a" src="cs_{n}_f.png" style="height:{H}px;left:{x-W/2}px;top:{g-H*(1-.0388)}px"><h1 class="a" style="left:{x-150}px;width:300px;text-align:center;top:908px;font-size:54px;color:{d[3]}">{FULL[n]}</h1><div class="a" style="left:{x-150}px;width:300px;text-align:center;top:972px;font-size:27px;line-height:1.3;font-weight:600"><span style="letter-spacing:.04em">{EN[n].split(' · ')[-1]}</span><br>{REL[n]}</div>'
    return o+'</section>'
EN0=0
P='/home/claude/ba/cs/';O='/home/claude/ba/out/final/Character Sheet/';os.makedirs(O,exist_ok=True)
open(P+'s.html','w').write(f'<meta charset=utf-8><style>{CSS}</style>'+family()+''.join(map(sheet,D)))
N=['0 Poora Parivar','1 Dadi','2 Papa','3 Mummy','4 Ankur','5 Pinky','6 Mama']
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=2);pg.goto('file://'+P+'s.html');pg.evaluate('document.fonts.ready')
    for i,s in enumerate(pg.query_selector_all('section')):s.screenshot(path=O+N[i]+'.png')
    b.close()
