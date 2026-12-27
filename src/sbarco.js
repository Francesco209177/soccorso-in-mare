/* ───────── SBARCO: il rientro che si vede. Quando si torna con qualcuno a bordo, all'ormeggio (o al bordo della piazzola) aspettano due barellieri con la barella.
   Dopo l'attracco uno stacco: chi sta peggio e' gia' disteso sotto la coperta, gli altri seguono a piedi avvolti nella loro; il gruppo sale passerella e rampa fino all'ambulanza.
   Posizioni in misure della base (u, quota, v). SBARCO.via(u) la chiama l'attracco al posto dell'attesa; SBARCO.zero() rimette tutto a posto.
   s.f: 0 niente, 1 in attesa del mezzo, 2 in cammino, 3 arrivati all'ambulanza ───────── */
const SBARCO=(()=>{const s={f:0,t:0,a:0,v:0,L:0,sp:-1,m:'',gente:null,sal:0},a1=V3(),a2=V3(),a3=V3(),a4=V3(),q1=new T.Quaternion(),eu=new T.Euler(),ce=V3(),su=V3(),fV=V3(),kV=V3(),pV_=V3(),wV=V3(),LQ=[0,1,2].map(()=>new T.Quaternion());
let J=null,B_=null,CU=null,chi=[],bar=null,att=null;
function crea(){if(s.gente)return true;if(!PIAZ.pronta||!PIAZ.brl||typeof ANDA==='undefined')return false;J=PIAZ.J;B_=PIAZ.brl;const C={maglia:'#e8ece6',calzoni:'#2f7a6a',pelle:'#b98767',stivali:'#15181a',giubbotto:'#e2401a',strisce:'#e6ebe8',cinghie:'#1a1d20'};
 s.gente=[new Persona({col:{...C,capelli:'#2a2019'},via:['berretto','barba','cinghie']}),new Persona({d:1,col:{...C,capelli:'#7a4a22',pelle:'#c99a7a'},via:['berretto','cinghie']})];
 s.gente.forEach((P,i)=>{PIAZ.g.add(P.g);P.g.visible=false;P.fa=.1+i*.5;P.vv=0;P.po=V3();P.pk=0;P.hh=1});return true}
/* ── la strada: dal mezzo all'ambulanza. Sul pontile la quota segue l'acqua (s.sp: dove comincia la passerella) ── */
function strada(m,eu,ev){const Y=J.y,yp=J.pon[1],[pa,pb]=J.passo,[xr,yr]=J.rampa,P=[];let np=-1,nt=-1;
 if(m==='eli'){const dx=-10.5-eu,dz=-6.2-ev,l=Math.hypot(dx,dz)||1;P.push([eu+dx/l*1.6,Y,ev+dz/l*1.6],[eu+dx/l*5.6,Y,ev+dz/l*5.6],[-10.5,Y,-6.2])}
 else{if(m==='moto')P.push([-32.2,yp-.2,19.55],[-32.2,yp-.2,16.6],[-32.2,yp,15.1]);else if(m==='gom')P.push([-32.2,yp-.2,17.95],[-32.2,yp-.2,16.4],[-32.2,yp,15.1]);if(m!=='ved')P.push([-32.15,yp,12.0]);else P.push([-32.15,yp,9.5]);
  P.push([-32.15,yp,4.6],[-32.15,yp,.7]);np=P.length;P.push([pb[0]-.12,pb[1],pb[2]+.2],[(pa[0]+pb[0])/2,(pa[1]+pb[1])/2,(pa[2]+pb[2])/2],[pa[0]+.1,pa[1],pa[2]-.14],[xr[4],yr[4],-6.3],[xr[3],yr[3],-6.3],[xr[2],yr[2],-6.3],[xr[1],yr[1],-6.3],[-18.4,Y,-6.3],[-15.9,Y,-7.3]);nt=P.length-2}
 P.push([-14.35,Y,-9.9],[-14.35,Y,-12.4],[-14.35,Y,-14.1]);
 CU=new T.CatmullRomCurve3(P.map(p=>V3(p[0],p[1],p[2])),false,'centripetal');CU.arcLengthDivisions=500;s.L=CU.getLength();s.sp=s.aT=-1;const lun=n=>{let l=0;for(let i=1;i<=n;i++)l+=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1],P[i][2]-P[i-1][2]);return l};if(np>0)s.sp=lun(np);if(nt>0)s.aT=lun(nt)}
