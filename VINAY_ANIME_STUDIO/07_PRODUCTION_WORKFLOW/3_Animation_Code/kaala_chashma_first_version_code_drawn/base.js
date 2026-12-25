const cv=document.getElementById('c'),ctx=cv.getContext('2d');
const mk=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const LA=mk(),la=LA.getContext('2d'),RI=mk(),ri=RI.getContext('2d');
let MOUTH=[];               // voice loudness per frame (set by renderer)
const talk=(t,wins)=>wins.some(([a,b])=>t>=a&&t<=b)?clamp(MOUTH[Math.round(t*30)]||0):undefined;
const blink=(t,off=0)=>{const p=(t+off)%3.1;return p<.13?Math.abs(p-.065)/.065:1};
const breathe=(t,o=0)=>Math.sin(t*2.2+o)*4;

/* backgrounds are painted once, with 15% margin for camera moves */
const BW=2208,BH=1242,cache={};
function bg(name,fn,blur=0){if(!cache[name]){const c=mk(BW,BH),g=c.getContext('2d');g.translate((BW-W)/2,(BH-H)/2);fn(g);
 if(blur){const d=mk(BW,BH),x=d.getContext('2d');x.drawImage(c,0,0);x.filter=`blur(${blur}px)`;x.drawImage(c,0,0);cache[name]=d}else cache[name]=c}return cache[name]}
function cam(z,dx=0,dy=0,rot=0){ctx.setTransform(1,0,0,1,0,0);ctx.translate(W/2,H/2);ctx.rotate(rot);ctx.scale(z,z);ctx.translate(-W/2+dx,-H/2+dy)}
const put=(c,par=1,dx=0)=>ctx.drawImage(c,-(BW-W)/2+dx*par,-(BH-H)/2);
const flat=()=>ctx.setTransform(1,0,0,1,0,0);
function lin(g,x0,y0,x1,y1,...stops){const r=g.createLinearGradient(x0,y0,x1,y1);stops.forEach((s,i)=>r.addColorStop(i/(stops.length-1),s));return r}
function glow(g,x,y,r,col,a=1){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=clamp(a);const gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,col);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,r*2,r*2);g.restore()}
/* character layer with colour grade + anime rim light */
function lit(draw,{tint,tint2,rim,rdx=-12,rdy=9,blur=0,alpha=1}={}){
 const m=ctx.getTransform();la.setTransform(1,0,0,1,0,0);la.globalCompositeOperation='source-over';la.clearRect(0,0,W,H);la.setTransform(m);draw(la);
 la.setTransform(1,0,0,1,0,0);
 if(tint){la.globalCompositeOperation='source-atop';la.fillStyle=lin(la,0,0,W,H,tint,tint2||tint);la.fillRect(0,0,W,H)}
 if(rim){ri.globalCompositeOperation='source-over';ri.clearRect(0,0,W,H);ri.drawImage(LA,0,0);ri.globalCompositeOperation='source-in';ri.fillStyle=rim;ri.fillRect(0,0,W,H);
  ri.globalCompositeOperation='destination-out';ri.drawImage(LA,rdx,rdy);la.globalCompositeOperation='source-atop';la.drawImage(RI,0,0)}
 ctx.save();flat();ctx.globalAlpha=alpha;if(blur)ctx.filter=`blur(${blur}px)`;ctx.drawImage(LA,0,0);ctx.restore()}
function motes(t,n,seed,col,x0,y0,x1,y1,speed=14,size=3){const r=rng(seed);ctx.save();ctx.globalCompositeOperation='lighter';
 for(let i=0;i<n;i++){const bx=lerp(x0,x1,r()),by=r(),ph=r()*9,s=r()*size+1;const y=y1-((by*(y1-y0)+t*speed*(0.4+r()))%(y1-y0));
  ctx.globalAlpha=.25+.45*Math.abs(Math.sin(t*1.7+ph));ell(ctx,bx+Math.sin(t+ph)*14,y,s,s,col)}ctx.restore()}
