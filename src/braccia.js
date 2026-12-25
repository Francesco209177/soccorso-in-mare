
/* ───────── Braccia viste dagli occhi: maniche di cerata con pieghe simulate (braccia.json, src/manica.py), polsino, gomito e polso come quelli di una persona ───────── */
let BRAC=null,bracP=null;
const loadBraccia=()=>bracP??=(async()=>{const r=await fetch('braccia.json');if(!r.ok)throw Error('braccia.json '+r.status);const J=await r.json(),o={};
 for(const q of['S','D']){const d=J[q],K=d.th.length,[p,n,a]=await Promise.all([d.p,d.n,d.a].map(l=>Promise.all(l.map(x=>unpack(x,1))))),N=d.nu*d.nv;for(let k=1;k<K;k++)for(let i=0;i<N*3;i++)p[k][i]+=p[k-1][i];
  const g=new T.BufferGeometry(),B0=1,P=new Float32Array(N*3),mu=new Float32Array(N*2),si=new Uint8Array(N*4),sw=new Float32Array(N*4),col=new Float32Array(N*3),ix=[];
  for(let i=0;i<d.nu;i++){const x=d.x[i],w=sstep(d.la-.05,d.la+.05,x),t=clamp((x-d.la-.04)/(d.lb-.09),0,1)*2,z=t<1?[1,2,t]:[2,3,t-1];
   for(let j=0;j<d.nv;j++){const v=i*d.nv+j;for(let c=0;c<3;c++)P[v*3+c]=p[B0][v*3+c]*d.s+(c?0:d.la);mu[v*2]=d.l[i];mu[v*2+1]=j/(d.nv-1);const ws=(1-w)*clamp((d.la-.09-x)/(d.la-.09-d.x[0]),0,1);si.set([0,z[0],z[1],4],v*4);sw.set([1-w-ws,w*(1-z[2]),w*z[2],ws],v*4);col[v*3]=col[v*3+1]=col[v*3+2]=(a[B0][v]/255)**2.4;
    if(i<d.nu-1&&j<d.nv-1){const e=v+d.nv;ix.push(v,v+1,e,v+1,e+1,e)}}}
  g.setIndex(ix);g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(new Float32Array(n[B0]).map(x=>x/127),3));g.setAttribute('mu',new T.BufferAttribute(mu,2));g.setAttribute('color',new T.BufferAttribute(col,3));g.setAttribute('skinIndex',new T.BufferAttribute(si,4));g.setAttribute('skinWeight',new T.BufferAttribute(sw,4));
  // le altre pieghe del gomito come scarti da quella di base
  const MP=[],MN=[],MC=[],th=[];for(let k=0;k<K;k++)if(k!==B0){const x=new Float32Array(N*3),y=new Float32Array(N*3),z=new Float32Array(N*3);for(let i=0;i<N*3;i++){x[i]=(p[k][i]-p[B0][i])*d.s;y[i]=(n[k][i]-n[B0][i])/127;z[i]=(a[k][i/3|0]/255)**2.4-(a[B0][i/3|0]/255)**2.4}MP.push(new T.BufferAttribute(x,3));MN.push(new T.BufferAttribute(y,3));MC.push(new T.BufferAttribute(z,3));th.push(d.th[k])}
  g.morphAttributes={position:MP,normal:MN,color:MC};g.morphTargetsRelative=true;o[q]={g,th:d.th,B0,la:d.la,lb:d.lb,fine:d.l.at(-6),x0:d.x[0]}}
 BRAC=o})();
