import {T,V,cl,mix,ss} from './core.js';import {K,AR,nz,Go,Trip,stand,look,blink,E} from './anim.js';import {Stage} from './stage.js';
const D=await (await fetch('s1.json')).json();const FPS=30;
const H=Math.PI/2;
const SG=[[1.56,2.45,1.0],[2.55,3.30,.75],[5.5,6.5,1.0],[6.5,26.22,19.72],[26.22,26.30,.9],[26.30,32.0,5.7]];export const END=SG.reduce((a,q)=>a+q[2],0);export const tmap=x=>{for(const [a,b,d] of SG){if(x<d)return a+(b-a)*x/d;x-=d}return 31.999};
const lip=(w,t)=>{const a=D.lip[w],x=t*FPS,i=Math.floor(x),f=x-i;const p=a[cl(i,0,a.length-1)],q=a[cl(i+1,0,a.length-1)];return p.map((v,j)=>mix(v,q[j],f))};
const say=(P,w,t,g=1)=>{const l=lip(w,t),l0=lip(w,t-.10);const x=P.ex=P.ex||{};x.mo=Math.max(x.mo||0,l[0]*g);x.wide=(x.wide||0)+l[1]*.8;x.oo=(x.oo||0)+l[2]*.8;P.hp=(P.hp||0)-l0[3]*.055*g;P.dy=(P.dy||0)+l0[3]*.004;if(x.mo>.05)x.sm=(x.sm||0)*.5;return P};
// expression track: [[t,{..}],...]
const EX=(t,k)=>{let i=0;while(i<k.length-1&&t>=k[i+1][0])i++;const a=k[i][1];const b=k[i+1];const o={...a};if(b){const d=Math.min(.16,b[0]-k[i][0]);const u=ss(b[0]-d,b[0],t);if(u>0)for(const n of new Set([...Object.keys(a),...Object.keys(b[1])]))o[n]=mix(a[n]??(n=='open'?1:n=='sm'?.0:0),b[1][n]??(n=='open'?1:0),u)}return o};
const SW=V(-2.705,1.215,-1.02);
export const S=new Stage(...(new URLSearchParams(location.search).get('w')||'1600x900').split('x').map(Number),['maa','ankur','papa']);const {C,P:Pr}=S;
// ================= the performance: one continuous life in one house =================
const rest={p:[.085,-.92,.07],h:'relax'};
// ---- MAA
const mGo=new Trip([new Go({path:[[2.5,.25],[1.5,-.45],[-.6,-1.28],[-2.20,-1.14]],t0:3.0,t1:7.0,dec:.5,y1:-H}),stand(-2.20,-1.14,.02,9.45),
  new Go({path:[[-2.20,-1.14],[-1.35,-.55],[.2,-.12],[2.0,.27],[2.95,.30],[3.65,-.35],[4.08,-1.02]],t0:16.55,t1:19.45,run:1,y0:-.25,y1:1.95})]);
