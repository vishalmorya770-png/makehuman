// things that are the same in every night scene
import * as X from './kit.js';import * as R from './props.js';const {T,V}=X;
export async function open(n,cast,o){const D=await (await fetch(n+'.json')).json();const S=new X.Scene(D,cast,typeof o=='function'?o(D.m,D):o);return S}
export const night=(S,min,o={})=>{const P=S.P;S.pre.push(t=>{P.setClock(min,t%60+(o.sec||3));S.S.gasAt(t+min*7,o.gas??.8);S.S.jetAt(t,o.jet??1);P.knob[0].rotation.z=o.knob?o.knob(t):Math.PI/2;P.setSpill(o.nospill?0:1);P.flame.forEach(f=>f.visible=false);S.S.fl.visible=false;S.S.quilt.visible=false;P.milk.scale.set(1.1,.4,1.1);P.milk.position.y=.075})};
export const brokenWindow=S=>{const P=S.P;P.glass.visible=false;[4,5].forEach(i=>P.tapes.children[i].visible=false);S.pre.push(t=>P.cur.forEach((c,i)=>{c.rotation.x=.07+.05*Math.sin(t*2.1+i*1.3)+.02*Math.sin(t*5+i);c.rotation.z=(i?1:-1)*.05*Math.sin(t*1.7)}))};
export const byDay=(S,min,o={})=>{const P=S.P;S.pre.push(t=>{P.setClock(min,t%60);S.S.gasAt(t,0);S.S.jetAt(t,0);P.knob.forEach(k=>k.rotation.z=0);P.setSpill(o.spill?1:0);P.pan.visible=!o.nopan;P.flame.forEach(f=>f.visible=false);S.S.fl.visible=false;S.S.quilt.visible=false;P.milk.scale.set(1.1,.4,1.1);P.milk.position.y=.075})};
export const noHandle=S=>{S.P.handle.visible=false;S.P.spindle.visible=false;S.P.peg.visible=true};
