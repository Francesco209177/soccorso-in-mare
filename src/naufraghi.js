
/* ───────── Naufraghi: tre persone vere (naufraghi.json/.webp, src/naufraghi.py), zattera autogonfiabile, segnali, soccorso ───────── */
let NAU=null,nauP=null;
const nauU={tor:LGT.tor,torC:LGT.torC,raz:SKU.raz,lam:{value:0}}; // torcia: posizione nel mondo e forza; lucine
const loadNau=()=>nauP??=(async()=>{await loadGente();const[J,im]=await Promise.all([fetch('naufraghi.json').then(r=>{if(!r.ok)throw Error('naufraghi.json '+r.status);return r.json()}),new T.TextureLoader().loadAsync('naufraghi.webp')]);im.flipY=false;im.colorSpace=T.SRGBColorSpace;im.anisotropy=8;const o={J,im};
 for(const k of['uomo','donna','ragazzo']){const d=J[k],[P,Q,U_,C,b,w,M,I,L]=await Promise.all([unpack(d.p,1/16383),unpack(d.q,1),unpack(d.u),unpack(d.c),unpack(d.b),unpack(d.w),unpack(d.m,1),unpack(d.i),unpack(d.l)]),n=d.n,q=new Int8Array(n*4),m1=new Int8Array(n*4),m2=new Int8Array(n*4),u=new Uint16Array(n*2),c=new Uint8Array(n*4),ix=new Uint16Array(I.length+L.length);
  for(let i=0;i<n;i++){for(let j=0;j<3;j++){P[i*3+j]=d.lo[j]+(d.hi[j]-d.lo[j])*P[i*3+j];q[i*4+j]=Q[i*3+j]*2;m1[i*4+j]=M[i*6+j];m2[i*4+j]=M[i*6+3+j]}u[i*2]=U_[i*2]*65535/8191;u[i*2+1]=U_[i*2+1]*65535/4095;c[i*4]=C[i*2];c[i*4+1]=C[i*2+1]}
  ix.set(I);ix.set(L,I.length);const A=(a,k,z)=>new T.BufferAttribute(a,k,z);
  o[k]={at:{position:A(P,3),normal:A(q,4,true),uv:A(u,2,true),tin:A(c,4),m1:A(m1,4,true),m2:A(m2,4,true),skinIndex:A(new Uint8Array(b),4),skinWeight:A(new Uint8Array(w),4,true)},I:ix,gr:{tutto:[0,ix.length]},n0:I.length,n1:L.length,sm:d.sm,gi:Object.fromEntries(Object.entries(d.giunti).map(([a,b])=>[a,V3(...b)])),gruppi:d.gruppi}}
 return NAU=o})();
/* luce della torcia e nastri rifrangenti: uguali per persone, zattera e coperte. N normale, V verso la camera (mondo) */
const nauLuci=`uniform vec4 flash,raz;uniform float lam;
`+LIGHTS+`
vec3 torcia(vec3 P,vec3 N){vec3 L=tor.xyz-P;float d2=dot(L,L);L*=inversesqrt(d2+1e-4);return torC*tor.w*max(dot(N,L)*.8+.2,0.)/(d2+.12)+vec3(1.,.12,.05)*raz.w*max(dot(N,raz.xyz)*.75+.25,0.)*.55;}
vec3 rifrange(vec3 P,vec3 V){vec3 s=vec3(0),L;for(int i=0;i<3;i++){vec3 c=lampAt(i,P,L);s+=c*pow(max(dot(L,V),0.),7.);}L=tor.xyz-P;float d=dot(L,L);return s*5.+torC*tor.w*.35/(d+.5)+vec3(.9,.95,1.)*flash.w*.55;}
`;
function nauM(g){const u={...nauU,...LGT,flash:SKU.flash,rain:SKU.rain,bagno:{value:.8},viso:{value:new T.Vector4(0,0,0,0)},oS:{value:g.gi.ocS},oD:{value:g.gi.ocD},sm:{value:g.sm},scal:{value:0},sop:{value:new T.Vector4(...(g===NAU.donna?[.055,.032,.020,.62]:g===NAU.ragazzo?[.085,.050,.028,.62]:[.050,.036,.026,1.]))}},m=new T.MeshStandardMaterial({map:NAU.im,roughness:.7,envMapIntensity:1,side:T.DoubleSide});m.userData.u=u;
 m.customProgramCacheKey=()=>'nau';m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);
  s.vertexShader='attribute vec4 tin,m1,m2;uniform vec4 viso;uniform vec3 oS,oD;uniform float sm;varying vec3 vWp,vTe;varying float vAo;flat varying float vMt;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  vAo=tin.x/255.;vMt=tin.y;{vec3 c=position.x>0.?oS:oD;vTe=vec3(abs(position.x)/abs(c.x),(position.y-c.y)/abs(c.x),(position.z-c.z)/abs(c.x));}transformed+=(m1.xyz*viso.x+m2.xyz*viso.y)*sm;if(tin.y>.5&&tin.y<1.5){vec3 c=position.x>0.?oS:oD,q=transformed-c;float a=viso.z,b=viso.w;q.xz=vec2(q.x*cos(a)+q.z*sin(a),q.z*cos(a)-q.x*sin(a));q.yz=vec2(q.y*cos(b)+q.z*sin(b),q.z*cos(b)-q.y*sin(b));transformed=c+q;}`)
  .replace('#include <project_vertex>','#include <project_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;');
  s.fragmentShader='varying vec3 vWp,vTe;varying float vAo;flat varying float vMt;uniform float bagno,rain,scal;uniform vec4 sop;float gH,ruv,tap;\n'+nauLuci+s.fragmentShader.replace('#include <map_fragment>',`int mi=int(vMt+.5);vec4 tx=texture2D(map,vMapUv);if(mi==2&&tx.a<.42)discard;float bg=max(bagno,rain*.9),pd=length(vViewPosition),vi=smoothstep(7.,1.2,pd),lu=dot(tx.rgb,vec3(.33));tap=mi==7?1.-smoothstep(.35,.65,tx.a):0.;
   vec3 pc=tx.rgb;gH=lu*vi*(mi==3?.0075:mi==4?.0035:mi==5?.0030:mi==7?.0040:mi==2?.0030:mi==0?.0016:mi==8?.0012:.0);
   float sc=mi==2?.50:mi==3?.66:mi==4?.58:mi==9?.75:mi==7?.90:mi==8?.8:1.;pc*=mix(1.,sc,bg);ruv=mi==0?mix(.55,.33,bg):mi==1?.05:mi==2?mix(.55,.30,bg):mi==3?mix(.95,.70,bg):mi==4?mix(.90,.58,bg):mi==5?mix(.42,.16,bg):mi==6?mix(.40,.18,bg):mi==7?mix(.62,.34,bg):mi==8?mix(.85,.6,bg):mi==9?mix(.55,.28,bg):mi==10?.18:.32;if(tap>.5)ruv=.3;
   if(mi==0){pc=mix(pc,pc*vec3(1.04,.93,.93),bg); // sopracciglia: peli sottili inclinati lungo l'arco (unita': mezza distanza fra gli occhi)
    float t=(vTe.x-.36)/1.42;if(t>-.06&&t<1.06&&vTe.z>-.4){float yc=.46+.20*sin(min(max(t,0.)/.62,1.)*1.5708)-.30*pow(max(0.,(t-.55)/.45),1.4),sp=.155*sop.w*(1.-.60*t)*smoothstep(-.06,.10,t),dy=(vTe.y-yc)/max(sp,.01),an=mix(1.25,.0,smoothstep(-.05,.6,t))-.42*smoothstep(.6,1.,t);
     vec2 q=mat2(cos(an),sin(an),-sin(an),cos(an))*vec2(vTe.x,vTe.y);float c=q.y/.026,k=floor(c),r=fract(sin(k*12.9898)*43758.5453),l=q.x/.26+r,e=fract(sin(k*7.13+floor(l)*78.233)*43758.5453),fw=fwidth(c),pe=mix(smoothstep(.5,.18,abs(fract(c)-.5)*(.8+.7*abs(fract(l)-.5))),.62,smoothstep(.5,1.4,fw));
     float w=smoothstep(1.,.35,abs(dy)+(e-.5)*.55)*smoothstep(1.06,.86,t+(e-.5)*.12);pc=mix(pc,sop.rgb*(.6+.8*e),clamp(w*(.35+.65*pe),0.,.93));}}diffuseColor.rgb*=pc*mix(1.,vAo,.92)*(mi==1?1.:mix(1.,vAo,.35));`)
  .replace('#include <roughnessmap_fragment>','float roughnessFactor=ruv;')
  .replace('#include <normal_fragment_maps>',`if(gH>0.){vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition),r1=cross(Y,normal),r2=cross(normal,X);float dt=dot(X,r1);vec2 dh=vec2(dFdx(gH),dFdy(gH));vec3 g=sign(dt)*(dh.x*r1+dh.y*r2);normal=normalize(abs(dt)*normal-g);}`)
  .replace('#include <opaque_fragment>',`{vec3 Nw=inverseTransformDirection(normal,viewMatrix),Vw=normalize(cameraPosition-vWp);outgoingLight+=diffuseColor.rgb*torcia(vWp,Nw)*vAo;
   if(mi==0)outgoingLight+=diffuseColor.rgb*vec3(.10,.018,.006)*(reflectedLight.directDiffuse+reflectedLight.indirectDiffuse)*2.; // la pelle lascia passare un po' di luce calda
   outgoingLight*=mix(1.,.55+.45*vAo,.5);if(tap>.5)outgoingLight+=rifrange(vWp,Vw)*.8;if(mi==12)outgoingLight+=vec3(1.,.96,.88)*lam;}
  #include <opaque_fragment>`)};return m}
/* ── zattera autogonfiabile: due camere d'aria a dieci lati, arco gonfiabile, tenda, fondo, cime ── */
const ZR=1.28,ZT=.165,ZN=10,ZP=Math.PI/ZN,ZL=2*ZR*Math.tan(ZP),ZY=[-.03,.268],ZA=[1.30,1.02,-.22,.415]; // apotema, raggio dei tubi, lati, mezzo angolo, lunghezza del lato, altezze dei tubi, arco: mezza luce, freccia, z, base
const zatR=(a,o=0)=>{const k=a/(2*ZP),f=(k-Math.round(k))*2*ZP;return(ZR+o)/Math.cos(f)};
class NauGeo{constructor(){this.p=[];this.n=[];this.u=[];this.f=[];this.t=[];this.i=[]}
 /* superficie a griglia: f(u,v)->[x,y,z] in metri; c tipo, fib coordinate del tessuto, bo distanza dal giunto, fl quanto sventola, uv posto sul foglio delle scritte */
 gr(U,V,f,{c=0,fib,ao=1,fl=0,bo=1,uv,cu=0,cv=0}={}){const nu=U.length,nv=V.length,o=this.p.length/3,P=[],g=(i,j)=>P[i*nv+j],F=x=>typeof x==='function'?x:()=>x,A=F(ao),L=F(fl),D=F(bo);
  for(const u of U)for(const v of V)P.push(f(u,v));
  for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const u=U[i],v=V[j],p=g(i,j),i0=i?i-1:cu?nu-2:0,i1=i<nu-1?i+1:cu?1:i,j0=j?j-1:cv?nv-2:0,j1=j<nv-1?j+1:cv?1:j,a=g(i1,j),b=g(i0,j),d=g(i,j1),e=g(i,j0),x=a[0]-b[0],y=a[1]-b[1],z=a[2]-b[2],X=d[0]-e[0],Y=d[1]-e[1],Z=d[2]-e[2];let n=[Y*z-Z*y,Z*x-X*z,X*y-Y*x],l=Math.hypot(...n);if(l<1e-9){n=[0,1,0];l=1}
   this.p.push(...p);this.n.push(n[0]/l,n[1]/l,n[2]/l);const w=uv?uv(u,v):[.004,.004],q=fib?fib(u,v):[p[0]+p[2],p[1]];this.u.push(w[0],w[1]);this.f.push(q[0],q[1]);this.t.push(clamp(A(u,v),0,1),c/16,clamp(D(u,v),0,1),clamp(L(u,v),0,1))}
  for(let i=0;i<nu-1;i++)for(let j=0;j<nv-1;j++){const a=o+i*nv+j,b=a+nv;this.i.push(a,a+1,b+1,a,b+1,b)}return this}
 /* tubo lungo una linea di punti; r raggio o funzione, k lati */
 tubo(L,r,k,o={}){const n=L.length,R=typeof r==='function'?r:()=>r,V=nauDiv(0,1,k),d=[],S=[0];for(let i=0;i<n;i++){const a=L[Math.max(0,i-1)],b=L[Math.min(n-1,i+1)],x=V3(b[0]-a[0],b[1]-a[1],b[2]-a[2]).normalize(),s=V3().crossVectors(x,Math.abs(x.y)<.9?SU_:AVANTI).normalize();d.push([s,V3().crossVectors(s,x)]);if(i)S.push(S[i-1]+Math.hypot(L[i][0]-L[i-1][0],L[i][1]-L[i-1][1],L[i][2]-L[i-1][2]))}
  return this.gr([...L.keys()],V,(i,v)=>{const a=v*6.28319,q=R(i/(n-1),v),[s,t]=d[i],c=Math.cos(a)*q,e=Math.sin(a)*q;return[L[i][0]+s.x*c+t.x*e,L[i][1]+s.y*c+t.y*e,L[i][2]+s.z*c+t.z*e]},{cv:1,fib:(i,v)=>[S[i],v],...o})}
 /* solido di rotazione: profilo [[r,h]…] attorno alla normale n nel punto p */
 giro(p,n,pr,k,o={}){const z=V3(...n).normalize(),x=V3().crossVectors(Math.abs(z.y)<.9?SU_:AVANTI,z).normalize(),y=V3().crossVectors(z,x);return this.gr([...pr.keys()],nauDiv(0,1,k),(i,v)=>{const a=-v*6.28319,[r,h]=pr[i],c=Math.cos(a)*r,s=Math.sin(a)*r;return[p[0]+x.x*c+y.x*s+z.x*h,p[1]+x.y*c+y.y*s+z.y*h,p[2]+x.z*c+y.z*s+z.z*h]},{cv:1,...o})}
 fai(){const b=new T.BufferGeometry(),s=(n,a,k,A,z)=>b.setAttribute(n,new T.BufferAttribute(A?A.from(a):new Float32Array(a),k,z));s('position',this.p,3);s('normal',this.n.map(x=>Math.round(x*127)),3,Int8Array,true);s('uv',this.u,2);s('fib',this.f,2);s('tin',this.t.map(x=>Math.round(x*255)),4,Uint8Array,true);b.setIndex(this.i);return b}}
