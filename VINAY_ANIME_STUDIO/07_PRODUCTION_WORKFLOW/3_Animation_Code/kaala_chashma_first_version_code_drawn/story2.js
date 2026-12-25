/* scene 3: a terrifying vision, scene 4: the secret */
const wallAt=c=>{flat();ctx.fillStyle='#0b0820';ctx.fillRect(0,0,W,H);setCam(c);ctx.drawImage(bg('tasveer',SETS.tasveer.bg),-(BW-W)/2,-(BH-H)/2);const g=(flat(),ctx.createRadialGradient(960,540,300,960,540,1150));g.addColorStop(0,'rgba(255,170,80,.12)');g.addColorStop(1,'rgba(4,2,10,.75)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H)};
function build2(){
line(37,[1.2,carFront(push(adj(WIDE,{z:1.02,dy:20}),1.12),{face:'smirk',gl:1}),'black'],
 [1,(t,u,lt)=>{V('signal',pan(adj(WIDE,{z:1.15,dy:60}),200),u,t);const x=lerp(-300,820,1-Math.pow(1-u,2.4));car(ctx,x,1010,1.3,x*.02,{who:'aarav',face:'smile',gl:1,lights:1})},'whip']);
line(38,[1,(t,u,lt)=>{V('signal',push({x:1290,y:330,z:1.7,r:0},1.3),u,t,{sharp:true});glow(ctx,1318,180,240+30*Math.sin(t*8),'#ff4a3c',.6)},'whip'],
 [1.2,fromSeat('signal',push(adj(WIDE,{z:1.05}),1.08),(t,u)=>pair(t,lerp(1500,1180,u),930,t*6)),'zoom'],
 [1.4,(t,u,lt)=>{const c=V('signal',pan(adj(WIDE,{z:1.22,dy:70}),-160),u,t);pair(t,lerp(1240,960,u),960,t*6,{gf:'joy'})},'whip'],
 [1,(t,u,lt)=>{V('signal',push(adj(WIDE,{z:1.1,dy:60}),1.12),u,t);lit(g=>child(g,'gud',960,1060,1.25,t,{walk:t*6,r:[150,0],face:'joy',tilt:Math.sin(t*5)*.06}),LIGHT.sunset)},'zoom']);
line(39,[1,carFront(push({x:1120,y:470,z:1.7,r:0},1.2),{face:'neutral',gl:1,lx:-7,turn:-.3}),'whip'],
 [.9,lensOn('signal',up(960,470,1.5),{face:'neutral',on:.35,light:'sunset'}),'zoom']);
line(40,[1.3,S('signal',push(adj(CU(up(960,470,1.5)),{z:.95}),1.2),[AR(up(960,470,1.5),{face:'shock',gl:2,full:false})],'teal',{shake:.9}),'glitch'],
 [1.1,(t,u,lt)=>{V('kaal',push(WIDE,1.3),u,t,{shake:.5});for(let i=0;i<7;i++){const p=(lt*.7+i/7)%1;ctx.globalAlpha=Math.sin(Math.PI*p);ell(ctx,960,540,p*1300,p*780,null,16*p+3,'#8ff6ff')}ctx.globalAlpha=1;speedLines(t,960,540,300,'rgba(160,250,255,.35)',100)},'flash']);
/* the girl grows up */
line(41,[1.4,VIS((t,u,lt)=>{V('hosp',push(adj(WIDE,{z:1.08}),1.1),u,t);const k=ease(clamp((lt-.5)/.8)),a=at(960,.56,1030);if(k<1){ctx.save();ctx.globalAlpha=1-k;child(ctx,'gud',960,1030,lerp(.85,1.1,k),t,{face:'joy',r:[190,20]});ctx.restore()}if(k>0)lit(g=>A(g,'doc',a,{face:'joy',pose:'wave',wave:true},t),{alpha:k,...LIGHT.day});for(let i=0;i<26;i++)sparkle(ctx,960+Math.cos(i*2.4+t)*(120+i*14),620+Math.sin(i*2.4+t)*(90+i*14),8+i%5*5,Math.sin(Math.PI*k),'#d8ffff')},'20 साल बाद'),'glitch'],
 [1.3,VIS((t,u,lt)=>{V('hosp',pan(adj(WIDE,{z:1.2,dy:40}),-160),u,t);AC(t,[['doc',at(760,.54,1010),{face:'smile',pose:'explain',turn:.4}],['man',at(1180,.54,1010),{face:'joy',turn:-.4,pose:'both'}]],'day')},'20 साल बाद',{tint:.3}),'whip'],
 [1,VIS(S('hosp',push(CU(at(960,.56,1030)),1.14),[['doc',at(960,.56,1030),{face:'joy',tilt:.06}]],'day',{post:t=>{for(let i=0;i<14;i++)sparkle(ctx,960+Math.cos(i*1.8)*260,330+Math.sin(i*1.8)*170,5+i%4*4,Math.abs(Math.sin(t*4+i)),'#fff')}}),'20 साल बाद',{tint:.25}),'zoom']);
line(42,[1,VIS((t,u,lt)=>{const a=lt<.8;if(a){V('hosp',push(CU(at(960,.56,1030)),1.1),u,t);AC(t,[['doc',at(960,.56,1030),{face:'joy'}]],'day')}else{V('corr',push(WIDE,1.2),u,t,{shake:1.5});darkness(.45,'6,10,40')}trans('glitch',clamp(Math.abs(lt-.8)*1.6),t)},'?? साल बाद',{red:1}),'glitch']);
const DO=at(960,.54,1030);
line(43,[1,VIS((t,u,lt)=>{V('corr',push(adj(WIDE,{z:1.02}),1.18),u,t);darkness(.38,'6,10,40');shadow(DO);AC(t,[['doc',DO,{face:'sad',pose:'clasp',nod:14}]],'cold');if((t*9|0)%7===0)darkness(.3)},'28 साल बाद',{red:1,col:'#3a62b4'}),'black'],
 [1.6,VIS((t,u,lt)=>{V('corr',push(CU(DO),1.2),u,t);darkness(.3,'6,10,40');AC(t,[['doc',DO,{face:'cry',nod:8,tilt:.07}]],'cold')},'28 साल बाद',{red:1,col:'#3a62b4'}),'zoom'],
 [1.1,VIS((t,u,lt)=>{V('corr',pull(adj(WIDE,{z:1.05}),1.6),u,t);darkness(.45,'6,10,40');const a=at(960,.24,770);AC(t,[['doc',a,{face:'cry',nod:14,pose:'both'}]],'cold');rain(t*.5,.35)},'28 साल बाद',{red:1,col:'#3a62b4'}),'flash']);
line(44,[1,carFront(push({x:1120,y:470,z:1.6,r:.04},1.12),{face:'scared',turn:.8,lx:8,gl:1,shk:true,shake:1.2}),'whip']);
line(45,[1.1,carFront([{x:1000,y:470,z:1.25,r:0},{x:1100,y:470,z:1.5,r:0}],{face:'sad',gl:0,dark:.35,light:'night'}),'black'],
 [1.2,(t,u,lt)=>{V('kaal',push(WIDE,1.06),u,t);const c=futures();card(c[5],560,470,.72*ease(clamp(lt/.3)),-.05,'#ffe27a');card(c[2],1360,470,.72*ease(clamp((lt-.5)/.3)),.05,'#6a8aff');say(560,800,'खुशी',120,'#ffe27a');if(lt>.5)say(1360,800,'दुख',120,'#8fb0ff')},'whip']);
line(46,[1,(t,u,lt,d)=>{V('hall',push(adj(WIDE,{z:1.5,dx:-250,dy:140}),1.12),u,t);darkness(.35,'8,8,40');setCam(adj(WIDE,{z:1.02+.05*u}));R4(ctx,-40,820,2000,70,'#6b4028',9);R4(ctx,-40,890,2000,260,'#4a2a1c',9);const k=ease(clamp(lt/(d*.45))),y=lerp(420,770,k);glow(ctx,960,y,420,'#6d5bff',.3);chashma(ctx,960,y,1.05,{fold:lt>d*.35,on:.18+.12*Math.sin(t*5),t});if(lt<d*.62)lit(g=>fist(g,1180+Math.max(0,lt-d*.45)*700,y+250,.6),LIGHT.night);else darkness(.35*clamp((lt-d*.62)/.4))},'black']);
/* the businessman */
const BP=at(960,.55,1010);
line(47,[1,walk('plaza',pan(adj(WIDE,{z:1.18,dy:40}),200),'aarav',420,900,{rate:6,light:'day',s:.52}),'flash'],
 [1.3,(t,u,lt)=>{V('plaza',push({x:960,y:800,z:1.9,r:0},1.15),u,t);const y=at(0,.75,1090).y;lit(g=>sideP(g,'boss',lerp(700,1150,u),y-60,.75,lt*5.5,{run:.05}),LIGHT.day)},'whip'],
 [1.2,S('plaza',[adj(MED(BP),{z:1.1,dy:260}),adj(MED(BP),{z:.85})],[['boss',BP,{face:'cold',pose:'relax'}]],'day'),'zoom']);
line(48,[1,(t,u,lt)=>{V('plaza',push(adj(WIDE,{z:1.02}),1.1),u,t);const s=[620,1300];alt('man',{top:'#1c1c26',topS:'#101018'},()=>AC(t,[['man',at(s[0],.52,995),{face:'cold',pose:'clasp',gl:1}],['man',at(s[1],.52,995),{face:'cold',pose:'clasp',gl:1}]],'day'));shadow(BP);AC(t,[['boss',at(960,.56,1010),{face:'smirk',pose:'relax'}]],'day');nameCard('राठौर','शहर का बड़ा बिजनेसमैन',(lt-.25)/.35)},'whip']);
const AP=at(700,.52,995),US=up(960,470,1.5);
line(49,[1,(t,u,lt)=>{V('plaza',push(adj(WIDE,{z:1.25,dy:30}),1.08),u,t);AC(t,[['boss',at(1180,.52,995),{face:'cold',turn:-.2}]],'day');lit(g=>backView(g,'aarav',560,760,1.2,t,{gl:1}),LIGHT.day)},'whip'],
 [1,lensOn('plaza',US,{face:'neutral',on:.5,light:'day'}),'zoom'],
 [1.3,VIS((t,u,lt)=>{V('plaza',push(adj(WIDE,{z:1.1}),1.15),u,t,{shake:.7});darkness(.55,'30,4,20');AC(t,[['boss',BP,{face:'cold'}]],'dark');if((t*8|0)%5===0)darkness(.4,'120,0,20')},'आने वाला कल',{red:1,col:'#7a1a3a'}),'glitch']);
line(50,[1,VIS((t,u,lt)=>{V('plaza',push(adj(WIDE,{z:1.08}),1.12),u,t,{shake:.6});darkness(.6,'20,4,24');saaya(t,960,lerp(640,330,ease(clamp(lt/1.2))),.88,ease(clamp(lt/.7)));AC(t,[['boss',BP,{face:'cold'}]],'dark')},'आने वाला कल',{red:1,col:'#7a1a3a',tint:.3}),'whip'],
 [.8,VIS((t,u,lt)=>{V('plaza',push(adj(CU(BP),{z:.72,dy:-60}),1.2),u,t,{shake:.8});darkness(.65,'20,4,24');saaya(t,960,BP.y-70,1.15);AC(t,[['boss',BP,{face:'smirk',head:{shade:true}}]],'dark')},'आने वाला कल',{red:1,col:'#7a1a3a',tint:.3}),'zoom']);
line(51,[1.1,VIS((t,u,lt)=>{V('plaza',push(adj(MED(BP),{z:.75}),1.15),u,t,{shake:1});darkness(.65,'20,4,24');const k=ease(clamp((lt-.35)/.8));saaya(t,960,BP.y-120+k*60,1.05);AC(t,[['boss',{x:BP.x,y:BP.y+k*130,s:BP.s},{face:'scared',pose:'both',lean:k*.3,shake:true}]],'dark')},'आने वाला कल',{red:1,col:'#7a1a3a',tint:.3}),'glitch'],
 [1.1,VIS((t,u,lt)=>{V('tasveer',push({x:960,y:900,z:1.6,r:0},1.1),u,t);darkness(.45);setCam(adj(WIDE,{z:1+.08*u}));R4(ctx,660,130,600,700,'#6b4426',12);R4(ctx,710,180,500,600,'#c9b48a',6);lit(g=>{g.save();g.beginPath();g.rect(713,183,494,594);g.clip();A(g,'boss',up(960,430,1.05),{full:false,arms:false,face:'neutral'},1);g.restore()},{});desat(.8);setCam(adj(WIDE,{z:1+.08*u}));for(let i=0;i<=26;i++){const a=i/26,x=680+a*560,y=170+Math.sin(a*Math.PI)*560;ell(ctx,x,y,30,28,i%2?'#ff9a2a':'#ffcf3a',5)}for(const x of[560,1360]){R4(ctx,x-34,850,68,40,'#c98a3a',6,10);const f=1-clamp((lt-.7)/.3);if(f>0){sh(ctx,`M ${x-14} 850 Q ${x+Math.sin(t*12)*6} ${850-80*f} ${x+14} 850 Z`,'#ffcf5a',0);glow(ctx,x,820,130*f,'#ffb04a',.8)}else smoke(t,x,840,40,240,.3,'#8a8a98')}},'आने वाला कल',{red:1,col:'#7a1a3a',tint:.12}),'flash']);
line(52,[1,S('plaza',push(CU(US),1.16),[AR(US,{face:'scared',gl:1,full:false,shake:true,head:{sweat:1}})],'cold',{shake:1}),'flash']);
line(53,[.95,(t,u,lt)=>{V('plaza',push(adj(WIDE,{z:1.25,dx:120,dy:-60}),1.1),u,t);desat(.55);AC(t,[['boss',at(1080,.56,1010),{face:'cold',turn:.8}]],'day')},'whip'],
 [1.1,S('plaza',push(CU(BP),1.12),(t,u,lt)=>[['boss',BP,{face:'cold',turn:lerp(.9,0,ease((lt-.3)/.8)),lx:lerp(9,0,ease((lt-.3)/.8))}]],'cold'),'zoom'],
 [1,S('plaza',push(CU(AP),1.14),[AR(AP,{face:'shock',gl:1,turn:.3})],'cold',{shake:.4}),'whip'],
 [1.6,S('plaza',push(adj(ECU(BP),{z:.8}),1.22),(t,u,lt)=>[['boss',BP,{face:lt>.6?'smirk':'cold'}]],'dark'),'zoom']);
line(54,[1.2,S('plaza',push(adj(CU(BP),{r:-.05}),1.16),()=>[['boss',BP,{face:'smirk',talk:TK()}]],'dark'),'flash'],
 [1,(t,u,lt)=>{V('plaza',push(adj(ECU(BP),{z:.95}),1.14),u,t);AC(t,[['boss',BP,{face:'smirk',talk:TK()}]],'dark');for(const s of[-1,1])glow(ctx,BP.x+s*43*BP.s,BP.y+14*BP.s,44*BP.s,'#ffb03a',.5+.3*Math.sin(t*9))},'zoom']);
line(55,[1,(t,u,lt)=>{V('plaza',push(adj(WIDE,{z:1.2,dy:60}),1.1),u,t,{shake:2});const a=at(960,.5,995);const k=clamp((lt-.35)/.7);ctx.save();for(let i=0;i<9;i++){const x=480+i*110,g_=clamp((lt-.1-Math.abs(i-4)*.05)/.5);sh(ctx,`M ${x} ${930+g_*g_*300} l 104 ${i%2?10:-8} l ${i%2?-10:8} 90 l -98 -6 Z`,'#8a8f94',7)}ctx.restore();ell(ctx,960,1000,560*k,70*k,'#04050a',8);AC(t,[AR({x:a.x,y:a.y+k*k*500,s:a.s},{face:'shock',gl:1,pose:'cheer',tilt:Math.sin(t*20)*.08})],'day')},'glitch'],
 [1.2,(t,u,lt)=>{V('kaal',[adj(WIDE,{z:1.9}),adj(WIDE,{z:1})],u,t);speedLines(t,960,540,430,'rgba(180,240,250,.3)',120);const k=lerp(.75,.25,u);ctx.save();ctx.translate(960,540);ctx.rotate(lt*2.2);lit(g=>{g.save();A(g,'aarav',{x:0,y:-620*k,s:k},{face:'scared',gl:1,pose:'cheer',walk:lt*9},t);g.restore()},LIGHT.teal);ctx.restore();const r=rng(9);for(let i=0;i<16;i++){const q=(lt*.8+r())%1;ctx.save();ctx.translate(r()*1920,1150-q*1300);ctx.rotate(t*2+i);sh(ctx,'M -40 -26 L 30 -34 L 48 22 L -24 34 Z','#59606a',5);ctx.restore()}},'flash']);
line(56,[1,(t,u,lt)=>{CH.boss.pocket=true;V('plaza',push({x:BP.x+92*BP.s,y:BP.y+300*BP.s,z:4.2,r:.05},1.25),u,t);AC(t,[['boss',BP,{face:'smirk'}]],'dark');CH.boss.pocket=false;glow(ctx,BP.x+118*BP.s,BP.y+298*BP.s,90*BP.s,'#5ff2f5',.35+.25*Math.sin(t*7));flat();qmark(1500,330,.9*ease((lt-.6)*5),t,'#8ff6ff')},'zoom']);
/* ================= scene 4 ================= */
line(57,[1,(t,u,lt)=>{V('bazaar',pan(adj(WIDE,{z:1.16,dy:60}),220),u,t);desat(.35);darkness(.35,'10,16,50');const y=at(0,.5,985).y;lit(g=>{sideP(g,'boss',lerp(1040,1500,u),y,.5,lt*6,{run:.05});sideP(g,'aarav',lerp(260,720,u),y+10,.52,lt*6.6,{run:.05,gl:1})},LIGHT.night)},'black'],
 [.8,(t,u,lt)=>{V('haveli',push(adj(WIDE,{z:1.2,dx:-160,dy:30}),1.08),u,t);const a=at(700,.56,1040),pk=ease(clamp(lt/.4));AC(t,[AR({x:lerp(420,640,pk),y:a.y,s:a.s},{face:'serious',gl:1,turn:.6,lean:.08})],'night');sh(ctx,'M 250 -100 H 560 C 540 400 580 800 550 1200 H 250 Z','#0a0812',9)},'whip'],
 [1.4,(t,u,lt)=>{V('haveli',push(adj(WIDE,{z:1.03}),1.25),u,t);fog(t,860,.3);if(Math.sin(t*3)>.96)darkness(.35,'200,220,255');lit(g=>backView(g,'aarav',lerp(700,820,u),lerp(840,860,u),lerp(.9,.7,u),t),LIGHT.night)},'zoom']);
line(58,[1.1,(t,u,lt)=>{V('tasveer',pan(adj(WIDE,{z:1.25,dy:-90}),420),u,t);darkness(.2);lit(g=>backView(g,'aarav',760+u*180,760,1.15,t,{gl:1}),LIGHT.lamp)},'black'],
 [1,(t,u,lt)=>{V('tasveer',[{x:475,y:200,z:2.5,r:-.03},{x:1125,y:200,z:2.5,r:.03}],u,t,{sharp:true});darkness(.15)},'whip']);
line(59,[1,(t,u,lt)=>{const p=PIC(1);wallAt({x:p.x,y:p.y+20,z:lerp(3,3.7,u),r:0})},'zoom'],
 [1,(t,u,lt)=>{const i=[4,7,10][Math.min(2,lt/.45|0)],p=PIC(i);wallAt({x:p.x,y:p.y+62,z:5.4+u*.4,r:(i%3-1)*.04})},'zoom']);
line(60,[.9,S('tasveer',push(CU(up(960,440,1.3)),1.15),[AR(up(960,440,1.3),{face:'think',gl:1,full:false,ly:-5,turn:Math.sin(1)*.3})],'lamp'),'whip'],
 [1.1,(t,u,lt)=>{V('tasveer',push(adj(WIDE,{z:1.1,dy:-130}),1.08),u,t,{sharp:true});darkness(.35,'40,0,8');const c=V('tasveer',adj(WIDE,{z:1.12,dy:-120}),0,t,{sharp:true});darkness(.3,'40,0,8');setCam(c);for(let i=0;i<12;i++){const p=PIC(i),k=clamp((lt-i*.07)/.15);if(k>0){glow(ctx,p.x,p.y+82,150,'#ff2a2a',.75*k);ctx.lineWidth=7;ctx.strokeStyle='#ff4a4a';ctx.strokeRect(p.x-80,p.y+62,160,40)}}stamp('मौत की तारीख',(lt-.9)/.2,'#ff6a5a',760,170)},'glitch'],
 [.9,S('tasveer',push(adj(ECU(up(960,440,1.3)),{z:.9}),1.14),[AR(up(960,440,1.3),{face:'shock',full:false,gl:1})],'dark',{shake:.8}),'flash']);
const TA=at(700,.54,1010),TB=at(1330,.56,1010);
line(61,[1,(t,u,lt)=>{V('tasveer',push(adj(WIDE,{z:1.3,dx:-160}),1.1),u,t);darkness(.4);const k=ease(clamp((lt-.2)/.8));ctx.save();ctx.globalAlpha=.55*k;ctx.translate(1300,250);sh(ctx,'M -90 -60 C -90 -150 90 -150 90 -60 C 90 20 60 60 50 80 C 160 100 230 150 250 260 L 270 900 H -270 L -250 260 C -230 150 -160 100 -50 80 C -60 60 -90 20 -90 -60 Z','#030207',0);ctx.restore();AC(t,[AR(TA,{face:'scared',gl:1,lx:9})],'dark')},'black'],
 [1.5,S('tasveer',push(adj(CU(TB),{z:.85}),1.2),()=>[['boss',TB,{face:'smirk',talk:TK(),turn:-.3,head:{shade:true}}]],'dark',{post:t=>darkness(.12)}),'zoom']);
line(62,[.9,S('tasveer',push(MED(TA),1.12),(t,u,lt)=>[AR(TA,{face:'shock',gl:1,turn:lerp(-.9,.6,ease(lt/.45)),lx:7,pose:'chest'})],'lamp',{post:t=>speedLines(t,960,520,720,'rgba(255,220,170,.15)',50)}),'whip'],
 [1.4,(t,u,lt)=>{V('tasveer',push(adj(WIDE,{z:1.12}),1.1),u,t);shadow(TA);shadow(TB);AC(t,[AR(TA,{face:'scared',gl:1,turn:.6}),['boss',TB,{face:'cold',turn:-.5,pose:'crossed'}]],'lamp')},'whip']);
line(63,[1,(t,u,lt)=>{V('tasveer',push(adj(MED(TB),{z:.9}),1.12),u,t);AC(t,[['boss',TB,{face:'serious',pose:'offer',turn:-.2,hold:g=>chashma(g,0,250+Math.sin(t*2)*14,.62,{on:.5+.3*Math.sin(t*4),t})}]],'lamp');glow(ctx,TB.x,TB.y+250*TB.s,220,'#5ff2f5',.35)},'zoom']);
line(64,[1.1,(t,u,lt)=>{V('kaal',push(WIDE,1.1),u,t);chashma(ctx,960,540,3.3,{noArms:true,t,view:(g,q)=>{g.save();g.scale(.36,.36);g.drawImage(futures()[q<0?1:3],-480,-270);g.restore();glow(g,0,0,110,'#39e6f2',.25)}})},'whip'],
 [1.3,(t,u,lt)=>{V('kaal',push(WIDE,1.05),u,t);setCam(WIDE);const y=540;ln(ctx,`M 200 ${y} H 1720`,'#2a6a72',30);for(let i=0;i<5;i++){const x=300+i*330,lock=i===2||i===4;ell(ctx,x,y,74,74,lock?'#7a1a2a':'#1a8a92',9);if(lock){R4(ctx,x-30,y-8,60,46,'#ffcf5a',6,8);ln(ctx,`M ${x-18} ${y-8} V ${y-30} Q ${x} ${y-54} ${x+18} ${y-30} V ${y-8}`,'#ffcf5a',9);if(lt>.7&&i===2)ctx.save(),glow(ctx,x,y,200,'#ff3a3a',.5+.3*Math.sin(t*9)),ctx.restore()}else{ln(ctx,`M ${x-26} ${y} l 20 22 l 36 -42`,'#fff',12)}}const hx=lerp(1500,980,ease(clamp(lt/.7)))+(lt>.7?Math.sin(t*50)*9:0);lit(g=>bigHandAt(g,hx,1010,.5),LIGHT.teal);if(lt>.8)stamp('बदल नहीं सकते!',(lt-.8)/.2,'#ff7a6a',240,140)},'zoom'],
 [.9,S('tasveer',push(CU(TB),1.14),[['boss',TB,{face:'grave',turn:-.2}]],'lamp'),'whip']);
/* running from it, you arrive at it */
const loop=(t,k,z)=>{const R=(a)=>[960+Math.cos(a)*620,560+Math.sin(a)*300];setCam(adj(WIDE,{z,dy:-Math.max(0,z-1.1)*330}));ctx.lineCap='round';for(const[w,c]of[[130,'#0b0a10'],[112,'#2a3b47']]){ctx.beginPath();ctx.ellipse(960,560,620,300,0,0,TAU);ctx.lineWidth=w;ctx.strokeStyle=c;ctx.stroke()}ctx.setLineDash([46,40]);ctx.beginPath();ctx.ellipse(960,560,620,300,0,0,TAU);ctx.lineWidth=7;ctx.strokeStyle='#d8d2a4';ctx.stroke();ctx.setLineDash([]);
 const e=R(-Math.PI/2+.0);glow(ctx,e[0],e[1],260,'#ff5a2a',.7);ctx.save();flames(t,e[0]-110,e[0]+110,e[1]+40,190,4,6);ctx.restore();const a=-Math.PI/2+.35+k*(TAU-.62),p=R(a),dir=Math.sin(a)>0?-1:1,s=.19+.05*Math.sin(a);lit(g=>sideP(g,'aarav',p[0],p[1]-1330*s,s,t*13,{run:1,worry:true,open:true,dir}),LIGHT.cold);for(let i=1;i<9;i++){const q=R(a-i*.09);ctx.globalAlpha=.5-i*.05;ell(ctx,q[0],q[1]+6,12-i,6,'#8ff6ff');ctx.globalAlpha=1}return p};
line(65,[1.1,(t,u,lt)=>{V('kaal',WIDE,u,t);loop(t,lerp(0,.42,u),lerp(1.15,1,u));say(960,120,'होनी से भागो…',110,'#8ff6ff')},'glitch'],
 [1.2,(t,u,lt)=>{V('kaal',WIDE,u,t);loop(t,lerp(.42,.88,u),lerp(1,1.08,u))}],
 [1,(t,u,lt)=>{V('kaal',WIDE,u,t,{shake:.8});loop(t,lerp(.88,1,u),lerp(1.08,1.6,ease(u)));if(lt>.3)stamp('…उसी तक पहुंचो!',(lt-.3)/.2,'#ff8a5a',840,150)},'zoom']);
line(66,[1,S('tasveer',push(MED(TA),1.12),()=>[AR(TA,{face:'confused',turn:.4,pose:'specs',gl:1})],'lamp'),'whip'],
 [1.3,S('tasveer',push(CU(TA),1.18),()=>[AR(TA,{face:'sad',turn:.35,talk:TK(),pose:'offer',hold:g=>chashma(g,0,300,.5,{on:.3,t:T_})})],'lamp'),'zoom']);
line(67,[1,S('tasveer',push(adj(MED(TB),{z:.95,dx:-40}),1.1),()=>[['boss',TB,{face:'cold',turn:-.8,pose:'relax'}]],'dark'),'whip'],
 [1.5,S('tasveer',push(CU(TB),1.14),()=>[['boss',TB,{face:'serious',turn:lerp(-.7,0,clamp(.5+T_%1)),talk:TK()}]],'dark'),'zoom'],
 [1.4,(t,u,lt)=>{V('tasveer',push(adj(ECU(TB),{z:.85}),1.2),u,t,{shake:.2});AC(t,[['boss',TB,{face:'grave',talk:TK()}]],'dark');for(const s of[-1,1])glow(ctx,TB.x+s*43*TB.s,TB.y+14*TB.s,44*TB.s,'#5ff2f5',.4+.3*Math.sin(t*7))},'flash']);
line(68,[1,(t,u,lt)=>{V('haveli',push(adj(WIDE,{z:1.1,dy:30}),1.06),u,t);const s=lerp(.6,.32,u),a={x:lerp(1000,1240,u),y:0};const y=at(0,s,1010).y;ctx.save();ctx.globalAlpha=clamp((1-u)*2.2);lit(g=>backView(g,'boss',a.x,y,s,t),LIGHT.night);lit(g=>{for(const q of[-1,1])limb(g,[[a.x+q*70*s,y+890*s],[a.x+q*80*s,y+1100*s],[a.x+q*(80+Math.sin(lt*8)*q*20)*s,y+1320*s]],100*s,'#14131d')},{});ctx.restore();smoke(t,a.x,1010,300,420,.55*u,'#7a86a0');fog(t,860,.45)},'black']);
line(69,[1,S('haveli',push(adj(MED(OLD),{dx:120,z:.8}),1.12),[AR(OLD,{face:'sad',turn:.2,pose:'offer',ly:8,nod:8,hold:g=>chashma(g,0,320,.45,{})})],'night',{post:t=>fog(t,880,.25)}),'whip'],
 [1.1,(t,u,lt)=>{V('tasveer',push({x:960,y:780,z:1.8,r:0},1.15),u,t);darkness(.35);setCam(adj(WIDE,{z:1+.12*u}));R4(ctx,640,110,640,700,'#6b4426',13);R4(ctx,700,170,520,510,'#1a1420',6);R4(ctx,690,700,540,84,'#efe2c0',6,5);txt(ctx,'आरव : ?? - ?? - ????',960,746,58,'#7a1420');qmark(960,430,1.3,t,'#ff7a6a')},'zoom']);

/* ---- the mirror ---- */
const FL=(x,y,s,o={})=>(t,u,lt)=>{const k=typeof o.up==='function'?o.up(lt):o.up||0;lit(g=>fallen(g,x,y,s,t,{...o,up:k,head:o.head||{soot:1}}),LIGHT.fire)};
line(70,[1.1,(t,u,lt)=>{V('villa',push(adj(WIDE,{z:1.08}),1.12),u,t);darkness(.55,'6,8,40');setCam(adj(WIDE,{z:1.08+.1*u}));lit(g=>backView(g,'aarav',lerp(560,760,u),lerp(800,860,u),lerp(.85,.6,u),t+lt),LIGHT.night)},'black'],
 [1,mirrorShot('hall',push(adj(WIDE,{z:1.06}),1.14),{face:'sad'},{rl:'night'}),'whip'],
 [1,mirrorShot('hall',push({x:960,y:420,z:1.55,r:0},1.14),(t,u,lt)=>({face:'think',tilt:.03}),{rl:'cold',noBack:1,sharp:true}),'zoom']);
line(71,[1.2,mirrorShot('hall',push(adj(WIDE,{z:1.2,dy:-60}),1.12),(t,u,lt)=>({face:'serious',gl:lt>.7?1:0,pose:lt<.7?['offer','both2',ease(lt/.6)]:'both2',hold:lt<=.7?g=>chashma(g,0,lerp(280,18,ease(lt/.65)),.42,{}):null}),{noBack:1,sharp:true}),'whip'],
 [1.2,lensOn('hall',up(960,470,1.5),{face:'serious',on:9,light:'night'}),'zoom'],
 [.9,mirrorShot('hall',push({x:960,y:380,z:1.8,r:-.03},1.25),{face:'serious',gl:1},{noBack:1,sharp:true}),'flash']);
line(72,[1,mirrorShot('hall',pull(adj(WIDE,{z:1.02}),1.25),{face:'confused',gl:1},{post:t=>say(1560,360,'…',220,'#cfe2ff')}),'whip'],
 [.9,S('hall',push(MED(HM),1.12),(t,u,lt)=>[AR(HM,{face:'confused',gl:0,pose:'offer',ly:8,nod:8,hold:g=>chashma(g,0,320,.42,{t})})],'night'),'whip'],
 [1,S('hall',push(CU(HM),1.15),(t,u,lt)=>[AR(HM,{face:'serious',gl:lt>.5?1:0,pose:lt<.5?['offer','both2',ease(lt/.42)]:['both2','down',clamp((lt-.6)*4)],hold:lt<=.5?g=>chashma(g,0,lerp(240,18,ease(lt/.45)),.42,{}):null})],'night'),'zoom']);
line(73,[1.2,mirrorShot('hall',push({x:960,y:400,z:1.35,r:0},1.3),(t,u,lt)=>({face:lt>.6?'shock':'serious',gl:lt>.4?2:1}),{noBack:1,sharp:true,ripple:.35,shake:.6,inside:(t,u,lt)=>{if(lt>.6)glow(ctx,960,400,500,'#ff7a2a',.6*clamp(lt-.6))}}),'glitch'],
 [.9,(t,u,lt)=>{V('kaal',[adj(WIDE,{z:1}),adj(WIDE,{z:2.4})],u,t,{shake:.8});for(let i=0;i<7;i++){const p=(lt*.9+i/7)%1;ctx.globalAlpha=Math.sin(Math.PI*p);ell(ctx,960,540,p*1300,p*780,null,16*p+3,i%2?'#ffb04a':'#8ff6ff')}ctx.globalAlpha=1;glow(ctx,960,540,300+900*u,'#ff8a2a',.7*u);speedLines(t,960,540,300,'rgba(255,200,130,.4)',100)},'flash']);
const RV={red:1,tint:.1,col:'#b0401a'},FV=(fn)=>VIS(asFit('old',fn),'भविष्य',RV);
line(74,[1,FV((t,u,lt)=>{V('hall',push(adj(WIDE,{z:1.05}),1.1),u,t);const k=clamp((lt-.3)/.7);if(k>0){ctx.save();ctx.globalAlpha=k;V('hallb',push(adj(WIDE,{z:1.05}),1.1),u,t);flames(t,-120,2040,880,330*k,3,20);ctx.restore()}embers(t,40)}),'flash'],
 [1,FV(blaze(pan(adj(WIDE,{z:1.2,dy:40}),220),{k:.8,actors:()=>[AR(at(1080,.5,1000),{face:'scared',turn:-.4,pose:'both'})]})),'whip']);
line(75,[1,FV(blaze(push(MED(HM),1.12),{actors:t=>[AR(HM,{face:'scared',turn:Math.sin(t*4)*.5,shake:true,pose:'head',head:{soot:1,sweat:1}})],shake:.8})),'zoom'],
 [1,FV(blaze(push(adj(CU(HM),{r:.05}),1.15),{actors:()=>[AR(HM,{face:'shock',head:{soot:1,sweat:1},shake:true})],shake:1})),'flash']);
line(76,[1,FV(blaze(pull(adj(WIDE,{z:1}),1.3),{k:1.25,f:1.2,shake:.6})),'whip'],
 [.8,FV((t,u,lt)=>{V('hallb',push(adj(WIDE,{z:1.6}),1.1),u,t);flames(t,100,1900,1180,700,7,14);embers(t,90)}),'zoom'],
 [1.3,FV((t,u,lt)=>{V('hallb',push(adj(WIDE,{z:2}),1.1),u,t,{shake:.4});darkness(.25,'40,8,0');setCam(adj(WIDE,{z:1+.1*u}));clock(ctx,960,470,3.3,true,t);const f=ease(clamp(lt/.25));for(let i=0;i<7;i++){const a=i*.9+.3;ctx.globalAlpha=clamp(1-lt*.6);ctx.save();ctx.translate(960+Math.cos(a)*(120+420*f),470+Math.sin(a)*(100+300*f)+lt*lt*260);ctx.rotate(a+t*2);sh(ctx,'M -24 -20 L 30 -8 L -6 28 Z','#e8f6ff',4);ctx.restore()}ctx.globalAlpha=1;flames(t,-200,2120,1150,300,8,17);embers(t,70)}),'whip']);
line(77,[1.1,FV(blaze(push(adj(WIDE,{z:1.1,dy:60}),1.16),{after:FL(700,960,.62,{eye:0}),f:.5})),'zoom'],
 [1,FV(blaze(pan({x:1200,y:860,z:1.9,r:0},-340),{after:FL(700,960,.72,{eye:0}),f:.35,sharp:true})),'whip']);
line(78,[1,S('hall',push(adj(ECU(HM),{z:.85}),1.15),(t,u)=>[AR(HM,{face:'think',gl:2})],'fire'),'whip'],
 [1.1,FV(blaze([{x:900,y:900,z:1.7,r:0},{x:740,y:900,z:2.5,r:-.04}],{after:FL(700,960,.8,{eye:0}),nofront:1,sharp:true})),'zoom'],
 [1.3,FV(blaze([{x:700,y:905,z:2.7,r:.04},{x:690,y:900,z:3.3,r:0}],{after:FL(700,960,.8,{eye:0}),nofront:1,shake:.8,post:(t,u,lt)=>stamp('ये तो मैं हूं!',(lt-.4)/.2,'#ff7a5a',190,170)})),'flash']);
line(79,[1.1,FV(blaze(push(adj(WIDE,{z:1.35,dx:-80,dy:180}),1.15),{after:FL(700,980,.8,{eye:0,up:lt=>ease(clamp((lt-.3)/1.1))}),nofront:1,shake:.3})),'black'],
 [1.1,FV(blaze([{x:720,y:830,z:2.1,r:0},{x:715,y:800,z:2.9,r:0}],{after:FL(700,980,.8,{up:1,eye:1}),nofront:1,shake:.6})),'zoom'],
 [1,S('hall',push(CU(HM),1.18),[AR(HM,{face:'shock',gl:2,shake:true})],'fire',{shake:.8}),'whip'],
 [.8,FV(blaze(push(up(960,470,1.6)&&CU(up(960,470,1.5)),1.1),{actors:()=>[AR(up(960,470,1.5),{face:'cold',full:false,head:{soot:1}})]})),'glitch']);
const GH=up(960,470,1.5),gh=(z,o={})=>FV(blaze(push(adj(CU(GH),{z,r:o.r||0}),1.13),{shake:o.sh||.2,actors:()=>[AR(GH,{face:o.f||'cold',full:false,talk:TK(),head:{soot:1}})],post:o.post}));
line(80,[1.2,gh(.85),'flash'],
 [.9,S('hall',push(CU(HM),1.12),[AR(HM,{face:'scared',gl:2,shake:true,head:{sweat:1}})],'fire',{shake:.5}),'whip'],
 [1.2,gh(1.05,{r:.05,f:'grave'}),'zoom'],
 [1.4,gh(1.5,{sh:.9,f:'grave',post:(t,u,lt)=>{speedLines(t,960,540,700,'rgba(255,90,40,.3)',90);if(lt>.5)stamp('बहुत बड़ी गलती!',(lt-.5)/.2,'#ff6a4a',170,160)}}),'glitch']);
line(81,[.8,(t,u,lt)=>{if(lt<.18){flat();ctx.fillStyle='#fff';ctx.fillRect(0,0,W,H)}else mirrorShot('hall',pull(adj(WIDE,{z:1.1}),1.4),{face:'shock',gl:1},{shake:1.4})(t,u,lt,1)},'glitch'],
 [1.1,(t,u,lt)=>{V('hall',push(adj(WIDE,{z:1.18}),1.08),u,t,{shake:.6});const a=at(620,.54,1000);shadow(a);AC(t,[AR(a,{face:'angry',turn:.6,lean:lerp(-.06,.14,ease(lt*3)),pose:['cheer','reach',clamp(lt*4)]})],'night');const q=clamp((lt-.2)/.6);if(lt>.2)chashma(ctx,lerp(800,1640,q),540-300*Math.sin(q*Math.PI*.8)+q*300,.6,{rot:q*12})},'whip'],
 [1.3,S('hall',push(CU(HM),1.12),(t,u,lt)=>[AR(HM,{face:'scared',nod:Math.sin(lt*9)*9,squash:Math.sin(lt*9)*.012,talk:.35+.35*Math.sin(lt*9),head:{sweat:1},pose:'chest'})],'cold',{shake:.4}),'zoom']);
line(82,[1,(t,u,lt)=>{V('kaal',push(WIDE,1.12),u,t);card(mini('fire','hallb',FIREMINI),500,430,.8,-.05+Math.sin(t)*.02,'#ff8a4a');card(mini('moon','kholi',g=>{A(g,'aarav',at(1130,.5,985),{face:'sleep'},1)}),1420,430,.8,.05+Math.sin(t+2)*.02,'#8fb0ff');say(500,740,'भविष्य?',110,'#ffb27a');say(1420,740,'बुरा सपना?',110,'#a9c4ff')},'whip'],
 [1,S('hall',push(adj(WIDE,{z:1.12,dy:-10}),1.12),[AR(HM,{face:'scared',pose:'head',nod:10})],'dark',{post:t=>fog(t,880,.2)}),'zoom']);
line(83,[1,S('hall',push(MED(HM),1.1),(t,u,lt)=>[AR(HM,{face:lt>.5?'serious':'sad',nod:lerp(14,0,ease(lt*1.6)),pose:'fist'})],'night'),'whip'],
 [1.2,(t,u,lt)=>{V('kaal',push(WIDE,1.1),u,t);setCam(WIDE);const im=[['आग?',420,'#ff8a4a'],['घड़ी?',960,'#8ff6ff'],['गलती?',1500,'#ffcf5a']];im.forEach(([w,x,c],i)=>{const k=ease(clamp((lt-i*.22)/.25));if(k<=0)return;ctx.save();ctx.translate(x,430);ctx.scale(k,k);ell(ctx,0,0,190,190,'#1a1622',12,c);if(i===0)ctx.restore(),flames(t,x-110,x+110,540,210,5,5);else{if(i===1)clock(ctx,0,0,1.25,true,t);else txt(ctx,'!',0,14,260,c);ctx.restore()}say(x,730,w,100,c)})},'zoom'],
 [1.1,(t,u,lt)=>{V('hall',push(adj(ECU(HM),{z:.9}),1.2),u,t);AC(t,[AR(HM,{face:'grave'})],'dark');if(lt>.3)stamp('मौत कैसे?',(lt-.3)/.2,'#ff6a5a',170,170)},'flash']);
}