mGo.g[1].y0=mGo.g[1].y1=.02;
const wr=V(-2.545,1.222,-1.055);// wrist one inch before the switch
const grip=V(-2.485,1.212,-1.02);
const PR0=V(4.40,.76,-1.50);const papaR=PR0.clone();const upd=t=>papaR.copy(PR0).add(V(.16,.10,.16).multiplyScalar(ss(30.75,31.6,t)));
export const trips={};
function maa(t){const sp=C.maa.sp,P={};mGo.apply(P,t,sp);const walkArms=P.arms;
  if(t>7.2&&t<9.5)P.yaw=mix(-H,.02,ss(9.02,9.48,t)); // spins round
  const cough=(c)=>Math.max(0,1-Math.abs(t-c)/.13);const co=cough(4.15)+cough(4.45)+cough(5.25);
  if(t<9){const near=ss(5.2,6.2,t);P.lean=(P.lean||0)+.10*co+.05;P.hp=.10+co*.22;P.dy=(P.dy||0)-.012*co;
    const L=AR(t,[[3.6,walkArms[0]],[4.0,{p:[-.13,.02,.17],e:[1,-.6,.1],h:'fist',d:[-.7,.7,0]}],[5.5,{p:[-.13,.02,.17],e:[1,-.6,.1],h:'fist',d:[-.7,.7,0]}],[6.0,walkArms[0]]]);
    const sl=V(mix(-2.52,-2.60,.5),mix(1.12,1.20,ss(6.4,7.1,t)),mix(-1.52,-1.16,ss(6.35,7.05,t)));sl.y+=.012*Math.sin(t*17)*ss(6.2,6.4,t)*(1-ss(7,7.1,t));
    const feel={p:[.02,-.28+.05*Math.sin(t*5),.43],d:[0,.1,1],pn:[0,-1,.2],h:'spread',e:[.6,-1,0]};
    const R=AR(t,[[4.9,walkArms[1]],[5.6,feel],[5.95,feel],[6.35,{w:sl,ws:1,d:[-1,.05,.2],pn:[0,-.9,-.4],h:'flat',e:[.4,-1,.2]}],[7.08,{w:sl,ws:1,d:[-1,.05,.2],pn:[0,-.9,-.4],h:'flat',e:[.4,-1,.2]}],[7.52,{w:wr,ws:1,d:[-1,-.02,.06],pn:[0,-1,0],h:'point',e:[.4,-1,.2]},'o'],[7.62,{w:wr.clone().add(V(.006,0,0)),ws:1,d:[-1,-.02,.06],pn:[0,-1,0],h:'point',e:[.4,-1,.2]}],[7.86,{w:grip,ws:1,d:[-1,.12,.0],pn:[0,-1,0],h:'point',e:[.4,-1,.2]},'back'],[8.9,{w:grip.clone().add(V(.004*Math.sin(t*40),.004*Math.sin(t*33),0)),ws:1,d:[-1,.12,0],pn:[0,-1,0],h:'point',e:[.4,-1,.2]}]]);
    P.arms=[L,R];
    look(C.maa,P,V(-2.7,1.2,-1.0),ss(5.6,6.6,t)*(1-ss(7.62,7.85,t)),{});if(t>7.6)look(C.maa,P,V(-2.25,1.45,-.62),ss(7.72,7.98,t));
    P.lean+=.08*ss(6.8,7.3,t)*(1-ss(7.6,7.8,t))-.10*ss(7.62,7.8,t);P.twist=(P.twist||0)-.12*ss(5.8,6.4,t)+.35*ss(7.65,7.95,t)*(1-ss(9,9.4,t));
    P.ex=EX(t,[[0,{open:.52,sm:-.2,wor:.3}],[4.05,{open:.12,ang:.4,mo:.35,sm:-.4}],[4.6,{open:.5,sm:-.3,wor:.3}],[5.17,{open:.1,ang:.4,mo:.35}],[5.5,{open:.55,wor:.2,sm:-.15}],[7.75,{open:1.32,brow:1.1,wor:.4,mo:.55,oo:.5,pup:.78}],[8.6,{open:1.28,brow:1,wor:.5,mo:.25,pup:.8}]]);
  }else if(t<16.4){
    const sl=ss(9.35,9.75,t),dn=ss(11.5,12.0,t);const u=t;
    P.arms=[AR(t,[[9.2,rest],[9.62,{p:[.30,.36,.05],e:[1,-.2,-.6],h:'flat',d:[.1,1,.05],pn:[0,0,1]},'back'],[10.3,{p:[.30,.33,.07],e:[1,-.2,-.6],h:'flat',d:[.1,1,.05],pn:[0,0,1]}],[10.55,{p:[.26,.28,.20],e:[1,-.2,-.6],h:'flat',d:[.1,1,.4],pn:[0,0,1]}],[10.8,{p:[.30,.34,.05],e:[1,-.2,-.6],h:'flat',d:[.1,1,.0],pn:[0,0,1]}],[11.45,{p:[.28,.30,.10],e:[1,-.2,-.6],h:'flat',d:[.1,1,.1],pn:[0,0,1]}],[12.0,{p:[-.13,-.25,.12],e:[1,-.8,0],h:'flat',d:[-1,.25,.1],pn:[0,0,-1]}],[14.6,{p:[-.13,-.25,.12],e:[1,-.8,0],h:'flat',d:[-1,.25,.1],pn:[0,0,-1]}],[15.4,{p:[-.12,-.02,.16],e:[1,-.8,0],h:'flat',d:[-.8,.6,.1],pn:[0,0,-1]}]]),
      AR(t,[[9.0,{w:grip,ws:1,d:[-1,.12,0],pn:[0,-1,0],h:'point',e:[.4,-1,.2]}],[9.5,{w:V(-2.44,1.05,-.86),ws:1,d:[-.4,.2,.8],pn:[0,-1,0],h:'relax',e:[.4,-1,.2]}],[11.5,{w:V(-2.44,1.03,-.86),ws:1,d:[-.4,.2,.8],pn:[0,-1,0],h:'relax',e:[.4,-1,.2]}],[12.1,rest]])];
    const sn=c=>Math.max(0,1-Math.abs(t-c)/.17);const sf=sn(13.25)+sn(13.68)+sn(14.3)*1.2;
    P.lean=(P.lean||0)-.05*sl+.10*ss(10.25,10.5,t)*(1-ss(11.6,12,t));P.dy=(P.dy||0)+.008*sf;
    look(C.maa,P,C.ankur.wp||V(-2.2,1.5,-.6),1-ss(14.35,14.75,t));if(t>14.2)look(C.maa,P,V(-4.6,1.0,.35),ss(14.35,14.8,t));
    P.hp=(P.hp||0)-.16*sf-.03*ss(12.95,13.2,t)*(1-ss(14.3,14.6,t));P.hr=.06*Math.sin(t*1.7)+.08*ss(13,13.3,t)*(1-ss(14.2,14.5,t));
    P.twist=(P.twist||0)-.25*ss(14.4,14.9,t);
    P.ex={...P.ex,...EX(t,[[9,{open:1.28,brow:1,wor:.5,mo:.2,pup:.8}],[9.7,{open:1.15,ang:.9,brow:.2,sm:-.4}],[11.9,{open:1.0,ang:.45,sm:-.35,asym:.3}],[12.9,{open:.85,ang:.1,sm:-.1,brow:.3}],[13.15,{open:.35,brow:.5,sm:-.1,oo:.4}],[13.95,{open:.55,brow:.3,ang:.3,sm:-.2}],[14.25,{open:.4,brow:.5,oo:.4}],[14.75,{open:1.35,brow:1.1,wor:.7,sm:-.5,pup:.68,fear:.7,mo:.12}],[16.4,{open:1.38,brow:1.1,wor:.9,sm:-.6,pup:.62,fear:1}]]),gx:P.ex.gx,gy:P.ex.gy};
  }else{const g=ss(19.2,19.5,t);// runs, then shakes the heap
    const sh=Math.sin(t*21)*(t>19.7&&t<20.85?1:0)*.05*ss(19.7,19.85,t)*(1-ss(20.7,20.85,t));
    const hq=(x,z,y=.98)=>({w:V(x,y+.4*Math.abs(sh),z+sh),ws:1,d:[.8,-.5,.1],pn:[0,-1,0],h:'spread',e:[.6,-.6,-.4]});
    const back=ss(20.9,21.3,t);
    P.arms=[AR(t,[[19.25,walkArms[0]],[19.6,hq(4.74,-1.02,.88)],[20.85,hq(4.74,-1.02,.88)],[21.25,{p:[.12,-.50,.30],h:'spread',e:[.6,-1,0],d:[.2,.3,1],pn:[0,1,0]}],[23.6,{p:[.12,-.50,.30],h:'spread',e:[.6,-1,0],d:[.2,.3,1],pn:[0,1,0]}],[23.85,{p:[.26,-.18,.36],h:'spread',e:[.7,-1,0],d:[.2,.5,1],pn:[0,1,.2]},'back'],[24.6,{p:[.26,-.22,.34],h:'spread',e:[.7,-1,0],d:[.2,.5,1],pn:[0,1,.2]}],[26.2,{p:[.10,-.88,.12],h:'relax'}],[29.1,{p:[.10,-.88,.12],h:'relax'}],[29.62,{w:papaR.clone().add(V(-.06,.10,.13)),ws:1,d:[.3,-.6,-.7],pn:[.5,-.6,.3],h:'grip',e:[.7,-.6,-.2]},'o3']]),
      AR(t,[[19.25,walkArms[1]],[19.6,hq(4.72,-1.30,.88)],[20.85,hq(4.72,-1.30,.88)],[21.25,{p:[.12,-.55,.28],h:'spread',e:[.6,-1,0],d:[.2,.3,1],pn:[0,1,0]}],[23.6,{p:[.12,-.55,.28],h:'spread',e:[.6,-1,0],d:[.2,.3,1],pn:[0,1,0]}],[23.85,{p:[.26,-.22,.36],h:'spread',e:[.7,-1,0],d:[.2,.5,1],pn:[0,1,.2]},'back'],[24.6,{p:[.26,-.26,.34],h:'spread',e:[.7,-1,0],d:[.2,.5,1],pn:[0,1,.2]}],[26.2,{p:[.10,-.88,.12],h:'relax'}],[29.05,{p:[.10,-.88,.12],h:'relax'}],[29.52,{w:papaR.clone().add(V(-.02,.075,.02)),ws:1,d:[.4,-.5,-.6],pn:[.5,-.6,.3],h:'grip',e:[.6,-.8,-.2]},'o3']])];
    const lun=ss(29.05,29.5,t);P.lean=(P.lean||0)+.52*ss(19.35,19.65,t)*(1-back)+.10*ss(23.65,23.85,t)*(1-ss(24.6,25,t))+.50*lun+sh*.4;P.dy=(P.dy||0)-.05*ss(19.35,19.65,t)*(1-back)-.07*lun;P.hz=(P.hz||0)-.05*ss(19.4,19.7,t)*(1-back)-.04*lun;
    if(t>19.6)P.yaw=1.95+.35*lun+.0;
    if(t<19.2)look(C.maa,P,V(5.0,.9,-1.3),.8);else{look(C.maa,P,V(4.95,.95,-1.6),1-ss(26.35,26.6,t)*(1-ss(27.3,27.55,t)));if(t>26.3&&t<27.7)look(C.maa,P,V(4.02,1.5,-.2),ss(26.35,26.65,t)*(1-ss(27.3,27.55,t)));if(t>29)look(C.maa,P,papaR.clone().add(V(.35,.45,.05)),ss(29.7,30,t))}
    P.ex={...P.ex,...EX(t,[[16.4,{open:1.38,brow:1.1,wor:.9,sm:-.5,pup:.62,fear:1,mo:.3}],[19.6,{open:1.2,brow:.7,wor:.9,sm:-.3}],[21.2,{open:1.1,wor:.7,sm:-.4,brow:.4}],[23.0,{open:1.05,ang:.7,sm:-.5}],[23.7,{open:1.3,ang:.9,brow:.3,sm:-.4,pup:.75}],[25.0,{open:1.1,ang:.3,sm:-.3}],[26.4,{open:.62,ang:.25,brow:-.1,sm:-.35}],[27.6,{open:.8,ang:.5,sm:-.4}],[28.6,{open:1.1,brow:.4,sm:-.2}],[29.2,{open:1.42,brow:1.2,wor:.8,pup:.6,fear:.6}],[30.6,{open:1.4,brow:1.2,wor:.9,pup:.62,sm:-.5,mo:.15,sweat:.4}]]),gx:P.ex.gx,gy:P.ex.gy};
  }
  P.ex.blink=t>7.7&&t<8.9||t>14.7&&t<16.4||t>29.2?0:blink(t,3);say(P,'M',t);P.hp=(P.hp||0)+nz(t,4)*.012;P.hr=(P.hr||0)+nz(t*.8,9)*.02;return P}
