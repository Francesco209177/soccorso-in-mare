// Prova completa: apre la pagina, entra in porto, risponde alla chiamata, il pilota automatico va alla zattera, recupera le tre persone, rientra e arriva all'esito.
//   node strumenti/partita.cjs            circa un minuto; codice di uscita 0 se tutto e' andato bene
//   MARE=2 node strumenti/partita.cjs     0 mare grosso, 1 tempesta, 2 notte di burrasca
//   MONDO=1 node strumenti/partita.cjs    0 Liguria, 1 Nord, 2 Tropici (prima: python3 strumenti/prendi_dati.py nord tropici)
const fs=require('fs'),path=require('path'),leggi=f=>fs.readFileSync(path.join(__dirname,f),'utf8'),MA=+(process.env.MARE??1);
require('./lib.cjs')({lv:7,px:9000,...(process.env.MONDO?{mondo:+process.env.MONDO}:{})},{w:640,h:360}).then(async({b,p,letti,manca})=>{const T0=Date.now(),dico=(...a)=>console.log(((Date.now()-T0)/1000).toFixed(1)+' s',...a);
 await p.evaluate(leggi('mare_cpu.js'));await p.evaluate(leggi('pilota.js'));
 await p.evaluate(()=>{window.EV={};for(const n of['porto','salpa','sos','onda','colpo','salvataggio','salvi','attracca','corpo'])__sim.G.su(n,()=>{EV[n]=(EV[n]||0)+1})});
 const modo=m=>p.waitForFunction(m=>__sim.G.dev.modo()===m&&!__sim.G.dev.occupato(),m,{timeout:150000});
 await p.evaluate(()=>{__sim.G.dev.alPorto()});await modo('porto');dico('in porto');
 await p.evaluate(m=>{const d=__sim.G.dev;d.PG.mare=m;d.salpa()},MA);await modo('uscita');dico('in mare');
 let r;for(let i=0;i<40;i++){r=await p.evaluate(()=>{PIL.corri(15,u=>!u||u.fine>1);const d=__sim.G.dev,u=d.U();return{t:u.t|0,sos:u.sos.s,k:+(u.sos.k||0).toFixed(2),d:u.sos.d|0,scafo:u.hull|0,fine:u.fine,X:u.X|0,Z:u.Z|0,salvi:u.salvi}});if(i%3===0||r.fine>1)dico(JSON.stringify(r));if(r.fine>1)break}
 await p.waitForFunction(()=>__sim.G.dev.modo()==='esito',null,{timeout:30000});const e=await p.evaluate(()=>[document.getElementById('eT').textContent,JSON.stringify(EV)]);dico(e.join('  '));
 if(process.env.ELENCO)console.log('FILE USATI',[...letti].sort().join(' '));const m=[...manca].filter(n=>!/favicon/.test(n));if(m.length)console.log('MANCANO',m.join(' '));
 await b.close();const ok=r.salvi===3&&!m.length;console.log(ok?'TUTTO BENE':'QUALCOSA NON VA');process.exit(ok?0:1)}).catch(e=>{console.log('KO',e.message.slice(0,600));process.exit(1)});
