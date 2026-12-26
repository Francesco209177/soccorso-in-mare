// Avvio comune per le prove: apre la pagina del progetto in Chromium con la grafica software, senza bisogno di un server.
// require('./lib.cjs')(cfg,{w,h,dpr,touch,soft,file}).then(async({b,p,OUT})=>{ ... ; await b.close() })
//   cfg finisce in window.__cfg: manual:1 (i fotogrammi li chiede la prova con __sim.frame), dw larghezza della cupola del cielo, px pixel massimi, lv livello di qualita' 0 (tutto) .. 7,
//   mod scafo, mondo 0..2, S {storm,rain,tod...}, sala:1 niente mare ne' cielo (parte in 3 secondi, per provare modelli da vicino)
//   o.soft 1: gli errori della pagina si stampano ma la prova continua
//   ALT=cartella nell'ambiente: i file che ci sono li' dentro vengono prima di quelli del progetto (per guardare un modello appena rifatto)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const RAD=process.env.ROOT||path.resolve(__dirname,'..'),OUT=path.join(__dirname,'foto');fs.mkdirSync(OUT,{recursive:true});
const TIPI={'.json':'application/json','.webp':'image/webp','.jpg':'image/jpeg','.png':'image/png','.mp3':'audio/mpeg','.woff2':'font/woff2','.js':'text/javascript','.wasm':'application/wasm','.html':'text/html; charset=utf-8'};
const RUMORE=/GPU stall|swiftshader|UniformsUtils|Failed to load|PIXEL_PACK|too many errors/i;
module.exports=async(cfg={},o={})=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']});
 const c=await b.newContext({viewport:{width:o.w||700,height:o.h||460},hasTouch:!!o.touch,isMobile:!!o.touch,deviceScaleFactor:o.dpr||1}),p=await c.newPage(),letti=new Set,manca=new Set;
 p.on('console',m=>{const t=m.text();if(RUMORE.test(t))return;console.log(m.type(),t.slice(0,1500));if(/Shader Error/.test(t)&&!o.soft)process.exit(2)});
 p.on('pageerror',e=>{console.log('ERRORE',e.name,e.message.slice(0,300),(e.stack||'').slice(0,900));if(!o.soft)process.exit(2)});
 await p.route('http://soccorso.test/**',r=>{const n=decodeURIComponent(new URL(r.request().url()).pathname),alt=process.env.ALT&&path.join(process.env.ALT,n),f=alt&&fs.existsSync(alt)&&fs.statSync(alt).isFile()?alt:path.join(RAD,n);if(!f.startsWith(alt||RAD)&&!f.startsWith(RAD)||!fs.existsSync(f)){manca.add(n);return r.fulfill({status:404,body:''})}letti.add(n);return r.fulfill({path:f,contentType:TIPI[path.extname(f)]||'application/octet-stream'})});
 await p.addInitScript(c=>{window.__cfg=c},{manual:1,dw:128,px:9000,lv:7,...cfg});
 await p.goto('http://soccorso.test/'+(o.file||'index.html'));await p.waitForFunction(()=>window.__sim||window.ready,null,{timeout:240000});
 return{b,p,OUT,letti,manca}};
