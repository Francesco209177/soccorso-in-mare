/* ───────── CHIAMATE SEMPRE DIVERSE
   Le chiamate di gioco.js (MIS) sono la traccia. Qui, a ogni giro, se ne compone una versione: ora, nebbia, chi e quante persone, da quanto sono in acqua, nome della barca, e zero, uno o due
   imprevisti che si scoprono solo in mare. PG.seme decide la versione: resta la stessa finche' non si esce o non si chiede altro ('nuove'), cosi' la lobby dice sempre la verita'.
   Ogni frase della radio nasce qui da pezzi contati (frasi() le elenca tutte): serve a voci/, che le ha registrate una per una. cfg.fisse=1 tiene le chiamate di partenza (prove). ───────── */
const CHIAMATE=(()=>{const s={},B={};for(const k in MIS)B[k]={...MIS[k]};
/* numeri casuali che a parita' di seme sono sempre gli stessi */
const caso=a=>()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const MIN={4:'quattro',6:'sei',8:'otto',11:'undici',14:'quattordici'},QUANTE=['','una persona','due persone','tre persone'],IN=['','','In due','In tre'],
 NAVI=[{uomo:['Santa Rita','Due Fratelli','Nuova Speranza','Gabbianella'],fuoco:['Maestrale','Zagara','Airone'],affonda:['Stella Polare','Madre Mia','Tre Sorelle'],nave:'Adriana'},
  {uomo:['Solveig','Aurora','Freya','Marianna'],fuoco:['Vento del Nord','Ingrid','Airone'],affonda:['Orsa Minore','Olga','Tre Sorelle'],nave:'Baltica'},
  {uomo:['La Paloma','Rosalinda','Santa Marta','El Pelicano'],fuoco:['Caracola','Isabela','Airone'],affonda:['La Milagrosa','Consuelo','Tre Sorelle'],nave:'Esmeralda'}][MO],
 ORA={day:'Di giorno',dusk:'All\'imbrunire',night:'Di notte',sunset:'Al tramonto'};
/* chi puo' essere in acqua: figura, come lo si chiama, come lo dice la radio, vestiti */
const CHI={uomo:[['uomo','il marinaio','Un marinaio è finito','mare'],['uomo','il nostromo','Il nostromo è finito','mare'],['donna','la marinaia','Una marinaia è finita','mare'],['ragazzo','il mozzo','Il mozzo, un ragazzo, è finito','mare'],['donna','la biologa','Una biologa che era a bordo è finita','viaggio']],
 pilota:[['donna','la pilota','','viaggio'],['uomo','il pilota','','viaggio']],aereo:[['uomo','il passeggero','','viaggio'],['donna','la passeggera','','viaggio'],['ragazzo','il ragazzo','','viaggio']],
 kayak:[['ragazzo','il canoista','un ragazzo','muta'],['donna','la canoista','una donna','muta'],['uomo','il canoista','un uomo','muta']],
 fuoco:[['uomo','lo skipper','','viaggio'],['donna','la velista','','terra'],['ragazzo','il ragazzo','','terra']],
 affonda:[['uomo','il comandante','','mare'],['donna','la motorista','','mare'],['ragazzo','il mozzo','','mare'],['uomo','il marinaio','','mare']],
 piu:[['donna','la dispersa','una donna','terra'],['uomo','il disperso','un uomo','terra'],['ragazzo','il ragazzo disperso','un ragazzo','terra']]};
const ORE={uomo:{night:5,dusk:2.2,sunset:1,day:1.6},aereo:{dusk:3,day:3,sunset:2,night:1.6},kayak:{day:5,sunset:3,dusk:1.6},fuoco:{night:5,dusk:3,sunset:1},affonda:{sunset:3,dusk:3,day:2,night:2}};
/* le frasi, una funzione per tipo. T: come comincia la chiamata */
const T={uomo:'uomo a mare',aereo:'aereo in mare',kayak:'kayak rovesciato',fuoco:'barca in fiamme',affonda:'peschereccio che affonda'},
 F={testa:k=>`${CENTRALE} a tutte le unità: ${T[k]}.`,pesch:n=>`Chiama il peschereccio ${n}.`,finito:(c,m)=>`${c} in acqua ${MIN[m]} minuti fa.`,
 giub:['Ha il giubbotto e la lucetta.','Hanno il giubbotto e la lucetta.','Ha il giubbotto, ma la lucetta non funziona: usate la termocamera.','Una delle lucette non funziona: usate la termocamera.'],
 posto:'La posizione è quella della caduta: vento e corrente hanno già spostato tutto.',
 mono:(n,m)=>`Monomotore con ${QUANTE[n]} a bordo, ammarato ${MIN[m]} minuti fa.`,mono2:'Il segnale si è interrotto. Cercate la chiazza e i giubbotti: l\'aereo non galleggerà a lungo.',
 kay:m=>`Da terra hanno visto un kayak arancione capovolgersi ${MIN[m]} minuti fa.`,kay2:c=>`A bordo c'era ${c}, con il giubbotto.`,kay3:'Il kayak vuoto corre col vento più di chi ci stava sopra: se trovate lo scafo, risalite il vento.',
 fuo:n=>`Veliero ${n}: incendio a bordo.`,fuo2:(n,m)=>`${IN[n]} si sono buttati in acqua con i giubbotti ${MIN[m]} minuti fa.`,fuo3:'Il rogo si vede da lontano, ma loro non sono lì: la barca scarroccia più in fretta di una persona.',
 aff:n=>`Motopesca ${n}: una falla a poppa, le pompe non ce la fanno.`,aff2:(n,m)=>`${IN[n]} hanno lasciato la barca ${MIN[m]} minuti fa.`,aff3:'Hanno i giubbotti e un razzo. Il peschereccio resta a galla ancora per poco.',
 neb:['Sulla zona ci sono banchi di nebbia: a tratti si vede poco.','C\'è nebbia fitta: affidatevi alla termocamera e alle orecchie.'],
 piu:c=>`Attenzione: manca un'altra persona, ${c}. Nessuno l'aveva segnalata.`,piuK:'Attenzione: un amico si è buttato in acqua per aiutare. Adesso manca anche lui.',piu2:'Cercate sottovento: la zona è aggiornata sulla vostra carta.',
 pos:d=>`Correzione della posizione: il segnale satellitare è più a ${d}. La zona è aggiornata sulla vostra carta.`,
 tempo:'Avviso a tutte le unità: il fronte arriva prima del previsto. Mare in aumento.',banco:['Dalla costa segnalano un banco di nebbia in arrivo sulla zona.','La nebbia si sta alzando.'],
 nave:`Qui mercantile ${NAVI.nave}: la nostra vedetta ha visto qualcosa in acqua. Vi passiamo la posizione.`,grave:'Attenzione: quella persona non si muove. Fate in fretta.',
 mot:{eli:['Turbina due fuori servizio. Teniamo con una sola: niente manovre brusche.','Turbina due ripartita. Abbiamo di nuovo tutta la potenza.','Copilota','Una turbina ferma: metà potenza','Turbina ripartita'],
  ved:['Motore di sinistra fermo. Ci metto le mani, datemi un minuto.','Ripartito. Adesso potete spingere.','Motorista','Un motore fermo: si va piano','Motore ripartito'],
  gom:['Un fuoribordo si è spento: ha preso acqua. Provo a farlo ripartire.','Ripartito. Adesso potete spingere.','Equipaggio','Un fuoribordo spento: si va piano','Motore ripartito'],
  moto:['L\'idrogetto ha preso un\'alga. La tolgo io, un momento.','Libero. Si riparte.','Equipaggio','Idrogetto intasato','Idrogetto libero']}};
const VERSI=['nord','sud','est','ovest'],maiu=t=>t.charAt(0).toUpperCase()+t.slice(1);
/* ── comporre ── */
const giro=(k,seme)=>{const r=caso(seme*7919+k.length*104729+k.charCodeAt(0)*3571+MO*911);for(let i=0;i<4;i++)r();return r};
function componi(k){const b=B[k],m=MIS[k];if(b.eser||cfg.fisse)return m;const r=giro(k,PG.seme|0),un=a=>a[Math.floor(r()*a.length)],pesa=o=>{let t=0;for(const q in o)t+=o[q];t*=r();for(const q in o)if((t-=o[q])<=0)return q;return Object.keys(o)[0]},pesca=(l,n)=>{l=l.slice();const o=[];while(o.length<n&&l.length)o.push(l.splice(Math.floor(r()*l.length),1)[0]);return o};
 const tod=pesa(ORE[k]),fa=+un(Object.keys(MIN)),q=r(),neb=q<.56?0:q<.84?.5:.82,buio=tod!=='day';
 const n=k==='uomo'?(r()<.70?1:2):k==='kayak'?1:k==='aereo'?+pesa({1:1,2:2.4,3:2.6}):k==='fuoco'?(r()<.64?2:3):(r()<.38?2:3);
 const l=k==='aereo'?[un(CHI.pilota),...pesca(CHI.aereo,n-1)]:pesca(CHI[k],n);
 // imprevisti: quanti e quali
 const imp=[],x=r(),I=x<.26?0:x<.76?1:2,pe={piu:n>2?0:k==='uomo'||k==='kayak'?1.5:2.6,motore:2,tempo:1.4,banco:neb?0:1.4,pos:2,nave:1.4,grave:2.2,buia:buio&&k!=='kayak'?1.6:0};
 for(let i=0;i<I;i++){const c=pesa(pe);pe[c]=0;if(c==='pos')pe.nave=0;if(c==='nave')pe.pos=0;imp.push(c)}
 const chi=l.map(([f,nome,,ab],i)=>[f,+(35.55-.10*fa+(r()-.5)*.5).toFixed(1),B[k].chi[Math.min(i,B[k].chi.length-1)][2],nome,{ab}]);
 if(imp.includes('grave')){const c=chi[Math.floor(r()*chi.length)];c[1]=+(c[1]-1.7).toFixed(1);c[4].grave=1}if(imp.includes('buia'))chi[Math.floor(r()*chi.length)][4].buia=1;
 const bu=imp.includes('buia'),nome=NAVI[k]?un(NAVI[k]):'',ra=[F.testa(k)];let d='',br='';const o=ORA[tod]+(neb>.6?', nella nebbia':neb?', fra banchi di nebbia':'');
 if(k==='uomo'){const c=n>1?'Due dell\'equipaggio sono finiti':l[0][2];ra.push(F.pesch(nome),F.finito(c,fa),F.giub[bu?n>1?3:2:n>1?1:0],F.posto);d=`${o}, ${c.charAt(0).toLowerCase()+c.slice(1)} in mare dal peschereccio ${nome}.`;br=`${c} in mare dal peschereccio ${nome}.`}
 else if(k==='aereo'){ra.push(F.mono(n,fa),F.mono2);d=`${o}, un aereo da turismo è sceso in mare col motore spento. ${maiu(QUANTE[n])} in acqua, l'aereo affonda.`;br=`Aereo da turismo ammarato, ${QUANTE[n]} a bordo.`}
 else if(k==='kayak'){ra.push(F.kay(fa),F.kay2(l[0][2]),F.kay3);d=`${o}, un kayak si è capovolto poco fuori dal porto. ${maiu(l[0][2])} in acqua: il vento porta via lo scafo.`;br=`Kayak rovesciato poco fuori dal porto, ${l[0][2]} in acqua.`}
 else if(k==='fuoco'){ra.push(F.fuo(nome),F.fuo2(n,fa),F.fuo3);d=`${o}, la barca a vela ${nome} brucia al largo. ${IN[n]} si sono buttati in acqua: il rogo si vede da lontano, loro no.`;br=`Barca a vela in fiamme al largo, ${QUANTE[n]} in acqua.`}
 else{ra.push(F.aff(nome),F.aff2(n,fa),F.aff3);d=`${o}, il motopesca ${nome} imbarca acqua da poppa. ${IN[n]} in acqua con i giubbotti: la barca va giù in pochi minuti.`;br=`Peschereccio che affonda, ${QUANTE[n]} hanno lasciato la barca.`}
 if(bu&&k!=='uomo')ra.push(F.giub[3]);if(neb)ra.push(F.neb[neb>.6?1:0]);const di=.84+.36*r();
 return Object.assign(m,b,{tod,fa,neb,chi,imp,radio:ra,d,breve:br,nome,D:[Math.round(b.D[0]*di),Math.round(b.D[1]*di)],zr:Math.round(b.zr*(.86+.022*fa))})}
const tutte=()=>{for(const k in MIS)componi(k)};
function nuove(){PG.seme=((PG.seme|0)+1)%1e6;tutte();salva()}
/* quanto e' difficile: serve ai punti (carriera.js) */
const peso=(m,mare)=>1+({night:.35,dusk:.18,sunset:.06}[m.tod]||0)+(m.neb||0)*.55+[0,.22,.5][mare]*(m.mare?0:1)+(m.imp?.length||0)*.12;
/* ── in mare ── */
const E1={pos:[32,52],motore:[60,115],tempo:[45,95],banco:[50,100],nave:[75,125],piu:[95,130]},POT={eli:.60,ved:.52,gom:.55,moto:.10};
G.su('prepara',u=>{const m=u.m_;s.av=null;s.pot=1;G.neb=m.neb||0;s.nf=rnd(6.28);s.nx=0;u.imp=[];if(m.eser||!m.imp)return;const cap=MEZZI[u.mez]?.cap;
 for(const k of m.imp){if(!E1[k])continue;if(k==='piu'&&(cap&&m.chi.length+1>cap||m.chi.length>2))continue;u.imp.push({k,t:rnd(E1[k][1],E1[k][0]),f:0})}
 for(const q of u.imp){if(q.k==='pos'){/* la prima posizione e' sbagliata: si sposta di fianco rispetto alla rotta, chi e' in acqua resta dov'e' */const l=Math.hypot(u.cx,u.cz),g=u.r()<.5?1:-1,d=rnd(400,290)*(u.mez==='eli'?1.15:1);u.rx=u.cx;u.rz=u.cz;u.cx+=u.cz/l*d*g-u.cx/l*60;u.cz+=-u.rx/l*d*g-u.cz/l*60}
  if(q.k==='piu'){const c=m.mis==='kayak'||u.mis==='kayak'?['uomo','l\'amico','','terra']:CHI.piu[Math.floor(u.r()*3)];q.c=c;q.d=DIS.nascosto(c[0],u.vx,u.vz,{T:34.3+u.r()*.5,vest:1.05,nome:c[1],ab:c[3]});if(!q.d)q.f=2}}});
const libero=()=>MZ.t==='eli'?VER.on!==1&&ELI.h>14&&!ELI.terra:MZ.pic?LEG.f<2:REC.f<2;
const FAI={
 pos(u){if(u.visti)return;const x=u.rx-u.cx,z=u.rz-u.cz;radioDi(F.pos(Math.abs(x)>Math.abs(z)?x>0?'est':'ovest':z>0?'sud':'nord'));u.cx=u.rx;u.cz=u.rz;u.inZ=0;nota(900,.08,.05);say('Posizione corretta: guarda il radar','',3.4)},
 motore(u){const k=MZ.pic||MZ.t,q=F.mot[k];s.av={t:0,T:k==='moto'?11:rnd(66,48),k};radioDi(q[0],q[2]);say(q[3],'male',4);SU.allarme();vib([80,60,80])},
 tempo(u){radioDi(F.tempo);u.sale=.17},
 banco(u){radioDi(F.banco[0]);s.nx=1;s.nt=rnd(120,85)},
 nave(u){if(u.visti)return;radioDi(F.nave,'Mercantile '+NAVI.nave);stringi(.75,.6)},
 piu(u,q){if(!q.d)return;const D=DIS.inAcqua()[0]?.c.p||{x:u.vx+(deriva().x)*.6,z:u.vz+deV.z*.6},a=windA+rnd(.7,-.7),l=rnd(150,95),x=D.x+Math.cos(a)*l,z=D.z+Math.sin(a)*l;DIS.compare(q.d,x,z);radioDi(u.mis==='kayak'?F.piuK:F.piu(q.c[2]));radioDi(F.piu2);say('Manca un\'altra persona','male',4);SU.allarme();
  /* la zona riparte attorno a chi manca, con un po' d'errore */const Zo=zona(),e=rnd(6.28);u.zona.ex+=x+Math.cos(e)*45-Zo.x;u.zona.ez+=z+Math.sin(e)*45-Zo.z;u.zona.r=135;u.piu=1}};
/* prima di dare il rientro: se una notizia deve ancora arrivare, arriva adesso */
function manca(){const u=U,q=u?.imp?.find(q=>q.k==='piu'&&!q.f);if(!q||!q.d)return false;q.f=1;FAI.piu(u,q);return true}
function passo(dt){const u=U;if(!u?.imp)return;const m=u.m_;
 {const o=u.t*.05+s.nf,b=m.neb||0;let n=b>.6?b:b*(.62+.38*Math.sin(o));if(s.nx===1){n=Math.max(n,.80);if((s.nt-=dt)<0){s.nx=2;radioDi(F.banco[1])}}G.neb=n*(MZ.termo?1:1)*sstep(60,420,u.dP)+n*.45*(1-sstep(60,420,u.dP))}
 if(u.sale){const d=Math.min(u.sale,dt*.0032);u.sale-=d;if(u.sale<1e-4)u.sale=0;u.m.t=Math.min(.92,u.m.t+d)}
 if(s.av){const a=s.av;a.t+=dt;s.pot+=((a.t<a.T?POT[a.k]:1)-s.pot)*(1-Math.exp(-dt*1.6));if(a.t>a.T&&!a.f){a.f=1;const q=F.mot[a.k];radioDi(q[1],q[2]);say(q[4],'bene',2.6);SU.ok()}if(a.f&&s.pot>.99){s.pot=1;s.av=null}}
 for(const q of u.imp){if(q.f)continue;const pronto=q.k==='piu'?(u.visti||0)>0&&(q.a=(q.a||0)+dt)>14||u.t>q.t+60:u.t>q.t&&(q.k!=='motore'||libero()&&u.dP>160);if(pronto&&RAD.q.length<2){q.f=1;FAI[q.k](u,q)}}}
G.mol.push(k=>k==='spinta'?s.pot:undefined);G.su('entra',()=>{s.pot=1;s.av=null;s.nx=0;G.neb=0});
G.su('visto',d=>{if(d.grave&&!d.gr){d.gr=1;radioDi(F.grave,MZ.t==='eli'?'Verricellista':'Vedetta')}});
/* un imprevisto a comando (pagina di prova) */
function succede(k){const u=U;if(!u||u.fine||!FAI[k])return;u.imp??=[];let q=u.imp.find(q=>q.k===k&&!q.f);if(!q){q={k,t:0,f:0};if(k==='piu'){const c=CHI.piu[Math.floor(Math.random()*3)];q.c=c;q.d=DIS.nascosto(c[0],u.vx,u.vz,{T:34.4,vest:1.05,nome:c[1],ab:c[3]})}if(k==='pos'){u.rx=u.cx;u.rz=u.cz;u.cx+=320;u.visti=0}u.imp.push(q)}q.f=1;FAI[k](u,q)}
/* tutte le frasi possibili di questa mappa, per chi registra le voci */
function frasi(){const o=[];for(const k in T)o.push(F.testa(k));for(const n of NAVI.uomo)o.push(F.pesch(n));for(const m in MIN){for(const c of[...CHI.uomo.map(q=>q[2]),'Due dell\'equipaggio sono finiti'])o.push(F.finito(c,m));for(const n of[1,2,3])o.push(F.mono(n,m));o.push(F.kay(m));for(const n of[2,3])o.push(F.fuo2(n,m),F.aff2(n,m))}
 for(const q of CHI.kayak)o.push(F.kay2(q[2]));for(const n of NAVI.fuoco)o.push(F.fuo(n));for(const n of NAVI.affonda)o.push(F.aff(n));o.push(...F.giub,F.posto,F.mono2,F.kay3,F.fuo3,F.aff3,...F.neb,F.piuK,F.piu2,F.tempo,...F.banco,F.nave);for(const q of CHI.piu)o.push(F.piu(q[2]));for(const v of VERSI)o.push(F.pos(v));
 const l=o.map(t=>[t,t===F.nave?'Mercantile':'Centrale']);l.push([F.grave,'Vedetta']);for(const k in F.mot)l.push([F.mot[k][0],F.mot[k][2]],[F.mot[k][1],F.mot[k][2]]);return l}
Object.assign(s,{B,succede,componi,nuove,tutte,peso,manca,passo,frasi,pot:1});if(PG.seme===undefined)PG.seme=1+Math.floor(Math.random()*9e5);tutte();return s})();
G.dev={...G.dev,CHIAMATE};
