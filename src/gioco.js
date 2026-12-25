/* ───────── Il gioco di partenza ─────────
   Una partita intera ma piccola, fatta per essere ampliata: porto, chiamata, uscita, ricerca, zattera, rientro, esito.
   Serve anche da esempio: qui si vede come si governa il motore (S meteo e comandi, B barca, G ganci, SEA mare), come si cambia scena, come si scrive a schermo ───────── */
const mig=n=>String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g,'.');
/* salvataggio: chiave GK (index.src.html). Il gioco di pesca sta sullo stesso dominio con un'altra chiave: non usare mai la sua */
const PG={n:0,salvati:0,hull:100,mod:0,mondo:0,mare:1,vib:true,persi:[]};
try{Object.assign(PG,JSON.parse(localStorage[GK]||'{}'))}catch(e){}
const salva=()=>{try{localStorage[GK]=JSON.stringify(PG)}catch(e){}};
PG.mod=PICC.on?3:MODB.v;
/* quanto e' cattiva l'uscita: tempesta massima, secondi per arrivarci, ora */
const MARI_=[{n:'Mare grosso',t:.42,T:150,tod:'day',d:'Di giorno, onde fino a quattro metri. Per prendere la mano.'},
 {n:'Tempesta',t:.68,T:130,tod:'dusk',d:'Al crepuscolo, pioggia e onde di sette metri.'},
 {n:'Notte di burrasca',t:.92,T:110,tod:'night',d:'Al buio, onde anomale e vento a cinquanta nodi. Si vede solo quello che illumini.'}];
const RADAR_M=400;                       // fondo scala del radar, in metri
let modo='',U=null,occupato=0;           // modo: '' titolo, 'porto', 'uscita', 'esito', 'libero'. U: l'uscita in corso, null in porto. occupato: cambio di scena in corso
const mol=k=>{let p=1;for(const f of G.mol)p*=f(k)??1;return p};   // moltiplicatori comuni: G.mol.push(nome=>numero)
const attesa=ms=>new Promise(r=>setTimeout(r,ms)),quadri=n=>new Promise(r=>{const f=()=>--n<0?r():requestAnimationFrame(f);f()});
const vib=p=>{if(PG.vib)try{navigator.vibrate?.(p)}catch(e){}};
const tx=(e,v)=>{if(typeof e==='string')e=$(e);if(e.textContent!==v)e.textContent=v};
const mk=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e};
const met=d=>(d<1000?Math.round(d/10)*10:Math.round(d/50)*50)+' m';

/* la nave di partenza e' il peschereccio grande: qui gli si tolgono gli attrezzi da pesca e gli si montano radar e fari migliori. Nomi dei pezzi: vedi GUIDA_TECNICA.md */
const DA_PESCA=['muc','tamN','tam','tenda','divP','divM','cas0','cas1','cas2','cesta','telo','bid0','bid1'];
const vesti=()=>{monta({mot:0,sca:0,sti:0,rad:2,far:2});for(const n of DA_PESCA)if(PZ.id(n))PZ.via.add(n);filtra()};
G.su('barca',vesti);vesti();

/* ── Avvisi in alto: say(testo, tipo '' | 'male' | 'bene' | 'sos', secondi) ── */
const PRI={male:2,sos:2,bene:1};let msgT=0,msgP=0,rosso=0;
function say(t,k='',d=3){const p=PRI[k]||0;if(msgT>0&&p<msgP)return;msgP=p;msgT=d;const e=$('msg');e.textContent=t;e.className='hud gio on '+k}
const zitto=()=>{msgT=0;msgP=0;$('msg').className='hud gio'};
async function buio(v,t=''){const e=$('fade');e.textContent=t;e.classList.toggle('on',!!v);await attesa(calm?40:v?430:300)}
/* cambia modo e mostra il pannello giusto */
const cls=m=>{modo=m;const c=document.body.classList;c.toggle('gioco',m==='uscita');c.toggle('inporto',m==='porto'||m==='esito');c.remove('fermo');for(const p of['porto','esito','pausa'])$(p).hidden=p!==m;G.menu=m==='porto'||m==='esito';if(G.menu)for(const k in keys)keys[k]=0;pan.v=misura();pan.hud=null};
const pan={v:0,k:0},misura=()=>innerWidth<innerHeight||modo!=='porto'&&modo!=='esito'?0:$(modo).offsetWidth/innerWidth;addEventListener('resize',()=>{pan.v=misura();pan.hud=null});
/* il pannello copre un lato: la camera ruota quanto basta perche' il soggetto stia nella parte libera */
function inquadra(base=0){const a=Math.atan(Math.tan(fovT*Math.PI/360)*camera.aspect*pan.k)-(innerWidth<innerHeight?0:base),s=Math.sin(a),c=Math.cos(a),x=camT.x-camP.x,z=camT.z-camP.z;camT.x=camP.x+x*c+z*s;camT.z=camP.z-x*s+z*c}

/* ── Porto ──
   Coordinate del porto: X lungo la banchina, Z verso il largo, acqua a y=0. HB(X,Z,y) le porta nel mondo, toH(x,z) torna indietro */