const nauDiv=(a,b,n)=>Array.from({length:n+1},(_,i)=>a+(b-a)*i/n);
/* punti notevoli, usati anche dalle pose */
const zatArco=a=>{const w=(a+1)*Math.PI/2;return[-ZA[0]*Math.cos(w),ZA[3]+ZA[1]*Math.pow(Math.max(Math.sin(w),0),.85),ZA[2]]},
 zatBase=(a,o=.105,y=.385)=>{const r=zatR(a,o);return[Math.sin(a)*r,y,Math.cos(a)*r]},
 zatTenda=(a,b)=>{const r=Math.PI/180,A=zatArco(a),B_=zatBase((180-80.4*a)*r),g=Math.pow(Math.sin(Math.PI*b),.9)*Math.pow(Math.max(0,Math.sin((a+1)*Math.PI/2)),.6)*.13,x=lerp(A[0],B_[0],b),y=lerp(A[1],B_[1],b),z=lerp(A[2],B_[2],b),l=Math.hypot(x,y-.45,z+.25)||1,q=.012*Math.sin(a*38)*Math.sin(Math.PI*b);return[x+x/l*(g+q),y+(y-.45)/l*(g+q),z+(z+.25)/l*(g+q)]},
 zatAla=(a,b)=>{const r=Math.PI/180,s=Math.sign(a),m=Math.abs(a),t=(m-.34)/.66,A=zatArco(a),B_=zatBase(s*(46+53.6*t)*r),g=Math.sin(Math.PI*b)*Math.sin(Math.PI*Math.min(1,t*.8+.2))*.07,x=lerp(A[0],B_[0],b),y=lerp(A[1],B_[1],b),z=lerp(A[2],B_[2],b);return[x+s*g,y+g*.3,z+g*.6]};
function zatGeo(q){const g=new NauGeo(),sg=q?[-1,-.955,-.88,-.72,-.4,0,.4,.72,.88,.955,1]:[-1,-.8,0,.8,1],nv=q?14:8,T2=Math.tan(ZP);
 // camere d'aria: ogni lato e' un salsicciotto stretto ai giunti
 const tubo=(k,y,s,v,o=0)=>{const a=k*2*ZP,m=Math.abs(s),r=ZT*(1-.075*Math.exp(-(((1-m)*ZL/2/.035)**2))+.02*(1-s*s))+o,e=r*Math.cos(v),t=s*ZL/2+Math.sign(s)*e*T2*sstep(.70,1,m),R=ZR+e;return[Math.sin(a)*R+Math.cos(a)*t,y+r*Math.sin(v),Math.cos(a)*R-Math.sin(a)*t]};
 for(const[j,y]of ZY.entries())for(let k=0;k<ZN;k++)g.gr(sg,nauDiv(-Math.PI,Math.PI,nv),(s,v)=>tubo(k,y,s,-v),{c:0,cv:1,fib:(s,v)=>[k*ZL+s*ZL/2,-v*ZT+j*2],bo:s=>(1-Math.abs(s))*ZL/2/.4,ao:(s,v)=>{const w=-v,d=j?w+Math.PI/2:w-Math.PI/2,c=Math.atan2(Math.sin(d),Math.cos(d));return(1-.62*Math.exp(-((c/.42)**2)))*(Math.cos(w)<0?.80:1)*(1-.22*Math.exp(-(((1-Math.abs(s))*ZL/2/.03)**2)))}});
 // scritte e nastri sui tubi: toppe appoggiate alla gomma
 const toppa=(k,j,s0,s1,v0,v1,c,uv,n=6)=>g.gr(nauDiv(s0,s1,q?n:2),nauDiv(v0,v1,q?4:2),(s,v)=>tubo(k,ZY[j],s,v,.0022),{c,fib:(s,v)=>[s*ZL/2,v*ZT],uv:uv&&((s,v)=>[lerp(uv[0],uv[2],(s-s0)/(s1-s0)),lerp(uv[1],uv[3],(v-v0)/(v1-v0))])});
 for(const k of[2,3,-2,-3,5])toppa(k,1,-.86,.86,-.52,.55,0,[.02,.52,.98,.98],8);for(const k of[1,-1,4,-4])toppa(k,1,-.62,.62,-.5,.52,0,[.02,.03,.49,.49]);
 for(let k=0;k<ZN;k++)if(k!==0)toppa(k,1,-.42,.42,.78,1.10,3);for(const k of[1,-1,3,-3,5])toppa(k,0,-.30,.30,-.05,.26,3);
 // fondo gonfio e pancia
 const an=nauDiv(0,Math.PI*2,q?40:20);g.gr(an,q?[0,.3,.55,.78,.92,1]:[0,.6,1],(a,r)=>{const R=zatR(a,-.10)*r;return[Math.sin(a)*R,.012+.05*sstep(.72,1,r),Math.cos(a)*R]},{c:2,cu:1,fib:(a,r)=>[Math.sin(a)*r*ZR,Math.cos(a)*r*ZR],ao:(a,r)=>lerp(.72,.34,sstep(.7,1,r))*(Math.cos(a)>.3?1:.85)});
 g.gr(nauDiv(0,Math.PI*2,20),[1,0],(a,r)=>{const R=zatR(a,-.03)*r;return[Math.sin(a)*R,-.15,Math.cos(a)*R]},{c:8,ao:.5});
 // arco, tenda dietro, ali davanti
 g.tubo(nauDiv(-1,1,q?28:12).map(zatArco),.062,q?10:6,{c:0,ao:.85,bo:1});
 const af=(b,a)=>clamp(Math.sin(Math.PI*b)*1.15*Math.sin((a+1)*Math.PI/2),0,1);
 g.gr(nauDiv(-1,1,q?32:12),nauDiv(0,1,q?11:4),zatTenda,{c:1,fib:(a,b)=>[a*2.0,b*1.6],fl:(a,b)=>.85*af(b,a),ao:(a,b)=>lerp(1,.72,b*b),bo:(a,b)=>Math.min(1,(1-b)*3,b*4)});
 for(const s of[-1,1]){const U=nauDiv(.34,1,q?12:5).map(x=>x*s);if(s<0)U.reverse();g.gr(U,nauDiv(0,1,q?10:4).reverse(),zatAla,{c:1,fib:(a,b)=>[a*2,b*1.5],fl:(a,b)=>.7*Math.sin(Math.PI*b)*sstep(1,.8,Math.abs(a)),ao:(a,b)=>lerp(1,.75,b*b),bo:(a,b)=>Math.min(1,(1-b)*3,b*4,(Math.abs(a)-.34)*5+.12)});
  // telo dell'ingresso arrotolato ai lati
  g.tubo(nauDiv(.02,.97,q?12:4).map(b=>{const p=zatAla(.345*s,b);return[p[0]-s*.016,p[1],p[2]+.022]}),(u,v)=>(.036-.013*u)*(1+.16*Math.sin(v*18.8+u*5)),q?9:5,{c:1,fl:.10,bo:.5,ao:.9})}
 g.tubo(nauDiv(-.36,.36,q?18:6).map(a=>{const p=zatArco(a);return[p[0],p[1]-.012,p[2]+.10]}),(u,v)=>(.058+.007*Math.cos(u*37))*(1+.10*Math.sin(v*12.6+u*9)),q?12:6,{c:1,fl:.06,bo:.5,ao:.92});
 for(const a of[-.27,-.02,.24]){const p=zatArco(a);g.giro([p[0],p[1]-.01,p[2]+.05],[Math.cos((a+1)*Math.PI/2)>0?.25*a:.25*a,0,.0001+1],[[.0,0],[0,0]],3,{c:5});g.gr(nauDiv(0,1,q?16:8),[-1,1],(u,v)=>{const w=u*6.28319;return[p[0]+v*.018,p[1]-.012+Math.cos(w)*.082,p[2]+.052+Math.sin(w)*.122]},{c:10,cu:1});g.gr(nauDiv(0,1,4),[-1,1],(u,v)=>[p[0]+v*.016+u*.02,p[1]-.09-u*.17,p[2]+.10+Math.sin(u*3)*.03],{c:10,fl:u=>u*.9})}
 // nastri rifrangenti sulla tenda
 const nt=(f,a0,a1,b0,b1)=>g.gr(nauDiv(a0,a1,q?6:2),nauDiv(b0,b1,q?5:2),(a,b)=>{const p=f(a,b),k=1.006;return[p[0]*k,p[1]+.006,(p[2]+.2)*k-.2]},{c:3,fib:(a,b)=>[a*2,b*1.6],fl:(a,b)=>.85*af(b,a)});
 for(const a of[-.72,-.36,0,.36,.72])nt(zatTenda,a-.022,a+.022,.24,.50),nt(zatTenda,a-.075,a+.075,.70,.735);for(const s of[-1,1])nt((a,b)=>zatAla(a*s,b),s>0?.62:.80,s>0?.80:.62,.52,.56);nt(zatTenda,-.10,.10,.09,.125);
 // cime a ghirlanda fuori e dentro, con le toppe che le tengono
 const gh=(y,o,sg,r,n)=>{for(let k=0;k<ZN;k++){const a0=(k-.5)*2*ZP,a1=(k+.5)*2*ZP,P=nauDiv(0,1,n).map(u=>{const a=lerp(a0,a1,u),f=Math.sin(Math.PI*u),yy=y-sg*Math.pow(f,.85),j=o>0?Math.sqrt(Math.max(0,ZT*ZT-(yy-ZY[0])**2)):0,R=zatR(a0,o>0?Math.max(j+.014,lerp(o,j+.014,sstep(0,.3,f))):o);return[lerp(Math.sin(a0),Math.sin(a1),u)*R,y-sg*Math.pow(f,.85),lerp(Math.cos(a0),Math.cos(a1),u)*R]});g.tubo(P,r,q?5:3,{c:4,fl:0,ao:.95});
   if(q){const n0=[Math.sin(a0),0,Math.cos(a0)],R=zatR(a0,o)-Math.sign(o)*.008;g.giro([n0[0]*R,y,n0[2]*R],n0.map(x=>x*Math.sign(o)),[[.040,-.010],[.036,.002],[.015,.004],[.012,.013],[0,.015]],8,{c:5})}}};
 gh(.125,.118,.12,.0085,q?9:4);gh(.33,-.150,.075,.0075,q?8:3);
 // scaletta di fettuccia all'ingresso, maniglie, valvole, bombola
 const zf=ZR+ZT;for(const s of[-1,1])g.gr([[.30,.43,ZR+.02],[.22,.405,ZR+.11],[.20,.30,zf+.006],[.19,.12,zf-.02],[.18,-.03,zf+.008],[.17,-.25,zf+.03],[.16,-.62,zf+.05]].slice(0),[-1,1],(p,v)=>[s*p[0]*.95+v*.019,p[1],p[2]+.004],{c:10,fib:(p,v)=>[p[1],v*.02]});
 for(const[i,y]of[-.20,-.41,-.62].entries())g.gr(nauDiv(-1,1,6),[0,1,2,3,4],(u,j)=>{const w=j*1.5708;return[u*(.165-.004*i),y-.018*(1-u*u)+Math.sin(w)*.010,zf+.032+.01*i+Math.cos(w)*.024]},{c:10,cv:1});
 for(const s of[-1,1])g.tubo(nauDiv(0,1,q?8:3).map(u=>[s*(.42+.16*u),.425+.055*Math.sin(Math.PI*u),ZR+.03]),.009,q?5:3,{c:5});
 if(q)for(const[k,j,v]of[[2,0,.35],[-2,0,.35],[4,1,.9],[-3,1,2.3],[1,1,2.4]]){const a=tubo(k,ZY[j],.72,v),b=tubo(k,ZY[j],.72,v,.1);g.giro(a,b.map((x,i)=>x-a[i]),[[.050,-.004],[.047,.004],[.028,.006],[.026,.022],[.020,.026],[.019,.036],[0,.038]],12,{c:5})}
 if(q){const a=4*2*ZP+.05,c=[Math.sin(a)*(ZR-.02),-.235,Math.cos(a)*(ZR-.02)],t=[Math.cos(a),0,-Math.sin(a)];g.giro(c,t,[[0,-.24],[.05,-.225],[.068,-.18],[.068,.16],[.045,.205],[.020,.215],[.020,.255],[0,.26]],12,{c:6});for(const h of[-.1,.09])g.giro([c[0]+t[0]*h,c[1],c[2]+t[2]*h],t,[[.073,-.02],[.073,.02]],12,{c:10})}
 // tasche stabilizzatrici: si vedono quando la zattera sale sulla cresta
 for(let k=0;k<4;k++){const a=(k+.5)*Math.PI/2,s=Math.sin(a),c=Math.cos(a),f=(x,y,z)=>[s*z+c*x,y,c*z-s*x];g.gr(nauDiv(0,1,8),q?[0,.4,.8,1]:[0,1],(u,v)=>{const w=u*6.28319+.7854,x=clamp(Math.cos(w)*1.42,-1,1)*(.21-.05*v),z=clamp(Math.sin(w)*1.42,-1,1)*(.11-.03*v);return f(x,-.14-.46*v,.98+z)},{c:8,cu:1,fl:(u,v)=>v*.5})}
 // luce in cima, lampada interna, manica a vento, sacca d'emergenza
 {const p=zatArco(0);g.giro([p[0],p[1]+.055,p[2]],[0,1,0],[[.055,-.01],[.050,.012],[.034,.016]],q?12:6,{c:5});g.giro([p[0],p[1]+.055,p[2]],[0,1,0],[[.034,.014],[.034,.040],[.024,.058],[0,.064]],q?12:6,{c:7});g.giro([.30,zatArco(.23)[1]-.065,ZA[2]],[0,-1,0],[[.022,-.01],[.022,.016],[0,.024]],8,{c:11})}
 if(q){const p=zatTenda(.02,.42),n=[p[0]*.3,.62,-.78];g.giro(p,n,[[.13,-.012],[.125,.008],[.105,.012],[.10,.07],[.062,.13],[.030,.150],[.046,.185],[.052,.20]],14,{c:1,bo:.5,ao:.8});g.giro([p[0]+n[0]*.148,p[1]+n[1]*.148,p[2]+n[2]*.148],n,[[.036,-.012],[.040,0],[.036,.012]],8,{c:10})}
 {const b=[-.62,.15,-.80];g.gr(nauDiv(0,1,q?14:6),q?[-1,-.86,-.5,0,.5,.86,1]:[-1,0,1],(u,v)=>{const w=u*6.28319,r=1-.55*Math.pow(Math.abs(v),7),c=Math.cos(w),s=Math.sin(w),e=.55;return[b[0]+v*.21,b[1]+Math.sign(s)*Math.pow(Math.abs(s),e)*.115*r,b[2]+Math.sign(c)*Math.pow(Math.abs(c),e)*.13*r]},{c:9,cu:1,ao:.75});for(const v of[-.45,.45])g.gr(nauDiv(0,1,q?14:6),[-1,1],(u,k)=>{const w=u*6.28319,c=Math.cos(w),s=Math.sin(w),e=.55;return[b[0]+v*.21+k*.016,b[1]+Math.sign(s)*Math.pow(Math.abs(s),e)*.119,b[2]+Math.sign(c)*Math.pow(Math.abs(c),e)*.134]},{c:5,cu:1})}
 return g.fai()}
