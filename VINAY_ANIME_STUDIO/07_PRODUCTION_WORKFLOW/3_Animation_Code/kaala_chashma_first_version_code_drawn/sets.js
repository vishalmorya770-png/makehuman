const R4=(g,x,y,w,h,f,lw=6,r=0)=>{g.beginPath();g.roundRect(x,y,w,h,r);if(f){g.fillStyle=f;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=OUT;g.stroke()}};
const skyG=(g,...c)=>{g.fillStyle=lin(g,0,-90,0,900,...c);g.fillRect(-160,-90,W+320,H+180)};
function stars(g,seed,n,y1=600){const r=rng(seed);for(let i=0;i<n;i++)ell(g,r()*2100-90,r()*y1-60,r()*2.4+.6,r()*2.4+.6,'#fff')}
function city(g,x0,x1,base,seed,col,lit_=true,hmin=120,hvar=330){const r=rng(seed);for(let x=x0;x<x1;){const w=70+r()*110,h=hmin+r()*hvar;g.fillStyle=col;g.fillRect(x,base-h,w,h+2);
 if(lit_)for(let yy=base-h+18;yy<base-20;yy+=34)for(let xx=x+12;xx<x+w-16;xx+=26){const v=r();if(v>.55){g.fillStyle=v>.8?'#8fd6ff':'#ffd98a';g.fillRect(xx,yy,11,16)}}x+=w+5}}
/* Aarav's small old room: the same fan, chair and family photo at the end of the story */
function bgSmall(g){g.fillStyle=lin(g,0,-90,0,860,'#4a6480','#6d8798');g.fillRect(-160,-90,W+320,960);const r=rng(12);for(let i=0;i<26;i++){g.fillStyle='rgba(30,40,60,.13)';g.beginPath();g.ellipse(r()*1900,r()*800,20+r()*60,8+r()*24,r(),0,TAU);g.fill()}
 g.fillStyle=lin(g,0,150,0,470,'#101b4a','#34508f');g.fillRect(150,150,330,300);ell(g,400,215,34,34,'#f6f3dc');stars(g,3,0);city(g,150,460,450,8,'#111a3c',true,50,120);g.lineWidth=20;g.strokeStyle='#8b5e3c';g.strokeRect(150,150,330,300);g.beginPath();g.moveTo(315,150);g.lineTo(315,450);g.stroke();
 /* family photo */
 R4(g,1090,210,250,180,'#7a4a2a',7);R4(g,1110,230,210,140,'#cfe8f2',4);[['#96593d','#e6b08a',1160],['#1f8a70','#f3c29c',1215],['#2e73bd','#f6c9a4',1270]].forEach(([c,s,x])=>{sh(g,`M ${x-32} 368 Q ${x} 300 ${x+32} 368 Z`,c,3);ell(g,x,305,21,24,s,3);ell(g,x,291,23,14,'#2b1b28')});
 R4(g,1560,190,170,200,'#f4efe2',5);g.fillStyle='#c94b4b';g.fillRect(1560,190,170,48);g.fillStyle='#665e6e';for(let y=262;y<380;y+=28)for(let x=1578;x<1720;x+=32)g.fillRect(x,y,14,9);
 g.fillStyle=lin(g,0,860,0,1160,'#8a6248','#4d3326');g.fillRect(-160,860,W+320,300);ln(g,'M -160 860 H 2080',OUT,7);for(let x=-100;x<2100;x+=260)ln(g,`M ${x} 866 L ${x-120} 1160`,'rgba(40,20,10,.4)',4);
 /* bed */
 R4(g,40,640,70,330,'#6e4430',7,10);R4(g,100,780,620,110,'#c9d5ea',7,24);R4(g,100,860,620,70,'#6e4430',7,10);sh(g,'M 330 778 C 430 750 620 760 718 786 L 718 880 L 330 880 Z','#b4566e',7);R4(g,130,730,170,70,'#fbfbff',6,30);
 /* chair */
 ln(g,'M 1530 600 V 970 M 1700 800 V 970',OUT,26);ln(g,'M 1530 600 V 970 M 1700 800 V 970','#9a6b45',15);R4(g,1515,590,34,150,'#b07d52',6,8);R4(g,1505,790,225,42,'#b07d52',6,10);ln(g,'M 1540 630 H 1544','#000',2)}
