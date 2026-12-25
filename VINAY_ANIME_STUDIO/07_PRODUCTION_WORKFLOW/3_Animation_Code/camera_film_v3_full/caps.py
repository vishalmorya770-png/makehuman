"""caption: chhote tukde, peele shabd. samay: line ke andar akshar ke hisaab se, vaakya ki chuppi dekh kar"""
import json,re,numpy as np,soundfile as sf
J=json.load(open('lines.json'));L=J['lines'];x,sr=sf.read('vo_final.wav');h=sr//200;e=np.sqrt(np.convolve(x**2,np.ones(1440)/1440,'same')[::h]);sp=e>.012
T=['रात के *ग्यारह* बजकर|*सैंतालीस* मिनट पर,','आर्यन एक *सुनसान*|रेलवे स्टेशन पर|*अकेला* खड़ा था।','उसने *अंधेरे* की तरफ|अपना कैमरा उठाया।','सामने पूरा प्लेटफॉर्म|*खाली* था।','लेकिन उसकी *गर्दन* के पास|किसी की *सांस* चल रही थी।','तभी कैमरे के पीछे से|एक *फोटो* बाहर निकली।','उसने कैमरा *सामने*|की तरफ चलाया था,','लेकिन फोटो में|वो *खुद* था।','और वो *अकेला*|नहीं था।','उसके ठीक पीछे|एक *आदमी* खड़ा था,','*काला चश्मा* पहने हुए।','आर्यन झटके से|पीछे *पलटा!*','लेकिन वहां|*कोई नहीं* था।','उसने *कांपते* हाथों से|फोटो को दोबारा देखा।','उस आदमी के नीचे धीरे-धीरे|एक *नाम* उभर रहा था।','*आरव।*','और नाम के नीचे|एक और *लाइन* लिखी थी,','"उसे तुम्हें|*देखने मत देना।"*','आर्यन का पैर|अपने आप *पीछे* हटा,','और उसी पल स्टेशन की|सारी *बत्तियां*|एक साथ *बुझ गईं।*','फिर *अंधेरे* में किसी ने|उसके *कान* के पास|फुसफुसाकर कहा,','"तुम्हें ये *कैमरा*|कभी *खरीदना* ही|नहीं चाहिए था।"','आखिर *आरव* कौन था?|और इस कैमरे में|*आने वाले पल* की तस्वीरें|कैसे आ रही थीं?','ये सब शुरू हुआ था|*तीन दिन* पहले,|एक ऐसी *दुकान* से|जो *कभी थी ही नहीं।*','लेकिन उस दुकान का|*दरवाजा* खुलने से पहले,|जल्दी से एक *लाइक* कर दो।','क्योंकि अंदर जो रखा था,|वो सिर्फ एक *कैमरा* नहीं था।']
C=[]
def wt(p):p=p.replace('*','');return len(re.findall(r'[\u0904-\u0939\u0958-\u0961]',p))+.45*len(re.findall(r'[\u093e-\u094c]',p))-.6*len(re.findall('\u094d',p))+.15*p.count(' ')
for (a,b,t),q in zip(L,T):
    assert re.sub(r'[*|\s]','',q)==re.sub(r'\s','',t),(q,t)
    P=q.split('|');w=np.array([wt(p) for p in P]);i0,i1=int(a*200),int(b*200);act=np.cumsum(sp[i0:i1].astype(float)+1e-6);act/=act[-1];cu=np.cumsum(w)[:-1]/w.sum();cut=[]
    for c in cu:
        k=int(np.searchsorted(act,c));lo,hi=max(0,k-50),min(len(act)-1,k+50);seg=e[i0+lo:i0+hi]*(1+.012*np.abs(np.arange(lo,hi)-k));cut.append((i0+lo+int(seg.argmin()))/200)
    ts=[a-.05,*cut,b+.12]
    for j,p in enumerate(P):C.append([round(max(0,ts[j]),2),round(ts[j+1],2),p])
for i in range(len(C)-1):C[i][1]=min(C[i][1],C[i+1][0]) if C[i+1][0]-C[i][1]<.12 else C[i][1];C[i][1]=C[i+1][0] if 0<C[i+1][0]-C[i][1]<.12 else C[i][1]
json.dump(C,open('caps.json','w'),ensure_ascii=False)
for c in C:print(*c)
