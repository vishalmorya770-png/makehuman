/* shot factory: set, camera move, actors (list or function), light, extras */
const S=(set,mv,actors,light='warm',ex={})=>(t,u,lt,d)=>{V(set,typeof mv==='function'?mv(t,u,lt):mv,u,t,ex);ex.under&&ex.under(t,u,lt,d);
 const list=typeof actors==='function'?actors(t,u,lt,d):actors;list.forEach(([w,a,o])=>{if(!o||o.full!==false)shadow(a)});if(list.length)AC(t,list,light);ex.post&&ex.post(t,u,lt,d)};
const AR=(a,o)=>['aarav',a,o||{}];
const M=at(960),L=at(620),R=at(1320),KM=up(960,318,.9),PS=up(960,395,1.02);
const counterTop=(t)=>{counter(ctx)};
const maaK=(o={})=>['maa',KM,Object.assign({full:false,arms:false,hold:maaArms,face:'smile'},o)];
const papaS=(o={},py=150)=>['papa',PS,Object.assign({full:false,arms:false,hold:g=>newspaper(g,py)},o)];
const onSofa={under:()=>sofa(ctx)};
const phoneHold=g=>{R4(g,28,236,86,142,'#15121f',7,16);R4(g,40,250,62,108,'#7fc4ff',0,8)};
const coinHold=(x,y,r=34)=>g=>coin(g,x,y,r,{core:'#fff3a0'});
/* a coin thrown from the rig's right hand */
function toss(a,lt,o={}){const t0=o.t0??.25,p=(lt-t0)/(o.dur??1.4);if(p<0)return;const x=a.x+(215-60*Math.min(1,p))*a.s,y=a.y+(70-900*Math.sin(Math.min(p,1)*Math.PI*.55))*a.s;const r=(o.r??52)*a.s;
 glow(ctx,x,y,r*3,'#ffcf55',.85);coin(ctx,x,y,r,{sx:Math.cos(lt*24)});for(let i=1;i<5;i++)sparkle(ctx,x+Math.sin(i*9)*r*.3,y+i*r*.9,r*(.3-.04*i),.8-i*.15)}
const tossPose=(lt,t0=.25)=>lt<t0?['flipL','chest',0]:['flipL','toss',clamp((lt-t0)/.12)];
const flipShot=(set,a,cam,face,light='night',ex={})=>S(set,cam,(t,u,lt)=>[AR(a,{face:lt>.5?'excited':face,pose:tossPose(lt),ly:lt>.3?-7:0,nod:lt>.4?-10:0,squash:lt<.25?.035*Math.sin(lt/.25*Math.PI):0,hold:lt<.25?coinHold(170,296,30):null})],light,Object.assign({post:(t,u,lt,d)=>toss(a,lt,{dur:Math.max(1,d)})},ex));
/* coin close-ups */
const coinSky0=(face,o={})=>(t,u,lt)=>{V(o.set||'sky',pan(adj(WIDE,{z:1.12}),o.dx??60,-30),u,t);speedLines(t,960,540,640,'rgba(200,215,255,.18)',70);flat();
 const y=520+Math.sin(t*3)*18,z=1+.18*ease(u);glow(ctx,960,y,520*z,'#ffb938',.55);const spin=o.still?1-ease(lt*3)*0:Math.cos(lt*15);
 coin(ctx,960,y,255*z,{sx:o.still?Math.cos((1-ease(clamp(lt/.35)))*9):spin,rot:Math.sin(t*2)*.15,core:'#fff3a0'});
 const r=rng(8);for(let i=0;i<16;i++){const a=r()*TAU+t,q=330+r()*280;sparkle(ctx,960+Math.cos(a)*q,y+Math.sin(a)*q*.7,8+r()*22,.3+.7*Math.abs(Math.sin(t*5+i)))}
 if(face)stamp(face,(lt-.06)/.22,face==='TAILS!'?'#8fd6ff':'#ffd23f',860,210)};