function fan(t,speed=9,x=960,y=40){ctx.save();ln(ctx,`M ${x} ${y-160} V ${y}`,OUT,16);ctx.translate(x,y+10);ctx.scale(1,.26);for(let i=0;i<3;i++){ctx.save();ctx.rotate(t*speed+i*TAU/3);sh(ctx,'M 30 -26 C 150 -70 300 -50 320 0 C 300 50 150 60 30 26 Z','#d9c7a5',8);ctx.restore()}ell(ctx,0,0,52,52,'#8a7a62',8);ctx.restore()}
function bgOffice(g){g.fillStyle=lin(g,0,-90,0,900,'#b9c6d6','#8b9bb3');g.fillRect(-160,-90,W+320,H+180);
 for(const x of[140,760,1380]){g.fillStyle=lin(g,0,90,0,480,'#8fc4ee','#dff0ff');g.fillRect(x,90,420,390);city(g,x,x+400,480,x,'#7f93b8',false,60,180);for(let y=100;y<470;y+=42){g.fillStyle='rgba(240,244,250,.55)';g.fillRect(x,y,420,13)}g.lineWidth=14;g.strokeStyle='#56627a';g.strokeRect(x,90,420,390)}
 ell(g,1880,200,62,62,'#f4efe4',10,'#56627a');ln(g,'M 1880 200 V 158 M 1880 200 H 1912',OUT,7);g.fillStyle='#4e5568';g.fillRect(-160,900,W+320,260)}
function desk(g){R4(g,180,760,900,44,'#9a6840',8,10);R4(g,210,802,840,330,'#7a4f32',8);R4(g,770,555,250,170,'#232838',8,14);R4(g,786,570,218,138,'#6fb7e8',0,8);ln(g,'M 895 725 V 758',OUT,18);for(let i=0;i<5;i++)R4(g,230-i*3,742-i*20,190,22,'#f3f1ea',4,4);R4(g,480,716,56,46,'#c9546a',5,8);ln(g,'M 540 726 q 26 2 0 24','#c9546a',9)}
function bgStreet(g){skyG(g,'#1c2245','#4b5480','#8b86a8');city(g,-160,2080,620,14,'#2b2f52',true,160,330);
 [[-60,'#7b4a5c','चाय'],[470,'#4a6b7b','किराना'],[1000,'#6b5a8a','मोबाइल'],[1540,'#7b6340','मिठाई']].forEach(([x,c,n])=>{R4(g,x,460,470,440,c,7);R4(g,x+40,490,390,90,'#f3e6c4',6,12);g.fillStyle='#4a2f3f';g.font='800 62px Mukta';g.textAlign='center';g.textBaseline='middle';g.fillText(n,x+235,537);
  R4(g,x+50,640,230,200,'#ffd48a',7);ln(g,`M ${x+165} 640 V 840`,OUT,6);R4(g,x+310,640,110,260,'#33233c',7);for(let i=0;i<8;i++)sh(g,`M ${x+20+i*54} 590 h 54 v 34 q -27 22 -54 0 Z`,i%2?'#e8ddd0':'#c24d58',4)});
 g.fillStyle=lin(g,0,900,0,1160,'#4c5272','#23263c');g.fillRect(-160,900,W+320,260);ln(g,'M -160 900 H 2080',OUT,8);const r=rng(3);for(let i=0;i<46;i++){g.fillStyle=['rgba(255,210,140,.28)','rgba(150,190,255,.22)'][i%2];g.beginPath();g.ellipse(r()*2000,930+r()*180,20+r()*90,3+r()*7,0,0,TAU);g.fill()}
 for(const x of[330,1490]){ln(g,`M ${x} 280 V 930`,'#161222',18);ell(g,x,268,34,30,'#ffe9b0',6);glow(g,x,280,260,'#ffc870',.55)}}
