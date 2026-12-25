/* ───────── Missioni: la storia dell'equipaggio a capitoli, la bacheca del porto coi contratti, gli incarichi in mare (casse, boa, messaggio) e la fama ─────────
   Una missione e' solo dati {t tipo, q quanto, z zona minima, v fatto finora, ok, us uscite rimaste, eur, te tesoro, tit, txt, chi}; il comportamento sta in TIPI.
   Fuori resta solo MIS: scheda(el), segno(), conto(u,riga) -> euro, nota(). Salvataggio in PG.mi. Nella sfida del giorno non contano */
const MIS=(()=>{
const cap_=s=>s[0].toUpperCase()+s.slice(1),TAU=6.2831853,m1=V3(),m2=V3(),e_=new T.Euler();
const GRADI=[[0,'Mozzo'],[4,'Marinaio'],[10,'Pescatore'],[18,'Capobarca'],[30,'Capitano'],[46,'Lupo di mare'],[70,'Leggenda']];
const grado=()=>{let g=0;GRADI.forEach((x,i)=>{if(M.fama>=x[0])g=i});return g},maxAtt=()=>grado()>=3?3:2,USC=3;
const min_=s=>`${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,'0')}`,tempoPresto=z=>Math.round((ZONE[z].d/5.2*2+95)/15)*15;
/* ── Tipi. o obiettivo a parole, g riparte a ogni uscita, p si chiude tornando in porto, viva(m,u) valore dal vivo, ev eventi, s stato a parole, ic icona ── */
const piu=(m,n=1)=>{m.v=(m.v||0)+n},preso_=(m,p)=>p.kg>=(m.kg||0)&&p.r>=(m.r||0)&&(!m.id||m.id===p.id);
const TIPI={
 kg:{ic:'pesce',g:1,p:1,un:'kg',o:m=>`Porta in porto ${mig(m.q)} kg di ${m.k===undefined?'pesce':SPE[m.k][1]}`,viva:(m,u)=>m.k===undefined?u.hold:u.pe[m.k]||0},
 pieno:{ic:'pesce',g:1,p:1,un:'kg',o:m=>`Porta in porto ${mig(m.q)} kg senza perdere una cassa`,viva:(m,u)=>u.hold,vale:(m,u)=>u.persi<=8&&!u.traino,s:(m,u)=>u.persi>8?`casse perse: ${mig(u.persi)} kg`:null},
 intero:{ic:'scafo',g:1,p:1,un:'kg',o:m=>`Torna con ${mig(m.q)} kg e meno del ${m.d}% di danni allo scafo`,viva:(m,u)=>u.hold,vale:(m,u)=>u.ferite<m.d&&!u.traino,s:(m,u)=>`${mig(u.hold)} di ${mig(m.q)} kg, danni ${Math.round(u.ferite)}%`},
 tardi:{ic:'tempo',g:1,p:1,un:'kg',o:m=>`Resta fuori fino al colmo della tempesta e torna con ${mig(m.q)} kg`,viva:(m,u)=>u.hold,vale:(m,u)=>u.t>=u.z.T&&!u.traino,s:(m,u)=>u.t<u.z.T?`${mig(u.hold)} di ${mig(m.q)} kg, colmo fra ${min_(u.z.T-u.t)}`:null},
 presto:{ic:'tempo',g:1,p:1,un:'kg',o:m=>`Porta ${mig(m.q)} kg in porto entro ${min_(tempoPresto(m.z||0))} dalla partenza`,viva:(m,u)=>u.hold,vale:(m,u)=>u.t<=tempoPresto(m.z||0)&&!u.traino,s:(m,u)=>{const r=tempoPresto(m.z||0)-u.t;return r>0?`${mig(u.hold)} di ${mig(m.q)} kg, restano ${min_(r)}`:'tempo scaduto'}},
 prua:{ic:'onda',g:1,o:m=>`Prendi ${m.q} onde anomale di prua nella stessa uscita`,viva:(m,u)=>u.bene},
 prof:{ic:'giu',g:1,un:'m',o:m=>`Scendi col sub a ${m.q} metri`,ev:{sotto:(m,d)=>{m.v=Math.max(m.v||0,d.maxP)}}},
 debole:{ic:'mira',o:m=>`Colpisci ${m.q} punti deboli con la fiocina`,ev:{debole:m=>piu(m)}},
 preda:{ic:'mira',o:m=>m.id?`Prendi ${m.q>1?m.q+' volte ':''}${FAU[m.id].a}${FAU[m.id].a.endsWith("'")?'':' '}${FAU[m.id].n}`:m.kg?`Prendi una bestia di almeno ${mig(m.kg)} kg, con la canna o col sub`:m.r?`Prendi una preda di rarità ${RAR[m.r].n.toLowerCase()}${m.r<5?' o più':''}`:`Prendi ${m.q>1?m.q+' pesci':'un pesce'} con la fiocina`,ev:{preda:(m,p,da)=>{if((!m.da||m.da===da)&&preso_(m,p))piu(m)}}},
 gig:{ic:'amo',o:m=>m.q>1?`Tira a bordo ${m.q} giganti con la canna`:'Tira a bordo un gigante con la canna',ev:{preda:(m,p,da)=>{if(da==='canna')piu(m)}}},
 forz:{ic:'forziere',o:m=>m.rel===1?`Apri ${m.q} forzieri sul galeone San Teodoro`:m.rel!==undefined?`Apri ${m.q>1?m.q+' casse':'una cassa'} dentro un relitto`:`Apri ${m.q>1?m.q+' forzieri o anfore':'un forziere o un\'anfora'} sul fondo`,ev:{cassa:(m,c,d)=>{if(m.rel===undefined||(m.rel===1?d.sito.rel===1:d.sito.tipo==='relitto'))piu(m)}}},
 grot:{ic:'grotta',o:m=>m.q>1?`Esplora ${m.q} grotte sommerse`:'Entra in una grotta sommersa',ev:{grotta:m=>piu(m)}},
 aria:{ic:'grotta',o:()=>"Trova la sacca d'aria in fondo a una grotta e respiraci dentro",ev:{aria:m=>piu(m)}},
 arco:{ic:'grotta',o:()=>'Nuota sotto un arco di roccia',ev:{arco:m=>piu(m)}},
 sos:{ic:'salva',o:()=>'Rispondi a una richiesta di soccorso e porta tutti a bordo',ev:{salvi:m=>piu(m)}},
 kraken:{ic:'kraken',o:()=>'Fai mollare la presa al kraken',ev:{reliquia:(m,id)=>{if(id==='occhio')piu(m)}}},
 alla:{ic:'cassa',g:1,mare:1,o:m=>`Recupera ${m.q} casse alla deriva`},
 boa:{ic:'boa',g:1,mare:1,o:()=>'Posa la boa del meteo nel punto segnato: ferma la barca nel cerchio'},
 lenza:{ic:'amo',o:m=>m.id?`Prendi ${m.q>1?m.q+' '+LEN.SPI[m.id].p:LEN.SPI[m.id].n.toLowerCase()} con la canna leggera, da riva o in barca`:m.kg?`Prendi un pesce di almeno ${pesoT(m.kg)} con la canna leggera, da riva o in barca`:`Prendi ${m.q>1?m.q+' pesci':'un pesce'} con la canna leggera, da riva o in barca`,li:(m,o)=>{if((!m.id||m.id===o.s.id)&&o.kg>=(m.kg||0))piu(m)}},
 lkg:{ic:'amo',un:'kg',o:m=>`Prendi in tutto ${m.q} kg di pesce con la canna leggera`,li:(m,o)=>piu(m,Math.round(o.kg*100)/100)},
 varia:{ic:'pesce',o:m=>`Prendi ${m.q} specie diverse con la canna leggera`,li:(m,o)=>{m.sp??=[];if(!m.sp.includes(o.s.id)){m.sp.push(o.s.id);piu(m)}}},
 barca:{ic:'scafo',o:()=>`Metti da parte ${eu(2600)} e compra il Maestrale al Cantiere`},
 msg:{ic:'bott',mare:1,o:m=>m.st?'Scendi nel punto della mappa e apri quello che trovi':'Ripesca la damigiana che galleggia: dentro c\'è un messaggio',ev:{cassa:(m,c,d)=>{if(m.st&&d.sito.mappa)piu(m)}}}};
/* ── La storia: un capitolo alla volta ── */
const STORIA_=[[
 {t:'kg',q:150,eur:200,chi:'nos',tit:'Il primo carico',txt:'Le reti sono tue, adesso. Portami centocinquanta chili di pesce, poi ne riparliamo.'},
 {t:'preda',q:1,da:'sub',eur:250,chi:'gui',tit:'Testa sotto',txt:'Da sopra il mare è solo acqua. Scendi, prendi un pesce con la fiocina e torna su intero.'},
 {t:'prua',q:3,eur:300,chi:'mot',tit:'Prua al mare',txt:'Il fianco è per i bagnanti. Prendine tre di prua e il motore ti ringrazia.'},
 {t:'forz',q:1,eur:350,te:'dobloni',chi:'ved',tit:'Ferro e tarli',txt:"Sul fondo c'è un baule. L'ho visto luccicare, giuro. Vallo ad aprire."},
 {t:'sos',q:1,eur:450,chi:'cuo',tit:'Un posto a tavola',txt:'Se qualcuno chiama aiuto, si va. La minestra basta per tutti.'},
 {t:'aria',q:1,eur:500,chi:'gui',tit:'Dentro la roccia',txt:"C'è una grotta con l'aria dentro. Trovala, respira, e dimmi che non sono matto."},
 {t:'preda',q:1,kg:60,eur:700,chi:'fio',tit:'Roba seria',txt:'Le sardine le pescano i bambini. Portami una bestia sopra i sessanta chili.'},
 {t:'boa',q:1,z:1,eur:800,chi:'ved',tit:'La boa ventuno',txt:'Quelli del meteo pagano bene. La boa va posata nel punto esatto, e il punto esatto balla.'},
 {t:'forz',q:2,rel:1,z:1,zm:1,eur:1000,te:'calice',chi:'car',tit:'Legno buono',txt:'Il San Teodoro è affondato con la carpenteria migliore del secolo. Aprimi due forzieri di quel galeone.'},
 {t:'tardi',q:300,z:1,eur:1300,chi:'nos',tit:'Quando gli altri rientrano',txt:'I prezzi salgono quando il mare fa paura. Resta fino al colmo della tempesta e torna con trecento chili.'},
 {t:'debole',q:12,eur:1200,chi:'fio',tit:'Dove fa male',txt:'Ogni bestia ha un punto dove fa male. Dodici colpi giusti, e poi ti chiamo collega.'},
 {t:'preda',q:1,r:4,eur:2500,te:'maschera',chi:'moz',tit:'Quella della leggenda',txt:"Mio nonno l'ha vista e nessuno gli ha creduto. Portane una mitica e chiudiamo la discussione."},
 {t:'kraken',q:1,z:2,eur:5000,te:'corona',chi:'nos',tit:'Il re della Fossa',txt:'Sta nella Fossa del Corvo e ha otto braccia. Tu ne hai due. Fallo mollare.'}],
 /* Skarvøy */
 [{t:'kg',q:200,eur:420,chi:'cuo',tit:'Zuppa bianca',txt:'Qui la zuppa la fanno col pesce del mattino e la panna. Portamene duecento chili, la panna la trovo io.'},
 {t:'varia',q:4,eur:450,chi:'moz',tit:'Nomi impossibili',txt:'Torsk, sei, hyse, uer. Prendine quattro diversi con la canna leggera, così imparo a chiamarli.'},
 {t:'prua',q:4,eur:600,chi:'mot',tit:'Onda lunga',txt:"Il mare di qui arriva dall'Islanda senza fermarsi. Quattro di prua, e il motore non gela."},
 {t:'gig',q:1,eur:900,chi:'fio',tit:'Largo come una porta',txt:"Al bar giurano che passa un ippoglosso grosso come la porta di casa. Tirane su uno di quelli che si vedono dalla barca, poi misuriamo."},
 {t:'sos',q:1,eur:950,chi:'ved',tit:'Dieci minuti',txt:"Con quest'acqua un uomo dura dieci minuti. Se qualcuno chiama, si corre."},
 {t:'prof',q:44,eur:1000,chi:'gui',tit:'Acqua verde',txt:'Sotto le laminarie la luce diventa verde. Scendi a quarantaquattro metri e raccontami.'},
 {t:'tardi',q:320,z:1,eur:1900,chi:'nos',tit:'Notte polare',txt:"D'inverno il sole qui è un'opinione. Resta fuori fino al colmo e torna con trecentoventi chili."},
 {t:'preda',q:1,r:4,eur:3400,te:'astrolabio',chi:'fio',tit:'Il vecchio del fiordo',txt:'Dicono che là sotto nuoti qualcosa che era vecchio quando inventarono la bussola. Portami una bestia mitica e gli credo.'},
 {t:'kraken',q:1,z:2,eur:6500,te:'nettuno',chi:'nos',tit:'Quello delle carte antiche',txt:"È in questi mari che l'hanno disegnato la prima volta. Vai alla Soglia dei Ghiacci e digli che il disegno gli somigliava poco."}],
 /* Baia Coralina */
 [{t:'kg',q:200,eur:420,chi:'cuo',tit:'Fuoco sulla spiaggia',txt:'Stasera si griglia per tutto il paese. Duecento chili di pesce, e il lime ce lo mettono loro.'},
 {t:'lenza',q:4,eur:400,chi:'moz',tit:'Dal pontile',txt:'I bambini di qui pescano meglio di me. Prendine quattro con la canna leggera e salvami la faccia.'},
 {t:'grot',q:2,eur:700,chi:'gui',tit:'Blu dentro',txt:'Nella barriera ci sono buchi che si illuminano da sotto. Entrane in due e dimmi se ho sognato.'},
 {t:'intero',q:280,d:10,eur:900,chi:'car',tit:'Vernice al sole',txt:'Il corallo taglia come una lima. Torna con duecentottanta chili e la vernice ancora addosso.'},
 {t:'forz',q:3,eur:1000,te:'dobloni',chi:'ved',tit:'Quello che resta della flotta',txt:"Di galeoni qui ne sono andati giù più che altrove. Apri tre forzieri e portami qualcosa che brilla."},
 {t:'gig',q:2,eur:1400,chi:'fio',tit:'Vele blu',txt:'Quando saltano sembrano barche piccole. Tirane a bordo due, giganti, con la canna.'},
 {t:'boa',q:1,z:1,eur:1300,chi:'ved',tit:'Stagione degli uragani',txt:"Il servizio meteo vuole una boa oltre la barriera. Chi la posa, a novembre dorme meglio."},
 {t:'tardi',q:380,z:1,eur:2600,chi:'nos',tit:"L'occhio",txt:"In mezzo all'uragano c'è un posto dove il vento smette. Arrivaci vicino e torna con trecentottanta chili."},
 {t:'preda',q:1,r:4,eur:4200,te:'corona',chi:'moz',tit:'La storia del molo',txt:"Sul pontile raccontano tutti la stessa bestia, ogni volta più lunga. Portane una mitica e chiudiamo la gara."}]],STORIA=STORIA_[MO];
/* ── Prologo: chi parte con la barchetta impara il mare con la lenza, finche' non compra un peschereccio ── */
const PRE=[
 {t:'lenza',q:3,eur:60,chi:'nos',tit:'Tre per la padella',txt:'La barca è piccola e il porto è pieno di pesce. Portamene tre presi con la canna, dal molo o dal mare, scegli tu.'},
 {t:'varia',q:4,eur:120,chi:'cuo',tit:'Zuppa di porto',txt:'Una zuppa seria vuole quattro pesci diversi. Il galleggiante per i furbi, lo spinning per i cacciatori.'},
 {t:'lenza',q:1,kg:1.5,eur:200,chi:'fio',tit:'Uno da raccontare',txt:'Al bar parlano tutti di pesci grossi. Tu fanne vedere uno sopra il chilo e mezzo.'},
 {t:'barca',q:1,eur:0,chi:'mot',tit:'Una barca vera',txt:'Con quella vaschetta oltre i banchi non ci vai. Il Maestrale è in cantiere, il motore l\'ho rifatto io.'}];
const picc=()=>!MO&&Array.isArray(PG.barche)&&!PG.barche.some(b=>b<3),CONT_L=/^(lenza|lkg|varia)$/;
/* ── Salvataggio ── */
/* ogni mondo ha la sua storia, la sua bacheca e la sua fama */
const KM='mi'+(MO||'');let M=PG[KM];{const q=M&&typeof M==='object'?M:{},b=x=>Array.isArray(x)?x.filter(m=>m&&TIPI[m.t]&&m.tit):[];M=PG[KM]={cap:clamp(q.cap|0,0,STORIA.length),pre:clamp(q.pre|0,0,PRE.length-1),cor:q.cor&&TIPI[q.cor.t]?q.cor:null,att:b(q.att).slice(0,3),bac:b(q.bac).slice(0,3),fama:Math.max(0,q.fama|0),fatte:q.fatte|0,vis:q.vis|0}}
const capitolo=()=>{if(picc()){const i=M.pre|0,s=PRE[i];if(!M.cor||M.cor.pr!==i||M.cor.t!==s.t)M.cor={...s,pr:i,n:0,v:0};if(s.t==='barca')M.cor.v=0;return M.cor}if(M.cor?.pr!==undefined)M.cor=null;if(M.cap>=STORIA.length)return M.cor=null;const s=STORIA[M.cap];if(!M.cor||M.cor.n!==M.cap||M.cor.t!==s.t)M.cor={...s,n:M.cap,v:0};return M.cor};
const tutte=()=>{const c=capitolo();return(c?[c]:[]).concat(M.att)},vive=()=>tutte().filter(m=>!m.ok);
const adatta=(m,u)=>(m.z===undefined||u.k>=m.z)&&(m.zm===undefined||u.k<=m.zm);
const attive=u=>u&&!u.sf?vive().filter(m=>adatta(m,u)):[];
/* ── Bacheca: contratti su misura di zone aperte e attrezzatura ── */
const tondo=(x,k)=>Math.round(x/k)*k,cas=(a,b)=>a+Math.random()*(b-a),uno=L=>L[Math.random()*L.length|0];
const zAp=()=>{let k=0;ZONE.forEach((z,i)=>{if(PG.tot>=z.need)k=i});return k};
const FABL=[
 ()=>{const L=LEN.SPL.filter(s=>s.po<5&&!s.no&&!/dentice|lampuga|scorfano|barracuda|ricciola/.test(s.id)),s=uno(L),q=s.k[1]>3?1+(Math.random()*2|0):3+(Math.random()*3|0);return{t:'lenza',id:s.id,q,eur:(26+s.eu*1.5*Math.max(.35,Math.min(1.6,s.k[1]*.3)))*q+15,chi:uno(['Trattoria del molo','Bar del porto','Pescheria di piazza']),tit:cap_(s.p)+' di stamattina',txt:uno(['Presi con la canna, uno per uno: si sente nel piatto.','Quelli di rete non li voglio, hanno le squame rovinate.','Il cliente del tavolo tre chiede sempre quelli.'])}},
 ()=>{const q=3+(Math.random()*4|0);return{t:'lkg',q,eur:q*34+20,chi:'Trattoria del molo',tit:'Frittura del venerdì',txt:'Piccoli, grandi, non importa. Basta che siano freschi e che siano tanti.'}},
 ()=>{const q=4+(Math.random()*3|0);return{t:'varia',q,eur:q*38,chi:'Scuola elementare',tit:'La lezione di scienze',txt:'I bambini devono imparare i nomi. Più pesci diversi ci porti, meglio è.'}},
 ()=>{const kg=uno([1,1.8,2.5,3.2]);return{t:'lenza',q:1,kg,eur:70+kg*75,chi:'Circolo della lenza',tit:'Il pesce del mese',txt:'La bilancia è sul bancone, la foto va in bacheca.'}}];
const FAB=[
 z=>{const L=ZONE[z].sp.filter(s=>s[1]>=15),[k,w]=uno(L),q=tondo((45+w*2)*cas(.85,1.2)*(1+.2*PG.sti),10);return{t:'kg',k,q,z,eur:q*ZONE[z].eur*.55+90,chi:uno(['Trattoria del molo','Mercato del pesce','Conservificio']),tit:cap_(SPE[k][1])+' per il '+uno(['venerdì','banchetto','mercato']),txt:uno(['Domani è festa e la cucina è vuota.','Li vogliono freschi, e li vogliono oggi.','Il banco è vuoto da due giorni.'])}},
 z=>{const q=tondo(cas(230,320)*(1+.15*z+.15*PG.sti),10);return{t:'pieno',q,z,eur:q*ZONE[z].eur*.32+110,chi:'Cooperativa',tit:'Fino all\'ultima cassa',txt:'Il carico è già venduto. Se manca una cassa, manca il cliente.'}},
 z=>({t:'prua',q:3+(Math.random()*2|0)+(z?1:0),eur:210+110*z,chi:'Capitaneria',tit:'Prova di mare',txt:'Vogliamo sapere se quella barca regge. Le onde grosse, tutte di prua.'}),
 z=>({t:'intero',q:tondo(cas(160,240),10),d:8+4*z,z,eur:280+190*z,chi:'Assicurazioni Riviera',tit:'Vernice intatta',txt:'Il perito passa domattina. Riporta la barca come l\'hai presa.'}),
 z=>({t:'tardi',q:tondo(cas(180,240)+60*z,10),z,eur:320+260*z,chi:'Cooperativa',tit:'Fino al colmo',txt:'Chi resta fuori quando soffia, fa il prezzo.'}),
 z=>({t:'presto',q:tondo(cas(90,130)+30*z,10),z,eur:240+170*z,chi:'Ristorante La Lanterna',tit:'Prima che si freddi l\'olio',txt:'I tavoli sono pieni alle otto. Alle otto e cinque non serve più.'}),
 z=>{const q=Math.min(ABI.MUTA[PG.muta]-2,[22,44,68][z]);return{t:'prof',q,z,eur:150+q*6,chi:'Istituto idrografico',tit:'Il filo a piombo',txt:'Ci serve una misura fatta a mano. Il numero giusto si legge solo da laggiù.'}},
 z=>{const q=4+(Math.random()*5|0);return{t:'debole',q,eur:q*62,chi:'Manena',tit:'Mano ferma',txt:'Un colpo solo, nel punto giusto. Il resto è rumore.'}},
 z=>{const r=z&&PG.arma>0&&Math.random()<.45?3:2;return{t:'preda',r,q:1,z:r>2?1:0,eur:r>2?1050:420,chi:'Museo del mare',tit:r>2?'Pezzo da vetrina':'Sala nuova',txt:'Abbiamo una teca vuota e un\'inaugurazione vicina.'}},
 z=>{const L=FAUNA.filter(f=>f.z.includes(z)&&f.w.includes('s')&&f.r>=1&&f.r<=2&&f.ind!=='caccia'),f=uno(L),q=f.r<2?2:1;return{t:'preda',id:f.id,q,z,eur:(f.r<2?150:330)*q,chi:'Acquario comunale',tit:cap_(f.n)+' per la vasca',txt:'I bambini chiedono sempre di vederne una vera. Trattala bene.'.replace('una vera',f.a.startsWith('una')||f.a==='la'?'una vera':'uno vero').replace('Trattala',f.a.startsWith('una')||f.a==='la'?'Trattala':'Trattalo')}},
 z=>{const q=2+(Math.random()*2|0);return{t:'forz',q,eur:q*170,te:Math.random()<.35?uno(['cannocchiale','campana','anfora']):undefined,chi:'Antiquaria',tit:'Roba del nonno di qualcuno',txt:'Non mi interessa di chi era. Mi interessa che sia vecchia.'}},
 z=>({t:'grot',q:1+(Math.random()*2|0),eur:320,chi:'Gruppo speleologi',tit:'Buio e bagnato',txt:'Le grotte le contiamo noi, ma sott\'acqua non ci va nessuno.'}),
 z=>({t:'arco',q:1,eur:230,chi:'Rivista Mare Nostro',tit:'La porta di pietra',txt:'Ci serve una storia per la copertina. Passaci sotto e racconta.'}),
 z=>({t:'sos',q:1,eur:380,chi:'Capitaneria',tit:'Canale sedici',txt:'La radio non dorme mai. Se senti chiamare, sei il più vicino.'}),
 z=>({t:'gig',q:1,eur:560,chi:'Circolo della lenza',tit:'Braccia e schiena',txt:'Scommessa aperta al circolo: nessuno ne ha più tirato su uno.'}),
 z=>({t:'alla',q:3,z,eur:340+150*z,chi:'Agenzia marittima',tit:'Persa in rotta',txt:'Un cargo ha lasciato in acqua tre casse. Prima che lo facciano gli scogli, prendile tu.'}),
 z=>({t:'boa',q:1,z,eur:380+170*z,chi:'Servizio meteo',tit:'Occhi sul mare',txt:'La boa va posata nel cerchio, a barca ferma. La parte difficile è la barca ferma.'}),
 z=>({t:'msg',q:1,eur:300,chi:'Guardiano del faro',tit:'Vetro alla deriva',txt:'Dal faro ho visto una damigiana col tappo di cera. Dentro c\'è carta.'})];
const FIRME=[{},{'Trattoria del molo':'Locanda delle Rorbuer','Bar del porto':'Bar della banchina','Pescheria di piazza':'Pescheria di Skarvøy','Mercato del pesce':'Essiccatoio dello stoccafisso','Conservificio':'Fabbrica di salmone','Cooperativa':'Cooperativa di Skarvøy','Capitaneria':'Guardia costiera','Assicurazioni Riviera':'Assicurazioni del Nord','Ristorante La Lanterna':'Hotel Aurora','Istituto idrografico':'Istituto polare','Museo del mare':'Museo delle Lofoten','Acquario comunale':'Acquario del Nord','Rivista Mare Nostro':'Rivista Mari Freddi'},
 {'Trattoria del molo':'Cantina Coralina','Bar del porto':'Bar della spiaggia','Pescheria di piazza':'Banco di Zia Rosa','Mercato del pesce':'Mercato coperto','Conservificio':'Rum e spezie','Cooperativa':'Cooperativa Coralina','Capitaneria':'Dogana','Assicurazioni Riviera':'Assicurazioni dei Caraibi','Ristorante La Lanterna':'Hotel Laguna','Istituto idrografico':'Biologi della barriera','Museo del mare':'Museo dei galeoni','Acquario comunale':'Acquario tropicale','Rivista Mare Nostro':'Rivista Isole'}][MO];
function offerte(){if(picc())M.bac=M.bac.filter(m=>CONT_L.test(m.t));const zu=zAp(),usati=new Set([...M.att,...M.bac].map(m=>m.t+(m.k??'')+(m.id??'')));let g=0;const t_=()=>new Set([...M.att,...M.bac,...(capitolo()?[M.cor]:[])].map(m=>m.t));while(M.bac.length<3&&g++<80){const z=Math.min(zu,Math.random()<.6?zu:Math.random()*(zu+1)|0),m=(picc()||Math.random()<.22?uno(FABL):uno(FAB))(z);if(!PG.sub?.n&&PG.n<1&&/prof|debole|grot|arco|msg/.test(m.t))continue;if(t_().has(m.t)&&g<60||usati.has(m.t+(m.k??'')+(m.id??'')))continue;if(M.fatte<2&&m.eur>700)continue;m.eur=tondo(m.eur*(1+.1*grado()),10);m.fa=m.eur>800?3:m.eur>420?2:1;m.v=0;if(!m.te)delete m.te;m.chi=FIRME[m.chi]||m.chi;usati.add(m.t+(m.k??'')+(m.id??''));M.bac.push(m)}}
/* ── Avanzamento ── */
let segui=null,seguiT=0;
function avanza(m,prima){if(m.ok)return;const v=m.v||0;if(v>prima){segui=m;seguiT=6;const T_=TIPI[m.t];if(v>=m.q&&!T_.p)compiuta(m);else if(!T_.g&&v<m.q||m.t==='prua'||m.t==='alla')if(Math.floor(v)>Math.floor(prima)&&m.q>1)avviso(m,`${Math.floor(v)} di ${m.q}`,0)}}
function compiuta(m){if(m.ok)return;m.ok=1;m.v=m.q;PG[KM]=M;salva();avviso(m,'',1);festa()}
function evento(n,...a){if(!U||U.sf||U.fine>1)return;for(const m of attive(U)){const h=TIPI[m.t].ev?.[n];if(!h)continue;const p=m.v||0;h(m,...a);avanza(m,p)}}
/* pesci presi con la canna leggera: valgono anche a piedi sul molo, senza barca in mare */
G.su('presoL',o=>{if(o.pic||U?.sf)return;for(const m of vive()){const h=TIPI[m.t].li;if(!h||U&&!adatta(m,U))continue;const p=m.v||0;h(m,o);avanza(m,p)}if(!U){PG.mi=M;salva()}});
for(const n of['sotto','debole','preda','cassa','grotta','aria','arco','salvi','reliquia'])G.su(n,(...a)=>evento(n,...a));
/* fanfara: tre note che salgono e un accordo, sopra a tutto */
function festa(){try{SU.cassa?.();[392,523,659,784].forEach((f,i)=>SU.nota?.(f,.5,.05,.12+i*.11,'triangle'));SU.nota?.(1047,1.1,.045,.6,'sine')}catch(e){}vib([40,40,40,40,120])}
/* ── Cartello che entra dall'alto: mezzo passo o missione compiuta ── */
let AV=null;const coda=[];
function avviso(m,t,fine){if(coda.length>3)coda.shift();coda.push([m,t,fine]);if(!AV?.occ)prossimo()}
function prossimo(){const c=coda.shift();if(!AV){const e=mk('div');e.id='misA';e.setAttribute('role','status');const f=mk('i'),d=mk('div'),a=mk('small'),b=mk('b'),s=mk('span');d.append(a,b,s);e.append(f,d);document.body.append(e);AV={e,f,a,b,s,occ:0}}if(!c){AV.occ=0;return}
 const[m,t,fine]=c;AV.occ=1;AV.e.className=fine?'fine':'';volto(m,AV.f);tx(AV.a,fine?'Missione compiuta':m.n!==undefined?(m.pr!==undefined?'Prologo':`Capitolo ${m.n+1}`):'Contratto');tx(AV.b,m.tit);tx(AV.s,fine?`${eu(m.eur)}${m.te?' e '+TES[m.te].n:''} al rientro in porto`:t);void AV.e.offsetWidth;AV.e.classList.add('on');setTimeout(()=>AV.e.classList.remove('on'),fine?4600:2200);setTimeout(prossimo,fine?5000:2500)}
/* ritratto di chi la da' oppure icona del tipo */
function volto(m,el){el.textContent='';el.className='misV';if(typeof EQP!=='undefined'&&EQP.I[m.chi]){const i=document.createElement('img');i.alt='';el.append(i);EQP.ritratto(m.chi).then(s=>{i.src=s}).catch(()=>{});return el}el.classList.add('ic');el.append(ico(TIPI[m.t].ic));return el}
const chi_=m=>EQP?.I?.[m.chi]?.n||m.chi;
const IC={pesce:'M6 24c7-10 20-12 29-3l8-6-2 9 2 9-8-6c-9 9-22 7-29-3zM15 22v.5M22 17c2 4 2 10 0 14',onda:'M4 31c6 0 7-15 17-15 8 0 9 7 4 9 3 6 12 6 19 6M4 39c7 0 7-4 13-4s7 4 13 4 7-4 14-4',scafo:'M6 25h36l-6 13H13zM13 25V15h12l4 10M19 15V8',tempo:'M24 7a17 17 0 1 0 0 34 17 17 0 0 0 0-34zM24 14v10l7 5',giu:'M8 9h32M24 9v28M15 29l9 9 9-9M33 17h5M33 23h7',mira:'M24 10a14 14 0 1 0 0 28 14 14 0 0 0 0-28zM24 4v10M24 34v10M4 24h10M34 24h10M24 23v2',amo:'M28 6v20a8 8 0 1 1-16 0v-3l-4 5M12 23l5 4M28 6h-5M28 6h5',forziere:'M7 22c0-8 4-11 9-11h16c5 0 9 3 9 11v15H7zM7 23h34M21 20h6v8h-6zM13 11v26M35 11v26',grotta:'M5 40c1-20 8-31 19-31s18 11 19 31zM16 40c0-11 3-16 8-16s8 5 8 16M20 13v5M28 13v4',salva:'M24 7a17 17 0 1 0 0 34 17 17 0 0 0 0-34zM24 17a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM18 9l3 9M30 9l-3 9M18 39l3-9M30 39l-3-9',kraken:'M24 8c-7 0-10 5-10 11 0 4 2 7 3 9-2 5-6 5-9 3M24 8c7 0 10 5 10 11 0 4-2 7-3 9 2 5 6 5 9 3M20 29c0 6-3 10-7 10M28 29c0 6 3 10 7 10M24 30v11M20 19v2M28 19v2',cassa:'M7 13h34v24H7zM7 21h34M7 29h34M15 13v24M33 13v24M4 42c4 0 4-2 8-2s4 2 8 2 4-2 8-2 4 2 8 2 4-2 8-2',boa:'M24 5v6M17 33l4-22h6l4 22M12 33h24l-3 6H15zM19 22h10M4 43c5 0 5-3 10-3s5 3 10 3 5-3 10-3 5 3 10 3',bott:'M20 5h8v9c0 3 8 6 8 14v8c0 3-2 5-5 5H17c-3 0-5-2-5-5v-8c0-8 8-11 8-14zM19 28h10M19 33h7'};
const ico=k=>{const N_='http://www.w3.org/2000/svg',s=document.createElementNS(N_,'svg'),p=document.createElementNS(N_,'path');s.setAttribute('viewBox','0 0 48 48');s.setAttribute('aria-hidden','true');p.setAttribute('d',IC[k]);s.append(p);return s};
/* ── Oggetti in mare ── */
const KIT=()=>MALUS.kit,OG=[];let GEO_=null,anelloM=null;
function forme(){if(GEO_)return GEO_;const{palo,telo,fbm,mesc}=KIT(),leg=(a,b)=>v=>mesc(a,b,.15+fbm(v.x*3+v.y*9+2,v.z*3+v.y*2)*1.1),q=[];
 {// cassa di legno: doghe staccate, cornice, traversa in diagonale, cantonali di ferro, corda e galleggianti
  const W=1.5,H=1.0,D=1.05,f=leg('#a07a4c','#5a4228'),c=leg('#8b6438','#4a331e');for(const s of[1,-1]){for(let i=0;i<5;i++){const y=-H/2+(i+.5)*H/5;q.push([bxg(W-.04,H/5-.022,.035),{p:[0,y,s*(D/2-.03)],r:[0,0,(i%2-.5)*.008],c:f,k:217,t:1.4}],[bxg(.035,H/5-.022,D-.08),{p:[s*(W/2-.03),y,0],c:f,k:217,t:1.4}])}
   for(const x of[-W/2+.07,W/2-.07])q.push([bxg(.13,H,.045),{p:[x,0,s*(D/2+.005)],c,k:217}]);for(const y of[-H/2+.06,H/2-.06])q.push([bxg(W-.26,.12,.045),{p:[0,y,s*(D/2+.005)],c,k:217}]);q.push([bxg(1.42,.11,.04),{p:[0,0,s*(D/2+.004)],r:[0,0,s*.52],c,k:217}]);for(const z of[-D/2+.07,D/2-.07])q.push([bxg(.045,H,.12),{p:[s*(W/2+.005),0,z],c,k:217}])}
  for(let i=0;i<6;i++)for(const s of[1,-1])q.push([bxg(W-.03,.035,D/6-.018),{p:[0,s*(H/2-.015),-D/2+(i+.5)*D/6],c:f,k:217,t:1.4}]);
  for(const x of[1,-1])for(const y of[1,-1])for(const z of[1,-1]){q.push([bxg(.17,.17,.012),{p:[x*(W/2-.08),y*(H/2-.08),z*(D/2+.032)],c:'#5d4a3c',k:218}],[bxg(.012,.17,.17),{p:[x*(W/2+.032),y*(H/2-.08),z*(D/2-.08)],c:'#5d4a3c',k:218}]);for(const d of[.04,-.04])q.push([spg(.011,6,4),{p:[x*(W/2-.08+d),y*(H/2-.08),z*(D/2+.040)],c:'#9a8b78'}])}
  // corda intorno, con nodo, e due galleggianti arancio
  for(const z of[-.26,.26]){const a=[[-W/2-.05,-H/2-.03],[-W/2-.05,H/2+.03],[W/2+.05,H/2+.03],[W/2+.05,-H/2-.03]];for(let i=0;i<4;i++){const p=a[i],o=a[(i+1)%4];q.push(palo([p[0],p[1],z],[o[0],o[1],z],.022,.022,7,{c:'#c9b48a'}))}q.push([spg(.05,8,6),{p:[.2,H/2+.05,z],c:'#c9b48a'}])}
  for(const s of[1,-1])q.push([new T.CapsuleGeometry(.15,.32,6,14),{p:[s*(W/2+.20),.12,0],r:[Math.PI/2,0,0],c:'#e8641c',k:4}],palo([s*(W/2+.05),.12,-.26],[s*(W/2+.05),.12,.26],.018,.018,6,{c:'#c9b48a'}));
  q.push([bxg(.62,.30,.004),{p:[-.12,.16,D/2+.030],c:'#d9d4c2',k:4}],[bxg(.50,.035,.005),{p:[-.12,.22,D/2+.033],c:'#a3271a',k:4}],[bxg(.38,.03,.005),{p:[-.18,.14,D/2+.033],c:'#26353b',k:4}])}
 const cas_=mb(q);
 const b=[];{// boa meteo: galleggiante a disco, torre a traliccio, pannelli solari, anemometro, luce
  const gi=v=>mesc('#f2b81c','#7c6a2c',Math.max(0,.55-v.y*1.6)*fbm(v.x*3,v.z*3+v.y*5));b.push([new T.LatheGeometry([[.0,-.62],[.34,-.62],[.46,-.50],[1.02,-.22],[1.18,-.02],[1.18,.16],[1.08,.30],[.50,.36],[0,.38]].map(p=>new T.Vector2(...p)),44),{c:gi,k:4,ao:(v,n)=>.55+.45*Math.max(0,n.y+.35)}],[tog(1.185,.055,10,46),{p:[0,.07,0],r:[Math.PI/2,0,0],c:'#23282a'}]);
  for(let i=0;i<4;i++){const a=i*TAU/4+TAU/8,c=Math.cos(a),s=Math.sin(a);b.push(palo([c*.62,.32,s*.62],[c*.30,2.05,s*.30],.030,.026,8,{c:'#d8dcda'}));const a2=(i+1)*TAU/4+TAU/8,C=Math.cos(a2),S_=Math.sin(a2);for(const[y,r]of[[.85,.525],[1.45,.415],[2.05,.30]])b.push(palo([c*r,y,s*r],[C*r,y,S_*r],.017,.017,6,{c:'#c6ccca'}));b.push(palo([c*.525,.85,s*.525],[C*.415,1.45,S_*.415],.012,.012,6,{c:'#c6ccca'}));
   const f=i*TAU/4,X=Math.cos(f),Z=Math.sin(f);b.push([bxg(.66,.48,.03),{p:[X*.50,1.18,Z*.50],r:[0,-f+Math.PI/2,0],c:'#e8ebea',k:4}],[bxg(.60,.42,.034),{p:[X*.503,1.18,Z*.503],r:[0,-f+Math.PI/2,0],c:v=>Math.abs((v.x*10+50)%1-.5)>.45||Math.abs((v.y*9.6+50)%1-.5)>.45?'#8fa1b8':'#14233f',k:4}]);
   b.push([tog(.07,.016,6,14),{p:[Math.cos(f+.78)*.98,.36,Math.sin(f+.78)*.98],r:[0,-f-.78,0],c:'#9aa2a2',k:218}])}
  b.push([cyg(.34,.34,.045,26),{p:[0,2.08,0],c:'#f2b81c',k:4}],[cyg(.10,.13,.20,18),{p:[0,2.20,0],c:'#30383a'}],[cyg(.085,.085,.17,18),{p:[0,2.385,0],c:'#ffd98a',k:5}],[cyg(.03,.10,.05,18),{p:[0,2.495,0],c:'#30383a'}]);
  b.push(palo([.20,2.10,0],[.20,2.95,0],.014,.012,7,{c:'#dfe3e2'}));for(let i=0;i<3;i++){const a=i*TAU/3,X=Math.cos(a)*.14,Z=Math.sin(a)*.14;b.push(palo([.20,2.93,0],[.20+X,2.93,Z],.007,.007,5,{c:'#dfe3e2'}),[new T.SphereGeometry(.045,12,8,0,Math.PI),{p:[.20+X,2.93,Z],r:[0,-a,0],c:'#20282a'}])}b.push(palo([-.18,2.10,.08],[-.18,3.15,.08],.007,.004,5,{c:'#20282a'}),[cyg(.075,.075,.16,14),{p:[-.05,2.2,-.21],c:'#f3f4f2'}]);
  for(let i=0;i<4;i++)b.push([cyg(.10-.01*i,.10-.01*i,.02,16),{p:[-.05,2.16+.045*i,-.21],c:'#e6e8e6'}]);b.push([bxg(.40,.26,.012),{p:[0,.62,.565],r:[-.2,0,0],c:'#f5f3ea',k:4}],[bxg(.05,.16,.014),{p:[-.08,.62,.572],r:[-.2,0,0],c:'#1a2326',k:4}],[bxg(.13,.03,.014),{p:[.07,.69,.560],r:[-.2,0,0],c:'#1a2326',k:4}],[bxg(.13,.03,.014),{p:[.07,.55,.588],r:[-.2,0,0],c:'#1a2326',k:4}]);
  for(let i=0;i<40;i++){const a=Math.random()*TAU,y=cas(-.45,-.12),r=y<-.22?.46+(y+.5)*2:1.02+(y+.22)*.8;b.push([spg(cas(.016,.034),6,4),{p:[Math.cos(a)*r,y,Math.sin(a)*r],c:uno(['#6d6b58','#8d8b7a','#3f4a2c'])}])}}
 const d=[];{// damigiana impagliata col tappo di cera e un rotolo di carta dentro
  const pf=[[0,-.36],[.20,-.35],[.29,-.27],[.33,-.12],[.32,.04],[.25,.18],[.13,.27],[.075,.33],[.07,.45],[.085,.47],[.085,.50],[.06,.51]].map(p=>new T.Vector2(...p));d.push([new T.LatheGeometry(pf,36),{c:v=>mesc('#2f6b52','#0f2e24',.5-v.y),k:4,ao:(v,n)=>.7+.3*Math.max(0,n.y)}]);
  for(let j=0;j<9;j++){const y=-.33+j*.052,r=[.24,.292,.318,.333,.336,.336,.328,.315,.292][j];d.push([tog(r,.024,7,40),{p:[0,y,0],r:[Math.PI/2,0,j*.7],c:v=>mesc('#c29a5a','#6d4e28',.5+.5*Math.sin(Math.atan2(v.y,v.x)*22+j*3.14)),k:217}])}
  for(let i=0;i<16;i++){const a=i*TAU/16;d.push(palo([Math.cos(a)*.345,-.18,Math.sin(a)*.345],[Math.cos(a)*.31,.11,Math.sin(a)*.31],.012,.012,5,{c:'#a37d45',k:217}))}
  d.push([cyg(.062,.068,.09,16),{p:[0,.53,0],c:'#a8231a',k:4}]);for(let i=0;i<5;i++){const a=i*1.3;d.push([new T.CapsuleGeometry(.014,.05+.03*(i%3),4,6),{p:[Math.cos(a)*.083,.455-.015*(i%3),Math.sin(a)*.083],c:'#a8231a',k:4}])}for(const s of[1,-1])d.push([tog(.065,.014,7,16),{p:[s*.30,.10,0],r:[0,0,0],c:'#b28b4e',k:217}]);
  d.push(palo([0,.5,0],[.05,1.25,0],.008,.006,6,{c:'#d9c9a0'}),telo(8,5,(u,v)=>[.045+u*.34,1.22-v*.20,.03*Math.sin(u*7)*u],{c:'#d8402a',k:4}),telo(8,5,(u,v)=>[.045+(1-u)*.34,1.22-v*.20,.03*Math.sin((1-u)*7)*(1-u)],{c:'#d8402a',k:4}))}
 return GEO_={cassa:cas_,boa:mb(b),bott:mb(d)}}
const DATI={cassa:{r:1.1,y:.10,te:.13,n:'Cassa'},boa:{r:1.4,y:.10,te:.07,n:'Boa'},bott:{r:.7,y:.12,te:.24,n:'Damigiana'}};
function metti(tipo,x,z,m){const o=new T.Mesh(forme()[tipo],landD);o.frustumCulled=false;scene.add(o);const g={tipo,m,o,x,z,a:Math.random()*TAU,f:Math.random()*9,s:KIT().prendi(),t:0,y:0,pr:0,...DATI[tipo]};OG.push(g);return g}
function togli_(g){const i=OG.indexOf(g);if(i>=0)OG.splice(i,1);KIT().molla(g.s);scene.remove(g.o)}
function pulisci_(){for(const g of [...OG])scene.remove(g.o);OG.length=0;PO=null;if(anelloM)anelloM.visible=false;seg.hidden=true}
let PO=null;                                            // punto della boa: {x,z,k tenuta,m}
/* punti liberi attorno al banco, lontani fra loro e dai siti gia' segnati */
function punti(u,n,d0,d1,sep){const L=[];for(let g=0;g<500&&L.length<n;g++){const a=Math.random()*TAU,d=cas(d0,d1),x=u.cx+Math.cos(a)*d,z=u.cz+Math.sin(a)*d;if(toH(x,z)[1]<210||!KIT().largo(x,z)||L.some(p=>Math.hypot(p[0]-x,p[1]-z)<sep))continue;L.push([x,z])}return L}
const mappaSito=(u,m)=>{if(!u.siti||u.siti.some(s=>s.mappa))return;const p=punti(u,1,60,150,0)[0];if(p)u.siti.push({x:p[0],z:p[1],tipo:'relitto',seme:Math.random()*1e6|0,visto:1,fatto:0,rel:u.k,fort:2.4,mappa:1})};
G.su('prepara',u=>{pulisci_();segui=null;seguiT=0;if(u.sf)return;for(const m of vive())if(TIPI[m.t].g){m.v=0;delete m.ten}
 for(const m of attive(u)){if(m.t==='alla')for(const[x,z]of punti(u,m.q+1,50,170,55))metti('cassa',x,z,m);if(m.t==='boa'){const p=punti(u,1,70,170,0)[0];if(p)PO={x:p[0],z:p[1],k:0,m}}if(m.t==='msg'){if(m.st)mappaSito(u,m);else{const p=punti(u,1,60,160,0)[0];if(p)metti('bott',p[0],p[1],m)}}if(m.t==='kraken'&&u.k===2)u.krak=1}});
for(const e of['porto','libero'])G.su(e,()=>{pulisci_();aPill('')});
/* dal mare alla coperta: un arco, poi sparisce fra le casse */
function issa(g,dt){g.pr+=dt/1.15;const k=Math.min(1,g.pr),e=k*k*(3-2*k);m1.set(g.x,g.y+g.yo,g.z);m2.set(0,2.0,-4.6).applyMatrix4(boat.matrixWorld);g.o.position.lerpVectors(m1,m2,e);g.o.position.y+=Math.sin(Math.min(1,k*1.05)*Math.PI)*2.6;g.o.rotation.y+=dt*1.6;if(Math.random()<dt*50*(1-k))emit(g.o.position.x+cas(-.4,.4),g.o.position.y-.4,g.o.position.z+cas(-.4,.4),cas(-.5,.5),cas(-1,.3),cas(-.5,.5),cas(.4,.9),1);
 if(k>=1){SU.tonfo?.(.5);togli_(g);const m=g.m,p=m.v||0;if(g.tipo==='cassa'){m.v=p+1;avanza(m,p);if(m.ok)for(const o of [...OG])if(o.m===m&&o.tipo==='cassa'&&!o.pr)o.fine=1}
  if(g.tipo==='bott'){m.st=1;salva();mappaSito(U,m);avviso(m,'La mappa segna un relitto',0);say('Nella damigiana c\'è una mappa: guarda la carta nautica','bene',5);try{SU.tesoro?.(2)}catch(e){}}}}
const seg=(()=>{const e=mk('div','hud mk');e.id='mkMis';e.style.color='#ffcf5c';e.append(mk('b'));e.hidden=true;document.body.append(e);return e})();
function anello(){if(anelloM)return anelloM;const n=mobile?48:72,P=[],I=[];for(let i=0;i<=n;i++)for(const s of[0,1]){const a=i/n*TAU;P.push(Math.cos(a),s,Math.sin(a))}for(let i=0;i<n;i++){const a=i*2;I.push(a,a+2,a+1,a+1,a+2,a+3)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);
 anelloM=new T.Mesh(g,new T.ShaderMaterial({glslVersion:T.GLSL3,transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{k:{value:0},t:{value:0}},vertexShader:'out vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'in vec3 p;out vec4 o;uniform float k,t;void main(){float a=atan(p.z,p.x)/6.2831853+.5,f=pow(1.-p.y,2.2),s=.72+.28*sin(a*75.4+t*2.);vec3 c=mix(vec3(1.,.78,.25),vec3(.45,1.,.62),step(a,k));o=vec4(c*1.1,f*s*.46);}'}));anelloM.frustumCulled=false;anelloM.renderOrder=6;anelloM.visible=false;scene.add(anelloM);return anelloM}
const RB=17;
G.ogni.push(dt=>{const u=U;if(modo!=='uscita'||!u||u.sf){if(OG.length||PO)pulisci_();return}
 if(u.fine>1){pill(u,dt);if(anelloM)anelloM.visible=false;return}const K_=KIT();
 for(const g of [...OG]){g.t+=dt;if(g.fine){togli_(g);continue}g.D=Math.hypot(g.x-B.p.x,g.z-B.p.z);if(g.pr){issa(g,dt);continue}g.x+=windD.x*.12*dt;g.z+=windD.y*.12*dt;g.a+=dt*.05;const w=K_.acquaIn(g.s,g.x,g.z);if(g.t<.3)g.y=w;g.y+=(w-g.y)*Math.min(1,dt*7);const e=g.te*(1+cur*1.1);g.yo=DATI[g.tipo].y;g.o.position.set(g.x,g.y+g.yo,g.z);e_.set(Math.sin(time*1.13+g.f)*e,g.a,Math.sin(time*.87+g.f*2)*e,'YXZ');g.o.quaternion.setFromEuler(e_);if(g.D<45)G.schiuma?.(g.x,g.z,g.r*1.2,.16);
  if(!G.att&&u.fine<1&&g.tipo!=='boa'&&g.D<24&&K_.scafo(g.x,g.z)-g.r<1.9){g.pr=.001;SU.tuffo2?.();for(let i=0;i<24;i++)emit(g.x+cas(-.6,.6),g.y,g.z+cas(-.6,.6),cas(-1.5,1.5),cas(1,4),cas(-1.5,1.5),cas(.6,1.2),i%3?0:1);say(g.tipo==='cassa'?'Cassa a bordo':'Presa: vediamo cosa dice','bene',2)}}
 // la boa: barca ferma dentro il cerchio
 if(PO){const m=PO.m,d=Math.hypot(PO.x-B.p.x,PO.z-B.p.z),v=Math.hypot(B.v.x,B.v.z)*1.944,A=anello(),in_=d<RB&&!G.att;if(!PO.fatta){if(in_&&v<3.2)PO.k=Math.min(1,PO.k+dt/5);else PO.k=Math.max(0,PO.k-dt*(in_?.06:.25));PO.v=v;PO.d=d;if(PO.k>=1){PO.fatta=1;const g=metti('boa',B.p.x-Math.sin(B.hd||0)*13,B.p.z-Math.cos(B.hd||0)*13,m);for(let i=0;i<70;i++)emit(g.x+cas(-1,1),B.p.y+cas(0,1),g.z+cas(-1,1),cas(-3,3),cas(2,7),cas(-3,3),cas(.8,1.8),i%3?0:1);SU.tonfo?.(1);SU.boa?.();const p=m.v||0;m.v=1;avanza(m,p)}}
  A.visible=!PO.fatta&&d<330;if(A.visible){A.position.set(PO.x,B.p.y*.15-.9,PO.z);A.scale.set(RB,3.6,RB);A.material.uniforms.k.value=PO.k;A.material.uniforms.t.value=time}}else if(anelloM)anelloM.visible=false;
 // cartello sul mare: l'oggetto piu' vicino
 let b=null;for(const g of OG)if(g.tipo!=='boa'&&!g.pr&&(!b||g.D<b.D))b=g;const L=!G.att&&u.net.s===0&&u.sos.s!==1&&u.fine<1;if(L&&PO&&!PO.fatta&&(!b||PO.d<b.D))segna(seg,PO.x,5,PO.z,PO.d<RB?'':`Punto della boa ${met(PO.d)}`);else segna(seg,b?b.x:0,b?b.y+2.2:0,b?b.z:0,L&&b&&b.D<520&&b.D>12?`${b.n} ${met(b.D)}`:'');
 for(const m of attive(u)){const f=TIPI[m.t].viva;if(f){const p=m.v||0;m.v=f(m,u);if(TIPI[m.t].p){if(m.v>=m.q&&p<m.q&&(TIPI[m.t].vale?.(m,u)??1)&&!m.av){m.av=1;avviso(m,'Ci sei: ora torna in porto',0)}if(m.v<m.q)m.av=0}else avanza(m,p)}}
 pill(u,dt)});
G.mete.push(u=>{if(!PO||PO.fatta||PO.d>70||G.att||u.fine)return'';return PO.d>RB?'Entra nel cerchio e ferma la barca':PO.v>3.2?`Rallenta: ${PO.v.toFixed(1).replace('.',',')} nodi, ne servono meno di 3`:`Tieni la posizione: ${Math.ceil((1-PO.k)*5)} s`});
G.radar.push((punto,g)=>{const u=U;if(!u||u.sf)return;const q=(x,z)=>punto(x,z,'#ffcf5c',(a,b)=>{g.beginPath();g.moveTo(a-7,b-7);g.lineTo(a+7,b+7);g.moveTo(a+7,b-7);g.lineTo(a-7,b+7);g.lineWidth=3.2;g.strokeStyle='#ffcf5c';g.stroke()});for(const o of OG)if(!o.pr&&o.tipo!=='boa')q(o.x,o.z);if(PO&&!PO.fatta)q(PO.x,PO.z)});
(G.segni??=[]).push(c=>{if(!c.u||c.u.sf||c.u.fine>1)return;const{g,pW}=c,e=c.N?'#ffd76a':'#a2410f',s=(x,z,t)=>{const[a,b]=pW(x,z);if(!c.vis(a,b,12))return;g.globalAlpha=1;c.ink(e,2.6);g.beginPath();g.moveTo(a-7,b-7);g.lineTo(a+7,b+7);g.moveTo(a+7,b-7);g.lineTo(a-7,b+7);g.stroke();c.sim(a,b,12);c.et(t,a,b,14,{s:13.5,b:1,c:e})};for(const o of OG)if(!o.pr)s(o.x,o.z,o.n);if(PO&&!PO.fatta)s(PO.x,PO.z,'Punto della boa')});
/* ── Riga a schermo: la missione che si muove, altrimenti a turno ── */
const P_=(()=>{const e=mk('div','hud gio'),i=mk('i'),d=mk('div'),b=mk('b'),s=mk('span'),u=mk('u');e.id='mis';e.hidden=true;d.append(b,s);e.append(i,d,u);document.body.append(e);return{e,i,b,s,u,m:null,k:-1}})();let pT=0,giro=0;
const pronta=(m,u)=>TIPI[m.t].p&&(m.v||0)>=m.q&&(TIPI[m.t].vale?.(m,u)??1);
const stato=(m,u)=>{const T_=TIPI[m.t],v=Math.min(m.v||0,m.q);if(m.ok)return'Compiuta';if(u&&pronta(m,u))return'Fatta: rientra in porto';const s=u&&adatta(m,u)?T_.s?.(m,u):null;if(s)return s;if(m.t==='barca')return`${eu(Math.min(PG.eur,2600))} di ${eu(2600)}`;if(m.t==='msg')return m.st?'Cerca il punto sulla carta':'Cerca la damigiana';if(m.q===1&&!T_.un)return'Da fare';return`${mig(Math.floor(v))} di ${mig(m.q)}${T_.un?' '+T_.un:''}`};
function aPill(t){P_.e.hidden=!t}
function pill(u,dt){if((pT-=dt)>0)return;pT=.2;seguiT-=.2;const L=attive(u);if(!L.length||u.fine>1){P_.e.hidden=true;return}let m=seguiT>0&&L.includes(segui)?segui:null;if(!m){giro+=.2;m=L[Math.floor(giro/7)%L.length]}
 if(P_.m!==m){P_.m=m;P_.i.textContent='';P_.i.append(ico(TIPI[m.t].ic));tx(P_.b,m.tit)}P_.e.hidden=false;tx(P_.s,stato(m,u));P_.e.classList.toggle('ok',!!pronta(m,u));P_.u.style.setProperty('--k',clamp((m.v||0)/m.q,0,1).toFixed(3))}
{G.su('sotto',()=>{if(U&&!U.sf)pill(U,.1)})}
/* ── In porto: conti, scadenze, nuove offerte ── */
let NO_='';
function conto(u,riga){NO_='';if(u.sf)return 0;let t=0,perso=u.fine===3;const g0=grado();if(!perso&&!u.riva)for(const m of attive(u)){const T_=TIPI[m.t];if(T_.p){m.v=T_.viva(m,u);if(pronta(m,u)){m.ok=1}}}
 const paga=m=>{t+=m.eur;riga((m.pr!==undefined?'Prologo: ':m.n!==undefined?`Capitolo ${m.n+1}: `:'Contratto: ')+m.tit,'+'+eu(m.eur));if(m.te&&TES[m.te]){PG.tes.push(m.te);riga(`In dono: ${TES[m.te].n}`,`vale ${eu(TES[m.te].v)}`)}M.fama+=m.fa||(m.pr!==undefined?1:m.n>8?4:m.n>4?3:2);M.fatte++};
 const c=capitolo();if(c?.ok){paga(c);if(c.pr!==undefined){M.pre=Math.min(PRE.length-1,(M.pre|0)+1);M.cor=null}else M.cap++;const n=capitolo();NO_=n?`${n.pr!==undefined?'Nuovo incarico':'Nuovo capitolo'} da ${chi_(n)}: ${n.tit}.`:'Hai finito la storia: la bacheca resta aperta.'}
 for(const m of [...M.att]){if(m.ok){paga(m);M.att.splice(M.att.indexOf(m),1)}else if(!u.riva&&--m.us<=0){M.att.splice(M.att.indexOf(m),1);NO_+=(NO_?' ':'')+`Contratto scaduto: ${m.tit}.`}}
 if(grado()>g0)NO_=`Ora sei ${GRADI[grado()][1]}. `+NO_;M.bac=M.bac.filter(()=>Math.random()<(u.riva?.7:.35));offerte();M.vis=0;return t}
/* ── Scheda Missioni ── */
const barra=(k,t)=>{const b=mk('div','misB'),i=mk('i'),u=mk('u');u.style.transform=`scaleX(${clamp(k,0,1)})`;i.append(u);b.append(i,mk('span','',t));return b};
const fem=z=>z.la.startsWith('la '),dove_=m=>{const z=ZONE[m.z];return m.zm!==undefined&&m.zm===m.z?`Solo al${fem(z)?'la ':' '}${z.n}`:m.z?`${m.z===2?(fem(z)?'Alla ':'Al '):fem(z)?'Dalla ':'Dal '}${z.n}${m.z===2?'':' in poi'}`:''};
function premio(m){const p=mk('p','misP');if(m.eur)p.append(mk('b','',eu(m.eur)));if(m.te){const w=mk('span','mt');w.append(icona(TK.indexOf(m.te)),document.createTextNode(TES[m.te].n));p.append(w)}return p}
function carta_(m,i,bac){const k=mk('article','misC'+(bac?' off':' att')),d=mk('div'),z=dove_(m),T_=TIPI[m.t];k.append(volto(m,mk('i')),d);d.append(mk('h4','',m.tit),mk('small','',chi_(m)),mk('p','ob',T_.o(m)+(z?`. ${z}`:'')));if(!bac&&(m.q>1||T_.un)&&!T_.g)d.append(barra((m.v||0)/m.q,stato(m)));if(bac)d.append(mk('p','q',m.txt));const f=mk('div','misF'),b=mk('button','',bac?'Accetta':'Lascia');f.append(premio(m));if(!bac)f.append(mk('span','us',m.us>1?`Scade fra ${m.us} uscite`:'Ultima uscita utile'));f.append(b);d.append(f);
 if(bac){b.className='pri';b.disabled=M.att.length>=maxAtt();b.setAttribute('aria-label',`Accetta ${m.tit}`);b.onclick=()=>{M.bac.splice(i,1);m.us=USC;m.v=0;M.att.push(m);salva();SU.ok();G.di('missione',m);ridis()}}else{b.setAttribute('aria-label',`Lascia ${m.tit}`);b.onclick=()=>{if(!b.sic){b.sic=1;b.textContent='Sicuro?';setTimeout(()=>{if(b.isConnected){b.sic=0;b.textContent='Lascia'}},2600);return}M.att.splice(i,1);salva();ridis()}}return k}
let EL_=null;const ridis=()=>{if(EL_)scheda_(EL_);segno()};
function scheda_(el){EL_=el;el.textContent='';offerte();M.vis=1;const g=grado(),G1=GRADI[g+1],c=capitolo();
 {const h=mk('div','misG'),t=mk('div');t.append(mk('b','',GRADI[g][1]),mk('span','',G1?`Fama ${M.fama} di ${G1[0]} per diventare ${G1[1]}`:`Fama ${M.fama}: oltre non c'è nessuno`));h.append(t,barra(G1?(M.fama-GRADI[g][0])/(G1[0]-GRADI[g][0]):1,g?`Contratti pagati il ${g*10}% in più`:'A ogni grado i contratti pagano di più'));el.append(h)}
 if(c){const k=mk('article','misS'),d=mk('div'),z=dove_(c),no=c.z!==undefined&&PG.tot<ZONE[c.z].need;k.append(volto(c,mk('i')),d);d.append(mk('small','',c.pr!==undefined?`Prologo, ${c.pr+1} di ${PRE.length}, ${chi_(c)}`:`Capitolo ${c.n+1} di ${STORIA.length}, ${chi_(c)}`),mk('h3','',c.tit),mk('p','q',c.txt));const o=mk('p','ob',TIPI[c.t].o(c)+(z?`. ${z}`:''));d.append(o);if(no)d.append(mk('p','male',`${ZONE[c.z].n} si apre a ${eu(ZONE[c.z].need)} guadagnati, sei a ${eu(PG.tot)}`));if(c.q>1&&!TIPI[c.t].g)d.append(barra((c.v||0)/c.q,stato(c)));d.append(premio(c));el.append(k)}else el.append(mk('p','nota','La storia è finita: tredici capitoli su tredici. La bacheca resta aperta.'));
 {const p=mk('ol','misD');p.setAttribute('aria-label',`${M.cap} capitoli conclusi su ${STORIA.length}`);STORIA.forEach((s,i)=>{const l=mk('li',i<M.cap?'si':i===M.cap?'ora':'');l.title=i<=M.cap?s.tit:'';p.append(l)});el.append(p)}
 if(M.att.length){el.append(mk('h3','tit',`Contratti in corso, ${M.att.length} di ${maxAtt()}`));M.att.forEach((m,i)=>el.append(carta_(m,i,0)))}
 el.append(mk('h3','tit','Bacheca del porto'));el.append(mk('p','nota sopra',M.att.length>=maxAtt()?`Hai già ${maxAtt()} contratti: finiscine uno o lascialo.`:`Puoi tenere ${maxAtt()} contratti insieme. Ne arrivano di nuovi a ogni rientro.`));M.bac.forEach((m,i)=>el.append(carta_(m,i,1)))}
/* pallino sulla linguetta e riga nella scheda Uscita */
function segno(){offerte();$('tM')?.classList.toggle('nuovo',!M.vis);const b=$('uMi');if(!b)return;const z=PG.zona,L=vive(),q=L.filter(m=>(m.z===undefined||z>=m.z)&&(m.zm===undefined||z<=m.zm));b.textContent='';const m=q[0]||L[0];if(!m){b.hidden=true;return}b.hidden=false;const d=mk('div');d.append(mk('small','',q.length>1?`${q.length} missioni in questa zona`:q.length?'Missione':'Missione in un\'altra zona'),mk('b','',m.tit),mk('span','',TIPI[m.t].o(m)));b.append(volto(m,mk('i')),d)}
/* elenco nella pausa */
function pausa_(){const e=$('pMi');if(!e)return;e.textContent='';if(!U||U.sf)return;const L=tutte().filter(m=>m.ok||adatta(m,U));if(!L.length)return;for(const m of L){const l=mk('li',m.ok?'si':''),d=mk('div');d.append(mk('b','',m.tit),mk('span','',m.ok?'Compiuta: si paga in porto':TIPI[m.t].o(m)));l.append(ico(TIPI[m.t].ic),d,mk('em','',m.ok?'':stato(m,U)));e.append(l)}}
G.su('pausa',pausa_);
G.dev={...G.dev,MIS:{M:()=>M,TIPI,STORIA,FAB,OG,po:()=>PO,evento,avviso,compiuta,metti,attive,forme,offerte,conto,seg,pill:P_}};
return{scheda:scheda_,segno,conto,stato:()=>{const g=grado(),c=capitolo();return{nome:GRADI[g][1],fama:M.fama,da:GRADI[g][0],poi:GRADI[g+1]?.[0]||0,cap:c&&{tit:c.tit,o:c.ok?'Compiuta: si paga al rientro':TIPI[c.t].o(c)}}},nota:()=>NO_,pronte:()=>tutte().some(m=>m.ok)}})();
