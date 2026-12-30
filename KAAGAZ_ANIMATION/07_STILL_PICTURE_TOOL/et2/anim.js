import {T,V,cl,mix,ss,rnd} from './core.js';
export const E={io:u=>u*u*(3-2*u),i:u=>u*u,o:u=>1-(1-u)*(1-u),o3:u=>1-Math.pow(1-u,3),l:u=>u,back:u=>{const c=1.6;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)},ant:u=>{const c=1.4;return u*u*((c+1)*u-c)},sp:u=>1-Math.exp(-6*u)*Math.cos(9*u)*(1-u)};
// key track: [[t,v,ease?],...] numbers or arrays
export const K=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=0;i<k.length-1;i++)if(t<k[i+1][0]){const a=k[i],b=k[i+1],u=(b[2]?E[b[2]]:E.io)((t-a[0])/(b[0]-a[0]));return Array.isArray(a[1])?a[1].map((q,j)=>mix(q,b[1][j],u)):mix(a[1],b[1],u)}return k[k.length-1][1]};
// arm track: [[t,armSpec,ease,arc],...]
export const AR=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=0;i<k.length-1;i++)if(t<k[i+1][0]){const a=k[i],b=k[i+1];return {a:a[1],to:b[1],u:(b[2]?E[b[2]]:E.io)((t-a[0])/(b[0]-a[0])),arc:b[3]}}return k[k.length-1][1]};
export const nz=(t,s=0)=>(Math.sin(t*1.31+s*1.7)+Math.sin(t*2.17+s*3.1)*.6+Math.sin(t*3.73+s*.7)*.35)/1.95;
const wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
// ---- path: points -> arc length curve
export class Path{constructor(p){this.p=p;const c=p.length>2?new T.CatmullRomCurve3(p.map(a=>V(a[0],0,a[1])),false,'centripetal'):new T.LineCurve3(V(p[0][0],0,p[0][1]),V(p[1][0],0,p[1][1]));this.c=c;c.arcLengthDivisions=200;this.L=c.getLength()}
  at(s){const u=cl(s/this.L);const q=this.c.getPointAt(u),d=this.c.getTangentAt(u);return {x:q.x,z:q.z,yaw:Math.atan2(d.x,d.z)}}}
// ---- one journey: stands before t0, moves t0..t1 along the path, stands after. feet are planted in the world.
export class Go{constructor(o){Object.assign(this,{lane:.085,run:0,acc:.35,dec:.35,...o});this.P=new Path(o.path);this.D=this.t1-this.t0;
    const a=this.acc,b=this.dec,D=this.D;this.vm=this.P.L/(D-a/2-b/2);this.stride=this.stride||(this.run?Math.min(1.9,Math.max(1.1,this.vm*.62)):Math.max(.62,Math.min(1.3,this.vm*.98)))*(this.k||1);const n=Math.max(1,Math.round(this.P.L/this.stride*2)/2);this.stride=this.P.L/n;
    this.y0=this.y0??this.P.at(0).yaw;this.y1=this.y1??this.P.at(this.P.L).yaw}
  s(t){t=cl(t-this.t0,0,this.D);const a=this.acc,b=this.dec,D=this.D,v=this.vm;if(t<a)return v*t*t/(2*a);if(t<D-b)return v*(t-a/2);const r=D-t;return this.P.L-v*r*r/(2*b)}
  v(t){const e=.02;return (this.s(t+e)-this.s(t-e))/(2*e)}
  yaw(t){const s=this.s(t);const y=this.P.at(s+.10*(this.v(t)/this.vm)).yaw;const u0=ss(this.t0-.18,this.t0+.32,t),u1=ss(this.t1-.35,this.t1+.22,t);let r=this.y0+wrap(y-this.y0)*u0;return r+wrap(this.y1-r)*u1}
  foot(i,t,sp){const S=this.stride,duty=this.run?.38:.62;const s=this.s(t),L=this.P.L;const side=i?-1:1;const ln=this.lane*(sp.hw/.075)*(this.run?.7:1);
    const pl=k=>{// k-th plant of this foot
      const c=(k+(i?.5:0)+duty/2)*S;const q=this.P.at(cl(c,0,L));const y=c<=0?this.y0:c>=L?this.y1:q.yaw;return [q.x+Math.cos(y)*side*ln,q.z-Math.sin(y)*side*ln,y+side*.10]};
    const ph=s/S-(i?.5:0);const k=Math.floor(ph),f=ph-k;let x,z,w,y=0,p=0;const A=pl(k),B=pl(k+1);
    if(f<duty){[x,z,w]=A;const off=(f-duty*.5)/duty*2;const run=this.run;p=off>.45?mix(0,run?1.0:.62,(off-.45)/.55):off<-.72?mix(-(run?.15:.30),0,(off+1)/.28):0;const c=(k+(i?.5:0)+duty/2)*S;const g=cl(Math.min(c/(.35*S),1))*cl((L-c)/(.2*S));p*=c<=0?cl(s/(.3*S)):1;if(c>=L)p=Math.min(p,0)*0;if(p>0)y=Math.sin(p)*.10}
    else{const u=(f-duty)/(1-duty),e=E.io(u);x=mix(A[0],B[0],e);z=mix(A[1],B[1],e);w=A[2]+wrap(B[2]-A[2])*e;const d=Math.hypot(B[0]-A[0],B[1]-A[1]);const h=Math.min(1,d/(.6*S));y=Math.sin(Math.PI*u)*(this.run?.17:.075)*h+(1-u)*Math.sin(this.run?1:.62)*.10*(d>.01?1:0);p=mix(this.run?1.0:.62,-(this.run?.15:.30),ss(.1,.95,u))*h}
    // settle into the standing place
    const e1=ss(this.t1-.10+(i?.10:0),this.t1+.22+(i?.10:0),t);if(e1>0){const q=this.P.at(L),y1=this.y1,X=q.x+Math.cos(y1)*side*ln*1.05,Z=q.z-Math.sin(y1)*side*ln*1.05;const d=Math.hypot(X-x,Z-z);y=mix(y,0,e1)+Math.sin(Math.PI*e1)*Math.min(.05,d*.35);x=mix(x,X,e1);z=mix(z,Z,e1);p*=1-e1;w=w+wrap(y1+side*.13-w)*e1}
    return {x,y,z,p,w}}
  // adds root + feet + body motion into P
  apply(P,t,sp){const s=this.s(t),q=this.P.at(s),y=this.yaw(t),v=this.v(t)/(this.run?3.2:1.25),S=this.stride,ph=s/S*2*Math.PI,m=cl(this.v(t)/this.vm)*(this.mk??1);P.x=q.x;P.z=q.z;P.yaw=y;const c=Math.cos(y),n=Math.sin(y);
    const du=this.run?.38:.62;P.feet=[0,1].map(i=>{const f=this.foot(i,t,sp);const dx=f.x-q.x,dz=f.z-q.z;return {x:dx*c-dz*n,z:dx*n+dz*c,y:f.y,p:f.p,w:wrap(f.w-y)}});
    const o=2*Math.PI*du/2;const st=Math.cos(2*(ph-o));// +1 when a foot is under the body
    P.dy=(P.dy||0)+(this.run?(-.055+ -.030*st)*m:(-.020+.016*st)*m)-.004;P.hx=(P.hx||0)+Math.cos(ph-o)*(this.run?.012:.022)*m;const sw=Math.sin(ph-o+.0);
    P.lean=(P.lean||0)+(this.run?.26:.055)*m;P.pelv=(P.pelv||0)+(this.run?.06:.0)*m;P.twist=(P.twist||0)+sw*(this.run?.22:.11)*m*-1;P.side=(P.side||0)+Math.cos(ph-o)*-.02*m;
    if(!P.arms){const r=this.run,A=(r?.27:.17)*m;const arm=(k)=>r?{p:[mix(.075,.10,m),mix(-.93,-.56,m),mix(.10,.16,m)+k*A],e:[.35,-.2,-1],h:m>.4?'fist':'relax'}:{p:[.085,-.92+.03*Math.abs(k)*m,.07+k*A],h:'relax'};P.arms=[arm(sw),arm(-sw)]}
    P._sw=sw;P._m=m;P._f=this.run?m:0;P._ph=ph;return P}}
