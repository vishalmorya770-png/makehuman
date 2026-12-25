/* ===== camera ===== */
const FPS=60;
const floorY=965;
const at=(x,s=.52,floor=floorY)=>({x,y:floor-1360*s,s});           // full-body anchor standing on floor
const up=(x,y,s)=>({x,y,s});                                        // waist-up anchor (behind furniture)
const WIDE={x:960,y:540,z:1,r:0};
const adj=(c,o={})=>({x:c.x+(o.dx||0),y:c.y+(o.dy||0),z:c.z*(o.z||1),r:(c.r||0)+(o.r||0)});
const FULL=a=>({x:a.x,y:a.y+640*a.s,z:clamp(1080/(1850*a.s),1,3),r:0});
const MED=a=>({x:a.x,y:a.y+165*a.s,z:clamp(1080/(820*a.s),1,9),r:0});
const CU=a=>({x:a.x,y:a.y+30*a.s,z:clamp(1080/(470*a.s),1,12),r:0});
const ECU=a=>({x:a.x,y:a.y+12*a.s,z:clamp(1080/(215*a.s),1,20),r:0});
const push=(c,k=1.12)=>[c,adj(c,{z:k})], pull=(c,k=1.14)=>[adj(c,{z:k}),c], pan=(c,dx,dy=0)=>[adj(c,{dx:-dx/2,dy:-dy/2}),adj(c,{dx:dx/2,dy:dy/2})];
function setCam(c){ctx.setTransform(1,0,0,1,0,0);ctx.translate(W/2,H/2);ctx.rotate(c.r||0);ctx.scale(c.z,c.z);ctx.translate(-c.x,-c.y)}
/* draws the set with damped zoom (parallax + depth of field), leaves ctx in world space */
function V(set,mv,u,t,o={}){const e=o.linear?u:ease(u),[a,b]=Array.isArray(mv)?mv:[mv,mv];
 const c={x:lerp(a.x,b.x,e),y:lerp(a.y,b.y,e),z:a.z*Math.pow(b.z/a.z,e),r:lerp(a.r||0,b.r||0,e)};
 const sk=o.shake||0;c.x+=(Math.sin(t*1.7)*2.5+Math.sin(t*53)*9*sk)/c.z;c.y+=(Math.cos(t*2.3)*2+Math.cos(t*61)*9*sk)/c.z;
 const zb=c.z<=1.3?c.z:1.3+(c.z-1.3)*.28,rr=Math.abs(c.r)*700,mx=960/zb+rr,my=540/zb+rr;
 const bx=clamp(c.x,Math.min(960,-140+mx),Math.max(960,2060-mx)),byy=clamp(c.y,Math.min(540,-78+my),Math.max(540,1158-my));
 const S=SETS[set];flat();ctx.fillStyle='#0b0820';ctx.fillRect(0,0,W,H);
 setCam({x:bx,y:byy,z:zb,r:c.r});const img=bg(set,S.bg,c.z>1.6&&!o.sharp?(c.z>4?12:6):(S.soft||0));
 ctx.drawImage(c.z>1.6&&!o.sharp?bg(set+(c.z>4?'_b2':'_b1'),S.bg,c.z>4?14:6):img,-(BW-W)/2,-(BH-H)/2);
 if(S.live){S.live(t)}
 setCam(c);return c}
/* ===== actors ===== */
const LIGHT={none:{},warm:{tint:'rgba(255,150,60,.08)',rim:'#fff0c0',rdx:-10,rdy:7},night:{tint:'rgba(40,60,150,.28)',tint2:'rgba(255,150,80,.14)',rim:'#a9c4ff'},
 day:{rim:'#fff6dc',rdx:11,rdy:8},sunset:{tint:'rgba(255,110,90,.16)',rim:'#ffd29a',rdx:13,rdy:9},dark:{tint:'rgba(14,8,50,.52)',rim:'#8f7dff'},cold:{tint:'rgba(70,110,200,.24)',rim:'#cfe2ff'},
 gold:{tint:'rgba(255,190,60,.14)',rim:'#ffe27a',rdx:-14,rdy:10}};
