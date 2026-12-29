/* ───────── IL RITORNO: CHI E' STATO SALVATO VA CURATO
   Salire a bordo non basta. Ogni persona ha una condizione, d.cond (1 sta bene, 0 gravissima): il freddo la abbassa piano, i colpi la abbassano in fretta, il calore e le cure la rialzano.
   Correre accorcia il freddo ma aggiunge colpi; andare lisci il contrario: chi e' solo infreddolito conviene portarlo svelto, chi e' ferito piano. Ogni tanto chi e' a bordo ha bisogno di qualcosa
   (coperta, ossigeno, una voce): Spazio, entro pochi secondi. Nessuno muore a bordo: se va male arriva grave, e lo dicono la radio, l'esito e i punti (carriera.js). ───────── */
const RITORNO=(()=>{const s={sc:0,liv:0,col:0,bis:null},vP=V3(),aV=V3(),aM=V3();
/* da quale scossa in poi si sta male, in metri al secondo quadrato: ogni mezzo ha la sua */
const SO={eli:2.1,ved:4.6,gom:5.2,moto:5.6},F={bene:'Sta bene, ha solo freddo. Potete correre.',debole:'È stabile, ma debole. Andate via lisci, senza colpi.',grave:'È grave: ogni scossone peggiora le cose. Piano, molto piano.',piano:'Più piano: così peggiora.',su:'Va meglio. Continuate così.',giu:'Sta peggiorando. Dite all\'ambulanza di farsi trovare pronta.'},
 BI={coperta:['Coperta','trema forte','Coperta sistemata: si scalda'],ossigeno:['Ossigeno','respira male','Respira meglio'],voce:['Parlagli','si addormenta','È di nuovo con voi']};
const chi=()=>DIS.l.filter(d=>d.st==='bordo'),stato=d=>(d.cond??1)>.66?'stabile':d.cond>.33?'debole':'grave';
function sale(d){d.cond=clamp(.22+.78*(d.T-29.2)/6.2-(d.grave?.30:0),.14,1);d.t0=U.t;if(U.m_.eser){d.cond=1;return}if(RAD.q.length<3)radioDi(d.cond>.66?F.bene:d.cond>.40?F.debole:F.grave,'Medico di bordo')}
function bisogno(){const l=chi().filter(d=>d.cond<.97);if(!l.length)return;const d=l.sort((a,b)=>a.cond-b.cond)[0],k=d.T<33.4&&s.ub!=='coperta'?'coperta':d.cond<.52&&s.ub!=='ossigeno'?'ossigeno':s.ub==='voce'?'coperta':'voce';s.ub=k;s.bis={d,k,t:11};nota(880,.07,.05);nota(1175,.09,.05,.09);say(`${d.nome.charAt(0).toUpperCase()+d.nome.slice(1)} ${BI[k][1]}`,'',3.4)}
function cura(){const b=s.bis;if(!b)return;s.bis=null;s.tb=rnd(27,19);const q=mol('cura');b.d.cond=Math.min(1,b.d.cond+.085*(.6+.4*q));if(b.k==='coperta')b.d.T+=.22*q;SU.ok();say(BI[b.k][2],'bene',2.2);U.cure=(U.cure||0)+1;G.di('cura',b)}
function passo(dt){const u=U;if(!u||modo!=='uscita'||u.fine>1||dt<=0){s.bis=null;return}
 const v=MZ.vel(),k=MZ.pic||MZ.t;aV.copy(v).sub(vP).divideScalar(Math.max(dt,.004));vP.copy(v);if(aV.length()>60)aV.set(0,0,0);aM.lerp(aV,1-Math.exp(-dt*9));
 const l=chi();for(const d of l)if(d.cond===undefined)sale(d);if(!l.length||u.m_.eser){s.sc=0;return}
 const a=aM.length()+(MZ.t==='ved'?B.slam*3:0),so=SO[k];s.sc+=((a/so)-s.sc)*(1-Math.exp(-dt*2.2));const ex=Math.max(0,a/so-1),q=mol('cura'),mo=mol('morbido');let pg=0;
 for(const d of l){d.T+=(.35*(q-1))*dt/60*(d.T<36?1:0);const f=d.T<32.5?.0016*(32.5-d.T):0,h=Math.min(ex,1.6)*.034*mo*(d.grave?1.7:1)*(1.25-.5*d.cond);d.cond=clamp(d.cond+(.0022*q*(d.T>33?1:.4)-f-h)*dt,.04,1);pg=Math.max(pg,h*dt);
  const st=stato(d);if(d.st_&&st!==d.st_&&u.t-(d.tS||-99)>18){const gi=st==='grave'||d.st_==='stabile';d.tS=u.t;if(RAD.q.length<2)radioDi(gi?F.giu:F.su,'Medico di bordo')}d.st_=st;d.mente=Math.max(d.mente,.25+.6*d.cond)}
 s.col=s.col*Math.exp(-dt*.5)+pg;if(s.col>.030&&u.t>(s.tc||0)){s.tc=u.t+14;say('Troppi colpi: chi è a bordo sta peggio','male',2.8);if(u.t>(s.tp||0)&&RAD.q.length<2){s.tp=u.t+34;radioDi(F.piano,'Medico di bordo')}}
 if(u.fine===1&&!s.det&&!PG.vRit&&(s.tR=(s.tR||0)+dt)>5){s.det=1;PG.vRit=1;salva();say('Chi è a bordo sente ogni colpo: guarda «Viaggio» in alto a sinistra','',6)}
 // le richieste cominciano quando si torna: prima il soccorritore ha da fare in mare
 if(s.bis){if((s.bis.t-=dt)<=0||s.bis.d.st!=='bordo'){if(s.bis.d.st==='bordo')s.bis.d.cond=Math.max(.04,s.bis.d.cond-.05);s.bis=null;s.tb=rnd(20,14)}}else if(u.fine===1&&(s.tb=(s.tb??7)-dt)<=0){s.tb=rnd(27,19);bisogno()}}
G.su('entra',()=>{Object.assign(s,{sc:0,col:0,bis:null,tb:undefined,ub:'',tc:0,tp:0,tR:0});vP.set(0,0,0);aM.set(0,0,0)});
azione('cura',{testo:()=>s.bis?BI[s.bis.k][0]:'',sotto:()=>s.bis?BI[s.bis.k][1]:'',tasto:'Space',lettera:'Spazio',rosso:1,quando:()=>!!s.bis,fai:cura});
/* a schermo: com'e' il viaggio per chi sta dentro */
const PA=['liscio','mosso','duro'];let hT_=0;function hud_(dt){if((hT_-=dt)>0)return;hT_=.12;const e=$('bSco'),u=U,on=!!(u&&modo==='uscita'&&u.fine<2&&!u.m_.eser&&chi().length);e.hidden=!on;if(!on)return;const x=clamp(s.sc,0,2),i=x<.72?0:x<1.05?1:2;tx('gSc',PA[i]);e.lastElementChild.firstChild.style.transform=`scaleX(${clamp(x/1.6,.03,1).toFixed(3)})`;e.className='bar'+(i===2?' male':i===1?' giallo':' ok')}
G.ogni.push(dt=>{passo(dt);hud_(dt)});
const frasi=()=>Object.values(F).map(t=>[t,'Medico di bordo']);
Object.assign(s,{chi,stato,sale,cura,bisogno,frasi,SO});return s})();
G.dev={...G.dev,RITORNO};
