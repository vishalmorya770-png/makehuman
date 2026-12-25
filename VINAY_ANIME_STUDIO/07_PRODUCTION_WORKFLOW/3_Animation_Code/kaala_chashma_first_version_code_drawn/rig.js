/* ===== new hair/face for new characters (old three are untouched) ===== */
const _hb=hairBack,_hf=hairFront,_fp=facePath;
facePath=function(who,t){if(who==='siya')return _fp('maa',t);if(who==='dada')return _fp('papa',t);if(who==='boss')return _fp('papa',t);return _fp(who,t)};
hairBack=function(g,who){const C=CH[who];
 if(who==='siya'){sh(g,'M -100 -40 C -130 -175 130 -175 102 -40 C 130 60 116 160 160 300 C 120 318 100 300 84 270 C 92 330 60 372 20 372 C 40 300 50 180 60 80 L -60 80 C -60 190 -50 300 -28 380 C -80 380 -112 330 -98 272 C -116 302 -140 320 -172 300 C -122 170 -130 60 -100 -40 Z',C.hair);
   ln(g,'M -112 60 C -108 170 -134 240 -140 280 M 112 70 C 108 170 134 240 138 278',C.hairH,8);return}
 if(who==='dada'){sh(g,'M -96 -70 C -150 -60 -142 20 -112 34 C -134 40 -130 70 -104 68 L -84 10 Z',C.hair,5);sh(g,'M 96 -70 C 150 -60 142 20 112 34 C 134 40 130 70 104 68 L 84 10 Z',C.hair,5);return}
 if(who==='boss'){sh(g,'M -103 -8 C -122 -100 -80 -160 4 -160 C 90 -160 120 -96 104 -8 L 94 -34 L -94 -34 Z',C.hair);return}
 _hb(g,who)};