function shadow(a,k=1){ctx.save();ctx.globalAlpha=.32*k;ell(ctx,a.x,a.y+1362*a.s,215*a.s,34*a.s,'#05020c');ctx.restore()}
function AC(t,list,light='warm',opt={}){lit(g=>list.forEach(([who,a,o])=>{o=o||{};if(who==='maa'&&!o.pose)o={...o,pose:'clasp'};A(g,who,a,o,t)}),Object.assign({},LIGHT[light],opt))}
/* dissolve / re-appear: k 0 = solid, 1 = gone */
function vanish(t,who,a,o,k,light='warm'){k=clamp(k);const s=a.s;
 if(k<.999){lit(g=>{A(g,who,a,who==='maa'&&!o.pose?{...o,pose:'clasp'}:o,t);if(k>0){const r=rng(11);g.globalCompositeOperation='destination-out';
   for(let i=0;i<520;i++){const x=a.x+(r()-.5)*560*s,f=r(),y=a.y+(-220+f*1620)*s,th=(1-f)*.6+r()*.3,rr=clamp((k-th*.85)*5)*95*s;if(rr>0)ell(g,x,y,rr,rr,'#000')}
   g.globalCompositeOperation='source-over'}},LIGHT[light])}
 if(k>0&&k<1){const r=rng(21);for(let i=0;i<230;i++){const x=a.x+(r()-.5)*460*s,f=r(),y=a.y+(-180+f*1500)*s,st=(1-f)*.6+r()*.3,p=(k-st*.8)*3.2;const v=r(),w=r();if(p>0&&p<1)sparkle(ctx,x+Math.sin(p*5+i)*60*s*p,y-p*(150+v*380)*s,(8+w*26)*s,1-p,i%3?'#ffd86a':'#fff6d0')}
   glow(ctx,a.x,a.y+450*s,800*s,'#ffcf60',.42*Math.sin(Math.PI*k))}}
/* ===== overlays in screen space ===== */
function stamp(text,k,col='#ffd23f',y=300,size=230,rot=-.05){if(k<=0)return;ctx.save();flat();ctx.translate(960,y);ctx.rotate(rot);const s=k<1?2.4-1.4*ease(k):1;ctx.scale(s,s);ctx.globalAlpha=clamp(k*3);
 ctx.font=`800 ${size}px Mukta`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';ctx.lineWidth=size*.16;ctx.strokeStyle='#1a0a18';ctx.strokeText(text,0,0);ctx.fillStyle=col;ctx.fillText(text,0,0);ctx.restore()}
function cutIn(t,who,face,k,col='#2a1650'){if(k<=0)return;ctx.save();flat();const h=430*ease(clamp(k*2.5)),y=500-h/2;
 ctx.beginPath();ctx.moveTo(0,y+40);ctx.lineTo(1920,y-30);ctx.lineTo(1920,y+h-40);ctx.lineTo(0,y+h+30);ctx.closePath();ctx.save();ctx.clip();
 ctx.fillStyle=col;ctx.fillRect(0,0,W,H);speedLines(t,960,500,620,'rgba(220,210,255,.3)',90);
 ctx.translate(960+(1-ease(clamp(k*2)))*500+Math.sin(t*40)*3,492);ctx.scale(6.6,6.6);ctx.translate(0,-12);const f=FACE[face];headX(ctx,who,Object.assign({eye:1},f,{mouth:'flat',vein:false}),t);ctx.restore();
 ctx.lineWidth=14;ctx.strokeStyle='#fff';ctx.stroke();ctx.restore()}
function rain(t,k=1){ctx.save();flat();ctx.strokeStyle='#cfe0ff';ctx.lineCap='round';const r=rng(77);
 for(let i=0;i<260*k;i++){const sp=1300+r()*900,x0=r()*2300,y=(r()*1200+t*sp)%1200-80,x=x0-y*.22,l=30+r()*60;ctx.globalAlpha=.15+r()*.4;ctx.lineWidth=1.5+r()*2.5;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x-l*.22,y+l);ctx.stroke()}ctx.restore()}
