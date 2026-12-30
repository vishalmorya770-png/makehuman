import * as X from './kit.js';import * as R from './props.js';const {T,V,cl,mix,ss,cu,two,ots,cam,hold,nz}=X;
const D=await (await fetch('s2.json')).json(),m=D.m;const S=new X.Scene(D,['pinky','ankur','maa','papa'],{mood:{pinky:'neu',ankur:'worry',maa:'worry',papa:'worry'},
 gaze:{pinky:[[m.clock-.1,[1.35,1.95,-2.1],m.beat-3.5],[m.sil+.1,'papa',m.sil+.75],[m.sil+.75,[1.35,1.95,-2.1],m.sil+1.5]],ankur:[[m.clock+.12,[1.35,1.95,-2.1],m.clock+2.2],[m.look+.5,'maa']],maa:[[m.clock+.2,[1.35,1.95,-2.1],m.clock+2.0],[m.beat+.1,[2.4,.85,-1.2],m.beat+.55],[m.look-.1,'ankur',m.look+1.1],[m.still-.3,'papa']],papa:[[m.clock+.28,[1.35,1.95,-2.1],m.clock+1.9],[m.look+.1,'ankur',m.look+1.2],[m.still+.1,[1.6,.1,-.9],m.still+1.6],[m.sil+.2,[.7,.1,-.5],m.sil+1.6]]},
 face:{papa:[[m.still,'guilt',m.still+1.9],[m.sil,'guilt']],pinky:[[m.sil,'neu'],[m.sil+.75,'worry',m.sil+1.7]],maa:[[m.sil,'shock',m.sil+1.7]],ankur:[[m.sil,'shock',m.sil+2.2],[m.clock,'fear',m.clock+1.6]]}});
export {S};export const trips={},cast=S.C;S.Stage=S.S;const P=S.P;
const pl=R.pillow();S.S.sc.add(pl);
S.add('pinky',{at:[.20,.32,2.95],arms:[[[0,'hug']],[[0,'hug']]]});S.add('ankur',{at:[-.70,-.55,1.55]});S.add('maa',{at:[.42,-.95,.35]});S.add('papa',{at:[1.42,-.35,-1.45],arms:[[[0,'A'],[m.still+.2,'A'],[m.still+.5,'neck'],[m.still+1.6,'neck'],[m.still+2.0,'A']],[[0,'A']]]});
S.post.push(t=>{const a=X.palm(S,'pinky',0),b=X.palm(S,'pinky',1);const c=S.C.pinky;const f=V(Math.sin(S.act.pinky.P.yaw),0,Math.cos(S.act.pinky.P.yaw));const p=a.lerp(b,.5).addScaledVector(f,-.02);R&&X.place(pl,[p.x,p.y+.02,p.z],[-.1,S.act.pinky.P.yaw,.12])});
S.pre.push(t=>{P.setClock(222,t+4);S.S.gasAt(t+40,.75);S.S.jetAt(t,1);P.knob[0].rotation.z=Math.PI/2;P.setSpill(1);P.flame.forEach(f=>f.visible=false);S.S.fl.visible=false;S.S.quilt.visible=false;P.milk.scale.set(1.1,.4,1.1);P.milk.position.y=.075});
const c=(...a)=>S.cut(...a);
c(0,cam({p:[-1.7,1.75,2.2],p2:[-1.35,1.6,1.75],l:[.45,.95,-.5],fov:46}));
c(S.t(1)-.1,cu('ankur',{a:28,size:.68}));c(S.t(2)-.15,cu('pinky',{a:-20,size:.60}));
c(m.clock+.05,cam({p:[1.0,1.75,-.6],p2:[1.12,1.80,-.95],l:[1.35,1.94,-2.1],fov:34,fov2:30}));
c(m.clock+.95,cam({p:[1.62,1.95,-1.95],l:[.15,1.05,-.25],fov:56,fov2:52}));
c(S.t(3)+1.75,cu('ankur',{a:-16,size:.60,push:.16}));c(S.t(3)+3.9,cu('pinky',{a:18,size:.56,push:.1}));
c(S.t(4)-.35,cu('maa',{a:-24,size:.62}));c(m.look+.02,ots('maa','ankur',{size:1.0,s:-1}));
c(S.t(6)-.25,two('maa','papa',{size:1.05,s:1,d:1.8}));c(m.still+.15,cu('papa',{a:24,size:.60,push:.08}));
c(S.t(7)-.1,cu('maa',{a:30,size:.60}));c(S.t(8)-.3,cu('papa',{a:-18,size:.66}));c(S.t(8)+1.9,cam({p:[-.95,1.62,-.9],p2:[-1.02,1.68,-1.25],l:[-1.15,1.68,-2.1],fov:30,fov2:27}));
c(S.t(9)-.15,cu('maa',{a:24,size:.54,push:.08}));c(S.t(10)-.45,cu('papa',{a:16,size:.56,push:.1}));
c(m.sil+.05,cam({p:[-1.2,1.5,1.3],l:[.55,1.1,-.45],fov:47,fov2:43}));c(m.sil+.75,cu('pinky',{a:24,size:.52,push:.06}));
c(S.t(12)-.35,cu('maa',{a:-20,size:.58}),{shake:0});c(S.e(12)-.25,cam({p:[-1.9,1.5,1.9],l:[.3,1.05,-.9],fov:50}));
export const END=D.end;export const frame=t=>S.frame(t);