hairFront=function(g,who){const C=CH[who];
 if(who==='siya'){sh(g,'M -100 40 C -128 -60 -104 -160 4 -162 C 100 -163 132 -70 100 40 C 92 0 92 -30 78 -52 C 30 -46 -20 -60 -46 -92 C -52 -62 -68 -38 -84 -28 C -92 -6 -94 20 -100 40 Z',C.hair);
   ln(g,'M -40 -96 C -4 -66 44 -54 76 -58 M -54 -140 C -80 -120 -94 -86 -96 -56',C.hairH,7);
   g.save();g.translate(68,-92);g.fillStyle='#ffd23f';g.strokeStyle=OUT;g.lineWidth=4;g.beginPath();for(let i=0;i<10;i++){const a=i*Math.PI/5-Math.PI/2,r=i%2?8:19;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();g.fill();g.stroke();g.restore();return}
 if(who==='dada'){ln(g,'M -30 -112 Q 0 -122 30 -112 M -20 -92 Q 0 -99 20 -92',C.skin==='x'?'':'#a86a48',4);ell(g,-30,-116,22,10,'rgba(255,255,255,.35)');return}
 if(who==='boss'){sh(g,'M -100 -32 C -106 -104 -66 -152 8 -154 C 74 -154 112 -110 101 -32 C 84 -82 50 -96 20 -100 C -30 -102 -70 -92 -86 -70 Z',C.hair);ln(g,'M -60 -110 C -30 -138 34 -142 70 -116 M -74 -92 C -40 -122 30 -128 80 -96',C.hairH,5);return}
 _hf(g,who)};
/* beard, round glasses for the shopkeeper */
function dadaFace(g,t,talk){const x=t*20,C=CH.dada;
 sh(g,`M -92 40 C -96 130 -50 200 ${x} 232 C 50 200 96 130 92 40 C 74 74 48 70 ${x+26} 72 L ${x-26} 72 C -48 70 -74 74 -92 40 Z`,C.hair,6);
 ln(g,'M -40 120 Q -30 160 -8 190 M 40 120 Q 30 160 8 190 M 0 130 L 0 200',C.hairH,5);
 const h=talk>.1?6+20*talk:3;ell(g,x,98,16,h,'#5b1620',3.5);
 sh(g,`M ${x-50} 96 C ${x-30} 62 ${x-6} 66 ${x} 76 C ${x+6} 66 ${x+30} 62 ${x+50} 96 C ${x+28} 88 ${x+10} 90 ${x} 86 C ${x-10} 90 ${x-28} 88 ${x-50} 96 Z`,'#fbf8f3',4);
 for(const s of[-1,1]){ell(g,s*43+t*15,15,30,28,'rgba(255,240,200,.12)',5,'#c9962e');ln(g,`M ${s*43+t*15-14} 4 l 12 -8`,'rgba(255,255,255,.8)',4)}
 ln(g,`M ${t*15-13} 10 Q ${t*15} 2 ${t*15+13} 10`,'#c9962e',5)}

/* ===== expressions ===== */
const FACE={neutral:{brow:'neutral',mouth:'flat'},smile:{brow:'soft',mouth:'smile'},joy:{eye:0,happy:true,mouth:'open',brow:'soft',blush:.6},
 laugh:{eye:0,happy:true,mouth:'open',brow:'soft',blush:.5},excited:{brow:'shock',mouth:'open',star:true},sad:{brow:'worried',mouth:'frown',ly:6,eye:.72},
 cry:{brow:'worried',mouth:'worry',eye:.8,tears:true},shock:{brow:'shock',mouth:'o',iris:.55},scared:{brow:'worried',mouth:'worry',iris:.65,sweat:1},
 angry:{brow:'tense',mouth:'grit',vein:true,eye:.85},think:{brow:'confused',mouth:'flat',lx:6,ly:-7},smirk:{brow:'soft',mouth:'smirk',eye:.75},
 serious:{brow:'tense',mouth:'flat',eye:.78},confused:{brow:'confused',mouth:'o'},cold:{brow:'neutral',mouth:'flat',eye:.6},blush:{brow:'soft',mouth:'smile',blush:1,ly:2},
 sleep:{eye:0,brow:'soft',mouth:'smile'},grave:{brow:'tense',mouth:'flat',eye:.55,shade:true}};
const _mouth=mouth;
mouth=function(g,who,t,kind,talk){const x=t*20,y=who==='papa'||who==='boss'?88:81;
 if(kind==='grit'){const w=25,h=talk!==undefined?10+16*talk:15;g.beginPath();g.roundRect(x-w,y-6,w*2,h,7);g.fillStyle='#fff';g.fill();g.lineWidth=5;g.strokeStyle=OUT;g.stroke();ln(g,`M ${x-w} ${y-6+h/2} h ${w*2} M ${x-8} ${y-6} v ${h} M ${x+8} ${y-6} v ${h}`,OUT,2.5);return}
 if(kind==='smirk'&&talk===undefined){ln(g,`M ${x-18} ${y+4} Q ${x+4} ${y+10} ${x+24} ${y-8}`,OUT,5);return}
 _mouth(g,who,t,kind,talk)};

/* ===== head with sway, nod and extras ===== */
function headX(g,who,o,time){const t=o.turn||0,sway=(o.sway??0)+Math.sin(time*1.9+who.length)*.012;
 if(who==='siya'&&o.blush===undefined)o.blush=.4;
 g.save();
 const hb=hairBack,hf=hairFront;
 const skew=f=>function(q,w){q.save();q.translate(0,-150);q.transform(1,0,sway,1,0,0);q.translate(0,150);f(q,w);q.restore()};
 hairBack=skew(hb);hairFront=skew(hf);
 const w2=who==='dada'||who==='boss'||who==='siya'?who:who;
 head(g,w2,o);hairBack=hb;hairFront=hf;
 if(who==='dada'){dadaFace(g,t,o.talk)}
 if(o.star)for(const s of[-1,1]){const x=s*43+t*15;sparkle(g,x+4,8,15+3*Math.sin(time*14),1,'#fff')}
 if(o.tears)for(const s of[-1,1]){const x=s*48+t*15;g.save();g.globalAlpha=.9;sh(g,`M ${x-9} 30 C ${x-14} 70 ${x-6} 100 ${x-10} 128 L ${x+6} 128 C ${x+10} 100 ${x+2} 70 ${x+9} 30 Z`,'#aee2ff',3,'#4b86b8');const p=(time*1.4+s*.3)%1;ell(g,x,40+p*130,6,9,'#e6f7ff',2,'#4b86b8');g.restore()}
 if(o.vein){g.save();g.translate(72,-86);const k=1+.12*Math.sin(time*16);g.scale(k,k);ln(g,'M -16 -5 Q -5 -5 -5 -16 M 5 -16 Q 5 -5 16 -5 M 16 5 Q 5 5 5 16 M -5 16 Q -5 5 -16 5','#e0253c',7);g.restore()}
 g.restore()}

/* ===== body: legs, torso, arms (IK) ===== */
const LEG={aarav:['#2a2e45','#f1f3f7'],maa:[null,'#c4485a'],papa:['#45424f','#5a3a28'],siya:['#2c2547','#d9668b'],dada:['#d8ccb2','#7a5232'],boss:['#2a3040','#17141c']};
function legs(g,who,o){const[c,shoe]=LEG[who];const w=o.walk;
 if(who==='maa'||!c)return;
 for(const s of[-1,1]){const lift=w===undefined?0:Math.max(0,Math.sin(w+(s>0?Math.PI:0)));
  const ax=s*(88+lift*8),ay=1300-lift*90;
  limb(g,[[s*78,590],[s*(92+lift*26),950-lift*55],[ax,ay]],112,c,'rgba(0,0,0,.18)');
  sh(g,`M ${ax-50} ${ay-6} Q ${ax-64} ${ay+52} ${ax-34} ${ay+56} L ${ax+38} ${ay+56} Q ${ax+68} ${ay+50} ${ax+50} ${ay-6} Z`,shoe,7);ln(g,`M ${ax-54} ${ay+38} H ${ax+56}`,OUT,5)}}
function torso(g,who){const C=CH[who];
 if(who==='aarav'){sh(g,'M -112 160 C -108 98 -52 92 0 98 C 52 92 108 98 112 160 C 70 215 -70 215 -112 160 Z',C.topS);neck(g,'aarav');
  const b='M -54 138 C -112 148 -170 170 -184 236 L -160 624 L 160 624 L 184 236 C 170 170 112 148 54 138 C 30 176 -30 176 -54 138 Z';sh(g,b,C.top);
  g.save();g.clip(P(b));g.fillStyle=C.topS;g.fill(P('M 70 150 C 130 260 70 430 100 640 L 260 640 L 260 150 Z'));g.fillRect(-200,575,400,60);g.restore();
  ln(g,'M -54 138 C -30 190 30 190 54 138',OUT,6);ln(g,'M -150 575 H 150',OUT,5);ln(g,'M -26 172 C -30 230 -34 262 -28 300 M 26 172 C 30 220 36 250 34 286','#eef3fa',9);ell(g,-28,306,7,11,'#eef3fa',3);ell(g,34,292,7,11,'#eef3fa',3);ln(g,'M -92 560 L -66 468 L 66 468 L 92 560',OUT,4);return}
 if(who==='maa'){g.save();g.transform(1,0,0,1,0,0);maaBody(g,{});g.restore();
  sh(g,'M -172 1140 L -188 1345 Q 0 1372 188 1345 L 172 1140 Z',C.saree,6);g.fillStyle=C.border;g.fillRect(-184,1300,368,30);ln(g,'M -60 1150 L -68 1340 M 0 1150 V 1350 M 60 1150 L 68 1340',C.sareeS,9);
  for(const s of[-1,1])ell(g,s*62,1366,34,13,'#e0b07e',5);return}
 if(who==='papa'){neck(g,'papa');const b='M -58 138 C -128 150 -188 176 -198 242 L -172 626 L 172 626 L 198 242 C 188 176 128 150 58 138 Z';sh(g,b,C.top);
  g.save();g.clip(P(b));g.fillStyle=C.topS;g.fill(P('M 90 150 C 140 300 80 450 110 640 L 260 640 L 260 150 Z'));g.fillRect(-200,580,400,60);g.restore();
  sh(g,'M -58 138 L 0 278 L 58 138 L 34 132 L 0 160 L -34 132 Z',C.shirt,5);sh(g,'M -44 126 L -4 160 L -36 196 L -62 138 Z',C.shirt,5);sh(g,'M 44 126 L 4 160 L 36 196 L 62 138 Z',C.shirt,5);ln(g,'M -66 142 L 0 290 L 66 142',C.topS,11);ell(g,0,215,5,5,'#5b6c8c');return}
 neck(g,who==='siya'?'maa':who==='dada'?'papa':'papa');
 if(who==='siya'){const b='M -46 134 C -96 146 -142 170 -150 232 L -112 430 C -130 540 -165 660 -178 790 Q 0 822 178 790 C 165 660 130 540 112 430 L 150 232 C 142 170 96 146 46 134 C 24 180 -24 180 -46 134 Z';sh(g,b,C.top);
  g.save();g.clip(P(b));g.fillStyle=C.topS;g.fill(P('M 70 160 C 110 400 60 600 110 830 L 240 830 L 240 160 Z'));g.restore();ln(g,'M -46 134 C -24 182 24 182 46 134','#ffe9a8',8);ln(g,'M 0 178 V 380','#ffe9a8',6);for(const y of[215,265,315])ell(g,0,y,8,8,'#ffd23f',3);ln(g,'M -170 758 Q 0 788 170 758','#ffe9a8',9);return}
 if(who==='dada'){const b='M -58 138 C -124 150 -176 176 -188 244 L -190 920 Q 0 945 190 920 L 188 244 C 176 176 124 150 58 138 Z';sh(g,b,C.kurta);
  sh(g,'M -58 138 C -124 150 -176 176 -188 244 L -176 680 L -52 680 L -40 300 Z',C.top,6);sh(g,'M 58 138 C 124 150 176 176 188 244 L 176 680 L 52 680 L 40 300 Z',C.top,6);ln(g,'M 0 190 V 560','#b9a982',5);for(const y of[250,330,410])ell(g,0,y,8,8,'#8a6a2c',3);return}
 const b='M -58 138 C -128 150 -188 176 -200 242 L -170 626 L 170 626 L 200 242 C 188 176 128 150 58 138 Z';sh(g,b,CH.boss.top);
 sh(g,'M -56 134 L 0 330 L 56 134 L 0 158 Z','#f3f5fa',5);sh(g,'M -16 160 L 16 160 L 26 300 L 0 345 L -26 300 Z',CH.boss.tie,5);ln(g,'M -58 138 L -96 230 L 0 340 L 96 230 L 58 138',CH.boss.topS,9)}
const SH={aarav:150,maa:126,papa:164,siya:124,dada:155,boss:164};
const SLEEVE=w=>CH[w].slv?CH[w].slv:w==='maa'?[CH.maa.blouse,'#8d2038',56]:w==='siya'?[CH.siya.top,CH.siya.topS,54]:w==='dada'?[CH.dada.kurta,'#cbbc9b',66]:[CH[w].top,CH[w].topS,70];
/* hand target -> elbow (2-bone IK); elbow points outward and down */
function ik(sx,sy,tx,ty,side,l1=205,l2=195){let dx=tx-sx,dy=ty-sy,d=Math.hypot(dx,dy)||1;const md=l1+l2-2;if(d>md){tx=sx+dx*md/d;ty=sy+dy*md/d;dx=tx-sx;dy=ty-sy;d=md}d=Math.max(d,40);
 const a=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-a*a)),mx=sx+dx*a/d,my=sy+dy*a/d;
 const c1=[mx-dy*h/d,my+dx*h/d],c2=[mx+dy*h/d,my-dx*h/d];const sc=c=>c[0]*side+c[1]*.45;return[sc(c1)>sc(c2)?c1:c2,[tx,ty]]}
