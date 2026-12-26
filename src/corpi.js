/* ───────── Corpi galleggianti: navi in avaria, battelli, zattere, boe, casse, persone in acqua ─────────
   La barca del giocatore (B) ha la sua fisica in index.src.html, physics(dt). Qui la stessa fisica vale per quanti oggetti si vuole: spinta dell'acqua
   punto per punto sull'onda vera, rollio e beccheggio, deriva col vento, motore e timone se servono, acqua imbarcata fino ad affondare.

   const c=CORPI.nuovo({g,L,B,dr})          un oggetto three qualsiasi: origine al galleggiamento (y=0 = pelo dell'acqua a riposo), prua verso +z
   const c=CORPI.barca('pesca',{t:'corallo',gr:['cose','rete']})   una delle barche di barche.json (vedi FLOTTA.TT), gia' pronta da mettere in mare
   c.metti(x,z,giro)                         la posa sull'acqua in quel punto del mondo
   c.p c.q c.v c.w c.hd c.spd                posizione, assetto, velocita', rotazione, prua (radianti), nodi/1.944
   c.thr c.rud (-1..1)                       motore e timone; c.sp spinta in m/s2 (0 = alla deriva)
   c.acqua 0..1.3                            acqua imbarcata: 1 = ponte a filo d'acqua, oltre va a fondo; c.sb sbandamento e c.ap appoppamento voluti, in radianti
   c.mondo(v) c.loc(v)                       da coordinate dello scafo a mondo e ritorno; c.quota(i) altezza dell'acqua sotto la sonda i
   c.via()                                   lo toglie e libera le sonde
   Eventi: 'corpo'(c,'botta',forza) quando la prua batte sull'onda, 'corpo'(c,'affondato') quando sparisce.
   Costo: 9 sonde a scafo, 4 agli oggetti piccoli, 1 a quelli minimi; ce ne sono 128 (dalla 128 alla 255). Le sonde si leggono tutte insieme, una volta a fotogramma ───────── */
