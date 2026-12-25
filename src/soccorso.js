/* ───────── Piazzola, persone in acqua, verricello col soccorritore, recupero dal fianco della motovedetta ───────── */

/* ── PIAZ: la piazzola su pali fuori dal molo di levante (piazzola.json). Misure del porto: X Z ── */
const PIAZ=(()=>{const s={pronta:0,g:new T.Group(),y:5.6,X:97,Z:36.2,r:10.2},w=HB(s.X,s.Z),cab=new T.Color();let prP=null;s.w=w;s.g.visible=false;scene.add(s.g);
const nx=.763,nz=.646,ux=V3().copy(HB(nx,nz)),q=new T.Quaternion();{const X=ux.clone().setY(0).normalize(),Y=V3(0,1,0),Z=V3().crossVectors(X,Y);q.setFromRotationMatrix(new T.Matrix4().makeBasis(X,Y,Z))}s.q=q;s.a=Math.atan2(-ux.x,-ux.z)+Math.PI/2;
s.carica=()=>prP??=(async()=>{const D=await MEZ.carica('piazzola'),g=s.g;g.position.set(w.x,s.y,w.z);g.quaternion.copy(q);s.mat=MEZ.mat(D,{antis:['#30363a',.93,0,'gomma']},.10,{cab});s.pz=[MEZ.pz(D,'piz',s.mat,g)];const d=MEZ.pz(D,'dec',MEZ.decM(MEZ.foglio({grande:'CORVO 1',c1:'#f0e6c4'})),g,{ombra:0});d.layers.disable(1);s.man=MEZ.gr(D.J.man,g);s.pz.push(MEZ.pz(D,'man',s.mat,s.man));
 // luci di bordo e proiettori: un solo oggetto a punti
 const P=[],C=[];for(let i=0;i<8;i++){const a=i*Math.PI/4+Math.PI/8,b=a+Math.PI/4,R_=10.6*.96/Math.cos(Math.PI/8)*.985;for(const k of[0,.5]){P.push(lerp(Math.cos(a),Math.cos(b),k)*R_,.16,lerp(Math.sin(a),Math.sin(b),k)*R_);C.push(.25,1.6,.55)}}for(let i=0;i<12;i++){const a=i*Math.PI/6;P.push(Math.cos(a)*5.6,.05,Math.sin(a)*5.6);C.push(1.5,1.2,.25)}for(const[x,z]of[[8.05,-8.05],[8.05,8.05],[-8.05,8.05]]){P.push(x,1.18,z);C.push(2.6,2.7,2.9)}
 const G_=new T.BufferGeometry();G_.setAttribute('position',new T.Float32BufferAttribute(P,3));G_.setAttribute('color',new T.Float32BufferAttribute(C,3));s.lu=new T.Points(G_,new T.PointsMaterial({map:glow,size:1.5,vertexColors:true,transparent:true,blending:T.AdditiveBlending,depthWrite:false,fog:false,sizeAttenuation:true}));s.lu.frustumCulled=false;g.add(s.lu);s.pronta=1})().catch(e=>{prP=null;console.warn('piazzola',e)});
s.dist=(x,z)=>Math.hypot(x-w.x,z-w.z);s.sopra=(x,z)=>s.pronta&&s.g.visible&&Math.hypot(x-w.x,z-w.z)<s.r;
G.ogni.push(dt=>{if(!s.pronta||!s.g.visible)return;const d=camera.position.distanceTo(s.g.position),l=d>90?1:0;if(l!==s.lod){s.lod=l;MEZ.lod(s.pz,l)}const n=townS*Math.min(1,nkS*6);s.lu.material.opacity=n;s.lu.material.size=1.1+d*.012;cab.setRGB(1,.96,.86).multiplyScalar(.42*n*clamp(1.6/pal.exp,.05,1));
 // manica a vento
 const v=uWind.value,k=clamp(Math.hypot(v.x,v.z)/16,.05,1),a=Math.atan2(v.x,v.z)+.10*Math.sin(time*2.1)+.05*Math.sin(time*5.3);s.man.quaternion.copy(q).invert().multiply(pzQ.setFromEuler(pzE.set((1-k)*1.25+.05*Math.sin(time*6.1),a,0,'YXZ')))});
const pzQ=new T.Quaternion(),pzE=new T.Euler();return s})();

/* velocita' orizzontale dell'acqua in superficie dove l'onda e' alta h: va e vieni dell'onda, piu' la corrente */
const acquaV=(h,o,dr=.018)=>{const om=Math.sqrt(9.81*6.2832/waves.lp.value),r=clamp(h*om,-3.6,3.6),w=uWind.value,c=U?.cor;o.x=windD.x*r+w.x*dr+(c?c.x:0);o.z=windD.y*r+w.z*dr+(c?c.z:0);return o};

/* ── DIS: le persone da salvare ─────────
   d.n figura (Naufrago), d.c corpo che galleggia (CORPI), d.T temperatura, d.st 'acqua' 'preso' 'bordo' 'perso', d.mente 1 lucido .. 0 non risponde ── */