function handAt(g,who,x,y,ang,type,side){const C=CH[who].skin?CH[who]:CH.aarav;
 g.save();g.translate(x,y);g.rotate(ang-Math.PI/2);
 if(type==='point'){unionHand(g,[[0,0,0,28,54],[2,30,4,98,24],[-20,20,-18,40,22],[20,18,18,38,22],[24,0,40,24,22]],null,C.skin,C.skinS,6)}
 else{const open=type==='open';const pr=open?[[0,0,0,30,58],[-22,30,-32,70,20],[-6,34,-8,84,20],[10,34,13,82,20],[24,28,34,64,18],[side*22,4,side*50,32,22]]:[[0,0,0,26,58],[-18,28,-16,46,22],[0,30,2,50,22],[18,28,18,44,22],[side*24,6,side*30,30,22]];
  unionHand(g,pr,null,C.skin,C.skinS,6);ln(g,open?'M -15 36 L -21 58 M 2 38 L 2 62 M 18 34 L 24 55':'M -9 34 L -8 50 M 9 34 L 10 50',C.skinS,4)}
 g.restore()}
const POSE={down:[[-222,600,'f'],[222,600,'f']],relax:[[-215,590,'f'],[215,590,'f']],chest:[[-215,590,'f'],[55,370,'o']],both:[[-55,385,'f'],[55,385,'f']],
 flipL:[[-215,590,'f'],[165,330,'f']],toss:[[-215,590,'f'],[215,70,'o']],head:[[-118,-55,'o'],[118,-55,'o']],cheer:[[-260,-110,'f'],[260,-110,'f']],
 wave:[[-215,590,'f'],[285,40,'o']],point:[[-215,590,'f'],[420,230,'p']],pointL:[[-420,230,'p'],[215,590,'f']],phone:[[-215,590,'f'],[70,300,'f']],reach:[[-215,590,'f'],[390,260,'o']],
 crossed:[[95,355,'f'],[-95,375,'f']],shrug:[[-330,250,'o'],[330,250,'o']],clasp:[[-24,430,'f'],[24,430,'f']],think:[[-30,400,'f'],[52,160,'f']],hug:[[-330,235,'o'],[330,235,'o']],
 hips:[[-140,510,'f'],[140,510,'f']],fist:[[-215,590,'f'],[120,190,'f']],explain:[[-290,390,'o'],[215,590,'f']],hold:[[-60,330,'f'],[60,330,'f']],give:[[-215,590,'f'],[240,370,'o']]};
