const W=1920,H=1080,TAU=Math.PI*2,OUT='#2a1822';
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), lerp=(a,b,t)=>a+(b-a)*t;
const ease=t=>{t=clamp(t);return t*t*(3-2*t)}, seg=(t,a,b)=>clamp((t-a)/(b-a));
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const P=d=>new Path2D(d);
function sh(g,d,fill,lw=6,stroke=OUT){const p=typeof d==='string'?P(d):d;if(fill){g.fillStyle=fill;g.fill(p)}if(lw){g.lineWidth=lw;g.strokeStyle=stroke;g.lineJoin='round';g.lineCap='round';g.stroke(p)}}
function ln(g,d,color=OUT,lw=5){g.strokeStyle=color;g.lineWidth=lw;g.lineCap='round';g.lineJoin='round';g.stroke(P(d))}
function ell(g,x,y,rx,ry,fill,lw=0,stroke=OUT,rot=0){g.beginPath();g.ellipse(x,y,Math.max(0,rx),Math.max(0,ry),rot,0,TAU);if(fill){g.fillStyle=fill;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=stroke;g.stroke()}}

/* ====== CHARACTER BIBLE: these values are used in EVERY scene ====== */
const CH={
 aarav:{skin:'#f6c9a4',skinS:'#dc9c80',hair:'#2b1b28',hairH:'#7a5376',iris:['#2b140d','#d58a34'],top:'#2e73bd',topS:'#20528d',pants:'#2a2e45'},
 maa:{skin:'#f3c29c',skinS:'#d89478',hair:'#241521',hairH:'#69435f',iris:['#25110b','#a9622c'],saree:'#1f8a70',sareeS:'#14634f',border:'#f4bd3a',blouse:'#b02f4c',f:1},
 siya:{skin:'#f7cbab',skinS:'#dd9b84',hair:'#5a2d24',hairH:'#c07a50',iris:['#1c2a20','#5fa873'],top:'#9a72d4',topS:'#7450ab',f:1},
 dada:{skin:'#dba57c',skinS:'#b87c57',hair:'#ece7df',hairH:'#bdb5ab',iris:['#241612','#6d5a45'],top:'#5d3a66',topS:'#432848',kurta:'#eaddc2'},
 boss:{skin:'#e3a883',skinS:'#bd7c5c',hair:'#2a222e',hairH:'#6c6478',iris:['#190d0a','#5b3a22'],top:'#3c4558',topS:'#2a3040',tie:'#c23b3b'},
 papa:{skin:'#e6b08a',skinS:'#c3835f',hair:'#251c21',hairH:'#8f8890',iris:['#1d0e0a','#7c4a26'],top:'#96593d',topS:'#6e3f2b',shirt:'#dbe7f7',pants:'#3c3a47'}
};

/* ---------- head ---------- */
function facePath(who,t){const c=t*12;
 if(who==='maa')return`M -94 -36 C -96 14 -88 52 -64 80 C -46 102 ${-22+c} 116 ${c} 117 C ${22+c} 116 46 102 64 80 C 88 52 96 14 94 -36 C 94 -108 55 -138 0 -138 C -55 -138 -94 -108 -94 -36 Z`;
 if(who==='papa')return`M -98 -40 C -100 20 -96 60 -78 86 C -60 112 ${-34+c} 126 ${c} 127 C ${34+c} 126 60 112 78 86 C 96 60 100 20 98 -40 C 98 -108 55 -138 0 -138 C -55 -138 -98 -108 -98 -40 Z`;
 return`M -96 -40 C -98 10 -92 45 -72 72 C -54 96 ${-24+c} 123 ${c} 125 C ${24+c} 123 54 96 72 72 C 92 45 98 10 96 -40 C 96 -110 55 -140 0 -140 C -55 -140 -96 -110 -96 -40 Z`}