// ---- ANKUR
const aGo=new Trip([new Go({path:[[1.55,.40],[.2,.05],[-1.3,-.20],[-2.10,-.58]],t0:5.75,t1:7.60,run:1,dec:.25,y1:-2.45,y0:-H}),stand(-2.10,-.58,-2.45,8.2),
  new Go({path:[[-2.10,-.58],[-1.1,-.10],[.5,.12],[2.1,.32],[3.0,.32],[3.65,.12],[4.02,-.22]],t0:16.95,t1:20.05,run:1,y0:-2.45+6.283,y1:2.35})]);
const wristM=V();
function ankur(t){const sp=C.ankur.sp,P={};aGo.apply(P,t,sp);const wa=P.arms;const cw=C.maa.hands[1].wr?C.maa.G.localToWorld(C.maa.hands[1].wr.clone()):grip;
  if(t<16.8){const g=cw.clone().add(V(.055,.012,.045));const hold={w:g,ws:1,d:[-.75,-.05,-.75],pn:[-.3,-.9,.2],h:'grip',e:[.3,-1,-.2]};
    P.arms=[AR(t,[[7.05,wa[0]],[7.56,hold,'o'],[11.6,hold],[12.05,{p:[.10,-.88,.09],h:'relax'}]]),
      AR(t,[[7.2,wa[1]],[7.75,{p:[.20,-.30,.30],h:'spread',e:[.8,-.8,0],d:[.1,.6,.8],pn:[0,.2,1]}],[9.4,{p:[.20,-.34,.28],h:'spread',e:[.8,-.8,0],d:[.1,.6,.8],pn:[0,.2,1]}],[9.68,{p:[.02,.18,.26],h:'spread',e:[1,-.4,0],d:[-.5,.8,.2],pn:[0,0,1]},'back'],[11.2,{p:[.02,.14,.26],h:'spread',e:[1,-.4,0],d:[-.5,.8,.2],pn:[0,0,1]}],[11.9,{p:[.10,-.5,.25],h:'relax',e:[.8,-.8,0],d:[0,.2,1]}],[12.22,{p:[.04,-.02,.30],h:'point',e:[.8,-.8,0],d:[-.15,1,.15],pn:[0,0,1]},'back'],[13.6,{p:[.05,-.04,.29],h:'point',e:[.8,-.8,0],d:[-.15,1,.15],pn:[0,0,1]}],[14.4,{p:[.10,-.70,.16],h:'relax'}]])];
    const fl=ss(9.55,9.75,t)*(1-ss(11.3,11.8,t));P.lean=(P.lean||0)+.14*ss(7.35,7.6,t)*(1-ss(8.9,9.4,t))-.20*fl+.05*ss(12.1,12.4,t);P.dy=(P.dy||0)-.03*ss(7.4,7.6,t)*(1-ss(9,9.4,t))-.05*fl;P.hz=(P.hz||0)-.03*fl;const br=Math.sin(t*9)*.012*ss(7.8,8,t)*(1-ss(12,14,t));P.lean+=br;
    look(C.ankur,P,t<7.4?SW:(C.maa.wp||V(-2.2,1.3,-1.1)),1);if(t>14.5)look(C.ankur,P,V(-4.6,1.0,.35),ss(14.6,14.95,t));
    P.ex={...P.ex,...EX(t,[[0,{open:1.3,brow:.8,wor:.8,sm:-.4,mo:.3,pup:.8}],[7.6,{open:1.38,brow:1,wor:.7,ang:.3,pup:.7}],[9.5,{open:1.35,brow:1.1,wor:.9,sm:-.5}],[9.85,{open:.5,brow:.3,wor:1,sm:-.7}],[11.5,{open:1.1,brow:.4,wor:.7,sm:-.4}],[12.2,{open:1.12,ang:.35,brow:.2,sm:-.2,oo:.2}],[14.8,{open:1.3,wor:.8,brow:.8,sm:-.5,pup:.75}]]),gx:P.ex.gx,gy:P.ex.gy};
  }else{const lu=ss(29.1,29.5,t);
    P.arms=[AR(t,[[19.9,wa[0]],[20.3,{p:[.10,-.86,.12],h:'relax'}],[26.0,{p:[.10,-.86,.12],h:'relax'}],[29.05,{p:[.10,-.86,.12],h:'relax'}],[29.5,{p:[.16,-.12,.50],h:'spread',e:[.7,-.8,0],d:[0,.35,1],pn:[0,.6,1]},'o3']]),
      AR(t,[[19.9,wa[1]],[20.3,{p:[-.05,-.40,.26],h:'grip',e:[.9,-.8,0],d:[-.6,.3,.5],pn:[0,0,-1]}],[25.8,{p:[-.05,-.40,.26],h:'grip',e:[.9,-.8,0],d:[-.6,.3,.5],pn:[0,0,-1]}],[26.75,{p:[.03,.44,.18],h:'flat',e:[1,.1,.3],d:[-1,.25,.02],pn:[0,-.2,-1]}],[27.7,{p:[.03,.42,.18],h:'flat',e:[1,.1,.3],d:[-1,.25,.02],pn:[0,-.2,-1]}],[29.05,{p:[.10,-.7,.16],h:'relax'}],[29.48,{p:[.12,-.06,.52],h:'spread',e:[.7,-.8,0],d:[0,.35,1],pn:[0,.6,1]},'o3']])];
    P.lean=(P.lean||0)+.06*Math.sin(t*3.6)*.25*ss(20,20.3,t)*(1-ss(23,25,t))+.32*lu;P.dy=(P.dy||0)-.06*lu;
    if(t<19.6)look(C.ankur,P,V(4.6,1.0,-.9),.7);else{look(C.ankur,P,V(4.95,.95,-1.6),1);if(t>26.2&&t<27.8)look(C.ankur,P,V(4.12,1.35,-1.02),ss(26.25,26.5,t)*(1-ss(26.75,27.0,t)))}
    P.hp=(P.hp||0)+.14*ss(26.6,26.9,t)*(1-ss(27.8,28.2,t));
    P.ex={...P.ex,...EX(t,[[16.8,{open:1.35,brow:1,wor:.8,mo:.35,pup:.75}],[20.2,{open:1.15,brow:.5,wor:.7,mo:.2}],[23,{open:1.1,wor:.6,sm:-.3}],[26.3,{open:.7,brow:.5,asym:.4,sm:-.4}],[26.9,{open:.08,wor:.6,sm:-.55}],[27.8,{open:.9,wor:.6,sm:-.3}],[29.15,{open:1.42,brow:1.2,wor:.8,pup:.6}],[30.7,{open:1.4,brow:1.2,wor:.9,pup:.62,sm:-.5,mo:.15,sweat:.4}]]),gx:P.ex.gx,gy:P.ex.gy}}
  P.ex.blink=t>7.5&&t<9.4||t>14.6&&t<16||t>29.1?0:blink(t+.9,5);say(P,'A',t);P.hr=(P.hr||0)+nz(t*.9,2)*.02;return P}
