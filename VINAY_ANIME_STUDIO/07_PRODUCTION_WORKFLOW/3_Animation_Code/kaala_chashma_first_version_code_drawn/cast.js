/* ===== VINAY ANIME STUDIO cast for "Kaala Chashma": own look, own clothes, own props ===== */
Object.assign(CH.aarav,{skin:'#eebd96',skinS:'#cf8d6d',hair:'#14252c',hairH:'#3f7f87',iris:['#10211f','#5fb39b'],top:'#c4552d',topS:'#8d3819',tee:'#efe6d2',teeS:'#cbbd9f',pants:'#39424a'});
Object.assign(CH.maa,{skin:'#e9b48c',skinS:'#c98662',hair:'#2c2a36',hairH:'#8d8a9c',iris:['#1d1512','#7d5a3c'],saree:'#5a4796',sareeS:'#3f3070',border:'#f0a15c',blouse:'#d97a4a',f:1,slv:['#d97a4a','#a9532c',56]});
Object.assign(CH.dada,{skin:'#c99570',skinS:'#a06c4c',hair:'#dfe3e6',hairH:'#a3adb5',iris:['#4b636b','#c4e4ea'],top:'#24453f',topS:'#16302c',kurta:'#3a2f3c',cap:'#7a2a35',shawl:'#8a6a3a',slv:['#24453f','#16302c',70]});
Object.assign(CH.boss,{skin:'#e2b596',skinS:'#b98566',hair:'#b4bccb',hairH:'#f0f4fb',iris:['#23130a','#c98a2a'],top:'#23222f',topS:'#14131d',tie:'#8c1f3a'});
CH.man={skin:'#d9a077',skinS:'#b37652',hair:'#2b1d18',hairH:'#6b4a3a',iris:['#1a0e0a','#6b4527'],top:'#d9a62e',topS:'#a87a18',shirt:'#fff4d6'};
CH.mum={skin:'#e6af88',skinS:'#c5815e',hair:'#33211f',hairH:'#7b5249',iris:['#1a0f0c','#74492d'],top:'#cf5b6e',topS:'#9c3d50',trim:'#ffe2b0',f:1,slv:['#cf5b6e','#9c3d50',54]};
CH.doc={skin:'#f0bf9b',skinS:'#cd8c6c',hair:'#4a2a22',hairH:'#a0684e',iris:['#1c0f0a','#8b5a34'],top:'#f2f6fa',topS:'#c3d0de',trim:'#3aa6a0',f:1,slv:['#f2f6fa','#c3d0de',60]};
CH.gud={skin:'#f3c4a0',skinS:'#d59272',hair:'#4a2a22',hairH:'#a0684e',iris:['#1c0f0a','#8b5a34'],top:'#ffcf4a',topS:'#d99a22',f:1};
CH.kid={skin:'#e8b48e',skinS:'#c58460',hair:'#1c1a22',hairH:'#5a566c',iris:['#1a0e0a','#7a5230'],top:'#4f9fb5',topS:'#2f7288',shorts:'#6b4a35'};
Object.assign(SH,{aarav:154,man:158,mum:122,doc:126});
Object.assign(LEG,{aarav:['#39424a','#e9e4da'],man:['#4b4a5e','#3a2a22'],mum:['#f0d9b0','#9c3d50'],doc:['#2d4a58','#f2f6fa'],dada:['#2c2430','#4a3324'],boss:['#1a1924','#0d0b12']});
/* clothes of the hero change with the story */
const FIT={old:{top:'#c4552d',topS:'#8d3819',tee:'#efe6d2',teeS:'#cbbd9f',fit:'old',leg:['#39424a','#e9e4da']},rich:{top:'#1f3340',topS:'#12212b',tee:'#f6f7fa',teeS:'#c9d0da',fit:'rich',leg:['#162029','#0c0a10']},ill:{top:'#a9cfd6',topS:'#7fa9b3',tee:'#d8ecee',teeS:'#a9cfd6',fit:'ill',leg:['#a9cfd6','#e9e4da']}};
function wear(k){const f=FIT[k];Object.assign(CH.aarav,{top:f.top,topS:f.topS,tee:f.tee,teeS:f.teeS,fit:f.fit});LEG.aarav=f.leg}
wear('old');

facePath=function(who,t){if(who==='mum'||who==='doc'||who==='gud')return _fp('maa',t);if(who==='dada'||who==='boss'||who==='man')return _fp('papa',t);return _fp(who==='kid'?'aarav':who,t)};
hairBack=function(g,who){const C=CH[who];
 if(who==='aarav'){sh(g,'M -104 34 C -142 -28 -138 -126 -78 -164 C -26 -194 62 -190 102 -150 C 140 -112 136 -22 106 34 L 104 84 L 88 58 L 76 88 L -76 88 L -88 58 L -104 84 Z',C.hair);return}
 if(who==='maa'){sh(g,'M -106 40 C -134 -60 -104 -168 0 -168 C 104 -168 134 -60 108 40 C 106 80 92 96 74 96 L -74 96 C -92 96 -104 80 -106 40 Z',C.hair);
  const n=7;for(let i=0;i<n;i++){const x=96+Math.sin(i*.5)*16,y=86+i*40;ell(g,x,y,30-i*1.6,27,C.hair,6);ln(g,`M ${x-16} ${y-6} Q ${x} ${y+14} ${x+16} ${y-8}`,C.hairH,4)}ell(g,98,372,15,12,'#f0a15c',5);sh(g,'M 86 380 L 78 424 L 98 412 L 116 426 L 110 380 Z',C.hair,5);return}
 if(who==='dada'){sh(g,'M -98 -40 C -146 0 -150 120 -132 190 C -108 176 -90 150 -82 110 L -82 -20 Z',C.hair,6);sh(g,'M 98 -40 C 146 0 150 120 132 190 C 108 176 90 150 82 110 L 82 -20 Z',C.hair,6);return}
 if(who==='boss'){sh(g,'M -103 0 C -124 -100 -84 -168 6 -168 C 92 -168 124 -96 104 0 L 94 -34 L -94 -34 Z',C.hair);return}
 if(who==='man'){sh(g,'M -102 4 C -120 -90 -82 -158 2 -158 C 86 -158 120 -92 103 4 L 94 -30 L -94 -30 Z',C.hair);return}
 if(who==='mum'){sh(g,'M -100 -40 C -130 -172 130 -172 102 -40 C 126 50 128 150 140 236 C 110 262 84 250 70 214 L 60 80 L -60 80 L -70 214 C -84 250 -112 262 -140 236 C -128 150 -126 50 -100 -40 Z',C.hair);return}
 if(who==='doc'){sh(g,'M 40 -120 C 150 -150 190 -60 164 40 C 156 100 170 140 186 170 C 140 186 104 150 104 90 C 106 20 100 -40 60 -80 Z',C.hair);sh(g,'M -104 30 C -128 -60 -100 -166 0 -166 C 100 -166 128 -60 104 30 L 80 60 L -80 60 Z',C.hair);ell(g,104,-92,20,16,'#3aa6a0',5);return}
 if(who==='gud'){for(const s of[-1,1]){sh(g,`M ${s*84} -70 C ${s*190} -110 ${s*216} 0 ${s*176} 92 C ${s*168} 60 ${s*150} 60 ${s*134} 84 C ${s*138} 20 ${s*120} -20 ${s*84} -40 Z`,C.hair)}
  sh(g,'M -104 30 C -128 -60 -100 -166 0 -166 C 100 -166 128 -60 104 30 L 80 60 L -80 60 Z',C.hair);return}
 if(who==='kid'){sh(g,'M -106 30 C -138 -50 -118 -164 0 -170 C 118 -164 138 -50 106 30 L 88 48 L -88 48 Z',C.hair);return}
 _hb(g,who)};