const nauScritte=()=>cv(1024,512,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle='#15181b';x.textAlign='center';x.textBaseline='middle';const t=(s,X,Y,f,m)=>{x.font=f;x.fillText(s,X,Y,m)},F='"Arial Narrow",Arial,Helvetica,sans-serif';
 // in alto il nome della barca, in basso la targa: la v del foglio cresce verso l'alto
 t('GABBIANO BLU',512,92,'900 118px '+F,900);t('GENOVA',512,188,'700 52px '+F);t('ZATTERA 6 PERSONE',256,300,'800 50px '+F,440);t('SOLAS  ·  PACCO A',256,352,'700 34px '+F);x.strokeStyle='#15181b';x.lineWidth=5;x.strokeRect(34,268,444,222);t('REVISIONE ENTRO',150,408,'600 24px '+F);t('MARZO 2027',150,440,'800 30px '+F);x.fillRect(266,388,4,86);t('NON GONFIARE',378,408,'600 22px '+F);t('IN PLANCIA',378,438,'600 22px '+F);
 x.globalAlpha=.10;for(let i=0;i<900;i++){x.fillStyle=Math.random()<.6?'#6b5a48':'#fff';x.fillRect(12+Math.random()*1000,12+Math.random()*490,1+Math.random()*14,1+Math.random()*2)}x.globalAlpha=1},true);
const ZCOL=['#d8480b','#ef6a10','#5b656b','#c4ccd0','#d9cfae','#15181a','#c9ced1','#ffffff','#101214','#d8a21a','#23282c','#ffffff'];
const zatU={defo:{value:new T.Vector4(0,0,0,0)},ven:{value:new T.Vector2(.4,0)},luc:{value:new T.Vector2()},bagno:{value:.6}};
function zatM(){const u={...nauU,...LGT,...zatU,flash:SKU.flash,rain:SKU.rain,sunD:SKU.sunDir,cSun:SKU.cSun,cAmb:SKU.cAmb,clipY:uClip,time:uT,wT:{value:wearT.texture},pal:{value:ZCOL.map(c=>new T.Color(c))}},m=new T.MeshStandardMaterial({map:nauScritte(),roughness:.6,envMapIntensity:1,side:T.DoubleSide});m.userData.u=u;
 m.customProgramCacheKey=()=>'zat';m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);
  s.vertexShader='attribute vec4 tin;attribute vec2 fib;uniform vec4 defo;uniform vec2 ven;uniform float time;varying vec3 vWp;varying vec4 vTi;varying vec2 vFi;varying float vLy;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  vTi=tin;vFi=fib;vLy=position.y;{float w=tin.w*ven.x;transformed+=normal*w*(sin(position.x*6.+position.y*4.-time*9.)*.5+sin(position.z*8.+position.x*5.-time*15.)*.3+sin(position.y*19.-position.x*11.+time*27.)*.14)*.055;
   vec3 q=transformed;transformed.y=(q.y-.1)*(1.-defo.w)+.1+(defo.x*q.x*q.x+defo.y*q.z*q.z+defo.z*q.x*q.z)*(1.-.4*smoothstep(.5,1.4,q.y));transformed.xz*=1.+defo.w*.4*smoothstep(.6,0.,q.y);}`).replace('#include <project_vertex>','#include <project_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;');
  s.fragmentShader='varying vec3 vWp;varying vec4 vTi;varying vec2 vFi;varying float vLy;uniform vec3 pal[12],sunD,cSun,cAmb;uniform float bagno,rain,clipY,time;uniform vec2 luc;uniform sampler2D wT;float gH,ruv;\n'+nauLuci+s.fragmentShader.replace('#include <map_fragment>',`if(vWp.y<clipY)discard;int mi=int(vTi.y*16.+.5);vec3 pc=pal[mi]*texture2D(map,vMapUv).rgb;float pd=length(vViewPosition),vi=smoothstep(9.,1.5,pd),bg=max(max(bagno,rain*.9),smoothstep(.22,.05,vLy)),bo=vTi.z*.4;vec4 w1=texture2D(wT,vFi*.63+.17),w2=texture2D(wT,vFi*2.9);gH=0.;ruv=.5;
   if(mi==0){float n=smoothstep(.030,.026,bo),a=vFi.y*150.+w1.r*9.;gH=(w1.r*.0030+sin(a)*exp(-bo*26.)*.0016+n*.0011)*smoothstep(14.,3.,pd);pc*=mix(1.,.80,n)*(.84+.32*w1.r);pc=mix(pc,pc*vec3(.62,.55,.50),smoothstep(.62,.9,w1.g)*.45);ruv=mix(.46,.20,bg)+.12*w2.g;}
   else if(mi==1){vec2 g=abs(fract(vFi*vec2(26.,26.))-.5);float r=smoothstep(.46,.5,max(g.x,g.y))*vi,c=abs(fract(vFi.x*1.25)-.5)*.8,k=smoothstep(.022,.016,c);gH=(w1.r*.012+w2.r*.0022)*smoothstep(16.,3.,pd)+k*.0010*vi;pc*=(1.-.10*r)*(1.-.22*k)*(.86+.28*w1.g);pc=mix(pc,pc*vec3(.70,.62,.58),smoothstep(.35,.0,bo)*.5);ruv=mix(.62,.30,bg);}
   else if(mi==2){vec2 c=fract(vFi*5.6+.5)-.5;float d=length(c);gH=smoothstep(.05,.46,d)*.012*smoothstep(12.,3.,pd);float a=smoothstep(.45,.70,w1.g);pc*=(.72+.28*smoothstep(.0,.2,d))*(.86+.28*w1.r);ruv=mix(.50,.08,a);pc*=mix(1.,.62,a);gH*=1.-.75*a;}
   else if(mi==3){vec2 h=vFi*150.;pc*=.86+.14*sin(h.x+h.y)*sin(h.x-h.y)*vi;ruv=.32;}
   else if(mi==4||mi==10){float a=mi==4?vFi.x*520.+vFi.y*6.28:vFi.x*900.;gH=sin(a)*.0010*vi;pc*=1.-.22*(.5+.5*sin(a))*vi;ruv=.85-.25*bg;if(mi==10)pc*=.8+.5*w2.r;}
   else if(mi==6)ruv=.35;else if(mi==8)ruv=.6;else if(mi==9){gH=w1.r*.012*vi;pc*=.75+.5*w1.r;ruv=.42;}
   diffuseColor.rgb=pc*mix(1.,vTi.x,.95)*(mi<2?1.:mix(1.,.72,bg));`).replace('#include <roughnessmap_fragment>','float roughnessFactor=ruv;')
  .replace('#include <normal_fragment_maps>',`{vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition),r1=cross(Y,normal),r2=cross(normal,X);float dt=dot(X,r1);vec2 dh=vec2(dFdx(gH),dFdy(gH));vec3 g=sign(dt)*(dh.x*r1+dh.y*r2);normal=normalize(abs(dt)*normal-g);}`)
  .replace('#include <opaque_fragment>',`{vec3 Nw=inverseTransformDirection(normal,viewMatrix),Vw=normalize(cameraPosition-vWp);outgoingLight+=diffuseColor.rgb*torcia(vWp,Nw)*vTi.x;outgoingLight*=mix(1.,.5+.5*vTi.x,.6);
   if(mi==1){vec3 tr=pow(pal[1],vec3(1.25));float b=max(dot(-Nw,sunD),0.);outgoingLight+=diffuseColor.rgb*tr*(cSun*b*.42+cAmb*.30)+tr*vec3(1.,.82,.55)*luc.y*(gl_FrontFacing?.55:.8);} // la tela lascia passare sole e lume
   else if(vLy>.0&&vLy<1.3&&!(mi==3||mi==7||mi==11)){float r=length(vWp-(vWp-vec3(0.)));outgoingLight+=diffuseColor.rgb*vec3(1.,.80,.52)*luc.y*.9*smoothstep(1.6,.2,abs(vLy-.5));}
   if(mi==3)outgoingLight+=rifrange(vWp,Vw)*.9;if(mi==7)outgoingLight+=vec3(1.,.97,.90)*luc.x;if(mi==11)outgoingLight+=vec3(1.,.86,.60)*luc.y*9.;}
  #include <opaque_fragment>`)};return m}
/* ── pose: 61 numeri per persona (bacino, schiena, testa, mani, piedi), inseguiti con molle smorzate e risolti sulle ossa ── */
const NQ={bac:3,vita:6,tor:9,tes:12,S:15,D:30,pS:45,pD:53,n:61},nA=V3(),nB=V3(),nC=V3(),nD=V3(),nE=V3(),nqA=new T.Quaternion(),nqB=new T.Quaternion(),neA=new T.Euler();
/* penna: scrive una posa in un sistema con origine e verso propri */
const nauP_={T:null,X:null,x:0,y:0,z:0,c:1,s:0,w:0,h:.085,
 base(n,x,y,z,w=0){this.n=n;this.T=n.T;this.X=n.X;this.h=n.hl;this.x=x;this.y=y;this.z=z;this.w=w;this.c=Math.cos(w);this.s=Math.sin(w);return this},
 pt(o,x,y,z){const T=this.T;T[o]=this.x+x*this.c+z*this.s;T[o+1]=this.y+y;T[o+2]=this.z-x*this.s+z*this.c},
 dr(o,x,y,z){const T=this.T,l=Math.hypot(x,y,z)||1;T[o]=(x*this.c+z*this.s)/l;T[o+1]=y/l;T[o+2]=(z*this.c-x*this.s)/l},
 giro(o,a){const d=a-this.X[o];this.T[o]=a-Math.round(d/6.28319)*6.28319}, // angolo piu' vicino a quello di adesso
 bacino(x,y,z,a=0,b=0,c=0){this.pt(0,x,y,z);this.T[3]=a;this.giro(4,this.w+b);this.T[5]=c;return this},
 schiena(a,b,c,d=a,e=b,f=c){const T=this.T;T[6]=a;T[7]=b;T[8]=c;T[9]=d;T[10]=e;T[11]=f;return this},
 /* mano: punto preso col palmo, verso delle dita, verso del palmo, gomito, dita chiuse */
 mano(s,x,y,z,fx,fy,fz,nx,ny,nz,gx,gy,gz,a=.4,b=a,p=.3){const o=NQ[s],T=this.T;this.dr(o+3,fx,fy,fz);this.dr(o+6,nx,ny,nz);this.dr(o+9,gx,gy,gz);const k=s==='S'?1:-1,f0=T[o+3],f1=T[o+4],f2=T[o+5],n0=T[o+6],n1=T[o+7],n2=T[o+8];this.pt(o,x,y,z);T[o]-=f0*this.h+n0*.022;T[o+1]-=f1*this.h+n1*.022;T[o+2]-=f2*this.h+n2*.022;
  T[o+6]=k*(n1*f2-n2*f1);T[o+7]=k*(n2*f0-n0*f2);T[o+8]=k*(n0*f1-n1*f0);T[o+12]=a;T[o+13]=b;T[o+14]=p;return this},
 piede(s,x,y,z,px,py,pz,w=0,a=0){const o=NQ['p'+s];this.pt(o,x,y,z);this.dr(o+3,px,py,pz);this.giro(o+6,this.w+w);this.T[o+7]=a;return this}};