const PRUA=Math.atan2(seaD.x,seaD.y),MOORG={x:0,z:-33.5,a:PRUA},MOORP={x:9,z:-43.35,a:PRUA+Math.PI/2},MOOR={...(PICC.on?MOORP:MOORG)};
function ormeggio(dt,m,vm=2.2){const w=HB(m.x,m.z);let x=(w.x-B.p.x)*.4,z=(w.z-B.p.z)*.4;const l=Math.hypot(x,z);if(l>vm){x*=vm/l;z*=vm/l}const k=1-Math.exp(-dt*1.7);B.v.x+=(x-B.v.x)*k;B.v.z+=(z-B.v.z)*k;t1.set(0,0,1).applyQuaternion(B.q);let e=m.a-Math.atan2(t1.x,t1.z);e=Math.atan2(Math.sin(e),Math.cos(e));B.w.y+=(clamp(e*.6,-.35,.35)-B.w.y)*k}
/* mette la barca in un punto del porto, con prua a e velocita' v */
function metti(X,Z,a,v=0){const w=HB(X,Z);B.p.set(w.x,B.p.y,w.z);B.q.setFromAxisAngle(V3(0,1,0),a);B.v.set(Math.sin(a)*v,0,Math.cos(a)*v);B.w.set(0,0,0);B.slam=B.hit=0;B.rud=S.rud=0;B.hd=a}
/* cambio di scena a schermo nero: tempo, mare e cielo si assestano di colpo */
function scatto(n=26){weather(0,1);if(!cfg.sea){domeInit();envUpdate()}for(let i=0;i<n;i++){time+=.05;uT.value=time;stepOcean(.05)}setProbes();readProbe(true);pV.fill(0);B.p.y=pts.reduce((a,p,i)=>a+pH[i]*p.k,0)-.35;B.v.y=0;camInit=0;camera.fov=fovT;wet=0;gHold=60;gN=gBad=gSum=0}
/* riprese lente del porto dietro al menu: [da, a, guarda da, guarda a] in coordinate del porto */
const RIPRESE=[[[31,5.2,2],[34,6.4,-8],[-25,9,-52],[-20,8,-52]],[[22,6.5,92],[8,9,80],[-24,27,-70],[-22,25,-70]],[[-196,8,96],[-172,13,100],[-122,30,-24],[-104,30,-34]],[[-52,17,64],[-38,15,70],[-48,15,-46],[-40,14,-50]]];let ripT=0;
function camPorto(dt){ripT+=dt;const D=22,i=Math.floor(ripT/D)%RIPRESE.length,k=(ripT%D)/D,[a,b,c,d]=RIPRESE[i],f=(p,q)=>HB(lerp(p[0],q[0],k),lerp(p[2],q[2],k),lerp(p[1],q[1],k));camP.copy(f(a,b));camT.copy(f(c,d));fovT=46;pan.k=pan.v;inquadra(.276);camera.up.set(0,1,0);const fl=Math.max(waterAt(21),waterAt(22))+1;if(camP.y<fl)camP.y=fl}
let gabT=3;
function portoStep(dt){S.thr=S.rud=0;portStep(dt);ormeggio(dt,MOOR);if((gabT-=dt)<0){gabT=rnd(11,4);SU.gabbiano()}}
/* stato pulito prima di ogni scena */
function entra(){G.di('entra');G.pes=1;G.att='';G.verr=null;G.centro=null;G.free??={storm:S.storm,rain:S.rain,tod:S.tod,cam:S.cam};G.on=1;G.ld=G.drag=G.shake=G.tz=0;G.pause=0;S.cam=0;turn=0;G.tim=1;raft.visible=false;SEA.rw.value.z=0;CORPI.tutti();RELITTO=null}
/* 0 nave, 3 barchetta: i due scafi pronti nel pacchetto */
function barca(v){PG.mod=v;PIC.vesti(v===3?1:0);if(v!==3)vesti();Object.assign(MOOR,v===3?MOORP:MOORG);document.body.classList.toggle('picc',v===3)}
async function alPorto(){if(occupato)return;occupato=1;await buio(1,PORT?.ready?'':'Preparo il porto…');if(!started)begin();
 try{await loadPort()}catch(e){occupato=0;$('intro').classList.remove('off');document.body.classList.add('pre');started=false;$('go').textContent='Riprova';document.querySelector('#intro p').textContent='Il porto non si è caricato. Controlla la connessione e riprova, oppure esci in mare libero.';await buio(0);return}
 U=null;entra();G.en=1;G.lamp=1;S.storm=.07;S.rain=0;S.tod=MND.ora||'sunset';G.y0=.55;G.p0=.075;G.d0=25;G.near=0;thrS(0);portOn(1);barca(PG.mod);if(PG.persi.length)moRimonta();PG.hull=100;metti(MOOR.x,MOOR.z,MOOR.a);G.step=portoStep;G.cam=camPorto;ripT=0;stormi.zero();stormi.porto(mobile?12:20);buoyM.visible=false;
 G.bosco(0);cls('porto');G.di('porto');scheda();scatto();await quadri(3);await buio(0);occupato=0}