hairFront=function(g,who){const C=CH[who];
 if(who==='aarav'){sh(g,'M -102 20 C -126 -70 -104 -150 -34 -170 C 50 -188 116 -140 112 -56 C 111 -26 106 0 101 22 L 91 -30 L 82 2 C 77 -28 66 -50 50 -64 L 46 -18 C 30 -50 8 -72 -18 -88 C -30 -58 -52 -34 -82 -20 L -74 -48 C -88 -34 -96 -10 -102 20 Z',C.hair);
  g.globalAlpha=.8;sh(g,'M -62 -124 C -20 -152 50 -150 90 -108 L 80 -92 C 46 -126 -10 -130 -52 -104 Z',C.hairH,0);g.globalAlpha=1;ln(g,'M -20 -88 C -8 -110 -4 -130 -8 -160 M 50 -66 C 46 -96 36 -118 22 -132',OUT,3);sh(g,'M -34 -166 C -30 -196 -4 -206 22 -204 C 6 -194 2 -184 4 -172 Z',C.hair,5);return}
 if(who==='maa'){sh(g,'M -36 -116 C -62 -92 -84 -60 -92 -10 C -96 20 -92 44 -99 62 C -116 20 -121 -50 -100 -98 C -78 -148 -38 -162 4 -162 C 50 -162 86 -144 104 -96 C 120 -48 114 26 98 62 C 92 30 94 0 84 -26 C 64 -76 10 -104 -36 -116 Z',C.hair);
  ln(g,'M -30 -134 C 20 -124 70 -92 92 -36',C.hairH,9);ln(g,'M -20 -146 C 30 -138 78 -108 98 -56',C.hairH,4);ln(g,'M -48 -124 C -74 -98 -92 -64 -98 -20',C.hairH,5);return}
 if(who==='dada'){sh(g,'M -107 -34 C -116 -120 -70 -184 0 -188 C 70 -184 116 -120 107 -34 C 60 -64 -60 -64 -107 -34 Z',C.cap,7);sh(g,'M -108 -36 C -60 -68 60 -68 108 -36 L 108 -72 C 60 -102 -60 -102 -108 -72 Z','#c89a45',5);
  for(let i=-3;i<=3;i++)sh(g,`M ${i*28} ${-88+Math.abs(i)*5} l 9 12 l -9 12 l -9 -12 Z`,C.cap,0);return}
 if(who==='boss'){sh(g,'M -101 -20 C -112 -110 -72 -166 4 -168 C 76 -168 116 -112 102 -20 C 96 -62 78 -90 46 -104 L 6 -78 L -34 -104 C -70 -92 -92 -64 -101 -20 Z',C.hair);ln(g,'M 6 -84 C 0 -120 6 -146 10 -158 M -30 -104 C -34 -130 -24 -150 -12 -160 M 42 -104 C 50 -126 46 -146 36 -158 M -66 -88 C -72 -116 -58 -140 -44 -150 M 76 -84 C 84 -112 76 -134 64 -146',C.hairH,5);return}
 if(who==='man'){sh(g,'M -100 -14 C -110 -104 -66 -160 6 -162 C 78 -160 114 -108 101 -14 L 92 -58 C 60 -92 20 -84 -20 -96 C -50 -92 -82 -80 -92 -52 Z',C.hair);ln(g,'M -60 -120 C -20 -146 40 -146 76 -112',C.hairH,7);return}
 if(who==='mum'){sh(g,'M 22 -118 C -30 -100 -76 -62 -86 -6 C -90 30 -88 60 -98 84 C -118 30 -120 -60 -98 -102 C -70 -152 -34 -162 6 -162 C 56 -160 88 -142 104 -94 C 118 -44 112 40 98 84 C 90 40 92 6 86 -20 C 76 -62 54 -94 22 -118 Z',C.hair);ln(g,'M 10 -136 C -36 -122 -80 -84 -92 -30 M 34 -134 C 68 -116 90 -80 96 -40',C.hairH,6);return}
 if(who==='doc'||who==='gud'){sh(g,'M -100 34 C -120 -60 -102 -164 0 -164 C 102 -164 120 -60 100 34 C 94 0 94 -34 84 -56 C 50 -34 20 -42 -6 -58 C -34 -36 -66 -40 -84 -56 C -94 -30 -94 0 -100 34 Z',C.hair);ln(g,'M -70 -116 C -30 -146 34 -146 72 -114',C.hairH,8);
  if(who==='gud')for(const s of[-1,1]){sh(g,`M ${s*92} -72 l ${s*40} -28 l ${s*4} 40 Z M ${s*92} -72 l ${s*-26} -34 l ${s*-14} 34 Z`,'#ff5d78',5);ell(g,s*92,-74,11,11,'#ff5d78',4)}return}
 if(who==='kid'){sh(g,'M -104 10 C -126 -80 -90 -168 4 -170 C 100 -168 126 -80 104 10 L 92 -40 L 70 -60 L 52 -36 L 30 -64 L 6 -38 L -18 -66 L -42 -36 L -64 -62 L -90 -36 Z',C.hair);ln(g,'M -66 -118 C -26 -146 34 -146 70 -116',C.hairH,8);sh(g,'M -10 -168 C -20 -196 0 -210 20 -206 C 10 -194 16 -182 26 -168 Z',C.hair,5);return}
 _hf(g,who)};
