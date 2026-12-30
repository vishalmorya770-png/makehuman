import * as X from './kit.js';import * as R from './props.js';import * as B from './base.js';const {T,V,cl,mix,ss,cu,two,ots,cam,ins,hold,nz,K}=X;
const PI=Math.PI,H=PI/2,knot=[-5.10,.46,.60],reg=[-5.28,.60,.98],pan=[-5.5,1.0,.35];
const S=await B.open('s4',['papa','ankur','maa','pinky'],m=>({mood:{papa:'worry',ankur:'worry',maa:'worry',pinky:'neu'},
 gaze:{papa:[[-9,knot,1.6],[2.2,knot,3.4],[m.tight,knot,m.tight+1.9],[m.turn-.2,reg,m.turn+2.2],[m.cloth,knot,m.stare+3]],ankur:[[-9,knot,.9],[m.tight+.6,knot,m.tight+1.6],[m.turn,reg,m.turn+1.9],[m.cloth,knot,m.rise+4.3]],pinky:[[-9,pan,m.rise+4.2],[m.stare,pan,m.stare+1.5],[m.stare+1.5,[-3.3,1.0,1.7],m.stare+2.0],[m.stare+2.0,[-2.6,1.0,.6]]],maa:[]},
 face:{papa:[[m.tight,'sad',m.tight+1.9],[m.turn,'fear',m.turn+2],[m.cloth,'strain',m.rise+2]],ankur:[[m.tight,'sad',m.tight+1.9],[m.cloth,'ang',m.rise+4]],pinky:[[m.stare,'sus',m.stare+1.6],[m.stare+1.6,'worry']],maa:[[m.stare,'worry']]}}));