function facade(g,shut){skyG(g,'#151a3a','#3c3f6c','#7a6c8e');city(g,-160,2080,640,31,'#20233f',true,150,320);
 R4(g,430,120,1060,800,'#6e4a3a',9);for(let y=150;y<900;y+=46)for(let x=440+(y%92?0:40);x<1470;x+=82){g.strokeStyle='rgba(40,20,20,.35)';g.lineWidth=3;g.strokeRect(x,y,82,46)}
 R4(g,520,190,880,150,'#2e1c22',9,16);g.fillStyle='#f0c56a';g.textAlign='center';g.textBaseline='middle';g.font='800 76px Mukta';g.fillText('पुरानी यादें',960,242);g.font='800 42px Mukta';g.fillText('ANTIQUE SHOP',960,305);
 for(const x of[500,1100]){R4(g,x,420,320,340,'#ffcb73',10);glow(g,x+160,590,240,'#ffb04a',.5);ln(g,`M ${x+160} 420 V 760 M ${x} 590 H ${x+320}`,'#4a2a22',10);ell(g,x+80,540,44,44,'#f3e6c4',8,'#7a4a2a');sh(g,`M ${x+210} 750 C ${x+170} 690 ${x+215} 670 ${x+225} 640 h 36 C ${x+270} 670 ${x+315} 690 ${x+275} 750 Z`,'#4f8f8a',6);sh(g,`M ${x+40} 750 l 24 -90 h 60 l 24 90 Z`,'#c9546a',6)}
 R4(g,865,430,190,490,'#3a2430',10,14);R4(g,893,470,134,180,'#ffd48a',7,60);ell(g,1025,690,11,11,'#f0c56a',4);
 if(shut){for(const[x,w]of[[488,344],[855,210],[1088,344]]){R4(g,x,405,w,515,'#7b8192',9);for(let y=430;y<910;y+=34)ln(g,`M ${x+8} ${y} H ${x+w-8}`,'#4b5060',6);ell(g,x+w/2,892,15,15,'#c9a24a',5)}
  g.save();g.translate(960,590);g.rotate(-.06);R4(g,-150,-66,300,132,'#f3e6c4',9,14);g.fillStyle='#b02a3a';g.font='800 92px Mukta';g.fillText('बंद',0,6);g.restore()}
 g.fillStyle=lin(g,0,920,0,1160,'#4a4660','#242237');g.fillRect(-160,920,W+320,240);ln(g,'M -160 920 H 2080',OUT,8)}
function bgShopIn(g){g.fillStyle=lin(g,0,-90,0,1160,'#2b1721','#5a3328');g.fillRect(-160,-90,W+320,H+180);const r=rng(19);
 for(const y of[230,440,650]){R4(g,-160,y,W+320,30,'#6b432c',7);for(let x=-90;x<2050;x+=130+r()*50){const k=Math.floor(r()*5),c=['#4f8f8a','#c9546a','#d9a441','#7d6bb0','#a9713f'][Math.floor(r()*5)];
   if(k===0){ell(g,x+50,y-62,50,56,'#f3e6c4',9,'#7a4a2a');ln(g,`M ${x+50} ${y-62} v -34 M ${x+50} ${y-62} h 24`,OUT,6)}else if(k===1){sh(g,`M ${x+30} ${y} C ${x-6} ${y-60} ${x+32} ${y-80} ${x+36} ${y-124} h 30 C ${x+70} ${y-80} ${x+108} ${y-60} ${x+72} ${y} Z`,c,6)}
   else if(k===2){R4(g,x+20,y-90,34,90,c,5);R4(g,x+58,y-116,30,116,'#8a4f3a',5);R4(g,x+92,y-76,28,76,'#47617f',5)}else if(k===3){ln(g,`M ${x+55} ${y} v -60`,'#c9a24a',12);sh(g,`M ${x+12} ${y-56} L ${x+34} ${y-128} h 44 L ${x+100} ${y-56} Z`,'#ffcf7d',6);glow(g,x+55,y-80,130,'#ffb04a',.5)}else{R4(g,x+14,y-100,90,100,'#8a5b38',6,8);ell(g,x+59,y-52,26,30,'#cfe0d8',5)}}}
 ln(g,'M 960 -90 V 60',OUT,10);sh(g,'M 880 150 Q 960 20 1040 150 Z','#c9963f',8);glow(g,960,170,620,'#ffb559',.6);g.fillStyle='#3a2320';g.fillRect(-160,930,W+320,230)}