/* long beard, cap: the shopkeeper */
dadaFace=function(g,t,talk){const x=t*20,C=CH.dada;
 sh(g,`M -94 36 C -104 130 -70 210 -34 262 C -20 300 ${x-6} 330 ${x+4} 352 C ${x+10} 324 30 292 42 256 C 74 206 104 130 94 36 C 78 72 50 74 ${x+28} 74 L ${x-28} 74 C -50 74 -78 72 -94 36 Z`,C.hair,6);
 ln(g,'M -52 122 C -46 180 -28 220 -14 268 M 52 122 C 46 180 30 220 16 264 M 0 136 C -4 200 4 250 2 300 M -78 86 C -76 120 -70 146 -60 170 M 78 86 C 76 120 70 146 60 170',C.hairH,5);
 const h=talk>.1?6+20*talk:3;ell(g,x,98,16,h,'#4a1218',3.5);
 sh(g,`M ${x-62} 112 C ${x-40} 66 ${x-8} 64 ${x} 76 C ${x+8} 64 ${x+40} 66 ${x+62} 112 C ${x+34} 92 ${x+12} 92 ${x} 86 C ${x-12} 92 ${x-34} 92 ${x-62} 112 Z`,'#eef1f3',4);
 ln(g,`M -70 40 q 12 12 28 12 M 70 40 q -12 12 -28 12 M -56 -44 q 26 -10 40 0 M 56 -44 q -26 -10 -40 0`,C.skinS,4)};
/* ---- the black glasses ---- */
function lensPath(g,cx,cy,w,h,s){g.beginPath();g.moveTo(cx-s*w*.5,cy-h*.42);g.quadraticCurveTo(cx,cy-h*.62,cx+s*w*.56,cy-h*.5);g.quadraticCurveTo(cx+s*w*.56,cy+h*.36,cx+s*w*.1,cy+h*.52);g.quadraticCurveTo(cx-s*w*.48,cy+h*.5,cx-s*w*.5,cy-h*.42);g.closePath()}
/* worn on a face (front view); gl 1 = quiet, 2 = seeing the future */
function wornGlasses(g,t,time,gl){const x=t*15,on=gl>=2,p=.6+.4*Math.sin(time*7);
 ln(g,`M ${x-78} 2 L -100 -4 M ${x+78} 2 L 100 -4`,'#0b0a10',10);
 for(const s of[-1,1]){const cx=s*43+x;lensPath(g,cx,14,68,58,s);g.fillStyle=on?`rgba(20,190,210,${.28+.18*p})`:'rgba(12,10,24,.52)';g.fill();
  if(on){g.save();g.clip();glow(g,cx,14,48,'#7ff6ff',.75*p);g.strokeStyle='rgba(220,255,255,.85)';g.lineWidth=2.5;for(let i=0;i<2;i++){g.beginPath();g.ellipse(cx,14,((time*30+i*18)%36),((time*30+i*18)%36)*.8,0,0,TAU);g.stroke()}g.restore();lensPath(g,cx,14,68,58,s)}
  g.lineWidth=10;g.strokeStyle='#0b0a10';g.stroke();ln(g,`M ${cx-20} -6 L ${cx-6} -11`,'rgba(255,255,255,.8)',4)}
 ln(g,`M ${x-12} 2 Q ${x} -7 ${x+12} 2`,'#0b0a10',9);ln(g,`M ${x-70} -13 h 8 M ${x+62} -13 h 8`,on?'#8ff6ff':'#6d5bb0',4)}
/* as an object: s = 1 is about 420 px wide */
function chashma(g,x,y,s,o={}){g.save();g.translate(x,y);g.rotate(o.rot||0);g.scale(s,s*(o.sy||1));const on=o.on||0;
 if(!o.noArms){const f=o.fold?1:0;ln(g,f?'M -196 -30 C -150 -66 60 -70 120 -56 M 196 -30 C 150 -84 -40 -92 -110 -78':'M -196 -34 C -230 -90 -214 -150 -176 -190 M 196 -34 C 230 -90 214 -150 176 -190','#000',22);ln(g,f?'M -196 -30 C -150 -66 60 -70 120 -56 M 196 -30 C 150 -84 -40 -92 -110 -78':'M -196 -34 C -230 -90 -214 -150 -176 -190 M 196 -34 C 230 -90 214 -150 176 -190','#1c1a26',13)}
 for(const q of[-1,1]){const cx=q*104;lensPath(g,cx,0,168,134,q);const gr=g.createLinearGradient(cx-80,-60,cx+80,70);gr.addColorStop(0,on?'#0b5c70':'#2b2838');gr.addColorStop(.5,'#0c0a14');gr.addColorStop(1,on?'#25d3e0':'#1b1730');g.fillStyle=gr;g.fill();
  g.save();g.clip();if(o.view){g.save();g.translate(cx,0);o.view(g,q);g.restore()}if(on){glow(g,cx,0,130,'#39e6f2',on*.9);for(let i=0;i<3;i++){const r=((o.t||0)*60+i*34)%102;g.globalAlpha=(1-r/102)*on;g.lineWidth=4;g.strokeStyle='#d8ffff';g.beginPath();g.ellipse(cx,0,r,r*.8,0,0,TAU);g.stroke()}g.globalAlpha=1}
  sh(g,`M ${cx-60} -80 L ${cx-22} -80 L ${cx-62} 70 L ${cx-96} 70 Z`,'rgba(255,255,255,.13)',0);
  if(o.crack){const r=rng(q+7);for(let i=0;i<9;i++){let a=r()*TAU,px=cx+10,py=6;g.beginPath();g.moveTo(px,py);for(let k=0;k<4;k++){a+=(r()-.5)*.8;px+=Math.cos(a)*30;py+=Math.sin(a)*26;g.lineTo(px,py)}g.lineWidth=3.5;g.strokeStyle='rgba(235,250,255,.9)';g.stroke()}}
  g.restore();lensPath(g,cx,0,168,134,q);g.lineWidth=26;g.strokeStyle='#000';g.stroke();g.lineWidth=17;g.strokeStyle='#201d2b';g.stroke();ln(g,`M ${cx-56} -66 Q ${cx} -82 ${cx+50} -74`,'#5b566f',4)}
 ln(g,'M -30 -30 Q 0 -54 30 -30','#000',26);ln(g,'M -30 -30 Q 0 -54 30 -30','#201d2b',17);for(const q of[-1,1])sparkle(g,q*190,-46,16,.5+.5*on,on?'#9ff8ff':'#8f7dff');g.restore()}