function hairBack(g,who){const C=CH[who];
 if(who==='aarav')sh(g,'M -108 30 C -136 -40 -136 -120 -88 -150 L -118 -165 C -88 -170 -62 -176 -42 -172 L -54 -198 C -24 -186 -2 -184 14 -186 L 36 -207 C 46 -184 70 -174 88 -160 L 126 -166 C 112 -146 118 -134 122 -120 L 146 -98 C 128 -94 128 -74 127 -54 C 130 -16 120 14 106 50 L 97 12 C 93 34 87 50 76 62 L -76 62 C -87 46 -93 32 -97 12 L -108 50 Z',C.hair);
 else if(who==='maa'){ell(g,74,66,50,48,C.hair,6);ln(g,'M 62 40 C 100 42 112 70 96 92',C.hairH,7);
   for(let i=0;i<9;i++){const a=-1.0+i*0.3;ell(g,74+56*Math.cos(a),66+52*Math.sin(a),9,9,'#fffdf2',2,'#b9a98a')}
   sh(g,'M -112 42 C -130 -60 -100 -166 0 -166 C 100 -166 130 -60 112 42 C 108 78 90 92 72 90 L -72 90 C -90 92 -108 78 -112 42 Z',C.hair)}
 else sh(g,'M -104 -5 C -120 -90 -82 -163 4 -163 C 86 -163 120 -98 104 -5 L 96 -30 L -96 -30 Z',C.hair);
}
function hairFront(g,who){const C=CH[who];
 if(who==='aarav'){
  sh(g,'M -104 16 C -122 -60 -108 -136 -46 -159 C 10 -180 86 -162 107 -105 C 119 -70 113 -28 104 14 L 93 -42 L 81 -6 C 75 -34 68 -55 58 -72 L 41 -22 C 35 -48 27 -65 16 -78 C 12 -56 2 -36 -10 -20 C -12 -45 -11 -63 -5 -82 C -28 -62 -44 -42 -55 -19 C -55 -40 -52 -57 -47 -70 C -66 -54 -78 -34 -85 -8 L -90 -48 Z',C.hair);
  g.globalAlpha=.85;sh(g,'M -80 -112 C -42 -143 32 -148 84 -118 L 72 -104 L 60 -119 L 47 -99 L 31 -123 L 13 -101 L -4 -127 L -22 -103 L -39 -123 L -53 -97 L -63 -113 L -77 -94 Z',C.hairH,0);g.globalAlpha=1;
  ln(g,'M 30 -150 C 55 -130 70 -100 76 -70',OUT,3);ln(g,'M -40 -145 C -65 -122 -78 -95 -82 -65',OUT,3);
  ln(g,'M 6 -178 C 2 -205 28 -222 50 -214',C.hair,9);
 } else if(who==='maa'){
  sh(g,'M -2 -110 C -32 -98 -70 -70 -81 -20 C -87 8 -86 34 -95 62 C -112 26 -118 -48 -101 -96 C -80 -146 -40 -159 0 -159 C 40 -159 80 -146 101 -96 C 118 -48 112 26 95 62 C 86 34 87 8 81 -20 C 70 -70 32 -98 2 -110 Z',C.hair);
  ln(g,'M -12 -140 C -52 -128 -88 -84 -92 -30',C.hairH,8);ln(g,'M 14 -140 C 54 -128 88 -84 92 -30',C.hairH,8);
  ln(g,'M 0 -152 L 0 -116','#d4233c',7);
 } else {
  sh(g,'M -101 -26 C -110 -100 -70 -156 0 -158 C 70 -160 113 -110 101 -26 L 92 -62 C 82 -88 62 -99 40 -101 C 10 -103 -18 -92 -42 -104 C -46 -100 -49 -98 -52 -105 C -72 -93 -88 -70 -93 -42 Z',C.hair);
  ln(g,'M -50 -108 C -30 -138 20 -146 60 -126',C.hairH,6);
  ln(g,'M -97 -55 L -93 -28 M -88 -72 L -86 -52 M 97 -55 L 93 -28 M 88 -72 L 86 -52',C.hairH,6);
 }
}
function eye(g,who,side,x,y,w,h,o){const C=CH[who];const op=o.eye;
 const s=side, X=v=>x+v*s;
 if(op<0.18){ln(g,`M ${X(-w/2)} ${y} Q ${x} ${y+(o.happy?-14:12)} ${X(w/2)} ${y-2}`,OUT,7);return}
 const H=h*op;
 const p=P(`M ${X(-w/2)} ${y-H*.08} C ${X(-w*.34)} ${y-H*.62} ${X(w*.28)} ${y-H*.68} ${X(w/2)} ${y-H*.26} C ${X(w*.44)} ${y+H*.36} ${X(w*.18)} ${y+H*.52} ${X(-w*.04)} ${y+H*.52} C ${X(-w*.3)} ${y+H*.5} ${X(-w*.44)} ${y+H*.3} ${X(-w/2)} ${y-H*.08} Z`);
 g.save();g.clip(p);g.fillStyle='#fffaf6';g.fillRect(x-w,y-h,w*2,h*2);
 g.fillStyle='rgba(120,130,185,.35)';g.fillRect(x-w,y-h,w*2,h-H*.22);
 const k=o.iris||1, ix=x+(o.lx||0), iy=y+(o.ly||0)+1, rx=w*.29*k, ry=h*.52*k;
 const gr=g.createLinearGradient(0,iy-ry,0,iy+ry);gr.addColorStop(0,C.iris[0]);gr.addColorStop(.45,C.iris[0]);gr.addColorStop(1,C.iris[1]);
 ell(g,ix,iy,rx,ry,gr,3.5,'#1a0b08');
 ell(g,ix,iy,rx*.46,ry*.46,'#12070a');
 ell(g,ix-rx*.4,iy-ry*.42,w*.1*k,h*.13*k,'#fff');
 ell(g,ix+rx*.42,iy+ry*.42,w*.05,h*.06,'rgba(255,255,255,.9)');
 g.restore();
 ln(g,`M ${X(-w/2-1)} ${y-H*.1} C ${X(-w*.34)} ${y-H*.66} ${X(w*.28)} ${y-H*.72} ${X(w/2+2)} ${y-H*.26}`,OUT,C.f?9:8);
 if(C.f)ln(g,`M ${X(w/2)} ${y-H*.28} L ${X(w/2+11)} ${y-H*.46} M ${X(w/2-4)} ${y-H*.12} L ${X(w/2+9)} ${y-H*.18}`,OUT,5);
 else ln(g,`M ${X(w/2)} ${y-H*.3} L ${X(w/2+7)} ${y-H*.36}`,OUT,6);
 ln(g,`M ${X(-w*.1)} ${y+H*.56} Q ${X(w*.14)} ${y+H*.57} ${X(w*.34)} ${y+H*.4}`,OUT,2.5);
}
function brows(g,who,t,kind){const C=CH[who];
 const lw=C.f?5:who==='papa'?11:who==='dada'?15:who==='boss'?12:9;
 for(const s of[-1,1]){let inn=0,out=0;
  if(kind==='worried'){inn=-17;out=3}else if(kind==='shock'){inn=-19;out=-14}else if(kind==='confused'){if(s<0){inn=-19;out=-20}else{inn=6;out=-2}}else if(kind==='soft'){inn=-4;out=-2}else if(kind==='tense'){inn=8;out=-9}
  const cx=s*42+t*14, y=who==='papa'?-24:-31;
  ln(g,`M ${cx-s*24} ${y+inn} Q ${cx} ${y-9+(inn+out)/2} ${cx+s*27} ${y+2+out}`,who==='papa'?C.hair:who==='dada'?'#f4f0ea':OUT,lw)}
}
function mouth(g,who,t,kind,talk){const x=t*20,y=who==='papa'?88:81;
 const dark='#5b1620',lip=CH[who].f?'#c4485a':OUT;
 /* worried mouths: corners turned down so panic never reads as a smile */
 if(kind==='worry'){const h=talk!==undefined?6+20*talk:9,w=19;
  const p=P(`M ${x-w} ${y+9} Q ${x-8} ${y-7} ${x} ${y-4} Q ${x+8} ${y-7} ${x+w} ${y+9} Q ${x+8} ${y+h} ${x} ${y+h-2} Q ${x-8} ${y+h} ${x-w} ${y+9} Z`);
  sh(g,p,dark,0);sh(g,p,null,4.5,lip);return}
 if(talk!==undefined&&talk>.1){const h=5+22*talk,w=15+8*talk;
  const p=P(`M ${x-w} ${y-3} Q ${x} ${y-8} ${x+w} ${y-3} Q ${x+w*.6} ${y+h} ${x} ${y+h} Q ${x-w*.6} ${y+h} ${x-w} ${y-3} Z`);
  sh(g,p,dark,0);g.save();g.clip(p);ell(g,x,y+h,w*.7,h*.45,'#e0686e');g.restore();sh(g,p,null,4.5,lip);return}
 if(kind==='smile'){ln(g,`M ${x-22} ${y-3} Q ${x} ${y+15} ${x+22} ${y-3}`,lip,CH[who].f?7:5)}
 else if(kind==='open'){const p=P(`M ${x-22} ${y-4} Q ${x} ${y-13} ${x+22} ${y-4} Q ${x+18} ${y+30} ${x} ${y+31} Q ${x-18} ${y+30} ${x-22} ${y-4} Z`);sh(g,p,dark,0);g.save();g.clip(p);g.fillStyle='#fff';g.fillRect(x-30,y-16,60,14);ell(g,x,y+32,17,12,'#e0686e');g.restore();sh(g,p,null,5,lip)}
 else if(kind==='o'){ell(g,x,y+4,11,14,dark,4.5,lip)}
 else if(kind==='frown'){ln(g,`M ${x-17} ${y+8} Q ${x} ${y-5} ${x+17} ${y+8}`,lip,5)}
 else ln(g,`M ${x-15} ${y+2} Q ${x} ${y+5} ${x+15} ${y+2}`,lip,CH[who].f?7:5);
}
/* head centred on face; o:{turn,eye,brow,mouth,talk,lx,ly,iris,sweat,shade,happy,blush} */
function head(g,who,o={}){const C=CH[who],t=o.turn||0;o=Object.assign({eye:1},o);
 hairBack(g,who);
 for(const s of[-1,1]){if(s*t>.5)continue;const ex=s*97;
  sh(g,`M ${ex-s*6} -6 C ${ex+s*24} -18 ${ex+s*26} 28 ${ex+s*10} 40 C ${ex+s*2} 48 ${ex-s*6} 40 ${ex-s*8} 30 Z`,C.skin,5);ln(g,`M ${ex+s*2} 4 Q ${ex+s*14} 10 ${ex+s*5} 28`,C.skinS,4)}
 const fp=P(facePath(who,t));sh(g,fp,C.skin,0);
 g.save();g.clip(fp);
 g.fillStyle=C.skinS;g.globalAlpha=.75;
 g.fill(P(who==='aarav'?'M -120 -160 L 120 -160 L 120 -30 L 84 8 L 66 -38 L 46 0 L 26 -44 L -8 2 L -20 -40 L -56 2 L -62 -40 L -90 12 L -120 -30 Z'
   :who==='maa'?'M -120 -160 L 120 -160 L 120 20 L 90 20 C 80 -50 40 -90 0 -100 C -40 -90 -80 -50 -90 20 L -120 20 Z':'M -120 -160 L 120 -160 L 120 -50 C 40 -96 -40 -76 -120 -50 Z'));
 g.globalAlpha=.55;const d=t>0?-1:1;g.fill(P(`M ${d*130} -60 L ${d*86} -40 C ${d*90} 30 ${d*66} 72 ${d*30} 108 L ${d*130} 140 Z`));
 g.globalAlpha=1;
 if(o.shade){const gr=g.createLinearGradient(0,-120,0,50);gr.addColorStop(0,'rgba(40,20,80,.75)');gr.addColorStop(1,'rgba(40,20,80,0)');g.fillStyle=gr;g.fillRect(-130,-160,260,230)}
 g.restore();sh(g,fp,null,6);
 const bl=o.blush??(who==='maa'?.45:who==='aarav'?.25:0);
 if(bl){g.globalAlpha=bl;ell(g,-58+t*10,48,23,11,'#f0707a');ell(g,58+t*10,48,23,11,'#f0707a');g.globalAlpha=bl*1.4;for(const s of[-1,1])ln(g,`M ${s*48+t*10} 52 l 7 -10 M ${s*60+t*10} 54 l 7 -10`,'#d9525f',2.5);g.globalAlpha=1}
 const ew=who==='papa'?39:who==='dada'?36:who==='boss'?40:C.f?47:48, eh=who==='papa'?30:who==='dada'?24:who==='boss'?30:C.f?40:42;
 for(const s of[-1,1]){const narrow=(s*t>0)?1-.2*Math.abs(t):1;eye(g,who,s,s*43+t*15,14,ew*narrow,eh,o)}
 const nx=t*25;ln(g,`M ${nx+1} 45 L ${nx+(t<0?-7:7)} 55 L ${nx-1} 58`,OUT,3.5);
 mouth(g,who,t,o.mouth||'flat',o.talk);
 if(who==='papa'){sh(g,`M ${t*20-38} 80 C ${t*20-24} 62 ${t*20-8} 64 ${t*20} 70 C ${t*20+8} 64 ${t*20+24} 62 ${t*20+38} 80 C ${t*20+20} 76 ${t*20+8} 79 ${t*20} 77 C ${t*20-8} 79 ${t*20-20} 76 ${t*20-38} 80 Z`,C.hair,3);
  for(const s of[-1,1]){const x=s*43+t*15;g.beginPath();g.roundRect(x-32,-10,64,46,13);g.fillStyle='rgba(180,220,255,.13)';g.fill();g.lineWidth=6;g.strokeStyle='#1c1a24';g.stroke();ln(g,`M ${x-18} 0 L ${x-6} -5`,'rgba(255,255,255,.85)',4)}
  ln(g,`M ${t*15-11} 3 Q ${t*15} -4 ${t*15+11} 3`,'#1c1a24',6);ln(g,`M ${t*15-75} 4 L -98 0 M ${t*15+75} 4 L 98 0`,'#1c1a24',5)}
 if(who==='maa'){ell(g,t*15,-36,8,8,'#d4233c',2,'#7a0d1f');
  for(const s of[-1,1]){if(s*t>.5)continue;ell(g,s*103,44,6,6,'#ffd45a',3);sh(g,`M ${s*103-12} 66 Q ${s*103} 40 ${s*103+12} 66 Z`,'#ffd45a',3);ell(g,s*103,71,4,4,'#fff3b0',2)}}
 hairFront(g,who);
 if(who!=='papa'){g.globalAlpha=who==='aarav'?.8:1;brows(g,who,t,o.brow);g.globalAlpha=1}else brows(g,who,t,o.brow);
 if(o.sweat){const y=-45+o.sweat*40;sh(g,`M 80 ${y-26} C 96 ${y-6} 100 ${y+8} 90 ${y+16} C 80 ${y+24} 68 ${y+14} 70 ${y+2} C 72 ${y-8} 76 ${y-14} 80 ${y-26} Z`,'#bfe8ff',4,'#3b6f9e')}
}