export {S};export const trips={},cast=S.C;const P=S.P,m=S.m;B.night(S,227,{gas:1.0,jet:1.3});B.brokenWindow(S);B.noHandle(S);
const rag=[];for(let i=0;i<3;i++){const g=X.mesh(new T.TorusGeometry(.040+.006*i,.016,10,22),X.toon({color:[0xd8d2c2,0xc9c2b0,0xe2dccb][i]}));g.position.set(-5.10+.012*i,.46+.02*i,.60-.02*i);g.rotation.set(.9+.2*i,.3*i,.2);S.S.sc.add(g);rag.push(g)}
const kn=(dx,dy,dz,h='grip')=>()=>({w:V(knot[0]+dx,knot[1]+dy,knot[2]+dz),ws:1,d:[-1,-.1,.1],pn:[0,-1,0],h,e:[.7,-.5,.2]});
const rg=t=>({w:V(reg[0]+.09,reg[1]+.05+.015*Math.sin(t*7),reg[2]+.02*Math.cos(t*7)),ws:1,d:[-.9,-.4,.1],pn:[Math.sin(t*3.5)*.6,-1,0],h:'grip',e:[.7,-.4,.2]});
const wr=k=>t=>({w:V(knot[0]+.07+.04*Math.cos(t*6+k),knot[1]+.05+.05*Math.sin(t*6+k),knot[2]+.03*k),ws:1,d:[-1,-.1,0],pn:[0,-1,0],h:'grip',e:[.7,-.5,.2]});
S.add('papa',{at:[-4.66,.52,-H],stiff:1,pose:[[-9,'kneel']],arms:[[[0,kn(.10,.03,.06)],[m.cloth,kn(.10,.03,.06)],[m.cloth+.35,wr(0)],[m.rise+1.5,wr(0)],[m.rise+2,kn(.10,.03,.06)]],[[0,kn(.11,.0,-.05)],[m.turn-.35,kn(.11,.0,-.05)],[m.turn,rg],[m.cloth-.3,rg],[m.cloth+.3,wr(2.6)],[m.rise+1.5,wr(2.6)],[m.rise+2,kn(.11,.0,-.05)]]],body:(P,t)=>{P.lean=(P.lean||0)+.22+.04*Math.sin(t*6)*ss(m.cloth,m.cloth+.3,t);const k=ss(m.tight,m.tight+.4,t)*(1-ss(m.tight+1.7,m.tight+2,t));P.lean+=.06*k;P.dy-=.01*k}});
S.add('ankur',{at:[-4.72,1.52,-2.55],stiff:1,pose:[[-9,'kneel']],body:(P,t)=>{P.lean=(P.lean||0)+.10}});
S.add('maa',{at:[-2.5,.0,-H],walk:[{t:m.tight+1.2,t1:m.tight+2.25,path:[[-3.05,.02]],y1:-H}],gone:t=>t<m.tight+1.1});
S.add('pinky',{at:[-2.3,.25,-H],walk:[{t:m.rise+2.4,t1:m.rise+4.3,path:[[-2.9,-.10],[-3.55,-.18]],y1:-1.25}],gone:t=>t<m.rise+2.2});
S.pre.push(t=>{P.regk.rotation.y=t<m.turn?0:(t-m.turn)*5.2*(1-ss(m.cloth-.4,m.cloth,t)*.0)*(t<m.cloth?1:0);P.setPipe(.6,t);rag.forEach((g,i)=>g.visible=t>m.cloth+.4+i*.5)});
const c=(...a)=>S.cut(...a);
c(0,cam({p:[-3.5,1.15,1.95],p2:[-3.7,1.0,1.8],l:[-4.95,.55,.85],fov:42,fov2:37}));c(S.t(0)+.45,cam({p:[-4.98,.80,1.28],p2:[-5.0,.76,1.2],l:[-5.08,.47,.60],fov:30}),{hide:['ankur']});c(S.t(0)+1.55,cu('ankur',{a:-24,size:.60}));
c(S.t(1)-.2,cu('papa',{a:26,size:.60}));c(S.t(2)-.18,cu('ankur',{a:-18,size:.50}));c(S.t(3)-.45,cu('papa',{a:20,size:.50,push:.1}));c(S.t(4)-.2,cu('ankur',{a:-28,size:.54,push:.12}));
c(m.tight+.02,cam({p:[-5.02,.72,1.18],p2:[-5.03,.70,1.12],l:[-5.08,.47,.60],fov:26}),{hide:['ankur']});c(m.tight+1.0,cu('papa',{a:32,size:.48}));
c(S.t(5)-.35,cam({p:[-4.6,1.20,1.10],l:[-3.05,1.25,.02],fov:38}),{hide:['ankur','papa']});c(m.turn-.02,cam({p:[-4.82,.92,1.42],p2:[-4.86,.88,1.38],l:[-5.26,.60,.98],fov:36,fov2:31}),{hide:['ankur']});c(m.turn+1.15,cu('papa',{a:24,size:.56}));
c(S.t(6)+.75,cu('maa',{a:16,size:.62}),{hide:['ankur']});c(S.t(8)-.25,cu('papa',{a:18,size:.54}));
c(m.cloth-.02,cam({p:[-4.96,.86,1.42],p2:[-4.98,.80,1.35],l:[-5.06,.48,.60],fov:34}),{hide:['ankur']});
c(m.rise-.1,(u,t)=>{const v=X.E.io(cl(u*1.35));return {p:X.L3([-3.75,.95,.95],[-4.55,1.42,.72],v),l:X.L3([-5.0,.62,.80],[-5.55,.985,.34],v),fov:mix(46,24,v),key:[.4,1,.8]}},{keep:['papa','ankur']});
c(S.t(9)-.4,cu('pinky',{a:24,size:.62}));c(S.t(9)+1.9,cam({p:[-3.35,1.15,-.35],l:[-4.9,.75,.9],fov:44}),{hide:['pinky']});c(S.t(10)+.35,cu('ankur',{a:-150,y:-2.55+PI,size:.62}),{at:.5});
c(S.t(11)-.1,cu('pinky',{a:-20,size:.56}));c(S.t(12)-.1,two('ankur','pinky',{s:-1,size:1.2,d:1.8}));
c(m.stare+.02,cu('pinky',{a:16,size:.50,push:.08}));c(m.stare+1.0,cam({p:[-3.9,1.05,.0],p2:[-4.3,1.02,.12],l:[-5.45,.95,.34],fov:28,fov2:24}),{hide:['papa','ankur']});c(m.stare+1.75,cu('pinky',{a:-26,size:.54}),{at:.75});
export const END=S.D.end;export const frame=t=>S.frame(t);
