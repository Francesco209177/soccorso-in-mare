// Cerca i numeri e le scritte che tremolano: fa scorrere il gioco a 60 fotogrammi al secondo e segnala ogni casella dei comandi che cambia e torna indietro di continuo.
//   node strumenti/tremolii.cjs            tutti e due i mezzi, in parallelo
const fs=require('fs'),path=require('path'),leggi=f=>fs.readFileSync(path.join(__dirname,f),'utf8'),[,,ME]=process.argv;
if(!ME){const{spawn}=require('child_process');let n=2,ko=0;for(const a of['eli','ved']){const p=spawn(process.execPath,[__filename,a]);let t='';p.stdout.on('data',d=>t+=d);p.stderr.on('data',d=>t+=d);p.on('close',c=>{ko+=c?1:0;console.log('── '+a+'\n'+t.trim());if(!--n){console.log(ko?'QUALCOSA TREMOLA':'TUTTO FERMO');process.exit(ko?1:0)}})}}
else require('./lib.cjs')({lv:7,px:9000},{w:1300,h:700}).then(async({b,p})=>{await p.evaluate(leggi('mare_cpu.js'));await p.evaluate(leggi('pilota.js'));
 const modo=m=>p.waitForFunction(m=>__sim.G.dev.modo()===m&&!__sim.G.dev.occupato(),m,{timeout:150000});await p.evaluate(()=>{__cfg.skip=1;__sim.G.dev.alPorto()});await modo('porto');
 await p.evaluate(e=>{const d=__sim.G.dev;d.PG.mez=e;d.PG.mis='uomo';d.PG.mare=1;d.salpa()},ME);await modo('uscita');
 const r=await p.evaluate(()=>{const s=__sim,d=s.G.dev,H=new Map,out={},E=[...document.querySelectorAll('.hud,.hud *')].filter(e=>!e.children.length||e.matches('.azi,.bar,#cavo,#radio,#msg,.mk'));let t=0;
  const legge=e=>{const c=getComputedStyle(e);return e.children.length?(e.hidden?'nascosto':'')+'|'+e.className:e.textContent};
  const giro=(n,momento)=>{for(let i=0;i<n;i++){__cfg.sea=window._sea??=mkSea();PIL.giro();s.frame(1/60);__cfg.sea=undefined;t+=1/60;for(const e of E){const v=legge(e),h=H.get(e)??[];if(!h.length||h[h.length-1][0]!==v){h.push([v,t]);if(h.length>5)h.shift();H.set(e,h);// A B A B in meno di un secondo
     if(h.length>=4){const[a,b,c,q]=h.slice(-4);if(a[0]===c[0]&&b[0]===q[0]&&q[1]-a[1]<.8){const k=(e.id||e.parentElement.id||e.parentElement.className)+' ['+momento+']';out[k]=[(out[k]?.[0]||0)+1,a[0],b[0]]}}}}}};
  giro(420,'partenza');PIL.corri(200,()=>{const u=d.U(),n=d.DIS.l[0].c.p,p=d.MZ.pos();return Math.hypot(n.x-p.x,n.z-p.z)<60});giro(420,'vicino');PIL.corri(120,()=>d.MZ.t==='eli'?d.VER.st==='su':d.REC.f>=3);giro(420,'recupero');return out});
 const L=Object.entries(r).filter(x=>x[1][0]>2);for(const[k,v]of L)console.log(`  ${v[0]} volte  ${k}  fra "${v[1]}" e "${v[2]}"`);console.log(L.length?'':'nessuna scritta che tremola');await b.close();process.exit(L.length?1:0)}).catch(e=>{console.log('KO',e.message.slice(0,900));process.exit(1)});