function speedLines(t,cx,cy,inner,col,n=120){const r=rng(100+Math.floor(t*12));ctx.save();ctx.fillStyle=col;
 for(let i=0;i<n;i++){const a=r()*TAU,d=inner*(.85+r()*.5),w=.003+r()*.012;ctx.beginPath();ctx.moveTo(cx+Math.cos(a)*d*1.25,cy+Math.sin(a)*d*.8);ctx.lineTo(cx+Math.cos(a-w)*1700,cy+Math.sin(a-w)*1700);ctx.lineTo(cx+Math.cos(a+w)*1700,cy+Math.sin(a+w)*1700);ctx.fill()}ctx.restore()}
function sparkle(g,x,y,r,a=1,col='#fff6c8'){g.save();g.globalAlpha=clamp(a);g.globalCompositeOperation='lighter';g.fillStyle=col;g.beginPath();g.moveTo(x,y-r);g.quadraticCurveTo(x,y,x+r,y);g.quadraticCurveTo(x,y,x,y+r);g.quadraticCurveTo(x,y,x-r,y);g.quadraticCurveTo(x,y,x,y-r);g.fill();g.restore()}

/* ---------- coin ---------- */
function arcText(g,str,R,mid,size,col,bottom,glowA){g.save();g.font=`800 ${size}px Mukta`;g.textAlign='center';g.textBaseline='middle';
 const ws=[...str].map(c=>g.measureText(c).width+size*.07),tot=ws.reduce((a,b)=>a+b,0)/R;let a=bottom?mid+tot/2:mid-tot/2;
 [...str].forEach((c,i)=>{const da=ws[i]/R;a+=bottom?-da/2:da/2;g.save();g.translate(Math.cos(a)*R,Math.sin(a)*R);g.rotate(a+(bottom?-Math.PI/2:Math.PI/2));
  if(glowA>0){g.shadowColor='#fff0a0';g.shadowBlur=34*glowA}g.fillStyle=col;g.fillText(c,0,0);g.restore();a+=bottom?-da/2:da/2});g.restore()}
function coin(g,x,y,r,o={}){const sx=o.sx??1,sy=o.sy??1,a=Math.max(.06,Math.abs(sx));g.save();g.translate(x,y);g.rotate(o.rot||0);g.scale(1,sy);
 const th=r*.13;for(let i=8;i>=0;i--)ell(g,(sx<0?-1:1)*th*i/8*(1-a),th*i/8*.55,r*a,r,i===8?OUT:'#9a6214');
 g.scale(a,1);
 const gr=g.createLinearGradient(-r,-r,r,r);gr.addColorStop(0,'#fff6b8');gr.addColorStop(.35,'#ffd04a');gr.addColorStop(.65,'#e09a1c');gr.addColorStop(1,'#ffe07a');
 ell(g,0,0,r,r,gr,Math.max(3,r*.035),'#5a3608');
 ell(g,0,0,r*.9,r*.9,null,Math.max(2,r*.028),'#a86e10');ell(g,0,0,r*.6,r*.6,'rgba(255,190,50,.5)',Math.max(2,r*.028),'#a86e10');
 for(let i=0;i<36;i++){const q=i/36*TAU;if(o.text&&Math.abs(Math.sin(q))>.35)continue;ell(g,Math.cos(q)*r*.75,Math.sin(q)*r*.75,r*.022,r*.022,'#8a5608')}
 /* centre symbol: eye with a four-point star */
 g.lineWidth=Math.max(2,r*.045);g.strokeStyle='#7a4a06';g.stroke(P(`M ${-r*.42} 0 Q 0 ${-r*.4} ${r*.42} 0 Q 0 ${r*.4} ${-r*.42} 0 Z`));
 const s=r*.22;g.fillStyle=o.core||'#7a4a06';if(o.core){g.shadowColor=o.core;g.shadowBlur=r*.2}g.beginPath();g.moveTo(0,-s);g.quadraticCurveTo(0,0,s,0);g.quadraticCurveTo(0,0,0,s);g.quadraticCurveTo(0,0,-s,0);g.quadraticCurveTo(0,0,0,-s);g.fill();g.shadowBlur=0;
 if(o.text){const c1=o.lit1>0?'#fffdf0':'#8a5608',c2=o.lit2>0?'#fffdf0':'#8a5608';
  arcText(g,'ONE FLIP',r*.75,-Math.PI/2,r*.17,c1,false,o.lit1||0);arcText(g,'ONE REALITY',r*.75,Math.PI/2,r*.15,c2,true,o.lit2||0);
  for(const q of[0,Math.PI])ell(g,Math.cos(q)*r*.75,0,r*.03,r*.03,'#8a5608')}
 g.restore()}