/* beard, moustache and glasses are added on top of any head */
const _hx=headX;
headX=function(g,who,o,time){_hx(g,who,o,time);const t=o.turn||0,x=t*20,C=CH[who];
 if(who==='boss'){sh(g,`M ${x-30} 112 Q ${x} 104 ${x+30} 112 Q ${x+26} 142 ${x} 146 Q ${x-26} 142 ${x-30} 112 Z`,C.hair,4);sh(g,`M ${x-34} 80 C ${x-20} 66 ${x-8} 66 ${x} 72 C ${x+8} 66 ${x+20} 66 ${x+34} 80 C ${x+16} 76 ${x+6} 78 ${x} 76 C ${x-6} 78 ${x-16} 76 ${x-34} 80 Z`,C.hair,3);ln(g,'M -72 44 Q -62 60 -66 78 M 72 44 Q 62 60 66 78',C.skinS,4)}
 if(who==='man')sh(g,`M ${x-36} 80 C ${x-22} 64 ${x-8} 64 ${x} 70 C ${x+8} 64 ${x+22} 64 ${x+36} 80 C ${x+18} 78 ${x+8} 79 ${x} 77 C ${x-8} 79 ${x-18} 78 ${x-36} 80 Z`,C.hair,3);
 if(o.bandage){sh(g,'M -100 -70 C -60 -104 60 -104 100 -70 L 98 -38 C 60 -70 -60 -70 -98 -38 Z','#f4f1ea',5);ln(g,'M -70 -84 L -58 -58 M 40 -92 L 50 -66','#c9c3b6',4);ell(g,52,-74,14,10,'#d9555f',0)}
 if(o.soot){g.save();g.globalAlpha=.5;ell(g,-50,52,24,10,'#2a2024',0,OUT,-.4);ell(g,60,-14,12,18,'#2a2024',0);ell(g,30,96,20,8,'#2a2024',0,OUT,.3);g.restore()}
 if(o.gl)wornGlasses(g,t,time,o.gl)};