// several journeys one after another
export class Trip{constructor(gs){this.g=gs}apply(P,t,sp){let g=this.g[0];for(const q of this.g)if(t>=q.t0-.18)g=q;return g.apply(P,t,sp)}pos(t){let g=this.g[0];for(const q of this.g)if(t>=q.t0-.18)g=q;const q=g.P.at(g.s(t));return V(q.x,0,q.z)}}
export const stand=(x,z,yaw,t0=-99)=>new Go({path:[[x,z],[x+Math.sin(yaw)*.001,z+Math.cos(yaw)*.001]],t0:t0-.001,t1:t0,acc:.0002,dec:.0002,y0:yaw,y1:yaw,mk:0});
// look at a world point: head takes most, eyes the rest
export const look=(ch,P,tg,k=1,o={})=>{const h=ch.head?ch.head.clone():V(0,1.4,0);const y=P.yaw||0,c=Math.cos(y),n=Math.sin(y);const hx=(P.x||0)+h.x*c+h.z*n,hz=(P.z||0)-h.x*n+h.z*c,hy=(P.y||0)+h.y;const dx=tg.x-hx,dy=tg.y-hy,dz=tg.z-hz;const lx=dx*c-dz*n,lz=dx*n+dz*c;const yw=wrap(Math.atan2(lx,lz)),pt=-Math.atan2(dy,Math.hypot(lx,lz));const hk=o.head??.78;const tw=(P.twist||0);const hy1=cl((yw-tw)*hk,-1.15,1.15),hp1=cl(pt*.75,-.6,.6)-(P.lean||0)*.35-(P.pelv||0);
  P.hy=mix(P.hy||0,hy1,k)+(o.dy||0);P.hp=mix(P.hp||0,hp1,k)+(o.dp||0);const ex=P.ex=P.ex||{};ex.gx=mix(ex.gx||0,cl((yw-tw-hy1)*1.5,-.78,.78),k);ex.gy=mix(ex.gy||0,cl((pt-(P.hp+(P.lean||0)*.35+(P.pelv||0)))*1.4,-.8,.8),k);return P};
export const blink=(t,s)=>{let b=0;const p=2.7+((s*7919)%13)/10;for(let k=Math.floor(t/p)-1;k<=t/p+1;k++){const c=k*p+((Math.abs(Math.sin(k*12.98+s*78.2))*43758.5)%1)*p*.7;b=Math.max(b,1-Math.abs((t-c)/.075));const d=c+.24;if((k*31+s*3)%5==0)b=Math.max(b,1-Math.abs((t-d)/.07))}return cl(b*1.35)};