function petals(t,n=50,col='#ffb6cf'){ctx.save();flat();const r=rng(88);for(let i=0;i<n;i++){const sp=60+r()*110,x=(r()*2200+t*sp*1.4)%2200-140,y=(r()*1200+t*sp)%1200-60;ctx.globalAlpha=.85;ctx.save();ctx.translate(x,y+Math.sin(t*2+i)*20);ctx.rotate(t*2+i);ell(ctx,0,0,13+r()*8,7,col);ctx.restore()}ctx.restore()}
function money(t,n=45){ctx.save();flat();const r=rng(99);for(let i=0;i<n;i++){const sp=220+r()*380,x=r()*1920+Math.sin(t*2+i)*50,y=(r()*1300+t*sp)%1300-150;ctx.save();ctx.translate(x,y);ctx.rotate(Math.sin(t*3+i)*.9);ctx.scale(1,.35+.65*Math.abs(Math.sin(t*4+i)));
 sh(ctx,'M -55 -27 H 55 V 27 H -55 Z','#8fd694',4,'#2c6b3f');ell(ctx,0,0,17,17,'#d8f5cf',3,'#2c6b3f');ctx.fillStyle='#2c6b3f';ctx.font='800 30px Mukta';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText('₹',0,2);ctx.restore()}ctx.restore()}
function hearts(t,x,y,n=8){const r=rng(66);for(let i=0;i<n;i++){const p=(t*.4+r())%1,px=x+(r()-.5)*420+Math.sin(t*3+i)*20,py=y-p*420,s=.5+r()*.8;ctx.save();ctx.translate(px,py);ctx.scale(s,s);ctx.globalAlpha=Math.sin(Math.PI*p);sh(ctx,'M 0 14 C -46 -14 -24 -48 0 -22 C 24 -48 46 -14 0 14 Z','#ff6f91',4,'#8f1f45');ctx.restore()}}
function impact(t,x,y,p){if(p<=0||p>=1)return;for(let k=0;k<3;k++){const q=clamp(p*1.4-k*.18);if(q>0&&q<1){ctx.globalAlpha=1-q;ell(ctx,x,y,80+q*700,(80+q*700)*.26,null,13*(1-q)+2,'#ffe28a');ctx.globalAlpha=1}}
 const r=rng(4);for(let i=0;i<30;i++){const a=r()*TAU,v=160+r()*520;sparkle(ctx,x+Math.cos(a)*v*p,y-Math.abs(Math.sin(a))*v*p*.7+380*p*p,5+r()*16,1-p)}}