const toW=(X,Z)=>{const w=HB(X,Z);return[w.x,w.z]};
function scheda(){tx('cN',String(PG.n));tx('cS',String(PG.salvati));const b=$('mari'),pic=PG.mod===3;b.textContent='';MARI_.forEach((m,i)=>{const a=mk('button','zona');a.setAttribute('aria-pressed',PG.mare===i);a.append(mk('b','',m.n),mk('span','',m.d));a.onclick=()=>{PG.mare=i;salva();scheda()};b.append(a)});
 for(const[id,v]of[['bNave',0],['bPic',3]]){$(id).setAttribute('aria-pressed',PG.mod===v);$(id).onclick=()=>{if(occupato||PG.mod===v)return;salva();barca(v);metti(MOOR.x,MOOR.z,MOOR.a);salva();scheda()}}
 $('salpa').disabled=pic;tx('avv',pic?'Con la barchetta per ora si va solo in mare libero: il recupero dei naufraghi è pronto soltanto sulla nave.':'Una zattera con tre persone, da qualche parte al largo. Il punto è approssimativo: cerca il razzo e la luce, avvicinati piano da sottovento e fermati a venti metri.')}

/* ── Uscita ── */
let RELITTO=null;                        // la barca in avaria accanto alla zattera: un corpo galleggiante con la sua fisica (corpi.js)
async function salpa(){if(occupato)return;occupato=1;await buio(1);await Promise.race([Promise.all([loadGente(),loadNau(),...(G.prima||[]).map(f=>f())]).catch(e=>console.warn(e)),attesa(15000)]);
 const m=MARI_[PG.mare]||MARI_[1],r=Math.random,a=seaA+(r()-.5)*.9,d=430+r()*120;
 const u=U={m,t:0,r,nome:'Zona delle ricerche',raggio:130,fondo:70,cx:Math.cos(a)*d,cz:Math.sin(a)*d,X:0,Z:0,dP:0,far:0,fine:0,hull:100,ferite:0,salvi:0,bene:0,tu:0,ts:0,tr:0,onda:{on:0,t:16},sos:{s:0,t:1,x:0,z:0,d:0,k:0,left:420}};
 // il punto vero sta dentro il cerchio, spostato: quello segnato sulla carta e' solo una stima
 {const b=r()*6.2832,q=u.raggio*(.35+.5*r());u.sos.x=u.cx+Math.cos(b)*q;u.sos.z=u.cz+Math.sin(b)*q}
 entra();S.storm=.13;S.rain=0;S.tod=m.tod==='night'?'dusk':'day';G.y0=.07;G.p0=.13;G.d0=27;G.near=1;G.en=1.15;G.st=.35;G.sm=0;G.lamp=1.8;O.yaw=G.y0;O.pit=G.p0;O.dist=G.d0;prevSky=null;
 portOn(1);buoyM.visible=false;metti(0,-14,PRUA,2.4);S.lights=true;thrS(.6);stormi.zero();stormi.porto(mobile?8:14);
 G.di('prepara',u);G.step=uscitaStep;G.cam=null;ui();cls('uscita');G.di('salpa',u);hT=0;zitto();document.activeElement?.blur?.();
 // tre fotogrammi con tutto visibile, cosi' la scheda grafica prepara i programmi prima di partire
 raft.visible=true;G.di('scalda',1);scatto(26);G.pause=0;if(mobile)await compila();await quadri(3);raft.visible=false;G.di('scalda',0);
 await buio(0);occupato=0;say(mobile?'Leva a sinistra: motore. Ruota a destra: timone.':'W e S motore, A e D timone, C camera, L fari, Esc pausa','',6)}
/* la barca che affonda vicino alla zattera, sopravvento */
function relitto(s){if(!FLOTTA.pronta)return;const c=RELITTO=CORPI.barca('pesca',{t:'corallo',n:0,gr:['cose','rete'],vetri:.25,acqua:.55,sb:.20,ap:.03});if(!c)return;c.metti(s.x-windD.x*34,s.z-windD.y*34,windA+1.2)}
function relittoStep(dt){const c=RELITTO;if(!c)return;c.acqua=Math.min(1.25,c.acqua+dt*(U.sos.s===1?.0012:.012));if(c.giu)return;
 // fumo nero dal motore
 if(c.dist<420&&Math.random()<dt*16){const p=c.mondo(V3(rnd(.6,-.6),2.6,rnd(-1.6,-2.6)));emit(p.x,p.y,p.z,c.v.x+uWind.value.x*.12+rnd(.5,-.5),rnd(2.4,1.4),c.v.z+uWind.value.z*.12+rnd(.5,-.5),rnd(4.5,2.5),.42)}}
