import * as T from './three.js';
export {T};
export const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z), cl=(x,a=0,b=1)=>x<a?a:x>b?b:x, mix=(a,b,t)=>a+(b-a)*t, ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const spline=(p)=>{ // p: [[t,v],...] smooth monotone-ish
  return t=>{let i=0;while(i<p.length-2&&t>p[i+1][0])i++;const [t0,a]=p[i],[t1,b]=p[i+1];const pa=p[i-1]||p[i],pb=p[i+2]||p[i+1];const h=t1-t0||1,m0=i?(b-pa[1])/(t1-pa[0])*h:(b-a),m1=p[i+2]?(pb[1]-a)/(pb[0]-t0)*h:(b-a);const u=cl((t-t0)/h),u2=u*u,u3=u2*u;return (2*u3-3*u2+1)*a+(u3-2*u2+u)*m0+(-2*u3+3*u2)*b+(u3-u2)*m1}};
const gd=new Uint8Array(64*4);for(let i=0;i<64;i++){const u=i/63;const k=Math.round(255*(.26+.74*Math.pow(Math.max(0,Math.min(1,(u-.30)/.66)),.92)));gd.set([k,k,k,255],i*4)}
export const grad=new T.DataTexture(gd,64,1,T.RGBAFormat);grad.minFilter=grad.magFilter=T.LinearFilter;grad.needsUpdate=true;
export const CH={on:false,gain:{value:1.3},rim:{value:new T.Color(0,0,0)},dir:{value:new T.Vector2(1,.4)},tint:{value:new T.Color(1,1,1)}};
export const toon=(o)=>{const m=new T.MeshToonMaterial({gradientMap:grad,...o});if(CH.on){m.onBeforeCompile=s=>{s.uniforms.uG=CH.gain;s.uniforms.uR=CH.rim;s.uniforms.uD=CH.dir;s.fragmentShader='uniform float uG;uniform vec3 uR;uniform vec2 uD;\n'+s.fragmentShader.replace('#include <opaque_fragment>','outgoingLight*=uG;outgoingLight=mix(outgoingLight,.70+(outgoingLight-.70)*.30,step(vec3(.70),outgoingLight));{float rf=1.-abs(dot(normal,normalize(vViewPosition)));outgoingLight+=uR*(.25+diffuseColor.rgb)*smoothstep(.42,.98,rf)*1.25*smoothstep(.0,.35,dot(normal.xy,uD));}\n#include <opaque_fragment>')};m.customProgramCacheKey=()=>'ch'}return m};
export const INK={value:.0010};
export const inkMat=(k=1,color=0x1b1020)=>new T.ShaderMaterial({side:T.BackSide,uniforms:{w:INK,k:{value:k},c:{value:new T.Color(color)}},vertexShader:`uniform float w,k;void main(){vec4 p=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);p.xyz+=n*w*k*clamp(-p.z,.6,5.);gl_Position=projectionMatrix*p;}`,fragmentShader:`uniform vec3 c;void main(){gl_FragColor=vec4(c,1.);}`});
const INKM=inkMat();
export const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=2;return t};
export const mesh=(g,m,ink=1)=>{const o=new T.Mesh(g,m);o.castShadow=o.receiveShadow=true;if(ink){const k=new T.Mesh(g,ink===1?INKM:inkMat(ink));k.castShadow=false;o.add(k);o.ink=k}return o};
const _a=new T.Vector3(),_b=new T.Vector3();
// ---------- a skin stretched over rings, rebuilt each frame ----------
export class Loft{
  constructor(nr,ns,mat,ink=1){this.nr=nr;this.ns=ns;const R=nr+2,C=ns+1;this.R=R;this.C=C;const g=this.g=new T.BufferGeometry();this.p=new Float32Array(R*C*3);this.n=new Float32Array(R*C*3);const uv=new Float32Array(R*C*2);this.uv=uv;
    for(let i=0;i<R;i++)for(let j=0;j<C;j++){uv[(i*C+j)*2]=j/ns;uv[(i*C+j)*2+1]=cl((i-1)/(nr-1))}
    const ix=[];for(let i=0;i<R-1;i++)for(let j=0;j<ns;j++){const a=i*C+j,b=a+1,c=a+C,d=c+1;ix.push(a,b,c,b,d,c)}
    g.setAttribute('position',new T.BufferAttribute(this.p,3).setUsage(T.DynamicDrawUsage));g.setAttribute('normal',new T.BufferAttribute(this.n,3).setUsage(T.DynamicDrawUsage));g.setAttribute('uv',new T.BufferAttribute(uv,2));g.setIndex(ix);
    this.m=mesh(g,mat,ink);this.m.frustumCulled=false;if(this.m.ink)this.m.ink.frustumCulled=false}
  // rings: {c,x,z,a,b,bb,e}
  set(rs){const {R,C,ns,p,n}=this;const m0=rs[rs.length>>1],m1=rs[(rs.length>>1)+1]||rs[rs.length-1];_a.crossVectors(m0.x,m0.z);_b.subVectors(m1.c,m0.c);const fl=_a.dot(_b)>0?-1:1;for(let i=0;i<R;i++){const r=rs[cl(i-1,0,rs.length-1)],pole=i==0||i==R-1;for(let j=0;j<C;j++){const f=2*Math.PI*j/ns;let s=-Math.sin(f)*fl,k=-Math.cos(f);if(r.e){const q=Math.pow(Math.pow(Math.abs(s),r.e)+Math.pow(Math.abs(k),r.e),1/r.e);s/=q;k/=q}const a=pole?0:r.a*s,b=pole?0:(k>0?r.b:(r.bb??r.b))*k,o=(i*C+j)*3;p[o]=r.c.x+r.x.x*a+r.z.x*b;p[o+1]=r.c.y+r.x.y*a+r.z.y*b;p[o+2]=r.c.z+r.x.z*a+r.z.z*b}}
    this.norm()}
  norm(){const {R,C,ns,p,n}=this;for(let i=0;i<R;i++)for(let j=0;j<C;j++){const jl=(j-1+ns)%ns,jr=(j+1)%ns,iu=i<R-1?i+1:i,id=i?i-1:i,ri=(i==0||i==R-1)?(i==0?1:R-2):i;const A=(ri*C+jl)*3,B=(ri*C+jr)*3,D=(id*C+j)*3,U=(iu*C+j)*3;const ax=p[B]-p[A],ay=p[B+1]-p[A+1],az=p[B+2]-p[A+2],bx=p[U]-p[D],by=p[U+1]-p[D+1],bz=p[U+2]-p[D+2];let x=ay*bz-az*by,y=az*bx-ax*bz,z=ax*by-ay*bx;const l=Math.hypot(x,y,z)||1,o=(i*C+j)*3;n[o]=x/l;n[o+1]=y/l;n[o+2]=z/l}
    // poles: average
    for(const i of [0,R-1]){let x=0,y=0,z=0;for(let j=0;j<ns;j++){const o=(i*C+j)*3;x+=n[o];y+=n[o+1];z+=n[o+2]}const l=Math.hypot(x,y,z)||1;if(l>.01*ns)for(let j=0;j<C;j++){const o=(i*C+j)*3;n[o]=x/l;n[o+1]=y/l;n[o+2]=z/l}}
    this.g.attributes.position.needsUpdate=this.g.attributes.normal.needsUpdate=true}
}
// limb: root-joint-end with a soft bend
export const limbRings=(A,J,B,prof,n,ref,round=.35)=>{const o=[];const la=A.distanceTo(J),lb=J.distanceTo(B),L=la+lb;const r=round*Math.min(la,lb);const pt=s=>{if(s<la-r)return V().lerpVectors(A,J,s/la);if(s>la+r)return V().lerpVectors(J,B,(s-la)/lb);const u=(s-la+r)/(2*r);const P0=V().lerpVectors(A,J,(la-r)/la),P2=V().lerpVectors(J,B,r/lb);return P0.multiplyScalar((1-u)*(1-u)).addScaledVector(J,2*u*(1-u)).addScaledVector(P2,u*u)};
  for(let i=0;i<n;i++){const u=i/(n-1),c=pt(u*L),d=pt(Math.min(L,u*L+.004)).sub(pt(Math.max(0,u*L-.004))).normalize();let x=V().crossVectors(d,ref);if(x.lengthSq()<1e-5)x.set(1,0,0);x.normalize();const z=V().crossVectors(x,d).normalize();const q=prof(u);o.push({c,x:x.negate(),z:z.negate(),a:Array.isArray(q)?q[0]:q,b:Array.isArray(q)?q[1]:q})}return o};
export const ik=(A,B,l1,l2,pole)=>{const d=V().subVectors(B,A);let L=d.length();const mx=(l1+l2)*.999;if(L>mx){B=V().copy(A).addScaledVector(d,mx/L);L=mx}d.normalize();const a=cl((l1*l1+L*L-l2*l2)/(2*l1*L),-1,1),h=l1*Math.sqrt(1-a*a);const p=V().copy(pole).addScaledVector(d,-pole.dot(d));if(p.lengthSq()<1e-6)p.set(0,0,1);p.normalize();return [V().copy(A).addScaledVector(d,l1*a).addScaledVector(p,h),B]};
export const rnd=(s)=>()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296};