/* ---------- backgrounds ---------- */
function bgRoom(g){g.fillStyle=lin(g,0,-80,0,1160,'#171b45','#2b2a62');g.fillRect(-150,-90,W+300,H+180);
 g.fillStyle='#232452';for(let x=-150;x<W+150;x+=90)g.fillRect(x,-90,3,930);
 /* window */
 g.save();g.beginPath();g.rect(1180,90,560,540);g.clip();g.fillStyle=lin(g,0,90,0,630,'#0b1440','#27468f','#6c6fb5');g.fillRect(1180,90,560,540);
 const r=rng(5);for(let i=0;i<70;i++)ell(g,1180+r()*560,90+r()*300,r()*2+.8,r()*2+.8,'#fff');
 glow(g,1600,200,170,'#8fa8ff',.6);ell(g,1600,200,62,62,'#f4f6ff');ell(g,1580,185,13,13,'#d7dcf2');ell(g,1622,222,9,9,'#d7dcf2');
 for(let i=0,x=1180;i<8;i++){const w=60+r()*60,h=90+r()*190;g.fillStyle='#10163a';g.fillRect(x,630-h,w,h);for(let k=0;k<9;k++)if(r()>.35){g.fillStyle=r()>.5?'#ffd98a':'#8fd6ff';g.fillRect(x+8+(k%3)*18,645-h+Math.floor(k/3)*26,9,12)}x+=w+6}g.restore();
 g.lineWidth=22;g.strokeStyle='#4a3f6e';g.strokeRect(1180,90,560,540);g.lineWidth=12;g.beginPath();g.moveTo(1460,90);g.lineTo(1460,630);g.stroke();
 sh(g,'M 1110 40 L 1200 40 C 1190 300 1215 520 1150 720 L 1100 720 Z','#6b3f7d',5);sh(g,'M 1810 40 L 1720 40 C 1730 300 1705 520 1770 720 L 1820 720 Z','#6b3f7d',5);
 /* lamp + shelf + floor */
 glow(g,210,420,520,'#ff9b4a',.55);sh(g,'M 150 330 L 270 330 L 310 450 L 110 450 Z','#ffc879',6);ln(g,'M 210 450 L 210 840',OUT,14);
 sh(g,'M 420 250 L 800 250 L 800 270 L 420 270 Z','#5a3b52',4);[['#c9546a',440,110],['#4d8fc0',480,90],['#e0a94a',522,120],['#5fae8a',566,95]].forEach(([c,x,h])=>sh(g,`M ${x} ${250-h} h 32 v ${h} h -32 Z`,c,4));
 g.fillStyle=lin(g,0,840,0,1160,'#4a2f45','#241728');g.fillRect(-150,840,W+300,320);ln(g,'M -150 840 L 2070 840',OUT,6);}