/* danni: allo zero arriva il rimorchio */
function danno(x){x*=mol('danno');U.hull=Math.max(0,U.hull-x);U.ferite+=x;G.di('danno',x);rosso=Math.min(1,rosso+.25+x*.04);if(U.hull<=0&&U.fine<2)finita(1)}
function schizzi(x,z,dx,dz,n,f){for(let i=0;i<n*(mobile?.45:1);i++){const dr=Math.random()<.6;emit(x+rnd(5,-5),B.p.y+rnd(2.5,.3),z+rnd(5,-5),dx*rnd(8,1)*f+rnd(2,-2),rnd(12,3)*f,dz*rnd(8,1)*f+rnd(2,-2),rnd(2,.8),dr)}}
/* moli e scogli: shoreD(X,Z) e' la distanza dalla terra in coordinate del porto */
function urti(dt){U.tu-=dt;if(U.Z>Math.max(120,...ISOLE.map(i=>i[1]+i[2]+14)))return;for(const l of PICC.on?[2.9,1,-1,-3]:[9.5,4,-3,-10]){t2.set(0,0,l).applyQuaternion(B.q).add(B.p);const[a,b]=toH(t2.x,t2.z),d=shoreD(a,b)-(PICC.on?.85:1.7);if(d>0)continue;const e=.6,gx=shoreD(a+e,b)-shoreD(a-e,b),gz=shoreD(a,b+e)-shoreD(a,b-e),m=Math.hypot(gx,gz)||1;spinta(d,gx/m,gz/m)}}
function spinta(d,X,Z){const nx=X*seaD.y+Z*seaD.x,nz=-X*seaD.x+Z*seaD.y,vn=B.v.x*nx+B.v.z*nz;B.p.x-=nx*d;B.p.z-=nz*d;if(vn>=0)return;
 B.v.x-=nx*vn*1.3;B.v.z-=nz*vn*1.3;const rx=t2.x-B.p.x,rz=t2.z-B.p.z;B.w.y+=clamp((rz*nx-rx*nz)*-vn*.012,-.25,.25);if(vn<-.9&&U.tu<=0&&U.fine<2){U.tu=1.2;danno((-vn-.6)*3.6);G.shake=.6;vib([140,40,90]);SU.urto(-vn*.3);say('Urto: rallenta vicino agli scogli','male',2.6)}}
/* colpi di prua e sbandate */
function colpi(dt){U.ts-=dt;U.tr-=dt;if(B.hit>.45&&U.ts<=0&&!U.fine){U.ts=1.3;danno((B.hit-.35)*2.6);vib(40)}const a=Math.abs(Math.asin(clamp(t1.set(1,0,0).applyQuaternion(B.q).y,-1,1)))*57.3;if(a>31&&U.tr<=0&&!U.fine){U.tr=3;danno(1.5);say('Sbandata: metti la prua al mare','male',2.4)}}
/* Onda anomala: nasce sopravvento e corre a 15 m/s. SEA.rw = (direzione x, z, altezza, 0); SEA.rx = (x, z del fronte, larghezza, lunghezza). Di prua non fa danni */
function anomala(dt){const R_=U.onda,w=SEA.rw.value,x=SEA.rx.value;if(!R_.on){w.z=0;if(U.fine||U.dP<210||cur<.45)return;R_.t-=dt;if(R_.t>0)return;const a=windA+(U.r()*2-1)*1.25,av=7*mol('avviso');R_.on=1;R_.dx=Math.cos(a);R_.dz=Math.sin(a);R_.a=lerp(1.7,5,sstep(.25,.95,cur));const s=(15-(B.v.x*R_.dx+B.v.z*R_.dz))*av;R_.x=B.p.x-R_.dx*s;R_.z=B.p.z-R_.dz*s;R_.k=0;R_.hit=0;x.z=95;x.w=lerp(8,10.5,cur);say('Onda anomala: prua verso l\'arco rosso','male',3.2);G.di('onda',R_);SU.allarme();vib([120,80,120])}
 R_.x+=R_.dx*15*dt;R_.z+=R_.dz*15*dt;R_.k=Math.min(1,R_.k+dt*.7);const s=(B.p.x-R_.x)*R_.dx+(B.p.z-R_.z)*R_.dz;x.x=R_.x;x.y=R_.z;w.set(R_.dx,R_.dz,R_.a*R_.k*clamp(1+(s+60)/65,0,1)*sstep(90,200,U.dP),0);R_.eta=s/Math.max(4,15-(B.v.x*R_.dx+B.v.z*R_.dz));if(!R_.hit&&s<3.5){R_.hit=1;colpo(R_)}if(s<-125){R_.on=0;w.z=0;R_.t=lerp(40,22,sstep(.3,.95,cur))*(.8+.4*U.r())/mol('onda')}}
const verso=R_=>{t1.set(0,0,1).applyQuaternion(B.q);const l=Math.hypot(t1.x,t1.z)||1;return-(t1.x*R_.dx+t1.z*R_.dz)/l};   // 1 = la prende di prua
function colpo(R_){const c=verso(R_),s=R_.a/5,h=sstep(.25,.95,cur);G.shake=.25+.5*s;schizzi(B.p.x-R_.dx*4,B.p.z-R_.dz*4,R_.dx,R_.dz,Math.round(120+260*s),.5+.6*s);wet=Math.min(1.1,wet+.5*s);G.di('colpo',R_,c,s,h);
 if(c>.68){U.bene++;say('Presa di prua: nessun danno','bene',2);vib(60);return}if(c<-.88){B.v.x+=R_.dx*2.2;B.v.z+=R_.dz*2.2;say('Onda in poppa: tieni il timone','',2);vib(60);return}
 const g=1-.4*Math.abs(c);B.w.x+=R_.dz*.38*s*g;B.w.z-=R_.dx*.38*s*g;danno(lerp(7,23,h)*g);say('Onda al traverso: scafo danneggiato','male',3);vib([90,50,180])}