const CORPI=(()=>{
const L=[],P0=128,occ=new Uint8Array(NP-P0),a1=V3(),a2=V3(),a3=V3(),qI=new T.Quaternion(),qD=new T.Quaternion(),Y=V3(0,1,0);
const COP=new T.MeshBasicMaterial({colorWrite:false,side:T.DoubleSide,fog:false});
const sonde=n=>{const o=[];for(let i=0;i<occ.length&&o.length<n;i++)if(!occ[i])o.push(i);if(o.length<n)return null;for(const i of o)occ[i]=1;return o.map(i=>i+P0)};
/* pescaggio e bordo libero delle barche di barche.json, in metri */
const SCAFI={gozzetto:[.30,.55],gozzo:[.38,.65],lancia:[.28,.52],gommone:[.26,.48],latina:[.55,.72],sloop:[1.10,1.0],lampara:[.90,1.1],pesca:[1.25,1.35],traghetto:[1.90,2.6]};

function nuovo(o){
 const L_=o.L||4,B_=o.B||2,dr=o.dr||B_*.28,bordo=o.bordo||dr*1.1,pic=L_<3;
 // sonde: nove sotto uno scafo, quattro sotto un oggetto, una sotto le cose minime
 const pt=(o.punti||(L_>=3?[-.37,0,.37].flatMap(z=>[-1,0,1].map(x=>[x*.37*B_,z*L_,(x?1:1.2)*(z?.85:1)])):L_>=.8?[[.4*B_,0,1],[-.4*B_,0,1],[0,.4*L_,1],[0,-.4*L_,1]]:[[0,0,1]])).map(([x,z,k])=>({x,z,k,s:0,r:V3()}));
 const ks=pt.reduce((a,p)=>a+p.k,0);pt.forEach(p=>p.k/=ks);const cz=pt.reduce((a,p)=>a+p.k*p.z,0),S_=sonde(pt.length);if(!S_){console.warn('corpi: sonde finite');return null}pt.forEach((p,i)=>p.s=S_[i]);
 const c={o,g:o.g,L:L_,B:B_,dr,dm:dr+bordo,pt,p:V3(),q:new T.Quaternion(),v:V3(),w:V3(),hd:0,spd:0,thr:0,rud:0,sp:o.sp||0,acqua:o.acqua||0,sb:o.sb||0,ap:o.ap||0,botta:0,fermo:0,
  // quanto lo porta il vento, quanto si mette di traverso, quanto segue il moto dell'onda
  deriva:o.deriva??.032,traverso:o.traverso??(L_>=3?.10:0),segue:o.segue??clamp(1.15-L_/42,.3,1),
  c1:o.c1||clamp(4.3-L_*.16,1.4,4),ip:o.ip||Math.max(.05,(.27*L_)**2),ir:o.ir||Math.max(.03,(.55*B_)**2),rl:o.rl||.05,re:o.re||.0175,ti:o.ti||.30,giu:0,
  quota:i=>waterAt(pt[i].s),mondo:v=>v.applyQuaternion(c.q).add(c.p),loc:v=>v.sub(c.p).applyQuaternion(qI.copy(c.q).invert()),
  metti(x,z,h=0){c.p.set(x,0,z);c.q.setFromAxisAngle(Y,h);c.v.set(0,0,0);c.w.set(0,0,0);c.hd=h;c.giu=0;c.att=3;scrivi(c);c.g.position.copy(c.p);c.g.quaternion.copy(c.q);return c},
  via(){const i=L.indexOf(c);if(i>=0)L.splice(i,1);for(const p of pt)occ[p.s-P0]=0;c.g.removeFromParent();o.via?.()}};
 if(o.orlo)c.g.add(coperchio(o.orlo));
 if(!c.g.parent)scene.add(c.g);L.push(c);return c}
/* scafi aperti: un coperchio invisibile a filo di bordo che scrive solo la profondita', cosi' il mare (che si disegna dopo) non riempie la barca. orlo: [mezza larghezza, altezza, z] da poppa a prua */
function coperchio(orlo){const P=[],I=[];orlo.forEach(([x,y,z],i)=>{P.push(x,y-.02,z,-x,y-.02,z);if(i<orlo.length-1){const a=i*2;I.push(a,a+1,a+3,a,a+3,a+2)}});const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);const m=new T.Mesh(g,COP);m.renderOrder=.5;m.userData.coperchio=1;return m}
/* una barca della flotta con la sua fisica. o: t tinta, n numero del nome, gr pezzi ('cose','rete','vele'...), luci, vetri, piu' tutto quello che accetta nuovo().
   FLOTTA.mossi le cambia dettaglio con la distanza e le fa fare onde nella vasca viva attorno al giocatore */
function barca(tipo,o={}){const m=FLOTTA.fai(tipo,{...o,mare:1}),I=m.userData.info,[dr,bordo]=SCAFI[tipo]||[I.B*.3,I.B*.3];FLOTTA.mossi.push(m);return nuovo({L:I.L,B:I.B,dr,bordo,orlo:I.orlo,...o,g:m,via(){const i=FLOTTA.mossi.indexOf(m);if(i>=0)FLOTTA.mossi.splice(i,1);for(const g of m.userData.g)g.dispose()}})}

const scrivi=c=>{for(const p of c.pt){a1.set(p.x,0,p.z).applyQuaternion(c.q).add(c.p);probeD[p.s*4]=a1.x+c.v.x*.016;probeD[p.s*4+1]=a1.z+c.v.z*.016}};
function passo1(c,dt){const n=Math.max(1,Math.ceil(dt/.012)),h=dt/n,pt=c.pt;
 // appena messo in mare: aspetta che le sonde dicano dov'e' l'acqua, poi ci si appoggia
 if(c.att>0){c.att--;let y=0;for(const p of pt)y+=waterAt(p.s)*p.k;c.p.y=y;c.v.y=0;c.g.position.copy(c.p);scrivi(c);return}
 let mh=0,gx=0,gz=0,sq=1e-3,vo=0;for(const p of pt){mh+=waterAt(p.s)*p.k;vo+=pV[p.s]*p.k}for(const p of pt){a1.set(p.x,0,p.z).applyQuaternion(c.q);const H=waterAt(p.s)-mh;gx+=H*a1.x*p.k;gz+=H*a1.z*p.k;sq+=(a1.x*a1.x+a1.z*a1.z)*p.k}gx/=sq;gz/=sq;
 // dove l'acqua porta un galleggiante: vento, piu' il va e vieni dell'onda (avanti sulla cresta, indietro nel cavo)
 const om=Math.sqrt(9.81*6.2832/waves.lp.value),or=clamp(mh*om,-3.6,3.6)*c.segue,ux=uWind.value.x*c.deriva+windD.x*or,uz=uWind.value.z*c.deriva+windD.y*or;
 const ris=c.dm/c.dr-1,peso=c.dr*(1+c.acqua*ris);let bot=0,wet_=0;
 for(let s=0;s<n;s++){let F=0,tx=0,tz=0;wet_=0;
  for(const p of pt){a1.set(p.x,0,p.z).applyQuaternion(c.q);const wh=waterAt(p.s),d=clamp(wh-(c.p.y+a1.y-c.dr),0,c.dm);if(d<=0)continue;const vy=c.v.y+(c.w.z*a1.x-c.w.x*a1.z)-pV[p.s],f=p.k*(9.81*d/peso-vy*c.c1*Math.min(1,d/(c.dr*.6)));if(p.z>c.L*.2&&vy<-3)bot=Math.max(bot,Math.min(1.5,(-vy-3)/3.5));F+=f;wet_+=p.k;tx-=a1.z*f;tz+=a1.x*f}
  c.v.y+=(F-9.81)*h;
  a1.set(0,0,1).applyQuaternion(c.q);const fl=Math.hypot(a1.x,a1.z)||1,fx=a1.x/fl,fz=a1.z/fl,rx=fz,rz=-fx;let vf=c.v.x*fx+c.v.z*fz,vr=c.v.x*rx+c.v.z*rz;const uf=ux*fx+uz*fz,ur=ux*rx+uz*rz,mot=c.sp?1:0;
  vf+=(c.thr*c.sp*(c.thr<0?.6:1)-(vf-uf*(1-mot*.8))*(mot?c.rl:.55)-vf*Math.abs(vf)*c.re-(gx*fx+gz*fz)*9.81*.42)*h*wet_;vr+=((ur-vr)*1.1-(gx*rx+gz*rz)*9.81*.3)*h*wet_;c.v.x=fx*vf+rx*vr;c.v.z=fz*vf+rz*vr;c.spd=vf;
  // rotazioni in assi dello scafo; c.sb e c.ap spostano il peso
  a2.set(tx,0,tz).applyQuaternion(qI.copy(c.q).invert());a3.copy(c.w).applyQuaternion(qI);const k=9.81/peso*.12;a3.x+=((a2.x-c.ap*k*c.L*c.L)/c.ip-a3.x*.38)*h;a3.z+=((a2.z+c.sb*k*c.B*c.B)/c.ir-a3.z*.45)*h;
  a1.set(0,1,0).applyQuaternion(qI);if(c.acqua<.8)a3.z+=-5*Math.max(0,.55-a1.y)*Math.sign(-a1.x||1)*h;c.w.copy(a3).applyQuaternion(c.q);
  const de=Math.atan2(fx,fz)-Math.atan2(windD.x,windD.y),im=(-c.rud*(.35+Math.abs(vf)*.16)*(vf<-.3?-1:1)*c.ti*(c.sp?1:0)+c.traverso*Math.sin(2*de)*(c.sp&&Math.abs(c.thr)>.1?0:1)*Math.min(1,cur*1.5+.2))*wet_;c.w.y+=(im-c.w.y)*1.4*h;
  const a=c.w.length();if(a>1e-6){qD.setFromAxisAngle(a1.copy(c.w).divideScalar(a),a*h);c.q.premultiply(qD).normalize()}c.p.addScaledVector(c.v,h)}
 // all'ormeggio (c.orm: x, z, prua nel mondo): le cime lo tengono al suo posto, libero di alzarsi e rollare
 if(c.orm){const o=c.orm,e=1-Math.exp(-dt*2.5);c.p.x+=(o.x-c.p.x)*e;c.p.z+=(o.z-c.p.z)*e;c.v.x*=1-e;c.v.z*=1-e;let da=o.a-c.hd;da=Math.atan2(Math.sin(da),Math.cos(da));qD.setFromAxisAngle(Y,da*e);c.q.premultiply(qD);c.w.y*=1-e}
 a1.set(0,0,1).applyQuaternion(c.q);c.hd=Math.atan2(a1.x,a1.z);c.mh=mh;c.bagnato=wet_;c.g.position.copy(c.p);c.g.quaternion.copy(c.q);scrivi(c);
 // vicino a chi guarda: schizzi quando batte, schiuma lungo i fianchi
 const D=c.p.distanceTo(camera.position);c.dist=D;if(bot>.12&&c.botta<.05){c.botta=1;G.di('corpo',c,'botta',bot);if(D<160&&c.L>=3)spruzza(c,bot)}c.botta=Math.max(0,c.botta-dt*1.6);
 if(D<120&&c.L>=3&&c.acqua<1.2){const i=(c.fi=((c.fi||0)+1)%4),p=pt[[0,2,6,8][i]]||pt[0];a2.set(p.x*1.25,0,p.z*1.2).applyQuaternion(c.q).add(c.p);G.schiuma?.(a2.x,a2.z,c.B*.34,.18+.5*cur+Math.min(.5,Math.abs(c.spd)*.08))}
 if(c.acqua>1&&c.p.y<mh-c.dm-1.5&&!c.giu){c.giu=1;G.di('corpo',c,'affondato')}if(c.giu&&c.p.y<mh-30)c.g.visible=false}
function spruzza(c,f){const n=Math.round((mobile?14:46)*f*Math.min(1.4,c.L/11));for(let i=0;i<n;i++){const s=Math.random()<.5?1:-1;a1.set(s*c.B*rnd(.42,.15),.2,c.L*rnd(.50,.34)).applyQuaternion(c.q).add(c.p);a2.set(s,0,.3).applyQuaternion(c.q);const e=(.35+f)*Math.min(1,c.L/12);emit(a1.x,Math.max(a1.y,c.mh),a1.z,a2.x*rnd(8,2)*e+c.v.x,rnd(10,3)*e,a2.z*rnd(8,2)*e+c.v.z,rnd(1.6,.7),Math.random()<.75)}}
G.ogni.push(dt=>{if(dt>0)for(const c of L.slice())if(!c.fermo)passo1(c,Math.min(dt,.05))});
return{nuovo,barca,coperchio,lista:L,SCAFI,libere:()=>occ.reduce((a,b)=>a+(b?0:1),0),tutti:()=>{for(const c of L.slice())if(!c.o.fisso)c.via()}}})();