const DIS=(()=>{const s={l:[],raz:null},a1=V3(),a2=V3(),a3=V3(),q1=new T.Quaternion(),LU=[];
const NOMI={uomo:'uomo',donna:'donna',ragazzo:'ragazzo'};
/* quanto scende la temperatura, in gradi al minuto di gioco: tempo compresso, proporzioni vere */
const freddo=d=>(.40+.42*cur+.10*SKU.rain.value)*(d.k==='ragazzo'?1.22:d.k==='donna'?1.02:1)*(d.st==='preso'?.55:1)*(d.vest||1);
const stato=d=>d.T>33?'lucido':d.T>30.2?'confuso':'non risponde';
function zero(){for(const d of s.l){d.n.P.g.visible=false;d.n.cop.visible=false;d.c?.via();if(d.luce)d.luce.visible=false}s.l.length=0;s.raz=null;if(ZAT){for(const o of[ZAT.rz,ZAT.rn,ZAT.par])o.visible=false}SKU.raz.value.w=0;LGT.tor.value.w=0}
/* chi: 'uomo' 'donna' 'ragazzo'; o: T temperatura di partenza, vest quanto lo protegge il vestito, nome */
function nuovo(k,x,z,o={}){const n=ZAT.p.find(p=>p.k===k);if(!n)return null;const gg=new T.Group(),c=CORPI.nuovo({g:gg,L:.6,B:.5,dr:.55,bordo:.35,punti:[[0,0,1]],segue:0,deriva:0,c1:3.2});if(!c)return null;c.metti(x,z,rnd(6.28));scene.add(n.P.g);n.P.g.visible=true;n.P.g.scale.setScalar(1);n.T.fill(0);n.st='h';n.om=7;n.omM=9;n.cop.visible=false;n.taz.visible=false;n.u.bagno.value=1;n.boc=0;n.soc=0;
 const i=s.l.length,d={k,n,c,T:o.T??35,vest:o.vest||1,st:'acqua',mente:1,nome:o.nome||NOMI[k],w:rnd(6.28),v:V3(),t:rnd(9),visto:0,luce:LU[i]??=(()=>{const q=MEZ.bagliore(0xf4f8ff,1,scene);return q})(),lp:rnd(1),ch:0,fi:rnd(9,3),rip:0};d.luce.visible=true;s.l.push(d);posaAcqua(d,0);n.subito();return d}
/* in acqua: il giubbotto tiene il petto a galla. m quanto e' lucido, v quanto sono vicini i soccorsi, o onda addosso */
function posaAcqua(d,dt){const n=d.n,t=time+d.t,m=d.mente,H=n.g.gi.bacino.y,h=H/.94,Q=nauP_.base(n,0,0,0,0),v=d.vic||0,o=d.ond||0,s1=Math.sin(t*2.1),s2=Math.sin(t*2.1+2.2),ba=.05*Math.sin(t*1.3);
 if(m>.12){const w=t*lerp(2.6,6.4,v*m),br=m*(.35+.65*v)*(1-.6*o)*(d.vento>.35?.2:1),sw=Math.sin(w),gi=d.vento>.3?1:0;   // si sbraccia; sotto le pale si copre il viso
  Q.bacino(.02*s1,(-.60+.03*Math.sin(t*1.9)-.05*(1-m))*h,-.06,.10+.16*o-.18*(1-m),.10*Math.sin(t*.7),.06*sw*br).schiena(.02-.05*(1-m),0,.05*sw*br,.04,0,.05*sw*br);n.T[13]=-.10-.30*(1-m)-.12*o;
  Q.piede('S',.15+.05*s1,(-1.34+.09*s1)*h,(-.02+.20*s1)*h,.3,.1,1,.2,.7).piede('D',-.15-.05*s2,(-1.34+.09*s2)*h,(-.02+.20*s2)*h,-.3,.1,1,-.2,.7);
  if(gi){Q.mano('S',.10,.20*h,.30,-.6,.7,-.2,0,.1,-1,.9,-.3,.2,.5,.5,.3).mano('D',-.52,-.10*h,.14+.10*s1,-.4,-.1,1,0,-1,0,-.8,.3,-.4,.2,.2,.1)}
  else{Q.mano('S',lerp(.50+.08*s1,.34+.24*sw,br),lerp(-.10+.05*s2,.72,br)*h,lerp(.24+.10*s1,.05,br),lerp(.4,.3*sw,br),lerp(-.1,1,br),lerp(1,.1,br),0,lerp(-1,0,br),lerp(0,1,br),.8,lerp(.3,-.4,br),-.4,.2,.18,.1);
   const b2=br*sstep(.45,.8,v)*m;Q.mano('D',lerp(-.50-.08*s2,-.32-.20*Math.sin(w+.5),b2),lerp(-.10+.05*s1,.70,b2)*h,lerp(.24+.10*s2,.05,b2),lerp(-.4,.3*sw,b2),lerp(-.1,1,b2),lerp(1,.1,b2),0,lerp(-1,0,b2),lerp(0,1,b2),-.8,lerp(.3,-.4,b2),-.4,.2,.18,.1)}
  n.soc=m<.5?.45:0;n.boc=m>.4?(d.ch>0?.75*Math.abs(Math.sin(t*7)):.12*o):.15}
 else{Q.bacino(0,(-.44+ba*.5)*h,-.10,-.62+.05*s1,0,.05*Math.sin(t*.8)).schiena(-.10,0,.03*s1,-.10,0,0);n.T[13]=-.45;Q.piede('S',.17,(-1.16+.03*s1)*h,.30*h,.3,.6,1,.3,1.0).piede('D',-.16,(-1.19-.03*s1)*h,.24*h,-.3,.6,1,-.3,1.0);Q.mano('S',.62,(-.06+ba)*h,-.02,.9,-.05,.2,0,1,0,.2,-.8,-.5,.35,.4,.2).mano('D',-.60,(-.08-ba)*h,.06,-.9,-.05,.3,0,1,0,-.2,-.8,-.5,.35,.4,.2);n.soc=1;n.boc=.2}}
/* il razzo rosso a paracadute */
function razzo_(p){if(!ZAT||s.raz)return;s.raz={p:p.clone().setY(p.y+1.2),v:V3(rnd(4,-4)+windD.x*3,rnd(60,54),rnd(4,-4)+windD.y*3),t:0,f:0,rf:0};if(AC){const d=camera.position.distanceTo(p),w=AC.currentTime+Math.min(d/340,1.6),g=clamp(70/(d+20),.10,.8);burst(A.wh,w,'bandpass',2600,500,1.5,.35*g);burst(A.wh,w+1.9,'lowpass',900,200,.5,.5*g)}G.di('razzo',p)}
function razzoStep(dt){const r=s.raz,z=ZAT,Rz=SKU.raz.value;if(!z)return;if(!r){if(z.rz.visible){Rz.w=0;z.rz.visible=z.rn.visible=z.par.visible=false}return}const cam_=camera.position;r.t+=dt;let k=0;if(!r.f){r.v.y-=15*dt;r.p.addScaledVector(r.v,dt);k=.35;r.rf+=dt*40;while(r.rf>1){r.rf--;const u=Math.random()*dt;fuma(r.p.x-r.v.x*u,r.p.y-r.v.y*u,r.p.z-r.v.z*u,rnd(.4,-.4),rnd(3,0),rnd(.4,-.4),rnd(5,3),.35,.75,.42,.72,.66,.62,0)}if(r.t>2.6){r.f=1;r.t=0;r.v.multiplyScalar(.25)}}
 else{r.v.x+=(windD.x*2.4*(.4+cur)-r.v.x)*dt;r.v.z+=(windD.y*2.4*(.4+cur)-r.v.z)*dt;r.v.y+=(-3-r.v.y)*dt*1.4;r.p.addScaledVector(r.v,dt);k=sstep(0,.35,r.t)*(1-sstep(27,31,r.t))*(1+.8*Math.exp(-r.t*2))*(.9+.07*Math.sin(time*23)+.06*Math.sin(time*37));r.rf+=dt*2;while(r.rf>1){r.rf--;fuma(r.p.x,r.p.y+1,r.p.z,0,1.5,0,rnd(6,4),.6,1.3,.20,.72,.55,.50,0)}if(r.t>31||r.p.y<2)s.raz=null}
 const d=cam_.distanceTo(r.p),fg=Math.exp(-d*uFog.value*.4);a1.copy(r.p).sub(cam_).normalize();Rz.set(a1.x,a1.y,a1.z,r.f?k*(S.tod==='day'?.10:S.tod==='dusk'?nkS*.16:nkS*.55)*fg:0);const sw=r.f?1:0;z.rz.visible=z.rn.visible=true;z.rz.position.copy(r.p);z.rz.position.x+=sw*Math.sin(time*1.3)*.9;z.rn.position.copy(z.rz.position);z.rz.material.opacity=Math.min(1,k*(.25+nkS)*1.1)*fg;z.rz.scale.setScalar((r.f?12:3)+d*(r.f?.12:.03));z.rn.material.opacity=Math.min(1,k*1.3)*fg;z.rn.scale.setScalar(1.6+d*.014);z.par.visible=!!r.f;z.par.position.copy(r.p);z.par.position.y+=3.1;z.par.rotation.z=.16*Math.sin(time*1.3)}
/* fischietto: tre trilli, si sente da dove sta */
function fischia(d){if(!AC)return;const p=d.c.p,D=SNB.ascolta(p.x,p.y,p.z);if(D>260)return;const v=.05*SNB.lonta(26)*(MZ.t==='eli'?.5:1);if(v<.0015)return;for(let i=0;i<3;i++)for(let j=0;j<5;j++)nota(2850+(j%2)*240,.075,v,i*.52+j*.066,'triangle',0,A.eff)}
/* un fotogramma */
function passo(dt){razzoStep(dt);if(dt<=0||!s.l.length)return;const m=MZ.pos(),L=LGT.tor.value;let tw=0;
 for(const d of s.l){const n=d.n,P=n.P,c=d.c;d.T+=(d.st==='acqua'||d.st==='preso'?-freddo(d)*dt/60:d.st==='bordo'?(.35*dt/60)*(d.T<36?1:0):0);d.mente=clamp((d.T-30.2)/2.8,0,1);
  if(d.st==='perso'){P.g.visible=false;d.luce.visible=false;continue}
  if(d.st==='acqua'){const h=waterAt(c.pt[0].s),D=Math.hypot(m.x-c.p.x,m.z-c.p.z);d.D=D;
   // trascinato da onda, vento e corrente
   acquaV(h,a1);if(d.tirato)a1.addScaledVector(d.tirato,1);d.v.lerp(a1,1-Math.exp(-dt*2.4));c.v.x=d.v.x;c.v.z=d.v.z;c.p.x+=0;d.hv=h;
   // si gira verso chi arriva
   const ve=Math.atan2(m.x-c.p.x,m.z-c.p.z),vo=D<140?ve:d.w+.05*Math.sin(time*.3+d.t);d.w+=wrapA(vo-d.w)*(1-Math.exp(-dt*(.25+.9*d.mente)));d.vic=1-sstep(45,260,D);
   // onda che passa sopra: chi e' basso sull'acqua per un attimo va sotto
   const vv=pV[c.pt[0].s];d.ond=clamp((d.ond||0)+(clamp(Math.abs(vv)/4.5-.15,0,1)-(d.ond||0))*dt*3,0,1);
   {const r=ROT.rot.value,e=r.w>.05?Math.hypot(c.p.x-r.x,c.p.z-r.y)/r.z:9;d.vento=(d.vento||0)+((e<1.9?r.w:0)-(d.vento||0))*dt*2.5}
   P.g.position.set(c.p.x,c.p.y-.02-.06*(1-d.mente),c.p.z);
   // si inclina con la pendenza dell'onda
   const am=d.am=(d.am||0)+(clamp(-vv*.05,-.22,.22)-(d.am||0))*(1-Math.exp(-dt*4));q1.setFromAxisAngle(SU_,d.w);P.g.quaternion.setFromEuler(pzE_.set(am*Math.cos(windA-d.w),d.w,am*Math.sin(windA-d.w)*.8,'YXZ'));
   const cd=camera.position.distanceTo(P.g.position),lo=cd>34?1:0;if(lo!==n.l)n.lod(lo);d.cd=cd;P.g.visible=cd<900;
   if(cd<220||(frameN&3)===0){n.occ=d.ond;posaAcqua(d,dt);n.gu.set(0,.35,8);if(D<140){n.gu.set(m.x,m.y+1.5,m.z);P.g.worldToLocal(n.gu)}n.risolvi(dt)}
   if(cd<90&&Math.random()<dt*(2+6*d.mente))emit(c.p.x+rnd(.5,-.5),c.p.y+.05,c.p.z+rnd(.5,-.5),rnd(1.2,-1.2),rnd(1.8,.5),rnd(1.2,-1.2),rnd(.6,.3),1);if(cd<120&&Math.random()<dt*3)G.schiuma?.(c.p.x,c.p.z,.8,.28);
   if(d.mente>.35&&D<230){if((d.fi-=dt)<0){d.fi=rnd(13,6);fischia(d);d.ch=1.4}}d.ch=Math.max(0,d.ch-dt);
   if(!s.fatto&&d.mente>.4&&D<620&&U&&U.t>(U.razT||22)&&!d.raz){d.raz=1;s.fatto=1;razzo_(c.p)}
   if(d.T<26.8)perduto(d)}
  // lucetta stroboscopica sul giubbotto: un lampo ogni secondo e mezzo; il lampo illumina l'acqua attorno
  const ac=(d.st==='acqua'||d.st==='preso')&&S.tod!=='day',fa=(time*.66+d.lp)%1,b=ac&&(fa<.05||fa>.11&&fa<.14)?1:0;P.g.updateMatrixWorld();a2.copy(P.mp[P.i('collo')]);a2.x+=.13;a2.z+=.10;a2.applyMatrix4(P.g.matrixWorld);d.luce.visible=ac;d.luce.position.copy(a2);const D2=camera.position.distanceTo(a2);d.luce.material.opacity=b*Math.min(1,.2+nkS*6)*Math.exp(-D2*uFog.value*.6);d.luce.scale.setScalar(.45+D2*.020);if(MZ.termo&&d.st==='acqua'){d.luce.visible=true;d.luce.position.y+=.2;d.luce.material.opacity=clamp((d.T-20)/12,.35,1);d.luce.scale.setScalar(1+D2*.017)}{const m=d.luce.material,q=m.userData;q.c??=m.color.clone();m.color.copy(q.c);if(MZ.termo&&d.st==='acqua')m.color.setScalar(34/Math.max(pal.exp,.4))}if(b&&(!tw||D2<tw)){tw=D2;L.set(a2.x,a2.y+.12,a2.z,1.1*nkS*4);LGT.torC.value.setRGB(.92,.97,1)}
  // termocamera: il calore del corpo
  const ca=MZ.termo?clamp((d.T-22)/14,.25,1)*11/Math.max(pal.exp,.4):0;P.mat.emissive.setScalar(ca)}
 if(!tw&&!REC.lampada)L.w=0}
const pzE_=new T.Euler();
function perduto(d){d.st='perso';d.c.fermo=1;U.persi=(U.persi||0)+1;G.di('perso',d)}
G.ogni.push(passo);
Object.assign(s,{zero,nuovo,stato,razzo:razzo_,posaAcqua,fischia,
 inAcqua:()=>s.l.filter(d=>d.st==='acqua'),vicino:(x,z,r=1e9)=>{let b=null,m=r;for(const d of s.l)if(d.st==='acqua'){const e=Math.hypot(d.c.p.x-x,d.c.p.z-z);if(e<m){m=e;b=d}}return b}});return s})();