/* Soccorso: s.s 0 da chiamare, 1 zattera in mare, 2 salvi a bordo, 3 persi di vista. Il recupero animato (cima, scaletta, coperte) e' nauStep() in naufraghi.js, che scrive s.x s.z s.d s.k */
function soccorso(dt){const s=U.sos;if(s.s===0){if(U.t<s.t||U.dP<150)return;s.s=1;raft.visible=true;G.di('sos',s);relitto(s);SU.sos();vib([200,100,200]);say('Chiamata di soccorso: tre persone in zattera, punto approssimativo sul radar','sos',6);return}
 if(s.s!==1)return;if((s.d??99)>55||s.left>8)s.left-=dt;if(s.d<260&&!s.vista){s.vista=1;say('Zattera in vista','sos',3)}
 if(s.k>=1){s.s=2;U.salvi=3;G.di('salvi',3);SU.ok();vib([60,40,60]);say('Tre persone in salvo a bordo: rientra in porto','bene',5)}else if(s.left<=0){s.s=3;say('Li ha raccolti un\'altra unità: rientra','',5)}}
/* un fotogramma di uscita */
function uscitaStep(dt){portStep(dt);const u=U,T_=u.m.T;[u.X,u.Z]=toH(B.p.x,B.p.z);u.dP=Math.hypot(u.X,u.Z);u.far=Math.max(u.far,u.dP);G.shake*=Math.exp(-dt*1.6);
 if(u.fine<2){u.t+=dt;const k=sstep(.10*T_,T_,u.t);if(!u.fine){u.sT=lerp(.13,u.m.t,k);u.rT=Math.max(0,k*1.25-.25)*u.m.t}
  // vicino alla costa il mare e' riparato e il cielo si apre con calma
  {const rt=u.fine?1:u.far>240?1-sstep(140,Math.min(u.far*.86,430),u.dP):0;u.rie=clamp((u.rie||0)+clamp(rt-(u.rie||0),-.05*dt,.03*dt),0,1);const e=u.rie;S.storm=lerp(u.sT,.07,sstep(0,1,e));S.rain=u.rT*(1-sstep(.05,.7,e));if(e>.5&&!u.sera)u.sera=1;else if(e<.3)u.sera=0;S.tod=u.sera?'sunset':u.m.tod==='night'?(u.t<.45*T_?'dusk':'night'):u.m.tod==='dusk'?(u.t<.45*T_?'day':'dusk'):'day'}
  urti(dt);colpi(dt);if(U.fine<2){anomala(dt);soccorso(dt);relittoStep(dt)}}else if(u.moor)ormeggio(dt,u.moor);
 if(U!==u)return;
 if(!u.fine&&u.far>240&&u.Z<140&&u.dP<165){u.fine=1;u.onda.on=0;say('Sei al riparo: il mare si calma e il cielo si apre','bene',5)}else if(u.fine===1&&u.dP>250)u.fine=0;
 if(u.fine===1&&Math.hypot(u.X-MOOR.x,u.Z-MOOR.z)<34&&Math.abs(B.spd)<3.3)attracca();
 // la camera torna dietro la barca quando si lascia il mouse
 if(ptr.size)u.gu=0;else if((u.gu=(u.gu??9)+dt)>2.4){const k=1-Math.exp(-dt*1.5);O.yaw+=(G.y0-O.yaw)*k;O.pit+=(G.p0-O.pit)*k}
 hud(dt)}
const arrivo={t:0,p:null,q:null};
function camArrivo(dt){arrivo.t+=dt;const k=sstep(0,4.5,arrivo.t),g=Math.min(1,arrivo.t*.03);pan.k+=(pan.v-pan.k)*(1-Math.exp(-dt*1.6));fovT=46;camP.copy(HB(lerp(27,31,g),lerp(-5,-10,g),5.4));camT.copy(HB(-2,-35,4.4));inquadra();camP.lerp(arrivo.p,1-k);camT.lerp(arrivo.q,1-k);if(camP.y<3.6)camP.y=3.6;camera.up.set(0,1,0)}
function attracca(){const u=U;u.fine=2;G.di('attracca',u);thrS(0);S.rud=0;t1.set(0,0,1).applyQuaternion(B.q);const d=Math.cos(Math.atan2(t1.x,t1.z)-PRUA);u.moor={x:0,z:-31,a:d>0?PRUA:PRUA+Math.PI};SU.campana();say('Ormeggiati','bene',2.4);arrivo.t=0;arrivo.p=camera.position.clone();arrivo.q=camT.clone();G.cam=camArrivo;pan.k=0;setTimeout(()=>{if(U===u)esito()},calm?900:2600)}
/* fine prima del tempo: a rimorchio (scafo a zero) o abbandono dalla pausa */
async function finita(rim){const u=U;if(occupato||!u||u.fine>2)return;u.fine=3;u.rim=rim;occupato=1;G.pause=0;AC?.resume();if(rim){say('Scafo allagato: arriva il rimorchiatore','male',4);SU.allarme();await attesa(2600)}await buio(1);entra();S.storm=.07;S.rain=0;S.tod='sunset';thrS(0);metti(0,-31,PRUA+Math.PI);u.moor={x:0,z:-31,a:PRUA+Math.PI};arrivo.t=9;pan.v=pan.k=.375;arrivo.p=V3();arrivo.q=V3();G.cam=camArrivo;scatto();esito();await quadri(2);await buio(0);occupato=0}
function esito(){const u=U,L=$('eL'),riga=(a,b,c)=>{const l=mk('li',c||'');l.append(mk('span','',a),mk('span','',b));L.append(l)},min=Math.floor(u.t/60),sec=String(Math.floor(u.t%60)).padStart(2,'0');L.textContent='';cls('esito');zitto();
 tx('eT',u.rim?'Rimorchiati in porto':u.fine===3?'Uscita interrotta':u.salvi?'Tutti in salvo':'Rientro senza naufraghi');tx('eP',u.salvi?'Tre persone scendono a terra avvolte nelle coperte.':'La ricerca continua con le altre unità.');
 riga('Persone salvate',String(u.salvi),'tot');riga('Durata',`${min}:${sec}`);riga('Mare',u.m.n);riga('Onde anomale prese di prua',String(u.bene));riga('Danni allo scafo',Math.round(u.ferite)+'%');
 PG.n++;PG.salvati+=u.salvi;salva();if(u.salvi)SU.cassa();$('eOk').focus({preventScroll:true})}