/* tela cerata: trama appena leggibile, nastro della cucitura, orlo impunturato, linguetta col bottone, sporco nelle pieghe, gocce */
const uBagnoB={value:.7};
function cerataM(L){const m=new T.MeshStandardMaterial({color:'#d9930d',roughness:.42,envMapIntensity:1,vertexColors:true,side:T.DoubleSide});m.customProgramCacheKey=()=>'cerata1'+(mobile?'m':'');
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,{wT:{value:wearT.texture},bgn:uBagnoB,Lf:{value:L},tPn:PELLE.n});
  s.vertexShader='attribute vec2 mu;varying vec2 vMu;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvMu=mu;');
  s.fragmentShader=`varying vec2 vMu;uniform sampler2D wT,tPn;uniform float bgn,Lf;float cH,cR,cO;
float ch1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
/* gocce sulla cerata: celle con una goccia ciascuna, di grandezza diversa */
float goc(vec2 p,float d,float so){vec2 q=p/d,i=floor(q);float h=0.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 c=i+vec2(x,y);float r=ch1(c+so);if(r>.44)continue;vec2 o=c+.5+(vec2(ch1(c+so+7.3),ch1(c+so+3.1))-.5)*.8;float R=(.10+.30*r*r*2.)*(.75+.5*ch1(c+so+1.7));vec2 e=q-o;e.x*=.82;float l=dot(e,e)/(R*R);if(l<1.)h=max(h,sqrt(1.-l)*R);}return h*d;}\n`+s.fragmentShader
  .replace('#include <color_fragment>',`float ao=clamp(vColor.r,0.,1.);cO=ao;vec2 M=vec2(vMu.x,vMu.y*.40);float pd=length(vViewPosition),fw=max(fwidth(M.x),fwidth(M.y)),vi=smoothstep(2.6,.7,pd);vec4 w1=texture2D(wT,M*vec2(1.7,2.1)),w2=texture2D(wT,M*vec2(7.3,6.1)+.37);
   vec3 pc=diffuseColor.rgb;cR=.40;cH=0.;
   // trama della tela sotto la gomma
   {vec2 t=M*vec2(5200.,5200.);float f=smoothstep(.00055,.00018,fw);cH+=(sin(t.x)*.5+sin(t.y)*.5)*.000028*f;}
   cH+=(w2.r-.5)*.00012+(w1.g-.5)*.0011;pc*=.95+.10*w1.r;
   float fin=Lf-vMu.x,so=vMu.y;
   // nastro saldato sopra la cucitura, lungo la manica
   {float d=abs(so-.36)*.40;float n=smoothstep(.0072,.0060,d);cH+=n*.0006;pc*=1.-.10*smoothstep(.0095,.0072,d)*(1.-n);pc*=1.-.05*n;float p=smoothstep(.0009,.0004,abs(d-.0040))*step(.42,fract(M.x*230.));float f=smoothstep(.0011,.0004,fw);cH-=p*.0003*f;pc=mix(pc,pc*vec3(.62,.58,.5),p*f*.7);}
   // orlo del polsino: doppia impuntura, bordo piu' spesso
   {float n=smoothstep(.0305,.0290,fin);cH+=n*.0009;float f=smoothstep(.0011,.0004,fw);for(int k=0;k<2;k++){float l=.0245-float(k)*.0040,p=smoothstep(.0008,.0003,abs(fin-l))*step(.40,fract(M.y*250.+float(k)*.5));cH-=p*.0004*f;pc=mix(pc,vec3(.62,.50,.24),p*f*.55);}pc*=1.-.16*smoothstep(.0035,.0,abs(fin-.0305));}
   // linguetta di chiusura con il bottone a pressione
   {vec2 q=vec2(fin-.0430,(so-.17)*.40),b=abs(q)-vec2(.0075,.036);float d=max(b.x,b.y);d=length(max(b,0.))+min(d,0.)-.0035;float n=smoothstep(.0006,-.0006,d);cH+=n*.0017;pc*=1.-.30*smoothstep(.0040,.0,abs(d-.0012));pc*=1.-.05*n;float st=smoothstep(.0007,.0003,abs(d+.0028))*step(.4,fract((q.x+q.y)*240.)),f=smoothstep(.0011,.0004,fw);cH-=st*.0003*f;pc=mix(pc,vec3(.62,.50,.24),st*f*.5);
    float r=length(q-vec2(0.,.026));float bo=smoothstep(.0064,.0058,r);cH+=bo*(.0012+.0006*smoothstep(.0058,.0020,r)-.0009*smoothstep(.0030,.0022,r));pc=mix(pc,vec3(.20,.19,.17),bo);cR=mix(cR,.26,bo);}
   // sporco, sale e usura: scuro nelle pieghe, chiaro sulle creste, unto verso il polsino
   float cr=smoothstep(.80,.30,ao);pc=mix(pc,pc*vec3(.50,.40,.30),cr*.75);pc=mix(pc,pc*vec3(.70,.64,.54),smoothstep(.48,.92,w1.b*.55+w2.g*.45)*(.10+.34*smoothstep(.16,.02,fin)));pc=mix(pc,vec3(.62,.52,.34),smoothstep(.60,.80,w2.b)*smoothstep(.45,.75,w1.r)*.07);
   if(fin<.0015){pc=vec3(.16,.135,.08)*(.7+.6*w2.r);cH*=.3;cR=.7;}else if(!gl_FrontFacing){pc*=vec3(.46,.38,.27);cO=max(cO,.6);cH*=.3;cR=.7;}
   // bagnata: velo lucido e gocce
   cR=mix(cR+.08*(w2.r-.5),.25+.12*w1.g,bgn);
   if(pd<1.6){float f=smoothstep(.0011,.00035,fw)*bgn*step(.0015,fin),h=max(goc(M,.0095,3.),goc(M+.013,.0048,11.)*.9)*f;if(h>0.){cH+=h*.70;cR=mix(cR,.07,smoothstep(0.,.0003,h));pc*=mix(1.,.90,smoothstep(0.,.0005,h));}}
   pc*=mix(1.,.88,bgn);diffuseColor.rgb=pc;`)
  .replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(cR,.05,1.);')
  .replace('#include <normal_fragment_maps>',`{vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition),r1=cross(Y,normal),r2=cross(normal,X);float dt=dot(X,r1);vec2 dh=vec2(dFdx(cH),dFdy(cH));vec3 g=sign(dt)*(dh.x*r1+dh.y*r2);normal=normalize(abs(dt)*normal-g);}`)
  .replace('#include <aomap_fragment>',`float ab=cO*cO*(3.-2.*cO);reflectedLight.indirectDiffuse*=mix(.30,1.,ab);reflectedLight.indirectSpecular*=mix(.12,1.,ab);reflectedLight.directDiffuse*=mix(.72,1.,cO);reflectedLight.directSpecular*=mix(.45,1.,ab);
   /* la gomma sottile lascia passare un po' di luce */
   #if NUM_DIR_LIGHTS > 0
   {float nl=dot(normal,directionalLights[0].direction);reflectedLight.directDiffuse+=BRDF_Lambert(diffuseColor.rgb)*directionalLights[0].color*vec3(.20,.12,.02)*smoothstep(-.5,.15,nl)*(1.-smoothstep(.1,.7,nl))*cO;}
   #endif`)};return m}
