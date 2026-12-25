/* ===== v2: better back view, top view, walk, grabbing hand, hugs ===== */
backView=function(g,who,x,y,s,time){const C=CH[who];g.save();g.translate(x,y+breathe(time)*.6*s);g.scale(s,s);
 for(const q of[-1,1])unionHand(g,[[q*170,255,q*222,440,92],[q*222,440,q*228,700,76]],null,C.top,C.topS,6);
 const torso_='M -66 140 C -128 154 -196 182 -208 262 L -186 900 L 186 900 L 208 262 C 196 182 128 154 66 140 C 34 166 -34 166 -66 140 Z';
 sh(g,torso_,C.top,7);g.save();g.clip(P(torso_));g.fillStyle=C.topS;g.fill(P('M 66 150 C 140 320 70 560 110 900 L 260 900 L 260 150 Z'));g.restore();
 ln(g,'M -168 300 C -150 420 -150 520 -158 640 M 168 300 C 150 420 150 520 158 640',OUT,4);
 /* neck */
 sh(g,'M -46 30 C -46 90 -56 130 -66 150 C -30 174 30 174 66 150 C 56 130 46 90 46 30 Z',C.skin,6);
 g.save();g.globalAlpha=.75;sh(g,'M -46 40 C -20 92 20 92 46 40 L 46 78 C 20 112 -20 112 -46 78 Z',C.skinS,0);g.restore();
 /* hood lying on the back */
 sh(g,'M -92 140 C -112 200 -86 292 0 318 C 86 292 112 200 92 140 C 60 184 -60 184 -92 140 Z',C.topS,7);
 ln(g,'M -58 186 C -30 232 30 232 58 186 M 0 232 V 312','#163c66',6);
 /* ears */
 for(const q of[-1,1]){g.save();g.translate(q*100,8);g.rotate(q*.12);ell(g,q*6,0,23,33,C.skin,6);ln(g,`M ${q*4} -18 C ${q*20} -12 ${q*20} 8 ${q*6} 16`,C.skinS,6);g.restore()}
 /* hair */
 const hair='M -58 66 L -76 38 L -92 50 L -92 2 L -104 -16 L -128 -12 L -108 -46 L -138 -64 L -108 -84 L -124 -118 L -90 -118 L -86 -154 L -52 -142 L -30 -176 L -2 -148 L 28 -176 L 42 -146 L 80 -154 L 82 -122 L 118 -114 L 104 -84 L 134 -58 L 108 -44 L 126 -10 L 102 -16 L 90 2 L 92 50 L 76 38 L 58 66 L 38 50 L 18 80 L -2 54 L -24 78 L -40 50 Z';
 sh(g,hair,C.hair,7);g.save();g.clip(P(hair));g.fillStyle='rgba(8,4,16,.34)';g.fill(P('M 30 -170 C 90 -90 100 0 60 90 L 160 90 L 160 -200 Z'));g.restore();
 ln(g,'M -8 -128 C -52 -104 -74 -56 -70 -4 M 6 -130 C 44 -112 70 -80 80 -36 M -2 -120 C -18 -70 -20 -20 -40 24 M 4 -122 C 14 -80 22 -40 14 6',C.hairH,8);
 ln(g,'M 4 -168 C 0 -198 28 -216 52 -204',C.hair,10);
 g.restore()};

topView=function(g,x,y,s,rot,arm){const C=CH.aarav;g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);
 for(const q of[-1,1])if(!(arm&&q>0))unionHand(g,[[q*178,40,q*232,-30,92],[q*232,-30,q*214,-112,74]],null,C.top,C.topS,7);
 for(const q of[-1,1])if(!(arm&&q>0))ell(g,q*212,-142,30,36,C.skin,6);
 ell(g,0,50,232,116,C.top,8);ell(g,0,100,128,62,C.topS,6);ln(g,'M -60 82 Q 0 130 60 82',OUT,5);
 if(arm){unionHand(g,[[170,30,262,-70,92],[262,-70,196,-216,74]],null,C.top,C.topS,7);handAt(g,'aarav',196,-216,-2.2,'open',-1)}
 /* ears peeking past the hair */
 for(const q of[-1,1]){ell(g,q*130,-14,24,32,C.skin,6);ln(g,`M ${q*130} -28 q ${q*12} 14 0 28`,C.skinS,5)}
 g.beginPath();for(let i=0;i<22;i++){const a=i/22*TAU,r=i%2?110:140+((i*7)%3)*10;g.lineTo(Math.cos(a)*r,Math.sin(a)*r*.95)}g.closePath();g.fillStyle=C.hair;g.fill();g.lineWidth=7;g.strokeStyle=OUT;g.stroke();
 ln(g,'M -10 -6 C -60 -20 -90 10 -100 50 M 0 -10 C 20 -66 62 -84 100 -68 M 6 0 C 56 6 80 40 82 78 M -8 -12 C -40 -60 -38 -88 -20 -108',C.hairH,9);ln(g,'M 4 -6 C 10 -36 34 -44 44 -30',C.hair,10);g.restore()};