/* ── Strumenti a schermo ── */
const rCv=$('rad').getContext('2d');let hT=0,rT=0;
/* radar: G.radar.push((punto,g,pr,k,c,r)=>{}) per aggiungere segni; punto(x,z,colore,(a,b)=>disegna) mette da solo la freccia al bordo se il bersaglio e' fuori scala */
function radarDis(){const c=150,r=146,g=rCv,rg=RADAR_M,k=r/rg,h=B.hd||0,sn=Math.sin(h),cs=Math.cos(h),pr=(x,z)=>{const a=x-B.p.x,b=z-B.p.z;return[c+(b*sn-a*cs)*k,c-(a*sn+b*cs)*k]},w=(X,Z)=>pr(...toW(X,Z));g.clearRect(0,0,300,300);g.save();g.beginPath();g.arc(c,c,r,0,6.3);g.fillStyle='rgba(6,20,22,.86)';g.fill();g.clip();g.strokeStyle='rgba(150,200,190,.25)';g.lineWidth=2;for(const q of[.34,.67]){g.beginPath();g.arc(c,c,r*q,0,6.3);g.stroke()}
 if(U.Z<rg*1.1+130){g.fillStyle='rgba(110,180,150,.55)';g.beginPath();for(let i=-16;i<=16;i++){const X=U.X+i*rg/11;g.lineTo(...w(X,coastZ(X)))}g.lineTo(...w(U.X+rg*1.6,-1200));g.lineTo(...w(U.X-rg*1.6,-1200));g.fill();g.strokeStyle='rgba(120,190,160,.8)';g.lineCap='round';g.lineWidth=Math.max(4,12*k);for(const s of SEGS){g.beginPath();g.moveTo(...w(s[0],s[1]));g.lineTo(...w(s[2],s[3]));g.stroke()}}
 const sw=time*2.6%6.2832;if(g.createConicGradient){const q=g.createConicGradient(sw-1.6,c,c);q.addColorStop(0,'rgba(140,230,190,0)');q.addColorStop(.25,'rgba(140,230,190,.30)');q.addColorStop(.2501,'rgba(140,230,190,0)');q.addColorStop(1,'rgba(140,230,190,0)');g.fillStyle=q;g.fillRect(0,0,300,300)}
 const punto=(x,z,col,dis)=>{const[a,b]=pr(x,z),d=Math.hypot(a-c,b-c);g.fillStyle=col;if(d>r-10){const q=Math.atan2(b-c,a-c);g.save();g.translate(c+Math.cos(q)*(r-3),c+Math.sin(q)*(r-3));g.rotate(q);g.beginPath();g.moveTo(0,0);g.lineTo(-15,-9);g.lineTo(-15,9);g.fill();g.restore()}else dis(a,b)},pallino=n=>(a,b)=>{g.beginPath();g.arc(a,b,n,0,6.3);g.fill()};
 if(U.sos.s<2){const[a,b]=pr(U.cx,U.cz);g.strokeStyle='#ff9a4d';g.lineWidth=2.5;g.setLineDash([9,7]);g.beginPath();g.arc(a,b,U.raggio*k,0,6.3);g.stroke();g.setLineDash([]);if(Math.hypot(a-c,b-c)>r+U.raggio*k-14)punto(U.cx,U.cz,'#ff9a4d',()=>{})}
 punto(...toW(0,40),'#fff',pallino(5));if(U.sos.s===1&&U.sos.vista&&time%.8<.5)punto(U.sos.x,U.sos.z,'#ff8a3a',pallino(9));for(const q of CORPI.lista)if(!q.giu&&q.L>3)punto(q.p.x,q.p.z,'#d9ec6a',(a,b)=>g.fillRect(a-5,b-3,10,6));
 for(const f of G.radar)f(punto,g,pr,k,c,r);
 const R_=U.onda;if(R_.on&&!R_.hit){const p=pr(R_.x-R_.dz*80,R_.z+R_.dx*80),q=pr(R_.x+R_.dz*80,R_.z-R_.dx*80);g.strokeStyle='#ff5a3c';g.lineWidth=8;g.lineCap='round';g.beginPath();g.moveTo(...p);g.lineTo(...q);g.stroke()}
 g.fillStyle='#fff';g.beginPath();g.moveTo(c,c-13);g.lineTo(c+8,c+9);g.lineTo(c-8,c+9);g.fill();g.restore();g.strokeStyle='rgba(190,215,210,.5)';g.lineWidth=3;g.beginPath();g.arc(c,c,r+1,0,6.3);g.stroke()}