/* ---- torsos ---- */
const _to=torso;
torso=function(g,who){const C=CH[who];
 if(who==='aarav'){neck(g,'aarav');const b='M -54 138 C -112 148 -170 170 -184 236 L -160 624 L 160 624 L 184 236 C 170 170 112 148 54 138 C 30 176 -30 176 -54 138 Z';
  sh(g,b,C.tee);g.save();g.clip(P(b));g.fillStyle=C.teeS;g.fill(P('M 20 180 C 50 300 30 460 50 640 L 160 640 L 160 180 Z'));g.restore();
  if(C.fit==='ill'){ln(g,'M -54 138 L 0 236 L 54 138 M 0 236 V 620','#7fa9b3',8);for(let y=300;y<620;y+=80)for(let x=-120;x<=120;x+=60)ell(g,x+(y%160?20:0),y,6,6,'#8fbcc5');return}
  if(C.fit==='rich'){sh(g,'M -50 132 L -8 178 L -44 214 L -72 142 Z',C.tee,5);sh(g,'M 50 132 L 8 178 L 44 214 L 72 142 Z',C.tee,5);for(const y of[250,320])ell(g,0,y,5,5,'#8a94a3')}else ln(g,'M -54 138 C -30 196 30 196 54 138',C.teeS,9);
  for(const s of[-1,1]){sh(g,s<0?'M -54 138 C -112 148 -170 170 -184 236 L -164 636 L -36 636 C -46 480 -30 330 -62 200 Z':'M 54 138 C 112 148 170 170 184 236 L 164 636 L 36 636 C 46 480 30 330 62 200 Z',s<0?C.top:C.topS,6)}
  if(C.fit==='rich'){sh(g,'M -56 136 L -104 226 L -66 262 L -34 420 L -58 210 Z',C.topS,5);sh(g,'M 56 136 L 104 226 L 66 262 L 34 420 L 58 210 Z',C.top,5);sh(g,'M 96 300 l 44 -8 l 2 14 l -44 8 Z','#e9c46a',3)}
  else{sh(g,'M -54 126 C -96 132 -112 168 -104 206 L -62 240 C -72 200 -60 166 -44 150 Z',C.topS,6);sh(g,'M 54 126 C 96 132 112 168 104 206 L 62 240 C 72 200 60 166 44 150 Z',C.top,6);ln(g,'M -44 260 C -30 380 -40 500 -36 630','#f0c27a',5);ln(g,'M -150 470 L -84 456 M 150 470 L 84 456',OUT,5)}return}
 if(who==='dada'){neck(g,'papa');const b='M -58 138 C -124 150 -180 176 -194 250 L -214 1180 Q 0 1215 214 1180 L 194 250 C 180 176 124 150 58 138 Z';sh(g,b,C.top);g.save();g.clip(P(b));g.fillStyle=C.topS;g.fill(P('M 90 160 C 140 500 90 900 130 1240 L 300 1240 L 300 160 Z'));ln(g,'M -90 640 C -100 850 -110 1000 -114 1200 M 0 640 V 1210',C.topS,9);g.restore();sh(g,'M -40 160 L 0 300 L 40 160 Z',C.kurta,5);
  sh(g,'M -196 236 C -150 150 -90 142 -56 146 C -20 260 70 380 196 470 L 190 590 C 40 520 -120 400 -196 300 Z',C.shawl,6);ln(g,'M -170 250 C -100 380 40 480 184 540','#5f4623',6);for(let i=0;i<7;i++)ln(g,`M ${120+i*12} ${545+i*7} l -4 34`,'#c9a567',5);return}
 if(who==='boss'){neck(g,'papa');const b='M -58 138 C -128 150 -190 172 -204 242 L -172 640 L 172 640 L 204 242 C 190 172 128 150 58 138 Z';sh(g,b,C.top);g.save();g.clip(P(b));g.fillStyle=C.topS;g.fill(P('M 90 150 C 140 300 80 450 110 660 L 260 660 L 260 150 Z'));g.restore();
  sh(g,'M -56 134 L 0 380 L 56 134 L 0 158 Z','#f1eef4',5);sh(g,'M -46 250 L 0 400 L 46 250 L 54 420 L 0 470 L -54 420 Z','#4a3c4c',5);sh(g,'M -16 158 L 16 158 L 24 270 L 0 310 L -24 270 Z',C.tie,5);sh(g,'M -58 134 L -112 214 L -76 250 L -4 470 L -40 230 Z',C.topS,6);sh(g,'M 58 134 L 112 214 L 76 250 L 4 470 L 40 230 Z',C.topS,6);
  if(C.pocket){g.save();g.translate(118,306);chashma(g,0,-6,.24,{noArms:true});g.restore();sh(g,'M 76 304 L 160 296 L 162 370 L 80 376 Z',C.top,5)}else sh(g,'M 84 300 L 100 282 L 116 294 L 134 278 L 146 292 L 146 300 L 84 308 Z',C.tie,4);return}
 if(who==='man'){neck(g,'papa');const b='M -58 138 C -124 150 -180 172 -194 240 L -172 640 L 172 640 L 194 240 C 180 172 124 150 58 138 Z';sh(g,b,C.top);g.save();g.clip(P(b));for(let x=-180;x<200;x+=46){g.fillStyle='rgba(255,255,255,.14)';g.fillRect(x,130,12,540)}g.fillStyle=C.topS;g.globalAlpha=.7;g.fill(P('M 80 150 C 140 300 80 450 110 660 L 260 660 L 260 150 Z'));g.restore();
  ln(g,'M 0 170 V 636',C.topS,6);for(const y of[230,310,390,470,550])ell(g,0,y,7,7,'#fff6df',3);sh(g,'M -56 132 L -4 172 L -48 214 L -74 142 Z',C.top,5);sh(g,'M 56 132 L 4 172 L 48 214 L 74 142 Z',C.top,5);sh(g,'M 70 290 h 74 v 80 h -74 Z',C.topS,4);return}
 if(who==='mum'||who==='doc'){neck(g,'maa');const b='M -46 134 C -96 146 -142 170 -150 232 L -116 430 C -134 540 -160 660 -170 800 Q 0 830 170 800 C 160 660 134 540 116 430 L 150 232 C 142 170 96 146 46 134 C 24 180 -24 180 -46 134 Z';
  if(who==='doc'){sh(g,'M -46 134 C -96 146 -130 170 -130 232 L -120 640 H 120 L 130 232 C 130 170 96 146 46 134 C 24 180 -24 180 -46 134 Z','#3aa6a0');for(const s of[-1,1])sh(g,s<0?'M -46 134 C -96 146 -146 170 -154 232 L -160 850 L -26 850 C -30 600 -26 400 -52 230 Z':'M 46 134 C 96 146 146 170 154 232 L 160 850 L 26 850 C 30 600 26 400 52 230 Z',s<0?C.top:'#dde6ef',6);
   ln(g,'M -44 146 C -70 280 -30 330 0 338 C 34 330 70 280 44 146','#2a3442',9);ln(g,'M 0 338 V 390','#2a3442',9);ell(g,0,402,18,18,'#c8d2de',6);R4(g,64,300,66,44,'#fff',4,6);ln(g,'M 74 316 h 44 M 74 330 h 30','#3aa6a0',4);return}
  sh(g,b,C.top);g.save();g.clip(P(b));g.fillStyle=C.topS;g.fill(P('M 70 160 C 110 400 60 600 110 830 L 240 830 L 240 160 Z'));g.restore();sh(g,'M -112 168 C -60 200 -10 210 60 146 L 110 160 C 40 262 -60 268 -128 236 Z',C.trim,6);sh(g,'M -112 200 L -150 640 L -96 652 L -70 230 Z',C.trim,6);ln(g,'M -160 772 Q 0 802 160 772',C.trim,10);return}
 _to(g,who)};