/* side view with a real walk/run cycle: planted stance foot, lifted swing foot, bending knees */
sideAarav=function(g,x,y,s,ph,o={}){const C=CH.aarav,dir=o.dir||1,run=clamp(o.run??1);
 const u0=((ph/TAU)%1+1)%1,duty=lerp(.6,.42,run),stride=lerp(330,520,run),lift=lerp(90,250,run);
 const bob=(Math.abs(Math.sin(u0*TAU))*lerp(20,44,run))*s;
 g.save();g.translate(x,y-bob);g.scale(s*dir,s);
 const hip=[0,628+bob/s*.0];
 const foot=u=>{u=((u%1)+1)%1;if(u<duty){const w=u/duty;return{x:stride*(.5-w),y:0,a:lerp(-.22,.42,w*w)}}
  const w=(u-duty)/(1-duty);return{x:stride*(-.5+ease(w)),y:Math.sin(Math.PI*w)*lift,a:lerp(.55,-.22,ease(w))}};
 const leg=(u,col)=>{const f=foot(u),fx=f.x,fy=1290-f.y+bob/s;let dx=fx-hip[0],dy=fy-hip[1],d=Math.hypot(dx,dy)||1;const l=346;d=Math.min(d,2*l-3);const n=Math.hypot(dx,dy);dx/=n;dy/=n;
  const ft=[hip[0]+dx*d,hip[1]+dy*d],h=Math.sqrt(Math.max(0,l*l-d*d/4)),k=[hip[0]+dx*d/2+dy*h,hip[1]+dy*d/2-dx*h];
  unionHand(g,[[hip[0],hip[1],k[0],k[1],112],[k[0],k[1],ft[0],ft[1],86]],null,col,col,6);
  g.save();g.translate(...ft);g.rotate(f.a);sh(g,'M -48 -20 Q -60 44 -34 50 L 86 50 Q 120 42 100 14 Q 66 -2 40 -20 Z','#f1f3f7',7);ln(g,'M -50 32 H 102',OUT,5);g.restore()};
 const arm=(u,col,colS)=>{const sh_=[10,248],sw=Math.cos(u*TAU)*lerp(.48,1.05,run),a=-sw,el=[sh_[0]+Math.sin(a)*182,sh_[1]+Math.cos(a)*182],b=a+lerp(.22,1.5,run)+Math.max(0,a)*.5,h=[el[0]+Math.sin(b)*160,el[1]+Math.cos(b)*160];
  unionHand(g,[[sh_[0],sh_[1],el[0],el[1],74],[el[0],el[1],h[0],h[1],60]],null,col,colS,6);handAt(g,'aarav',h[0],h[1],Math.atan2(h[1]-el[1],h[0]-el[0]),'fist',1)};
 const lean=.03+.22*run,sway=Math.sin(u0*TAU*2)*.012;
 const upper=fn=>{g.save();g.translate(0,628);g.rotate(lean+sway);g.translate(0,-628);fn();g.restore()};
 upper(()=>arm(u0+.5,C.topS,'#163c66'));
 leg(u0+.5,'#1f2236');
 upper(()=>{sh(g,'M -96 146 C -138 148 -140 224 -102 242 Z',C.topS,7);sh(g,'M -30 60 L -36 150 L 42 150 L 38 70 Z',C.skin,6)});
 leg(u0,'#2a2e45');
 upper(()=>{sh(g,'M -44 134 C -106 150 -124 232 -112 340 C -104 440 -108 560 -96 662 Q 8 690 110 662 L 104 470 C 100 420 120 360 116 290 C 112 196 92 148 44 134 C 20 165 -20 165 -44 134 Z',C.top,7);
  ln(g,'M -96 620 Q 8 646 108 620 M 20 470 Q 66 500 100 472',OUT,4);ln(g,'M 36 160 C 52 210 50 250 56 292','#eef3fa',8);
  /* profile head */
  const face='M -40 -110 C 30 -150 92 -110 96 -40 C 96 -14 92 -8 96 4 C 104 20 122 34 116 42 C 110 50 96 46 92 52 C 96 62 94 70 86 74 C 92 82 88 90 82 92 C 88 112 68 126 40 122 C 10 116 -10 98 -22 80 C -60 60 -80 20 -76 -30 Z';
  sh(g,face,C.skin,6);g.globalAlpha=.6;sh(g,'M 40 122 C 10 116 -10 98 -22 80 L -10 74 C 6 96 24 112 48 116 Z',C.skinS,0);g.globalAlpha=1;
  sh(g,'M -26 -6 C 2 -24 14 6 6 28 C -2 48 -26 40 -30 24 Z',C.skin,5);ln(g,'M -16 4 Q -2 8 -12 28',C.skinS,4);
  if(o.happy)ln(g,'M 42 14 Q 58 0 74 12',OUT,7);else{sh(g,'M 44 4 Q 62 -12 76 -4 Q 80 22 66 30 Q 48 30 44 4 Z','#fffaf6',0);ell(g,66,10,10,17,C.iris[1],3,'#1a0b08');ell(g,68,8,5,9,'#12070a');ell(g,63,2,4,5,'#fff');ln(g,'M 40 2 Q 62 -18 80 -4',OUT,8)}
  ln(g,o.worry?'M 40 -34 Q 58 -34 84 -20':'M 42 -28 Q 62 -40 84 -30',OUT,9);
  if(o.open)sh(g,'M 92 68 Q 72 68 70 76 Q 76 94 88 86 Z','#5b1620',4);else ln(g,'M 88 76 Q 76 82 68 76',OUT,5);
  ell(g,50,48,20,10,'rgba(240,112,122,.35)');
  g.save();g.translate(0,-150);g.transform(1,0,Math.sin(ph*2)*.03+run*.06,1,0,0);g.translate(0,150);
  sh(g,'M 100 -28 C 108 -116 52 -172 -20 -168 L -34 -198 C -56 -186 -68 -172 -76 -162 L -122 -174 C -114 -152 -118 -140 -126 -130 L -170 -114 C -148 -100 -140 -86 -140 -70 L -182 -32 C -152 -30 -140 -20 -132 -6 L -160 44 C -130 38 -112 42 -100 52 L -106 94 C -80 80 -62 66 -52 50 C -40 30 -38 0 -30 -22 C -22 -42 -6 -48 4 -50 L 18 -8 C 24 -36 32 -54 42 -66 L 60 -26 C 62 -50 66 -66 72 -76 Z',C.hair,6);
  ln(g,'M -96 -120 C -50 -160 24 -160 66 -124',C.hairH,12);ln(g,'M 0 -168 C -6 -200 22 -216 44 -206',C.hair,9);g.restore();
  arm(u0,C.top,C.topS)});
 g.restore()};