function poseAt(p){if(typeof p==='string')return POSE[p];const[a,b,k]=p,A=POSE[a],B=POSE[b],e=ease(k);return[0,1].map(i=>[lerp(A[i][0],B[i][0],e),lerp(A[i][1],B[i][1],e),(e>.5?B:A)[i][2]])}
function arms(g,who,pose,o,time){const[c,cs,w]=SLEEVE(who),P_=poseAt(pose);
 [-1,1].forEach((s,i)=>{let[tx,ty,hand]=P_[i];const sx=s*SH[who],sy=232;
  tx+=Math.sin(time*2.1+i*2)*5;ty+=Math.sin(time*2.6+i)*6;
  if(o.walk!==undefined&&ty>500){tx+=Math.sin(o.walk+(s>0?0:Math.PI))*26;ty-=Math.abs(Math.sin(o.walk))*30}
  if(o.wave&&s>0)tx+=Math.sin(time*13)*45;
  if(o.shake)tx+=Math.sin(time*40+i*3)*7;
  const[el,h]=ik(sx,sy,tx,ty,s);
  limb(g,[[sx,sy],el,h],w,c,cs);
  handAt(g,who,h[0],h[1],Math.atan2(h[1]-el[1],h[0]-el[0]),hand==='o'?'open':hand==='p'?'point':'fist',-s)})}