class Naufrago{
 constructor(k,Pp){this.k=k;const g=this.g=Pp?Pp.donna?GENTE.donna:GENTE.uomo:NAU[k];this.P=Pp||new Persona({geo:g,mat:nauM(g)});this.u=Pp?{viso:{value:new T.Vector4()}}:this.P.mat.userData.u;this.T=new Float32Array(NQ.n);this.X=new Float32Array(NQ.n);this.V=new Float32Array(NQ.n);this.om=9;this.omM=11;this.gu=V3(0,1,9);this.occ=0;this.bt=rnd(3,1);this.sg=[0,0];this.sgT=1;this.f=Math.random()*9;this.hl=g.gi.punta.distanceTo(g.gi.manS)*.5;this.H=g.gi.bacino.y;this.an=g.gi.pieS.y;this.boc=0;this.f0={};for(const q of['S','D']){const f=g.gi.punta.clone();if(q==='D')f.x*=-1;this.f0[q]=f.sub(g.gi['man'+q]).normalize()}this.l=0;this.pos=V3();this.w=0;this.fa=0;this.pas=[];this.ip=0;this.st='z';this.ts=0;this.sor=rnd(9,4);if(Pp)return;this.lod(0);const m=this.P.m,G=m.geometry;m.onBeforeShadow=()=>{G.setDrawRange(g.n0,g.n1)};m.onAfterShadow=()=>this.lod(this.l)}
 /* la stessa figura con un altro corpo addosso (cambiato nella lobby): posto, cornice e posa restano */
 cambia(P){const o=this.P,q=o.g,g=this.g=P.donna?GENTE.donna:GENTE.uomo;P.g.position.copy(q.position);P.g.quaternion.copy(q.quaternion);P.g.scale.copy(q.scale);P.g.visible=q.visible;q.parent?.add(P.g);this.P=P;this.hl=g.gi.punta.distanceTo(g.gi.manS)*.5;this.H=g.gi.bacino.y;this.an=g.gi.pieS.y;for(const s of['S','D']){const f=g.gi.punta.clone();if(s==='D')f.x*=-1;this.f0[s]=f.sub(g.gi['man'+s]).normalize()}o.butta();return this}
 lod(l){this.l=l;this.P.m.geometry.setDrawRange(l?this.g.n0:0,l?this.g.n1:this.g.n0)}
 subito(){this.X.set(this.T);this.V.fill(0);return this}
 /* passa a un altro sistema (zattera, barca): M porta dal vecchio al nuovo */
 porta(M,padre){const q=nqA.setFromRotationMatrix(M),A=[this.X,this.T];for(const X of A){for(const o of[0,NQ.S,NQ.D,NQ.pS,NQ.pD]){nA.fromArray(X,o).applyMatrix4(M).toArray(X,o)}for(const o of[NQ.S+3,NQ.S+6,NQ.S+9,NQ.D+3,NQ.D+6,NQ.D+9,NQ.pS+3,NQ.pD+3])nA.fromArray(X,o).applyQuaternion(q).toArray(X,o);
   nqB.setFromEuler(neA.set(X[3],X[4],X[5],'YXZ')).premultiply(q);neA.setFromQuaternion(nqB,'YXZ');X[3]=neA.x;X[4]=neA.y;X[5]=neA.z;const w=Math.atan2(2*(q.w*q.y+q.x*q.z),1-2*(q.y*q.y+q.x*q.x));X[NQ.pS+6]+=w;X[NQ.pD+6]+=w}
  for(const o of[0,NQ.S,NQ.D,NQ.pS,NQ.pD])nA.fromArray(this.V,o).applyQuaternion(q).toArray(this.V,o);padre.add(this.P.g)}
 /* cambia il punto a cui la figura e' appoggiata (pavimento, imbracatura, mare) senza che il corpo si sposti: alla posa nuova ci arriva da sola */
 cornice(padre,pos,quat){const g=this.P.g;g.updateWorldMatrix(true,false);const M=g.matrixWorld.clone();padre.add(g);g.position.copy(pos);quat?g.quaternion.copy(quat):g.quaternion.identity();g.updateWorldMatrix(true,false);this.porta(M.premultiply(g.matrixWorld.clone().invert()),padre);this.risolvi(0);return this}
 risolvi(dt){const{X,T:Y,V,P,u}=this,e1=Math.exp(-this.om*dt),e2=Math.exp(-this.omM*dt);for(let i=0;i<NQ.n;i++){const m=i>=NQ.S&&i<NQ.pS,w=m?this.omM:this.om,d=X[i]-Y[i],j=V[i]+w*d,E=m?e2:e1;X[i]=Y[i]+(d+j*dt)*E;V[i]=(V[i]-w*j*dt)*E}
  P.zero();P.rad.set(X[0],X[1],X[2]);const r=Math.sin(time*(1.5+this.occ)+this.f)*.012*(1+this.occ);P.e('bacino',X[3],X[4],X[5]).e('vita',X[6]-r*.4,X[7],X[8]).e('torace',X[9]+r,X[10],X[11]).fk(0,3);
  // testa: verso il punto guardato, un po' di collo e un po' di occhi
  const it=P.i('torace');nA.copy(this.gu).sub(nB.copy(P.mp[it]).addScaledVector(SU_,.32)).applyQuaternion(nqA.copy(P.mq[it]).invert());const ya=Math.atan2(nA.x,nA.z),pi=-Math.atan2(nA.y,Math.hypot(nA.x,nA.z)),cy=clamp(ya,-1.15,1.15),cp=clamp(pi,-.55,.75);this.hy=lerp(this.hy??cy,cy,1-Math.exp(-dt*5));this.hp=lerp(this.hp??cp,cp,1-Math.exp(-dt*5));
  P.e('collo',this.hp*.35+X[13]*.4,this.hy*.4+X[12]*.4,X[14]*.4).e('testa',this.hp*.65+X[13]*.6,this.hy*.6+X[12]*.6,X[14]*.6);
  for(const s of['S','D']){const o=NQ[s],k=s==='S'?1:-1,c=clamp((X[o+1]-P.mp[it].y-.10)/.45,0,1);P.e('cla'+s,0,-k*.10*c,k*.42*c)}
  P.fk(3,6).fk(12,13);
  for(const s of['S','D']){const o=NQ[s];P.mano(s,nA.fromArray(X,o),nB.fromArray(X,o+3).normalize(),nC.fromArray(X,o+6).normalize(),nD.fromArray(X,o+9));P.dita(s,X[o+12],X[o+13],0);const R=P.R['man'+s],p=X[o+14];P.lq[P.i('pol'+s)].setFromAxisAngle(this.f0[s],R.k*p*1.15).premultiply(nqA.setFromAxisAngle(R.as,-p*.55*R.k))}
  for(const s of['S','D']){const o=NQ['p'+s];P.piede(s,nA.fromArray(X,o),nB.fromArray(X,o+3),X[o+6],X[o+7])}
  P.fine();
  // occhi: battito e piccoli scatti dello sguardo
  if((this.bt-=dt)<0)this.bt=rnd(5,1.2);if((this.sgT-=dt)<0){this.sgT=rnd(2.2,.4);this.sg=[rnd(.10,-.10),rnd(.05,-.05)]}const v=u.viso.value;v.y=this.bt<.16?sstep(0,.05,this.bt)*sstep(.16,.10,this.bt):this.soc||0;v.x=lerp(v.x,this.boc,1-Math.exp(-dt*12));v.z=clamp(ya-this.hy+this.sg[0],-.5,.5);v.w=clamp(-(pi-this.hp)+this.sg[1],-.35,.35)}
}
/* in zattera: a = onda addosso 0..1, v = quanto la barca e' vicina 0..1 */
const zatPose={
 donna(n,t,a,v){const Q=nauP_.base(n,.10,.04,.90,0),w=t*lerp(4.6,7.2,v),k=lerp(.16,.30,v)*(1-a*.75),g=.03*Math.sin(t*2.1);Q.bacino(g,.50-.06*a,-.08,.10+.20*a,.10*Math.sin(w*.5)*(1-a),.05*Math.sin(w)).schiena(.08+.10*a,-.05,.05*Math.sin(w),.06+.12*a,-.08,.07*Math.sin(w));
  Q.piede('S',.17,.09,-.47,.1,-1,.8,.12,2.4).piede('D',-.17,.09,-.44,-.1,-1,.8,-.12,2.4);
  Q.mano('S',.33,.425,.33,.35,-.25,1,0,-1,-.2,.9,-.1,-.5,.45,.55,.2);
  const s=Math.sin(w),c=Math.cos(w);Q.mano('D',-.30-k*.6+k*s,lerp(1.42,.98,a)+.05*c*(1-a)-.10*Math.abs(s)*v,.16+.05*c,.25*s,.35,1,1,.0,.1,-1,-.25,-.2,1.5,1.5,1.0)},
 uomo(n,t,a,v){const Q=nauP_.base(n,-.66,.04,.22,.80),w=t*lerp(3.6,6.4,v),k=(1-a)*sstep(.15,.6,v);Q.bacino(0,.115,-.12,-.20+.20*a,0,.03*Math.sin(t*1.3)).schiena(.06+.12*a,-.10,0,.08+.12*a,-.08,0);
  Q.piede('S',.15,.085,.66-.10*a,.25,1,.15,.25,-.15).piede('D',-.11,.085,.50-.08*a,-.2,1,.2,-.2,-.05);
  Q.mano('D',-.52,.415,.16,-.5,-.35,.7,0,-1,-.2,-.6,.1,-.8,.7,.8,.3);
  const s=Math.sin(w);Q.mano('S',lerp(.18,.34+.22*s,k),lerp(.40,1.16+.05*Math.cos(w),k),lerp(.40,.26,k),lerp(-.2,.25*s,k),lerp(-.3,1,k),lerp(1,.1,k),0,lerp(-1,0,k),lerp(.1,1,k),1,-.4,-.3,lerp(.5,.12,k),lerp(.5,.10,k),lerp(.4,.1,k))},
 ragazzo(n,t,a,v){const Q=nauP_.base(n,.64,.04,.02,-.75),b=.012*Math.sin(t*23)*sstep(.55,.9,Math.sin(t*.9)*.5+.5);Q.bacino(b,.10,-.05,.05+.10*a,0,.03*Math.sin(t*1.1)).schiena(.20+.14*a,.05,0,.24+.14*a,.05,0);
  Q.piede('S',.085,.075,.33,.12,1,.3,.12,-.05).piede('D',-.075,.075,.31,-.12,1,.3,-.12,-.05);
  Q.mano('S',-.035,.31,.36,-1,-.15,.15,.1,.1,-1,.7,-.5,.1,.7,.7,.4).mano('D',.03,.34,.385,1,-.2,.1,-.1,.1,-1,-.7,-.5,.1,.7,.7,.4)},
 /* col mare forte uno resta in acqua, aggrappato alla ghirlanda */
 acqua(n,t,a,v){const w=1.88,Q=nauP_.base(n,Math.sin(w)*1.84,0,Math.cos(w)*1.84,w+Math.PI),s=Math.sin(t*3.8),k=(1-a)*sstep(.3,.7,v);Q.bacino(.04*Math.sin(t*1.3),-.47+.05*Math.sin(t*1.9)-.10*a,-.10,.22+.10*a,.10*Math.sin(t*.9),.05*Math.sin(t*1.1)).schiena(.06,0,.03*s*k,.05,0,.03*s*k);
  Q.piede('S',.14+.10*Math.sin(t*2.3),-1.24,-.34-.12*Math.sin(t*2.3),.1,.2,1,.1,.9).piede('D',-.14,-1.22,-.36+.12*Math.sin(t*2.3),-.1,.2,1,-.1,.9);
  Q.mano('D',-.20,.425,.52,.15,-.25,1,0,-1,-.2,-.7,.2,-.6,.8,.9,.4).mano('S',lerp(.20,.34+.2*s,k),lerp(.41,.92,k),lerp(.50,.10,k),lerp(-.1,.25*s,k),lerp(-.25,1,k),lerp(1,.1,k),0,lerp(-1,0,k),lerp(-.2,1,k),.8,-.2,-.5,lerp(.8,.12,k),lerp(.9,.1,k),lerp(.4,.1,k))}};
/* a bordo, seduti in cerchio fra boccaporto e cassette: a = quanto il mare scuote, b = sorso 0..1, r = rollio da compensare */
const NSED={uomo:[-.95,1.385,-4.78,-1.95],donna:[-1.86,1.645,-4.12,2.05],ragazzo:[-.95,1.385,-5.50,-1.55]};
const pontePose={
 uomo(n,t,a,b,r){const Q=nauP_.base(n,...NSED.uomo),g=.02*Math.sin(t*.7);Q.bacino(0,.115,-.07,.12+.05*a,0,-r*.5).schiena(.14+.08*a-.10*b,g,-r*.4,.18-.10*b,g,-r*.4);Q.T[13]=-.25*b;
  Q.piede('S',.15,-.30,.42,.2,.5,1,.18).piede('D',-.15,-.30,.38,-.2,.5,1,-.18);
  Q.mano('D',lerp(-.045,-.015,b),lerp(.33,.605,b),lerp(.33,.235,b),.75,.15,.55,.5,-.1,-.7,-1,-.5,-.2,1.1,1.0,.9).mano('S',lerp(.05,.075,b),lerp(.32,.50,b),lerp(.34,.24,b),-.8,.05,.55,-.4,.1,-.8,1,-.6,-.2,1.0,.95,.6)},
 donna(n,t,a,b,r){const Q=nauP_.base(n,...NSED.donna),g=.03*Math.sin(t*.6+1);Q.bacino(0,.105,-.05,.10+.05*a,0,-r*.5).schiena(.15-.08*b,g,-r*.4,.17-.08*b,g,-r*.4);Q.T[13]=-.2*b;
  Q.piede('S',.10,-.33,.36,.12,.5,1,.1).piede('D',-.10,-.33,.31,-.1,.5,1,-.1);
  Q.mano('D',lerp(-.04,-.012,b),lerp(.32,.545,b),lerp(.28,.205,b),.75,.15,.55,.5,-.1,-.7,-1,-.5,-.1,1.1,1.0,.9).mano('S',lerp(.045,.03,b),lerp(.31,.50,b),lerp(.29,.21,b),-.8,.1,.5,-.4,.05,-.8,1,-.6,-.2,1.0,.9,.6)},
 ragazzo(n,t,a,b,r){const Q=nauP_.base(n,...NSED.ragazzo),g=.02*Math.sin(t*.8+2),s=.006*Math.sin(t*25)*sstep(.6,.95,Math.sin(t*.7)*.5+.5);Q.bacino(s,.095,-.04,.05+.05*a,0,-r*.5).schiena(.15-.06*b,g,-r*.4,.17-.06*b,g,-r*.4);Q.T[13]=-.2*b;
  Q.piede('S',.085,-.25,.38+.02*Math.sin(t*1.7),.1,.4,1,.1).piede('D',-.085,-.25,.36-.02*Math.sin(t*1.7),-.1,.4,1,-.1);
  Q.mano('D',lerp(-.035,-.02,b),lerp(.29,.475,b),lerp(.25,.185,b),.8,.15,.5,.5,-.1,-.7,-1,-.5,-.1,1.1,1.0,.9).mano('S',lerp(.035,.03,b),lerp(.28,.455,b),lerp(.255,.19,b),-.8,.15,.5,-.5,-.1,-.7,1,-.5,-.1,1.0,.95,.8)}};
/* ── pezzi semplici a colori per vertice: scaletta, tazze, torcia, cima ── */
function nauPz(l){const P=[],N=[],C=[],I=[],v=V3(),n=V3(),c=new T.Color();for(const[g,{p=[0,0,0],r=[0,0,0],s=[1,1,1],c:k='#888'}={}]of l){const m=new T.Matrix4().compose(V3(...p),new T.Quaternion().setFromEuler(new T.Euler(...r)),V3(...s)),nm=new T.Matrix3().getNormalMatrix(m),a=g.attributes,b=P.length/3;c.set(k);for(let i=0;i<a.position.count;i++){v.fromBufferAttribute(a.position,i).applyMatrix4(m);n.fromBufferAttribute(a.normal,i).applyMatrix3(nm).normalize();P.push(v.x,v.y,v.z);N.push(n.x,n.y,n.z);C.push(c.r,c.g,c.b)}for(const i of g.index.array)I.push(b+i)}
 const G=new T.BufferGeometry();for(const[k,a]of[['position',P],['normal',N],['color',C]])G.setAttribute(k,new T.Float32BufferAttribute(a,3));G.setIndex(I);return G}