function bgKitchen(g){g.fillStyle=lin(g,0,-90,0,700,'#ffdca0','#f6b978');g.fillRect(-150,-90,W+300,900);
 g.strokeStyle='rgba(160,90,50,.28)';g.lineWidth=3;for(let x=-150;x<2070;x+=96){g.beginPath();g.moveTo(x,330);g.lineTo(x,720);g.stroke()}for(let y=330;y<=720;y+=78){g.beginPath();g.moveTo(-150,y);g.lineTo(2070,y);g.stroke()}
 /* night window */
 g.fillStyle=lin(g,0,100,0,420,'#152054','#4a62a8');g.fillRect(180,90,360,300);ell(g,460,160,30,30,'#fdf8e0');const r=rng(9);for(let i=0;i<25;i++)ell(g,190+r()*340,100+r()*200,1.8,1.8,'#fff');g.lineWidth=18;g.strokeStyle='#8a5233';g.strokeRect(180,90,360,300);g.beginPath();g.moveTo(360,90);g.lineTo(360,390);g.stroke();
 /* shelf with steel dabbas */
 sh(g,'M 1200 230 H 1900 V 255 H 1200 Z','#8a5233',5);for(let i=0;i<5;i++){const x=1225+i*135,h=90+(i%2)*34;sh(g,`M ${x} ${230-h} h 100 v ${h} h -100 Z`,lin(g,x,0,x+100,0,'#8d98a8','#f2f6fb','#9aa5b5','#6f7989'),5);sh(g,`M ${x-5} ${230-h-18} h 110 v 20 h -110 Z`,'#c8d0dc',5)}
 ln(g,'M 1230 300 H 1880',OUT,8);[1290,1420,1550,1690].forEach((x,i)=>{ln(g,`M ${x} 300 V ${430+i%2*30}`,'#8993a3',11);ell(g,x,455+i%2*30,i%2?38:28,i%2?26:34,'#aab4c2',5)});
 /* counter */
 sh(g,'M -150 720 H 2070 V 770 H -150 Z','#4b3b46',6);g.fillStyle=lin(g,0,770,0,1160,'#a4603a','#6b3a27');g.fillRect(-150,772,2220,390);for(let x=-100;x<2070;x+=360){g.lineWidth=6;g.strokeStyle=OUT;g.strokeRect(x,810,320,300);ell(g,x+280,900,11,11,'#e9c46a',4)}
 /* stove + pot */
 sh(g,'M 1330 672 H 1780 V 720 H 1330 Z','#2f3440',6);sh(g,'M 1430 530 H 1680 L 1662 660 Q 1555 690 1448 660 Z',lin(g,1430,0,1680,0,'#7c8796','#eef3f9','#8f9aaa'),6);ell(g,1555,530,128,22,'#b9c2d0',6);ln(g,'M 1430 560 h -34 M 1680 560 h 34',OUT,16);}
function steamFlame(t){for(let i=0;i<9;i++){const x=1475+i*20,h=14+7*Math.sin(t*19+i*2);sh(ctx,`M ${x-8} 672 Q ${x} ${672-h*1.7} ${x+8} 672 Z`,'#4fb4ff',0)}glow(ctx,1555,670,150,'#3d8dff',.45);
 ctx.save();ctx.strokeStyle='#fff';ctx.lineCap='round';for(let i=0;i<4;i++){const p=(t*.45+i*.25)%1;ctx.globalAlpha=(1-p)*.5*Math.min(1,p*5);ctx.lineWidth=14+p*26;ctx.beginPath();const x=1490+i*44,y=505-p*200;ctx.moveTo(x,y);ctx.bezierCurveTo(x-36,y-34,x+36,y-66,x+Math.sin(t+i)*20,y-104);ctx.stroke()}ctx.restore()}
function bgFloor(g){g.fillStyle=lin(g,0,-90,0,1160,'#120f2c','#5b3b3c','#8a5a3e');g.fillRect(-150,-90,W+300,H+180);
 g.save();g.fillStyle='#19152f';g.fillRect(-150,-90,W+300,400);g.fillStyle=lin(g,0,310,0,1160,'#4d2f30','#a66c45');g.fillRect(-150,310,W+300,850);
 g.strokeStyle='rgba(30,12,16,.65)';g.lineWidth=5;for(let i=-9;i<=9;i++){g.beginPath();g.moveTo(960+i*75,310);g.lineTo(960+i*330,1160);g.stroke()}
 [330,362,415,500,640,860].forEach(y=>{g.beginPath();g.moveTo(-150,y);g.lineTo(2070,y);g.stroke()});g.restore();
 g.save();g.globalAlpha=.2;sh(g,'M 620 310 L 1010 310 L 1560 1160 L 500 1160 Z','#9fc0ff',0);g.restore();ln(g,'M -150 310 H 2070',OUT,10)}
