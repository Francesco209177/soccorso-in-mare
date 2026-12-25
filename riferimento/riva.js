/* ───────── A piedi sul porto: il pescatore cammina, corre, si ferma sul bordo e da li' pesca (lenza.js).
   Dove si cammina sta in riva.json (src/riva_griglia.py), i movimenti in passi.json (src/riva_moti.py). Posizioni nel mondo, la mappa e' nel riferimento del porto ───────── */
const RIVA=(()=>{
const TAU=Math.PI*2,s={on:0,x:0,z:0,y:1.68,a:0,ga:0,v:0,t:0,fi:0,ti:0,yaw:0,pit:.10,dist:3.4,dl:3.4,sx:.42,occhi:0,fermo:0,lk:0,col:0,pas:0,wc:0,wr:0,oz:0,P:null,sel:null};
let Gr=null,MT=null,prR=null;const K={cor:0};
const wA=a=>Math.atan2(Math.sin(a),Math.cos(a)),su=(v,m,k,dt)=>v+(m-v)*(1-Math.exp(-dt*k));
/* ── dati */
const carica=()=>prR??=(async()=>{const um=mobile?0:umDati('capitano').catch(e=>console.warn('capitano',e)),J=await Promise.all([MND.file.riva||'riva.json','passi.json'].map(async f=>{const r=await fetch(f);if(!r.ok)throw Error(f+' '+r.status);return r.json()})),[g,m]=J,D=await inflate(g.d),E=new Uint8Array(g.nx*g.nz);for(let j=0;j<g.nz;j++){let v=0;for(let i=0;i<g.nx;i++){const o=j*g.nx+i;v=v+D[o]&255;E[o]=v}}await um;Gr={...g,E,M:await inflate(g.m)};
 const n=m.ossa.length,q=await unpack(m.q,1/16383),b=await unpack(m.b,1/8000),Q=new Float32Array(m.q.n*n*4);for(let r=0;r<m.q.n;r++)for(let i=0;i<n;i++){const a=(r*n+i)*3,x=q[a],y=q[a+1],z=q[a+2],o=(r*n+i)*4;Q[o]=x;Q[o+1]=y;Q[o+2]=z;Q[o+3]=Math.sqrt(Math.max(0,1-x*x-y*y-z*z))}
 await loadGente();MT={n,Q,b,clip:m.clip,ix:m.ossa.map(o=>GENTE.B[o]??-1)}})().catch(e=>{prR=null;throw e});
/* ── mappa: 0 muro, 255 acqua, se no quota del suolo */
const cella=(x,z)=>{const[X,Z]=toH(x,z),i=Math.floor((X-Gr.x0)/Gr.p),j=Math.floor((Z-Gr.z0)/Gr.p);if(i<0||j<0||i>=Gr.nx||j>=Gr.nz)return Z>-30?255:0;return Gr.E[j*Gr.nx+i]},acqua=(x,z)=>cella(x,z)===255;
const quota=(x,z)=>{const c=cella(x,z);return c&&c<255?(c-1)*Gr.q:-1},muro=(x,z)=>{const[X,Z]=toH(x,z),i=Math.floor((X-Gr.x0)/Gr.p/2),j=Math.floor((Z-Gr.z0)/Gr.p/2);if(i<0||j<0||i>=Gr.mx||j>=Gr.mz)return 0;return Gr.M[j*Math.ceil(Gr.mx/8)+(i>>3)]>>(7-(i&7))&1};
const passa=(x,z)=>{const h=quota(x,z);return h>=0&&Math.abs(h-s.y0)<.48};
/* il punto libero piu' vicino: serve a posare il personaggio */
function vicino_(x,z){let b=null,m=1e9;for(let r=0;r<8&&!b;r+=.25)for(let i=0;i<24;i++){const a=i/24*TAU,X=x+Math.cos(a)*r,Z=z+Math.sin(a)*r,h=quota(X,Z);if(h>=0&&r<m){m=r;b=[X,Z,h]}}return b}
/* ── pose: ogni ciclo e' una miscela di fotogrammi, i pesi li da' la velocita' */
const PO=new Float32Array(23*4+3);let pw=0;
const posa0=()=>{PO.fill(0);pw=0};
function posa(c,f,w){if(w<=.001)return;const C=MT.clip[c],n=C[1],q=((f%1)+1)%1*n,a=Math.floor(q),k=q-a;for(const[r,g]of[[C[0]+a%n,(1-k)*w],[C[0]+(a+1)%n,k*w]]){if(g<=0)continue;const o=r*MT.n*4;for(let i=0;i<MT.n;i++){const j=i*4,e=o+j;let d=PO[j]*MT.Q[e]+PO[j+1]*MT.Q[e+1]+PO[j+2]*MT.Q[e+2]+PO[j+3]*MT.Q[e+3];d=d<0?-g:g;for(let l=0;l<4;l++)PO[j+l]+=MT.Q[e+l]*d}for(let l=0;l<3;l++)PO[92+l]+=MT.b[r*3+l]*g}pw+=w}
/* posa a tempo, senza ripetizione */
function posaU(c,t,w){const C=MT.clip[c];posa(c,clamp(t*C[2],0,C[1]-1.001)/C[1],w)}
function applica(P){P.zero();for(let i=0;i<MT.n;i++){const b=MT.ix[i];if(b<0)continue;const j=i*4;P.lq[b].set(PO[j],PO[j+1],PO[j+2],PO[j+3]).normalize()}P.rad.x+=PO[92]/pw;P.rad.y+=PO[93]/pw;P.rad.z+=PO[94]/pw;
 /* le riprese hanno le ginocchia larghe e piegate: gambe verso la posizione dritta, e il bacino sale finche' i piedi toccano terra */
 for(const q of GA_)P.lq[P.i(q)].slerp(QI,.58);P.fk(0);P.rad.y+=(P.cav_??=cav(P))-Math.min(P.mp[P.i('pieS')].y,P.mp[P.i('pieD')].y)}
const GA_=['cosS','cosD','gamS','gamD','pieS','pieD'],QI=new T.Quaternion(),cav=P=>{const l=P.lq.map(q=>q.clone()),v=P.rad.clone();P.zero();P.fk(0);const y=P.mp[P.i('pieS')].y;P.lq.forEach((q,i)=>q.copy(l[i]));P.rad.copy(v);P.fk(0);return y}
const qa=new T.Quaternion(),ea=new T.Euler();const giro=(P,b,x,y,z)=>P.lq[P.i(b)].multiply(qa.setFromEuler(ea.set(x,y,z,'YXZ')));
/* ── figura e ombre a terra */
const scura={transparent:true,blending:T.CustomBlending,blendSrc:T.ZeroFactor,blendDst:T.OneMinusSrcAlphaFactor,blendSrcAlpha:T.ZeroFactor,blendDstAlpha:T.OneFactor};
const uO={sl:{value:V3(0,1,0)},y0:{value:0},k:{value:0},pe:{value:V3()}};
/* due corpi per lo stesso capitano: quello realistico (umano.js) quando lo si vede da fuori, le braccia rodate della prima persona quando si guarda dai suoi occhi */
function figura(){const vero=!mobile&&umOk('capitano');if(!s.P)s.P=veste(vero?s.PU=umFai('capitano'):s.PO=new Persona({...PIC.UOMO,via:['giubbotto','strisce','cinghie'],vicino:1}));if(!vero)return s.P;const fp=typeof LEN!=='undefined'&&LEN.suOcchi()&&LEN.st.fpE>.5&&s.on;let v=fp?s.PO:s.PU;if(!v)v=veste(fp?s.PO=new Persona({...PIC.UOMO,via:['giubbotto','strisce','cinghie'],vicino:1}):s.PU=umFai('capitano'));
 if(v!==s.P){const a=s.P;v.g.position.copy(a.g.position);v.g.rotation.copy(a.g.rotation);v.g.visible=a.g.visible;a.g.visible=false;s.P=v}return v}
function veste(P){P.g.name='riva';/* i materiali si preparano prima di mostrarlo: niente scatto quando compare */P.pronto=0;(R.compileAsync?R.compileAsync(P.g,camera,scene):Promise.resolve()).catch(()=>{}).then(()=>{P.pronto=1});setTimeout(()=>{P.pronto=1},4000);P.passo_=.2;P.g.visible=false;scene.add(P.g);P.tinte?.(PIC.UOMO.col,PIC.UOMO.cerata);
 const m=new T.ShaderMaterial({...scura,depthFunc:T.LessDepth,depthWrite:true,side:T.DoubleSide,uniforms:uO,vertexShader:`#include <common>
#include <skinning_pars_vertex>
uniform vec3 sl;uniform float y0;varying float vH;varying vec3 vW;void main(){
#include <skinbase_vertex>
vec3 transformed=position;
#include <skinning_vertex>
vec4 w=modelMatrix*vec4(transformed,1.);float h=max(0.,w.y-y0);w.xyz-=sl/max(sl.y,.10)*h;w.y=y0+.016;vH=h;vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,fragmentShader:`uniform float k;uniform vec3 pe;varying float vH;varying vec3 vW;void main(){float r=length(vW.xz-pe.xz);gl_FragColor=vec4(0.,0.,0.,k*(1.-smoothstep(1.4,6.5,r)));}`});
 P.omb=(P.umano?P.parti.filter(q=>q.userData.om):[P.m]).map(q=>{const o=new T.SkinnedMesh(q.geometry,m);o.bind(P.m.skeleton,P.m.bindMatrix);o.frustumCulled=false;o.renderOrder=2;P.g.add(o);return o});
 const c=P.mac=[0,1,2].map(i=>{const q=new T.Mesh(new T.PlaneGeometry(2,2).rotateX(-Math.PI/2),new T.ShaderMaterial({...scura,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,uniforms:{k:{value:i?.62:.40}},vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform float k;varying vec2 u;void main(){float a=max(0.,1.-dot(u,u));gl_FragColor=vec4(0.,0.,0.,a*a*k);}'}));q.renderOrder=1;P.g.add(q);return q});c[0].scale.set(.42,1,.36);c[1].scale.set(.10,1,.19);c[2].scale.set(.10,1,.19);return P}
const tp=V3(),tq_=V3(),LI=[],RI=V3();
function ombra_(P){const y=P.g.position.y;uO.y0.value=y;uO.pe.value.copy(P.g.position);uO.sl.value.copy(sunDir);const k=sunDir.y>.03&&S.storm<.6?.52*clamp((1-S.storm*1.4),0,1)*(S.tod==='night'?.35:1):0;uO.k.value=k;for(const o of P.omb)o.visible=k>.02&&s.om!==0;for(const[i,q]of[[1,'S'],[2,'D']]){const p=P.mp[P.i('pie'+q)],m=P.mac[i],h=clamp((p.y-.075)/.22,0,1);m.position.set(p.x,.012,p.z+.045);m.material.uniforms.k.value=.62*(1-h)}const b=P.mp[0];P.mac[0].position.set(b.x,.010,b.z)}
/* il cordolo della banchina visto da dietro: le lastre non avevano il gradino verso terra */
function cordolo(){if(cordolo.ok||!PORT?.ready)return;cordolo.ok=1;const p=[],n=[],q=(a,b,c,d,N)=>{for(const v of[a,b,c,a,c,d]){p.push(...v);n.push(...N)}};for(let i=0;i<73;i++){const x=-77.8+i*2.16;q([x+1.06,1.55,-46.59],[x-1.06,1.55,-46.59],[x-1.06,1.68,-46.59],[x+1.06,1.68,-46.59],[0,0,-1])}q([-79,1.592,-45.99],[79,1.592,-45.99],[79,1.592,-46.6],[-79,1.592,-46.6],[0,1,0]);
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));const m=new T.Mesh(g,new T.MeshStandardMaterial({color:'#4d473d',roughness:1}));m.matrixAutoUpdate=false;m.updateMatrix();land.add(m)}
/* ── passo: velocita' che cresce piano, il corpo gira verso dove vuoi andare, contro i muri si scivola */
function muovi(dt){const av_=(keys.u?1:0)-(keys.d?1:0),la=(keys.r?1:0)-(keys.l?1:0),vuole=s.fermo?0:av_||la?1:0,dir=vuole?s.yaw-Math.atan2(la,av_):s.a,df=wA(dir-s.a),vm=vuole?(K.cor?3.7:1.42)*Math.max(.12,Math.cos(clamp(df,-1.5,1.5))):0;
 s.v+=clamp(vm-s.v,-6.5*dt,(s.v<1.4?3.2:2.6)*dt);if(s.v<.004)s.v=0;const gv=vuole?clamp(df*7,-1,1)*Math.min(Math.abs(df)*9,lerp(7.5,4.2,clamp(s.v/3.7,0,1))):0;s.ga=su(s.ga,gv,14,dt);s.a=wA(s.a+s.ga*dt);
 if(vuole&&!s.lk)s.yaw+=wA(s.a-s.yaw)*(1-Math.exp(-dt*(la&&!av_?.55:.9)*(time-(s.tm||-9)>1.2?1:0)));
 let q=s.v*dt,mosso=0;if(q>0)for(const d of[0,.45,-.45,.9,-.9,1.3,-1.3]){const c=Math.cos(d),X=s.x+Math.sin(s.a+d)*q*c,Z=s.z+Math.cos(s.a+d)*q*c;if(passa(X,Z)){s.x=X;s.z=Z;mosso=c;break}}
 if(q>0&&!mosso)s.v*=Math.exp(-dt*9);else if(mosso<1)s.v=Math.min(s.v,Math.max(.35,su(s.v,s.v*mosso,8,dt)));
 // la gente si scansa a spallate: qui ci si scansa noi
 if(VITA.pronta){const[X,Z]=toH(s.x,s.z);for(const f of VITA.F){if(f.via||f.su)continue;const dx=X-f.x,dz=Z-f.z,d=dx*dx+dz*dz;if(d<.27&&d>1e-6){const l=Math.sqrt(d),k=(.52-l)*Math.min(1,dt*10),w=HB(X+dx/l*k,Z+dz/l*k);if(passa(w.x,w.z)){s.x=w.x;s.z=w.z}}}}
 const h=quota(s.x,s.z);if(h>=0)s.y0=h;s.y=su(s.y,s.y0,13,dt)}
function passo(dt){const P=figura(),v=s.v;s.ti+=dt;
 /* da fermo respira; appena si muove (o gira sul posto) entra l'andatura calcolata (andatura.js), che pianta i piedi alla velocita' vera */
 const gi_=Math.min(.55,Math.abs(s.ga)*.16),vg=Math.max(v,gi_),w0=sstep(.03,.50,vg);s.wg=su(s.wg||0,w0,w0>(s.wg||0)?11:6.5,dt);const wi=1-s.wg,wr=sstep(1.6,2.6,v)*s.wg,wc=Math.max(0,1-wi-wr);s.ac=su(s.ac||0,clamp((v-(s.v0||0))/Math.max(dt,.004),-7,4),9,dt);s.v0=v;
 if(s.wg<.02&&w0<.02)s.fi=Math.round(s.fi*2)/2-.02;s.fi+=vg*dt/ANDA.falcata(vg);
 posa0();posa('fermo',s.ti/2.54,.7);posa('fermo2',s.ti/3.08*.93+.2,.3);applica(P);
 if(s.wg>.004){if(s.wg<.996){P.lq.forEach((q,i)=>(LI[i]??=new T.Quaternion()).copy(q));RI.copy(P.rad)}P.zero();ANDA.posa(P,s.fi,vg,{acc:s.ac});if(s.wg<.996){const k=s.wg*s.wg*(3-2*s.wg);P.lq.forEach((q,i)=>q.slerpQuaternions(LI[i],qa.copy(q),k));P.rad.lerpVectors(RI,tp.copy(P.rad),k)}}
 // il busto accompagna: respiro, piega in curva, testa verso dove si guarda
 const re=Math.sin(s.ti*1.55)*.010*(1+2*(s.fia||0));s.fia=su(s.fia||0,wr,wr?.12:.05,dt);s.pie_=su(s.pie_||0,clamp(-s.ga*v*.035,-.20,.20),7,dt);giro(P,'bacino',0,0,s.pie_*.6);giro(P,'torace',-re,0,s.pie_*.4);
 const dt_=clamp(wA(s.yaw-s.a),-1.15,1.15);s.te=su(s.te||0,Math.abs(wA(s.yaw-s.a))>2?0:dt_,4.5,dt);giro(P,'collo',0,s.te*.40,-s.pie_*.4);giro(P,'testa',clamp(s.pit-.10,-.35,.45)*.5,s.te*.45,-s.pie_*.4);
 P.fk(0);for(const q of['S','D'])P.dita(q,.30+.25*wr,.42+.35*wr,.25);RIVA.porta?.(P,dt,{wi,wc,wr});P.fine();P.faccia?.(dt);P.g.position.set(s.x,s.y,s.z);P.g.rotation.y=s.a;ombra_(P);
 // suono dei passi all'appoggio
 const f=Math.floor(s.fi*2-.06);if(f!==s.pas){s.pas=f;if(v>.35)try{SU.passo(1,.20+.20*wr)}catch(e){}}}
/* ── vista alle spalle: se dietro c'e' un muro si avvicina, poi torna piano */
const cE=V3(),cT=V3(),cD=V3();
function vista(dt){const k=1-Math.exp(-dt*12);if(!s.cp)s.cp=V3(s.x,s.y,s.z);s.cp.x+=(s.x-s.cp.x)*k;s.cp.z+=(s.z-s.cp.z)*k;s.cp.y+=(s.y-s.cp.y)*(1-Math.exp(-dt*7));const p=s.pit,y=s.yaw,co=Math.cos(p);cD.set(Math.sin(y)*co,-Math.sin(p),Math.cos(y)*co);cT.set(s.cp.x-Math.cos(y)*s.sx,s.cp.y+1.52,s.cp.z+Math.sin(y)*s.sx);
 let d=s.dist*(1+.10*sstep(1.6,3.6,s.v)),m=d;for(let t=.45;t<=d+.3;t+=.16){const X=cT.x-cD.x*t,Z=cT.z-cD.z*t,Y=cT.y-cD.y*t,h=quota(X,Z);if(muro(X,Z)&&Y<s.cp.y+3.2||h>=0&&Y<h+.25||Y<.55){m=Math.max(.55,t-.38);break}}
 s.dl=m<s.dl?su(s.dl,m,16,dt):su(s.dl,m,2.4,dt);cE.copy(cT).addScaledVector(cD,-s.dl);camP.copy(cE);camT.copy(cT).addScaledVector(cD,6);camera.up.set(0,1,0);fovT=lerp(56,61,sstep(1.8,3.6,s.v));vista.scossa=0;const fl=Math.max(waterAt(21),waterAt(22))+.6;if(camP.y<fl&&acqua(camP.x,camP.z))camP.y=fl}
/* ── luce del lampione piu' vicino sulla figura, coi due fari della barca che a terra non servono */
let LAM=null;function luce(){if(!LAM)LAM=PORT.lamps.filter(l=>l[2]>-72&&l[2]<70&&Math.abs(l[0])<100);const[X,Z]=toH(s.x,s.z);let a=null,b=null,da=1e9,db=1e9;for(const l of LAM){const d=(l[0]-X)**2+(l[2]-Z)**2;if(d<da){b=a;db=da;a=l;da=d}else if(d<db){b=l;db=d}}
 [[a,da],[b,db]].forEach(([l,d],i)=>{const L=spots[i];if(!l)return;const w=HB(l[0],l[2],l[1]);boat.worldToLocal(w);L.position.copy(w);tp.set(s.x,s.y+.9,s.z);boat.worldToLocal(tp);L.target.position.copy(tp);L.angle=.5;L.distance=30;L.userData.i=lerp(26,0,sstep(60,330,d))*lerp(1,.8,nkS)});spots[2].userData.i=0}
/* ── mouse: trascini o, col tasto Ctrl, lo blocchi e guardi intorno */
function guarda(dx,dy){s.yaw=wA(s.yaw-dx*.0032);s.pit=clamp(s.pit+dy*.0026,-.42,.95);s.tm=time}
let gi=null;const agg=()=>document.pointerLockElement===canvas;
function blocca(v,zitto){v=v&&!mobile?1:0;if(v===s.lk)return;s.lk=v;if(v)try{canvas.requestPointerLock?.()?.catch?.(()=>{})}catch(e){}else if(agg())try{document.exitPointerLock()}catch(e){}RIVA.bloccato?.(v,zitto)}
document.addEventListener('pointerlockchange',()=>{if(!agg()&&s.lk&&s.on)blocca(0)});
{const p0=G.punta;G.punta=(t,e)=>{if(!s.on)return p0?.(t,e);if(RIVA.punta?.(t,e))return true;if(s.lk){if(t==='muovi')guarda(clamp(e.movementX||0,-120,120),clamp(e.movementY||0,-120,120));else if(t==='giu'&&!agg())try{canvas.requestPointerLock?.()?.catch?.(()=>{})}catch(x){}return true}if(t==='giu'){gi=[e.clientX,e.clientY,e.pointerId];try{canvas.setPointerCapture(e.pointerId)}catch(x){}}else if(t==='su')gi=null;else if(gi&&e.pointerId===gi[2]){if(e.pointerType==='mouse'&&!e.buttons){gi=null;return true}guarda((e.clientX-gi[0])*1.35,(e.clientY-gi[1])*1.35);gi[0]=e.clientX;gi[1]=e.clientY}return true}}
addEventListener('keydown',e=>{if(e.key==='Shift')K.cor=1});addEventListener('keyup',e=>{if(e.key==='Shift')K.cor=0});addEventListener('blur',()=>{K.cor=0});
/* ── inizio, fine */
function posto(X,Z,a){const w=HB(X,Z),q=vicino_(w.x,w.z)||[w.x,w.z,1.68];Object.assign(s,{x:q[0],z:q[1],y:q[2],y0:q[2],a:wA(a+PRUA),v:0,ga:0,fi:0,te:0,cp:null,dl:s.dist});s.yaw=s.a;s.pit=.10}
const passoR=dt=>{S.thr=S.rud=0;portStep(dt);ormeggio(dt,MOOR);casseStep(dt);if(!G.pause){RIVA.prima?.(dt);muovi(dt);passo(dt);RIVA.dopo?.(dt)}G.fuoco.set(s.x,s.y,s.z)};
function accendi(X=4,Z=-49,a=0){cordolo();PIC.fuori=1;figura().g.visible=true;s.on=1;G.fuoco=V3();posto(X,Z,a);G.step=passoR;G.cam=vista;G.en=0;document.body.classList.add('ariva');for(const k in keys)keys[k]=0;K.cor=0;s.tm=-9}
function spegni(){if(!s.on)return;s.on=0;PIC.fuori=0;if(s.P)s.P.g.visible=false;blocca(0,1);G.fuoco=null;G.en=1;document.body.classList.remove('ariva');for(let i=0;i<3;i++)spots[i].userData.i=0;PIC.vesti(PICC.on)}
G.ogni.push(()=>{if(s.on)luce()});G.su('entra',spegni);G.su('libero',spegni);
return{s,K,carica,accendi,spegni,posto,figura,cella,quota,acqua,muro,vicino:vicino_,posa0,posa,posaU,applica,giro,blocca,guarda,vista,get MT(){return MT},get Gr(){return Gr}}})();
G.dev={...G.dev,RIVA,aRiva};