/* cartelli sul mare: segna(elemento,x,y,z,testo) lo tiene sul punto del mondo, o al bordo con una freccia se e' fuori vista; testo vuoto = nascosto. Non si coprono fra loro */
const vP=V3(),dC=V3(),sgn={};
function segna(el,x,y,z,t){el.hidden=!t;const io=sgn[el.id]||=[0,0,0,''];io[2]=0;if(!t)return;const W0=innerWidth,H0=innerHeight,ax=x-camera.position.x,az=z-camera.position.z;camera.getWorldDirection(dC);const l=Math.hypot(dC.x,dC.z)||1,fx=dC.x/l,fz=dC.z/l,re=Math.atan2(az*fx-ax*fz,ax*fx+az*fz),hf=Math.atan(Math.tan(camera.fov*Math.PI/360)*camera.aspect)*.94;tx(el.firstChild,t);let X,Y,c='';
 if(Math.abs(re)<hf){vP.set(x,y,z).project(camera);X=(vP.x*.5+.5)*W0;Y=clamp((.5-vP.y*.5)*H0,H0*.24,H0*.72);const L=pan.hud||=[$('gst').getBoundingClientRect(),$('rad').getBoundingClientRect()];if(X<L[0].right+62&&Y<L[0].bottom+30)Y=L[0].bottom+30;if(X>L[1].left-62&&Y<L[1].bottom+30)Y=L[1].bottom+30}else{c=re>0?' dx':' sx';X=re>0?W0-14:14;Y=H0*.53}
 io[3]=c;for(let g=0;g<2;g++)for(const k in sgn){const o=sgn[k];if(o!==io&&o[2]&&Math.abs(o[1]-Y)<22&&(c||o[3]?o[3]===c:Math.abs(o[0]-X)<150))Y=o[1]+24}io[0]=X;io[1]=Y;io[2]=1;el.className='hud gio mk'+c;el.style.transform=`translate(${X.toFixed(1)}px,${Y.toFixed(1)}px)`}
const segnaX=(id,col,x,y,z,t)=>{let e=$(id);if(!e){if(!t)return;e=mk('div','hud gio mk');e.id=id;e.hidden=true;e.style.color=col;e.append(mk('b'));$('mkA').after(e)}segna(e,x,y,z,t)};
const MARE=s=>{const n=BF.find(b=>Math.max(s,.13)<=b[0])[1];return s>.5?n[0].toUpperCase()+n.slice(1):'Mare '+n};
/* riga dell'obiettivo: G.mete.push(u=>testo) passa davanti */
function meta(){const u=U,s=u.sos;if(u.fine>1)return'';for(const f of G.mete){const t=f(u);if(t)return t}if(u.fine)return u.Z>66?'Entra fra i due fanali: verde a destra, rosso a sinistra':Math.abs(B.spd)>3.2?'Rallenta sotto i 6 nodi per ormeggiare':'Accosta alla banchina';
 if(s.s===0)return'Esci dal porto fra i due fanali';if(s.s===1)return s.vista?(s.d<60?'Fermati accanto alla zattera, sotto i 5 nodi':'Raggiungi la zattera'):Math.hypot(B.p.x-u.cx,B.p.z-u.cz)>u.raggio+40?'Vai nella zona delle ricerche':'Cerca il razzo rosso e la luce della zattera';return'Rientra in porto'}
function hud(dt){const u=U,s=u.sos;if(msgT>0&&(msgT-=dt)<=0){msgP=0;$('msg').classList.remove('on')}rosso=Math.max(0,rosso-dt*1.1);$('rosso').style.opacity=calm?rosso*.4:rosso;if((rT-=dt)<0){rT=.05;radarDis()}
 {const R_=u.onda,on=R_.on&&!R_.hit&&u.fine<2,e=$('onda');e.classList.toggle('on',!!on);if(on){const ok=verso(R_)>.68;t1.set(0,0,1).applyQuaternion(B.q);const a=Math.atan2(t1.x,t1.z),w=Math.atan2(-R_.dx,-R_.dz);$('oA').setAttribute('transform',`rotate(${((a-w)*57.2958).toFixed(1)})`);const q=ok?'#7fe0a8':'#ff5a3c';$('oP').setAttribute('stroke',q);$('oF').setAttribute('fill',q)}}
 segna($('mkA'),u.cx,8,u.cz,s.s<2&&!s.vista&&!u.fine?'Zona delle ricerche '+met(Math.hypot(u.cx-B.p.x,u.cz-B.p.z)):'');segna($('mkS'),s.x,5,s.z,s.s===1&&s.vista?'Zattera '+met(s.d||0):'');
 {const p=toW(0,u.fine?-33:50);segna($('mkP'),p[0],u.fine?9:12,p[1],u.fine<2&&(u.fine||s.s>1)?'Porto '+met(Math.hypot(p[0]-B.p.x,p[1]-B.p.z)):'')}
 if((hT-=dt)>0)return;hT=.1;const bc=$('bSca');tx('gHu',Math.ceil(u.hull)+'%');bc.lastElementChild.firstChild.style.transform=`scaleX(${u.hull/100})`;bc.className='bar'+(u.hull<45?' male':'');tx('gSa',s.s===2?'3':s.s===1&&NAS.i?String(NAS.i):'0');aziHud();
 G.bosco(u.dP);tx('goal',meta());tx('tS',MARE(cur));const T_=u.m.T,m=Math.ceil(T_-u.t);$('tmp').children[1].firstChild.style.transform=`scaleX(${u.fine?0:sstep(.1*T_,T_,u.t)})`;tx('tT',u.fine?'Al riparo':m>0?`Picco fra ${m/60|0}:${String(m%60).padStart(2,'0')}`:'Al picco')}