/* ---- children: big head, short body. x = centre, y = floor ---- */
function child(g,who,x,y,s,t,o={}){const C=CH[who],w=o.walk;g.save();g.translate(x,y-(w!==undefined?Math.abs(Math.sin(w))*14*s:0));g.scale(s*(o.flip?-1:1),s);g.translate(0,-640);
 for(const q of[-1,1]){const l=w===undefined?0:Math.max(0,Math.sin(w+(q>0?Math.PI:0)))*46;limb(g,[[q*44,380],[q*(46+l*.3),490-l*.4],[q*46,598-l]],who==='gud'?46:50,C.skin,C.skinS);sh(g,`M ${q*46-34} ${592-l} Q ${q*46-42} ${638-l} ${q*46-20} ${640-l} L ${q*46+26} ${640-l} Q ${q*46+44} ${636-l} ${q*46+32} ${592-l} Z`,who==='gud'?'#ff5d78':'#e9e4da',5)}
 const b=breathe(t,who.length)*.5;g.save();g.translate(0,b);
 if(who==='gud'){sh(g,'M -30 118 C -70 126 -92 150 -92 190 L -78 270 L -140 440 Q 0 474 140 440 L 78 270 L 92 190 C 92 150 70 126 30 118 Z',C.top);sh(g,'M -78 268 Q 0 286 78 268 L 82 292 Q 0 312 -82 292 Z','#ff5d78',4);ln(g,'M -50 320 L -72 436 M 0 326 V 450 M 50 320 L 72 436',C.topS,7)}
 else{sh(g,'M -84 330 L -92 440 L -8 446 L 0 380 L 8 446 L 92 440 L 84 330 Z',C.shorts,6);sh(g,'M -34 118 C -80 126 -102 152 -106 200 L -88 352 Q 0 368 88 352 L 106 200 C 102 152 80 126 34 118 Z',C.top);ln(g,'M -96 230 Q 0 250 96 230 M -92 276 Q 0 296 92 276','#f3ead2',13)}
 const L_=o.l||[-128,330],R_=o.r||[128,330];for(const[q,p]of[[-1,L_],[1,R_]]){const sx=q*84,sy=172;const[el,h]=ik(sx,sy,p[0]+(w!==undefined&&!(q<0?o.l:o.r)?Math.sin(w+(q>0?0:3.14))*18:0),p[1],q,104,100);limb(g,[[sx,sy],el,h],42,who==='gud'?C.skin:C.top,null);ell(g,h[0],h[1],24,24,C.skin,5)}
 g.save();g.translate(0,96);g.rotate((o.tilt||0)+Math.sin(t*1.6)*.02);g.translate(0,-96);const f=Object.assign({eye:1},typeof o.face==='string'?FACE[o.face]:o.face||FACE.smile,{turn:o.turn||0},o.head||{});if(f.eye>.2)f.eye*=blink(t,1.3);if(o.talk!==undefined)f.talk=o.talk;f.blush=f.blush??.5;f.gl=o.gl;headX(g,who,f,t);g.restore();g.restore();g.restore()}

/* ---- side view for anyone who walks or runs; faces right ---- */
const shadeHex=h=>'#'+[1,3,5].map(i=>Math.round(parseInt(h.slice(i,i+2),16)*.66).toString(16).padStart(2,'0')).join('');
const SIDEH={aarav:['M 100 -20 C 118 -110 66 -178 -14 -176 C -92 -174 -142 -120 -138 -44 C -136 6 -122 40 -110 74 L -92 58 L -84 92 L -66 66 C -46 44 -40 6 -32 -20 C -22 -44 -6 -52 8 -52 L 20 -10 C 28 -36 38 -52 48 -62 L 66 -22 C 70 -46 76 -60 84 -70 Z','M -92 -112 C -50 -154 20 -154 62 -120'],
 boss:['M 92 -66 C 98 -130 40 -168 -24 -166 C -96 -162 -126 -100 -116 -30 C -112 10 -104 40 -88 60 L -66 60 C -44 40 -40 6 -34 -18 C -26 -56 20 -84 92 -66 Z','M 60 -110 C 10 -140 -60 -130 -92 -80 M 50 -84 C 0 -106 -60 -90 -90 -40'],
 man:['M 96 -50 C 102 -124 46 -160 -20 -160 C -92 -158 -122 -100 -114 -30 C -110 10 -102 30 -90 44 L -66 44 C -44 30 -40 6 -34 -18 C -28 -46 10 -66 96 -50 Z','M -90 -100 C -50 -140 20 -140 60 -112']};