/* punto della strada a distanza a dall'inizio, spostato di l a sinistra; in a4 resta la tangente */
function punto(a,l,o){const t=clamp(a/s.L,0,1);CU.getPointAt(t,o);CU.getTangentAt(t,a4);const ex=a-s.L;if(ex>0)o.addScaledVector(a4,ex);const h=Math.hypot(a4.x,a4.z)||1;o.x+=a4.z/h*l;o.z-=a4.x/h*l;if(s.sp>0)o.y+=(1-sstep(s.sp-.4,s.sp+5,a))*(PIAZ.pon?.position.y||0);return o}
function barella(){punto(s.a+.76,0,a1);punto(s.a-.76,0,a2);const dx=a1.x-a2.x,dz=a1.z-a2.z;B_.position.copy(a1).add(a2).multiplyScalar(.5);B_.rotation.set(-Math.atan2(a1.y-a2.y,Math.hypot(dx,dz)),Math.atan2(dx,dz),0,'YXZ');B_.updateWorldMatrix(true,false)}
/* uno che cammina lungo la strada: il passo viene dalla strada che fa davvero */
function cammina(P,a,l,dt,gi=0){punto(a,l,a1);const h=Math.atan2(a4.x,a4.z),pe=Math.asin(clamp(a4.y,-1,1)),g=P.g;if(P.pk&&dt>0){const v=Math.hypot(a1.x-P.po.x,a1.z-P.po.z)/dt;P.vv+=(Math.min(v,2.2)-P.vv)*(1-Math.exp(-dt*7))}else if(!P.pk)P.vv=0;P.pk=1;P.po.copy(a1);g.position.copy(a1);g.rotation.set(0,h+gi,0);
 const v=P.vv,hh=P.hh;if(v<.07)P.fa+=((Math.round(P.fa*2-.2)/2+.1)-P.fa)*(1-Math.exp(-dt*5));else P.fa+=v*dt/(ANDA.falcata(v/hh)*hh);P.zero();ANDA.posa(P,P.fa,v,{su_:pe,h:hh});g.updateWorldMatrix(true,false)}
/* mano q di P su un punto della barella: dita f e nocche k nel verso di chi cammina, po dove va il gomito, w quanto tiene */
function presa(P,q,x,y,z,f,k,po,w=1,gb=0){if(w<.01)return;const i=P.i('bra'+q);for(let j=0;j<3;j++)LQ[j].copy(P.lq[i+j]);a1.set(x,y,z);B_.localToWorld(a1);P.g.worldToLocal(a1);fV.set(f[0],f[1],f[2]).normalize();kV.set(k[0],k[1],k[2]).normalize();if(gb){q1.copy(P.g.quaternion).invert().multiply(B_.quaternion);fV.applyQuaternion(q1);kV.applyQuaternion(q1)}
 P.mano(q,P.palmo(wV,q,a1,fV,kV,.017),fV,kV,pV_.set(po[0],po[1],po[2]));P.dita(q,1.15*w,1.25*w,.7*w);if(w<.99)for(let j=0;j<3;j++)P.lq[i+j].slerpQuaternions(LQ[j],P.lq[i+j].clone(),w)}
/* disteso sulla barella con lo schienale alzato: gambe verso i piedi della barella, mani raccolte sul petto sotto la coperta */
function disteso(N,t){const h=N.g.gi.bacino.y/.94,Q=nauP_.base(N,0,0,0,Math.PI),r=.003*Math.sin(t*1.25);Q.bacino(0,1.070+r,-.055,-.90,0,0).schiena(.10,0,0,.12,0,0);N.T[12]=.10*Math.sin(t*.23);N.T[13]=.14;N.T[14]=0;
 Q.piede('S',.10,1.035,.80*h,.14,1,.28,.14,-1.0).piede('D',-.10,1.035,.75*h,-.14,1,.28,-.14,-1.0);
 Q.mano('S',.055,1.335,-.215,-.8,.25,.1,0,-.8,-.6,.9,-.45,.2,.9,.9,.5).mano('D',-.05,1.275,-.170,.8,.25,.1,0,-.8,-.6,-.9,-.45,.2,.9,.9,.5);N.gu.set(.25*Math.sin(t*.31),1.62,-1.55)}