function qmark(x,y,s,t,col='#ffd23f'){ctx.save();ctx.translate(x,y+Math.sin(t*4)*8);ctx.rotate(.15+Math.sin(t*5)*.08);ctx.scale(s,s);ctx.font='800 200px Mukta';ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';ctx.lineWidth=24;ctx.strokeStyle=OUT;ctx.strokeText('?',0,0);ctx.fillStyle=col;ctx.fillText('?',0,0);ctx.restore()}
function darkness(k,col='8,4,24'){if(k<=0)return;ctx.save();flat();ctx.fillStyle=`rgba(${col},${clamp(k)})`;ctx.fillRect(0,0,W,H);ctx.restore()}
function sepia(k=1){ctx.save();flat();ctx.globalCompositeOperation='multiply';ctx.globalAlpha=k;ctx.fillStyle='#e8c48c';ctx.fillRect(0,0,W,H);ctx.restore()}
function memoryFrame(){ctx.save();flat();const g=ctx.createRadialGradient(960,520,380,960,540,1080);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(255,245,220,.92)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);ctx.restore()}
/* smartphone with chat / bank screen */
function phone(t,title,items,o={}){ctx.save();flat();const k=ease(clamp(o.k??1));ctx.translate(960,560+(1-k)*700+Math.sin(t*2)*5+(o.buzz?Math.sin(t*90)*7:0));ctx.rotate((o.r??-.035)+(o.buzz?Math.sin(t*80)*.012:0));ctx.scale(o.s||1,o.s||1);
 for(const s of[-1,1]){limb(ctx,[[s*430,760],[s*395,420],[s*300,240]],150,CH.aarav.top,CH.aarav.topS);unionHand(ctx,[[s*310,260,s*262,110,96],[s*320,300,s*255,230,78],[s*325,340,s*262,315,74]],null,CH.aarav.skin,CH.aarav.skinS,8)}
 ctx.beginPath();ctx.roundRect(-285,-475,570,950,66);ctx.fillStyle='#15121f';ctx.fill();ctx.lineWidth=12;ctx.strokeStyle=OUT;ctx.stroke();
 ctx.save();ctx.beginPath();ctx.roundRect(-260,-448,520,896,44);ctx.clip();ctx.fillStyle=lin(ctx,0,-448,0,448,o.red?'#3a0d18':'#232a52',o.red?'#14060c':'#0f1024');ctx.fillRect(-260,-448,520,896);
 ctx.fillStyle='rgba(255,255,255,.1)';ctx.fillRect(-260,-448,520,110);ctx.fillStyle='#fff';ctx.font='800 40px Mukta';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(title,0,-385);ell(ctx,0,-432,9,9,'#05040a');
 let y=-300;for(const it of items){const p=clamp((t-it.at)/.28);if(p<=0)continue;const pop=1+Math.sin(p*Math.PI)*.12;
  if(it.kind==='bank'){const n=Math.floor(it.value*ease(clamp((t-it.at)/1.1)));ctx.fillStyle='#9fb0e8';ctx.font='800 40px Mukta';ctx.textAlign='center';ctx.fillText('Available Balance',0,-180);ctx.fillStyle='#62f08c';ctx.shadowColor='#62f08c';ctx.shadowBlur=30;ctx.font='800 74px Mukta';ctx.fillText('₹ '+n.toLocaleString('en-IN'),0,-80);ctx.shadowBlur=0;continue}
  if(it.kind==='big'){ctx.save();ctx.translate(0,it.y??0);ctx.scale(pop*ease(p),pop*ease(p));ctx.textAlign='center';ctx.shadowColor=it.col;ctx.shadowBlur=34;ctx.fillStyle=it.col;ctx.font=`800 ${it.size||72}px Mukta`;it.text.split('\n').forEach((l,i)=>ctx.fillText(l,0,i*(it.size||72)*1.15));ctx.restore();continue}
  ctx.font='800 40px Mukta';const words=it.kind==='typing'?['']:it.text.split(' ');const ls=[];let cur='';for(const w of words){if(ctx.measureText(cur+' '+w).width>360&&cur){ls.push(cur);cur=w}else cur=(cur+' '+w).trim()}ls.push(cur);
  const bw=it.kind==='typing'?150:Math.max(...ls.map(l=>ctx.measureText(l).width))+56,bh=it.kind==='typing'?80:ls.length*54+36,out=it.kind==='out',x=out?232-bw:-232;
  ctx.save();ctx.translate(x+(out?bw:0),y);ctx.scale(pop*ease(p),pop*ease(p));ctx.translate(out?-bw:0,0);ctx.beginPath();ctx.roundRect(0,0,bw,bh,30);ctx.fillStyle=out?'#3d8bff':it.kind==='sys'?'#e0364f':'#e9ecf7';ctx.fill();
  if(it.kind==='typing'){for(let i=0;i<3;i++)ell(ctx,45+i*30,42+Math.sin(t*9-i)*8,10,10,'#69708c')}else{ctx.textAlign='left';ctx.fillStyle=out||it.kind==='sys'?'#fff':'#171a2b';ls.forEach((l,i)=>ctx.fillText(l,28,44+i*54))}ctx.restore();y+=bh+26}
 ctx.restore();ctx.restore()}