/* polsino interno di neoprene, aderente al polso */
function polsinoG(){const pr=[[-.075,.0275,.0245],[-.060,.0290,.0252],[-.030,.0308,.0258],[-.012,.0306,.0256],[.0015,.0312,.0262],[.0045,.0318,.0268],[.0062,.0310,.0260],[.0058,.0296,.0246],[.0010,.0288,.0238]],n=40,P=[],U=[],I=[];pr.forEach(([x,a,b],i)=>{for(let j=0;j<=n;j++){const t=j/n*2*Math.PI,r=1+.012*Math.sin(t*3+i)*(i<5?1:.3);P.push(x,-.0016+Math.sin(t)*b*r,Math.cos(t)*a*r);U.push(x,j/n)}});for(let i=0;i<pr.length-1;i++)for(let j=0;j<n;j++){const v=i*(n+1)+j,e=v+n+1;I.push(v,v+1,e,v+1,e+1,e)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('mu',new T.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return g}
function polsinoM(){const m=new T.MeshStandardMaterial({color:'#14191d',roughness:.72,side:T.DoubleSide});m.customProgramCacheKey=()=>'polsino1';m.onBeforeCompile=s=>{s.uniforms.wT={value:wearT.texture};s.vertexShader='attribute vec2 mu;varying vec2 vMu;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvMu=mu;');
  s.fragmentShader='varying vec2 vMu;uniform sampler2D wT;float cH;\n'+s.fragmentShader.replace('#include <color_fragment>',`vec2 M=vec2(vMu.x,vMu.y*.18);float fw=max(fwidth(M.x),fwidth(M.y));vec4 w1=texture2D(wT,M*9.);float co=sin(vMu.y*6.2832*64.),f=smoothstep(.0014,.0005,fw);cH=co*.00030*f+(w1.r-.5)*.0003;diffuseColor.rgb*=(.80+.4*w1.r)*(1.-.28*f*(.5-.5*co));`)
   .replace('#include <normal_fragment_maps>',`{vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition),r1=cross(Y,normal),r2=cross(normal,X);float dt=dot(X,r1);vec2 dh=vec2(dFdx(cH),dFdy(cH));vec3 g=sign(dt)*(dh.x*r1+dh.y*r2);normal=normalize(abs(dt)*normal-g);}`)};return m}
const bcU=V3(),bcD=V3(),bcC=V3(),bcH=V3(),bcN=V3(),bcF=V3(),bcK=V3(),bcW=V3(),bcE=V3(),bcS=V3(),bcA=V3(),bcB=V3(),bcG=V3(),bcQ=new T.Quaternion(),bcR=new T.Quaternion(),bcV=V3(),bcX=V3(),bcY=V3();
/* Un braccio. S spalla vera (dove nasce la manica), O spalla comoda (da dove si piega), W polso, E gomito, tutto nello spazio del personaggio */
class Braccio{
 constructor(P,s){Object.assign(this,{P,s,k:s==='S'?1:-1,la:.30,lb:.272,S:V3(),O:V3(),W:V3(),E:V3(),d:V3(0,0,1),ta:0,te:.6,tv:0,sc:0,M:{},E0:null,hz:V3(0,0,1)});const b=BRAC[s];this.G=b;
  this.oss=Array.from({length:5},()=>{const o=new T.Bone();o.matrixAutoUpdate=false;P.g.add(o);return o});const m=this.m=new T.SkinnedMesh(b.g,cerataM(b.fine));m.bind(new T.Skeleton(this.oss,this.oss.map(()=>new T.Matrix4())),new T.Matrix4());m.frustumCulled=false;m.castShadow=m.receiveShadow=true;m.layers.enable(1);P.g.add(m);
  const c=this.c=new T.Mesh(Braccio.pg??=polsinoG(),Braccio.pm??=polsinoM());c.matrixAutoUpdate=false;c.frustumCulled=false;c.receiveShadow=true;c.layers.enable(1);P.g.add(c)}
 /* gomito per un polso in W: due ossa, se il punto e' lontano la spalla si sporge */
 gomito(W,polo,E){const l=this.la+this.lb;bcA.subVectors(W,this.O);let d=bcA.length();bcA.divideScalar(d);bcS.copy(this.O);const mx=l*.955;if(d>mx){bcS.addScaledVector(bcA,d-mx);d=mx}d=Math.max(d,.13);const co=(this.la*this.la+d*d-this.lb*this.lb)/(2*this.la*d),se=Math.sqrt(Math.max(0,1-co*co));bcB.copy(polo).addScaledVector(bcA,-bcA.dot(polo)).normalize();return E.copy(bcS).addScaledVector(bcA,this.la*co).addScaledVector(bcB,this.la*se)}
 /* mano su un cilindro (punto G, asse ax dal mignolo verso l'indice, raggio r): n verso del palmo. L'oggetto passa di traverso nel palmo, come in una presa vera (ob) */
 mano_(G,ax,n,r,ob,av,o){const c=Math.cos(ob),s=Math.sin(ob);if(this.k>0)bcF.crossVectors(ax,n);else bcF.crossVectors(n,ax);bcF.normalize();o.k.copy(ax).multiplyScalar(c).addScaledVector(bcF,-s);o.f.copy(bcF).multiplyScalar(c).addScaledVector(ax,s);o.W.copy(G).addScaledVector(o.f,-av).addScaledVector(n,-(.0165+r));return o}
 /* quanto e' scomodo: polso piegato (ex estensione naturale), deviato, avambraccio torto */
 fatica(o,polo,ex){this.gomito(o.W,polo,bcE);bcD.subVectors(o.W,bcE).normalize();this.k>0?bcN.crossVectors(o.f,o.k):bcN.crossVectors(o.k,o.f);const fl=Math.atan2(bcD.dot(bcN),bcD.dot(o.f))-ex,dv=Math.asin(clamp(bcD.dot(o.k),-1,1))-.08,t=this.torsione(bcE,bcD,o.k);const x=Math.max(0,Math.abs(t)-1.0);return fl*fl+1.5*dv*dv+.05*t*t+2*x*x}
 /* rotazione dell'avambraccio: zero col pollice in su, cioe' con le nocche verso l'incavo del gomito */
 torsione(E,d,k){bcC.subVectors(bcS,E);bcC.addScaledVector(d,-bcC.dot(d)).normalize();bcV.crossVectors(bcC,k);return Math.atan2(bcV.dot(d),bcC.dot(k))}
 /* cerca e poi insegue la presa piu' comoda attorno all'oggetto. Torna {f k W} */
 presa(id,G,ax,r,{ob=.42,polo,ex=.30,av=.088,vel=5,due=0},dt){const m=this.M[id]??={n:V3(),f:V3(),k:V3(),W:V3(),a:V3(),v:1,ok:0},a0=ax;ax=m.a.copy(a0).multiplyScalar(m.v);const ru=(o,a)=>o.crossVectors(ax,bcG).multiplyScalar(Math.sin(a)).addScaledVector(bcG,Math.cos(a)),co=n=>this.fatica(this.mano_(G,ax,n,r,ob,av,m),polo,ex);
  if(!m.ok){bcG.set(.2,.9,.4);bcG.addScaledVector(ax,-ax.dot(bcG)).normalize();let b=1e9,V=1;for(const v of due?[1,-1]:[1]){ax.copy(a0).multiplyScalar(v);for(let i=0;i<32;i++){const c=co(ru(bcX,i*Math.PI/16));if(c<b){b=c;V=v;bcY.copy(bcX)}}}m.v=V;ax.copy(a0).multiplyScalar(V);m.n.copy(bcY);m.ok=1}
  m.n.addScaledVector(ax,-ax.dot(m.n)).normalize();bcG.copy(m.n);const h=.10,c0=co(ru(bcX,0)),c1=co(ru(bcX,h)),c2=co(ru(bcX,-h)),q=c1+c2-2*c0,e=q>1e-5?clamp((c2-c1)/(2*q)*h,-.5,.5):c1<c2?.3:-.3;ru(m.n,e*Math.min(1,dt*vel)).normalize();return this.mano_(G,ax,m.n,r,ob,av,m)}
 /* passa da un verso della mano a un altro girando per la strada piu' corta */
 volta(f,k,f2,k2,e){if(e<=0)return;basi(bcQ,f,k);if(e<1)bcQ.slerp(basi(bcR,f2,k2),e);else basi(bcQ,f2,k2);f.set(1,0,0).applyQuaternion(bcQ);k.set(0,1,0).applyQuaternion(bcQ)}
 /* mette il braccio: polso in W, dita verso f, nocche k. Il polso non supera i suoi limiti: se serve si sposta il gomito */
 posa(W,f,k,polo,dt){const P=this.P,s=this.s,i=P.i('man'+s),j=P.i('ava'+s),kk=bcK.copy(k),ff=bcF.copy(f).normalize();kk.addScaledVector(ff,-ff.dot(kk)).normalize();{basi(bcQ,ff,kk);if(this.q0){const a=this.q0.angleTo(bcQ),m=dt*20;if(a>m)bcQ.copy(this.q0.slerp(bcQ,m/a));this.q0.copy(bcQ);ff.set(1,0,0).applyQuaternion(bcQ);kk.set(0,1,0).applyQuaternion(bcQ)}else this.q0=bcQ.clone()}this.W.copy(W);this.gomito(W,polo,bcE);bcD.subVectors(W,bcE).normalize();
  const n=this.k>0?bcN.crossVectors(ff,kk):bcN.crossVectors(kk,ff),lim=(v,a,b,m)=>v<a?a-m*(1-Math.exp((v-a)/m)):v>b?b+m*(1-Math.exp((b-v)/m)):v;let fl=Math.atan2(bcD.dot(n),bcD.dot(ff)),dv=Math.asin(clamp(bcD.dot(kk),-1,1));fl=lim(fl,-.04,.36,.10);dv=lim(dv,-.09,.32,.08);
  bcD.copy(ff).multiplyScalar(Math.cos(fl)).addScaledVector(n,Math.sin(fl)).multiplyScalar(Math.cos(dv)).addScaledVector(kk,Math.sin(dv)).normalize();
  // il gomito ha peso: segue morbido
  if(this.E0){const e=1-Math.exp(-dt*16);this.d.lerp(bcD,e).normalize()}else{this.d.copy(bcD);this.E0=1}const d=this.d,E=this.E.copy(W).addScaledVector(d,-this.lb);
  // ossa della mano: l'avambraccio porta la stessa rotazione della mano, il polso si piega soltanto
  basi(qA,ff,kk).multiply(P.R['man'+s].q);bcU.subVectors(P.r[i],P.r[j]);const L=bcU.length();bcU.normalize().applyQuaternion(qA);bcQ.setFromUnitVectors(bcU,d);bcR.copy(bcQ).multiply(qA);P.mp[j].copy(W).addScaledVector(d,-L);P.mondo(j,bcR);P.mp[i].copy(W);P.mondo(i,qA);
  const a=P.i('bra'+s);bcA.copy(P.mp[j]).sub(P.mp[a]).applyQuaternion(qB.copy(P.mq[a]).invert());P.b[j].position.copy(bcA);P.fk(i+1,i+4);const D=P.R['dit'+s];P.fk(D.b0,D.b0+15);
  this.manica(dt,n,kk);return this}
 /* dita mai del tutto ferme: a turno si allentano un filo e tornano */
 vive(t,a){if(a<.004)return;const P=this.P,D=P.R['dit'+this.s];for(let q=0;q<4;q++){const e=a*Math.max(0,Math.sin(t*.83-q*.55+Math.sin(t*.31)*2))**5;if(e>.002)P.lq[D.b0+q*3].multiply(bcQ.setFromAxisAngle(D.D[q].a,e*this.k))}}
 manica(dt,n,k){const{S,E,W,d}=this,O=this.oss,u=bcU.subVectors(E,S),lu=u.length();u.divideScalar(lu);
  // cerniera del gomito, ferma anche a braccio quasi disteso
  bcH.crossVectors(u,d);const se=bcH.length();if(se>1e-4){bcH.divideScalar(se);const p=1-Math.exp(-dt*40*Math.min(1,se*4));if(this.hv){if(bcH.dot(this.hz)<-.2&&se<.2)bcH.negate();this.hz.lerp(bcH,p).normalize()}else{this.hz.copy(bcH);this.hv=1}}
  const H=this.hz,y=bcC,bas=(o,x,l)=>{y.crossVectors(H,x).normalize();bcV.crossVectors(x,y);o.matrix.makeBasis(bcA.copy(x).multiplyScalar(l),y,bcV);const e=o.matrix.elements,x0=this.G.la;e[12]=E.x-e[0]*x0;e[13]=E.y-e[1]*x0;e[14]=E.z-e[2]*x0;o.matrixWorldNeedsUpdate=true};
  /* il braccio si allunga solo in alto, vicino alla spalla: le pieghe del gomito restano della loro misura */
  bas(O[0],u,1);{const m=O[4].matrix.copy(O[0].matrix).elements,x0=this.G.x0;m[12]=S.x-u.x*x0;m[13]=S.y-u.y*x0;m[14]=S.z-u.z*x0;O[4].matrixWorldNeedsUpdate=true}
  // la manica gira meno del polso: un po' per volta verso il polsino
  y.crossVectors(H,d).normalize();bcV.crossVectors(y,k);let t=Math.atan2(bcV.dot(d),y.dot(k));{let q=t-this.ta;q=Math.atan2(Math.sin(q),Math.cos(q));this.ta+=q*Math.min(1,dt*14);if(this.ta>Math.PI)this.ta-=2*Math.PI;if(this.ta<-Math.PI)this.ta+=2*Math.PI}const ta=clamp(this.ta,-1.5,1.5)*.42,sl=this.lb/this.G.lb;
  for(let q=0;q<3;q++){bcB.copy(H).applyQuaternion(bcQ.setFromAxisAngle(d,ta*q/2));y.crossVectors(bcB,d).normalize();bcV.crossVectors(d,y);const o=O[q+1];o.matrix.makeBasis(bcA.copy(d).multiplyScalar(sl),y,bcV);const e=o.matrix.elements,x0=this.G.la;e[12]=E.x-e[0]*x0;e[13]=E.y-e[1]*x0;e[14]=E.z-e[2]*x0;o.matrixWorldNeedsUpdate=true}
  // le pieghe arrivano un attimo dopo il gomito e si assestano
  const an=Math.acos(clamp(u.dot(d),-1,1))*57.3,N=Math.max(1,Math.ceil(dt/.012)),h=dt/N;if(!this.pro){this.te=an;this.pro=1}for(let q=0;q<N;q++){this.tv+=((an-this.te)*420-this.tv*22)*h;this.te+=this.tv*h}
  const F=this.G.th,I=this.m.morphTargetInfluences,te=clamp(this.te,F[0],F.at(-1));let q=0;while(q<F.length-2&&te>F[q+1])q++;const f=(te-F[q])/(F[q+1]-F[q]);let z=0;for(let w=0;w<F.length;w++){if(w===this.G.B0)continue;I[z++]=w===q?1-f:w===q+1?f:0}
  // polsino: solidale al polso
  this.c.matrix.makeBasis(d,bcA.copy(n).addScaledVector(d,-d.dot(n)).normalize(),bcV.crossVectors(d,bcA));const e=this.c.matrix.elements;e[12]=W.x;e[13]=W.y;e[14]=W.z;this.c.matrixWorldNeedsUpdate=true}
}
G.dev={...G.dev,loadBraccia,BRAC:()=>BRAC,Braccio};