/* ── VER: cavo, gancio, soccorritore ─────────
   Il soccorritore e' un peso appeso: dondola, il vento lo spinge, l'elicottero lo trascina. In acqua galleggia e nuota; se il cavo e' corto e l'onda scende, lo strappa via. ── */
const VER=(()=>{const s={el:V3(),ev:V3(),qp:new T.Quaternion(),gi:V3(),on:0,st:'dentro',L:1,p:V3(),v:V3(),ten:0,k:0,d:null,c:0,t:0,S:null,mo:0,str:0,w:0,sw:0},PR=49,a0=V3(),aV=V3(),n=V3(),a1=V3(),a2=V3(),a3=V3(),a4=V3(),q1=new T.Quaternion(),q2=new T.Quaternion(),M1=new T.Matrix4(),e1=new T.Euler(),LM=78;let ca=null,gan=null,bra=null,vecchio=V3(),AN=V3();
/* costruito quando c'e' l'elicottero */
async function carica(){await ELI.carica();await loadNau();nauFai();if(s.S)return;const P=new Persona({col:{maglia:'#e2560c',calzoni:'#e2560c',pelle:'#b98767',stivali:'#15181a',giubbotto:'#1a1e21',strisce:'#e8ece6',cinghie:'#0f1113',barba:'#3a2a1e'},gu:1,guC:'#15181a',cerata:1,via:['berretto','capelli']});for(const[o,p]of[['testa','casco'],['pieS','pinS'],['pieD','pinD']])MEZ.indossa(P,o,p);s.S=new Naufrago('soccorritore',P);P.g.visible=false;scene.add(P.g);
 ca=SBQ.cima({mat:ELI.mat,mi:SBQ.indice(ELI_D().J.mat).nero,r:.007,n:30});scene.add(ca.g);ca.g.visible=false;gan=new T.Group();MEZ.pz(ELI_D(),'gan',ELI.mat,gan);scene.add(gan);gan.visible=false;bra=new T.Group();const b=MEZ.AT().pz('braca',bra);b.scale.set(1.02,.86,1.05);scene.add(bra);bra.visible=false}
const ELI_D=()=>ELI.D;
function zero(){s.on=0;s.st='dentro';s.L=1;s.d=null;s.k=0;s.c=0;s.ten=0;s.ass=0;ELI.verr=0;ELI.tiro=null;ELI.manoCavo=null;ELI.porT=0;if(s.S)s.S.P.g.visible=false;for(const g of[ca?.g,gan,bra])if(g)g.visible=false}
/* posto sul bordo del portellone: l'origine della figura e' l'anello al petto, come quando pende dal cavo */
const PB=V3(),QB=new T.Quaternion(),bordoP=()=>PB.set(-.92,ELI.J.pav+.62,.62),trasla=(N,x,y,z)=>{const T_=N.T;for(const o of[0,NQ.S,NQ.D,NQ.pS,NQ.pD]){T_[o]+=x;T_[o+1]+=y;T_[o+2]+=z}};QB.setFromAxisAngle(SU_,-Math.PI/2);
/* fine del lavoro: si chiude, e il soccorritore resta in cabina, in ginocchio accanto alla barella */
function riponi(){const S_=s.S;s.on=0;s.st='dentro';s.L=1;s.d=null;s.k=0;s.c=0;s.ten=0;ELI.verr=0;ELI.tiro=null;ELI.carico=0;ELI.manoCavo=null;ELI.porT=0;for(const g of[ca.g,gan,bra])g.visible=false;S_.cornice(ELI.g,a1.set(-.14,ELI.J.pav,.34),q1.setFromAxisAngle(SU_,Math.PI/2));S_.om=2.8;S_.omM=3.2;s.ass=1}
function poseAssiste(){const Q=nauP_.base(s.S,0,0,0,0),t=time,b=.02*Math.sin(t*1.1);Q.bacino(0,.50,-.10,.16+b,0,0).schiena(.10+b,.06*Math.sin(t*.5),0,.14,.05*Math.sin(t*.5),0);Q.piede('S',.17,.09,-.47,.1,-1,.8,.12,2.4).piede('D',-.17,.09,-.44,-.1,-1,.8,-.12,2.4);Q.mano('S',.16,.50+.012*Math.sin(t*1.9),.50,-.2,-.25,1,0,-1,-.2,.8,-.2,-.5,.4,.45,.25).mano('D',-.18,.50+.012*Math.sin(t*1.9+.7),.48,.2,-.25,1,0,-1,-.2,-.8,-.2,-.5,.4,.45,.25);s.S.gu.set(-.25,.55,1)}
/* apre il portellone e manda giu' il soccorritore */
function cala(){if(s.on)return;s.on=1;s.st='bordo';s.t=0;s.L=1.05;s.d=null;s.k=0;ELI.porT=1;ELI.verr=1;SU.tonfo&&via_('cassetto',.5);const P=s.S.P;if(s.ass&&P.g.visible){s.S.cornice(ELI.g,bordoP(),QB);poseBordo(0)}else{P.g.visible=true;s.S.T.fill(0);poseBordo(0);ELI.g.add(P.g);P.g.position.copy(bordoP());P.g.quaternion.copy(QB);s.S.subito()}s.ass=0;s.S.om=4;s.S.omM=4.6;P.g.updateWorldMatrix(true,false);s.p.setFromMatrixPosition(P.g.matrixWorld);s.pu=0}
const via_=(f,g,o)=>{if(AC)SNB.via(f,g,0,o)};
/* pose, tutte con l'anello dell'imbracatura (petto) nell'origine, tranne quella sul bordo che ha l'origine sul pavimento */
const mani=(Q,v)=>Q;
function poseBordo(k){const Q=nauP_.base(s.S,0,0,0,0),t=time;Q.bacino(0,.13+.05*k,-.12+.22*k,.05+.10*k,0,0).schiena(.10,0,0,.12,.10*Math.sin(t*.6),0);Q.piede('S',.14,-.40,.36,.1,.4,1,.1,.5).piede('D',-.14,-.42,.34,-.1,.4,1,-.1,.5);Q.mano('S',.40,.44+.2*k,.12,0,.9,.4,-.8,0,.2,.7,-.6,-.4,.9,1,.5).mano('D',-.05,lerp(.62,.98,k),.30,0,.9,.3,.2,-.1,-1,-.8,-.5,-.1,1.1,1.1,.6);trasla(s.S,0,-.62,-.12);s.S.gu.set(0,-2.1,2.9)}
function poseAppeso(o){const Q=nauP_.base(s.S,0,0,0,0),t=time,b=.03*Math.sin(t*1.7);Q.bacino(0,-.37,-.17,-.16+o*.5,0,b).schiena(-.02,0,-b,.02,0,-b);Q.piede('S',.16+.02*Math.sin(t*1.1),-1.06,.20+.05*Math.sin(t*1.3),.2,.3,1,.15,.55).piede('D',-.15,-1.02,.29+.04*Math.sin(t*1.5+1),-.2,.3,1,-.15,.5);Q.mano('D',-.015,.26,.03,.1,1,.1,.3,0,-1,-.8,-.4,-.2,1.3,1.4,.8).mano('S',.42+.05*Math.sin(t*.9),-.20,.26,.5,-.5,.7,0,-.8,.2,.8,.2,-.5,.25,.3,.2);s.S.gu.set(0,-4,3.5)}
function poseNuota(f,v){const Q=nauP_.base(s.S,0,0,0,0),x=Math.sin(f),x2=Math.sin(f+Math.PI),k=v,ca_=(a)=>{const c=Math.cos(a),z=Math.sin(a);return[z,c]};Q.bacino(0,lerp(-.36,-.20,k),lerp(-.16,-.38,k),lerp(.10,1.22,k),.12*x*k,.10*x*k).schiena(lerp(0,-.10,k),.10*x*k,0,lerp(0,-.12,k),.12*x*k,0);const ki=Math.sin(f*2.6)*.16;Q.piede('S',.13,lerp(-1.12,-.36,k)+ki,lerp(-.05,-1.16,k),.1,lerp(.1,-.8,k),lerp(1,.4,k),.1,lerp(.6,2.1,k)).piede('D',-.13,lerp(-1.12,-.36,k)-ki,lerp(-.05,-1.16,k),-.1,lerp(.1,-.8,k),lerp(1,.4,k),-.1,lerp(.6,2.1,k));
 for(const[m,g,a]of[['S',1,f],['D',-1,f+Math.PI]]){const[z,c]=ca_(a),su=Math.max(0,c);Q.mano(m,g*(lerp(.42,.24,k)+.10*su*k),lerp(-.10,.02+.34*c,k),lerp(.30,.26+.52*z,k),g*-.1,lerp(-.2,-.5*z-.2,k),1,0,-1,lerp(0,-.3,k),g*.9,lerp(.2,.5+.4*c,k),-.4,.15,.15,.1)}s.S.gu.set(0,.5,6)}
function poseAggancia(u){const Q=nauP_.base(s.S,0,0,0,0),t=time,w=.05*Math.sin(t*4);Q.bacino(0,-.40,-.10,.14,0,0).schiena(.10,0,w,.12,0,w);Q.piede('S',.18,-1.10,.05+.16*Math.sin(t*3),.2,.2,1,.2,.8).piede('D',-.18,-1.10,.05-.16*Math.sin(t*3),-.2,.2,1,-.2,.8);Q.mano('S',.24+w,lerp(.02,-.12,u),.46,-.5,-.1,.8,-.7,0,-.3,.9,-.1,-.3,.7,.7,.4).mano('D',-.22,lerp(-.14,.06,u)+w,.44,.5,.1,.8,.7,0,-.3,-.9,-.1,-.3,.8,.8,.5);s.S.gu.set(0,.1,.6)}
function poseCoppia(){const Q=nauP_.base(s.S,0,0,0,0),t=time,b=.02*Math.sin(t*1.5);Q.bacino(0,-.38,-.20,-.22,0,b).schiena(.02,0,-b,.06,0,-b);Q.piede('S',.30,-.86,.42,.7,.4,1,.2,.4).piede('D',-.30,-.88,.40,-.7,.4,1,-.2,.4);Q.mano('S',.20,-.02,.50,-.9,.1,.5,-.3,0,-1,.9,-.2,-.2,.5,.5,.3).mano('D',-.20,-.10,.50,.9,.1,.5,.3,0,-1,-.9,-.2,-.2,.5,.5,.3);s.S.gu.set(0,-.1,1.2)}
/* chi sale nella braca: braccia giu' sopra l'imbottitura, gambe a penzoloni */
function poseBraca(d){const N=d.n,h=N.g.gi.bacino.y/.94,Q=nauP_.base(N,0,0,0,0),t=time,m=d.mente,b=.03*Math.sin(t*1.3);Q.bacino(0,-.80*h,.02,.04,0,b).schiena(.02,0,-b,.06,0,0);N.T[13]=lerp(.45,.05,m);Q.piede('S',.10,-1.60*h,-.05+.05*Math.sin(t*1.7),.1,.1,1,.1,.7).piede('D',-.10,-1.62*h,.02+.05*Math.sin(t*1.5+1),-.1,.1,1,-.1,.75);const k=m>.2?1:0;Q.mano('S',lerp(.36,.13,k),lerp(-.95,-.42,k)*h,.20,-.4*k,lerp(-1,.1,k),.4,-.6,0,-.4,.9,-.4,-.3,.6,.6,.3).mano('D',-lerp(.36,.13,k),lerp(-.97,-.50,k)*h,.20,.4*k,lerp(-1,.1,k),.4,.6,0,-.4,-.9,-.4,-.3,.6,.6,.3);N.gu.set(0,-.2,2);N.soc=m<.15?1:0}
/* in cabina: 0 sulla barella, 1 sul sedile, 2 seduto a terra */
const POSTI=[[.56,1.245,-.02,0],[-.30,.95,-1.36,0],[-.42,.95,-.62,.5]];
function poseCabina(d){const N=d.n,h=N.g.gi.bacino.y/.94,i=d.posto,Q=nauP_.base(N,0,0,0,0),t=time,tr=.006*Math.sin(t*24)*sstep(.2,.8,Math.sin(t*.7)*.5+.5);
 if(!i){Q.bacino(tr,.115,.04,-1.5708+.10,0,0).schiena(.12,0,0,.12,0,0);N.T[13]=.10;Q.piede('S',.10,.09,.84*h,.1,1,.2,.1,-1.2).piede('D',-.10,.09,.84*h,-.1,1,.2,-.1,-1.2);Q.mano('S',.10,.26,-.18,-.8,.1,.4,0,-1,0,.9,-.2,.1,.5,.5,.3).mano('D',-.12,.27,-.10,.8,.1,.4,0,-1,0,-.9,-.2,.1,.5,.5,.3)}
 else if(i===1){Q.bacino(tr,.44,-.02,-.02,0,0).schiena(.12,0,0,.14,0,0);N.T[13]=.16;Q.piede('S',.13,N.an,.42,.1,.8,1,.1).piede('D',-.13,N.an,.40,-.1,.8,1,-.1);Q.mano('S',.05,.72,.24,-.8,.2,.3,0,-.2,-1,.8,-.7,0,.9,.9,.5).mano('D',-.05,.66,.25,.8,.2,.3,0,-.2,-1,-.8,-.7,0,.9,.9,.5)}
 else{Q.bacino(tr,.11,-.10,.02,0,0).schiena(.16,0,0,.18,0,0);N.T[13]=.16;Q.piede('S',.11,N.an,.36,.1,1,.3,.1,-.05).piede('D',-.11,N.an,.33,-.1,1,.3,-.1,-.05);Q.mano('S',-.02,.33,.36,-1,-.1,.2,0,0,-1,.8,-.5,.1,.7,.7,.4).mano('D',.03,.37,.39,1,-.1,.2,0,0,-1,-.8,-.5,.1,.7,.7,.4)}
 N.gu.set(0,i?.9:1.4,i?3:-.3)}
function sali(d,i){const N=d.n,P=N.P;d.st='bordo';d.posto=i;d.c.fermo=1;const[x,y,z,a]=POSTI[i];N.cornice(ELI.g,a1.set(x,y,z),q1.setFromAxisAngle(SU_,a));d.ts=0;poseCabina(d);N.cop.visible=false;const u=N.cop.material.userData.u;u.apre.value=0;u.ven.value=.15;N.lod(0);d.vis=1}
/* ── fisica ── */
function passo(dt){if(!s.S)return;for(const d of DIS.l)if(d.st==='bordo'&&d.posto!==undefined&&ELI.g.visible&&d.n.P.g.parent===ELI.g){const v=camera.position.distanceTo(ELI.p)<30;d.n.P.g.visible=v;d.ts=(d.ts||0)+dt;if(v||d.ts<4){const N=d.n,q=sstep(1.6,3,d.ts);N.om=lerp(2.4,5,q);N.omM=lerp(2.8,6,q);N.cop.visible=d.ts>1.5;N.cop.material.userData.u.apre.value=sstep(1.5,3.4,d.ts);poseCabina(d);N.u.bagno.value=Math.max(.3,N.u.bagno.value-dt*.01);N.risolvi(dt)}}
 if(s.ass&&!s.on&&s.S){const g=s.S.P.g;g.visible=ELI.g.visible&&camera.position.distanceTo(ELI.p)<30;if(g.visible){const q=Math.min(1,(s.at=(s.at||0)+dt)/3);s.S.om=lerp(2.8,6,q);s.S.omM=lerp(3.2,7,q);poseAssiste();s.S.risolvi(dt)}}else s.at=0;
 if(!s.on||dt<=0){s.r=0;return}s.t+=dt;ELI.gancio(a0);aV.copy(a0).sub(AN).divideScalar(Math.max(dt,.004)).clampLength(0,80);if(s.t<=dt*1.5)aV.copy(ELI.v);AN.copy(a0);const S_=s.S,P=S_.P,g=P.g;
 if(s.st==='bordo'){poseBordo(sstep(.9,1.8,s.t));S_.risolvi(dt);cavo(a0,null);g.updateWorldMatrix(true,false);s.p.setFromMatrixPosition(g.matrixWorld);if(s.t>2.0){s.st='giu';scene.attach(g);s.p.addScaledVector(ELI.v,dt);g.position.copy(s.p);a1.copy(s.p);s.w=ELI.hd-Math.PI/2;s.mor=1.1;s.el.set(0,0,0);s.ev.set(0,0,0);s.v.copy(ELI.v);s.L=Math.max(1.0,a1.distanceTo(a0));s.tr=0;s.xo=1}return}
 if(s.st==='dentro_'){rientro(dt);return}
 // comando del cavo: c -1 alza, 1 cala
 const rate=s.c>0?lerp(1.0,2.6,sstep(1.5,5,s.L)):s.c<0?lerp(.8,2.3,sstep(1.4,5,s.L)):0;s.r=(s.r||0)+(s.c*rate-(s.r||0))*(1-Math.exp(-dt*5));s.L=clamp(s.L+s.r*dt,.95,LM);
 const du=s.d&&s.st==='su',m=du?172:92,w=uWind.value,N=Math.max(1,Math.ceil(dt/.008)),h=dt/N;probeD[PR*4]=s.p.x+s.v.x*.016;probeD[PR*4+1]=s.p.z+s.v.z*.016;const acq=waterAt(PR),vA=pV[PR];s.acq=acq;acquaV(acq,a3,.012);const gal=.16;let ten=0,str=0;const sub=s.p.y<acq+gal+.25;
 // verso chi nuota
 const T_=s.d&&s.d.st!=='perso'?s.d:null;let nu=0;if(!s.d||s.d.st==='acqua'&&!s.k)s.d=du?s.d:DIS.vicino(s.p.x,s.p.z,42);const d=s.d;let D=99;if(d&&!du){a4.copy(d.c.p).sub(s.p).setY(0);D=a4.length()||.01;a4.divideScalar(D);if(sub&&D>.72)nu=1}s.D=D;
 for(let i=0;i<N;i++){const sotto=acq+gal-s.p.y;s.v.y-=9.81*h;const vx=s.v.x-w.x*.8,vy=s.v.y,vz=s.v.z-w.z*.8,vr=Math.hypot(vx,vy,vz),dr=(sotto>-.1?.0008:.0034)*vr*(du?.75:1);s.v.x-=vx*dr*h;s.v.y-=vy*dr*h;s.v.z-=vz*dr*h;
  if(sotto>-.35){const f=clamp((sotto+.35)/.35,0,3);s.v.y+=9.81*f*(1+clamp(sotto,0,.8)*1.4)*h*.98;const q=1-Math.exp(-h*3.0*Math.min(1,f));s.v.y+=(vA-s.v.y)*q;const qx=1-Math.exp(-h*1.7*Math.min(1,f));let tx=a3.x,tz=a3.z;if(nu){const vn=lerp(1.5,.95,cur);tx+=a4.x*vn;tz+=a4.z*vn}s.v.x+=(tx-s.v.x)*qx;s.v.z+=(tz-s.v.z)*qx}
  s.ev.addScaledVector(s.el,-49*h).multiplyScalar(Math.exp(-14*h));s.el.addScaledVector(s.ev,h).clampLength(0,1.1);s.p.addScaledVector(s.v,h);
  n.copy(s.p).sub(a0);const l=n.length()||.01;n.divideScalar(l);if(l>s.L){const vr_=(s.v.x-aV.x)*n.x+(s.v.y-aV.y+ (s.r||0)*0)*n.y+(s.v.z-aV.z)*n.z+s.r*-1*0,ex=l-s.L;s.p.addScaledVector(n,-ex*.6);const im=Math.max(0,vr_-s.r)+ex*6*h*8;s.v.addScaledVector(n,-im);s.el.addScaledVector(n,ex*.6);s.ev.addScaledVector(n,im);ten+=im/h*m;str=Math.max(str,im)}else ten+=0}
 ten/=N;s.ten+=(ten-s.ten)*(1-Math.exp(-dt*9));s.lento=clamp(1-s.p.distanceTo(a0)/s.L,0,1);if(str>3.2&&s.t>3){s.str=1;via_('corpo',.4);if(sub&&(s.avS=(s.avS||0)-1)<0){s.avS=200;say('Strappo sul cavo: dai corda quando l\'onda scende','male',2.6)}}s.str=Math.max(0,s.str-dt);s.avS=(s.avS||0)-dt*60;
 // il peso tira l'elicottero
 n.copy(s.p).sub(a0).normalize();(s.ti??=V3()).copy(n).multiplyScalar(s.ten/3600);ELI.tiro=s.ti;ELI.carico=(du?.5:.25)*clamp(s.ten/(m*9.81),0,1.4);
 s.sub=(s.sub||0)+((sub?1:0)-(s.sub||0))*(1-Math.exp(-dt*4));if(sub&&!s.xb){s.xb=1;via_('secchio',.5);for(let i=0;i<30;i++)emit(s.p.x,acq+.1,s.p.z,rnd(3,-3),rnd(5,1.5),rnd(3,-3),rnd(1,.4),1)}else if(s.p.y>acq+1.2)s.xb=0;
 // assetto: appeso segue il cavo, in acqua segue la direzione in cui nuota
 const os=ELI.hd-Math.PI/2;let wt=os+.35*Math.sin(time*.45);if(d&&!du&&(sub||D<14))wt=Math.atan2(d.c.p.x-s.p.x,d.c.p.z-s.p.z);s.w+=wrapA(wt-s.w)*(1-Math.exp(-dt*(sub?3:1)));a1.copy(n).multiplyScalar(-1);if(s.sub>.5)a1.lerp(SU_,.92).normalize();q1.setFromUnitVectors(SU_,a1);g.quaternion.slerp(q2.setFromAxisAngle(SU_,s.w).premultiply(q1),1-Math.exp(-dt*lerp(9,.8,sstep(0,1,s.mor||0))));g.position.copy(s.p).add(s.el);
 {q2.copy(s.qp).invert().premultiply(g.quaternion);if(q2.w<0)q2.set(-q2.x,-q2.y,-q2.z,-q2.w);s.gi.set(q2.x,q2.y,q2.z).multiplyScalar(2/dt).clampLength(0,6);s.qp.copy(g.quaternion)}
 const vic=camera.position.distanceTo(s.p)<160;g.visible=true;
 if(du){poseCoppia();insieme(d,dt)}
 else if(sub&&d&&D<=1.35&&d.st==='acqua'){// aggancio: serve cavo in bando e mano ferma
  const te=s.ten>520?1:0;a2.set(d.c.p.x-Math.sin(s.w)*.62,0,d.c.p.z-Math.cos(s.w)*.62);if(!te){s.p.x+=(a2.x-s.p.x)*(1-Math.exp(-dt*3));s.p.z+=(a2.z-s.p.z)*(1-Math.exp(-dt*3))}s.k=clamp(s.k+dt*(te?-.35:1/lerp(7.5,4.6,d.mente)),0,1);d.w+=wrapA(s.w+Math.PI-d.w)*(1-Math.exp(-dt*3.2));poseAggancia(s.k);bra.visible=s.k>.25;if(bra.visible)mettiBraca(d,sstep(.25,.9,s.k));if(te&&(s.avT=(s.avT||0)-dt)<0){s.avT=3;say('Cavo teso: cala ancora un po\'','male',1.6)}
  if(s.k>=1){s.st='su';d.st='preso';d.c.fermo=1;d.n.om=9;d.n.omM=10;scene.add(d.n.P.g);G.di('agganciato',d);SU.ok();vib([50,40,50]);say('Agganciato: alza il cavo','bene',4)}}
 else{s.k=Math.max(0,s.k-dt*.3);bra.visible=false;if(sub)poseNuota(s.fa=(s.fa||0)+dt*(nu?4.6:2),s.nv=(s.nv||0)+((nu?1:0)-(s.nv||0))*(1-Math.exp(-dt*2)));else poseAppeso(clamp(n.x*Math.sin(s.w)+n.z*Math.cos(s.w),-.6,.6))}
 s.mor=Math.max(0,(s.mor||0)-dt);{const c_=1-sstep(0,1,s.mor);S_.om=lerp(4,sub?10:8,c_);S_.omM=lerp(4.6,sub?14:10,c_)}if(vic||frameN%3===0)S_.risolvi(dt);cavo(a0,g.position);
 // al portellone: l'operatore li tira dentro
 if(s.L<=1.0&&s.p.distanceTo(a0)<1.5&&s.r<=.01&&s.t>4&&(du||s.c<0)){s.st='dentro_';s.t=0;scene.attach(g);ELI.g.updateWorldMatrix(true,false);g.position.addScaledVector(ELI.v,-dt);if(du)d.n.P.g.position.addScaledVector(ELI.v,-dt);s.pd=g.position.clone().applyMatrix4(M1.copy(ELI.g.matrixWorld).invert());s.vd=s.v.clone().sub(ELI.v).applyQuaternion(q1.copy(ELI.q).invert()).clampLength(0,4);s.gi.applyQuaternion(q1.copy(ELI.q).invert());ELI.g.attach(g);if(du){ELI.g.attach(d.n.P.g);s.qd=d.n.P.g.position.clone()}SU.ok()}
 if(spots[2].parent===ELI.g)spots[2].userData.i=clamp(4.2*s.L*s.L,45,950); // piu' il cavo e' lungo piu' serve luce: da vicino brucerebbe
}
const mB1=new T.Quaternion();
function mettiBraca(d,k){const N=d.n,P=N.P;P.g.updateMatrixWorld();a1.copy(P.mp[P.i('torace')]);a1.y+=.52;a1.z+=.02;a1.applyMatrix4(P.g.matrixWorld);bra.position.copy(s.p).lerp(a1,k);bra.position.y+=.02;bra.quaternion.copy(P.g.quaternion)}
/* i due appesi insieme: il naufrago sta di fronte, un palmo piu' in basso */
function insieme(d,dt){const g=s.S.P.g,N=d.n,P=N.P;g.updateMatrixWorld();
 // dal punto in cui e' stato agganciato fino a petto contro petto, sempre rispetto al soccorritore: cosi' non resta indietro quando il cavo dondola
 if(s.tj!==d){s.tj=d;s.tz=0;g.worldToLocal((s.o0??=V3()).copy(P.g.position));(s.r0??=new T.Quaternion()).copy(g.quaternion).invert().multiply(P.g.quaternion)}
 s.tz+=dt;const ra=sstep(0,1.2,s.tz);a1.set(0,.20,.37);a1.lerpVectors(s.o0,a1,ra).applyMatrix4(g.matrixWorld);P.g.position.copy(a1);P.g.quaternion.copy(g.quaternion).multiply(q2.copy(s.r0).slerp(mB1.setFromAxisAngle(SU_,Math.PI),ra));P.g.visible=true;const lo=camera.position.distanceTo(a1)>34?1:0;if(lo!==N.l)N.lod(lo);poseBraca(d);N.risolvi(dt);d.c.p.copy(P.g.position);bra.visible=true;bra.position.copy(P.g.position);bra.position.y+=.02;bra.quaternion.copy(P.g.quaternion);if(s.p.y>(s.acq||0)+1&&Math.random()<dt*30)emit(a1.x+rnd(.2,-.2),a1.y-rnd(1.7,.6),a1.z+rnd(.2,-.2),s.v.x,s.v.y-.4,s.v.z,.9,1)}
function rientro(dt){const S_=s.S,g=S_.P.g,k=sstep(0,2.2,s.t),d=s.d&&s.d.st==='preso'?s.d:null;g.position.lerpVectors(s.pd,bordoP(),k).addScaledVector(s.vd,(1-Math.exp(-5*s.t))/5*(1-k));g.position.y+=.25*Math.sin(k*Math.PI);g.quaternion.slerp(q2.setFromAxisAngle(SU_,-Math.PI/2),1-Math.exp(-dt*4.5*sstep(0,.9,s.t)));const gr=s.gi.length()*Math.exp(-6*s.t)*dt;if(gr>1e-5){q1.setFromAxisAngle(a3.copy(s.gi).normalize(),gr);g.quaternion.premultiply(q1);if(d)d.n.P.g.quaternion.premultiply(q1)}if(k<.4)d?poseCoppia():poseAppeso(0);else poseBordo(1-k);S_.om=4;S_.omM=4.6;S_.risolvi(dt);ELI.gancio(a0);g.updateWorldMatrix(true,false);s.p.setFromMatrixPosition(g.matrixWorld);if(k<.7)cavo(a0,s.p);else{ca.g.visible=gan.visible=false}
 if(d){const P=d.n.P;a2.set(.05,ELI.J.pav+.85,.30);P.g.position.lerpVectors(s.qd,a2,k).addScaledVector(s.vd,(1-Math.exp(-5*s.t))/5*(1-k));poseBraca(d);d.n.risolvi(dt);bra.visible=k<.6;if(bra.visible){P.g.updateMatrixWorld();bra.position.setFromMatrixPosition(P.g.matrixWorld);P.g.getWorldQuaternion(bra.quaternion)}if(s.t>1.9){const i=DIS.l.filter(x=>x.st==='bordo').length;bra.visible=false;sali(d,Math.min(2,i));U&&(U.salvi=(U.salvi||0)+1);G.di('salvataggio',d);s.d=null;say(d.nome.charAt(0).toUpperCase()+d.nome.slice(1)+' a bordo','bene',3);nota(660,.16,.08);nota(880,.2,.08,.16)}}
 if(s.t>2.4){// ancora qualcuno in acqua? si resta pronti sul bordo, altrimenti si chiude
  if(DIS.inAcqua().length){s.k=0;s.on=2;s.st='pronto';ELI.verr=0;ELI.tiro=null;ELI.carico=0}else riponi()}}
function pronto(dt){if(s.st!=='pronto')return;poseBordo(0);s.S.risolvi(dt);const g=s.S.P.g;g.updateWorldMatrix(true,false);s.p.setFromMatrixPosition(g.matrixWorld)}
/* cavo e gancio. b null: tutto raccolto sotto l'argano */
function cavo(a,b){ca.g.visible=gan.visible=true;if(!b){a1.copy(a);a1.y-=.32;gan.position.copy(a1).setY(a1.y+.12);gan.quaternion.identity();ca.tendi(a,a2.copy(a1).setY(a1.y+.14),0);ELI.manoCavo=null;return}
 a2.copy(b);a2.y+=.30;const l=a.distanceTo(b);n.copy(b).sub(a).normalize();a2.copy(b).addScaledVector(n,-.30);gan.position.copy(b).addScaledVector(n,-.20);gan.quaternion.setFromUnitVectors(a1.set(0,-1,0),n);ca.tendi(a,a2,clamp((s.L-l)/Math.max(l,1)*1.3,0,.45));const y=ELI.J.pav+1.05;ELI.manoCavo=(s.mc??=V3()).copy(a).addScaledVector(n,clamp((a.y-ELI.p.y-y)/Math.max(.2,-n.y),.3,1.9))}
G.ogni.push(dt=>{if(!ELI.pronta||!ELI.g.visible){return}try{if(s.st==='pronto'){passoCabina(dt);pronto(dt)}else passo(dt)}catch(e){if(!s.guai){s.guai=1;console.error(e)}}});
const passoCabina=dt=>{const o=s.on;s.on=0;passo(dt);s.on=o};
function ricala(){if(s.st!=='pronto')return cala();s.on=1;s.st='bordo';s.t=.95;s.L=1.05;s.d=null;s.k=0;ELI.porT=1;ELI.verr=1}
Object.assign(s,{carica,zero,cala:()=>s.st==='pronto'?ricala():cala(),sali,LM,chiudi:()=>{if(s.st==='pronto'||s.st==='dentro'){zero()}}});return s})();
G.dev={...G.dev,PIAZ,DIS,VER};