// ---- PAPA, asleep under the quilt
function papa(t){const up=K(t,[[28.18,0],[28.52,1,'back']]),pull=K(t,[[27.35,0],[27.62,1,'o3']]);const rch=ss(28.75,29.25,t);const stop=ss(29.45,29.6,t);
  const wig=t>19.7&&t<20.85?Math.sin(t*21)*.03:0;const roll=ss(21.3,21.9,t)*(1-ss(27.2,27.4,t));
  const P={x:4.93+wig*.3,z:-1.08,yaw:0,dy:-.085+.012*Math.sin(t*1.5)+.03*up,pelv:mix(-1.52,-.16,up)-.22*rch,twist:-.95*rch,lean:mix(.10,.14,up)+.02*Math.sin(t*1.5),hp:mix(.12,-.02,up),hr:wig*2,feet:[{x:.12,y:.60,z:.715,p:-1.3,w:.2},{x:-.12,y:.60,z:.715,p:-1.3,w:-.2}],kp:[0,1,.2]};
  if(up>.02){const tg=t<28.75?V(4.4,1.1,3):t<29.6?V(4.26,.72,-1.72):V(4.12,1.35,-1.05);look(C.papa,P,tg,up*(t<28.75?.6:ss(28.75,29.0,t)))}
  const under=[{l:[.20,.80,-.30],e:[1,.2,0],h:'relax'},{l:[-.20,.80,-.30],e:[1,.2,0],h:'relax'}];
  const hold=[{l:[.10,.90,-.46],e:[1,.4,.2],h:'fist',d:[-.4,.2,-1],pn:[0,-1,0]},{l:[-.10,.90,-.46],e:[1,.4,.2],h:'fist',d:[-.4,.2,-1],pn:[0,-1,0]}];
  const sit=[{l:[.27,.86,.22],e:[1,-.3,-.4],h:'grip',d:[-.2,-.5,1],pn:[0,-1,0]},{l:[-.27,.86,.22],e:[1,-.3,-.4],h:'grip',d:[-.2,-.5,1],pn:[0,-1,0]}];
  const wv=V(4.60,1.05+.07*Math.sin(t*9),-1.28+.05*Math.cos(t*9));const pr=papaR.clone().add(V(0,0,0)).lerp(papaR.clone().add(V(.05,.03,.06)),stop).add(V(.004*Math.sin(t*38)*stop,.004*Math.sin(t*31)*stop,0));
  P.arms=[AR(t,[[27.35,under[0]],[27.6,hold[0]],[28.18,hold[0]],[28.5,sit[0]]]),
    AR(t,[[21.45,under[1]],[21.75,{w:wv,ws:1,e:[1,0,0],h:'relax',d:[-.7,.7,0],pn:[0,0,1]}],[22.75,{w:wv,ws:1,e:[1,0,0],h:'relax',d:[-.7,.7,0],pn:[0,0,1]}],[23.1,under[1]],[27.35,under[1]],[27.6,hold[1]],[28.18,hold[1]],[28.5,sit[1]],[28.78,sit[1]],[29.38,{w:pr,ws:1,e:[.7,-.8,0],h:'point',d:[-.55,-.25,-.75],pn:[0,-1,0]},'o'],[31,{w:pr,ws:1,e:[.7,-.8,0],h:'point',d:[-.55,-.25,-.75],pn:[0,-1,0]}]])];
  P.ex={...(P.ex||{}),...EX(t,[[0,{open:0,sm:-.05}],[27.66,{open:0,sm:0}],[27.80,{open:1.42,brow:1.1,pup:.62}],[28.75,{open:1.4,brow:1.1,wor:.5,pup:.62,mo:.1}],[29.5,{open:1.45,brow:1.3,wor:.7,pup:.55,mo:.2}],[31.2,{open:1.4,brow:1.2,wor:.9,pup:.6,sm:-.5}]]),gx:t>30.35?K(t,[[30.35,(P.ex?.gx||0)],[30.5,-.9],[30.95,-.9],[31.1,.7]]):P.ex?.gx||0,gy:P.ex?.gy||0};
  say(P,'P',t);if(t>30.2&&t<30.35)P.ex.blink=1;P._up=up;P._pull=pull;P._roll=roll;P._wig=wig;return P}