let CSN=0;
const coinSky=(face,o={})=>{const v=o.v??(face?CSN++%4:0);if(!v)return coinSky0(face,o);const gold=face!=='TAILS!',col=gold?'#ffd23f':'#8fd6ff';
 return(t,u,lt)=>{if(v===1){/* bursting light, end over end */
   flat();const g=ctx.createRadialGradient(960,500,60,960,520,1200);g.addColorStop(0,gold?'#ffd56a':'#8fd8ff');g.addColorStop(.35,gold?'#c4701a':'#2371b8');g.addColorStop(1,gold?'#3a1a08':'#0a1a44');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
   ctx.save();ctx.translate(960,500);for(let i=0;i<20;i++){const a=i/20*TAU+t*.5;ctx.fillStyle='rgba(255,255,255,.1)';ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(Math.cos(a-.07)*1400,Math.sin(a-.07)*1400);ctx.lineTo(Math.cos(a+.07)*1400,Math.sin(a+.07)*1400);ctx.fill()}ctx.restore();
   const k=ease(clamp(lt/.45));coin(ctx,960,500,lerp(160,330,ease(u)),{sy:Math.cos((1-k)*11),rot:Math.sin(t*2.4)*.1,core:'#fff3a0'});speedLines(t,960,500,700,'rgba(255,255,255,.22)',60);stamp(face,(lt-.1)/.22,col,880,210)}
  else if(v===2){/* huge macro on one side, word on the other */
   V('void',push(WIDE,1.12),u,t);const q=Math.cos(lt*6.5);for(let i=3;i>0;i--){ctx.globalAlpha=.16;coin(ctx,1340+i*38,540-i*30,430,{sx:Math.cos(lt*6.5-i*.35),rot:-.2,core:'#fff3a0'});ctx.globalAlpha=1}
   glow(ctx,1340,540,760,gold?'#ffb938':'#4aa8ff',.6);coin(ctx,1340,540,lerp(430,500,u),{sx:q,rot:-.2+u*.12,core:'#fff3a0'});const r=rng(18);for(let i=0;i<18;i++)sparkle(ctx,720+r()*1150,80+r()*900,7+r()*24,Math.abs(Math.sin(t*6+i)));stamp2(face,(lt-.08)/.22,col,500,520,230)}
  else{/* seen from above, landing */
   V('floor',push(adj(WIDE,{z:1.2}),1.12),u,t,{shake:lt>.34&&lt<.6?2:0});darkness(.25,'10,6,40');const k=ease(clamp(lt/.34)),r=lerp(640,235,k);glow(ctx,960,540,r*2.2,gold?'#ffc040':'#59b4ff',.75);coin(ctx,960,540,r,{rot:(1-k)*5,sy:lt<.34?Math.cos(lt*26)*.5+.5:1,core:'#fff3a0'});impact(t,960,560,(lt-.34)/.7);stamp(face,(lt-.36)/.2,col,190,200)}}};
const floorCoin=(t,u,lt,d,o={})=>{const hit=Math.min(.75,d*.6),p=clamp(lt/hit);let y=lerp(-120,800,p*p),sx=Math.cos(lt*19),sy=1;
 if(lt>=hit){const q=lt-hit;y=800-Math.abs(Math.sin(q*13))*150*Math.exp(-q*4);sx=1;sy=lerp(1,.42,clamp(q/.25))}
 V('floor',push(adj(WIDE,{dy:40,z:1.04}),1.18),u,t,{shake:lt>hit&&lt<hit+.3?2.5:0});ctx.globalAlpha=.4*clamp((y+200)/1000);ell(ctx,960,865,130,30,'#000');ctx.globalAlpha=1;
 glow(ctx,960,y,240,'#ffbe45',.55);coin(ctx,960,y,118,{sx,sy});if(lt>hit)impact(t,960,830,(lt-hit)/.8);if(lt>hit&&lt<hit+.12)darkness(.7*(1-(lt-hit)/.12),'255,246,205')};