/* ---------- limbs & hands ---------- */
function limb(g,pts,w,col,shade){const p=new Path2D();p.moveTo(...pts[0]);if(pts.length===3)p.quadraticCurveTo(...pts[1],...pts[2]);else pts.slice(1).forEach(q=>p.lineTo(...q));
 g.lineCap='round';g.lineJoin='round';g.strokeStyle=OUT;g.lineWidth=w+12;g.stroke(p);g.strokeStyle=col;g.lineWidth=w;g.stroke(p);
 if(shade){g.save();g.translate(w*.16,w*.12);g.strokeStyle=shade;g.lineWidth=w*.42;g.stroke(p);g.restore()}}
/* union-outline hand: parts = [x1,y1,x2,y2,width] capsules */
function unionHand(g,parts,extra,skin,skinS,lw=10){
 g.lineCap='round';
 const seg1=p=>{g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(p[2],p[3]);g.stroke()};
 g.strokeStyle=OUT;parts.forEach(p=>{g.lineWidth=p[4]+lw*2;seg1(p)});if(extra){g.lineWidth=lw*2;g.lineJoin='round';g.stroke(extra)}
 g.strokeStyle=skin;parts.forEach(p=>{g.lineWidth=p[4];seg1(p)});if(extra){g.fillStyle=skin;g.fill(extra)}
}
function smallHand(g,who,x,y,a,open){const C=CH[who];g.save();g.translate(x,y);g.rotate(a);
 const pr=open?[[0,0,0,30,58],[-22,30,-32,68,20],[-6,34,-8,80,20],[10,34,13,78,20],[24,28,34,62,18],[22,4,46,30,22]]:[[0,0,0,26,58],[-18,28,-16,46,22],[0,30,2,50,22],[18,28,18,44,22],[24,6,30,30,22]];
 unionHand(g,pr,null,C.skin,C.skinS,6);
 ln(g,open?'M -15 36 L -20 56 M 2 38 L 2 60 M 18 34 L 23 54':'M -9 34 L -8 50 M 9 34 L 10 50',C.skinS,4);g.restore()}