function counter(g){R4(g,-160,800,W+320,46,'#8a5a36',8);R4(g,-160,844,W+320,320,'#5e3a28',8);for(let x=-100;x<2100;x+=330)R4(g,x,880,280,240,null,6,14)}
function bgLux(g){g.fillStyle=lin(g,0,-90,0,900,'#f6e3bc','#e7c78f');g.fillRect(-160,-90,W+320,H+180);
 g.save();g.beginPath();g.rect(560,100,1240,640);g.clip();g.fillStyle=lin(g,0,100,0,740,'#2a2b72','#b561a0','#ffb27d');g.fillRect(560,100,1240,640);stars(g,4,60,300);ell(g,1620,230,56,56,'#fff3d0');city(g,560,1800,740,23,'#2a2452',true,170,420);g.restore();
 g.lineWidth=20;g.strokeStyle='#a9772f';g.strokeRect(560,100,1240,640);for(const x of[870,1180,1490])ln(g,`M ${x} 100 V 740`,'#a9772f',14);
 sh(g,'M 520 60 H 640 C 620 300 660 520 580 760 H 520 Z','#8c2f55',7);sh(g,'M 1840 60 H 1720 C 1740 300 1700 520 1780 760 H 1840 Z','#8c2f55',7);
 ln(g,'M 960 -90 V 50','#a9772f',8);for(let i=-3;i<=3;i++){const x=960+i*62,y=110-Math.abs(i)*14;ln(g,`M 960 40 Q ${x} 60 ${x} ${y}`,'#c9962e',7);ell(g,x,y+12,13,18,'#fffbe0',4)}glow(g,960,110,520,'#ffe9a0',.55);
 /* big TV */
 R4(g,40,230,450,270,'#141622',9,14);R4(g,58,248,414,234,lin(g,58,248,470,480,'#3d7bd9','#b05fd0','#ff9e70'),0,8);sh(g,'M 90 470 L 210 340 L 280 420 L 350 370 L 440 470 Z','#1d2a4a',0);R4(g,60,560,420,150,'#7a4a2a',8,12);ln(g,'M 200 560 V 710 M 340 560 V 710',OUT,5);
 g.fillStyle=lin(g,0,880,0,1160,'#b9845a','#7c4f38');g.fillRect(-160,880,W+320,280);ln(g,'M -160 880 H 2080',OUT,7);g.fillStyle='#7a2448';g.beginPath();g.ellipse(960,1010,760,110,0,0,TAU);g.fill();g.lineWidth=10;g.strokeStyle='#e9b85a';g.stroke();
 R4(g,1520,620,500,190,'#8c2f55',9,60);R4(g,1420,760,620,130,'#fbf3e4',9,34);sh(g,'M 1640 756 C 1760 730 1960 740 2050 764 L 2050 890 H 1640 Z','#c04a73',8);R4(g,1450,710,190,80,'#fff',7,36)}
function bgBroken(g){g.fillStyle=lin(g,0,-90,0,870,'#525c52','#6d705c');g.fillRect(-160,-90,W+320,H+180);const r=rng(41);for(let i=0;i<34;i++){g.fillStyle=i%3?'rgba(30,35,25,.2)':'#7a5544';g.beginPath();const x=r()*2000,y=r()*820;g.moveTo(x,y);for(let k=1;k<7;k++)g.lineTo(x+Math.cos(k)*(20+r()*70),y+Math.sin(k)*(15+r()*50));g.fill()}
 for(const[x,y]of[[220,60],[760,20],[1650,120],[1200,300]]){let px=x,py=y;for(let i=0;i<9;i++){const nx=px+(r()-.5)*120,ny=py+40+r()*40;ln(g,`M ${px} ${py} L ${nx} ${ny}`,'#1d201a',6-i*.5);if(i%3===1)ln(g,`M ${nx} ${ny} l ${(r()-.5)*160} ${20+r()*30}`,'#1d201a',3);px=nx;py=ny}}
 g.fillStyle=lin(g,0,190,0,520,'#5a2a2a','#c2683a');g.fillRect(1330,190,380,330);city(g,1330,1700,520,7,'#241a1a',false,60,200);g.lineWidth=18;g.strokeStyle='#4a3626';g.strokeRect(1330,190,380,330);ln(g,'M 1330 250 L 1470 340 L 1420 520 M 1470 340 L 1710 290','#e8e0d0',5);ln(g,'M 1345 500 L 1700 390','#6b4a30',34);
 g.fillStyle=lin(g,0,870,0,1160,'#4a3b2e','#221a16');g.fillRect(-160,870,W+320,290);ln(g,'M -160 870 H 2080',OUT,7);for(let i=0;i<60;i++){const x=r()*2000,y=900+r()*200;sh(g,`M ${x} ${y} l ${20+r()*60} ${-8-r()*22} l ${14+r()*30} ${22+r()*14} Z`,'#7c7466',4)}
 R4(g,150,790,520,90,'#6d6a55',7,10);sh(g,'M 150 880 L 190 960 M 660 880 L 620 970',null,16)}