/* family photo on the wall; kind: who is in it and how */
const PH=mk(1180,720),ph=PH.getContext('2d');
function frameAt(t,people,o={}){ctx.save();ctx.shadowColor='rgba(40,15,10,.55)';ctx.shadowBlur=50;ctx.shadowOffsetY=26;ctx.fillStyle='#6b3f24';ctx.fillRect(312,97,1296,836);ctx.restore();
 ctx.lineWidth=7;ctx.strokeStyle=OUT;ctx.strokeRect(312,97,1296,836);ctx.strokeStyle='#e9b85a';ctx.lineWidth=12;ctx.strokeRect(340,125,1240,780);ctx.fillStyle='#fbf6ea';ctx.fillRect(350,135,1220,760);
 ph.setTransform(1,0,0,1,0,0);ph.fillStyle=lin(ph,0,0,0,720,o.sky||'#9fd3e8','#f8e6c0');ph.fillRect(0,0,1180,720);ph.fillStyle='#8cc58a';ph.beginPath();ph.ellipse(250,720,560,250,0,0,TAU);ph.ellipse(950,740,520,220,0,0,TAU);ph.fill();
 for(const p of people){const[who,x,y,s,k=0,alt]=p;const keep=alt?Object.assign({},CH[who]):null;if(alt)Object.assign(CH[who],alt);
  if(k>0){const sil=mk(1180,720),g=sil.getContext('2d');A(g,who,{x,y,s},{full:false,face:'neutral',arms:false},1);g.globalCompositeOperation='source-in';g.fillStyle='#f4efe6';g.fillRect(0,0,1180,720);ph.globalAlpha=ease(k);ph.drawImage(sil,0,0);ph.globalAlpha=1}
  if(k<1){const lay=mk(1180,720),g=lay.getContext('2d');A(g,who,{x,y,s},{full:false,face:'smile',arms:false},1);if(k>0){const r=rng(51);g.globalCompositeOperation='destination-out';for(let i=0;i<420;i++){const px=x+(r()-.5)*420,py=y-150+r()*620,th=r()*.75,rr=clamp((k-th)*4.5)*46;if(rr>0)ell(g,px,py,rr,rr,'#000')}}ph.drawImage(lay,0,0)}
  if(keep)Object.assign(CH[who],keep)}
 if(o.tear){ph.strokeStyle='#fff';ph.lineWidth=6;ph.beginPath();ph.moveTo(560,0);ph.lineTo(610,220);ph.lineTo(540,410);ph.lineTo(620,720);ph.stroke()}
 ctx.drawImage(PH,370,155);
 for(const p of people){const[who,x,y,s,k=0]=p;if(k>0&&k<1){const r=rng(61);for(let i=0;i<120;i++){const px=370+x+(r()-.5)*320,py=155+y-100+r()*420,st=r()*.7,q=(k-st)*3;if(q>0&&q<1)sparkle(ctx,px+Math.sin(q*5+i)*30,py-q*240,5+r()*14,1-q)}}}
 ctx.save();ctx.globalAlpha=.1;sh(ctx,'M 420 135 L 640 135 L 440 895 L 350 895 L 350 420 Z','#fff',0);ctx.restore()}
const FAM=(mk_=0,pk=0)=>[['papa',235,300,.92,pk],['maa',590,345,.9,mk_],['aarav',945,330,.9,0]];
/* ===== transitions ===== */
const BUF=mk(),bf=BUF.getContext('2d');
function trans(type,p,t){if(!type||p>=1)return;const k=1-p;flat();
 if(type==='flash'){ctx.fillStyle=`rgba(255,250,228,${k*k})`;ctx.fillRect(0,0,W,H);return}
 if(type==='black'){darkness(k);return}
 bf.clearRect(0,0,W,H);bf.drawImage(cv,0,0);
 if(type==='whip'){const off=k*k*k*1700;ctx.drawImage(BUF,off,0);ctx.drawImage(BUF,off-1920,0);ctx.globalAlpha=.3;for(let i=1;i<4;i++){ctx.drawImage(BUF,off+i*k*130,0);ctx.drawImage(BUF,off-1920+i*k*130,0)}ctx.globalAlpha=1}
 else if(type==='zoom'){for(let i=1;i<=3;i++){const s=1+k*.09*i;ctx.globalAlpha=.36*Math.min(1,k*1.6);ctx.drawImage(BUF,960-960*s,540-540*s,1920*s,1080*s)}ctx.globalAlpha=1}
 else if(type==='glitch'){const r=rng(Math.floor(t*30));for(let i=0;i<16;i++){const y=r()*1040,h=14+r()*90,off=(r()-.5)*360*k;ctx.drawImage(BUF,0,y,1920,h,off,y,1920,h)}
  ctx.globalCompositeOperation='screen';for(let i=0;i<7;i++){ctx.fillStyle=i%2?`rgba(0,255,230,${.4*k})`:`rgba(255,0,140,${.4*k})`;ctx.fillRect(0,r()*1060,1920,6+r()*46)}ctx.globalCompositeOperation='source-over';ctx.fillStyle=`rgba(255,255,255,${Math.max(0,k-.7)*2.4})`;ctx.fillRect(0,0,W,H)}}
