// Tutte le frasi che la radio puo' dire, nelle tre mappe: scrive l'elenco che pipeline/voci.py deve registrare.
//   node strumenti/frasi.cjs dove.json      senza argomento le conta e dice quali non hanno ancora la voce (codice 1 se ne manca una)
const fs=require('fs'),path=require('path'),O=process.argv[2];
(async()=>{const M=new Map();await Promise.all([0,1,2].map(m=>require('./lib.cjs')({lv:7,px:9000,mondo:m},{w:320,h:200}).then(async({b,p})=>{for(const[k,t]of await p.evaluate(()=>__sim.G.dev.VOCI.elenco()))M.set(k,t);await b.close()})));
 const l=[...M].sort((a,b)=>a[0]<b[0]?-1:1);if(O)fs.writeFileSync(O,JSON.stringify(l,null,0));const f=path.join(__dirname,'../voci.json'),J=fs.existsSync(f)?JSON.parse(fs.readFileSync(f,'utf8')).f:{},no=l.filter(q=>!J[q[0]]);
 console.log(l.length,'frasi,',l.reduce((a,q)=>a+q[1].length,0),'lettere, senza voce:',no.length);for(const q of no.slice(0,12))console.log('  ',q[0].slice(0,110));process.exit(O||!no.length?0:1)})().catch(e=>{console.log('KO',e.message.slice(0,500));process.exit(1)});