function sideP(g,who,x,y,s,ph,o={}){const C=CH[who],dir=o.dir||1,run=clamp(o.run??1);
 const u0=((ph/TAU)%1+1)%1,duty=lerp(.6,.42,run),stride=lerp(330,520,run),lift=lerp(90,250,run),bob=o.stand?0:Math.abs(Math.sin(u0*TAU))*lerp(20,44,run)*s,pants=LEG[who][0],shoe=LEG[who][1];
 g.save();g.translate(x,y-bob);g.scale(s*dir,s);const hip=[0,628];
 const foot=u=>{if(o.stand)return{x:(u>.4&&u<.9?-40:40),y:0,a:0};u=((u%1)+1)%1;if(u<duty){const w=u/duty;return{x:stride*(.5-w),y:0,a:lerp(-.22,.42,w*w)}}const w=(u-duty)/(1-duty);return{x:stride*(-.5+ease(w)),y:Math.sin(Math.PI*w)*lift,a:lerp(.55,-.22,ease(w))}};
 const leg=(u,dark)=>{const f=foot(u),fx=f.x,fy=1290-f.y+bob/s;let dx=fx-hip[0],dy=fy-hip[1];const n=Math.hypot(dx,dy)||1,l=346,d=Math.min(n,2*l-3);dx/=n;dy/=n;const ft=[dx*d,hip[1]+dy*d],h=Math.sqrt(Math.max(0,l*l-d*d/4)),k=[dx*d/2+dy*h,hip[1]+dy*d/2-dx*h];
  const pc=dark?shadeHex(pants):pants;unionHand(g,[[0,628,k[0],k[1],112],[k[0],k[1],ft[0],ft[1],86]],null,pc,pc,6);
  g.save();g.translate(...ft);g.rotate(f.a);sh(g,'M -48 -20 Q -60 44 -34 50 L 86 50 Q 120 42 100 14 Q 66 -2 40 -20 Z',shoe,7);ln(g,'M -50 32 H 102',OUT,5);g.restore()};
 const arm=(u,c)=>{const S_=[10,248],a=o.stand?.08:-Math.cos(u*TAU)*lerp(.48,1.05,run),el=[S_[0]+Math.sin(a)*182,S_[1]+Math.cos(a)*182],b=a+lerp(.22,1.5,run)+Math.max(0,a)*.5,h=[el[0]+Math.sin(b)*160,el[1]+Math.cos(b)*160];
  unionHand(g,[[...S_,...el,74],[...el,...h,60]],null,c,c,6);handAt(g,who,h[0],h[1],Math.atan2(h[1]-el[1],h[0]-el[0]),'fist',1)};
 const lean=o.stand?0:.03+.22*run,upper=fn=>{g.save();g.translate(0,628);g.rotate(lean+Math.sin(u0*TAU*2)*.012);g.translate(0,-628);fn();g.restore()};
 upper(()=>arm(u0+.5,C.topS));leg(u0+.5,1);upper(()=>sh(g,'M -30 60 L -36 150 L 42 150 L 38 70 Z',C.skin,6));leg(u0,0);
 upper(()=>{sh(g,'M -44 134 C -106 150 -124 232 -112 340 C -104 440 -108 560 -96 662 Q 8 690 110 662 L 104 470 C 100 420 120 360 116 290 C 112 196 92 148 44 134 C 20 165 -20 165 -44 134 Z',C.top,7);
  if(who==='aarav'||who==='boss'){sh(g,'M 44 134 C 92 148 112 196 116 290 C 120 360 100 420 104 470 L 110 662 L 62 674 C 60 480 70 300 34 160 Z',who==='boss'?'#f1eef4':C.tee,6)}sh(g,'M -56 128 C -30 168 20 170 50 132 L 56 162 C 20 200 -40 198 -66 158 Z',C.topS,6);
  const f='M -40 -110 C 30 -150 92 -110 96 -40 C 96 -14 92 -8 96 4 C 104 20 122 34 116 42 C 110 50 96 46 92 52 C 96 62 94 70 86 74 C 92 82 88 90 82 92 C 88 112 68 126 40 122 C 10 116 -10 98 -22 80 C -60 60 -80 20 -76 -30 Z';sh(g,f,C.skin,6);g.globalAlpha=.6;sh(g,'M 40 122 C 10 116 -10 98 -22 80 L -10 74 C 6 96 24 112 48 116 Z',C.skinS,0);g.globalAlpha=1;
  sh(g,'M -26 -6 C 2 -24 14 6 6 28 C -2 48 -26 40 -30 24 Z',C.skin,5);ln(g,'M -16 4 Q -2 8 -12 28',C.skinS,4);
  sh(g,'M 44 4 Q 62 -12 76 -4 Q 80 22 66 30 Q 48 30 44 4 Z','#fffaf6',0);ell(g,66,10,10,17,C.iris[1],3,'#1a0b08');ell(g,68,8,5,9,'#12070a');ell(g,63,2,4,5,'#fff');ln(g,'M 40 2 Q 62 -18 80 -4',OUT,8);
  ln(g,o.worry?'M 40 -34 Q 58 -34 84 -20':'M 42 -28 Q 62 -40 84 -30',who==='boss'?C.hair:OUT,9);
  if(o.open)sh(g,'M 92 68 Q 72 68 70 76 Q 76 94 88 86 Z','#5b1620',4);else ln(g,'M 88 76 Q 76 82 68 76',OUT,5);
  if(who==='boss')sh(g,'M 50 100 Q 80 92 90 100 Q 86 134 56 134 Z',C.hair,4);if(who==='man')sh(g,'M 66 66 Q 90 50 106 62 Q 92 72 68 76 Z',C.hair,3);
  g.save();g.translate(0,-150);g.transform(1,0,Math.sin(u0*TAU*2)*.03+run*.06,1,0,0);g.translate(0,150);sh(g,SIDEH[who][0],C.hair,6);ln(g,SIDEH[who][1],C.hairH,9);g.restore();
  if(o.gl){ln(g,'M -10 2 L 44 -2','#0b0a10',10);g.beginPath();g.roundRect(42,-16,46,50,14);g.fillStyle='rgba(12,10,24,.62)';g.fill();g.lineWidth=9;g.strokeStyle='#0b0a10';g.stroke();ln(g,'M 52 -4 L 62 -8','rgba(255,255,255,.8)',4)}
  if(o.sweat){for(let i=0;i<3;i++){const q=((ph*.4+i*.33)%1);ell(g,-20-q*120,-90+q*70+i*30,9,6,'#bfe8ff',3,'#3b6f9e')}}
  arm(u0,C.top)});g.restore()}
sideAarav=(g,x,y,s,ph,o)=>sideP(g,'aarav',x,y,s,ph,o||{});

backView=function(g,who,x,y,s,time,o={}){const C=CH[who];g.save();g.translate(x,y+breathe(time)*.6*s);g.scale(s*(o.flip?-1:1),s);
 for(const q of[-1,1])unionHand(g,[[q*170,255,q*222,440,92],[q*222,440,q*228,700,76]],null,C.top,C.topS,6);
 const b='M -66 140 C -128 154 -196 182 -208 262 L -186 900 L 186 900 L 208 262 C 196 182 128 154 66 140 C 34 166 -34 166 -66 140 Z';sh(g,b,C.top,7);g.save();g.clip(P(b));g.fillStyle=C.topS;g.fill(P('M 66 150 C 140 320 70 560 110 900 L 260 900 L 260 150 Z'));g.restore();ln(g,'M 0 200 V 900',C.topS,6);ln(g,'M -168 300 C -150 420 -150 520 -158 640 M 168 300 C 150 420 150 520 158 640',OUT,4);
 sh(g,'M -46 30 C -46 90 -56 130 -66 150 C -30 174 30 174 66 150 C 56 130 46 90 46 30 Z',C.skin,6);g.globalAlpha=.75;sh(g,'M -46 40 C -20 92 20 92 46 40 L 46 78 C 20 112 -20 112 -46 78 Z',C.skinS,0);g.globalAlpha=1;
 sh(g,'M -78 122 C -40 160 40 160 78 122 L 92 168 C 40 208 -40 208 -92 168 Z',C.topS,7);
 for(const q of[-1,1]){ell(g,q*105,8,23,33,C.skin,6);ln(g,`M ${q*104} -10 C ${q*120} -4 ${q*120} 16 ${q*106} 24`,C.skinS,6)}
 const hair=who==='aarav'?'M -84 78 L -96 34 C -128 -30 -132 -120 -76 -160 C -26 -192 56 -190 98 -152 C 136 -114 130 -28 98 34 L 86 78 L 62 54 L 40 88 L 16 60 L -10 92 L -34 60 L -58 88 Z':who==='maa'?'M -92 70 C -130 -40 -110 -168 0 -170 C 110 -168 130 -40 92 70 C 50 104 -50 104 -92 70 Z':'M -84 56 L -100 10 C -122 -100 -76 -164 2 -164 C 80 -164 122 -100 100 10 L 84 56 C 40 74 -40 74 -84 56 Z';
 sh(g,hair,C.hair,7);g.save();g.clip(P(hair));g.fillStyle='rgba(4,6,16,.32)';g.fill(P('M 40 -190 C 100 -90 100 0 60 100 L 180 100 L 180 -200 Z'));g.restore();ln(g,'M -8 -140 C -60 -112 -80 -56 -74 4 M 10 -140 C 50 -118 78 -80 84 -26 M 0 -130 C -20 -70 -20 -20 -34 34 M 6 -128 C 20 -80 26 -40 18 20',C.hairH,7);
 if(o.gl)ln(g,'M -106 -4 L -92 4 M 106 -4 L 92 4','#0b0a10',12);g.restore()};