const povHand=(t,u,lt,o={})=>{V(o.set||'night',push(adj(WIDE,{z:1.18}),1.1),u,t);darkness(.45);const p=o.glow??ease(clamp(lt/1.4));setCam(adj(WIDE,{z:1+.14*ease(u),dy:-20}));
 ctx.save();ctx.translate(945,790);ctx.globalCompositeOperation='lighter';for(let i=0;i<14;i++){const a=i/14*TAU+t*.4,l=300+p*900;ctx.fillStyle=`rgba(255,200,70,${.03+.1*p})`;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(Math.cos(a-.07)*l,Math.sin(a-.07)*l);ctx.lineTo(Math.cos(a+.07)*l,Math.sin(a+.07)*l);ctx.fill()}ctx.restore();
 lit(g=>bigHand(g),{tint:'rgba(35,30,90,.34)',rim:`rgba(255,215,110,${.35+.65*p})`,rdx:8,rdy:14});if(!o.noCoin){coin(ctx,945,790,132,{sy:.66,rot:-.08,core:p>.1?'#fff7c0':null});glow(ctx,945,790,220+p*420,'#ffb62e',.22+.5*p+.08*Math.sin(t*14))}
 const r=rng(71);for(let i=0;i<40;i++){const q=(t*.7+r())%1,a=r()*TAU,dd=90+r()*260;sparkle(ctx,945+Math.cos(a)*dd,790+Math.sin(a)*dd*.5-q*420,5+r()*16,p*(1-q))}};
const fist=(g,x,y,s)=>{g.save();g.translate(x,y);g.scale(s,s);const C=CH.aarav;sh(g,'M -150 620 L -130 190 Q 0 150 130 190 L 160 620 Z',C.top,9);
 unionHand(g,[[-90,-60,-96,50,100],[-30,-80,-34,50,104],[34,-76,32,52,102],[94,-56,90,56,96],[-60,90,70,100,170],[-130,60,-20,-10,92],[0,100,0,210,200]],null,C.skin,C.skinS,9);
 ln(g,'M -62 -100 V -10 M 0 -116 V -10 M 62 -100 V 0 M -130 34 Q -70 20 -20 -16',C.skinS,11);sh(g,'M -138 185 Q 0 140 140 185 L 148 262 Q 0 222 -146 262 Z',C.topS,9);g.restore()};
/* photo wall */
const photo=(people,mv,o={})=>(t,u,lt,d)=>{V('wall',mv||push(WIDE,1.16),u,t,{shake:o.shake||0});frameAt(t,typeof people==='function'?people(t,u,lt,d):people,o);o.post&&o.post(t,u,lt,d)};
const eyes=(who,face,col)=>(base)=>(t,u,lt,d)=>{base(t,u,lt,d);cutIn(t,who,face,lt/.3,col)};
function thought(t,x,y,k,draw){if(k<=0)return;ctx.save();ctx.translate(x,y);const s=ease(clamp(k));ctx.scale(s,s);for(const[a,b,r]of[[-250,230,24],[-195,185,38]])ell(ctx,a,b,r,r,'#fff',7);
 ctx.beginPath();for(let i=0;i<=14;i++){const a=i/14*TAU,px=Math.cos(a)*310,py=Math.sin(a)*195;if(!i)ctx.moveTo(px,py);else{const m=a-TAU/28;ctx.quadraticCurveTo(Math.cos(m)*380,Math.sin(m)*250,px,py)}}ctx.fillStyle='#fff';ctx.fill();ctx.lineWidth=8;ctx.strokeStyle=OUT;ctx.stroke();ctx.save();ctx.clip();draw(ctx);ctx.restore();ctx.restore()}