function bgRuins(g){skyG(g,'#3a1440','#a8364a','#ff9a45');ell(g,1500,240,130,130,'#ffd9a0');glow(g,1500,240,480,'#ff8a3c',.6);
 const r=rng(52);for(const[base,col,hm]of[[700,'#4a2440',260],[800,'#2c1730',330]]){for(let x=-160;x<2080;){const w=120+r()*150,h=hm*(.45+r());g.fillStyle=col;g.beginPath();g.moveTo(x,base);g.lineTo(x,base-h);for(let k=1;k<=4;k++)g.lineTo(x+w*k/4,base-h+(k%2?50+r()*70:r()*40));g.lineTo(x+w,base);g.fill();g.fillStyle='#ff9a45';for(let i=0;i<5;i++)if(r()>.6)g.fillRect(x+15+r()*(w-40),base-h*.6*r()-20,14,22);x+=w+r()*40}}
 g.fillStyle=lin(g,0,780,0,1160,'#4d3038','#1b1018');g.fillRect(-160,780,W+320,380);sh(g,'M 820 780 H 1100 L 1700 1160 H 220 Z','#2a2026',6);for(let y=830,w=14;y<1150;y+=110,w+=9)R4(g,960-w/2,y,w,60,'#c9a86a',0);
 let px=500,py=850;for(let i=0;i<14;i++){const nx=px+60+r()*50,ny=py+(r()-.5)*90;ln(g,`M ${px} ${py} L ${nx} ${ny}`,'#0d070c',9);px=nx;py=ny}for(let i=0;i<46;i++){const x=r()*2000,y=800+r()*340;sh(g,`M ${x} ${y} l ${18+r()*70} ${-10-r()*30} l ${12+r()*40} ${28+r()*18} Z`,'#5c4650',4)}}
function bgStage(g){g.fillStyle=lin(g,0,-90,0,900,'#0a0620','#2a0f52');g.fillRect(-160,-90,W+320,H+180);for(let i=0;i<11;i++){const x=-60+i*205;R4(g,x,60,120,150,'#191236',6,12);ell(g,x+60,135,40,40,['#ff4fa0','#4fd8ff','#ffd23f'][i%3],6)}
 R4(g,330,280,1260,430,'#1a0f3c',10,20);g.fillStyle='#ffd23f';g.textAlign='center';g.textBaseline='middle';g.font='800 150px Mukta';g.shadowColor='#ff4fa0';g.shadowBlur=50;g.fillText('AARAV',600,420);g.fillText('LIVE',1320,420);g.shadowBlur=0;
 for(const x of[60,1660]){R4(g,x,460,230,440,'#141020',9,14);ell(g,x+115,590,70,70,'#2a2440',9);ell(g,x+115,770,88,88,'#2a2440',9)}g.fillStyle=lin(g,0,900,0,1160,'#3b2257','#120a22');g.fillRect(-160,900,W+320,260);ln(g,'M -160 900 H 2080','#ff4fa0',9)}