/* ===== the one rig used everywhere ===== */
function A(g,who,a,o={},time=0){
 const f=typeof o.face==='string'?FACE[o.face]:(o.face||FACE.neutral);
 const h=Object.assign({},f,o.head||{});
 if(o.gl)h.gl=o.gl;h.turn=o.turn||0;h.lx=(o.lx??f.lx)||0;h.ly=(o.ly??f.ly)||0;
 if(h.eye===undefined)h.eye=1;if(h.eye>.2)h.eye*=blink(time,who.length*.7);
 if(h.eye>.2){h.lx+=Math.sin(time*.9+who.length)*2}
 if(o.talk!==undefined)h.talk=o.talk;
 if(h.sweat)h.sweat=.25+((time*.6)%1)*.7;
 const br=breathe(time,who.length),walk=o.walk;
 g.save();g.translate(a.x,a.y+(walk!==undefined?-Math.abs(Math.sin(walk))*16*a.s:0));g.scale(a.s*(o.flip?-1:1),a.s);
 if(o.squash){g.translate(0,1340);g.scale(1+o.squash*.6,1-o.squash);g.translate(0,-1340)}
 if(o.lean){g.translate(0,620);g.rotate(o.lean);g.translate(0,-620)}
 if(o.full!==false)legs(g,who,o);
 g.save();g.translate(0,br*.5);
 if(who==='siya'){g.save();g.translate(0,100);g.rotate(o.tilt||0);g.translate(0,-100);const q=h.turn;hairBack(g,'siya');g.restore()}
 torso(g,who);
 g.save();g.translate(0,100+br*.6);g.rotate((o.tilt||0)+Math.sin(time*1.3+who.length)*.012);g.translate(0,-100+(o.nod||0));
 if(who==='siya'){const hb=hairBack;hairBack=()=>{};headX(g,who,h,time);hairBack=hb}else headX(g,who,h,time);
 g.restore();
 if(o.arms!==false)arms(g,who,o.pose||'down',o,time);
 if(o.hold)o.hold(g);
 g.restore();g.restore()}

