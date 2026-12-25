/* ───────── Tutorial: la prima uscita insieme a Berto della bottega (motore, timone, carta, canna, sub, rientro), poi il giro del porto pagina per pagina.
   Dopo, brevi lezioni la prima volta che capita qualcosa: reti, riva, burrasca, onda anomala, SOS, guasti. Solo su computer ───────── */
const TUT=(()=>{
const s={on:0,L:null,i:-1,t:0,ok:0,x:{},mare:0,giro:0,lez:'',co:[],fa:null},si=!mobile,giu_=new Set();let E=null;
const lez=()=>PG.lez??={},el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e},wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
/* chi ha detto di no non viene piu' disturbato; chi gioca da un pezzo vede le lezioni solo se ha fatto il tutorial */
const vuole=()=>si&&!mobile&&(!cfg.manual||cfg.tut)&&(PG.tu===2||PG.tu!==1&&PG.n<4);
const nodi=()=>Math.abs(B.spd)*1.944,LS=LEN.st;
/* ── tasti disegnati: si accendono quando li premi. ms md mr = mouse sinistro, destro, rotella; mt = trascina */
const COD={W:'KeyW',A:'KeyA',S:'KeyS',D:'KeyD',C:'KeyC',M:'KeyM',E:'KeyE',Q:'KeyQ',X:'KeyX',V:'KeyV',Spazio:'Space',Maiusc:'ShiftLeft',Esc:'Escape','2':'Digit2'},TOPO={ms:['sinistro','M12 2.500a7.500 7.500 0 0 0-7.500 7.500v1H12z'],md:['destro','M12 2.500a7.500 7.500 0 0 1 7.500 7.500v1H12z'],mr:['rotella','M10.700 5h2.600v5h-2.600z'],mt:['trascina','']};
const tasto_=([k,t])=>{const w=el('span','ttT');if(TOPO[k]){const[n,d]=TOPO[k],b=el('i','ttM');b.dataset.k=k;b.innerHTML=`<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4.500" y="2.500" width="15" height="19" rx="7.500"/><path d="M12 2.500V11M4.500 11h15"/>${d?`<path class="p" d="${d}"/>`:'<path class="f" d="M1 12.500l2-2M1 12.500l2 2M23 12.500l-2-2M23 12.500l-2 2"/>'}</svg>`;b.title='Mouse, '+n;w.append(b)}else{const b=el('kbd','',k);b.dataset.k=COD[k]||k;if(k.length>2)b.className='l';w.append(b)}if(t)w.append(el('em','',t));return w};
const accendi=(k,v)=>{v?giu_.add(k):giu_.delete(k);E?.k.querySelectorAll(`[data-k="${k}"]`).forEach(b=>b.classList.toggle('giu',!!v))};
if(si){addEventListener('keydown',e=>accendi(e.code==='ShiftRight'?'ShiftLeft':e.code,1),true);addEventListener('keyup',e=>accendi(e.code==='ShiftRight'?'ShiftLeft':e.code,0),true);const m=e=>{if(e.pointerType==='mouse'){accendi('ms',e.buttons&1);accendi('md',e.buttons&2);if(e.type!=='pointermove')accendi('mt',e.buttons&1)}};for(const t of['pointerdown','pointerup','pointermove'])addEventListener(t,m,true);let r=0;addEventListener('wheel',()=>{accendi('mr',1);clearTimeout(r);r=setTimeout(()=>accendi('mr',0),180)},{capture:true,passive:true})}
/* ── cartello */
function crea(){if(E)return;const c=el('section','tt');c.id='tt';c.hidden=true;c.setAttribute('aria-label','Tutorial');c.setAttribute('aria-live','polite');const h=el('header'),d=el('div'),t=el('b'),n=el('small');d.append(n,t);h.append(el('i','ttF'),d);const p=el('p'),k=el('div','ttK'),u=el('ul'),f=el('footer'),a=el('button','ttA','Avanti'),z=el('button','ttZ','Salta il tutorial'),b=el('u','ttP');a.type=z.type='button';b.append(el('i'));f.append(z,a);c.append(b,h,p,k,u,f);document.body.append(c);a.onclick=()=>{a.blur();const o=s.L?.[s.i];o?.clic?o.clic():avanti(1)};z.onclick=()=>{z.blur();salta()};for(const q of['pointerdown','pointerup'])c.addEventListener(q,e=>e.stopPropagation());
 const v=el('div');v.id='ttV';v.hidden=true;const x=el('div');x.id='ttX';x.hidden=true;document.body.append(x,v);E={c,n,t,p,k,u,a,z,b:b.firstChild,v,x}}
const testo=v=>typeof v==='function'?v():v;
function mostra(o){crea();const n=s.L.length;s.x={};s.t=0;s.ok=0;s.co=(o.c||[]).map(c=>({f:c[1],v:0}));E.c.hidden=false;E.c.className='tt '+(o.p||s.pos||'')+(s.lez?' lez':'');void E.c.offsetWidth;E.c.classList.add('va');E.n.textContent=s.lez?'Berto consiglia':s.giro?`Il porto, ${s.i+1} di ${n}`:`Berto, ${s.i+1} di ${n}`;E.t.textContent=testo(o.t);E.p.textContent=testo(o.d);
 E.k.textContent='';E.k.hidden=!o.k;for(const k of o.k||[])E.k.append(tasto_(Array.isArray(k)?k:[k]));E.u.textContent='';E.u.hidden=!(o.c?.length>1||o.c&&o.mc);(o.c||[]).forEach((c,i)=>{const l=el('li','',testo(c[0]));E.u.append(l);s.co[i].e=l});
 E.a.hidden=!o.b;E.a.textContent=o.b||'';E.z.hidden=!!o.nz;E.z.textContent=s.lez?'Niente consigli':s.giro?'Chiudi':'Salta il tutorial';E.b.style.transform=`scaleX(${s.lez&&n<2?0:s.i/n})`;document.body.classList.toggle('ttseg',!!o.seg);luci_(o.hl);o.in?.(s.x);detta(o);if(o.b&&s.giro)E.a.focus({preventScroll:true});punta_()}
/* Berto lo dice anche a voce: di persona nella prima uscita e in porto, per radio quando si e' soli in mare o sott'acqua */
function detta(o){const k=o.v||(s.giro||s.lez?'':'t.'+o.id),k2=s.perso&&o.id==='lancio'?'t.perso':k;s.perso=0;if(!k2)return VOX.zitto('berto');const sott=!!G.sott,qui=s.mare&&!sott&&modo==='uscita';VOX.berto(k2,{radio:sott||!s.mare&&modo==='uscita'?1:0,p:qui?o=>BERTO.testa(o)||V3(0,1.4,1.3).applyQuaternion(B.q).add(B.p):null,g:qui?1.25:1,vicino:22,dopo:VOX.ora.berto?.k==='t.ciao'||s.i===0&&VOX.coda?1:0,scade:s.i===0?16:7,vale:()=>s.on&&s.L?.[s.i]===o});if(o.id==='banco'&&s.fq)BERTO.indica(V3(s.fq.x,2,s.fq.z),5);if(o.id==='foto')BERTO.gioia(4);if(o.id==='rientro')BERTO.indica(V3(0,2,0),4)}
/* riflettore sulla cosa di cui si parla (solo in porto) */
function punta_(){const o=s.L?.[s.i],q=o?.sel&&document.querySelector(o.sel);E.x.hidden=!s.giro;if(!q||!q.offsetWidth){E.v.hidden=true;if(s.giro)E.c.style.cssText='left:50%;top:auto;bottom:7vh;transform:translateX(-50%)';else E.c.style.cssText='';return}
 const r=q.getBoundingClientRect(),m=o.m??8;E.v.hidden=false;E.v.className=o.sez?'pag':'';E.v.style.cssText=`left:${r.left-m}px;top:${r.top-m}px;width:${r.width+m*2}px;height:${r.height+m*2}px`;const w=E.c.offsetWidth,h=E.c.offsetHeight,W=innerWidth,H=innerHeight;let sx=20,dx=W-20;const P=$('lbP'),L=$('lbL');if(P&&!P.hidden&&!P.contains(q))sx=P.offsetLeft+P.offsetWidth+18;if(L&&!L.hidden)dx=L.offsetLeft-18;
 let x=clamp(r.left+r.width/2-w/2,sx,Math.max(sx,dx-w)),y;if(o.lato==='d'&&r.right+w+30<W){x=r.right+22;y=clamp(r.top+r.height/2-h/2,96,H-h-20)}else if(o.lato==='s'&&r.left-w-30>0){x=r.left-w-22;y=clamp(r.top+r.height/2-h/2,96,H-h-20)}else y=o.sez==='N'?H-h-34:r.bottom+22+h<H?r.bottom+22:Math.max(16,r.top-h-22);if(o.sez==='N')x=(sx+dx-w)/2;E.c.style.cssText=`left:${x}px;top:${y}px;bottom:auto;right:auto`}
addEventListener('resize',()=>{if(s.on&&s.giro)punta_()});
const suono_=k=>{if(!AC||AC.state!=='running')return;try{k?(nota(660,.10,.045),nota(990,.20,.045,.09)):nota(880,.06,.03)}catch(e){}};
/* fa pulsare il bottone a schermo di cui si parla */
const luci_=q=>{document.querySelectorAll('.tthl').forEach(e=>e.classList.remove('tthl'));if(q)document.querySelectorAll(q).forEach(e=>e.classList.add('tthl'))};
function vai(L,i=0){s.L=L;s.on=1;s.i=i;mostra(L[i])}
function avanti(cl){if(!s.on)return;const o=s.L[s.i];o.fuori?.(s.x,cl);if(!s.on)return;let j=s.i+1;while(j<s.L.length&&s.L[j].se&&!s.L[j].se())j++;if(j>=s.L.length)return fine();s.i=j;mostra(s.L[j])}
const vaiA=id=>{const j=s.L.findIndex(o=>o.id===id);if(j>=0&&j!==s.i){s.i=j;mostra(s.L[j])}};
function spegni(){s.on=0;VOX.zitto('berto');s.L=null;s.giro=0;s.lez='';faro(0);luci_();document.body.classList.remove('ttseg');if(E){E.c.hidden=true;E.c.classList.remove('va');E.v.hidden=E.x.hidden=true}}
function fine(){const f=s.fa;s.fa=null;const g=s.giro,l=s.lez;spegni();if(l){lez()[l]=1;salva()}f?.();if(g)benvenuto(1)}
function salta(){const l=s.lez,g=s.giro,m=s.mare;s.fa=null;spegni();if(l){PG.tu=1;lez()[l]=1;salva();if(modo==='uscita'||modo==='riva')say('Va bene: niente più consigli','',2.4);return}if(g){PG.tu=2;salva();scheda('');return}if(m){libera();PG.tu=1;salva();say('Il mare è tuo. I comandi li ritrovi nella pausa','bene',4)}}
/* finito o saltato a meta': l'uscita diventa una come le altre, col suo tempo e i suoi guai */
function libera(){s.mare=0;document.body.classList.remove('tuto');const u=U;if(!u?.tut)return;u.tut=0;u.z=u.z0||u.z;if(u.ma)Object.assign(u.ma,{nC:1,pro:46,cT:70})}
/* ── faro di luce sul banco da raggiungere */
let faM=null;function faro(q){if(!q){if(faM)faM.visible=false;s.fq=null;return}if(!faM){const g=new T.CylinderGeometry(1,1,1,72,1,true);g.translate(0,.5,0);faM=new T.Mesh(g,new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{time:uT,k:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform float time,k;void main(){float o=fract(u.y*1.4-time*.22),a=pow(1.-u.y,2.2)*(.42+.08*sin(u.x*75.4+time*1.1)+.06*sin(u.x*188.-time*1.7))+smoothstep(.13,.07,u.y)*.42+smoothstep(.10,.0,abs(o-.5))*.16*(1.-u.y);gl_FragColor=vec4(vec3(1.,.60,.09)*k,min(a*1.25,.88));}'}));faM.frustumCulled=false;faM.renderOrder=6;faM.layers.set(0);scene.add(faM)}s.fq=q;faM.visible=true}
const dentro_=(q,m=1)=>q&&Math.hypot(q.x-B.p.x,q.z-B.p.z)<q.r*m;
/* ── la prima uscita */
const lontano=()=>U&&modo==='uscita';
const CANNA_=[
 {id:'canna',hl:'#az_lenza',t:'Prendi la canna',d:'Da fermo premi E: la barca si spegne e hai la canna in mano.',k:[['E','canna']],c:[['Canna in mano',()=>LS.on]]},
 {id:'esca',hl:'#leE',t:'Scegli l\'esca',d:'C apre la scatola delle esche. Ogni esca piace a pesci diversi e va mossa a modo suo: c\'è scritto sotto. Con 1 e 2 cambi canna.',k:[['C','esche']],c:[['Apri la scatola',x=>x.a||(x.a=CAS.on)],['Prendine una o richiudi',x=>x.a&&!CAS.on]],b:'Va bene questa'},
 {id:'lancio',t:'Lancia',d:'Tieni premuto il tasto sinistro per caricare, poi lascialo. A e D ti girano verso il punto dove vuoi lanciare.',k:[['ms','carica e lascia'],'A','D'],c:[['Esca in acqua',()=>LS.f==='acqua']]},
 {id:'ferra',t:'Fallo abboccare',d:()=>LS.eq?'Aspetta che il galleggiante vada sotto, poi dai un colpo col tasto destro. Subito, né prima né dopo.':'Recupera piano col tasto sinistro, a tratti. Quando leggi Ferra dai un colpo col tasto destro: subito.',k:[['ms','recupera'],['md','ferra']],c:[['Pesce allamato',()=>LS.f==='lotta'||LS.f==='guadino'||LS.f==='foto']]},
 {id:'lotta',hl:'#leT',t:'Tiralo su',d:'Sinistro recupera, destro alza la canna. Se la barra va nel rosso lascia tutto e fallo sfogare, se no la lenza si spezza. Quando è sotto la barca premi E.',k:[['ms','recupera'],['md','alza'],['E','guadino']],c:[['Pesce a bordo',()=>LS.f==='foto']]},
 {id:'foto',p:'ds',t:'Eccolo!',d:'Specie, peso e quanto vale. E lo tieni, X lo rimetti in acqua. Ogni specie nuova finisce nel tuo album.',k:[['E','tieni'],['X','libera']],c:[['Decidi tu',x=>LS.f!=='foto'&&s.t>.4]]},
 {id:'posa',t:'Pesca finché vuoi',d:'Puoi lanciare di nuovo. Quando hai finito, E mette via la canna.',k:[['E','posa la canna']],c:[['Canna riposta',()=>!LS.on]]}];
const SUBL=[
 {id:'nuota',p:'su',t:'Nuota',d:'W va dove guardi, A e D di lato, il mouse gira la testa. Spazio sale, C scende, Maiusc dà lo scatto ma consuma aria.',k:['W','A','S','D',['mt','guarda'],['Spazio','su'],['C','giù']],c:[['Allontanati dalla barca',x=>{const p=s.sub?.p;if(!p)return 0;x.p??=p.clone();return x.p.distanceTo(p)>6}]]},
 {id:'fuc',p:'su',t:'Il fucile',d:'Tieni il destro per mirare con calma, il sinistro spara, R ricarica. Mira alla testa: un colpo solo basta. Q passa alla lenza a mano.',k:[['md','mira'],['ms','spara']],b:'Ho capito'},
 {id:'aria',p:'su',t:'L\'aria finisce',d:'Il cerchio in alto è l\'ossigeno. Quando cala, sali: Spazio fino in superficie, nuota alla scaletta e tieni E per salire a bordo.',k:[['Spazio','sali'],['E','scaletta']],c:[['Torna a bordo',()=>!G.sott&&G.att!=='sub'&&modo==='uscita'&&!occupato]]}];
const MARE=[
 {id:'gas',t:'Dai gas',d:'Tieni premuto W: la manetta sale e la barca parte. S toglie gas, e se insisti va indietro.',k:[['W','gas'],['S','freno']],c:[['Arriva a 6 nodi',()=>nodi()>6]],in(){thrS(0)}},
 {id:'timone',t:'Vira',d:'A e D girano il timone. Più corri, più la barca risponde.',k:[['A','sinistra'],['D','dritta']],ogni(x){const g=giro_(x);x.s=(x.s||0)+Math.max(0,g);x.d=(x.d||0)+Math.max(0,-g)},c:[['Vira a sinistra',x=>x.s>.40],['Vira a dritta',x=>x.d>.40]]},
 {id:'vista',t:'Guardati intorno',d:'Trascina col mouse per girare la vista, con la rotella ti avvicini. C cambia inquadratura: c\'è anche quella dagli occhi di chi timona.',k:[['mt','trascina'],['mr','avvicina'],['C','camera']],ogni(x){const y=O.yaw;x.y??=y;x.c??=S.cam;x.m=(x.m||0)+(ptr.size?Math.abs(y-x.y):0);x.y=y},c:[['Gira la vista',x=>x.m>.35],['Cambia camera',x=>S.cam!==x.c]],fuori(){if(S.cam){S.cam=0;ui()}}},
 {id:'carta',t:'La carta nautica',d:'M apre la carta: ci sei tu, il porto, i banchi e le secche. Puoi metterci un segnaposto con un clic. Con M la richiudi.',k:[['M','carta']],c:[['Aprila',x=>x.a],['Richiudila',x=>x.b]]},
 {id:'banco',seg:1,t:'Trova il pesce',d:'Dove girano i gabbiani c\'è un banco. Segui la scritta gialla, entra nel cerchio di luce, poi togli gas e fermati.',k:['W','A','S','D'],in(){faro(U?.banchi[0])},c:[['Entra nel cerchio',()=>dentro_(U?.banchi[0])],['Fermati lì',x=>dentro_(U?.banchi[0],1.15)&&Math.abs(B.spd)<1.5]],fuori(){faro(0);thrS(0)}},
 ...CANNA_,
 {id:'sub',hl:'#az_sub',t:'E sotto?',d:'Da fermo, al largo, Q ti fa tuffare col fucile: cernie, grotte, relitti e casse di tesori. Vuoi provare adesso?',k:[['Q','tuffati']],b:'Un\'altra volta',c:[['',()=>0]]},
 ...SUBL.map(o=>({...o,se:()=>s.gius})),
 {id:'rientro',seg:2,t:'Si vende in porto',d:'Il pesce vale solo se lo riporti. Segui la scritta Porto e rallenta sotto i 6 nodi: vicino al molo ti ormeggi da solo.',k:['W','A','S','D'],c:[['Ormeggiati',()=>modo!=='uscita']],clic(){E.a.hidden=true;s.salt=1;alMolo()}},
 {id:'conto',p:'ds',t:'Il conto',d:'Il pescato è già in cassa. Di solito però il mare non aspetta: più resti fuori più monta la burrasca, e se perdi la barca perdi anche il carico.',c:[['',()=>modo==='porto']]}];
/* quanto ha girato la prua da un fotogramma all'altro; positivo a sinistra */
const giro_=x=>{const h=B.hd||0,g=x.h===undefined?0:wr(h-x.h);x.h=h;return x.g=g};
function preparaMare(u){if(!s.mare)return;u.tut=1;u.z0=u.z;u.z={...u.z,T:1e5,max:.13};u.sos.t=1e9;u.onda.t=1e9;if(u.ma)Object.assign(u.ma,{nC:0,pro:1e9,cT:1e9});
 /* un banco buono davanti al porto, lontano dagli scogli */let X=0,Z=300;for(const a of[0,.2,-.2,.4,-.4,.6,-.6,.85,-.85]){const x=Math.sin(a)*305,z=Math.cos(a)*305;if(shoreD(x,z)>60){X=x;Z=z;break}}const[x,z]=toW(X,Z),q=u.banchi[0];if(q){u.banchi=u.banchi.filter((b,i)=>!i||Math.hypot(b.x-x,b.z-z)>70);Object.assign(q,{x,z,r:33,kg:600});stormi.banco(q,14,6)}u.cx=x;u.cz=z;/* si comincia gia' fuori dai moli, con la prua al largo: qui si puo' sbagliare senza far danni */metti(X*.42,Z*.42,Math.atan2(x-toW(X*.42,Z*.42)[0],z-toW(X*.42,Z*.42)[1]),0)}
G.mol.push(k=>k==='danno'&&U?.tut?0:1);
/* il primo pesce e' facile: abbocca presto, aspetta che ferri e non e' un bestione */
const FAC=['sgombro','sugarello','aringa','carbonaro','merluzzo','carangide','sergente','occhiata'];
function aiuto(dt){const o=s.L?.[s.i],id=o?.id;if(!/^(lancio|ferra|lotta|foto|posa)$/.test(id||''))return;
 if((id==='ferra'||id==='lotta')&&LS.f==='pronta'&&s.t>.8&&!s.ok){const p=id==='lotta';s.perso=p?1:0;vaiA('lancio');if(p){E.p.textContent='Scappato: capita a tutti. Lancia di nuovo, e stavolta lascialo sfogare quando tira.'}return}if(id!=='canna'&&!LS.on&&id!=='posa'&&!s.ok){vaiA('canna');return}
 if(!s.pre&&LS.f==='acqua'){if(!LS.ab)LS.pro=Math.min(LS.pro,LS.in&&s.t>2.2?1.2:4);else{LS.ab.viva=1;if(LS.ab.f==='colpo')LS.ab.d=Math.max(LS.ab.d,2.8);if(LS.ab.f==='giu')LS.ab.d=Math.max(LS.ab.d,3.2)}}if(!s.pre&&LS.f==='lotta'&&LS.fi){LS.fi.en=Math.min(LS.fi.en,Math.max(.12,.75-s.t*.03));LS.am=1}if(LS.f==='foto')s.pre=1}
{const sc=G.scelto;G.scelto=L=>{if(s.on&&!s.pre&&(s.mare||s.lez==='riva')){for(const id of LS.qui==='riva'?['occhiata','salpa','passera','sergente',...FAC]:FAC){const q=L.find(p=>p.id===id);if(q&&(LS.qui==='riva'||q.ba>0))return{s:q,kg:q.k[0]+(q.k[1]-q.k[0])*.34}}}return sc?.(L)}}
/* ── giro del porto: ogni pagina si apre davvero */
const pag=(k,t,d)=>({v:'p.'+(k==='H'?'T':k),sez:k,sel:'#t'+k,t,d,b:'Avanti',in(){scheda(k)}});
const GIRO_=[{v:'p.modi',sel:'#lbMo',lato:'d',t:'Da qui parti',d:'Quattro modi di giocare. In mare guadagni, da riva peschi con calma a piedi, la sfida del giorno è uguale per tutti, e nel mare libero navighi e basta.',b:'Avanti',in(){scheda('')}},
 {v:'p.via',sel:'#lbG',lato:'s',t:'La partenza',d:'Scegli dove andare e con quale barca, poi via. Le zone lontane si aprono man mano che guadagni: rendono di più, ma il mare è più cattivo.',b:'Avanti'},
 pag('N','Negozio','Questa è la mia bottega. Provviste da portare in mare, tre alla volta nello zaino, e roba bella per te e per la barca.'),
 pag('K','Mercato','I prezzi cambiano ogni giorno. In alto ci sono le richieste dei ristoranti: se torni col pesce giusto ti pagano un extra.'),
 pag('C','Cantiere','Ripari lo scafo e compri barche più grandi. Con un peschereccio usi le reti: Spazio le cala, vai piano dentro il banco, Spazio le tira su.'),
 pag('E','Equipaggio','Sui pescherecci puoi ingaggiare marinai. C\'è chi ripara, chi avvista, chi spara la fiocina. Lavorano in coperta e vogliono la paga.'),
 pag('M','Missioni','Incarichi che danno soldi e fama. La fama ti fa salire di grado e apre lavori migliori.'),
 pag('B','Sub','Muta, bombole e fucili. Con quelli buoni scendi più giù, dove stanno i relitti.'),
 pag('R','Tesori','Quello che trovi nelle casse sommerse: lo vendi, oppure lo scambi con attrezzi che non si comprano.'),
 pag('P','Pesci','Il tuo album: ogni specie presa, il record e quanto è rara. Alcune sono enormi, e non vogliono farsi prendere.'),
 pag('H','Circolo','I tuoi pesci più grossi finiscono appesi qui da soli. E ogni settimana c\'è una gara, con la coppa per i primi tre.'),
 pag('W','Mondi','Con una carta nautica navighi fino al Nord o ai Tropici: altri porti, altri pesci, altri mostri.'),
 {v:'p.aiuto',sel:'#lbA_',t:'Se ti serve una mano',d:'Qui ritrovi i comandi, e puoi rifare questo tutorial quando vuoi. Buon vento.',b:'Ho finito',in(){scheda('')}}];
/* chi aveva gia' un'altra barca la ritrova all'ormeggio quando la lezione finisce */
async function rimetti(){const m=s.mod0;s.mod0=undefined;if(m!==undefined&&modo==='porto'&&PG.mod===3&&m!==3)try{await cambiaBarca(m,false)}catch(e){}}
async function giro(){if(modo!=='porto'||s.on)return;await rimetti();if(modo!=='porto'||s.on)return;s.giro=1;s.pos='';s.fa=()=>{PG.tu=2;PG.gui=1;salva();scheda('')};vai(GIRO_)}
/* ── benvenuto e saluto finale */
let W_=null;function dono(){if(PG.tuD)return'';PG.tuD=1;const P=NEGOZIO.PROV[0];PG.ogg[P.id]=(PG.ogg[P.id]|0)+1;if(PG.zaino.length<3&&!PG.zaino.includes(P.id))PG.zaino.push(P.id);salva();scheda('');return P.n}
function benvenuto(f){if(W_)W_.remove();const w=W_=el('div','lbU ttW');w.setAttribute('role','dialog');w.setAttribute('aria-modal','true');w.setAttribute('aria-label',f?'Tutorial finito':'Benvenuto');const c=el('div'),i=el('i','ttR'),d=el('div'),b=el('div','ttB');d.append(el('h2','',f?'Adesso tocca a te':'Benvenuto a bordo'));
 if(f){const g=dono();d.append(el('p','','Cerca i banchi sotto i gabbiani, rientra prima della burrasca e spendi bene quello che guadagni. Se in mare capita qualcosa di nuovo te lo spiego io, in due righe.'));if(g)d.append(el('p','ttG',`Nello zaino ti ho messo un regalo: ${g[0].toLowerCase()+g.slice(1)}.`))}
 else d.append(el('p','','Io sono Berto, quello della bottega. Se vuoi ti porto fuori con la barchetta: motore, timone, un pesce vero e il ritorno in porto. Bastano cinque minuti, e il mare oggi è buono.'));
 const x=()=>{W_=null;w.remove();removeEventListener('keydown',k,true);document.activeElement?.blur?.()},g=el('button','go',f?'Al lavoro':'Andiamo'),n=el('button','no','So già come si fa'),k=e=>{if(e.code==='Escape'){e.stopImmediatePropagation();e.preventDefault();VOX.zitto('berto');x();if(!f){PG.tu=1;salva();scheda('')}}else if(e.code!=='Tab'&&e.code!=='Enter'&&e.code!=='Space')e.stopImmediatePropagation()};g.type=n.type='button';/* se l'audio parte solo adesso, col primo clic, il saluto si sente mentre si esce dal porto */VOX.berto(f?'t.fine':'t.ciao',{scade:120,vale:()=>W_===w||!f&&!!s.mare});g.onclick=()=>{x();if(!f)inizia()};n.onclick=()=>{VOX.zitto('berto');x();PG.tu=1;PG.gui=1;salva();scheda('')};b.append(g);if(!f)b.append(n);d.append(b);c.append(i,d);w.append(c);document.body.append(w);addEventListener('keydown',k,true);g.focus({preventScroll:true})}
async function inizia(){if(occupato||modo!=='porto')return;VOX.prepara('guida');if(typeof LOBBY!=='undefined')LOBBY.guida(0);PG.tu=PG.tu===2?2:3;PG.gui=1;salva();if(PG.mod!==3){if(!PG.barche.includes(3))return giro();s.mod0=PG.mod;await cambiaBarca(3,false)}s.mare=1;BERTO.sale();s.gius=s.pre=s.salt=0;s.pos='';document.body.classList.add('tuto');await salpa(0,0);if(!U){s.mare=0;document.body.classList.remove('tuto');return}zitto();S.cam=0;s.fa=()=>{s.mare=0;document.body.classList.remove('tuto');setTimeout(()=>{if(modo==='porto')giro()},900)};vai(MARE)}
/* ── salta il viaggio: a sipario chiuso la barca e' gia' davanti al porto */
async function alMolo(){if(occupato||!U||U.fine>1)return;occupato=1;await buio(1);U.far=Math.max(U.far,260);U.rie=1;metti(6,64,PRUA+Math.PI,3);scatto(14);thrS(.3);await quadri(2);await buio(0);occupato=0}
/* ── lezioni: la prima volta che succede */
const uno=(v,t,d,k)=>[{v,t,d,k,b:'Ho capito',auto:13}];
const LEZ={
 reti:[{v:'l.reti',id:'banco',seg:1,t:'Le reti',d:'Sul peschereccio si lavora con le reti. Vai sul banco più vicino, dove girano i gabbiani.',k:['W','A','S','D'],in(x){x.q=U?.banchi.slice().sort((a,b)=>Math.hypot(a.x-B.p.x,a.z-B.p.z)-Math.hypot(b.x-B.p.x,b.z-B.p.z))[0];faro(x.q)},c:[['Arriva sul banco',x=>dentro_(x.q,1.3)||U?.net.s>0]],fuori(){faro(0)}},
  {hl:'#net',t:'Cala la rete',d:'Spazio la manda giù. Scende in pochi secondi.',k:[['Spazio','cala']],c:[['Rete in acqua',()=>U?.net.s>0]]},
  {v:'l.traina',t:'Traina piano',d:'Fra 3 e 6 nodi, dentro il banco e senza virate secche: se il cerchio rosso si chiude la rete si strappa. Il numero dice quanti chili hai dentro.',k:[['W','gas'],['S','rallenta']],c:[['Almeno 40 chili',()=>U?.net.kg>=40||U?.net.s===3]]},
  {v:'l.tira',hl:'#net',t:'Tirala su',d:'Di nuovo Spazio. L\'ultimo tratto lo tiri tu: premi le frecce nell\'ordine che vedi, a ritmo.',k:[['Spazio','tira'],'W','A','S','D'],c:[['Pesce in coperta',()=>U?.net.s===0]]},
  {v:'l.piena',t:'Stiva piena, barca lenta',d:'Più carico hai, più vai piano. Guarda l\'orologio in alto: quando il mare monta è ora di girare verso il porto.',b:'Ho capito',auto:12}],
 riva:[{v:'l.riva',t:'A piedi sul molo',d:'Cammina col mouse e con W A S D, Maiusc corre. Vai sul bordo del molo, davanti all\'acqua.',k:['W','A','S','D',['Maiusc','corri']],c:[['Raggiungi l\'acqua',()=>!$('riA').hidden||LS.on]]},
  {id:'canna',t:'Pesca da qui',d:'Quando compare la scritta premi E e tiri fuori la canna.',k:[['E','pesca']],c:[['Canna in mano',()=>LS.on]]},...CANNA_.slice(2,6),
  {v:'l.riva2',t:'Finita la giornata',d:'Il secchio si vende al ristorante col tasto Finisci la giornata. Dalla barchetta ormeggiata, invece, puoi salpare con E.',b:'Ho capito',auto:14}],
 burrasca:uno('l.burrasca','Il mare monta','Prendi le onde di prua o in poppa, mai di fianco, e rallenta quando la barca batte. Se hai già pescato, questo è il momento di rientrare.',[['S','rallenta']]),
 onda:uno('l.onda','Onda anomala','Gira la prua verso l\'arco rosso e tieni il timone dritto: di prua non fa danni, di fianco ti porta via il carico.',['A','D']),
 sos:uno('l.sos','Qualcuno chiede aiuto','Segui la scritta SOS e accosta piano alla zattera, sottovento. Ti fermi e li tiri a bordo: pagano bene, e valgono fama.',[['S','piano']]),
 guasto:[{v:'l.guasto',t:'Guasto a bordo',d:'Guarda in basso a destra: compare il tasto per rimediare. Premilo a ritmo finché la barra non arriva in fondo.',hl:'#azi',b:'Ho capito',auto:13}],
 sub:SUBL};
function lezione(k,x){if(s.on||lez()[k]||!vuole()||!LEZ[k])return;s.lez=k;s.pos=x||'';s.fa=null;s.pre=0;vai(LEZ[k])}
/* ── a ogni fotogramma */
let att=0,av=0;
function passo(dt){if(faM?.visible&&s.fq){const q=s.fq,d=Math.hypot(camera.position.x-q.x,camera.position.z-q.z);faM.position.set(q.x,-2.5,q.z);faM.scale.set(q.r*.96,lerp(17,46,sstep(60,320,d)),q.r*.96);faM.material.uniforms.k.value=.95/Math.max(.05,pal.exp)}
 G.mgS=s.on&&E&&!E.c.hidden&&modo==='uscita'&&!E.c.classList.contains('ds')?E.c.offsetLeft+E.c.offsetWidth:0;if(!s.on){if(U&&!U.tut&&modo==='uscita'&&!G.pause&&!occupato&&(att-=dt)<0){att=1;if(cur>.44&&!U.fine&&!U.net.s&&!G.att)lezione('burrasca')}return}
 if(G.pause||occupato)return;const o=s.L[s.i];s.t+=dt;if(s.lez&&modo!=='uscita'&&modo!=='riva')return spegni();if(s.mare&&modo==='porto'&&o.id!=='conto'){s.mare=0;document.body.classList.remove('tuto');spegni();setTimeout(()=>{if(modo==='porto')giro()},900);return}
 E.c.classList.toggle('via',!!CAS.on);if(s.mare||s.lez==='riva')aiuto(dt);if(!s.on||s.L[s.i]!==o)return;
 if(o.id==='sub'&&s.mare&&(G.sott||G.att==='sub')&&!s.gius){s.gius=1;return avanti()}
 if(o.id==='rientro'&&E.a.hidden&&!s.salt&&s.t>5&&U&&U.dP>150&&!U.fine){E.a.hidden=false;E.a.textContent='Salta il viaggio'}
 if(o.auto&&s.t>o.auto&&!s.ok)return avanti();if(s.giro)return;
 if(s.ok){if((s.ok-=dt)<=0)avanti();return}
 o.ogni?.(s.x,dt);let n=0;for(const c of s.co){if(!c.v&&s.t>.25){let v=0;try{v=c.f(s.x,dt)}catch(e){}if(v){c.v=1;c.e?.classList.add('si');if(s.co.length>1&&s.co.some(q=>!q.v))suono_(0)}}n+=c.v}
 if(s.co.length&&n===s.co.length){s.ok=o.id==='conto'?.01:.95;E.c.classList.add('fatto');suono_(1)}}
G.ogni.push(passo);
/* sott'acqua il ciclo normale si ferma: ci pensa il sub, dieci volte al secondo */
G.su('sotto',D=>{s.sub=D;if(s.on)passo(.1)});
/* nel giro del porto: freccia o Invio avanti, Esc chiude, il resto aspetta */
if(si)addEventListener('keydown',e=>{if(!s.on||!s.giro||W_||e.code==='Tab')return;if(/^(Enter|Space|ArrowRight|Escape)$/.test(e.code)){e.preventDefault();if(!e.repeat)e.code==='Escape'?salta():avanti(1)}e.stopImmediatePropagation()},true);
/* con la carta aperta il gioco e' fermo: si segna qui */G.su('carta',v=>{E?.c.classList.toggle('mappa',!!v);if(!s.on)return;if(v)s.x.a=1;else if(s.x.a)s.x.b=1;s.co.forEach((c,i)=>{if(v&&!i&&s.L[s.i].id==='carta'){c.v=1;c.e?.classList.add('si')}})});
G.su('prepara',preparaMare);G.su('salpa',u=>{if(!u.pic&&!u.sf&&!s.mare)setTimeout(()=>{if(U===u&&modo==='uscita')lezione('reti')},5200)});G.su('riva',()=>setTimeout(()=>{if(modo==='riva')lezione('riva')},2600));
G.su('onda',()=>lezione('onda'));G.su('sos',()=>lezione('sos'));G.su('malus',(id,c)=>{if(c==='via'&&/^(falla|incendio|motore|elica|reteF|timone)$/.test(id))lezione('guasto')});G.su('giu',()=>{if(!s.mare)setTimeout(()=>{if(G.sott)lezione('sub')},1800)});
/* la prima volta in porto: Berto si presenta appena la telecamera si ferma */
function invito(){if(!si||cfg.manual&&!cfg.tut||s.on||W_||modo!=='porto'||PG.n>0||(PG.tu|0)===1||PG.tu===2)return;benvenuto(0)}
G.su('porto',()=>{if(!si)return;if(!s.mare&&s.mod0!==undefined)setTimeout(()=>{if(!s.on)rimetti()},1600);const g=()=>{if(modo!=='porto')return;if(typeof LOBBY!=='undefined'&&(LOBBY.L.arr||!LOBBY.L.vis||occupato))return void setTimeout(g,350);invito()};setTimeout(g,700)});
return{s,vai,avanti,salta,inizia,giro,benvenuto,lezione,LEZ,MARE,GIRO_,vuole,passo,spegni}})();
G.dev={...G.dev,TUT};