const TRD={flash:.28,black:.35,whip:.22,zoom:.24,glitch:.34};
/* ===== captions ===== */
function captions(t){const c=CAPS.find(c=>t>=c[0]&&t<c[1]);if(!c)return;flat();
 const pop=clamp((t-c[0])/.14),size=68;ctx.save();ctx.font=`800 ${size}px Mukta`;ctx.textBaseline='alphabetic';ctx.textAlign='left';ctx.lineJoin='round';
 let hi=false;const parts=[];c[2].split('*').forEach(s=>{if(s)parts.push([s,hi]);hi=!hi});
 const tw=parts.reduce((a,p)=>a+ctx.measureText(p[0]).width,0);ctx.translate(960,1012);const k=(.86+.14*ease(pop)+Math.sin(pop*Math.PI)*.05)*Math.min(1,1760/tw);ctx.scale(k,k);let x=-tw/2;
 for(const[s,h]of parts){ctx.lineWidth=15;ctx.strokeStyle='#170b14';ctx.strokeText(s,x,0);ctx.fillStyle=h?'#ffd23f':'#fff';ctx.fillText(s,x,0);x+=ctx.measureText(s).width}ctx.restore()}
/* ===== timeline ===== */
let SHOTS=[],VIG,T_=0;
const TK=()=>CAPS.some(c=>c[3]&&T_>=c[0]-.02&&T_<=c[1])?clamp(MOUTH[Math.round(T_*FPS)]||0):undefined;
/* line(i, [weight, fn, transition], ...) : shots share the line's time, snapped to pauses */
function line(i,...shots){const l=LINES[i],tot=shots.reduce((a,s)=>a+s[0],0);let acc=0,prev=l.t;
 shots.forEach((s,k)=>{acc+=s[0];let e=k===shots.length-1?l.e:l.t+(l.e-l.t)*acc/tot;
  if(k<shots.length-1){const c=SEGS.map(g=>g[0]).reduce((b,v)=>Math.abs(v-e)<Math.abs(b-e)?v:b,-99);if(Math.abs(c-e)<.45&&c>prev+.6&&c<l.e-.6)e=c}
  SHOTS.push({a:prev,b:e,f:s[1],tr:s[2],line:i});prev=e})}
function render(t){T_=t;let lo=0,hi=SHOTS.length-1;while(lo<hi){const m=(lo+hi+1)>>1;if(SHOTS[m].a<=t)lo=m;else hi=m-1}const s=SHOTS[lo];
 flat();ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';ctx.filter='none';
 ctx.save();s.f(t,seg(t,s.a,s.b),t-s.a,s.b-s.a);ctx.restore();flat();ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';
 if(s.tr)trans(s.tr,(t-s.a)/TRD[s.tr],t);
 flat();if(!VIG){VIG=mk();const v=VIG.getContext('2d'),g=v.createRadialGradient(960,520,580,960,540,1260);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(8,0,20,.5)');v.fillStyle=g;v.fillRect(0,0,W,H)}ctx.drawImage(VIG,0,0);
 captions(t);
}
function frameJPEG(i){render(i/FPS);return cv.toDataURL('image/jpeg',.92)}