// ================= camera: [from,to, fn(u,t)] =================
const hh=(t,a=1)=>[nz(t*1.1,1)*.006*a,nz(t*1.3,5)*.005*a,nz(t,8)*.006*a];
const L3=(a,b,u)=>a.map((v,i)=>mix(v,b[i],u));
const SH=[
 [0,1.55,u=>({p:L3([-5.02,1.27,.52],[-5.12,1.22,.47],u),l:[-5.62,1.02,.35],fov:26,key:[.4,.9,.5]})],
 [1.55,2.55,(u)=>({p:L3([-5.10,1.10,.68],[-5.14,1.09,.62],u),l:[-5.60,1.01,.34],fov:29,key:[.4,.9,.5]})],
 [2.55,3.75,(u)=>({p:L3([-4.92,.98,.50],[-5.06,.96,.44],u),l:[-5.46,.945,.345],fov:mix(24,19,u),key:[.5,.9,.3],black:ss(.93,1,u)})],
 [3.75,6.30,(u,t)=>{const m=C.maa.wp||V(1,1.2,-.7);const a=ss(4.0,4.75,t);return {p:L3([-.75,1.62,.62],[-1.95,1.42,.10],ss(3.9,6.2,t)),l:L3([1.35,1.93,-2.1],[m.x,m.y-.14,m.z],a),fov:mix(19,33,a),key:[-.6,1,.9]}}],
 [6.30,7.56,(u,t)=>({p:L3([-2.36,1.50,-2.06],[-2.42,1.46,-2.02],u),l:L3([-2.38,1.26,-1.0],[-2.46,1.25,-1.0],u),fov:mix(60,52,u),key:[.4,1,.8]})],
 [7.56,8.10,(u,t)=>{const s=.012*Math.max(0,1-(t-7.56)/.35)*Math.sin(t*70);return {p:[-2.97+s,1.46+s,.36],l:[-2.24,1.27+s,-.80],fov:mix(40,36,E.o(u)),key:[-.4,1,.9]}}],
 [8.10,8.98,(u,t)=>{const s=.007*Math.sin(t*60)*(1-u),a=C.ankur.wp||V(-2.1,1.5,-.6);return {p:[-2.66+s,1.47+s,-1.36],l:[a.x-.02,a.y-.09,a.z],fov:mix(37,32,E.o(u)),key:[-.5,1,.9],hide:['maa']}}],
 [8.98,9.42,(u)=>({p:L3([-2.34,1.30,-1.56],[-2.38,1.29,-1.50],u),l:[-2.62,1.205,-1.0],fov:27,key:[.3,1,.7]})],
 [9.42,10.75,(u,t)=>({p:[-1.10,1.46,-.62],l:[-2.15,1.27,-.92],fov:mix(46,42,u),key:[-.4,1,.9]})],
 [10.75,12.02,(u)=>({p:[-1.42,1.44,-1.80],l:[-2.14,1.36,-.72],fov:mix(38,35,u),key:[.5,1,.8]})],
 [12.02,13.0,(u)=>{const a=C.ankur.wp||V(-2.1,1.5,-.6);return {p:[-2.62,1.45,-1.42],l:[a.x-.03,a.y-.07,a.z],fov:mix(33,30,u),key:[-.5,1,.9],hide:['maa']}}],
 [13.0,14.55,(u,t)=>{const a=C.maa.wp||V(-2.2,1.3,-1.1);return {p:[-1.78,1.34,-.34],l:[a.x,a.y-.03,a.z],fov:mix(27,21,u),key:[-.4,1,.8],hide:['ankur']}}],
 [14.55,15.85,(u)=>({p:L3([-2.35,1.34,-.30],[-3.35,1.15,-.05],E.io(u)),l:[-5.55,.98,.33],fov:mix(44,36,u),key:[0,1,0],hide:['ankur','maa']})],
 [15.85,16.42,(u)=>{const a=C.maa.wp||V(-2.2,1.3,-1.1);return {p:[-2.55,1.30,-.42],l:[a.x,a.y-.02,a.z],fov:mix(27,24,u),key:[.4,1,.8],hide:['ankur']}}],
 [16.42,18.55,(u,t)=>{const a=C.maa.wp||V();return {p:[mix(-.7,.6,E.io(u)),1.50,2.25],l:[mix(-2.2,a.x+.35,ss(0,.35,u)),1.05,-.6],fov:50,key:[-.5,1,.8]}}],
 [18.55,20.05,(u,t)=>({p:L3([6.05,1.50,-.35],[5.85,1.38,-.40],u),l:L3([3.2,1.10,.05],[4.35,1.05,-.75],E.io(u)),fov:47,key:[.5,1,.8]})],
 [20.05,21.35,(u)=>({p:[5.72,1.60,.10],l:[4.55,1.0,-1.12],fov:mix(41,38,u),key:[.4,1,.8]})],
 [21.35,23.55,(u,t)=>({p:L3([4.02,1.62,-.05],[4.10,1.55,-.15],u),l:[4.98,.84,-1.46],fov:38,key:[-.4,1,.7],hide:['maa','ankur']})],
 [23.55,24.68,(u)=>{const a=C.maa.wp||V();return {p:[5.02,1.38,-1.72],l:[a.x+.05,a.y-.08,a.z],fov:mix(34,30,E.o(u)),key:[.4,1,.8]}}],
 [24.68,26.30,(u)=>({p:L3([5.10,1.24,.36],[5.05,1.18,.16],u),l:[4.95,.82,-1.4],fov:mix(37,30,E.io(u)),key:[-.3,1,.7],hide:['maa','ankur']})],
 [26.30,27.32,(u)=>({p:[5.32,1.38,-1.15],l:[4.06,1.34,-.62],fov:mix(38,36,u),key:[.4,1,.8]})],
 [27.32,28.17,(u,t)=>({p:L3([4.95,1.42,-1.02],[4.95,1.30,-1.18],E.io(u)),l:[4.93,.80,-1.76],fov:mix(38,31,u),key:[.2,1,.5],hide:['maa','ankur']})],
 [28.17,28.92,(u)=>({p:[4.70,1.34,.22],l:[4.93,mix(1.05,1.27,E.o3(cl(u*2.2))),-1.15],fov:mix(40,34,E.o3(u)),key:[-.4,1,.8],hide:['maa','ankur']})],
 [28.92,29.44,(u)=>({p:L3([3.62,1.22,-2.08],[3.68,1.20,-2.06],u),l:[4.60,1.08,-1.38],fov:56,key:[.4,1,.8]})],
 [29.44,30.42,(u,t)=>{const s=.010*Math.max(0,1-(t-29.5)/.3)*Math.sin(t*75);return {p:[4.74+s,1.44+s,-2.09],l:[4.46,1.14+s,-1.0],fov:mix(66,61,E.o(u)),key:[.3,1,.8]}}],
 [30.42,END,(u)=>({p:L3([3.70,1.04,-2.07],[3.74,1.06,-2.05],u),l:[4.60,1.12,-1.18],fov:mix(52,48,u),key:[.3,1,.8]})]];SH.forEach(q=>{const f=q[2];q[2]=(u,t)=>({fi:.80,...f(u,t)})});