/* side view of a hand closing on the coin: c = 0 open .. 1 closed. Palm centre at (0,0), arm leaves to lower right */
function grabHand(g,x,y,s,c,o={}){const C=CH.aarav;g.save();g.translate(x,y);g.rotate(o.rot||0);g.scale(s,s);
 const chain=(x0,y0,parts,col,colS)=>{let px=x0,py=y0;const caps=[];for(const[ang,len,w]of parts){const nx=px+Math.cos(ang)*len,ny=py+Math.sin(ang)*len;caps.push([px,py,nx,ny,w]);px=nx;py=ny}unionHand(g,caps,null,col,colS,8);
  for(let i=1;i<caps.length;i++){const[ax,ay,bx,by,w]=caps[i],a=Math.atan2(by-ay,bx-ax)+Math.PI/2;ln(g,`M ${ax+Math.cos(a)*w*.22} ${ay+Math.sin(a)*w*.22} L ${ax-Math.cos(a)*w*.22} ${ay-Math.sin(a)*w*.22}`,C.skinS,6)}
  return[px,py]};
 const finger=(dx,dy,off,col)=>{const a1=lerp(-2.45,-2.86,c)+off,a2=a1-lerp(.12,1.12,c),a3=a2-lerp(.1,1.05,c);const tip=chain(60+dx,-84+dy,[[a1,128,78],[a2,100,68],[a3,80,58]],col,col);
  ell(g,tip[0]-Math.cos(a3)*16,tip[1]-Math.sin(a3)*16,13,19,'rgba(255,236,228,.75)',0)};
 finger(62,-18,.2,C.skinS);finger(32,-12,.11,'#e0a888');
 if(o.coin){const cy=o.cy??-10;glow(g,-60,cy,250,'#ffbe45',.85);coin(g,-60,cy,o.coin,{sx:lerp(Math.cos(o.spin||0),1,c),core:'#fff3a0'})}
 /* arm, sleeve, palm */
 unionHand(g,[[120,30,330,150,172]],null,C.skin,C.skinS,8);
 sh(g,'M 268 30 L 1400 560 L 1220 900 L 190 232 Z',C.top,9);sh(g,'M 268 30 L 372 80 L 296 282 L 190 232 Z',C.topS,9);
 unionHand(g,[[62,-58,150,10,148],[60,56,160,30,120]],null,C.skin,C.skinS,8);
 finger(0,0,0,C.skin);
 const t1=lerp(2.25,3.0,c),t2=t1+lerp(.1,1.05,c);chain(88,70,[[t1,122,98],[t2,98,74]],C.skin,C.skin);
 g.restore()}