function bgEntry(g){g.fillStyle=lin(g,0,-90,0,1160,'#caa36f','#a87850');g.fillRect(-150,-90,W+300,H+180);g.strokeStyle='rgba(70,40,30,.4)';g.lineWidth=4;
 for(let x=-150;x<2070;x+=250){g.beginPath();g.moveTo(x,-90);g.lineTo(x,1160);g.stroke()}for(let y=-90;y<1160;y+=250){g.beginPath();g.moveTo(-150,y);g.lineTo(2070,y);g.stroke()}
 sh(g,'M 250 230 H 1670 V 940 H 250 Z','#7b3f55',8);g.lineWidth=14;g.strokeStyle='#f0b93a';g.setLineDash([34,20]);g.strokeRect(290,270,1340,630);g.setLineDash([]);
 g.fillStyle=lin(g,0,0,1920,1080,'rgba(10,10,50,.5)','rgba(10,10,50,.05)','rgba(10,10,50,.45)');g.fillRect(-150,-90,W+300,H+180)}
function chappal(g,x,y,rot,col,strap,a=1){g.save();g.globalAlpha=a;g.translate(x,y);g.rotate(rot);
 const d='M 0 -150 C 62 -150 78 -90 66 -30 C 56 20 68 60 66 100 C 62 170 -52 170 -56 100 C -58 60 -50 30 -62 -30 C -76 -96 -60 -150 0 -150 Z';
 g.save();g.translate(14,18);sh(g,d,'rgba(0,0,0,.35)',0);g.restore();sh(g,d,col,7);g.save();g.scale(.82,.88);sh(g,d,'rgba(255,255,255,.16)',0);g.restore();
 ln(g,'M -54 10 Q -30 -70 2 -84 Q 34 -70 58 10',OUT,32);ln(g,'M -54 10 Q -30 -70 2 -84 Q 34 -70 58 10',strap,22);ell(g,2,-86,13,13,strap,5);g.restore()}
function bgWall(g){g.fillStyle=lin(g,0,-90,0,1160,'#e7b98c','#b97f66');g.fillRect(-150,-90,W+300,H+180);g.fillStyle='rgba(255,240,220,.22)';
 for(let y=-60,j=0;y<1160;y+=110,j++)for(let x=-120+(j%2)*60;x<2070;x+=120){g.beginPath();g.moveTo(x,y-20);g.lineTo(x+14,y);g.lineTo(x,y+20);g.lineTo(x-14,y);g.fill()}
 glow(g,240,80,700,'#ffb45a',.35)}
function bgLiving(g){g.fillStyle=lin(g,0,-90,0,900,'#2a3560','#4b4f7e');g.fillRect(-150,-90,W+300,H+180);
 g.fillStyle='#f2d9a0';g.fillRect(190,120,300,230);g.lineWidth=16;g.strokeStyle='#5a3b2e';g.strokeRect(190,120,300,230);ell(g,340,200,42,42,'#e2815a');sh(g,'M 200 345 L 300 230 L 370 300 L 420 255 L 482 345 Z','#4c7a68',0);
 ell(g,1560,190,88,88,'#f4efe4',14,'#5a3b2e');ln(g,'M 1560 190 V 135 M 1560 190 L 1602 205',OUT,9);
 glow(g,1780,520,560,'#ffa752',.5);sh(g,'M 1720 430 L 1850 430 L 1890 560 L 1680 560 Z','#ffc879',6);ln(g,'M 1785 560 V 900',OUT,14);
 g.fillStyle='#33233c';g.fillRect(-150,900,W+300,260)}
