// Prova completa: apre la pagina, entra alla base, risponde alla chiamata, il pilota automatico trova chi e' in acqua, lo recupera, rientra e arriva all'esito.
//   node strumenti/partita.cjs                       tutte le combinazioni, in parallelo: uomo a mare e aereo ammarato, con elicottero e motovedetta
//   node strumenti/partita.cjs eli uomo [mare 0..2]  una sola: mezzo (eli, ved), chiamata (uomo, aereo)
//   MONDO=1 (Nord) o 2 (Tropici) nell'ambiente: la stessa prova nelle altre mappe
// Codice di uscita 0 se tutto e' andato bene
const fs=require('fs'),path=require('path'),leggi=f=>fs.readFileSync(path.join(__dirname,f),'utf8'),[,,ME,MI,MA]=process.argv;
if(!ME){const{spawn}=require('child_process');const l=[['eli','uomo',1],['ved','uomo',1],['eli','aereo',0],['ved','aereo',1]];let ko=0,n=l.length;for(const a of l){const p=spawn(process.execPath,[__filename,...a.map(String)]);let t='';p.stdout.on('data',x=>t+=x);p.stderr.on('data',x=>t+=x);p.on('close',c=>{ko|=c;console.log('── '+a.join(' ')+'\n'+t.trim().split('\n').slice(c?-14:-4).join('\n'));if(!--n){console.log(ko?'QUALCOSA NON VA':'TUTTO BENE');process.exit(ko?1:0)}})}return}
require('./lib.cjs')({lv:7,px:9000,...(process.env.MONDO?{mondo:+process.env.MONDO}:{})},{w:640,h:360}).then(async({b,p,letti,manca})=>{const T0=Date.now(),dico=(...a)=>console.log(((Date.now()-T0)/1000).toFixed(1)+' s',...a);
 await p.evaluate(leggi('mare_cpu.js'));await p.evaluate(leggi('pilota.js'));
 await p.evaluate(()=>{window.EV={};__cfg.skip=1;for(const n of['porto','salpa','onda','colpo','visto','agganciato','salvataggio','salvi','attracca','perso','danno'])__sim.G.su(n,()=>{EV[n]=(EV[n]||0)+1})});
 const modo=m=>p.waitForFunction(m=>__sim.G.dev.modo()===m&&!__sim.G.dev.occupato(),m,{timeout:150000});
 await p.evaluate(()=>{__sim.G.dev.alPorto()});await modo('porto');dico('alla base');
 await p.evaluate(([e,i,m])=>{const d=__sim.G.dev;d.PG.mez=e;d.PG.mis=i;d.PG.mare=+m;d.salpa()},[ME,MI||'uomo',MA??1]);await modo('uscita');dico('partiti');
 let r;for(let i=0;i<70;i++){r=await p.evaluate(()=>{PIL.corri(15,u=>!u||u.fine>1);const d=__sim.G.dev,u=d.U(),E=d.ELI,V=d.VER,n=d.DIS.l;return{t:u.t|0,m:d.MZ.t,pos:[d.MZ.pos().x|0,d.MZ.pos().y.toFixed(1),d.MZ.pos().z|0],h:+E.h.toFixed(1),ver:V.st,L:+V.L.toFixed(1),k:+V.k.toFixed(2),sub:+(V.sub||0).toFixed(1),D:+(V.D||0).toFixed(1),rec:d.REC.f,nauf:n.map(x=>x.st+' '+x.T.toFixed(1)+' '+(x.D|0)).join(', '),scafo:u.hull|0,fine:u.fine,salvi:u.salvi,meta:document.getElementById('goal').textContent}});if(i%2===0||r.fine>1)dico(JSON.stringify(r));if(r.fine>1||r.t>900)break}
 await p.waitForFunction(()=>__sim.G.dev.modo()==='esito',null,{timeout:30000}).catch(()=>{});const e=await p.evaluate(()=>[document.getElementById('eT').textContent,JSON.stringify(EV),__sim.G.dev.DIS.l.length]);dico(e.join('  '));
 if(process.env.ELENCO)console.log('FILE USATI',[...letti].sort().join(' '));const m=[...manca].filter(n=>!/favicon/.test(n));if(m.length)console.log('MANCANO',m.join(' '));
 await b.close();const ok=r.salvi>=1&&r.salvi===e[2]&&!m.length;console.log(ok?'TUTTO BENE':'QUALCOSA NON VA');process.exit(ok?0:1)}).catch(e=>{console.log('KO',e.message.slice(0,900));process.exit(1)});
