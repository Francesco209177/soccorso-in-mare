// Fotografie della scena senza aprire il gioco a mano:  node strumenti/foto.cjs prova.json   (oppure il JSON fra apici)
// {"w":1280,"h":720,"px":600000,"lv":2,"dove":"porto|mare|uscita","S":{"tod":"day","storm":0.4,"rain":0},"giri":8,
//  "foto":[{"nome":"a","rif":"porto|barca|mondo","occhio":[x,y,z],"guarda":[x,y,z],"fov":50,"js":"codice facoltativo, s e d a disposizione"}]}
// Immagini in strumenti/foto/. Ogni fotogramma costa 1-3 secondi con la grafica software: poche foto per volta, grandi il giusto.
const fs=require('fs'),path=require('path'),A=process.argv[2]||'{}',J=JSON.parse(A.trim().startsWith('{')?A:fs.readFileSync(A,'utf8'));
require('./lib.cjs')({px:J.px||400000,lv:J.lv??2,dw:J.dw||512,...(J.cfg||{})},{w:J.w||1280,h:J.h||720,soft:1}).then(async({b,p,OUT})=>{
 await p.evaluate(fs.readFileSync(path.join(__dirname,'mare_cpu.js'),'utf8'));
 await p.evaluate(async J=>{const s=__sim,d=s.G.dev,at=m=>new Promise(r=>{const f=()=>d.modo()===m&&!d.occupato()?r():setTimeout(f,200);f()});
  if(J.dove==='mare'||!J.dove)d.mareLibero();else{d.alPorto();await at('porto');if(J.dove==='uscita'){d.salpa();await at('uscita')}}
  if(J.S)Object.assign(s.S,J.S);__cfg.sea=mkSea();for(let i=0;i<(J.S?200:0);i++)s.tick(.05);if(J.S)Object.assign(s.S,J.S);__cfg.sea=undefined;s.settle(10)},J);
 for(const f of J.foto||[]){await p.evaluate(async([f,g])=>{const s=__sim,d=s.G.dev;if(f.js)await(0,eval)('(async(s,d)=>{'+f.js+'\n})')(s,d);
   if(f.occhio){const P=v=>f.rif==='porto'?d.HB(v[0],v[2],v[1]):f.rif==='mondo'?s.V(...v):s.V(...v).applyQuaternion(s.B.q).add(s.B.p);s.G.cam=()=>s.setCam(P(f.occhio),P(f.guarda),f.fov||50)}for(let i=0;i<g;i++)s.frame(.033,true)},[f,f.giri||J.giri||6]);
  await p.screenshot({path:path.join(OUT,f.nome+'.jpg'),type:'jpeg',quality:90});console.log('foto',f.nome)}
 await b.close()}).catch(e=>{console.log('KO',e.message.slice(0,600));process.exit(1)});