/* real embraces: parents' arms cross over Aarav, his hands reach round their backs */
const W_=(a,x,y)=>[a.x+x*a.s,a.y+y*a.s];
function armW(g,who,pts,s,flipHand){const[c,cs,w]=SLEEVE(who);const[p0,p1,p2]=pts;unionHand(g,[[p0[0],p0[1],p1[0],p1[1],w*s],[p1[0],p1[1],p2[0],p2[1],w*s*.82]],null,c,cs,6)}
function handW(g,who,p,ang,s,side){g.save();g.translate(p[0],p[1]);g.scale(s*1.12,s*1.12);handAt(g,who,0,0,ang,'open',side);g.restore()}
function hug(t,list,light='warm'){const by=Object.fromEntries(list.map(p=>[p[0],p]));const sway=Math.sin(t*1.8)*5;
 const AA=by.aarav[1],aa=by.aarav[2],others=list.filter(p=>p[0]!=='aarav');
 const P2=others.map(([who,a,o],i)=>{const d=a.x<AA.x?-1:1,back=others.length>1&&i===0;return{who,a,o,d,back,p0:W_(a,-d*(SH[who]-22),244),p2:W_(AA,-d*(back?132:108),back?250:430)}});
 lit(g=>{g.save();g.translate(sway,0);
  others.forEach(([who,a])=>{const d=a.x<AA.x?-1:1;armW(g,'aarav',[W_(AA,d*140,240),W_(AA,d*250,420),W_(a,d*140,330)],AA.s)});
  P2.forEach(q=>{const{who,a,o,d}=q;A(g,who,a,Object.assign({full:false,arms:false},o),t);
   armW(g,who,[W_(a,d*(SH[who]-14),238),W_(a,d*(SH[who]+48),420),W_(a,d*(SH[who]-10),575)],a.s);handW(g,who,W_(a,d*(SH[who]-10),575),Math.PI/2+d*.5,a.s,d)});
  P2.filter(q=>q.back).forEach(q=>armW(g,q.who,[q.p0,[(q.p0[0]+q.p2[0])/2,q.p2[1]-40*q.a.s],q.p2],q.a.s));
  A(g,'aarav',AA,Object.assign({full:false,arms:false},aa),t);
  P2.forEach(q=>{const p1=[(q.p0[0]+q.p2[0])/2,Math.max(q.p0[1],q.p2[1])+58*AA.s];if(!q.back)armW(g,q.who,[q.p0,p1,q.p2],q.a.s);
   handW(g,q.who,q.p2,q.back?Math.PI/2-q.d*.5:Math.atan2(q.p2[1]-p1[1],q.p2[0]-p1[0]),q.a.s,-q.d)});
  others.forEach(([who,a])=>{const d=a.x<AA.x?-1:1;handW(g,'aarav',W_(a,d*140,330),d<0?Math.PI+.25:-.25,AA.s,-d)});
  g.restore()},LIGHT[light])}
