"""poori film ke sound effect. shuruaat = manzoor namune ke hi, naye samay par. -> snd/sfx.wav"""
import json,re
from samay import naya
src=open('awaaz.py').read();a0=src.index('# station: hawa')
exec(src[:a0].replace('END=75.62','END=769.89'),globals())
_add,_bed=m.add,m.bed
class _W:                                   # purane samay ko naye par
    y=property(lambda s:m.y)
    def add(s,t,x,g,*a,**k):_add(naya(t),x,g,*a,**k)
    def bed(s,a,b,fn,g,fi=.5,fo=.5,pan=0.):_bed(naya(a),naya(b),fn,g,fi,fo,pan)
M0=m;m=_W();A=m.add;exec(src[a0:src.index('y=m.y[')],globals());m=M0;A=m.add
LN=json.load(open('lines.json'))['lines'];cl=lambda z:z.strip('".,!?।')
def K(n,w=None,o=0.):
    q=LN[n]
    if w is None:return q['a']+o
    for x in q['w']:
        if cl(x[0])==cl(w):return x[1]+o
    for x in q['w']:
        if cl(x[0]).startswith(cl(w)):return x[1]+o
    raise KeyError((n,w))
bed=lambda a,b,fn,g,fi=.6,fo=.6,p=0.:m.bed(a,b,fn,g,fi,fo,p)
def kadam(a,b,hz,g=.10,rv='room',p0=0.,p1=0.,x=.0):
    t=a+x
    while t<b:A(t,step(),g*R(.8,1.1),p0+(p1-p0)*(t-a)/(b-a),rv,.25);t+=1/(2*hz)
def ghadi_tik(a,b,g=.018,p=-.45):
    t=a;k=0
    while t<b:A(t,tick(1500 if k%2 else 1700),g,p,'room',.35);t+=1.;k+=1
def dil(a,b,g0=.14,g1=.26,p0=1.,p1=.62):
    t=a
    while t<b-.3:q=(t-a)/(b-a);A(t,heart(),g0+(g1-g0)*q);t+=p0+(p1-p0)*q
def nikal(t,L,g=.11,p=.05):                  # kaimre se photo
    for d,x in L:A(t+d,servo(x),g,p,'room',.2);A(t+d+x,knock(700),g*.45,p,'room',.2)
def click(t,g=.40,rv='room'):A(t,shutter(),g,0,rv,.3);A(t+.04,glassring(1.6,1245),.024,0,'hall',.5)
def photo(t,g=.07):A(t,paper(.42),g,-.1,'room',.2)
def likh(a,b,n=None,g=.065):n=n or int((b-a)*15);A(a,scratch(n)[:int((b-a+.08)*SR)],g,.05,'room',.2)
def chabi(t,g=.30):A(t,keyclick(1.),g,.1,'room',.3);A(t+.17,knock(240),g*.5,.1,'room',.3)
kati=lambda n,t0,t1,g,f=lambda x:wind(x,3):bed(t0,t1,f,g,.8,.8)
jh=lambda a,b,g=.010:bed(a,b,crickets,g,1.,1.)
# ---------- shot badalne ki halki awaazein (hissa 1, 2)
for t,tr,key in json.load(open('shotlist.json')):
    if t<77.2:continue
    if key=='cut':A(t-.14,whoosh(.24),.18,-.3);A(t+.01,slam(),.36,0,'hall',.25);A(t+.02,shing(1.0),.07,.1,'hall',.4);A(t+.5,heart(),.20)
    elif tr=='whip':A(t-.16,whoosh(.30),.070,R(-.4,.4))
    elif tr=='zoom':A(t-.10,whoosh(.22),.050);A(t,thunk(66),.050)
    elif tr=='glitch':A(t-.03,static(.22),.095)
    elif tr=='flash':A(t-.02,whoosh(.26),.045);photo(t+.05,.05)