/* chi segue a piedi tiene chiusa la coperta sul petto */
const TO_=()=>GENTE.B.torace;
function stretta(P,hh){const TO=TO_();for(const[q,k,y]of[['S',1,.045],['D',-1,-.035]]){fV.set(-.8*k,.34,.22).applyQuaternion(P.mq[TO]).normalize();a2.set(0,-.2,-1).applyQuaternion(P.mq[TO]).normalize();kV.crossVectors(a2,fV).multiplyScalar(k).normalize();
  a1.set(k*.05*hh,y*hh,.195*hh).applyQuaternion(P.mq[TO]).add(P.mp[TO]).addScaledVector(fV,-.085*hh).addScaledVector(a2,-.022);P.mano(q,a1,fV,kV,pV_.set(k*.8,-.7,-.1).applyQuaternion(P.mq[TO]));P.dita(q,.9,.9,.5)}}
/* ── tutti al loro posto lungo la strada ── */
const S0={eli:4.3,ved:4.1,gom:4.6,moto:1.75};
function muovi(dt){barella();const L=s.L,a=s.a,sp=s.sp,e=sstep(L-4.4,L-.5,a),[A,B]=s.gente;
 cammina(A,s.a-1.47,0,dt);presa(A,'S',.20,.81,-.99,[0,-.5,1],[-1,0,0],[.6,-.5,-.8]);presa(A,'D',-.20,.81,-.99,[0,-.5,1],[1,0,0],[-.6,-.5,-.8]);A.fine();
 /* quello davanti cammina di fianco alla testa della barella con una mano sul tubo, dalla parte del mare; sulla passerella, che e' stretta, va avanti da solo.
    Negli ultimi passi si volta verso chi e' disteso e lo guarda, la mano sempre sul tubo: e' cosi' che lo trova la ripresa dell'arrivo, che sta dall'altra parte */
 {const g1=sp>0?sstep(sp-4.2,sp-2.6,a)*(1-sstep(sp+6.0,sp+7.6,a)):0,g2=sp>0?sstep(sp-3.0,sp-1.2,a)*(1-sstep(sp+5.0,sp+6.4,a)):0,gt=sstep(L-1.6,L-.08,a),of=lerp(lerp(.78,1.46,g1),.62,sstep(.4,1,e)),la=.54*(1-g2),ab=a+of;
  if(dt>0&&B.sa!==undefined&&Math.abs(ab-B.sa)>1e-5)B.gy=(B.gy||0)+(clamp(Math.atan2(la-B.sl,Math.max(ab-B.sa,1e-4)),-.9,.9)-(B.gy||0))*(1-Math.exp(-dt*6));B.sa=ab;B.sl=la;
  cammina(B,ab,la,dt,(B.gy||0)-.62*gt);if(gt>0){for(const[b,x,y]of[['vita',.05,-.12],['torace',.07,-.16],['collo',.14,-.20],['testa',.22,-.24]])B.lq[B.i(b)].multiply(q1.setFromEuler(eu.set(x*gt,y*gt,0,'YXZ')));B.fk(0)}
  presa(B,'D',.27,.84,lerp(.74,.50,gt),[-1,-.3,0],[0,0,1],[-.5,-.3,-.8],1-sstep(.84,1.05,of),1);B.fine()}
 if(bar){disteso(bar.n,time);bar.n.risolvi(dt)}
 /* chi segue a piedi: in fila sulla passerella, all'ambulanza si fanno vicini uno di fianco all'altro */
 const e2=sstep(L-3.4,L-.4,a);chi.forEach((d,i)=>{const P=d.n.P;cammina(P,a+lerp(d.of,-(2.45+i*.15),e2),lerp(d.la,i?-.45:.55,e2),dt);stretta(P,P.hh);P.fine()})}
