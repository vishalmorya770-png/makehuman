"""writes the scene-wise list of characters and backgrounds from shots.py"""
import re,json
F='/mnt/project-files/film03-kaala-chashma/';TL=json.load(open(F+'sound/timeline.json'));s=open('shots.py').read()
C=dict(glcalm='Aarav (chashma, shaant)|C1',glwow='Aarav (chashma, hairaan)|C1',glhands='Aarav (chashma, haath kaampte)|C1',laugh='Aarav (hansta)|C2',walkback='Aarav (peeche se)|C2',sit='Aarav (udaas baitha)|C2',rich='Ameer Aarav|C3',richcash='Ameer Aarav (paise)|C3',richdrive='Ameer Aarav (car mein)|C3',richfear='Ameer Aarav (dara hua)|C1',walkrich='Ameer Aarav (peeche se)|C2',angry='Aarav (gussa)|C4',phone='Aarav (phone par)|C4',lying='Aarav (zameen par)|C4',bedman='Aarav (hospital bed)|C4',old='Boodha aadmi|C5',oldgive='Boodha aadmi (chashma dete hue)|C5',oldeyes='Boodha aadmi (aankhein band)|C5',mom='Maa (phone par)|C6',momcough='Maa (dhuen mein)|C6',mompray='Maa (haath jode)|C6',biz='Businessman|C7',biztalk='Businessman (bolte hue)|C7',bizback='Businessman (peeche se)|C7',family='Maa aur bachchi (sadak)|C8',doc='Doctor (khush)|C8',doccry='Doctor (roti hui)|C8',man='Raahgeer (neeli shirt)|C9',bike='Bike wala|C9',manshock='Raahgeer (dara hua)|C9',kid='Bachcha (chashme wala)|C9',broken='Toota chashma|C12',car='Neeli car|C12',cash='Paise|C12',burnt='Bhavishya ka jala hua Aarav|C11',front='Aarav|pehla sample',back='Aarav (dara hua)|pehla sample',runner='Aarav (bhaagta)|pehla sample',glasses='Kaala chashma|pehla sample')
P={1:'P1 Aarav ka gareeb kamra',2:'P2 Purani gali, dukaan',3:'P3 Dukaan ke andar',4:'P4 Shehar ki sadak (din)',5:'P5 Lottery ki dukaan',6:'P6 Share market office',7:'P7 Aarav ka naya ghar',8:'P8 Jalta hua ghar',9:'P9 Traffic signal (car se)',10:'P10 Hospital',11:'P11 Bada office lobby',12:'P12 Tasveeron wala purana ghar'}
def named(n):m=re.search(r'\n'+n+r'\s*=(?:lambda[^:]*:)?(.*)',s);return m[1] if m else ''
EX={k:named(k) for k in('vdoc','vcry','vfire','vbike','crowdA','bur','ang','lie','mc','momfire','bed','fam')}
def look(t):
    for k,v in EX.items():
        if re.search(r'\b'+k+r'\b',t):t+=v
    ch=[];bg=[]
    for n in re.findall(r"(?:F|O|MIR)\('(\w+)'",t)+(['front','glcalm'] if 'PUTON' in t else [])+(['runner'] if 'RUN(' in t else [])+(['car'] if 'CAR(' in t else [])+(['glasses'] if re.search(r'\bGL\(|LENSCAM|manygl|PUTON|\bbox\b',t) else []):
        if n in C and n not in ch:ch.append(n)
    for n in re.findall(r"\bsh\((\d+),",t):bg.append(P[int(n)])
    for pat,p in((r'fire8\(',P[8]),(r'kidst\(',P[4]),(r'zebra\(',P[9]),(r'\brd\(|\br5\(','Raat ki sadak (pehla sample)'),(r'\bcity\(','Raat ka shehar, chalta hua (code se)'),(r'\bsp\(|abyss|space\(','Samay wali neeli jagah (code se)'),(r'\bdawn','P4 subah ki roshni mein')):
        if re.search(pat,t):bg.append(p)
    return ch,list(dict.fromkeys(bg))
o=['# Kaala Chashma: kis scene mein kaun sa character aur background','','Tasveer ke naam (C1, P1...) `originals/` folder ki files hain. Har line ke shots `film_source/shots.py` mein `L[line]` ke naam se hain.','','| Line | Samay | Awaaz mein | Characters | Tasveer | Background |','|---|---|---|---|---|---|']
tm=lambda x:f'{int(x//60)}:{x%60:04.1f}'
for l in range(123):
    q=[x for x in TL['shots'] if x[2]==l]
    if not q:continue
    ln=TL['lines'][l];st=ln['text'] if isinstance(ln,dict) and 'text' in ln else next((x for x in (ln if isinstance(ln,(list,tuple)) else [ln]) if isinstance(x,str)),'')
    if l<6:ch,bg=['front','back','runner','glasses'],['Raat ki sadak (pehla sample)','Raat ka shehar, chalta hua (code se)']
    else:
        a=s.index(f'\nL[{l}]=')+1
        # helper functions defined just before the line belong to it
        b=re.compile(r'\n(?=\S)').search(s,a);t=s[a:b.start() if b else None]
        if l==122:t+=s[s.index('def finale'):a]+"F('old' F('biz' F('mom' F('doc' GL("
        if l==119:t+='dawn'
        ch,bg=look(t)
    o.append(f"| {l} | {tm(q[0][0])} to {tm(q[-1][1])} | {st} | {', '.join(C[c].split('|')[0] for c in ch) or 'koi nahi'} | {', '.join(dict.fromkeys(C[c].split('|')[1] for c in ch))} | {', '.join(bg) or 'drawn (code se)'} |")
open(F+'tavish-style/SCENE_LIST.md','w').write('\n'.join(o)+'\n')