/* pellicola stropicciata: faccette piane, ognuna con la sua inclinazione (celle di Voronoi) */
const GRINZA=`vec3 gH3(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yxz+33.33);return fract((q.xxy+q.yzz)*q.zyx);}
vec3 grinza(vec2 p){vec2 c=floor(p),f=p-c;float m=9.;vec3 o=vec3(0);for(int i=0;i<9;i++){vec2 g=vec2(i%3-1,i/3-1);vec3 h=gH3(c+g);vec2 d=g+h.xy-f;float e=dot(d,d);if(e<m){m=e;o=gH3(c+g+19.7);}}return o-.5;}`;
/* materiale comune con la luce di torcia e razzo; tel = coperta termica (pellicola metallica stropicciata, dorata fuori e argento dentro) */
function nauCol(o={},tel=0){const m=new T.MeshStandardMaterial({vertexColors:!tel,roughness:.7,side:tel?T.DoubleSide:T.FrontSide,...o}),u={...nauU,...LGT,flash:SKU.flash,time:uT,wT:{value:wearT.texture},apre:{value:1},ven:{value:.3},oro:{value:new T.Color()},arg:{value:new T.Color('#c9d0d6')}};m.userData.u=u;
 m.customProgramCacheKey=()=>'nc'+tel;m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader='varying vec3 vWp;\n'+(tel?'attribute vec3 p0;attribute vec2 fib;varying vec2 vFi;uniform float apre,ven,time;\n':'')+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;');
  if(tel)s.vertexShader=s.vertexShader.replace('#include <begin_vertex>','vec3 transformed=mix(p0,position,apre);vFi=fib;{float w=fib.y*fib.y*(.25+.75*smoothstep(.55,1.,abs(fib.x)))*ven;transformed+=normal*w*(sin(time*7.+fib.x*9.+fib.y*4.)*.5+sin(time*13.3-fib.x*17.)*.3+sin(time*23.+fib.y*11.)*.15)*.05;}');
  s.fragmentShader='varying vec3 vWp;\n'+(tel?'varying vec2 vFi;uniform sampler2D wT;uniform vec3 oro,arg;\n':'')+nauLuci+s.fragmentShader.replace('#include <opaque_fragment>',`{vec3 Nw=inverseTransformDirection(normal,viewMatrix),Vw=normalize(cameraPosition-vWp);outgoingLight+=diffuseColor.rgb*torcia(vWp,Nw);${tel?'outgoingLight+=diffuseColor.rgb*(rifrange(vWp,reflect(-Vw,Nw))*.10+ambientLightColor*.0);':''}}
  #include <opaque_fragment>`);
  if(tel)s.fragmentShader=s.fragmentShader.replace('#include <color_fragment>','diffuseColor.rgb=gl_FrontFacing?oro:arg;').replace('#include <normal_fragment_maps>',`{float pd=length(vViewPosition);vec3 g0=grinza(vFi*vec2(12.,9.)+3.1),a=grinza(vFi*vec2(29.,24.)),b=grinza(vFi*vec2(67.,55.)+7.3);normal=normalize(normal+g0*.20+a*mix(.44,.30,smoothstep(3.,14.,pd))+b*mix(.34,.0,smoothstep(1.5,7.,pd)));}`).replace('#include <common>','#include <common>\n'+GRINZA)};return m}
/* coperta: guscio sulle ossa della schiena, aperto davanti, che scende dalle spalle alla seduta */
function copGeo(gi){const g=new NauGeo(),yB=gi.bacino.y,h=gi.collo.y-yB,k=h/.56,z0=(gi.collo.z+gi.torace.z)*.5+.02,
  K=[[0,.125,.135,1.17,.01],[.07,.200,.195,1.14,.005],[.16,.305,.255,1.05,.0],[.29,.365,.288,.84,.01],[.48,.372,.292,.50,.03],[.72,.385,.300,.17,.05],[1,.430,.340,-.13,.07]],
  R=v=>{let i=0;while(i<K.length-2&&v>K[i+1][0])i++;const a=K[i],b=K[i+1],t=clamp((v-a[0])/(b[0]-a[0]),0,1);return[1,2,3,4].map(j=>lerp(a[j],b[j],t))},
  f=(u,v)=>{const[W,D,Y,F]=R(v),q=u*lerp(2.62,2.28,sstep(.05,.5,v)),p=1+sstep(.12,.55,v)*(.050*Math.sin(q*7+v*3)+.040*Math.sin(q*12-v*5+1)+.022*Math.sin(q*21+v*8))+.02*Math.sin(q*23+v*9)*sstep(.1,.4,v);return[W*k*p*Math.sin(q),yB+Y*h+.02*Math.sin(q*5+2)*v,z0+F*k-D*k*p*Math.cos(q)]};
 g.gr(nauDiv(-1,1,58).reverse(),nauDiv(0,1,24),f,{fib:(u,v)=>[u,v]});const G=g.fai(),n=g.p.length/3,p0=new Float32Array(n*3),si=new Uint8Array(n*4),sw=new Float32Array(n*4),B_=GENTE.B;
 for(let i=0;i<n;i++){const u=g.f[i*2],v=g.f[i*2+1],q=f(u*.9,v*.14);p0.set(q,i*3);const t=(g.p[i*3+1]-yB)/h,a=sstep(.30,.72,t),c=1-sstep(-.02,.34,t);si.set([B_.torace,B_.vita,B_.bacino,0],i*4);sw.set([a,Math.max(0,1-a-c),c,0],i*4)}
 G.setAttribute('p0',new T.BufferAttribute(p0,3));G.setAttribute('skinIndex',new T.BufferAttribute(si,4));G.setAttribute('skinWeight',new T.BufferAttribute(sw,4));return G}
/* ── fumo: sbuffi colorati (arancione di giorno, scia rossa del razzo, vapore delle tazze) ── */
const FUN=mobile?70:130,fuP=new Float32Array(FUN*4),fuV=new Float32Array(FUN*4),fuC=new Float32Array(FUN*4),fuS=Array.from({length:FUN},()=>({v:V3(),t:9,l:1,g:1,r:0,a:1,s0:1}));let fuI=0,fuG=null,fuN=0;fuP.fill(9);
function fuma(x,y,z,vx,vy,vz,l,s0,g,a,r,G,b,gl=0){const i=fuI;fuI=(fuI+1)%FUN;const o=fuS[i];o.v.set(vx,vy,vz);o.t=0;o.l=l;o.s0=s0;o.g=g;o.r=rnd(1,-1);fuP.set([x,y,z,0],i*4);fuV.set([s0,rnd(6),a,Math.random()],i*4);fuC.set([r,G,b,gl],i*4);fuN=l+1}
function fumoStep(dt){if(!fuG)return;if((fuN-=dt)<0){fuG.visible=false;return}fuG.visible=true;const w=uWind.value;for(let i=0;i<FUN;i++){const o=fuS[i],j=i*4;if(o.t>=o.l){fuP[j+3]=1;continue}o.t+=dt;const k=1-Math.exp(-dt*1.5);o.v.x+=(w.x*.62-o.v.x)*k;o.v.z+=(w.z*.62-o.v.z)*k;o.v.y+=((.55-o.t*.05)-o.v.y)*k;fuP[j]+=o.v.x*dt;fuP[j+1]+=o.v.y*dt;fuP[j+2]+=o.v.z*dt;fuP[j+3]=Math.min(1,o.t/o.l);fuV[j]=o.s0+o.g*Math.pow(o.t,.75);fuV[j+1]+=o.r*dt*.7}
 for(const k of['ip','iv','ic'])fuG.geometry.attributes[k].needsUpdate=true}