function stageLive(t){ctx.save();ctx.globalCompositeOperation='lighter';const c=['rgba(255,70,160,.16)','rgba(60,210,255,.16)','rgba(255,210,60,.16)'];for(let i=0;i<6;i++){const x=120+i*340,a=Math.sin(t*1.7+i*1.4)*.45;ctx.save();ctx.translate(x,-60);ctx.rotate(a);ctx.fillStyle=c[i%3];ctx.beginPath();ctx.moveTo(-14,0);ctx.lineTo(14,0);ctx.lineTo(170,1200);ctx.lineTo(-170,1200);ctx.fill();ctx.restore()}ctx.restore()}
function crowd(t){const r=rng(17);for(let i=0;i<26;i++){const x=i*80-60+r()*40,y=1070+r()*70+Math.sin(t*7+i)*14,s=56+r()*24;ctx.fillStyle='#0b0616';ell(ctx,x,y,s,s,'#0b0616');ctx.beginPath();ctx.ellipse(x,y+s*2,s*1.7,s*1.5,0,0,TAU);ctx.fill();if(i%3===0)ln(ctx,`M ${x+s} ${y+s} L ${x+s+30+Math.sin(t*6+i)*22} ${y-90}`,'#0b0616',24)}}
function bgBoard(g){g.fillStyle=lin(g,0,-90,0,900,'#2d3550','#47506e');g.fillRect(-160,-90,W+320,H+180);g.fillStyle=lin(g,0,60,0,700,'#5aa6e8','#d8efff');g.fillRect(120,60,1680,650);city(g,120,1780,710,61,'#6f86b4',false,120,380);city(g,120,1780,710,62,'#43598c',true,70,220);
 g.lineWidth=18;g.strokeStyle='#1d2236';g.strokeRect(120,60,1680,650);for(let x=540;x<1800;x+=420)ln(g,`M ${x} 60 V 710`,'#1d2236',14);g.fillStyle='#20243a';g.fillRect(-160,930,W+320,230)}
function bossTable(g){R4(g,240,800,1440,46,'#5a3524',9,16);R4(g,300,844,1320,320,'#41261b',9);R4(g,790,742,340,62,'#e9c46a',8,8);g.fillStyle=OUT;g.font='800 40px Mukta';g.textAlign='center';g.textBaseline='middle';g.fillText('AARAV · मालिक',960,775)}
function bgPark(g){skyG(g,'#5a5fb8','#f08fa0','#ffd28a');ell(g,1420,420,120,120,'#fff0c0');glow(g,1420,420,520,'#ffc070',.6);const r=rng(73);
 g.fillStyle='#8a6aa0';g.beginPath();g.moveTo(-160,700);for(let x=-160;x<2100;x+=130)g.quadraticCurveTo(x+65,520+r()*90,x+130,640+r()*60);g.lineTo(2100,900);g.lineTo(-160,900);g.fill();
 g.fillStyle=lin(g,0,700,0,1160,'#7fae6c','#3d6b4a');g.fillRect(-160,740,W+320,420);sh(g,'M 880 750 H 1040 C 1100 900 1400 1000 1600 1160 H 320 C 520 1000 820 900 880 750 Z','#e3bd92',6);
 for(const[x,s]of[[130,1.15],[420,.7],[1700,1.2],[1500,.62]]){g.save();g.translate(x,830);g.scale(s,s);sh(g,'M -26 0 C -14 -150 -20 -250 -10 -300 H 14 C 22 -220 10 -130 30 0 Z','#6b4434',6);for(const[a,b,c]of[[-90,-330,100],[70,-350,115],[0,-440,125],[-40,-300,90],[90,-290,80]])ell(g,a,b,c,c*.86,'#e98bab',6);for(let i=0;i<40;i++)ell(g,(r()-.5)*360,-350+(r()-.5)*260,9,9,'#ffc1d6');g.restore()}}
