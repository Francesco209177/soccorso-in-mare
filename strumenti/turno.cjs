// Prova del turno di guardia: suona l'allarme, il collega corre al mezzo, chi gioca lo segue, sale e parte. Poi l'uscita con Esc a meta' allarme.
//   node strumenti/turno.cjs        i quattro mezzi sulla prima mappa
//   node strumenti/turno.cjs 1      su un'altra mappa
// Misura a 60 passi al secondo (solo calcolo, __sim.tick): arrivo del collega, scatti della sua corsa, quanto passa vicino a chi gioca, se resta bloccato,
// se a chi arriva viene offerto di salire e se la partenza porta nel rapporto il tempo dall'allarme.
const MO=+(process.argv[2]||0);
require('./lib.cjs')({lv:7,px:9000,mondo:MO},{w:640,h:360}).then(async({b,p})=>{
 const modo=m=>p.waitForFunction(m=>__sim.G.dev.modo()===m&&!__sim.G.dev.occupato(),m,{timeout:180000});
 await p.evaluate(()=>{__cfg.skip=1;__sim.G.dev.alPorto()});await modo('porto');await p.waitForFunction(()=>__sim.G.dev.PIAZ.pronta&&__sim.G.dev.ELI.pronta&&__sim.G.dev.LEG.pronta,null,{timeout:90000});
 let ko=0;const dice=(n,r,bad)=>{if(bad.length)ko++;console.log(n+' '+JSON.stringify(r)+(bad.length?'  NO: '+bad.join(', '):'  bene'))};
 for(const[mez,mis]of[['eli','aereo'],['ved','fuoco'],['gom','uomo'],['moto','uomo']]){
  await p.evaluate(([mis,mez])=>{__cfg.skip=1;__sim.G.dev.TURNO.vai({mis,mez,t:1})},[mis,mez]);await modo('porto');
  const r=await p.evaluate(mez=>{const s=__sim,d=s.G.dev,T=d.TURNO,P=d.PIEDI,dt=1/60,o={};if(T.st!=='attesa'||!P.on)return{ko:'il turno non parte'};
   o.prima=P.prima(mez)===0?1:0;let n=0;while(T.st==='attesa'&&n++<60*40)s.tick(dt);if(T.st!=='allarme')return{ko:'l’allarme non suona'};
   const c=T.campo();let tArr=0,tGio=0,dmin=9,amax=0,fermo=0,fuori=0,pv=null,pa=null;
   for(let i=0;i<60*75;i++){
    if(T.tA>1.2&&!tGio&&c.PA){let k=c.cel(P.u,P.v);if(k<0||c.PA[k]<0)k=c.vicina(P.u,P.v,12);if(k>=0){let m=0;while(c.PA[k]!==k&&m<3){k=c.PA[k];m++}const du=c.cu(k)-P.u,dv=c.cv(k)-P.v,l=Math.hypot(du,dv);if(l>.12)P.sposta(du*4.4*dt/l,dv*4.4*dt/l);else tGio=T.tA}}
    s.tick(dt);const q=T.run();if(!q){/* si alza mezzo secondo dopo l'allarme, e aspetta se chi gioca gli sta davanti */if(T.tA>4)return{ko:'il collega non corre'};continue}const g=q.P.g,x=g.position.x,z=g.position.z;
    if(pv&&q.f<2){const vx=(x-pv[0])/dt,vz=(z-pv[1])/dt;if(pa)amax=Math.max(amax,Math.hypot(vx-pa[0],vz-pa[1])/dt);pa=[vx,vz];if(Math.hypot(vx,vz)<.05&&q.d>1)fermo++;if(q.d>.6&&P.suolo(x,z,g.position.y)===null)fuori++;if(Math.abs(P.y-g.position.y)<1.5)dmin=Math.min(dmin,Math.hypot(P.u-x,P.v-z))}
    pv=[x,z];if(q.f===2&&!tArr)tArr=T.tA;if(tArr&&tGio&&T.tA>Math.max(tArr,tGio)+1)break}
   Object.assign(o,{strada:+T.run().tot.toFixed(1),collega:+tArr.toFixed(1),giocatore:+tGio.toFixed(1),scatto:Math.round(amax),vicino:+dmin.toFixed(2),fermo,fuori});
   for(let i=0;i<3;i++)s.frame(dt,false);P.scegli();const a=P.scelta();o.fa=a?a.n:'';o.tA=+T.tA.toFixed(1);if(a)a.f();return o},mez);
  const bad=[];if(r.ko){dice(mez,r,[r.ko]);/* si rimette tutto a posto per la prova dopo */await p.evaluate(()=>{const P=__sim.G.dev.PIEDI;if(P.on)P.esci()});await p.waitForTimeout(600);await modo('porto');continue}
  if(r.fa){await modo('uscita');Object.assign(r,await p.evaluate(()=>{const d=__sim.G.dev,U=d.U();return{all:U&&U.all?+U.all.t.toFixed(1):0,con:U&&U.all&&U.all.mez,st:d.TURNO.st,allarme:__sim.G.allarme?1:0}}));await p.evaluate(()=>{__cfg.skip=1;__sim.G.dev.alPorto()});await modo('porto')}
  if(!r.prima)bad.push('prima dell’allarme si puo’ uscire');if(!r.collega||r.collega>26)bad.push('il collega non arriva');if(!r.giocatore)bad.push('chi gioca non arriva');if(r.scatto>40)bad.push('scatto nella corsa');if(r.vicino<.45)bad.push('si passano attraverso');
  if(r.fermo>40)bad.push('il collega resta fermo');if(r.fuori>30)bad.push('il collega esce dalla strada');if(!r.fa)bad.push('non viene offerto di salire');else{if(!(r.all>0)||r.con!==mez)bad.push('manca il tempo dall’allarme');if(r.st||r.allarme)bad.push('il turno non si chiude alla partenza')}
  dice(mez,r,bad)}
 // Esc a meta' allarme: tutto torna com'era
 const pr=await p.evaluate(()=>{const S=__sim.S,P=__sim.G.dev.PIAZ.gente.find(q=>q.ruo==='divano');return{meteo:[+S.storm.toFixed(2),+S.rain.toFixed(2),S.tod],div:P.g.position.toArray().map(v=>+v.toFixed(2))}});
 await p.evaluate(()=>{__cfg.skip=1;__sim.G.dev.TURNO.vai({mis:'kayak',mez:'ved',t:1})});await modo('porto');
 await p.evaluate(()=>{const s=__sim,T=s.G.dev.TURNO;let n=0;while(T.st==='attesa'&&n++<60*40)s.tick(1/60);for(let i=0;i<150;i++)s.tick(1/60);s.G.dev.PIEDI.esci()});await p.waitForTimeout(600);await modo('porto');
 const e=await p.evaluate(()=>{const s=__sim,d=s.G.dev,S=s.S,P=d.PIAZ.gente.find(q=>q.ruo==='divano');for(let i=0;i<20;i++)s.tick(1/60);return{st:d.TURNO.st,piedi:d.PIEDI.on?1:0,allarme:s.G.allarme?1:0,corre:d.TURNO.run()?1:0,meteo:[+S.storm.toFixed(2),+S.rain.toFixed(2),S.tod],div:P.g.position.toArray().map(v=>+v.toFixed(2)),menu:document.getElementById('porto').hidden?0:1,fretta:d.PIEDI.fretta||''}});
 {const bad=[];if(e.st||e.allarme||e.corre||e.piedi||e.fretta)bad.push('il turno resta acceso');if(!e.menu)bad.push('non torna il menu');if(JSON.stringify(e.meteo)!==JSON.stringify(pr.meteo))bad.push('il tempo non torna quello di prima');if(JSON.stringify(e.div)!==JSON.stringify(pr.div))bad.push('il collega non torna sul divano');dice('esc',e,bad)}
 console.log(ko?'QUALCOSA NON VA':'TUTTO BENE');await b.close();process.exit(ko?1:0)}).catch(e=>{console.log('KO',e.message.slice(0,900));process.exit(1)});