const fuM=()=>new T.ShaderMaterial({...PRE,uniforms:{...SKU,...LGT,cam:uCam,fogK:uFog,foamT:{value:foamT.texture}},vertexShader:SKY+LIGHTS+`in vec4 ip,iv,ic;uniform vec3 cam;uniform float fogK;out vec2 u;out vec3 c;out float al,s,hh;
void main(){float a=ip.w;u=position.xy;if(a>=1.){gl_Position=vec4(2,2,2,1);return;}vec3 V=cam-ip.xyz;float dd=length(V);V/=dd;vec3 R=normalize(cross(vec3(0,1,0),V)+1e-4),U=cross(V,R);float k=cos(iv.y),e=sin(iv.y);vec2 q=vec2(u.x*k-u.y*e,u.x*e+u.y*k);hh=q.y;
 vec3 p=ip.xyz+(R*q.x+U*q.y)*iv.x;s=iv.w*9.;al=iv.z*smoothstep(0.,.07,a)*pow(1.-a,1.25)*smoothstep(.1,.9,dd)*exp(-dd*fogK*.5);vec3 T0=tor.xyz-p;
 c=ic.rgb*(sky(vec3(0,1,0),7.)*1.05+fogC(-V)*.25+cSun*.17+cFl*flash.w*.25)+torC*tor.w*(.05+ic.rgb*.28)/(dot(T0,T0)+.8)+vec3(1.,.14,.05)*ic.w*exp(-a*7.)*tor.w*.5;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,fragmentShader:PUFF+`in vec2 u;in vec3 c;in float al,s,hh;out vec4 o;void main(){float a=al*puff(u,s);if(a<.003)discard;o=vec4(c*(.86+.30*hh)*a,a);}`});
/* ── tutto quello che serve al soccorso, costruito alla prima uscita con un SOS ── */
const NORD=['ragazzo','donna','uomo'],STZ=-8.75,NZX=4.16; // chi sale per primo; punto della murata dove si sale; distanza della zattera
const NAS={on:0,s:null,f:0,t:0,i:0,u:0,sg:1,v:0,beep:0,att:0,q:new T.Quaternion(),y:0,vy:0,nx:0,nz:0,wx:0,wz:0,g:0,k:0,sc:0,raz:null,cr:0,tr:0,cam:0,spe:0,fa:0};
let ZAT=null;const nM=new T.Matrix4(),nMi=new T.Matrix4(),nQ=new T.Quaternion(),nQ2=new T.Quaternion(),vR=V3(),vR2=V3(),vR3=V3(),vR4=V3();
function nauFai(){if(ZAT)return;const z={};z.m=[zatGeo(1),zatGeo(0)].map((g,i)=>{const m=new T.Mesh(g,z.mt??=zatM());m.castShadow=m.receiveShadow=true;m.layers.enable(1);m.frustumCulled=false;m.visible=!i;raft.add(m);return m});
 z.ncol=nauCol();z.p=[];if(NAU)for(const k of NORD){const n=new Naufrago(k);n.P.g.visible=false;n.u.bagno.value=1;raft.add(n.P.g);z.p.push(n);
   const c=n.cop=new T.SkinnedMesh(copGeo(n.g.gi),nauCol({metalness:.94,roughness:.27,envMapIntensity:1.45},1));c.material.userData.u.oro.value.set(k==='donna'?'#c3cbd2':'#d99a2b');c.bind(n.P.m.skeleton,n.P.m.bindMatrix);c.frustumCulled=false;c.castShadow=c.receiveShadow=true;c.layers.enable(1);c.visible=false;n.P.g.add(c);
   const t=n.taz=new T.Mesh(z.tg??=nauPz([[new T.CylinderGeometry(.040,.034,.088,14,1,true),{c:'#c9d3cf'}],[new T.CylinderGeometry(.0385,.0385,.004,14),{p:[0,.030,0],c:'#3a2114'}],[new T.CylinderGeometry(.034,.034,.003,14),{p:[0,-.043,0],c:'#aeb8b4'}],[new T.TorusGeometry(.0405,.003,5,16),{r:[1.5708,0,0],p:[0,.044,0],c:'#1d3557'}],[new T.TorusGeometry(.022,.0055,6,12,3.3),{p:[.040,0,0],r:[0,0,-1.65],c:'#1d3557'}]]),z.tzM??=nauCol({roughness:.32,side:T.DoubleSide}));t.castShadow=true;t.visible=false;n.P.g.add(t)}
 else{z.fb=new T.Mesh(mb([...person(.44,.46,.25,'#c99a18'),...person(-.50,.40,-.3,'#24567a',0),...person(-.02,-.30,0,'#8f1f16')]),landMat(1));z.fb.position.y=-.25;raft.add(z.fb)}
 // chi aiuta da bordo: cerata gialla, guanti arancioni
 if(GENTE){z.mar=new Naufrago('marinaio',new Persona({col:{maglia:'#c99512',calzoni:'#b98a12',mano:'#c2500f',stivali:'#1f2a30',berretto:'#7d1f1a',cinghie:'#2b2f31'},gu:1,cerata:1}));z.mar.P.g.visible=false;nave.add(z.mar.P.g)}
 // scaletta di corda, un pezzo solo che si srotola
 {const scaG=()=>{const l=[],x=y=>halfW(tAt(STZ,y),y)+.045;for(const e of[-.2,.2])for(let i=0;i<9;i++){const y0=1.95-i*.19,y1=y0-.19,a=x(y0),b=x(y1),dx=b-a;l.push([cyg(.012,.012,Math.hypot(dx,.19)+.01,6),{p:[(a+b)/2,(y0+y1)/2,e],r:[0,0,Math.atan2(dx,.19)],c:'#cdbf98'}])}for(let i=0;i<6;i++){const y=1.66-i*.27;l.push([bxg(.085,.030,.47),{p:[x(y)+.03,y,0],c:i===4?'#c8501a':'#8a6239'}])}for(const e of[-.2,.2])l.push([cyg(.013,.013,.34,6),{p:[x(1.9)-.16,1.965,e],r:[0,0,1.5708],c:'#cdbf98'}]);return nauPz(l)};G.su('barca',()=>{const v=z.sca.geometry;z.sca.geometry=scaG();v.dispose()});z.sca=new T.Mesh(scaG(),z.ncol);z.sca.castShadow=z.sca.receiveShadow=true;z.sca.layers.enable(1);z.sca.visible=false;nave.add(z.sca)}
 // cima di soccorso: tubo aggiornato punto per punto, col galleggiante in testa
 {const n=CIN+1,k=5,G=new T.BufferGeometry(),ix=[];z.cp=new Float32Array(n*k*3);z.cn=new Float32Array(n*k*3);const c=new Float32Array(n*k*3);for(let i=0;i<n;i++)for(let j=0;j<k;j++){const q=(i+j)%6<1?[.75,.16,.03]:[.80,.72,.52];c.set(q,(i*k+j)*3);if(i<n-1){const a=i*k+j,b=i*k+(j+1)%k;ix.push(a,b,a+k,b,b+k,a+k)}}G.setAttribute('position',new T.BufferAttribute(z.cp,3));G.setAttribute('normal',new T.BufferAttribute(z.cn,3));G.setAttribute('color',new T.BufferAttribute(c,3));G.setIndex(ix);z.cim=new T.Mesh(G,z.ncol);z.cim.frustumCulled=false;z.cim.visible=false;gear.add(z.cim);
  z.gal=new T.Mesh(nauPz([[new T.SphereGeometry(.085,14,10),{s:[1,1.25,1],c:'#d8480b'}],[new T.CylinderGeometry(.087,.087,.03,14),{c:'#e6e9e6'}]]),z.ncol);z.gal.visible=false;gear.add(z.gal)}
 // torcia a mano: di giorno barattolo di fumo, di notte fiamma rossa
 z.tor=new T.Mesh(nauPz([[cyg(.017,.017,.25,10),{c:'#c33a14'}],[cyg(.019,.019,.05,10),{p:[0,-.10,0],c:'#e9e4d4'}],[cyg(.018,.015,.02,10),{p:[0,.13,0],c:'#2a2422'}]]),z.ncol);z.tor.visible=false;raft.add(z.tor);z.fi=glowS([4,.75,.32],1,0);gear.add(z.fi);z.al=glowS([2.6,.22,.10],1,0);gear.add(z.al);
 // luce in cima alla zattera e razzo a paracadute
 z.lu=glowS([1.5,1.55,1.7],1,0);gear.add(z.lu);z.rz=glowS([6,.62,.30],1,0);z.rn=glowS([6,2.6,1.7],1,0);gear.add(z.rz,z.rn);z.par=new T.Mesh(nauPz([[new T.SphereGeometry(1.3,16,6,0,6.2832,0,1.35),{c:'#e8551c'}],...[0,1,2,3,4,5].map(i=>[cyg(.012,.012,2.6,4),{p:[Math.cos(i*1.047)*.62,-.95,Math.sin(i*1.047)*.62],r:[Math.sin(i*1.047)*-.45,0,Math.cos(i*1.047)*.45],c:'#d9d2c0'}])]),nauCol({side:T.DoubleSide}));z.par.visible=false;gear.add(z.par);
 if(!fuG){fuG=new T.Mesh(quad(FUN,[['ip',fuP,4],['iv',fuV,4],['ic',fuC,4]]),fuM());for(const k of['ip','iv','ic'])fuG.geometry.attributes[k].setUsage(T.DynamicDrawUsage);fuG.frustumCulled=false;fuG.renderOrder=4;fuG.visible=false;gear.add(fuG)}
 ZAT=z}
const CIN=30;
/* rimette tutto a posto: in porto, a ogni partenza, in mare libero */
function nauVia(){NAS.on=0;NAS.f=0;NAS.raz=null;NAS.v=NAS.k=NAS.cr=NAS.fa=0;NAS.cam=0;if(G.cam===camSalva)G.cam=null;SKU.raz.value.w=0;LGT.tor.value.w=0;oceanM.uniforms.zat.value.w=0;raft.visible=false;fuN=0;if(fuG)fuG.visible=false;if(!ZAT)return;const z=ZAT;for(const n of z.p){n.P.g.visible=n.cop.visible=n.taz.visible=false;n.st='z';n.P.m.castShadow=true}if(z.mar){z.mar.P.g.visible=false;z.mar.st='z'}for(const o of[z.sca,z.cim,z.gal,z.tor,z.par])o.visible=false;for(const o of[z.fi,z.al,z.lu,z.rz,z.rn]){o.material.opacity=0;o.visible=false}}
for(const e of['porto','libero'])G.su(e,nauVia);
G.su('salpa',u=>{nauVia();if(u.sos.t<1e8)try{nauFai()}catch(e){console.error(e)}});
/* prima di partire: tutto visibile per tre fotogrammi, cosi' la scheda prepara i programmi */
G.su('scalda',v=>{if(!ZAT)return;const z=ZAT;for(const n of z.p){n.P.g.visible=n.cop.visible=n.taz.visible=!!v}for(const o of[z.sca,z.cim,z.gal,z.tor,z.par,z.fi,z.al,z.lu,z.rz,z.rn])o.visible=!!v;if(z.mar)z.mar.P.g.visible=!!v;if(fuG)fuG.visible=!!v});
/* parte l'SOS: tutti in zattera, razzo in cielo */
G.su('sos',s=>{if(!ZAT)return;const z=ZAT;nauVia();NAS.on=1;NAS.s=s;NAS.i=0;NAS.u=0;NAS.t=0;NAS.tr=2.2;NAS.y=0;NAS.vy=0;NAS.ny=1;NAS.nx=NAS.nz=NAS.wx=NAS.wz=NAS.g=NAS.sc=0;s.k=0;s.a=Math.atan2(B.p.x-s.x,B.p.z-s.z);raft.visible=true;NAS.y0=6;for(const n of z.p){raft.add(n.P.g);n.P.g.visible=true;n.P.g.position.set(0,0,0);n.st='z';n.T.fill(0);n.acq=n.k==='uomo'&&cur>.55;zatPose[n.acq?'acqua':n.k](n,time,0,0);n.gu.set(0,1,9);n.subito();n.u.bagno.value=1}if(z.fb)z.fb.visible=true});
/* ── la zattera sull'onda: segue l'acqua con molle smorzate, si inclina, si piega sulla cresta, va alla deriva o viene tirata sotto la murata ── */
function zatMoto(s,dt){const w=windD,h0=waterAt(29),h1=waterAt(31),ge=clamp((h1-h0)/1.5,-.85,.85),z=ZAT,cu=clamp(cur,0,1);if(NAS.y0>0){NAS.y0--;NAS.y=NAS.h=h0;NAS.vy=NAS.vh=0;NAS.g=ge;NAS.wx=NAS.wz=0}
 const dg=(ge-NAS.g)/Math.max(dt,.008);NAS.g=ge;NAS.vh+=(clamp((h0-NAS.h)/dt,-7,7)-NAS.vh)*(1-Math.exp(-dt*12));NAS.h=h0;const ae=(h0-NAS.y)*52-(NAS.vy-NAS.vh)*9;NAS.vy+=ae*dt;const ac=ae*.35;NAS.y+=NAS.vy*dt;NAS.y=clamp(NAS.y,h0-.22,h0+.30);
 const cr=.05*(.3+cu)*Math.sin(time*1.7+1)+.03*Math.sin(time*2.9),tx=-ge*w.x-cr*w.y,tz=-ge*w.y+cr*w.x;NAS.wx+=((tx-NAS.nx)*24-NAS.wx*3.4)*dt;NAS.wz+=((tz-NAS.nz)*24-NAS.wz*3.4)*dt;NAS.nx+=NAS.wx*dt;NAS.nz+=NAS.wz*dt;
 const sc=clamp(Math.abs(dg)*.30+Math.abs(ac)*.05-.12,0,1);NAS.sc+=(sc-NAS.sc)*(1-Math.exp(-dt*(sc>NAS.sc?9:1.4)));NAS.k+=(clamp(-dg/8,-.11,.11)-NAS.k)*(1-Math.exp(-dt*6));
 // piano: deriva col vento, o verso la murata quando la cima e' tesa
 const hd=B.hd||0,fx=Math.sin(hd),fz=Math.cos(hd),dx=s.x-B.p.x,dz=s.z-B.p.z;let lx=dx*fz-dz*fx,lz=dx*fx+dz*fz,vx=0,vz=0;const tira=NAS.f===2||NAS.f===3;NAS.att+=((tira?1:0)-NAS.att)*(1-Math.exp(-dt*(tira?1.8:.8)));
 if(tira){const gx=NAS.sg*NZX,gz=STZ;let ex=gx-lx,ez=gz-lz;const fuori=lx*NAS.sg<NZX-.25&&(lz<-12.2&&ez>0?0:lz>12.5&&ez<0?0:1);if(!fuori&&lx*NAS.sg<NZX-.25)ez=0;const l=Math.hypot(ex,ez)||1e-4,sp=Math.min(l*2+(l>.3?.7:0),6.4)*sstep(0,.8,NAS.t);NAS.vl=Math.hypot(gx-lx,gz-lz);vx=ex/l*sp;vz=ez/l*sp}
 else{const q=NZX-Math.abs(lx);if(q>0&&Math.abs(lz)<12.8)vx=(lx>0?1:-1)*q*2.2}
 const de=.35*(1-NAS.att)*(s.s===1?1:1.5);s.x+=(w.x*de+B.v.x*NAS.att+vx*fz+vz*fx)*dt;s.z+=(w.y*de+B.v.z*NAS.att-vx*fx+vz*fz)*dt;s.d=Math.hypot(dx,dz);NAS.lx=lx;NAS.lz=lz;
 {const a=tira?hd-NAS.sg*(Math.PI/2+.72):s.s===1?Math.atan2(-dx,-dz):s.a+.25,e=wrapA(a-s.a);s.a+=e*Math.min(1,dt*(tira?1.7:.7))}
 const n=vR.set(NAS.nx,1,NAS.nz).normalize();nQ.setFromUnitVectors(SU_,n);nQ2.setFromAxisAngle(SU_,s.a+.10*Math.sin(time*.3)*(1-NAS.att));raft.quaternion.copy(nQ).multiply(nQ2);probeD[31*4]=s.x+w.x*1.5;probeD[31*4+1]=s.z+w.y*1.5; // sonda 29 sotto la zattera (pesca.js), 31 un metro e mezzo sottovento: insieme danno la pendenza
 raft.position.set(s.x,NAS.y-.02,s.z);raft.updateMatrixWorld(true);
 // pieghe della gomma: la curva dell'onda nel riferimento della zattera
 const ca=Math.cos(s.a),sa=Math.sin(s.a),ax=w.x*ca-w.y*sa,az=w.x*sa+w.y*ca,d=zatU.defo.value;d.set(NAS.k*ax*ax,NAS.k*az*az,2*NAS.k*ax*az,clamp(-ac*.004,-.05,.09));zatU.ven.value.x=.22+.85*cu;zatU.bagno.value=.55+.45*cu;
 {const Z=oceanM.uniforms.zat.value;Z.set(s.x,s.z,1.30,raft.visible?1:0)}
 const dc=camera.position.distanceTo(raft.position);NAS.dc=dc;const v0=dc<(lv<4&&!mobile?34:19);z.m[0].visible=v0;z.m[1].visible=!v0;z.m[0].castShadow=z.m[1].castShadow=s.d<24;
 // schiaffo dell'onda sul bordo: spruzzi che volano dentro
 if(dc<90&&NAS.sc>.42&&(NAS.spe-=dt)<0){NAS.spe=rnd(.9,.35);const N=mobile?8:20;for(let i=0;i<N;i++){const a=rnd(.9,-.9),c=-(w.x*Math.cos(a)-w.y*Math.sin(a)),e=-(w.y*Math.cos(a)+w.x*Math.sin(a));emit(s.x+c*1.5,NAS.y+.15,s.z+e*1.5,-c*rnd(2.5,.2)+c*.8,rnd(3.4,1.2)*(.6+NAS.sc),-e*rnd(2.5,.2)+e*.8,rnd(1.1,.5),Math.random()<.7?1:0)}}}
/* punto della mano nel riferimento della persona */
const palmo=(n,s,o)=>{const q=NQ[s],X=n.X,h=n.hl,e=.032;return o.copy(n.P.mp[n.P.i('man'+s)]).add(nA.set(X[q+3]*h+X[q+6]*e,X[q+4]*h+X[q+7]*e,X[q+5]*h+X[q+8]*e))};
/* cima fra due punti nel mondo: k = pancia; se vola (t<1) il capo segue la traiettoria e la cima si srotola dietro */
function cima(a,b,pan,t=1){const z=ZAT,P=z.cp,Nn=z.cn,k=5,n=CIN+1,L=a.distanceTo(b);let px=0,py=0,pz=0;for(let i=0;i<n;i++){const u=i/CIN,q=u*t;let x=lerp(a.x,b.x,q),y=lerp(a.y,b.y,q),e=lerp(a.z,b.z,q);if(t<1){y+=L*.16*4*q*(1-q)*.8-(1-u)*u*L*.10*t;const g=(1-t)*.30*Math.sin(Math.PI*u);x+=g*Math.sin(u*34-t*15);y+=g*Math.cos(u*34-t*15);e+=g*Math.sin(u*29+1)*.7}else{y-=pan*4*u*(1-u);y=Math.max(y,NAS.y+.02+.05*Math.sin(u*19+time*2)-(u<.12?-1:0)*0)}
  const dx=i?x-px:b.x-a.x,dy=i?y-py:.3,dz=i?e-pz:b.z-a.z,l=Math.hypot(dx,dy,dz)||1,tx=dx/l,ty=dy/l,tz=dz/l;let sx=tz,sz=-tx;const m=Math.hypot(sx,sz)||1;sx/=m;sz/=m;const ux=ty*sz,uy=tz*sx-tx*sz,uz=-ty*sx;for(let j=0;j<k;j++){const g=j/k*6.2832,c=Math.cos(g),d=Math.sin(g),o=(i*k+j)*3,X=sx*c+ux*d,Y=uy*d,Z=sz*c+uz*d;Nn[o]=X;Nn[o+1]=Y;Nn[o+2]=Z;P[o]=x+X*.014;P[o+1]=y+Y*.014;P[o+2]=e+Z*.014}px=x;py=y;pz=e}
 const at=z.cim.geometry.attributes;at.position.needsUpdate=at.normal.needsUpdate=true;z.cim.visible=true;z.gal.visible=t<1;if(t<1)z.gal.position.set(px,py,pz)}
/* ── camminare e stare in piedi sul ponte ── */
function andatura(n,k=1,sc=0){const H=n.g.gi.bacino.y,Q=nauP_.base(n,n.pos.x,n.pos.y,n.pos.z,n.w),s=Math.sin(n.fa),c=Math.cos(n.fa),h=H/.94;Q.bacino(.025*c*k,H*.955-.018*Math.abs(s)*k-.04*sc,0,.06*k+.05*sc,.07*s*k,.03*c*k).schiena(.07+.06*sc,-.07*s*k,-.02*c*k,.07+.06*sc,-.06*s*k,0);
 Q.piede('S',.105*h,n.an+Math.max(0,c)*.11*k,.30*h*s*k,.12,.1,1,.12,Math.max(0,c)*.25*k).piede('D',-.105*h,n.an+Math.max(0,-c)*.11*k,-.30*h*s*k,-.12,.1,1,-.12,Math.max(0,-c)*.25*k);
 Q.mano('S',(.30+.10*sc)*h,H*(.93+.12*sc),(.06-.17*s*k+.10*sc)*h,.05,-1,.35,-1,-.1,.1,.5,.1,-1,.5,.5,.3).mano('D',-(.30+.10*sc)*h,H*(.93+.12*sc),(.06+.17*s*k+.10*sc)*h,-.05,-1,.35,1,-.1,.1,-.5,.1,-1,.5,.5,.3);return Q}
function cammina(n,dt,v,sc){const q=n.pas[n.ip];if(!q)return true;const o=n.pos,dx=q[0]-o.x,dz=q[1]-o.z,l=Math.hypot(dx,dz);if(l<.10){n.ip++;return n.ip>=n.pas.length}const st=Math.min(l,v*dt);o.x+=dx/l*st;o.z+=dz/l*st;const su=Math.abs(o.x)<1.27&&o.z>-6.42&&o.z<-4.08?1.385:1.0;o.y+=(su-o.y)*(1-Math.exp(-dt*7));n.w+=wrapA(Math.atan2(dx,dz)-n.w)*(1-Math.exp(-dt*6));n.fa+=st/(.62*n.g.gi.bacino.y/.94)*Math.PI;andatura(n,1,sc);return false}
/* all'ormeggio si alzano e salutano: una mano chiude la coperta, l'altra sventola */
const NPIE={uomo:[-1.46,1,-4.80],donna:[-.55,1.385,-4.45],ragazzo:[-1.46,1,-5.52]};
function saluta(n,t){const H=n.g.gi.bacino.y,h=H/.94,Q=nauP_.base(n,n.pos.x,n.pos.y,n.pos.z,n.w),s=Math.sin(t*5.2+n.sor),e=Math.sin(t*.8+n.sor);Q.bacino(.02*e,H*.965,0,.03,0,.03*e).schiena(.05,0,.03*s,.05,0,.03*s);Q.piede('S',.12*h,n.an,.05,.15,.1,1,.2).piede('D',-.12*h,n.an,-.04,-.15,.1,1,-.25);
 Q.mano('S',.03*h,H+.36*h,.24*h,-.8,.1,.4,0,-.1,-1,1,-.6,-.2,1.1,1.1,.7).mano('D',-(.36+.10*s)*h,H+.78*h,.16*h,-.3*s,1,.1,0,0,1,-1,-.4,-.2,.12,.12,.1)}
G.su('attracca',()=>{if(ZAT&&NAS.on)for(const n of ZAT.p)if(n.st==='p'||n.st==='c'){n.st='v';n.ts=0;n.om=3.4;n.omM=4;n.pos.set(...NPIE[n.k]);n.w=-Math.PI/2}});
/* percorsi: dalla murata al posto a sedere, dalla porta della tuga alla murata */
const NPAS={uomo:[[-1.05,-6.15],[-.86,-4.80]],donna:[[-1.02,-6.15],[-.98,-4.55],[-1.42,-4.14]],ragazzo:[[-1.05,-6.15],[-.86,-5.50]]},
 perPosto=(k,g)=>g<0?[[-1.78,-7.7],[-1.28,-6.72],...NPAS[k]]:[[1.74,-7.7],[1.34,-6.72],[.85,-6.0],...NPAS[k]],
 perMurata=g=>g>0?[[1.36,-4.6],[1.34,-6.6],[1.72,-7.5],[1.98,-8.12]]:[[1.36,-4.6],[1.20,-6.35],[-1.0,-6.35],[-1.30,-6.72],[-1.78,-7.5],[-1.98,-8.12]];
/* la salita: piedi sul bordo, scaletta, a cavalcioni del capodibanda, in coperta. u 0..1; g lato; yR quota della zattera vista dalla barca */
function salita(n,u,g,yR){const H=n.g.gi.bacino.y,h=H/.94,a=n.an,A=g>0?'S':'D',C=g>0?'D':'S',tb=yR+.43,yb=1.93,Q=nauP_.base(n,g*2.88,0,STZ,-g*Math.PI/2),k1=sstep(.0,.16,u),k2=sstep(.26,.42,u),k3=sstep(.48,.64,u),k4=sstep(.76,.92,u),mz=(a,b,c,d)=>lerp(lerp(lerp(a,b,k2),c,k3),d,k4);
 // z cresce verso l'interno della barca, x verso prua (lato del marinaio) moltiplicato per g
 Q.bacino(0,mz(Math.min(tb+H*.93,yb+.02),yb-.10*h,yb+.16,1+H*.86),mz(-.32,-.20,.02,.78),mz(.22,.42,.30,.22),mz(0,0,g*.55,0),mz(0,g*.05,g*.10,0)).schiena(mz(.10,.34,.20,.20),0,0,mz(.10,.30,.18,.18),0,0);
 Q.piede(C,-g*.11,mz(tb+a,1.05,1.42,1+a),mz(-.14,-.09,-.24,.70),-g*.25,.4,1,-g*.1,mz(0,.1,.5,0)).piede(A,g*.11,mz(tb+a,Math.max(tb+a,.80),1+a+.12,1+a),mz(-.12,-.10,.50,.92),g*.3,.5,1,g*.15,mz(0,.1,.2,0));
 Q.mano(C,-g*mz(.24,.24,.26,.34),mz(yb,yb,yb+.01,1+H*.98),mz(.0,.04,.02,.88),0,.1,1,0,-1,0,-g*.6,.3,-1,mz(.9,1.1,1.1,.3),mz(.9,1.1,1.1,.3),.4).mano(A,g*mz(.24,.36,.46,.34),mz(yb,yb+.26,yb+.20,1+H*1.05),mz(.0,.42,.60,1.02),g*.2,.35,1,-g*.7,-.3,.3,g*.5,-.6,-.5,mz(.9,1.2,1.2,.4),mz(.9,1.2,1.2,.4),.5)}
/* il marinaio: attesa col braccio alzato, lancio, recupero a mani alterne, aiuto alla salita */
const marPose={
 base(n,g){return nauP_.base(n,g*1.98,1,-8.12,g*Math.PI/2)},
 gambe(Q,n,z=0){Q.piede('S',.17,n.an,.24+z,.2,.1,1,.2).piede('D',-.17,n.an,-.06+z,-.2,.1,1,-.3)},
 attesa(n,g,t,v){const Q=this.base(n,g),H=.94,s=Math.sin(t*lerp(2.6,4.4,v)),A=g>0?'S':'D',C=g>0?'D':'S';Q.bacino(0,H*.96,.14,.06,0,.03*s).schiena(.07,0,.04*s,.07,0,.03*s);this.gambe(Q,n);Q.mano(C,-g*.30,.965,.80,0,-.1,1,0,-1,0,-g*.6,.2,-1,.8,.8,.3).mano(A,g*(.42+.20*s),1.86,.22,g*.3*s,1,.15,0,0,1,g,-.5,-.2,.15,.12,.1)},
 lancio(n,g,k){const Q=this.base(n,g),H=.94,a=sstep(0,.42,k),b=sstep(.42,.62,k),e=sstep(.8,1,k),z=lerp(lerp(.30,-.42,a),.86,b),y=lerp(lerp(1.1,1.02,a),1.86,b)-.45*e;Q.bacino(0,H*.94,lerp(.10-.14*a,.22,b),lerp(-.05*a,.20,b),lerp(-.35*a,.25,b),0).schiena(lerp(-.10*a,.20,b),lerp(-.25*a,.22,b),0,lerp(-.08*a,.16,b),lerp(-.25*a,.22,b),0);this.gambe(Q,n);
  Q.mano('D',-.26+.14*b,y,z,.1,lerp(-.6,.5,b),1,.6,-.6,-.1,-1,-.5,-.4,lerp(1.4,.3,b),lerp(1.4,.3,b),.6).mano('S',.22,1.12,.36,-.8,-.1,.5,0,-.9,-.3,1,-.5,-.3,1.3,1.3,.7)},
 tira(n,g,t){const Q=this.base(n,g),H=.94,p=t*4.0,s=Math.sin(p);Q.bacino(.03*s,H*.90,.06-.07*Math.cos(p*2),-.10-.05*Math.cos(p*2),.10*s,0).schiena(.02,.12*s,0,.05,.12*s,0);this.gambe(Q,n,.04);
  for(const[m,k,o]of[['S',1,0],['D',-1,Math.PI]]){const c=.5+.5*Math.cos(p+o),l=Math.max(0,-Math.sin(p+o));Q.mano(m,k*.05+g*.03,1.14+.12*c+.10*l,.26+.46*c,-k*.9,-.05,.35,0,-.95,-.25,k,-.55,-.4,1.45,1.45,.8)}},
 aiuta(n,g,u){const Q=this.base(n,g),H=.94,k=sstep(.02,.20,u),q=sstep(.34,.62,u),e=sstep(.72,.95,u),l=k*(1-q);Q.bacino(g*.10*k,H*(.95-.05*l),.16+.20*l-.10*q,.06+.30*l-.10*q*(1-e),g*.22*k,0).schiena(.07+.30*l-.06*q,g*.12*k,0,.07+.24*l,g*.12*k,0);this.gambe(Q,n);
  const x=g*lerp(.30,.60,k),y=lerp(1.1,lerp(lerp(1.02,1.30,q),1.22,e),k),z=lerp(.5,lerp(lerp(1.00,.46,q),.02,e),k);Q.mano('S',x+.10,y,z,-.1,lerp(-.5,.1,q),1,-.5,-.7,0,1,-.4,-.3,lerp(.4,1.1,k),lerp(.4,1.1,k),.5).mano('D',x-.10,y+.03,z-.03,.1,lerp(-.5,.1,q),1,.5,-.7,0,-1,-.4,-.3,lerp(.4,1.1,k),lerp(.4,1.1,k),.5)}};
/* ── camera del soccorso: di poppa, dal lato della zattera ── */
function camSalva(dt){const g=NAS.sg,ya=(O.yaw-G.y0)*.9,pi=clamp(O.pit-G.p0,-.15,.8),c=Math.cos(ya),s=Math.sin(ya),R=(camera.aspect<1?1.45:1)*O.dist/G.d0,hd=B.hd||0,fx=Math.sin(hd),fz=Math.cos(hd),l1=clamp((NAS.lx||0)*g-NZX,0,13),l2=clamp((NAS.lz||0)-STZ,-12,16),R1=R*(1+l1*.045+Math.abs(l2)*.03),tx=g*(3.1+l1*.46),tz=-8.3+l2*.34;let ox=g*3.5*R1,oz=-8.3*R1;const X=ox*c+oz*s,Z=oz*c-ox*s,wx=tx+X,wz=tz+Z,y=waterAt(29)*.5+B.p.y*.5;
 vR3.set(B.p.x+wx*fz+wz*fx,y+4.3+R*9*Math.sin(pi),B.p.z-wx*fx+wz*fz);vR4.set(B.p.x+tx*fz+tz*fx,y+.65,B.p.z-tx*fx+tz*fz);NAS.cam=Math.min(1,NAS.cam+dt*.7);const e=sstep(0,1,NAS.cam);camP.x+=B.v.x*dt;camP.z+=B.v.z*dt;camT.x+=B.v.x*dt;camT.z+=B.v.z*dt;camP.lerp(vR3,1-Math.exp(-dt*(.6+2.2*e)));camT.lerp(vR4,1-Math.exp(-dt*(1.2+2.6*e)));camera.up.set(0,1,0);fovT=lerp(46,camera.aspect<1?42:35,e);const fl=Math.max(waterAt(21),waterAt(22))+1.1;if(camP.y<fl)camP.y+=(fl-camP.y)*(1-Math.exp(-dt*12));O.yaw+=(G.y0-O.yaw)*(ptr.size?0:1-Math.exp(-dt*.8))}
/* ── segnali: razzo rosso, torcia o fumo, luce in cima ── */
function razzo(x,y,z){NAS.raz={p:V3(x,y,z),v:V3(rnd(4,-4)+windD.x*3,rnd(66,60),rnd(4,-4)+windD.y*3),t:0,f:0,o:V3(x,y,z)};G.di('razzo',NAS.raz.p);if(AC){const d=camera.position.distanceTo(NAS.raz.p),w=AC.currentTime+Math.min(d/340,1.2),g=clamp(60/(d+20),.12,.8);burst(A.wh,w,'bandpass',2600,500,1.5,.35*g);burst(A.wh,w+1.9,'lowpass',900,200,.5,.5*g)}}
function segnali(s,dt){const z=ZAT,cam=camera.position,viva=s.s===1,nt=S.tod==='night'||S.tod==='dusk',D=raft.position;
 // luce stroboscopica in cima e lume sotto la tenda
 const bl=time%1.6<.09||(time%1.6>.2&&time%1.6<.27)?1:0;zatU.luc.value.set(bl*6*nkS+.02,nt?nkS*.5:0);const dc=NAS.dc;z.lu.visible=true;z.lu.position.set(0,1.52,ZA[2]).applyMatrix4(raft.matrixWorld);z.lu.material.opacity=bl*Math.min(1,nkS*2.4);z.lu.scale.setScalar(.5+dc*.030);nauU.lam.value=nt?nkS*3*(bl?1:.15):0;
 // torcia in mano alla donna finche' e' in zattera
 const n=z.p[1],acc=viva&&NAS.f<3&&(!n||n.st==='z'),L=LGT.tor.value;NAS.v=n&&n.st!=='z'?0:NAS.v+((acc?1:0)-NAS.v)*(1-Math.exp(-dt*(acc?2:5)));const fl=.82+.13*Math.sin(time*31)+.09*Math.sin(time*47+1)+rnd(.06,-.06);
 if(NAS.v>.02&&n){palmo(n,'D',vR);const k=n.P.mq[n.P.i('manD')],as=vR2.copy(n.P.R.manD.as).applyQuaternion(k);z.tor.visible=true;z.tor.quaternion.setFromUnitVectors(SU_,as);z.tor.position.copy(vR).addScaledVector(as,.06);vR.addScaledVector(as,.23).applyMatrix4(raft.matrixWorld);
  const q=NAS.v*fl*(nt?1:.45);L.set(vR.x,vR.y+.04,vR.z,q*nkS*2.6);LGT.torC.value.setRGB(1,nt?.20:.42,nt?.09:.14);z.fi.visible=z.al.visible=true;z.fi.position.copy(vR);z.fi.material.opacity=Math.min(1,nkS*2.2)*q;z.fi.scale.setScalar(.34+dc*.012);z.al.position.copy(vR);z.al.material.opacity=Math.min(1,nkS*1.5)*q*.55;z.al.scale.setScalar(nt?2.6+dc*.055:.9+dc*.02);
  NAS.fu=(NAS.fu||0)+dt*(nt?7:lv>4?11:19)*NAS.v;while(NAS.fu>1){NAS.fu--;const r=rnd(.1,-.1);nt?fuma(vR.x+r,vR.y+.08,vR.z,rnd(.5,-.5),rnd(1.6,.8),rnd(.5,-.5),rnd(3.4,2.2),.10,.62,.30,.62,.55,.52,1):fuma(vR.x+r,vR.y+.05,vR.z,rnd(.7,-.7),rnd(2.2,1.1),rnd(.7,-.7),rnd(6.2,4.2),.14,1.05,.95,.80,.165,.016,0)}}
 else{z.tor.visible=z.fi.visible=z.al.visible=false;
  // di notte, spenta la torcia, un faro di lavoro sul portale di poppa illumina zattera, scaletta e acqua
  const fa=nt&&NAS.on&&(NAS.f>=2||NAS.fa>.01)?1:0;if(fa){NAS.fa+=((NAS.f===2||NAS.f===3||NAS.f===4&&NAS.t<5?1:0)-NAS.fa)*(1-Math.exp(-dt*2.5));vR.set(NAS.sg*3.1,4.7,-10.3).applyMatrix4(nM);L.set(vR.x,vR.y,vR.z,NAS.fa*nkS*11);LGT.torC.value.setRGB(1,.83,.60);z.fi.visible=true;z.fi.position.copy(vR);z.fi.material.opacity=Math.min(1,nkS*3)*NAS.fa*.5;z.fi.scale.setScalar(.5+camera.position.distanceTo(vR)*.03)}else{NAS.fa=0;L.w=0}}
 // razzo a paracadute: sale, si accende, scende piano
 if(viva&&!NAS.f&&!NAS.raz&&(NAS.tr-=dt)<0){const q=s.left<60;if(NAS.tr>-9||q&&s.d>60||0){NAS.tr=q?99:-9;razzo(D.x,D.y+1.6,D.z)}}
 const r=NAS.raz,Rz=SKU.raz.value;if(!r){Rz.w=0;z.rz.visible=z.rn.visible=z.par.visible=false;return}
 r.t+=dt;let k=0;if(!r.f){r.v.y-=16*dt;r.p.addScaledVector(r.v,dt);k=.35;NAS.rf=(NAS.rf||0)+dt*46;while(NAS.rf>1){NAS.rf--;const u=Math.random()*dt;fuma(r.p.x-r.v.x*u,r.p.y-r.v.y*u,r.p.z-r.v.z*u,rnd(.4,-.4),rnd(3,0),rnd(.4,-.4),rnd(5.5,3.5),.35,.75,.42,.72,.66,.62,0)}if(r.t>2.5){r.f=1;r.t=0;r.v.multiplyScalar(.25)}}
 else{r.v.x+=(windD.x*2.4*(.4+cur)-r.v.x)*dt;r.v.z+=(windD.y*2.4*(.4+cur)-r.v.z)*dt;r.v.y+=(-3.1-r.v.y)*dt*1.4;r.p.addScaledVector(r.v,dt);k=sstep(0,.35,r.t)*(1-sstep(27,31,r.t))*(1+.8*Math.exp(-r.t*2))*(.9+.07*Math.sin(time*23)+.06*Math.sin(time*37));NAS.rf=(NAS.rf||0)+dt*2.2;while(NAS.rf>1){NAS.rf--;fuma(r.p.x,r.p.y+1,r.p.z,0,1.5,0,rnd(6,4),.6,1.3,.20,.72,.55,.50,0)}if(r.t>31||r.p.y<2){NAS.raz=null}}
 const d=cam.distanceTo(r.p),fg=Math.exp(-d*uFog.value*.5);vR.copy(r.p).sub(cam).normalize();Rz.set(vR.x,vR.y,vR.z,r.f?k*(S.tod==='day'?.14:nkS*.62)*fg:0);const sw=r.f?1:0;z.rz.visible=z.rn.visible=true;z.rz.position.copy(r.p);z.rz.position.x+=sw*Math.sin(time*1.3)*.9;z.rn.position.copy(z.rz.position);z.rz.material.opacity=Math.min(1,k*(.25+nkS)*1.1)*fg;z.rz.scale.setScalar((r.f?12:3)+d*(r.f?.13:.03));z.rn.material.opacity=Math.min(1,k*1.3)*fg;z.rn.scale.setScalar(1.6+d*.016);z.par.visible=!!r.f;z.par.position.copy(r.p);z.par.position.y+=3.1;z.par.rotation.z=.16*Math.sin(time*1.3)}
/* ── un fotogramma ── */
function nauStep(dt){if(!NAS.on||!ZAT||!U||dt<=0){if(fuN>0)fumoStep(dt);if(!ZAT&&U&&U.sos.s===1){const s=U.sos;s.d=Math.hypot(s.x-B.p.x,s.z-B.p.z);s.k=s.d<21&&Math.abs(B.spd)<2.8?s.k+dt/5:Math.max(0,s.k-dt*.2)}return}const s=NAS.s,z=ZAT;if(raft.visible){zatMoto(s,dt);if(s.s!==1&&s.d>330)raft.visible=false}else oceanM.uniforms.zat.value.w=0;
 nM.copy(boat.matrixWorld);nMi.copy(nM).invert();NAS.t+=dt;const viva=s.s===1,d=s.d,mar=z.mar,cu=clamp(cur,0,1),fermo=viva&&d<21+(NAS.f?4:0)&&Math.abs(B.spd)<2.8+(NAS.f?.5:0);
 // il marinaio esce dalla tuga quando la zattera e' vicina e rientra a cose fatte
 if(mar){const g=NAS.sg;if(mar.st==='z'&&viva&&d<80){mar.st='c';NAS.sg=NAS.lx>0?1:-1;mar.pos.set(1.1,1,-3.72);mar.w=Math.PI;mar.pas=perMurata(NAS.sg);mar.ip=0;mar.P.g.visible=true;andatura(mar);mar.subito()}
  if(mar.st==='c'){if(cammina(mar,dt,viva&&d<30?2.3:1.6,cu*.6)){mar.st='m'}}
  else if(mar.st==='m'){mar.om=NAS.f===1?15:9;mar.omM=NAS.f===1?18:11;if(NAS.f===1)marPose.lancio(mar,g,NAS.t/.95);else if(NAS.f===2)marPose.tira(mar,g,time);else if(NAS.f===3)marPose.aiuta(mar,g,NAS.u);else marPose.attesa(mar,g,time,1-sstep(20,70,d));if((!NAS.f||NAS.f===4)&&(!viva||d>110)){mar.st='r';mar.pos.set(g*1.98,1,-8.12);mar.w=g*Math.PI/2;mar.pas=perMurata(g).slice(0,-1).reverse().concat([[1.1,-3.66]]);mar.ip=0}
   if(!NAS.f&&viva&&d<60&&NAS.lx*g<-5){mar.st='c';mar.pos.set(g*1.98,1,-8.12);mar.w=g*Math.PI/2;NAS.sg=-g;mar.pas=[...perMurata(g).slice(0,-1).reverse().slice(0,g>0?2:3),...perMurata(-g).slice(g>0?1:1)];mar.ip=0}}
  else if(mar.st==='r'){if(cammina(mar,dt,1.7,cu*.6)){mar.st='f';mar.P.g.visible=false}}
  if(mar.P.g.visible){const f=mar.st==='m'?vR.copy(raft.position).setY(raft.position.y+.9).applyMatrix4(nMi):vR.set(mar.pos.x+Math.sin(mar.w)*5,2.2,mar.pos.z+Math.cos(mar.w)*5);mar.gu.lerp(f,1-Math.exp(-dt*4));mar.risolvi(dt)}}
 // fasi: 0 libera, 1 lancio, 2 recupero, 3 salita, 4 finito
 const pronto=!mar||mar.st==='m';if(viva){
  if(!NAS.f){if(fermo&&pronto){NAS.f=1;NAS.t=0;NAS.u=0;if(!mar)NAS.sg=NAS.lx>0?1:-1;say('Lancio la cima: resta fermo','sos',1.6)}else if(fermo)say('Fermo così: preparo la cima','sos',.6)}
  else if((NAS.no=fermo?0:(NAS.no||0)+dt)>1.2&&(NAS.f<3||NAS.u<.3)){NAS.no=0;NAS.f=0;NAS.cr=1;const n=z.p[NAS.i];if(n&&n.st==='s'){n.porta(nM2.copy(raft.matrixWorld).invert().multiply(nM),raft);n.st='z'}NAS.u=0}
  else{if((NAS.beep-=dt)<0){NAS.beep=.6;nota(520+s.k*300,.1,.05)}
   if(NAS.f===1&&NAS.t>.95*.52+.35+d*.028){NAS.f=2;NAS.t=0;NAS.vl=99;vib(30)}
   else if(NAS.f===2){if(NAS.vl<.7){NAS.f=3;NAS.t=0;NAS.u=0}}
   else if(NAS.f===3){const u0=NAS.u,n=z.p[NAS.i];NAS.u+=dt/1.6;if(n&&n.st==='z'){n.porta(nM2.copy(nMi).multiply(raft.matrixWorld),nave);n.st='s';n.om=11;n.omM=13}
     if(u0<.78&&NAS.u>=.78){G.di('salvataggio',NAS.i);nota(660+NAS.i*110,.16,.08);vib(40)}
     if(NAS.u>=1){if(n){n.st='c';n.pos.set(NAS.sg*2.05,1,STZ);n.w=-NAS.sg*Math.PI/2;n.fa=0;n.pas=perPosto(n.k,NAS.sg);n.ip=0;n.om=10;n.omM=10}NAS.i++;NAS.u=0;if(NAS.i>2){NAS.f=4;NAS.t=0;NAS.cr=1}}}
   s.k=Math.min(1,NAS.f>=3?(NAS.i+NAS.u*.99)/3:NAS.i/3+.02);if(NAS.i>2)s.k=1;if(NAS.f<4)say(NAS.f>1?`Fermo così: li stiamo tirando a bordo, ${NAS.i} di 3`:'Lancio la cima: resta fermo','sos',.6)}}
 else if(NAS.f&&(NAS.f<4||NAS.t>6)){if(NAS.f<4)NAS.cr=1;NAS.f=0}
 // cima: vola, si tende, pende mentre salgono, torna a bordo
 const g=NAS.sg;NAS.cr=Math.max(0,NAS.cr-dt*1.4);if(NAS.f>=1&&NAS.f<4||NAS.cr>0){if(mar&&NAS.f<3&&NAS.f)palmo(mar,'D',vR).applyMatrix4(nM);else vR.set(g*2.62,1.98,STZ+.95).applyMatrix4(nM);vR2.set(-.36,.47,1.33).applyMatrix4(raft.matrixWorld);if(NAS.f===1){const T1=.35+d*.028,q=clamp((NAS.t-.50)/T1,0,1);if(NAS.t>.50)cima(vR,vR2,0,Math.min(.999,q))}else{if(NAS.cr>0&&!NAS.f)vR2.lerp(vR,1-NAS.cr);cima(vR,vR2,NAS.f===2?.02+vR.distanceTo(vR2)*(.030+.018*Math.sin(time*4)):.25)}}else{z.cim.visible=z.gal.visible=false}
 // scaletta: si srotola quando la zattera arriva
 {const v=NAS.f===2||NAS.f===3?1:0;NAS.sl=clamp((NAS.sl||0)+(v?dt*1.6:-dt*1.1),0,1);const e=NAS.sl*NAS.sl*(3-2*NAS.sl);z.sca.visible=e>.01;if(e>.01){z.sca.scale.set(g,Math.max(.04,e),1);z.sca.position.set(0,1.95*(1-Math.max(.04,e)),STZ)}}
 // persone
 const yR=vR.copy(raft.position).applyMatrix4(nMi).y,rl=vR2,shD=camera.position.distanceTo(B.p);vR3.copy(B.p).setY(B.p.y+2.4).applyMatrix4(nM2.copy(raft.matrixWorld).invert());vR4.copy(camera.position).applyMatrix4(nMi);
 z.p.forEach((n,i)=>{const P=n.P,inZ=n.st==='z';if(inZ&&!viva){P.g.visible=false;return}if(!P.g.visible)return;const dc=inZ?NAS.dc:shD,lo=dc>(lv<4&&!mobile?30:17)?1:0;if(lo!==n.l)n.lod(lo);P.m.castShadow=dc<60;n.occ=clamp(cu*.5+NAS.sc,0,1);
  if(inZ){if(dc>130&&(frameN+i)%3)return;const v=1-sstep(18,95,d);n.om=9;n.omM=11;zatPose[n.acq?'acqua':n.k](n,time,clamp(NAS.sc*1.1,0,1),v);n.gu.lerp(vR3,1-Math.exp(-dt*3));n.boc=n.k==='ragazzo'?0:.55*sstep(.2,.8,Math.sin(time*2.6+i*2))*v}
  else if(n.st==='s'){salita(n,NAS.f===3&&NAS.i===i?NAS.u:1,g,yR);rl.set(g*1.9,2.4,-8.1);n.gu.lerp(rl,1-Math.exp(-dt*5));n.boc=.3}
  else if(n.st==='c'){if(cammina(n,dt,1.55,.35+cu*.5)){n.st='p';n.ts=0;n.om=6;n.omM=7}n.gu.lerp(rl.set(n.pos.x+Math.sin(n.w)*4,1.9,n.pos.z+Math.cos(n.w)*4),1-Math.exp(-dt*4));n.boc=0}
  else if(n.st==='v'){n.ts+=dt;n.w+=wrapA(Math.atan2(vR4.x-n.pos.x,vR4.z-n.pos.z)-n.w)*(1-Math.exp(-dt*1.5));saluta(n,time);if(n.ts>1.5){n.om=8;n.omM=9}n.gu.lerp(vR4,1-Math.exp(-dt*3));n.boc=.25;n.taz.visible=false;n.cop.material.userData.u.apre.value=1;n.cop.visible=true}
  else{n.ts+=dt;const c=(n.ts+i*3.1)%n.sor,b=n.ts>3?sstep(0,.5,c)*sstep(1.9,1.3,c):0,X=nM.elements,w=NSED[n.k][3],cw=Math.cos(w),sw=Math.sin(w),fl=X[1]*cw-X[9]*sw,ff=X[1]*sw+X[9]*cw;pontePose[n.k](n,time,cu*.7,b,clamp(fl*1.1,-.35,.35));n.T[3]+=ff*.25;n.T[6]+=ff*.35;n.T[9]+=ff*.35;if(n.ts>1.2){n.om=9;n.omM=10}
   // si guardano fra loro, il mare, chi guarda la scena
   if((n.tg=(n.tg||0)-dt)<0){n.tg=rnd(5,1.6);const q=Math.random();n.gd??=V3();if(q<.55){const e=NSED[NORD[(i+1+(q<.27?1:0))%3]];n.gd.set(e[0],e[1]+.7,e[2])}else if(q<.8&&shD<30)n.gd.copy(vR4);else n.gd.set(rnd(9,-9),1.4,-16)}n.gu.lerp(n.gd,1-Math.exp(-dt*2.2));n.boc=0;
   const cp=n.cop,u=cp.material.userData.u;cp.visible=n.ts>.35;u.apre.value=sstep(.35,1.7,n.ts);u.ven.value=.25+.9*cu;n.u.bagno.value=Math.max(.35,1-n.ts*.01);
   const tz=n.taz;tz.visible=n.ts>2.1&&!lo}
  n.risolvi(dt);
  if(n.taz.visible){palmo(n,'D',vR);palmo(n,'S',rl);n.taz.position.copy(vR).add(rl).multiplyScalar(.5);n.taz.position.y+=.012;const w=NSED[n.k][3];n.taz.quaternion.setFromEuler(neA.set(-clamp((n.taz.position.y-NSED[n.k][1]-.34)*2.6,0,.75),w,0,'YXZ'));n.taz.scale.setScalar(sstep(2.1,2.5,n.ts));if((n.vap=(n.vap||0)-dt)<0&&shD<16){n.vap=.28;vR.copy(n.taz.position).applyMatrix4(nM);fuma(vR.x,vR.y+.06,vR.z,B.v.x*.8,.35,B.v.z*.8,1.1,.035,.13,.16,.9,.92,.95,0)}}});
 if(z.fb)z.fb.visible=viva;
 segnali(s,dt);fumoStep(dt);
 // la camera si avvicina solo mentre si lavora alla murata; se arriva un'onda anomala torna al timone
 const R=U.onda,cg=NAS.f>=1&&NAS.f<4&&S.cam===0&&!(R.on&&!R.hit&&R.eta<4.5);if(cg&&!G.cam){NAS.cam=0;G.cam=camSalva}else if(!cg&&G.cam===camSalva&&(NAS.cf=(NAS.cf||0)+dt)>(NAS.f===4||!viva?1.6:.1)){NAS.cf=0;G.cam=null;camInit=1}else if(cg)NAS.cf=0}
const nM2=new T.Matrix4();
G.ogni.push(nauStep);
G.dev={...G.dev,loadNau,nauFai,NAS,ZAT:()=>ZAT,NAU:()=>NAU,razzo,nauStep,Naufrago};