const NAME={M:['मम्मी','#ff9db0'],A:['अंकुर','#8fe08f'],P:['पापा','#ffb061']};
export function frame(ft){const t=tmap(ft);upd(t);const pb=S.P;
  // props
  const rise=ss(0,1.45,t),flow=ss(1.35,2.5,t);pb.milk.position.y=.052+.036*rise;pb.milk.scale.set(1+.10*ss(.6,1.4,rise),.12+.40*ss(.5,1,rise)*(1-.25*flow)+.03*Math.sin(t*13)*rise*(t<2.4?1:0),1+.10*ss(.6,1.4,rise));
  pb.setSpill(cl((t-1.32)/1.15));
  pb.flame.forEach((f,i)=>{const a=Math.sin(i/14*6.283);const off=1.78+.45*((i*5)%14)/14;const on=1-ss(off,off+.12,t);f.visible=on>.02;const k=on*(.85+.35*Math.sin(t*31+i*2.3)+.2*Math.sin(t*47+i));f.scale.set(1,Math.max(.05,k),1);f.material.color.setHex(t>1.7&&t<2.25&&i%3==0?0xffb347:0x5fb4ff)});
  S.fl.visible=t<2.5;S.fl.intensity=(1-ss(1.8,2.3,t))*(.10+.02*Math.sin(t*29));pb.knob[0].rotation.z=H;pb.setClock(220,t%60+12);S.jetAt(t,ss(2.0,2.5,t)*(t<4?.72:1));S.gasAt(t,ss(2.6,5,t)*.62+ (t>14.5&&t<15.9?.25:0));
  pb.lampG.rotation.set(0,0,0);
  // people
  const wp=n=>{const c=C[n];c.G.updateMatrixWorld(true);c.wp=c.G.localToWorld(c.head.clone())};
  for(let k=0;k<2;k++){C.maa.update(maa(t),t);wp('maa');C.ankur.update(ankur(t),t);wp('ankur')}
  const pp=papa(t);C.papa.update(pp,t);wp('papa');
  {const G=C.papa.G;const w=(x,y,z)=>[4.93+x,y,-1.08+z];const u=pp._up,rl=pp._roll*.10+.03*ss(25.3,25.7,t)*(1-ss(27,27.3,t));const bz=.022*Math.sin(t*2.6)*(1-u);const caps=[[...w(.10,.70,.05),...w(.12,.66,.66),.085],[...w(-.10,.70,.05),...w(-.12,.66,.66),.085],[...w(.12,.72,.70),...w(-.12,.72,.70),.055]];
   if(u<.5){caps.push([...w(rl,.71+bz,.02),...w(rl,.73+bz*1.4,-.42),.205],[...w(rl,.76,-.71),...w(rl,.76,-.74),.15]);if(t<27.4)caps.push([...w(.26,.70,-.1),...w(.28,.70,-.4),.09],[...w(-.26,.70,-.1),...w(-.28,.70,-.4),.09])}else caps.push([...w(.16,.70,.04),...w(-.16,.70,.04),.10]);
   let z0=mix(-1.99,-1.60,pp._pull);z0=mix(z0,-.98,ss(0,.8,u));if(t>21.5&&t<23.2)z0+=0;S.setQuilt({z0,caps,wob:pp._wig*20+u*2})}
  // camera
  let s=SH[SH.length-1];for(const q of SH)if(t>=q[0]&&t<q[1])s=q;const o=s[2]((t-s[0])/(s[1]-s[0]),t);const j=hh(t,o.shake||1);o.p=o.p.map((v,i)=>v+j[i]);o.l=o.l.map((v,i)=>v+j[2-i]*.6);
  for(const n in C)C[n].G.visible=!(o.hide||[]).includes(n);if(t<3.7){for(const n in C)C[n].G.visible=false}if(t<18.5)C.papa.G.visible=false;{const c=C.papa,u=pp._up>.05,all=t>27.3,wave=t>21.4&&t<23.15;const set=(o,v)=>o.visible=v;set(c.H,all);set(c.neck.m,all);set(c.torso.m,u);c.colr&&0;for(const i of[0,1]){set(c.legs[i].m,false);set(c.sho[i],false);const v=all||(wave&&i==1);set(c.sleeve[i].m,v);set(c.fore[i].m,v);set(c.hands[i].g,v)}for(const m of c.colm||[])set(m,u)}S.quilt.visible=t>=18.5;pb.ceil.visible=true;
  const cap=[];for(const l of D.L)if(t>=l.t-.02&&t<l.t+Math.max(l.d,.72)+.06)cap.push([...NAME[l.w],l.x]);S.caption(cap,t>2.12&&t<=3.75?'गैस खुली रह गई...':t>3.85&&t<7.5?'रात 3:40':'');S.render(o)}

trips.maa=mGo;trips.ankur=aGo;export const cast=C;