function attendi(m){if(!crea())return;s.m=m;strada(m,0,0);s.a=m==='eli'?7.4:S0[m];s.v=0;s.f=1;s.t=0;for(const P of s.gente){P.g.visible=true;P.pk=0;P.gy=0;P.sa=P.sl=undefined;P.fa=Math.round(P.fa*2-.2)/2+.1}muovi(0)}
/* lo stacco: chi era a bordo adesso e' a terra */
function scambia(u,sa){if(!crea())return;const m=MZ.t==='eli'?'eli':MZ.pic||'ved';s.m=m;let eu=0,ev=0;if(m==='eli')[eu,ev]=PIAZ.loc(ELI.p.x,ELI.p.z);strada(m,eu,ev);sa=[...sa].sort((a,b)=>a.T-b.T);bar=sa[0];chi=sa.slice(1,3);
 for(const d of sa){d.giu=1;const N=d.n;N.P.g.visible=true;N.P.g.scale.setScalar(1);N.cop.visible=true;N.taz.visible=false;N.lod(0);N.P.m.castShadow=true;const c=N.cop.material.userData.u;c.apre.value=1;c.ven.value=d===bar?.10:.22}
 {const N=bar.n;N.cornice(B_,a1.set(0,0,0),q1.identity());N.om=5;N.omM=6;disteso(N,time);N.subito();N.risolvi(0)}
 chi.forEach((d,i)=>{const P=d.n.P;PIAZ.g.add(P.g);P.g.position.set(0,0,0);P.g.quaternion.identity();P.fa=.35+i*.4;P.pk=0;P.vv=0;P.po??=V3();P.hh=d.n.g.gi.bacino.y/.94;d.of=-(1.47+1.3+i*1.12);d.la=i?-.2:.2});
 for(const P of s.gente){P.g.visible=true;P.pk=0;P.gy=0;P.sa=P.sl=undefined;P.fa=Math.round(P.fa*2-.2)/2+.1}s.a=S0[m];s.v=0;s.f=2;s.t=0;s.q=-1;muovi(0);B_.getWorldPosition(su);ce.copy(su);G.centro=ce}
function passo(dt){const u=U;if(!s.f){if(modo==='uscita'&&u&&u.fine===1&&u.salvi&&!u.m_.eser&&PIAZ.pronta&&PIAZ.g.visible&&PIAZ.dist(camera.position.x,camera.position.z)<420)attendi(MZ.t==='eli'?'eli':MZ.pic||'ved');return}
 if(!PIAZ.g.visible)return;s.t+=dt;
 if(s.f===2){const r=s.L-s.a,pe=Math.abs(Math.sin(B_.rotation.x)),vt=s.t<.7?0:Math.min(lerp(1.12,.82,sstep(.06,.2,pe)),Math.sqrt(Math.max(0,r)*1.0)+.03);s.v+=(vt-s.v)*(1-Math.exp(-dt*1.8));s.a=Math.min(s.L,s.a+s.v*dt);if(r<.012){s.a=s.L;s.v=0;s.f=3}}
 if(dt>0&&PIAZ.dist(camera.position.x,camera.position.z)<300)muovi(dt);if(G.centro===ce){B_.getWorldPosition(a1);ce.lerp(a1,1-Math.exp(-dt*2))}}