function nameCard(name,sub,k){if(k<=0)return;ctx.save();flat();const e=ease(clamp(k));ctx.translate(-700+e*820,640);sh(ctx,'M 0 0 H 560 L 520 190 H -40 Z','#ffd23f',9);ctx.fillStyle='#23101c';ctx.font='800 130px Mukta';ctx.textBaseline='middle';ctx.fillText(name,40,82);ctx.font='800 40px Mukta';ctx.fillText(sub,44,156);ctx.restore()}
const CW=(word,from=0)=>{const c=CAPS.find(c=>c[0]>=from&&c[2].includes(word));return c?c[0]:1e9};
function stranger(g,a,t,o={}){g.save();g.translate(a.x,a.y+breathe(t,1)*.4*a.s);g.scale(a.s,a.s);const ink='#120d1f';
 for(const s of[-1,1])limb(g,[[s*85,700],[s*95,1000],[s*100,1300]],115,'#0d0a16');for(const s of[-1,1])sh(g,`M ${s*100-60} 1290 h 120 l 14 62 h -148 Z`,'#08060f',6);
 sh(g,'M -60 120 C -160 140 -200 190 -215 280 L -290 1050 Q 0 1110 290 1050 L 215 280 C 200 190 160 140 60 120 Z',ink,8);ln(g,'M 0 240 V 1060','#2c2244',9);
 if(o.hint){const C=CH.aarav;sh(g,'M -66 190 L 0 392 L 66 190 Q 0 236 -66 190 Z',C.top,7);sh(g,'M -46 196 Q 0 262 46 196 Q 0 228 -46 196 Z',C.topS,4);ln(g,'M -18 236 C -22 280 -26 300 -20 338 M 18 236 C 22 284 28 306 24 346','#eef3fa',9);ell(g,-20,344,7,11,'#eef3fa',3);ell(g,24,352,7,11,'#eef3fa',3)}
 sh(g,'M 0 -205 C -150 -200 -175 -60 -160 60 C -150 140 -90 190 0 215 C 90 190 150 140 160 60 C 175 -60 150 -200 0 -205 Z',ink,8);ell(g,0,10,100,135,'#05030a');
 for(const s of[-1,1]){glow(g,s*42,0,70,'#ffc23a',.9);sh(g,`M ${s*42-26} 6 Q ${s*42} -16 ${s*42+26} -4 Q ${s*42} 14 ${s*42-26} 6 Z`,'#ffe27a',0)}
 if(o.coin!==undefined){const hx=250,hy=o.raise?120:400;limb(g,[[160,250],[300,390],[hx,hy]],78,ink,'#08060f');if(o.hint){ln(g,`M ${lerp(300,hx,.66)} ${lerp(390,hy,.66)} L ${lerp(300,hx,.86)} ${lerp(390,hy,.86)}`,CH.aarav.top,62)}ell(g,hx,hy,40,40,'#3a2a3a',7);if(o.coin){glow(g,hx,hy-60,220,'#ffb62e',.9);coin(g,hx,hy-52,58,{sx:o.spin?Math.cos(t*24):1,core:'#fff3a0'})}}
 limb(g,[[-160,250],[-250,470],[-215,660]],78,ink,'#08060f');g.restore()}

/* take the colour out of what is drawn so far */
function desat(k){if(k<=0)return;ctx.save();flat();ctx.globalCompositeOperation='saturation';ctx.globalAlpha=clamp(k);ctx.fillStyle='#808080';ctx.fillRect(0,0,W,H);ctx.restore()}
const bars=(k=1)=>{ctx.save();flat();ctx.fillStyle='#000';ctx.fillRect(0,0,W,92*k);ctx.fillRect(0,H-72*k,W,72*k);ctx.restore()};
function stamp2(text,k,col,x,y,size){if(k<=0)return;ctx.save();flat();ctx.translate(x,y);const s=k<1?2.4-1.4*ease(k):1;ctx.scale(s,s);ctx.globalAlpha=clamp(k*3);ctx.font=`800 ${size}px Mukta`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';ctx.lineWidth=size*.16;ctx.strokeStyle='#1a0a18';ctx.strokeText(text,0,0);ctx.fillStyle=col;ctx.fillText(text,0,0);ctx.restore()}
function bigHandAt(g,x,y,s){g.save();g.translate(x,y);g.scale(s,s);g.translate(-960,-880);bigHand(g);g.restore()}
