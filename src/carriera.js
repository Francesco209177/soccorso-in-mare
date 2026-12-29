/* ───────── CARRIERA CHE SERVE IN MARE: PUNTI E OFFICINA
   Ogni persona riportata a terra vale punti, di piu' se la chiamata era difficile (CHIAMATE.peso) e se arriva in buone condizioni (ritorno.js). I punti (PG.punti) si spendono in officina, scheda Mezzi della lobby:
   sei lavori per mezzo, tre livelli ciascuno (PG.off[mezzo][lavoro]). Ogni livello cambia davvero il mezzo: passa da mol(), i moltiplicatori che fisica, faro, termocamera, verricello e danni gia' chiedono. ───────── */
const OFFICINA=(()=>{const s={},COSTO=[120,260,460];
/* n nome, m moltiplicatori per livello 0-3 di ogni chiave che tocca, d cosa si legge (il numero e' del livello che si compra) */
const pc=(a,t)=>a.slice(1).map(v=>t.replace('#',String(Math.round(Math.abs(v-1)*100))));
const L={
 motore:{n:{eli:'Turbine',ved:'Motori',gom:'Fuoribordo',moto:'Idrogetto'},m:{spinta:[1,1.14,1.29,1.45],aero:[1,1.13,1.26,1.40]},d:['Più veloce del 7%','Più veloce del 14%','Più veloce del 20%'],v:[0,7,14,20]},
 faro:{n:'Faro cercatore',m:{faro:[1,1.45,2.0,2.8],vista:[1,1.09,1.18,1.28]},d:['Luce più forte: si vede il 9% più lontano','Luce più forte: si vede il 18% più lontano','Luce più forte: si vede il 28% più lontano']},
 visore:{n:'Termocamera',m:{visore:[1,1.18,1.36,1.55]},d:pc([1,1.18,1.36,1.55],'Trova chi è in acqua il #% più lontano')},
 recupero:{n:{eli:'Verricello',ved:'Varco di recupero',gom:'Recupero a braccia',moto:'Barella'},m:{recupero:[1,1.14,1.28,1.42]},d:{eli:['Cavo più svelto del 14%','Cavo più svelto del 28%','Cavo più svelto del 42%'],x:['Recupero più svelto del 14%','Recupero più svelto del 28%','Recupero più svelto del 42%']}},
 cura:{n:{eli:'Infermeria di bordo',ved:'Riparo riscaldato',gom:'Coperte e borraccia',moto:'Sacco termico'},m:{cura:[1,1.35,1.75,2.2],morbido:[1,.86,.74,.62]},d:['Chi è a bordo si scalda prima e soffre meno i colpi','Scalda molto di più, i colpi si sentono un quarto in meno','Il massimo: calore doppio, colpi attutiti']},
 scafo:{n:{eli:'Cellula rinforzata',ved:'Scafo rinforzato',gom:'Tubolari nuovi',moto:'Scafo rinforzato'},m:{danno:[1,.82,.66,.52]},d:pc([1,.82,.66,.52],'I danni calano del #%')},
 serbatoio:{n:'Serbatoi',m:{serbatoio:[1,1.2,1.4,1.65]},d:pc([1,1.2,1.4,1.65],'Autonomia: +#%')}};
const PER={eli:['motore','faro','visore','recupero','cura','serbatoio'],ved:['motore','faro','visore','recupero','cura','scafo'],gom:['motore','faro','visore','recupero','cura','scafo'],moto:['motore','faro','visore','recupero','cura','scafo']};
const nome=(f,k)=>typeof L[f].n==='string'?L[f].n:L[f].n[k],testo=(f,k,l)=>{const d=L[f].d;return(Array.isArray(d)?d:d[k]||d.x)[l]};
const liv=(k,f)=>PG.off?.[k]?.[f]|0,mezzo=()=>MZ.pic||MZ.t;
/* le chiavi che ogni lavoro tocca, girate: chiave -> lavoro */
const DI={};for(const f in L)for(const c in L[f].m)DI[c]=f;
G.mol.push(c=>{const f=DI[c];if(!f||modo!=='uscita'&&modo!=='esito')return;const l=liv(mezzo(),f);return l?L[f].m[c][l]:undefined});
/* ── punti di un'uscita: righe da mostrare e totale ── */
function conto(u,l){const m=u.m_,R=[];if(m.eser)return{R,t:0};const p=CHIAMATE.peso(m,PG.mare),sa=l.filter(d=>d.st==='bordo');let t=0;const piu=(n,v)=>{v=Math.round(v/5)*5;if(!v)return;t+=v;R.push([n,v])};
 if(sa.length){piu(sa.length>1?`${['','','Due','Tre','Quattro'][sa.length]||sa.length} persone salvate`:'Una persona salvata',sa.length*100*p);
  const b=sa.filter(d=>(d.cond??1)>.66).length,g=sa.filter(d=>(d.cond??1)<=.33).length;piu('Arrivate in buone condizioni'.replace('Arrivate',sa.length>1&&b>1?'Arrivate':'Arrivo'),b*25);if(g)piu('Arrivo in condizioni gravi',-g*25);
  if(sa.length===l.length&&u.tRit&&u.tRit<300)piu('Ricerca svelta',u.tRit<200?45:25);if(u.piu&&sa.length===l.length)piu('Nessuno lasciato indietro',40)}
 if(u.ferite>12)piu('Riparazioni al mezzo',-Math.min(t*.4,(u.ferite-10)*.7));return{R,t:Math.max(0,t)}}
function incassa(u,l){const c=conto(u,l);PG.punti=(PG.punti|0)+c.t;PG.puntiT=(PG.puntiT|0)+c.t;return c}
/* ── officina ── */
function compra(k,f){const l=liv(k,f),c=COSTO[l];if(l>=3||(PG.punti|0)<c)return 0;PG.punti-=c;((PG.off??={})[k]??={})[f]=l+1;salva();s.fatto={k,f};return 1}
const segno='<svg viewBox="0 0 34 10" aria-hidden="true">'+[0,1,2].map(i=>`<path d="M${i*12+2} 9 ${i*12+5} 1h6l-3 8z"/>`).join('')+'</svg>';
function dis(){const e=$('offL');if(!e)return;const k=PG.mez,pu=PG.punti|0;tx('lobPu',mig(pu)+(pu===1?' punto':' punti'));e.textContent='';for(const f of PER[k]){const l=liv(k,f),r=mk('li',l>=3?'max':'');r.innerHTML=segno;[...r.querySelectorAll('path')].forEach((q,i)=>q.classList.toggle('on',i<l));if(s.fatto?.k===k&&s.fatto.f===f)r.classList.add('nuovo');
  r.append(mk('b','',nome(f,k)),mk('span','',l>=3?testo(f,k,2):testo(f,k,l)));if(l<3){const c=COSTO[l],b=mk('button','',String(c));b.disabled=pu<c;b.title=pu<c?`Mancano ${c-pu} punti`:`Monta: ${testo(f,k,l).toLowerCase()}`;b.setAttribute('aria-label',`${nome(f,k)}, livello ${l+1}, ${c} punti`);b.onclick=()=>{if(compra(k,f)){SU.ok?.();nota(520,.09,.06);nota(780,.12,.05,.08);LOB.scheda();s.fatto=null}};r.append(b)}else r.append(mk('em','','al massimo'));e.append(r)}
 tx('offN',pu>=COSTO[0]||PG.puntiT?'I lavori restano sul mezzo e si sentono in mare.':'I punti si guadagnano salvando persone: più la chiamata è difficile, più valgono.')}
/* quello che si legge del mezzo tiene conto dei lavori: velocita' in nodi, autonomia, barre */
const V0={eli:140,ved:25,gom:38,moto:42};
const velo=k=>Math.round(V0[k]*(1+L.motore.v[liv(k,'motore')]/100))+' nodi',auto=(k,a)=>k==='eli'&&liv(k,'serbatoio')?Math.round(16*L.serbatoio.m.serbatoio[liv(k,'serbatoio')])+' minuti':a,totale=k=>PER[k].reduce((a,f)=>a+liv(k,f),0);
G.su('salpa',u=>{if(MZ.t==='eli')ELI.auton*=mol('serbatoio')});
Object.assign(s,{L,PER,COSTO,liv,conto,incassa,compra,dis,velo,auto,totale,nome});return s})();
G.dev={...G.dev,OFFICINA};