function bench(g){for(const y of[770,815])R4(g,680,y,580,32,'#a86b45',7,12);R4(g,660,870,620,40,'#b87850',7,12);for(const x of[710,1220]){ln(g,`M ${x} 740 V 990`,OUT,26);ln(g,`M ${x} 740 V 990`,'#4a4458',14)}}
function bgVoid(g){g.fillStyle='#0b0820';g.fillRect(-160,-90,W+320,H+180);glow(g,960,540,1100,'#4a2a70',.85);glow(g,400,300,500,'#1d4a80',.5);glow(g,1600,800,520,'#80245c',.45);stars(g,81,240,1150)}
function bgSky(g){skyG(g,'#0a1033','#2c3f86','#7b6bb5');stars(g,2,220,1150);glow(g,1500,230,420,'#94a8ff',.75);ell(g,1500,230,150,150,'#eef1ff');ell(g,1450,200,32,32,'#d3d9f3');ell(g,1550,280,22,22,'#d3d9f3')}
function bgNight(g){g.fillStyle=lin(g,0,-90,0,900,'#10122c','#1d1c40');g.fillRect(-160,-90,W+320,H+180);g.fillStyle=lin(g,0,140,0,520,'#122061','#3a58a8');g.fillRect(180,140,360,380);ell(g,430,230,46,46,'#eef1ff');glow(g,430,230,240,'#8fa8ff',.6);g.lineWidth=20;g.strokeStyle='#2c2450';g.strokeRect(180,140,360,380);ln(g,'M 360 140 V 520','#2c2450',14);
 g.save();g.globalAlpha=.16;sh(g,'M 190 520 H 540 L 940 1100 H 320 Z','#9fc0ff',0);g.restore();g.fillStyle='#171230';g.fillRect(-160,890,W+320,270);ln(g,'M -160 890 H 2080','#06040f',8);
 /* almirah */
 R4(g,1330,190,450,720,'#4a2f3a',10,12);ln(g,'M 1555 200 V 900',OUT,8);for(const x of[1520,1590])ln(g,`M ${x} 500 v 90`,'#c9a24a',13);ln(g,'M 1360 240 H 1525 V 860 H 1360 Z M 1585 240 H 1750 V 860 H 1585 Z','#2e1c26',7)}
const SETS={room:{bg:bgRoom},kitchen:{bg:bgKitchen,live:t=>steamFlame(t)},floor:{bg:bgFloor},entry:{bg:bgEntry},wall:{bg:bgWall,soft:3},living:{bg:bgLiving},
 small:{bg:bgSmall},office:{bg:bgOffice},street:{bg:bgStreet},shop:{bg:g=>facade(g,false)},shut:{bg:g=>facade(g,true)},shopin:{bg:bgShopIn},lux:{bg:bgLux},broken:{bg:bgBroken},ruins:{bg:bgRuins},
 stage:{bg:bgStage,live:t=>stageLive(t)},board:{bg:bgBoard},park:{bg:bgPark},void:{bg:bgVoid},sky:{bg:bgSky},night:{bg:bgNight}};
/* ===== v2 places: bus stop, office gate, the lane home ===== */
function tree(g,x,y,s,c){g.save();g.translate(x,y);g.scale(s,s);sh(g,'M -20 0 L -12 -190 H 14 L 24 0 Z','#6b4a34',6);for(const[a,b,r]of[[-70,-240,80],[60,-250,90],[0,-320,100]])ell(g,a,b,r,r*.85,c,6);g.restore()}
function bgBusStop(g){skyG(g,'#6fb8ee','#cfeaff','#ffe4bd');ell(g,230,190,70,70,'#fff6d0');glow(g,230,190,330,'#fff0b0',.7);city(g,-160,2080,640,91,'#8ea9cc',false,100,260);
 for(const x of[90,1150,1900])tree(g,x,880,1,'#69a55c');
 /* bus */
 R4(g,1270,430,760,430,'#d8483c',8,40);R4(g,1270,690,760,44,'#f3e6c4',0);for(let i=0;i<4;i++)R4(g,1305+i*170,480,140,170,'#bfe4f7',7,14);for(const x of[1420,1840]){ell(g,x,862,72,72,'#232030',8);ell(g,x,862,30,30,'#b9bdc9',5)}
 g.fillStyle=OUT;g.font='800 44px Mukta';g.textAlign='center';g.textBaseline='middle';g.fillText('21 · स्टेशन',1540,455);
 /* shelter */
 for(const x of[250,1050])R4(g,x,330,26,590,'#4a5468',7);R4(g,276,400,774,330,'rgba(190,225,245,.35)',5);R4(g,330,440,230,240,'#f4c95d',5,8);ell(g,445,540,56,56,'#e2815a',5);R4(g,200,292,930,60,'#2f7d8c',8,18);
 R4(g,330,760,640,30,'#a86b45',7,10);for(const x of[380,920])R4(g,x,790,24,120,'#4a4458',5);
 R4(g,1140,390,18,520,'#4a5468',6);R4(g,1070,300,170,100,'#2f5fa8',7,16);g.fillStyle='#fff';g.font='800 40px Mukta';g.fillText('BUS',1155,332);g.fillText('STOP',1155,374);
 g.fillStyle='#b9b0a6';g.fillRect(-160,900,W+320,60);ln(g,'M -160 900 H 2080',OUT,7);g.fillStyle='#565a68';g.fillRect(-160,960,W+320,200);for(let x=-100;x<2100;x+=260)R4(g,x,1050,140,18,'#e8e2d0',0)}