/* ===== side view (running / walking), faces right ===== */
function sideAarav(g,x,y,s,ph,o={}){const C=CH.aarav,dir=o.dir||1,run=o.run??1;
 g.save();g.translate(x,y-Math.abs(Math.sin(ph))*34*run*s);g.scale(s*dir,s);
 const hip=[0,620];
 const leg=(p,col)=>{const fx=Math.cos(p)*(150+150*run),up=Math.max(0,Math.sin(p))*(70+180*run),f=[fx,1290-up];
  let dx=f[0]-hip[0],dy=f[1]-hip[1],d=Math.min(Math.hypot(dx,dy),718);const l=360,h=Math.sqrt(Math.max(0,l*l-d*d/4)),u=Math.hypot(dx,dy)||1;const foot=[hip[0]+dx/u*d,hip[1]+dy/u*d];
  const k=[(hip[0]+foot[0])/2+dy/u*h,(hip[1]+foot[1])/2-dx/u*h];
  limb(g,[hip,k,foot],106,col,'rgba(0,0,0,.18)');g.save();g.translate(...foot);g.rotate(Math.sin(p)*.35*run);sh(g,'M -46 -12 Q -56 46 -30 50 L 84 50 Q 116 40 96 14 Q 60 2 40 -14 Z','#f1f3f7',7);ln(g,'M -48 34 H 98',OUT,5);g.restore()};
 const arm=(p,col,colS)=>{const sh_=[14,245],a=Math.sin(p)*(.35+.75*run)+.1,el=[sh_[0]+Math.sin(a)*185,sh_[1]+Math.cos(a)*185],b=a+.5+1.0*run,h=[el[0]+Math.sin(b)*165,el[1]+Math.cos(b)*165];
  limb(g,[sh_,el,h],68,col,colS);handAt(g,'aarav',h[0],h[1],Math.atan2(h[1]-el[1],h[0]-el[0]),'fist',1)};
 const lean=.04+.2*run;
 leg(ph+Math.PI,'#1f2236');
 g.save();g.translate(0,620);g.rotate(lean);g.translate(0,-620);arm(ph,C.topS,'#163c66');
 sh(g,'M -108 150 C -160 130 -170 210 -110 235 Z',C.topS,6);
 sh(g,'M -28 60 L -34 150 L 40 150 L 36 70 Z',C.skin,6);
 sh(g,'M -44 134 C -108 150 -128 230 -118 330 L -100 630 L 108 630 L 112 300 C 118 205 90 148 44 134 C 20 165 -20 165 -44 134 Z',C.top,7);
 g.restore();
 leg(ph,'#2a2e45');
 g.save();g.translate(0,620);g.rotate(lean);g.translate(0,-620);
 /* profile head */
 const sway=Math.sin(ph*2)*.03+run*.05;
 const face='M -40 -110 C 30 -150 92 -110 96 -40 C 96 -14 92 -8 96 4 C 104 20 122 34 116 42 C 110 50 96 46 92 52 C 96 62 94 70 86 74 C 92 82 88 90 82 92 C 88 112 68 126 40 122 C 10 116 -10 98 -22 80 C -60 60 -80 20 -76 -30 Z';
 sh(g,face,C.skin,6);g.globalAlpha=.6;sh(g,'M 40 122 C 10 116 -10 98 -22 80 L -10 74 C 6 96 24 112 48 116 Z',C.skinS,0);g.globalAlpha=1;
 sh(g,'M -26 -6 C 2 -24 14 6 6 28 C -2 48 -26 40 -30 24 Z',C.skin,5);ln(g,'M -16 4 Q -2 8 -12 28',C.skinS,4);
 const shut=o.happy;if(shut)ln(g,'M 42 14 Q 58 0 74 12',OUT,7);else{sh(g,'M 44 4 Q 62 -12 76 -4 Q 80 22 66 30 Q 48 30 44 4 Z','#fffaf6',0);ell(g,66,10,10,17,C.iris[1],3,'#1a0b08');ell(g,68,8,5,9,'#12070a');ell(g,63,2,4,5,'#fff');ln(g,'M 40 2 Q 62 -18 80 -4',OUT,8)}
 ln(g,o.worry?'M 40 -34 Q 58 -34 84 -20':'M 42 -28 Q 62 -40 84 -30',OUT,9);
 if(o.open)sh(g,'M 92 68 Q 72 68 70 76 Q 76 94 88 86 Z','#5b1620',4);else ln(g,'M 88 76 Q 76 82 68 76',OUT,5);
 ell(g,50,48,20,10,'rgba(240,112,122,.35)');
 g.save();g.translate(0,-150);g.transform(1,0,sway,1,0,0);g.translate(0,150);
 sh(g,'M 100 -28 C 108 -116 52 -172 -20 -168 L -34 -198 C -56 -186 -68 -172 -76 -162 L -122 -174 C -114 -152 -118 -140 -126 -130 L -170 -114 C -148 -100 -140 -86 -140 -70 L -182 -32 C -152 -30 -140 -20 -132 -6 L -160 44 C -130 38 -112 42 -100 52 L -106 94 C -80 80 -62 66 -52 50 C -40 30 -38 0 -30 -22 C -22 -42 -6 -48 4 -50 L 18 -8 C 24 -36 32 -54 42 -66 L 60 -26 C 62 -50 66 -66 72 -76 Z',C.hair,6);
 ln(g,'M -96 -120 C -50 -160 24 -160 66 -124',C.hairH,12);ln(g,'M 0 -168 C -6 -200 22 -216 44 -206',C.hair,9);g.restore();
 arm(ph+Math.PI,C.top,C.topS);
 g.restore();g.restore()}