# ---------- 15-16 college aur shaam
bed(77.0,81.9,lambda x:birds(x,3,.8),.055,.3,.8);bed(77.0,81.7,lambda x:crowd(x,5),.016,.4,.6);kadam(77.35,78.55,.92,.08,'out',-.3,.1)
A(79.98,glassring(1.6,880),.020,.2,'hall',.5)
bed(81.6,85.4,lambda x:wind(x,9,120,520),.045,.4,.4);jh(81.8,85.2,.010);kadam(81.75,83.35,.95,.10,'out',-.5,-.1);bed(82.2,85.3,traffic,.025);A(84.3,creak(.9),.05,.1,'hall',.35)
# ---------- 17-29 dukaan
bed(85.3,138.6,lambda x:wind(x,12,90,340),.016,.6,.3);A(85.38,shopbell(),.075,.3,'hall',.35);ghadi_tik(85.9,138.6);ghadi_tik(150.2,155.7,.016)
A(87.9,creak(.5),.030,-.2,'room',.3);kadam(87.9,88.9,1.,.05);A(95.8,cloth(.5),.03);A(102.8,cloth(.4),.03);A(103.95,creak(.7),.03,.3,'hall',.4)
A(106.45,glassring(2.6,1245),.030,0,'hall',.55);A(107.6,chime(440,3.),.030,.1,'hall',.5)
for t,f in((109.4,1660),(112.1,1245),(113.8,1480),(117.1,980)):A(t,glassring(1.4,f),.018,.1,'hall',.5)
A(114.96,whoosh(.45),.06,.2);A(115.2,cloth(.5),.03);A(119.85,tick(1500),.08,0,'room',.3);A(120.55,tick(1350),.09,0,'room',.3)
bed(128.45,130.3,lambda x:rumble(x,40),.05,.3,.3);bed(128.5,130.2,rwhisp,.012,.4,.4,-.3)
A(134.1,cloth(.4),.03)
# boodha nahi hansa: ghadi tak ruk gayi
A(138.62,thunk(52),.14,0,'hall',.35);bed(138.7,149.6,lambda x:rumble(x,36),.026,.6,.5);A(141.5,creak(1.1),.060,-.1,'room',.3);A(141.7,cloth(.9),.035);A(143.7,breath(.9),.030,.1)
A(145.42,keyclick(.6),.20,-.1,'room',.3);A(146.6,heart(),.17);A(147.5,heart(),.23);A(148.3,boom(2.),.20);A(148.95,heart(),.20)
for k in range(4):A(150.1+k*.17,paper(.22),.05,R(-.2,.2),'room',.2)
A(151.05,coin(),.045,.15,'room',.25);A(151.16,coin(),.035,.05,'room',.25);A(151.6,knock(180),.06)
A(156.0,thunk(56),.08,0,'hall',.3);bed(156.0,163.6,lambda x:rumble(x,38),.022,.8,.4);A(158.7,heart(),.13);A(161.2,heart(),.16);A(160.05,glassring(2.,740),.022,0,'hall',.6)
# ---------- 30
A(163.7,shopbell(),.045,-.3,'hall',.35);A(163.95,knock(120),.08,-.2,'out',.3);bed(163.6,166.4,lambda x:wind(x,9,120,520),.05,.3,.2);jh(163.8,166.3,.012);kadam(163.8,165.15,.95,.10,'out',0,.4)
A(165.2,creak(.8),.04,0,'hall',.4);bed(166.3,169.8,lambda x:rumble(x,40),.05,.3,.4);bed(168.0,169.7,rwhisp,.014,.3,.4,.3);A(166.4,heart(),.16);A(167.3,heart(),.18)
# ---------- 31-34 ghar
jh(169.8,199.0);bed(169.8,233.0,lambda x:wind(x,14,110,420),.018,.5,.6);A(169.75,knock(130),.10,.5,'room',.3);kadam(169.9,170.9,.9,.08,'room',.4,.1)
chabi(171.62,.32);A(172.1,tealhum(1.),.02);click(173.62,.42)
nikal(174.35,((.0,.13),(.2,.14)),.07);photo(174.78);A(177.9,cloth(.3),.03);A(180.5,glassbreak(),.05,.1,'hall',.4)
A(182.5,cloth(.3),.03);A(184.4,glassring(1.3,1980),.030,.1,'room',.3)
# ---------- 35-37 hawa, kitab, gilas
bed(189.5,193.4,lambda x:wind(x,21,200,1100),.13,.5,.9);A(189.7,creak(.6),.05,-.3,'room',.3);A(190.0,knock(150),.10,-.3,'room',.3)
for k in range(6):A(189.8+k*.42,flap(.5),.055,-.4+.1*k,'room',.2)
A(191.95,paper(.7),.10,.1);A(192.5,scrape(.4),.06,.1);A(193.30,thunk(84),.30,.1,'room',.3);A(193.34,paper(.3),.09)
A(194.5,cloth(.7),.06);A(195.3,cloth(.5),.04);A(197.72,glassring(.7,2400),.075,.1,'room',.2);A(197.74,knock(900),.07);A(198.1,scrape(.35),.04,.1)
A(199.2,whoosh(.9),.055);A(200.38,glassbreak(),.42,.05,'room',.35);A(200.40,thunk(110),.16)
for t in(200.95,201.2,201.6):A(t,drop(R(1500,2300)),.025,R(-.3,.3),'room',.3)
photo(201.85);dil(203.4,205.0,.14,.22,.8,.6)
# ---------- 38-43 billi
click(209.98,.42);nikal(210.45,((.0,.14),(.22,.15)),.08);photo(211.15);A(213.4,static(.2),.05)
bed(214.6,219.4,lambda x:rumble(x,34),.016,.5,.2)
for k,t in enumerate((215.33,216.33,217.33,218.33,219.0)):A(t,tick(1450),.10+.02*k,0,'hall',.35)
A(215.6,heart(),.14);A(216.85,heart(),.18);A(218.0,heart(),.22);A(218.9,heart(),.24)
A(219.34,whoosh(.4),.12,.4);A(219.92,thunk(120),.12,.1,'room',.25);A(219.95,cloth(.3),.05);A(221.7,meow(),.13,.1,'room',.35)
A(223.62,whoosh(.3),.09);A(224.6,glassring(2.,1245),.030,0,'hall',.5)
bed(226.3,232.4,lambda x:wind(x,31),.05,.6,.5);bed(228.3,232.3,lambda x:rumble(x,37),.05,.8,.3);A(230.1,sigh(1.2),.05,.4,'hall',.4)
# ---------- 44-51 do din ka mazaa
bed(232.45,251.2,lambda x:birds(x,8,.7),.045,.3,.3);bed(232.45,251.2,traffic,.030,.3,.3);bed(256.5,262.35,lambda x:birds(x,12,.6),.035,.2,.05);kadam(232.5,234.3,.95,.07,'out')
click(234.82,.30);click(235.42,.30);A(235.2,shutter(),.2);A(236.3,cyclebell(),.03,-.6,'out',.4);click(237.2,.38);photo(238.02);A(238.75,static(.12),.03)
A(244.95,cloth(.2),.05);A(246.35,whoosh(.4),.09);A(246.83,knock(430),.26,-.2,'room',.2);A(246.95,knock(620),.12,-.2);A(247.1,knock(700),.06,-.2);A(247.68,bell(1200,.5),.05)
kadam(248.6,251.1,1.,.07,'out');bed(251.05,253.9,lambda x:rain(x,3),.085,.35,.12);A(251.3,flap(.3),.12,0,'room',.2);A(251.32,thunk(150),.05)
for k in range(10):A(251.7+k*.21,drop(R(600,1100)),.020,R(-.5,.5),'room',.3)
A(253.6,bell(2100,.8),.018,0,'room',.3);bed(253.8,256.5,lambda x:crowd(x,9),.030,.2,.2);A(255.7,cloth(.3),.05);A(256.0,chime(660,1.2),.03)
ghadi_tik(258.15,259.2,.05,0);A(258.1,ghadi(1.1),.08,0,'room',.3);A(259.5,cloth(.7),.09);A(260.6,cloth(.3),.05);kadam(261.15,262.3,1.05,.07,'out')
A(262.36,static(.18),.10);A(262.40,powerdown(1.2),.07,0,'hall',.3)
# ---------- 52-55 kaali parchhain
bed(262.5,289.5,lambda x:wind(x,41),.040,.8,.5);bed(262.6,289.0,lambda x:rumble(x,37),.026,1.,.4);jh(262.8,275.0,.007)
photo(262.7);photo(263.4,.05);A(267.62,shing(.8),.030,.2,'hall',.5);A(270.9,cloth(.35),.06)
for k in range(4):A(271.1+k*.24,scrape(.18),.035,.1)
A(274.5,step(),.11,.4,'hall',.45);A(275.80,step(),.16,.3,'hall',.45);A(277.28,step(),.22,.1,'hall',.4);A(278.8,step(),.12,.4,'out',.4)
bed(280.85,283.0,rwhisp,.016,.5,.2,.4);A(281.2,step(),.10,.5,'hall',.5);A(282.3,step(),.13,.4,'hall',.5)
dil(283.4,286.2,.16,.26,.85,.55);A(286.36,static(.3),.08);A(288.9,heart(),.24)
# ---------- 56-62 band kamra
jh(289.8,300.5,.008);bed(289.6,393.0,lambda x:wind(x,51,110,400),.022,.8,.8);kadam(289.7,290.9,.9,.08,'room',.3,.6)
A(291.55,creak(.6),.05,.5,'room',.3);A(292.15,clunk(),.22,.5,'room',.3);A(292.3,knock(260),.10,.5);A(292.9,cloth(.4),.04);A(293.6,servo(.2),.03);click(296.14,.45)
bed(297.2,302.6,lambda x:rumble(x,35),.020,1.,.3);nikal(299.85,((.0,.22),(.35,.22),(.75,.24),(1.2,.26),(1.6,.24)),.10);A(301.65,paper(.6),.05,-.1,'room',.2)
bed(302.2,305.0,boil,.012,.5,.4);dil(302.4,305.4,.12,.22,1.,.7);A(307.72,boom(2.2),.24);A(309.3,shing(.9),.04,0,'hall',.45);bed(309.1,312.2,lambda x:rumble(x,38),.05,.3,.05)
A(313.7,breath(1.),.055,-.1,'room',.2);dil(312.8,316.2,.18,.24,.8,.7);A(316.4,glassring(2.2,622),.022,.3,'hall',.6);bed(318.1,321.2,lambda x:rumble(x,34),.035,.5,.4);A(319.2,creak(.5),.03,.5,'hall',.5);A(320.4,heart(),.18)
bed(323.2,329.8,tealhum,.022,.8,.6);A(326.45,glassring(2.6,1245),.03,0,'hall',.6);A(323.35,chime(392,3.),.03,0,'hall',.5)
# ---------- 64-66 doosri baar
chabi(332.55,.34);A(333.9,thunk(70),.05);A(334.6,creak(.35),.03);A(335.6,riser(1.),.05);chabi(336.35,.46);A(336.55,boom(2.6),.30);A(336.95,heart(),.26)
A(338.0,static(.2),.08);bed(338.0,341.3,rwhisp,.012,.4,.2,-.3)
A(343.95,powerup(1.6),.14,0,'hall',.35);bed(344.2,356.0,tealhum,.055,1.,.8);A(345.0,glassring(3.,1660),.03,0,'hall',.6);A(347.4,whoosh(.7),.07)
# ---------- 67-74
bed(348.5,354.4,boil,.018,.5,.2);likh(352.45,353.95,16,.06);likh(354.60,355.15,8,.08);A(355.3,shing(.8),.045,0,'hall',.4)
likh(356.8,357.8,12,.06);likh(358.38,360.3,26,.075)
A(361.95,breath(.7,False),.07);chabi(363.55,.18)
for t in(363.9,364.25,364.6,364.85):A(t,keyclick(.4),.15,R(-.1,.2),'room',.25);A(t+.05,creak(.2),.03)
A(365.1,breath(.8),.06);dil(365.0,366.8,.20,.26,.7,.6)
bed(366.9,371.0,tealhum,.045,.3,.4);nikal(368.85,((.0,.16),(.3,.16),(.8,.17)),.13);photo(371.12)
bed(371.2,383.4,lambda x:wind(x,61,80,300),.05,.8,.6)
for t in(372.6,375.9,379.3,381.2):A(t,drop(R(700,980)),.040,R(-.5,.5),'hall',.65)
A(374.9,powerup(1.),.05,-.3,'hall',.4);A(375.3,powerup(1.),.05,.1,'hall',.4);bed(374.8,379.5,tealhum,.030,.6,.5);likh(380.0,381.7,24,.06);likh(382.48,383.25,14,.075);A(383.45,creak(1.4),.07,0,'hall',.5);A(383.5,thunk(48),.12,0,'hall',.5)
A(385.6,breath(.9),.04);bed(387.9,391.8,tealhum,.05,.1,.5);bed(388.0,391.6,lambda x:rumble(x,40),.07,.1,.6);A(389.95,boom(2.),.16)
# ---------- 75-81 band dukaan
bed(392.6,400.8,lambda x:birds(x,15,.6),.040,.2,.8);kadam(392.75,394.1,1.55,.16,'out',-.4,.4);A(393.9,breath(.5),.05);A(394.6,breath(.6),.05);A(395.65,creak(.5),.04,0,'hall',.4)
bed(394.0,416.2,lambda x:wind(x,71),.035,.4,.4);A(397.5,thunk(95),.12,.1,'out',.35);A(397.75,knock(900),.10,.1,'out',.35);A(398.3,creak(.7),.05,.1,'hall',.4);A(399.7,cloth(.3),.03)
bed(401.2,411.6,boil,.020,.6,.3,.5);A(401.8,coin(),.03,.6,'room',.3);A(404.4,coin(),.02,.6,'room',.3);A(406.8,coin(),.025,.4,'room',.3);kadam(401.4,402.6,.95,.08,'out',-.5,-.2)
A(411.5,powerdown(1.),.05,0,'hall',.3);dil(411.8,413.7,.14,.24,.8,.6);bed(413.6,414.72,lambda x:rumble(x,44),.16,.4,.02)
A(416.3,cloth(.4),.04);bed(417.9,425.6,lambda x:wind(x,81,90,360),.050,.7,.5);A(418.0,creak(1.2),.055,.3,'hall',.5);A(419.6,creak(.6),.03,-.4,'hall',.5);A(421.8,drop(620),.02,-.5,'hall',.6)
A(423.85,powerup(.9),.035,0,'hall',.5);A(424.9,powerdown(.8),.03,0,'hall',.5);A(425.4,heart(),.17)
# ---------- 82-87 ghar, raat
jh(425.8,460.2,.009);bed(425.8,460.4,lambda x:wind(x,91,110,420),.020,.5,.4);A(426.55,knock(170),.12,0,'room',.25);A(426.6,coin(),.015);kadam(428.0,429.2,.7,.08,'room',0,.4)
A(431.0,powerup(.6),.12,0,'hall',.3);click(431.76,.46,'hall');nikal(431.95,((.0,.14),(.2,.15)),.12);photo(432.52)
likh(436.15,437.55,14,.065);likh(439.3,440.9,20,.065);A(442.1,sigh(1.1),.10,0,'room',.2);bed(443.0,445.6,lambda x:wind(x,95,140,500),.03,.4,.3)
A(445.72,static(.16),.05);likh(446.55,447.75,14,.055);likh(447.95,449.3,28,.080);A(449.4,breath(.5,False),.07)
A(454.6,whoosh(.25),.12,.4);A(454.66,thunk(58),.18,.3,'hall',.35);A(456.6,heart(),.16);A(457.4,heart(),.18)
# ---------- 88-93 station
bed(460.4,529.4,lambda x:wind(x,3),.045,.6,.05);bed(461.8,500.8,crickets,.012,1.,.5);bed(461.8,529.25,lambda x:hum(x,100),.011,.6,.03);bed(462.2,476.0,lambda x:buzz(x,14),.006,.4,.4)
kadam(460.55,463.6,.95,.13,'out',0,0);A(462.6,drop(900),.035,.4,'hall',.6);ghadi_tik(463.75,467.0,.10,0);A(464.75,thunk(78),.08,0,'hall',.4)
A(467.45,powerup(.9),.12,0,'hall',.35);bed(467.4,471.0,tealhum,.05,.4,.6);nikal(469.05,((.0,.13),(.2,.14),(.5,.14),(.8,.15)),.12);photo(470.8)
A(474.4,shing(.7),.035,.1,'hall',.5);dil(476.0,481.9,.13,.27,1.05,.6);A(477.4,cloth(.7),.035);A(478.4,drop(820),.05,-.4,'hall',.65)
bed(479.4,482.2,lambda x:rumble(x,37),.06,.9,.05);A(481.72,static(.12),.06);A(482.24,slam(),.22,0,'hall',.35);A(482.9,shing(.9),.04,0,'hall',.45)
A(484.1,breath(1.),.06,0,'room',.2);A(485.4,heart(),.18);A(487.0,heart(),.16);A(488.4,drop(900),.045,.5,'hall',.65);A(489.3,heart(),.17)
bed(490.2,495.0,boil,.010,.4,.4);likh(491.1,492.95,18,.06);likh(493.08,494.7,20,.075);likh(495.28,496.75,20,.080)
A(498.6,breath(.9),.05,0,'room',.2);A(500.5,heart(),.15)
# speaker
A(501.42,static(.5),.14,.3,'hall',.35);A(501.5,horn(311,.12),.02,.3,'hall',.4);bed(501.5,505.2,lambda x:buzz(x,23),.030,.1,.2,.3);bed(501.5,508.9,lambda x:static(x),.018,.2,.1,.3)
A(503.2,creak(.6),.05,.3,'hall',.5);A(505.05,static(.25),.09,.3,'hall',.3);A(507.9,static(.3),.10,.3);A(508.35,powerdown(.7),.06,.3,'hall',.35)
A(509.0,creak(.5),.03,.2,'hall',.5);A(510.15,static(.10),.05,.2);A(510.8,static(.08),.05,.3);bed(508.9,511.6,lambda x:rumble(x,36),.03,.3,.3)
A(511.75,breath(.6,False),.06);ghadi_tik(514.2,516.9,.12,0);A(517.12,thunk(60),.16,0,'hall',.4);bed(517.1,523.6,lambda x:rumble(x,34),.026,.6,.4)
A(518.3,heart(),.16);A(519.2,heart(),.18);A(520.35,sigh(1.2),.15,.55,'room',.15);A(521.75,sigh(1.2),.17,.60,'room',.15);A(521.2,heart(),.20);A(522.4,heart(),.22);A(523.3,sigh(.7),.12,.6,'room',.15)
A(524.4,cloth(.5),.06);A(525.3,cloth(.3),.05);click(526.92,.44);nikal(527.95,((.0,.14),(.25,.20),(.6,.24)),.12)
for t in(529.35,529.6,529.95,530.2):A(t,static(.12),.09,R(-.3,.3))
bed(529.3,530.55,lambda x:buzz(x,33),.05,.05,.02);A(530.55,clunk(),.62,0,'hall',.35);A(530.57,powerdown(1.5),.13,0,'hall',.3)
# ---------- 103-113 andhera
bed(530.6,590.4,lambda x:rumble(x,36),.026,1.,.8);bed(530.6,590.4,lambda x:wind(x,103),.022,1.,.8)
A(531.2,breath(.8),.05,-.1,'room',.2);A(531.95,step(),.12,.6,'out',.35);A(532.7,step(),.13,.45,'out',.35);A(533.35,cloth(.6),.03,.4);bed(533.9,537.2,rwhisp,.016,.2,.2,.45)
A(537.5,heart(),.24);A(538.2,heart(),.24);A(539.0,heart(),.20);A(539.7,heart(),.18)
bed(540.1,543.6,tealhum,.045,.5,.4);nikal(540.65,((.0,.14),(.2,.15),(.75,.16),(1.15,.2)),.12);photo(543.5,.06)
bed(545.4,561.6,lambda x:static(x),.0045,.8,.8)
likh(557.8,558.75,10,.06);likh(558.82,560.05,16,.07);likh(560.2,561.4,14,.07)
A(563.9,shopbell(),.03,.3,'hall',.5);A(564.3,paper(.25),.03);A(564.5,paper(.25),.025);A(566.75,glassring(2.4,1245),.028,0,'hall',.6);A(569.0,powerup(1.6),.09,0,'hall',.4);bed(569.2,571.2,tealhum,.05,.5,.4)
A(571.7,breath(.6,False),.05);A(574.33,boom(2.2),.14);A(578.5,shing(1.0),.055,0,'hall',.45);A(577.0,heart(),.15);A(579.3,heart(),.18)
likh(581.4,582.4,10,.06);likh(582.95,584.05,14,.085);dil(585.2,587.2,.14,.17,1.,.9);A(588.6,step(),.10,.5,'hall',.45);A(589.5,step(),.15,.35,'hall',.45);A(590.2,breath(.5,False),.05)
# ---------- 114-122 Aarav
bed(590.5,636.0,lambda x:wind(x,115),.040,.4,.5);bed(590.6,636.0,traffic,.022,.6,.5);A(591.5,dog(),.030,-.7,'hall',.6);A(593.4,train(3.4),.014,.6,'hall',.5)
kadam(597.8,599.5,1.6,.17,'out',-.4,.3);A(598.4,breath(.5),.05);A(599.0,breath(.5,False),.05);kadam(599.55,600.8,1.6,.17,'out',0,.5);bed(599.4,600.85,lambda x:rumble(x,40),.10,.3,.1)
A(604.3,cloth(.4),.03);A(604.7,glassring(1.4,1480),.018,0,'hall',.5);A(606.6,cloth(.35),.07);A(606.95,whoosh(.3),.10);A(608.06,glassbreak(),.30,0,'out',.35);A(608.08,knock(320),.18);A(609.75,glassring(1.8,1660),.022,0,'hall',.55)
A(610.6,shing(.9),.035,.1,'hall',.5);A(612.9,cloth(.7),.045);A(613.45,knock(900),.05);A(613.55,shing(.8),.045,0,'hall',.45)
bed(614.05,616.7,lambda x:rumble(x,34),.055,.5,.3);A(614.6,creak(.8),.045,-.6,'hall',.55);A(615.3,step(),.07,-.6,'hall',.55);bed(616.7,618.4,rwhisp,.014,.2,.2,-.4)
bed(624.1,627.4,lambda x:rumble(x,34),.055,.4,.3);A(624.4,step(),.09,-.5,'hall',.55);bed(625.2,626.9,rwhisp,.014,.2,.2,-.4);A(627.45,heart(),.13);A(629.3,shing(.7),.030,0,'hall',.5)
A(634.85,slam(),.18,0,'hall',.3)
# ---------- 123-134 kamra
jh(636.0,700.6,.009);bed(635.9,716.0,lambda x:wind(x,123,110,420),.020,.5,.4)
for i in range(11):A(638.35+.17*i,paper(.22),.075,-.6+.12*i,'room',.2);A(638.45+.17*i,knock(300),.035,-.6+.12*i)
A(641.4,cloth(.4),.03);A(643.0,heart(),.14);A(644.2,heart(),.17);A(645.6,whoosh(.8),.04);photo(647.3,.06);A(648.76,boom(2.2),.20);bed(648.8,652.9,rwhisp,.015,.3,.4,.4)
A(653.3,whoosh(.25),.10,-.3);A(654.7,whoosh(.25),.10,.3);A(656.3,breath(.7,False),.06)
A(659.75,knock(260),.12,-.3,'room',.35);A(660.55,tick(1500),.08,-.3,'room',.35)
bed(659.4,666.5,lambda x:rumble(x,35),.028,.6,.3);A(661.95,creak(.7),.07,0,'room',.3);chabi(662.55,.44);A(663.0,tealhum(1.2),.03);A(664.3,heart(),.18);A(665.05,heart(),.20);A(665.5,riser(.5),.06);A(665.72,creak(.5),.08,0,'room',.3);chabi(666.15,.55);A(666.32,boom(2.6),.32)
bed(666.2,683.4,tealhum,.040,.3,.8);nikal(667.42,((.0,.18),(.35,.18),(.8,.2)),.13);photo(668.98)
bed(669.0,676.2,lambda x:wind(x,131,80,300),.045,.5,.6)
for t in(669.8,672.9,675.2):A(t,drop(R(700,980)),.040,R(-.5,.5),'hall',.65)
A(671.0,powerup(1.),.06,.3,'hall',.4);A(672.4,rumble(1.4,40)*np.sin(np.pi*T(1.4)/1.4),.10)
likh(676.7,677.5,8,.055);likh(677.65,679.6,28,.07);likh(680.45,682.4,28,.075)
nikal(683.65,((.0,.18),(.35,.2),(.8,.2)),.12);photo(685.5);A(688.3,creak(1.7),.075,0,'hall',.55);bed(688.2,692.2,lambda x:wind(x,141,70,260),.075,.3,.4);A(688.8,rumble(2.4,34)*np.sin(np.pi*T(2.4)/2.4),.12);likh(690.38,691.4,14,.09)
bed(693.5,699.8,rwhisp,.014,.8,.4,.3);A(697.6,breath(.7,False),.06);dil(697.6,700.0,.18,.26,.75,.55)
for t in(700.32,700.6,700.95):A(t,static(.12),.08,R(-.3,.3))
A(701.22,clunk(),.52,0,'room',.35);A(701.24,powerdown(1.4),.12,0,'hall',.3)
# ---------- 135-139
bed(700.9,724.4,lambda x:rumble(x,35),.024,.8,.5);bed(701.2,718.0,tealhum,.012,1.,.6);A(702.7,breath(.9),.05,0,'room',.2);A(704.2,cloth(.7),.06);A(705.0,cloth(.3),.04)
bed(705.6,707.5,lambda x:wind(x,151,150,800),.06,.3,.2);click(707.27,.46,'hall');photo(707.65,.06);A(709.6,heart(),.15);likh(711.8,712.85,8,.07);likh(712.96,714.2,18,.10)
dil(714.7,718.0,.16,.26,.95,.65);A(716.6,cloth(.5),.03);bed(718.1,724.6,lambda x:wind(x,161,180,950),.095,.7,.3)
for k in range(8):A(718.5+k*.62,flap(.6),.060,-.4+.1*(k%4),'room',.25)
A(719.0,creak(.8),.05,.3,'room',.35);A(720.6,creak(.6),.035,.3,'room',.35);A(721.7,heart(),.24);A(722.36,slam(),.28,0,'hall',.35);A(722.9,sigh(1.1),.09,-.3,'hall',.35)
# ---------- 140-142 anjaan jagah
bed(724.6,742.5,lambda x:wind(x,171,70,280),.060,.8,.7)
for t in(725.6,727.4,730.1,733.9,737.2):A(t,drop(R(650,980)),.045,R(-.5,.5),'hall',.7)
for t,p in((727.85,-.3),(728.5,.05),(729.2,.35)):A(t,powerup(1.1),.07,p,'hall',.45)
bed(728.0,735.0,tealhum,.045,.7,.6);A(731.0,cloth(.8),.05,-.2,'hall',.35);A(733.35,thunk(70),.16,.1,'hall',.5);A(733.4,glassring(3.,415),.035,.1,'hall',.7);bed(733.3,742.4,lambda x:rumble(x,33),.060,.8,.8)
A(735.0,creak(1.8),.05,0,'hall',.6);A(738.3,boom(2.8),.28);A(740.55,powerup(1.4),.06,0,'hall',.4)
# ---------- 143-146 sawaal, comment, subscribe, darwaza
bed(742.6,757.4,lambda x:wind(x,181,110,420),.022,.5,.5);A(744.9,chime(330,2.),.04,0,'hall',.4);bed(745.8,749.4,tealhum,.025,.4,.4);A(748.55,riser(.35),.04);chabi(748.95,.30)
A(749.75,drop(800),.13,0,'room',.2);A(750.0,drop(950),.06);A(750.25,drop(1100),.06);A(750.5,drop(1250),.06);A(752.1,step(),.08,.1,'hall',.5);bed(751.5,754.2,lambda x:rumble(x,37),.03,.5,.4)
A(754.5,drop(700),.12,0,'room',.2);A(756.05,tick(1300),.22,0,'room',.2);A(756.1,bell(2100,1.2),.07,.2,'hall',.35);A(756.3,bell(2350,1.),.05,.2,'hall',.35)
bed(757.4,761.5,lambda x:wind(x,191,80,320),.08,.4,.04);A(757.6,creak(2.),.075,0,'hall',.55);bed(758.2,761.3,lambda x:rumble(x,40),.12,1.5,.02);A(760.1,riser(1.2),.12);A(761.19,slam(),.46,0,'hall',.45)
bed(762.0,769.5,tealhum,.028,.8,2.);A(763.0,glassring(3.,1245),.035,0,'hall',.6)
y=m.y[:,:int(END*SR)]
from scipy.io import wavfile;wavfile.write('snd/sfx.wav',SR,(np.clip(y,-1,1).T*32767).astype(np.int16));print('sfx',np.abs(y).max(),y.shape[1]/SR)