/* ── Bottoni tondi che compaiono solo quando servono: azione('verricello',{testo:'Cala',sotto:'il soccorritore',tasto:'KeyE',lettera:'E',quando:()=>true,fai:()=>{}}) ── */
const AZI=[],vale=x=>typeof x==='function'?x():x;
function azione(id,o){const b=mk('button','azi'),t=mk('span'),s=mk('small');b.id='az_'+id;b.hidden=true;b.append(t,s);if(o.lettera&&!mobile)b.append(mk('kbd','',o.lettera));const a={id,b,t,s,on:0,...o};b.onclick=()=>{b.blur();if(a.on&&!G.pause)a.fai()};$('azi').append(b);AZI.push(a);return a}
function aziHud(){for(const a of AZI){const v=!!(U&&!U.fine&&!G.pause&&(!G.att||a.sempre)&&a.quando());if(v!==!!a.on){a.on=v?1:0;a.b.hidden=!v}if(v){tx(a.t,vale(a.testo));tx(a.s,vale(a.sotto)||'');a.b.classList.toggle('rosso',!!vale(a.rosso))}}}

/* ── Pausa, tasti, ingresso ── */
function pausa(v){if(!(modo==='uscita'&&U&&U.fine<=1)||occupato||!!G.pause===v)return;G.pause=v?1:0;$('pausa').hidden=!v;if(v)G.di('pausa');G.menu=!!v;document.body.classList.toggle('fermo',!!v);if(AC)v?AC.suspend():AC.resume();for(const k in keys)keys[k]=0;$('pAb').textContent='Abbandona';if(v){press($('pAu'),sound);$('pRe').value=S.res;$('pVi').checked=PG.vib;$('pLa').checked=S.bolt;$('pFp').checked=S.fps;$('pRi').focus({preventScroll:true})}}
/* G.key(e): true se il gioco ha usato il tasto. I moduli che vogliono sentirlo prima usano G.tasti.push(e=>bool) */
G.key=e=>{if(!G.on)return false;if(modo==='uscita'){if(e.code==='Escape'||e.code==='KeyP'&&G.pause){pausa(!G.pause);return true}if(G.pause)return true;for(const a of AZI)if(a.tasto===e.code&&a.on){if(!e.repeat)a.fai();return true}}else if(e.code!=='KeyF'&&e.code!=='KeyH')return true;return false};
$('bPau').onclick=()=>pausa(true);$('bGC').onclick=()=>{act.c();$('bGC').blur();say('Camera: '+(PICC.on?CAMP:CAMS)[S.cam],'',1.2)};
$('pRi').onclick=()=>pausa(false);$('pAu').onclick=()=>{act.m();press($('pAu'),sound)};$('pFu').onclick=()=>act.f();$('pRe').onchange=e=>{S.res=e.target.value;$('sRes').value=S.res;resize();save()};$('pVi').onchange=e=>{PG.vib=e.target.checked;salva();vib(60)};$('pLa').onchange=e=>{S.bolt=e.target.checked;ui();save()};$('pFp').onchange=e=>{S.fps=e.target.checked;ui();save()};
$('pAb').onclick=e=>{if(e.target.textContent==='Abbandona'){e.target.textContent='Sicuro?';return}finita(0)};
$('eOk').onclick=()=>alPorto();$('salpa').onclick=()=>salpa();$('gOk').onclick=()=>document.body.classList.add('dritto');
/* mare libero: si governa e basta, col meteo a scelta nel pannello in alto */
async function mareLibero(){if(occupato)return;if(!G.on){modo='libero';begin();G.di('libero');return}occupato=1;await buio(1);entra();G.on=0;G.di('libero');G.step=G.cam=null;G.en=G.lamp=1;G.ld=G.drag=G.st=G.sm=G.shake=G.near=G.tz=0;G.y0=.55;G.p0=.075;G.d0=25;U=null;portOn(0);Object.assign(S,G.free);G.free=null;thrS(.45);O.yaw=.55;O.pit=.075;O.dist=25;const a=windA+Math.PI-.8;metti(0,300,Math.PI/2-a,4);cls('libero');ui();scatto(40);await quadri(3);await buio(0);occupato=0}
$('free').onclick=$('aLib').onclick=mareLibero;$('bPort').onclick=alPorto;
document.addEventListener('visibilitychange',()=>{if(document.hidden){pausa(true);AC?.suspend()}else if(started&&!G.pause)AC?.resume()});
/* per le prove (vedi strumenti/) */
G.dev={...G.dev,mol,AZI,azione,say,danno,verso,PG,salpa,alPorto,pausa,mareLibero,esito,scheda,finita,CORPI,RELITTO:()=>RELITTO,rip:t=>{ripT=t},U:()=>U,modo:()=>modo,occupato:()=>occupato,toW};
