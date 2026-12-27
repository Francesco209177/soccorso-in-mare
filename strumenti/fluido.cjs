// Prova di fluidita': gioca missioni intere a 60 fotogrammi al secondo e, a ogni fotogramma, misura telecamera, mezzi, gancio, e mani, piedi, testa e bacino di ogni persona.
// Tutto cio' che salta (cambia velocita' di colpo fra un fotogramma e il successivo, piu' di quanto un corpo vero possa fare) finisce nell'elenco, con il momento e la fase.
//   node strumenti/fluido.cjs                        quattro missioni in parallelo
//   node strumenti/fluido.cjs eli uomo 1 [vista]     una sola: mezzo, chiamata, mare 0..2, vista 0 da dietro, 1 dentro, 2 portellone o varco, 4 dall'alto
//   SOGLIA=1 piu' severa (di solito 1.5: sotto restano solo contatti veri, come l'ingresso in acqua o le ruote che toccano); il colpo di un'onda anomala scuote apposta la camera e non conta
const fs=require('fs'),path=require('path'),leggi=f=>fs.readFileSync(path.join(__dirname,f),'utf8'),[,,ME,MI,MA,VI]=process.argv;
if(!ME){const{spawn}=require('child_process');const l=[['eli','uomo',1,0],['ved','uomo',1,0],['eli','aereo',1,2],['ved','aereo',1,2]];let n=l.length,ko=0;for(const a of l){const p=spawn(process.execPath,[__filename,...a.map(String)]);let t='';p.stdout.on('data',d=>t+=d);p.stderr.on('data',d=>t+=d);p.on('close',c=>{ko+=c?1:0;console.log('── '+a.join(' ')+'\n'+t.trim());if(!--n){console.log(ko?'CI SONO SALTI':'TUTTO FLUIDO');process.exit(ko?1:0)}})}}
else require('./lib.cjs')({lv:7,px:9000},{w:640,h:360}).then(async({b,p})=>{const T0=Date.now();
 await p.evaluate(leggi('mare_cpu.js'));await p.evaluate(leggi('pilota.js'));
 const modo=m=>p.waitForFunction(m=>__sim.G.dev.modo()===m&&!__sim.G.dev.occupato(),m,{timeout:150000});
 await p.evaluate(()=>{__cfg.skip=1;__sim.G.dev.alPorto()});await modo('porto');
 await p.evaluate(([e,i,m,v])=>{const d=__sim.G.dev;d.PG.mez=e;d.PG.mis=i;d.PG.mare=+m;d.PG.lampi=0;d.salpa();window.VI_=+v||0},[ME,MI||'uomo',MA??1,VI??0]);await modo('uscita');
 await p.evaluate(so=>{const s=__sim,d=s.G.dev,DT=1/60,E=window.SALTI={},st={},V=s.V,a=V(),v=V(),q0=s.camera.quaternion.clone();let n=0;
  const seg=(k,x,di)=>{const f=d.U()?.t??0,e=E[k]??={n:0,max:0,t:[]};e.n++;if(x>e.max){e.max=x;e.di=di}if(e.t.length<6&&(!e.t.length||f-e.t[e.t.length-1]>.4))e.t.push(+f.toFixed(1))};
  // punto: differenza seconda fra tre fotogrammi, in metri. lib: cambio voluto, si riparte da capo
  const punto=(k,x,y,z,lim,fase)=>{const o=st[k]??={i:0,v:[]};if(!(isFinite(x)&&isFinite(y)&&isFinite(z))){seg('NUMERO SBAGLIATO '+k,1);return}o.v.push([x,y,z]);if(o.v.length>3)o.v.shift();o.i++;if(o.i<4)return;const[A,B,C]=o.v,j=Math.hypot(C[0]-2*B[0]+A[0],C[1]-2*B[1]+A[1],C[2]-2*B[2]+A[2]);if(j>lim*so)seg(k+' ['+fase+']',j,'m')};
  const giro=(k,q,lim,fase)=>{const o=st[k]??={i:0};const c=q.clone();if(o.q){const w=c.clone().multiply(o.q.clone().invert());if(w.w<0)w.set(-w.x,-w.y,-w.z,-w.w);const r=[2*w.x,2*w.y,2*w.z];if(o.r&&++o.i>2){const j=Math.hypot(r[0]-o.r[0],r[1]-o.r[1],r[2]-o.r[2]);if(j>lim*so)seg(k+' ['+fase+']',j,'rad')}o.r=r}o.q=c};
  const zero=k=>{for(const n in st)if(n.startsWith(k))delete st[n]};
  const OS=[['bacino',.04],['testa',.05],['manS',.08],['manD',.08],['pieS',.08],['pieD',.08]],vis={};
  const persona=(k,P,fase)=>{if(!P)return;let vi=P.g.visible,g=P.g.parent;while(g&&vi){vi=g.visible;g=g.parent}const o=vis[k]??={v:vi,n:0,t:-9};if(o.v!==vi){o.v=vi;const t=d.U()?.t??0;if(t-o.t<1.2)seg('LAMPEGGIA '+k+' ['+fase+']',1,'volte');o.t=t;zero(k+' ')}if(!vi)return;P.g.updateWorldMatrix(true,true);for(const[b,l]of OS){const i=P.i(b);if(i===undefined||!P.b[i])continue;a.setFromMatrixPosition(P.b[i].matrixWorld);punto(k+' '+b,a.x,a.y,a.z,l,fase)}};
  let cu=-1,cg=null,cn=0,riposo=0;
  window.MISURA=()=>{const u=d.U();if(!u)return;n++;const el=d.MZ.t==='eli',X=d.ELI,W=d.VER,R=d.REC;if(s.S.cam!==VI_&&n<4){s.S.cam=VI_}
   s.camStep(DT);const c=s.camera;const fase=el?'cavo '+W.st+(X.terra?' a terra':''):'recupero '+R.f;
   {const nv=(s.S.cam===1||s.S.cam===3)&&el&&W.nuoto&&W.vn?1:0;if(cu!==s.S.cam||cg!==s.G.cam||cn!==nv){cu=s.S.cam;cg=s.G.cam;cn=nv;riposo=3;zero('telecamera')}}
   if(s.G.shake>.2)riposo=20;if(riposo>0){riposo--;if(!riposo)zero('telecamera')}else{punto('telecamera posto',c.position.x,c.position.y,c.position.z,.05,fase);giro('telecamera giro',c.quaternion,.010,fase)}
   if(el){punto('elicottero',X.p.x,X.p.y,X.p.z,.024,fase);giro('elicottero giro',X.q,.008,fase);if(W.on){const h_=W.S?.P.g;if(h_&&W.st!=='bordo'&&W.st!=='pronto'){h_.getWorldPosition(v);punto('gancio',v.x,v.y,v.z,.045,'cavo')}else zero('gancio');persona('soccorritore',W.S?.P,fase)}else zero('gancio');persona('operatore',X.ope,fase)}
   else{punto('motovedetta',s.B.p.x,s.B.p.y,s.B.p.z,.03,fase);giro('motovedetta giro',s.B.q,.010,fase);d.VED.mozzi?.forEach((m,i)=>persona('mozzo'+i,m.P,fase+' '+m.st))}
   d.DIS.l.forEach((x,i)=>{const D=c.position.distanceTo(x.c.p);if(D<90||x.st!=='acqua')persona('naufrago'+i,x.n.P,fase+' '+x.st);else zero('naufrago'+i+' ')})}},+(process.env.SOGLIA||1.5));
 let r;for(let i=0;i<60;i++){r=await p.evaluate(()=>{PIL.corri(8,u=>{if(!u||u.fine>1)return true;MISURA()},1/60);const u=__sim.G.dev.U();return{t:u.t|0,fine:u.fine,salvi:__sim.G.dev.DIS.l.filter(d=>d.st==='bordo').length}});if(r.fine>1||r.t>900||Date.now()-T0>400000)break}
 const S=await p.evaluate(()=>SALTI),L=Object.entries(S).sort((a,b)=>b[1].max*Math.sqrt(b[1].n)-a[1].max*Math.sqrt(a[1].n));
 console.log(`${((Date.now()-T0)/1000).toFixed(0)} s, gioco ${r.t} s, fine ${r.fine}, a bordo ${r.salvi}, tipi di salto: ${L.length}`);for(const[k,e]of L.slice(0,+(process.env.RIGHE||26)))console.log(`  ${String(e.n).padStart(5)} volte  max ${e.max.toFixed(3)} ${e.di||''}  ${k}  a ${e.t.join(', ')} s`);
 await b.close();process.exit(L.length?1:0)}).catch(e=>{console.log('KO',e.message.slice(0,900));process.exit(1)});