function bgGate(g){skyG(g,'#79c0ef','#d7eeff','#fff0d2');city(g,-160,2080,640,95,'#9bb3d1',false,100,240);
 R4(g,420,130,1080,740,'#dfe6ef',8,8);for(let r=0;r<5;r++)for(let c=0;c<7;c++)R4(g,450+c*148,215+r*108,128,88,(r*3+c)%4?'#8fc4ee':'#bfe0fb',5,4);
 R4(g,720,140,480,62,'#2b3a5e',6,10);g.fillStyle='#ffd23f';g.font='800 48px Mukta';g.textAlign='center';g.textBaseline='middle';g.fillText('SUNRISE  OFFICE',960,172);R4(g,850,700,220,180,'#2b3a5e',7);ln(g,'M 960 705 V 878','#8fc4ee',7);
 for(const x of[110,1690]){R4(g,x,470,120,440,'#b98a6a',8,6);R4(g,x-14,440,148,40,'#8a634a',7,6);ell(g,x+60,420,30,30,'#ffe9b0',6)}
 for(const[a,b]of[[230,400],[1520,1690]]){for(let x=a+14;x<b;x+=34)ln(g,`M ${x} 560 V 900`,'#2e3244',10);ln(g,`M ${a} 600 H ${b} M ${a} 870 H ${b}`,'#2e3244',14)}
 tree(g,-40,890,1.1,'#5e9e55');tree(g,1900,890,1.1,'#5e9e55');
 g.fillStyle=lin(g,0,890,0,1160,'#b7b2ac','#7d7a80');g.fillRect(-160,890,W+320,270);ln(g,'M -160 890 H 2080',OUT,7);for(let x=-200;x<2200;x+=170)ln(g,`M ${x} 895 L ${x-140} 1160`,'rgba(40,30,40,.25)',4)}
function bgLane(g){skyG(g,'#2a2458','#a85a7c','#ffb06a');ell(g,1500,470,80,80,'#ffd9a0');glow(g,1500,470,400,'#ff9a50',.55);city(g,-160,2080,620,97,'#4a3560',true,80,200);
 [[-140,360,430,'#8a5a6a'],[310,450,360,'#56708a'],[1260,420,380,'#7a6a98'],[1660,330,420,'#96704c']].forEach(([x,y,w,c],i)=>{R4(g,x,y,w,910-y,c,8);R4(g,x-14,y-30,w+28,40,'#4a3346',7,6);
  for(let k=0;k<2;k++){R4(g,x+50+k*(w-190),y+70,100,110,k===i%2?'#ffd48a':'#3a3050',6);ln(g,`M ${x+100+k*(w-190)} ${y+70} v 110`,OUT,4)}R4(g,x+40,y+220,w-80,16,'#4a3346',5);R4(g,x+w/2-60,710,120,200,'#4a2c34',7,6);ell(g,x+w/2+30,815,7,7,'#ffd23f',3)});
 R4(g,420,330,130,100,'#2f2a44',7,18);for(const[y,d]of[[250,60],[300,90],[210,40]])ln(g,`M -160 ${y} Q 960 ${y+d*2} 2080 ${y-30}`,'#1b1428',4);
 g.fillStyle=lin(g,0,900,0,1160,'#6a5262','#2c1f30');g.fillRect(-160,900,W+320,260);ln(g,'M -160 900 H 2080',OUT,8);const r=rng(98);for(let i=0;i<70;i++){g.fillStyle='rgba(255,200,170,.14)';g.beginPath();g.ellipse(r()*2000,930+r()*200,16+r()*50,5+r()*12,0,0,TAU);g.fill()}
 ln(g,'M 1120 930 V 260 H 1180','#161222',18);ell(g,1190,268,30,26,'#ffe9b0',6);glow(g,1190,290,280,'#ffc870',.55)}
Object.assign(SETS,{busstop:{bg:bgBusStop},gate:{bg:bgGate},lane:{bg:bgLane}});
