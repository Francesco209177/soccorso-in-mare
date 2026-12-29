/* ───────── LE VOCI: LA RADIO PARLA
   Ogni frase della radio e' registrata: voci.bin tiene gli mp3 uno in fila all'altro, voci.json dice dove comincia e quanto dura ognuno (chiave: chi parla + testo ripulito). Li fa pipeline/voci.py con voci italiane libere (LICENZE.md).
   Il gioco li scarica dopo l'ingresso alla base, ne decodifica uno alla volta poco prima che serva, e li fa passare per una radio vera: banda stretta, un filo di fruscio, il clic quando si preme e si lascia il tasto.
   Senza voci (file mancanti, volume a zero) resta la scritta, come prima. S.voc: volume, da 0 a 1. ───────── */
const VOCI=(()=>{const s={ix:null,bin:null,ora:null,manca:new Set(),dette:0},D=new Map();S.voc??=.9;let pr=null,B=null,ruT=0;
/* chi parla -> voce: c centrale, m medico, n verricellista e vedetta, o copilota, e chi sta alle macchine, i istruttore */
const CHI=[[/^Centrale|^Sala operativa|^Turno/,'c'],[/^Medico/,'m'],[/^Verricellista|^Vedetta|^Soccorritore/,'n'],[/^Copilota/,'o'],[/^Istruttore/,'i'],[/./,'e']],voce=chi=>CHI.find(q=>q[0].test(chi))[1];
const netto=t=>t.toLowerCase().replace(/[’‘]/g,"'").replace(/[^a-z0-9àèéìòùøï' ]+/g,' ').replace(/\s+/g,' ').trim(),chiave=(t,chi)=>voce(chi)+'|'+netto(t);
const carica=()=>pr??=(async()=>{const[a,b]=await Promise.all([fetch('voci.json'),fetch('voci.bin')]);if(!a.ok||!b.ok)throw Error('voci '+a.status);s.ix=await a.json();s.bin=await b.arrayBuffer()})().catch(e=>{console.warn('voci',e.message);s.no=1});
function clip(k){const q=s.ix?.f[k];if(!q||!AC||!s.bin)return null;let c=D.get(k);if(!c){c={b:null};D.set(k,c);AC.decodeAudioData(s.bin.slice(q[0],q[0]+q[1])).then(b=>{c.b=b},()=>{c.ko=1});if(D.size>40)D.delete(D.keys().next().value)}return c}
const prepara=(t,chi)=>{if(s.no||!(S.voc>0))return;const k=chiave(t,chi);if(s.ix&&!s.ix.f[k])s.manca.add(k);clip(k)};
/* la radio: un canale solo per tutte le voci, con il suo volume, fuori dal banco che si abbassa quando parla qualcuno */
function banco(){if(B||!AC||!SNB.A.out)return B;const A=SNB.A,f=(t,x,q)=>{const n=AC.createBiquadFilter();n.type=t;n.frequency.value=x;n.Q.value=q;return n},g=v=>{const n=AC.createGain();n.gain.value=v;return n};
 const in_=g(1),al=f('highpass',340,.8),ba=f('lowpass',3300,.7),pr=f('peaking',1750,.9),sh=AC.createWaveShaper(),co=AC.createDynamicsCompressor(),us=g(0),ru=g(0),fo=g(0);pr.gain.value=5;sh.curve=Float32Array.from({length:1025},(_,i)=>{const x=i/512-1;return Math.tanh(x*2.2)/Math.tanh(2.2)});
 co.threshold.value=-22;co.ratio.value=5;co.attack.value=.004;co.release.value=.12;in_.connect(al).connect(ba).connect(pr).connect(sh).connect(co).connect(us).connect(A.out);
 /* altoparlante della base: la stessa voce senza strozzarla, con la sala che rimbomba */const al2=f('highpass',220,.6),ba2=f('lowpass',4600,.5),de=AC.createDelay(.4),dg=g(.30);de.delayTime.value=.085;in_.connect(al2).connect(ba2).connect(fo).connect(A.out);ba2.connect(de).connect(dg).connect(fo);dg.connect(de);
 const n=AC.createBuffer(1,AC.sampleRate*1.5|0,AC.sampleRate),d=n.getChannelData(0);let l=0;for(let i=0;i<d.length;i++){l+=((Math.random()*2-1)-l)*.55;d[i]=l}const rs=AC.createBufferSource();rs.buffer=n;rs.loop=true;rs.connect(f('bandpass',1500,.6)).connect(ru).connect(A.out);rs.start();
 return B={in_,us,ru,fo}}
/* parla: torna quanti secondi dura (0 = niente voce, si usa la scritta e basta). amb 'base': dall'altoparlante, non dalla radio */
function parla(t,chi,amb=''){if(!AC||AC.state!=='running'||!(S.voc>0)||s.no||!sound)return 0;const k=chiave(t,chi),q=s.ix?.f[k];if(!q){if(s.ix)s.manca.add(k);return 0}const c=clip(k);if(!c||c.ko||!banco())return 0;zitta(.05);
 const T=AC.currentTime,me={k,on:1};s.ora=me;s.dette++;const vol=Math.pow(clamp(S.voc,0,1),1.4),via_=()=>{if(!me.on)return;const T=AC.currentTime+.02,src=AC.createBufferSource();src.buffer=c.b;me.src=src;const v=AC.createGain();src.connect(v).connect(B.in_);me.v=v;src.start(T+(amb?.05:.16));const du=c.b.duration+(amb?.05:.16);
   B.us.gain.setTargetAtTime(amb?0:1.55*vol,T,.01);B.fo.gain.setTargetAtTime(amb?1.15*vol:0,T,.01);if(!amb){const p=B.ru.gain;p.cancelScheduledValues(T);p.setValueAtTime(.10*vol,T);p.setTargetAtTime(.022*vol,T+.07,.03);p.setTargetAtTime(.12*vol,T+du+.05,.008);p.setTargetAtTime(0,T+du+.13,.02)}
   const d=SNB.A.duc.gain;d.cancelScheduledValues(T);d.setTargetAtTime(.55,T,.06);d.setTargetAtTime(1,T+du+.1,.35)};
 if(c.b)via_();else{let n=0;const a=()=>{if(!me.on)return;if(c.b)via_();else if(!c.ko&&++n<30)setTimeout(a,40)};a()}return q[2]+.25}
function zitta(q=.12){const o=s.ora;if(!o)return;o.on=0;s.ora=null;if(o.src&&AC){const T=AC.currentTime;try{o.v.gain.setTargetAtTime(0,T,q/3);o.src.stop(T+q*1.6);B.ru.gain.cancelScheduledValues(T);B.ru.gain.setTargetAtTime(0,T,.03)}catch(e){}}}
/* tutte le frasi di questa mappa, per pipeline/voci.py e per la prova che non ne manchi nessuna */
function elenco(){const l=[...frasiGioco(),...CHIAMATE.frasi(),...RITORNO.frasi(),...IND.frasi(),...STORIE.frasi(),...SCUOLA.frasi(),...TURNO.frasi(),...VED.frasi()],o=new Map();for(const[t,c]of l)o.set(chiave(t,c),t);return[...o]}
for(const i of['pVc'])setTimeout(()=>{const e=$(i),o=$('opVc');if(!e)return;const dico=()=>{e.value=Math.round(S.voc*100);o.textContent=Math.round(S.voc*100)+'%'};dico();e.oninput=()=>{S.voc=e.value/100;dico();save()}},0);
G.su('porto',()=>{setTimeout(carica,1800)});G.su('salpa',carica);G.su('entra',()=>zitta());
Object.assign(s,{carica,prepara,parla,zitta,elenco,chiave,voce,netto});return s})();
G.dev={...G.dev,VOCI};