/* ---------- bodies (origin = face centre) ---------- */
function neck(g,who){const C=CH[who],w=who==='maa'?27:who==='papa'?40:33;
 sh(g,`M ${-w} 70 L ${-w-3} 160 Q 0 185 ${w+3} 160 L ${w} 70 Z`,C.skin,6);
 g.save();g.clip(P(`M ${-w} 70 L ${-w-3} 160 L ${w+3} 160 L ${w} 70 Z`));ell(g,0,92,w+22,42,C.skinS);g.restore()}
function aaravBody(g,o){const C=CH.aarav;
 sh(g,'M -112 160 C -108 98 -52 92 0 98 C 52 92 108 98 112 160 C 70 215 -70 215 -112 160 Z',C.topS);
 neck(g,'aarav');
 const b='M -54 138 C -112 148 -170 170 -186 236 L -206 620 L 206 620 L 186 236 C 170 170 112 148 54 138 C 30 176 -30 176 -54 138 Z';sh(g,b,C.top);
 g.save();g.clip(P(b));g.fillStyle=C.topS;g.fill(P('M 70 150 C 130 260 90 430 130 640 L 260 640 L 260 150 Z'));g.fill(P('M -200 330 C -160 350 -140 420 -150 520 L -220 520 Z'));g.restore();
 ln(g,'M -54 138 C -30 190 30 190 54 138',OUT,6);ln(g,'M -26 172 C -30 230 -34 262 -28 300 M 26 172 C 30 220 36 250 34 286','#eef3fa',9);
 ell(g,-28,306,7,11,'#eef3fa',3);ell(g,34,292,7,11,'#eef3fa',3);
 
}
function maaBody(g,o){const C=CH.maa;neck(g,'maa');
 const b='M -46 134 C -92 146 -136 168 -146 228 L -122 420 C -150 520 -168 820 -180 1150 L 180 1150 C 168 820 150 520 122 420 L 146 228 C 136 168 92 146 46 134 C 24 178 -24 178 -46 134 Z';sh(g,b,C.saree);
 g.save();g.clip(P(b));sh(g,'M -160 150 L 160 150 L 140 405 L -140 405 Z',C.blouse,0);
 g.fillStyle=C.sareeS;g.fill(P('M 66 420 C 90 700 100 900 120 1160 L 220 1160 L 220 420 Z'));
 ln(g,'M -30 450 C -44 700 -56 900 -62 1150 M 6 455 C 0 720 -4 930 -2 1150 M 40 450 C 46 700 54 900 62 1150',C.sareeS,9);
 g.fillStyle=C.border;g.fillRect(-220,1092,440,30);g.fillRect(-220,402,440,22);g.restore();
 const pl='M 48 132 C 112 146 148 176 150 238 C 90 330 -10 410 -122 448 L -128 368 C -55 320 14 236 48 132 Z';sh(g,pl,C.saree);
 ln(g,'M 150 238 C 90 330 -10 410 -122 448',C.border,13);ln(g,'M 48 132 C 14 236 -55 320 -128 368',C.border,13);
 ln(g,'M 92 170 C 60 260 -20 350 -112 398',C.sareeS,8);
 ln(g,'M -46 134 C -24 180 24 180 46 134','#ffd45a',7);ell(g,0,184,9,11,'#ffd45a',3);
}
function papaBody(g,o){const C=CH.papa;neck(g,'papa');
 const b='M -58 138 C -128 150 -188 176 -200 242 L -214 620 L 214 620 L 200 242 C 188 176 128 150 58 138 Z';sh(g,b,C.top);
 g.save();g.clip(P(b));g.fillStyle=C.topS;g.fill(P('M 90 150 C 140 300 100 450 140 640 L 260 640 L 260 150 Z'));g.restore();
 sh(g,'M -58 138 L 0 278 L 58 138 L 34 132 L 0 160 L -34 132 Z',C.shirt,5);
 sh(g,'M -44 126 L -4 160 L -36 196 L -62 138 Z',C.shirt,5);sh(g,'M 44 126 L 4 160 L 36 196 L 62 138 Z',C.shirt,5);
 ln(g,'M -66 142 L 0 290 L 66 142',C.topS,11);ell(g,0,215,5,5,'#5b6c8c');
}
const BODY={aarav:aaravBody,maa:maaBody,papa:papaBody};
function person(g,who,x,y,s,o={}){g.save();g.translate(x,y+(o.bob||0));g.scale(s,s);if(o.lean)g.rotate(o.lean);
 BODY[who](g,o);
 g.save();g.translate(0,100);g.rotate(o.tilt||0);g.translate(0,-100);head(g,who,o);g.restore();
 if(o.arms)o.arms(g);g.restore()}