G.ogni.push(dt=>{try{passo(dt)}catch(e){if(!s.err){s.err=1;console.warn('sbarco',e)}}});
/* ── la ripresa: di fianco al pontile, poi indietro verso il molo mentre il gruppo viene avanti; lo segue fino all'ambulanza ── */
const CAM={ved:[-28.8,5.0,-3.2],gom:[-28.6,4.8,9.5],moto:[-28.6,4.8,13.0]},CAM1=[-29.6,6.3,-11.4],CAM2=[-13.5,2.25,-4.4],CAME=[-8.6,2.3,-8.0],CAM3=[-10.2,2.6,-13.6],sl=V3();
function cam(dt){B_.getWorldPosition(a1);su.lerp(a1,1-Math.exp(-dt*2.4));const q=s.a>s.L-4.4?3:s.m==='eli'?1:s.aT>0&&s.a>s.aT-1.4?2:0,st=q!==s.q;s.q=q;pan.k+=(pan.v-pan.k)*(1-Math.exp(-dt*1.6));camera.up.set(0,1,0);
 if(q===3){/* l'arrivo all'ambulanza, dal piazzale: il sole alle spalle, il porto e il paese dietro; il gruppo arriva da sinistra, l'ambulanza e' a destra.
    La mira segue la barella, lascia posto al foglio dell'esito (a sinistra) e non gira mai oltre il portellone dell'ambulanza */
  punto(s.a+.8,0,a2);if(st)sl.copy(a2);else sl.lerp(a2,1-Math.exp(-dt*2.4));fovT=clamp(2*Math.atan(.93/camera.aspect)*57.3,40,58);
  const th=Math.tan(fovT*Math.PI/360)*camera.aspect,du=CAM3[0]-sl.x,dv=CAM3[2]-sl.z,d=Math.hypot(du,dv),c=Math.min(Math.atan2(dv,du)-Math.atan(th*pan.k),.628-Math.atan(th));
  camP.copy(PIAZ.mondo(CAM3[0],PIAZ.y+CAM3[1],CAM3[2]));camT.copy(PIAZ.mondo(CAM3[0]-d*Math.cos(c),sl.y+1.15,CAM3[2]-d*Math.sin(c)));if(st)camera.fov=fovT;return}
 if(q===1)camP.copy(PIAZ.mondo(CAME[0],PIAZ.y+CAME[1],CAME[2]));else if(q===2)camP.copy(PIAZ.mondo(CAM2[0],PIAZ.y+CAM2[1],CAM2[2]));
 else{const c=CAM[s.m],k=sstep(S0[s.m]+.6,s.sp-1.2,s.a);camP.copy(PIAZ.mondo(lerp(c[0],CAM1[0],k),lerp(c[1],CAM1[1],k),lerp(c[2],CAM1[2],k)))}
 camT.copy(su);camT.y+=.95;const d=camP.distanceTo(camT);fovT=clamp(2*Math.atan(3.0/d)*57.3,12,40);if(st)camera.fov=fovT;inquadra()}
/* ── i tempi: arrivo, stacco, il gruppo che parte, poi il foglio dell'esito mentre la scena continua. Invio salta ── */
const aspetta=ms=>s.sal?Promise.resolve():new Promise(r=>{const t=setTimeout(f,ms);function f(){clearTimeout(t);att=null;r()}att=f});
G.tasti.push(e=>{if(!att)return false;if(/^(Enter|NumpadEnter|Space|Escape)$/.test(e.code)){if(!e.repeat){s.sal=1;att()}e.preventDefault();return true}return false});
async function via(u){const sa=DIS.l.filter(d=>d.st==='bordo'&&d.n),ok=sa.length>0&&!u.m_.eser&&PIAZ.pronta&&PIAZ.g.visible&&crea();
 if(!ok||calm){await attesa(calm?900:3000);if(U!==u||modo!=='uscita')return;if(ok)try{scambia(u,sa)}catch(e){console.warn('sbarco',e)}esito();return}
 s.sal=0;await aspetta(3400);if(U!==u||modo!=='uscita')return;await buio(1);if(U!==u||modo!=='uscita'){buio(0);return}
 try{if(MZ.t!=='eli'&&u.moor)metti(u.moor.x,u.moor.z,u.moor.a);scambia(u,sa);G.cam=cam;cam(0);su.copy(a1);cam(0);camera.fov=fovT}catch(e){console.warn('sbarco',e)}await quadri(2);await buio(0);if(U!==u||modo!=='uscita')return;if(!s.sal)say('Invio: salta','',2.4);await aspetta(7200);if(U===u&&modo==='uscita')esito()}
function zero(){if(att){s.sal=1;att()}s.f=0;if(G.centro===ce)G.centro=null;if(!s.gente)return;for(const P of s.gente)P.g.visible=false;B_.position.set(J.brl[0],J.brl[1],J.brl[2]);B_.rotation.set(0,Math.PI,0,'YXZ');
 for(const d of[bar,...chi])if(d){const g=d.n.P.g;scene.add(g);g.position.set(0,0,0);g.quaternion.identity();g.visible=false;d.giu=0}bar=null;chi=[]}
Object.assign(s,{via,zero,cam,scambia,attendi,chi:()=>[bar,...chi]});return s})();
G.dev={...G.dev,SBARCO};