/* ---- vehicles ---- */
function wheel(g,x,y,r,a){ell(g,x,y,r,r,'#16141c',7);ell(g,x,y,r*.6,r*.6,'#c3cad6',5);for(let i=0;i<5;i++){const b=a+i*TAU/5;ln(g,`M ${x} ${y} L ${x+Math.cos(b)*r*.55} ${y+Math.sin(b)*r*.55}`,'#59606e',8)}ell(g,x,y,r*.16,r*.16,'#2a2d38',3)}
/* sports car, side, faces right; x = centre, y = ground */
function car(g,x,y,s,a,o={}){g.save();g.translate(x,y);g.scale(s*(o.dir||1),s);const c=o.col||'#b3202f',d=o.dark||'#7c1220';
 if(!o.noShadow)ell(g,0,4,440,30,'rgba(0,0,0,.4)');
 sh(g,'M -420 -70 C -430 -150 -400 -176 -300 -186 C -210 -196 -190 -290 -60 -296 C 60 -300 120 -250 180 -192 C 300 -184 400 -160 424 -110 C 432 -84 426 -60 410 -52 L -400 -52 C -414 -52 -420 -60 -420 -70 Z',c,8);
 g.save();g.clip(P('M -420 -70 C -430 -150 -400 -176 -300 -186 C -210 -196 -190 -290 -60 -296 C 60 -300 120 -250 180 -192 C 300 -184 400 -160 424 -110 C 432 -84 426 -60 410 -52 L -400 -52 C -414 -52 -420 -60 -420 -70 Z'));g.fillStyle=d;g.fillRect(-440,-104,900,60);g.restore();
 const win='M -200 -190 C -170 -262 -130 -276 -60 -278 C 40 -280 90 -240 140 -192 Z';sh(g,win,'#1c3547',6);
 if(o.who){g.save();g.clip(P(win));g.save();g.translate(40,-222);g.scale(.37,.37);headX(g,o.who,Object.assign({eye:1},FACE[o.face||'neutral'],{turn:.8,gl:o.gl}),o.t||0);g.restore();g.restore()}
 g.save();g.clip(P(win));sh(g,'M -120 -290 L -80 -290 L -150 -180 L -190 -180 Z','rgba(255,255,255,.2)',0);g.restore();ln(g,win,OUT,6);ln(g,'M -40 -280 V -60 M -200 -190 C -204 -130 -190 -80 -180 -56',OUT,5);ln(g,'M -88 -150 h 40','#f3e6e6',8);
 sh(g,'M 372 -160 C 400 -156 418 -136 422 -116 L 360 -124 Z','#fff6c8',5);sh(g,'M -420 -150 L -384 -160 L -380 -124 L -422 -120 Z','#ff5a5a',5);if(o.lights){g.save();g.globalCompositeOperation='lighter';const q=lin(g,410,0,1100,0,'rgba(255,240,180,.55)','rgba(255,240,180,0)');sh(g,'M 414 -138 L 1100 -240 L 1100 20 L 414 -110 Z',q,0);g.restore();glow(g,412,-134,110,'#fff0b0',.9)}
 wheel(g,-262,-58,64,a);wheel(g,262,-58,64,a);g.restore()}
function bike(g,x,y,s,a,o={}){g.save();g.translate(x,y);g.scale(s*(o.dir||1),s);ell(g,0,4,260,22,'rgba(0,0,0,.4)');wheel(g,-170,-74,74,a);wheel(g,180,-74,74,a);
 ln(g,'M -170 -74 L -40 -130 L 110 -150 L 180 -74 M 110 -150 L 86 -250 L 150 -262',OUT,26);ln(g,'M -170 -74 L -40 -130 L 110 -150 L 180 -74 M 110 -150 L 86 -250 L 150 -262','#6d7688',13);sh(g,'M -200 -190 C -120 -210 -40 -196 0 -190 C 40 -236 110 -232 124 -190 C 110 -140 40 -110 -40 -112 C -90 -120 -160 -160 -200 -190 Z','#22a07a',7);sh(g,'M -190 -200 C -130 -222 -50 -212 -10 -194 L -20 -174 L -180 -178 Z','#1d1a24',6);R4(g,-70,-120,110,66,'#454b59',6,10);
 /* rider */
 unionHand(g,[[-70,-220,40,-170,70],[40,-170,0,-70,56]],null,'#2c3350','#2c3350',6);sh(g,'M -120 -210 C -130 -330 -60 -430 20 -430 C 60 -420 60 -370 20 -320 C -10 -280 -30 -240 -30 -206 Z','#e0632c',7);unionHand(g,[[4,-400,70,-320,50],[70,-320,140,-266,42]],null,'#e0632c','#b04516',6);ell(g,146,-264,20,20,'#2a2430',5);
 ell(g,62,-486,72,74,'#f0f2f6',7);sh(g,'M 62 -510 C 100 -516 132 -500 134 -478 C 132 -454 100 -448 70 -456 Z','#1b2c3c',6);ln(g,'M 0 -520 Q 40 -560 96 -546','#e0632c',12);glow(g,214,-190,150,'#fff2b8',.7);ell(g,186,-196,20,24,'#fff6c8',5);g.restore()}