function sofa(g){sh(g,'M 420 1100 V 560 Q 420 470 540 470 H 1380 Q 1500 470 1500 560 V 1100 Z','#8c3f58',8);ln(g,'M 960 500 V 1000','#6f2f45',10);
 sh(g,'M 300 720 Q 300 650 380 650 H 450 Q 500 650 500 720 V 1140 H 300 Z','#a34b66',8);sh(g,'M 1420 720 Q 1420 650 1470 650 H 1540 Q 1620 650 1620 720 V 1140 H 1420 Z','#a34b66',8)}

function maaArms(q){const C=CH.maa;for(const s of[-1,1]){limb(q,[[s*128,215],[s*186,372],[s*56,420]],52,C.blouse,'#8d2038');}
 ell(q,0,438,108,30,'#dfe5ee',7);ell(q,0,432,80,18,'#f7b24a',4);for(const[a,b]of[[-30,425],[5,420],[35,428]])ell(q,a,b,24,17,'#e8953a',4);
 for(const s of[-1,1]){smallHand(q,'maa',s*88,428,s*1.35,false);ln(q,`M ${s*122} 395 l ${s*-4} 40`,'#ffd45a',9)}}
function newspaper(g,y){g.save();g.translate(0,y);
 for(const s of[-1,1])limb(g,[[s*185,240],[s*345,430],[s*262,400]],62,CH.papa.top,CH.papa.topS);
 sh(g,'M -250 200 L -4 228 L -4 560 L -262 528 Z','#f3efe2',6);sh(g,'M 250 200 L 4 228 L 4 560 L 262 528 Z','#e8e3d4',6);
 g.fillStyle='#4a4550';g.font='800 44px Mukta';g.textAlign='center';g.save();g.transform(1,.11,0,1,-126,268);g.fillText('आज की खबर',0,0);g.restore();
 for(let i=0;i<7;i++){ln(g,`M -228 ${305+i*30} L -36 ${326+i*30}`,'#8c8792',7);ln(g,`M 36 ${326+i*30} L 228 ${305+i*30}`,'#8c8792',7)}
 sh(g,'M 50 248 L 215 230 L 215 290 L 50 306 Z','#9db4c8',4);
 for(const s of[-1,1])smallHand(g,'papa',s*252,388,s*1.5,false);g.restore()}
function bigHand(g){const C=CH.aarav;
 sh(g,'M 700 1400 L 760 990 Q 960 940 1190 990 L 1290 1400 Z',C.top,9);
 const parts=[[850,760,790,520,100],[950,740,930,450,108],[1055,745,1075,465,102],[1145,790,1215,575,88],[850,900,665,745,128],[665,745,610,640,100],[965,860,965,1010,230]];
 const palm=P('M 800 760 C 870 690 1110 690 1180 780 C 1200 880 1130 990 1085 1030 L 850 1030 C 800 960 780 860 800 760 Z');
 unionHand(g,parts,palm,C.skin,C.skinS,9);
 g.save();g.globalAlpha=.8;for(const p of parts.slice(0,4))ln(g,`M ${p[0]+p[4]*.3} ${p[1]} L ${p[2]+p[4]*.3} ${p[3]+14}`,C.skinS,p[4]*.2);g.restore();
 ln(g,'M 800 640 Q 830 632 862 624 M 892 590 Q 925 582 960 586 M 1032 600 Q 1064 600 1098 610 M 1140 690 Q 1166 696 1190 708',C.skinS,8);
 ln(g,'M 838 830 C 890 880 940 940 950 1000 M 860 780 C 940 800 1060 800 1140 850',C.skinS,9);
 sh(g,'M 748 990 Q 960 935 1198 990 L 1206 1062 Q 960 1012 738 1062 Z',C.topS,9);ln(g,'M 800 995 v 50 M 870 980 v 50 M 950 972 v 50 M 1035 974 v 50 M 1115 984 v 50',C.top,8)}