/* back view (over-the-shoulder shots) */
function backView(g,who,x,y,s,time){const C=CH[who];g.save();g.translate(x,y+breathe(time)*.6*s);g.scale(s,s);
 sh(g,'M -44 70 L -50 180 L 50 180 L 44 70 Z',C.skinS,6);
 sh(g,'M -60 150 C -130 160 -185 185 -200 250 L -220 900 L 220 900 L 200 250 C 185 185 130 160 60 150 C 30 172 -30 172 -60 150 Z',C.top,6);
 if(who==='aarav'){sh(g,'M -100 160 C -90 135 -40 130 0 134 C 40 130 90 135 100 160 C 80 250 40 285 0 290 C -40 285 -80 250 -100 160 Z',C.topS,6)}
 for(const q of[-1,1])ell(g,q*98,16,17,28,C.skin,5);
 if(who==='aarav'){hairBack(g,'aarav');ell(g,0,-22,103,122,C.hair);ln(g,'M -10 -135 C -60 -100 -75 -40 -66 30 M 12 -135 C 62 -100 76 -40 66 34 M 0 -132 C -12 -70 -10 0 -28 62',C.hairH,7);ln(g,'M 6 -172 C 2 -200 28 -218 50 -210',C.hair,9)}
 g.restore()}

/* bird's-eye view of a head and shoulders */
function topView(g,x,y,s,rot,arm){const C=CH.aarav;g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);
 ell(g,0,40,230,120,C.top,8);ell(g,0,75,120,66,C.topS,6);
 if(arm){limb(g,[[170,30],[250,-90],[190,-230]],70,C.top,C.topS);handAt(g,'aarav',190,-230,-2.2,'open',-1)}
 g.beginPath();for(let i=0;i<22;i++){const a=i/22*TAU,r=i%2?112:146+((i*7)%3)*10;g.lineTo(Math.cos(a)*r,Math.sin(a)*r*.95)}g.closePath();g.fillStyle=C.hair;g.fill();g.lineWidth=7;g.strokeStyle=OUT;g.stroke();
 ln(g,'M -10 -6 C -60 -20 -90 10 -100 50 M 0 -10 C 20 -66 62 -84 100 -68 M 6 0 C 56 6 80 40 82 78 M -8 -12 C -40 -60 -38 -88 -20 -108',C.hairH,9);ln(g,'M 4 -6 C 10 -36 34 -44 44 -30',C.hair,10);g.restore()}
