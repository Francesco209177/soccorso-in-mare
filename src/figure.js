/* ───────── FIG: il guardaroba del Soccorso del Corvo (equipaggio.json, da pipeline/equipaggio3d.py) ─────────
   FIG.veste(P,{giub:1,casco:1,stiv:1...},{tinte}) attacca i capi alle ossa di una Persona; FIG.crea(ruolo,i) fa una persona gia' vestita: mozzo, soccorritore, pilota, operatrice, addetto, barelliere.
   Capi: giub giubbotto galleggiante con radio, gile alta visibilita', casco da mare, cascop da volo, stiv stivali, gino ginocchiere, cint cintura, cosc cosciali; per la donna coda e fascia (gia' su misura, non si stringono). Il sottocasco, le bande su maniche e gambe e i pantaloni piu' larghi li fa il materiale della persona (genteM, voce equ).
   Il corpo e' lo stesso per tutti: quello di donna e' un po' piu' piccolo e i capi si stringono con lui ───────── */
const FIG=(()=>{let D=null,prP=null;const MT={},s={pronta:0};
const TI={giubba:['#c3cf12',.74,0,'cordura'],giubba2:['#1d2529',.78,0,'cordura'],cordnera:['#14181b',.84,0,'cordura'],fettnera:['#14171a',.74,0,'fettuccia'],strisce:['#e4e9e6',.26,.30,0],guscio:[LIVREA.arancio,.22,0,'vernice'],guscio2:['#eef0ea',.24,0,'vernice'],bordo:['#101315',.62,0,'gomma'],visiera:['#26343b',.06,.85,0],imbott:['#1a1e21',.92,0,0],suola:['#0e1012',.72,0,'gomma'],suola2:['#e2ae0c',.5,0,'gomma'],tasto:['#d6dcd9',.5,0,0],lente:['#e3ebee',.07,.1,0],gomma:['#15181a',.42,0,'gomma'],cima:['#e8571a',.8,0,'filo',1.6],chioma:['#3a2618',.52,0,0],fascia:['#1a2226',.82,0,'cordura']};
/* tinte di squadra: il giubbotto giallo e' di chi sta in coperta, quello scuro del soccorritore che si cala e di chi vola */
const SQ={mare:{},buio:{giubba:['#1f272b',.76,0,'cordura'],giubba2:[LIVREA.arancio,.74,0,'cordura']},volo:{giubba:['#2b3a34',.78,0,'cordura'],giubba2:['#1b2422',.78,0,'cordura'],guscio:['#e6e8e2',.22,0,'vernice'],guscio2:[LIVREA.arancio,.22,0,'vernice']},base:{giubba:['#e2480c',.76,0,'cordura'],giubba2:['#cfd816',.74,0,'cordura']},medico:{giubba:['#c9d315',.76,0,'cordura'],giubba2:['#1f6f8c',.74,0,'cordura'],chioma:['#7a4a22',.52,0,0],fascia:['#1f6f8c',.82,0,'cordura']}};
const carica=()=>prP??=(async()=>{D=await MEZ.carica('equipaggio');await QUADRI.pronti();s.dec=MEZ.decM(QUADRI.tela(D.J.fe,1024,1));s.pronta=1})().catch(e=>{prP=null;throw e});
const mat=k=>MT[k]??=MEZ.mat(D,{...TI,...SQ[k]},.06);
const OSSO={fascia:['testa'],coda:['testa'],giub:['torace'],gile:['torace'],casco:['testa'],cascop:['testa'],cint:['bacino'],stiv:['pieS','pieD'],gamb:['gamS','gamD'],gino:['gamS','gamD'],cosc:['cosS','cosD']},SCR={giub:1,gile:1,casco:1,cascop:1};
/* quanto stringere i capi sul corpo di donna, e quanto spostarli [scala x,y,z, dx,dy,dz] */
const DO={giub:[.93,.965,.90,0,.004,.004],gile:[.93,.965,.90,0,.004,.004],casco:[.965,.965,.985,0,0,.002],cascop:[.965,.965,.985,0,0,.002],cint:[.90,1,.92,0,0,.012],stiv:[.90,.98,.93,0,-.006,0],gamb:[.92,.97,.90,-.004,0,.004],gino:[.93,.97,.96,0,0,.002],cosc:[.94,1,.93,0,0,0]};
function mette(P,capo,osso,m,dn,k){const dx=osso.endsWith('D')&&capo!=='giub',q=MEZ.pz(D,capo,m,P.b[P.i(osso)]);q.layers.enable(1);const d=dn&&DO[capo];if(d){q.scale.set(d[0],d[1],d[2]);q.position.set(d[3],d[4],d[5])}if(dx){q.scale.x*=-1;q.position.x*=-1}(P.addosso??=[]).push(q);(P.capi??={})[capo]=[...(P.capi[capo]||[]),q];
 if(SCR[capo]){const t=MEZ.pz(D,'dec_'+capo,s.dec,P.b[P.i(osso)],{ombra:0});t.scale.copy(q.scale);t.position.copy(q.position);t.layers.enable(1);P.addosso.push(t);P.capi[capo].push(t)}return q}
const sotto=P=>{if(P.capi?.giub||P.capi?.gile)P.mat.userData.u.equ.value.w=.016};
function veste(P,capi,{squadra='mare',donna=0}={}){if(!s.pronta)return P;const m=mat(squadra);for(const c in capi){if(!capi[c]||P.capi?.[c])continue;for(const o of OSSO[c])mette(P,c,o,m,donna)}sotto(P);if(capi.stiv&&!P.capi.gamb)for(const o of OSSO.gamb)mette(P,'gamb',o,m,donna);return P}
/* ── i ruoli ── */
const VIA=['giubbotto','strisce','cinghie','stivali'],PE=['#b98767','#a9795c','#c9a07e','#8a5a3e'],BA=['#8d877d','#4a3424','#2a2019','#5d5046'];
const crea=(r,i=0,o={})=>{const F={
 mozzo:()=>new Persona({col:{maglia:'#dd4a0d',calzoni:'#123c48',pelle:PE[i%4],barba:BA[i%4],mano:'#1d2226'},gu:1,cerata:1,via:[...VIA,'berretto','capelli',...(o.sbarbato?['barba']:[])],equ:[1,1,1,0],fil:'#dd4a0d'}),
 soccorritore:()=>new Persona({col:{maglia:'#dd4a0d',calzoni:'#dd4a0d',pelle:PE[(i+2)%4],barba:'#3a2a1e',mano:'#15181a'},gu:1,guC:'#15181a',cerata:1,via:[...(o.pinne?VIA.slice(0,3):VIA),'berretto','capelli'],equ:[1,o.pinne?0:1,1,0],fil:'#1a2125'}),
 pilota:()=>new Persona({col:{maglia:'#28423f',calzoni:'#28423f',pelle:PE[i%4],barba:i?'#5a4634':'#2a2019',mano:'#20262a'},gu:1,guC:'#20262a',cerata:0,via:[...VIA,'berretto','capelli',...(i?['barba']:[])],equ:[1,1,.7,0],fil:'#1c302d'}),
 operatrice:()=>new Persona({d:1,col:{maglia:'#dd4a0d',calzoni:'#1d3a40',pelle:'#c79a7c',mano:'#20262a'},gu:1,guC:'#20262a',via:[...VIA,'berretto','capelli'],equ:[1,1,.8,0],fil:'#dd4a0d'}),
 addetto:()=>new Persona({col:{maglia:'#1d3a40',calzoni:'#1d3a40',pelle:PE[i%4],barba:BA[i%4],berretto:'#15282d'},gu:0,via:[...VIA,...(i%2?['barba']:[])],equ:[0,1,.8,0],fil:'#dd4a0d'}),
 barelliere:()=>new Persona({d:o.donna||0,col:{maglia:'#eef1ec',calzoni:'#1f6f8c',pelle:o.donna?'#c99a7a':'#b98767',capelli:o.donna?'#7a4a22':'#2a2019'},via:['giubbotto','strisce','cinghie','berretto','barba'],equ:[0,0,.7,0],fil:'#c9d315'})}[r]();
 const V={mozzo:[{giub:1,casco:1,stiv:1,gino:1,cint:1},{squadra:'mare'}],soccorritore:[{giub:1,casco:1,stiv:o.pinne?0:1,gino:1,cint:1,cosc:1},{squadra:'buio'}],pilota:[{giub:1,cascop:1,stiv:1,cint:1},{squadra:'volo'}],operatrice:[{giub:1,cascop:1,stiv:1,cint:1,coda:1},{squadra:'volo',donna:1}],addetto:[{gile:1,stiv:1},{squadra:'base'}],barelliere:[{gile:1,stiv:0,coda:o.donna,fascia:o.donna},{squadra:'medico',donna:o.donna||0}]}[r];return veste(F,V[0],V[1])};
/* ── il soccorritore di chi gioca: si sceglie nella lobby (PG.av) e lo si ritrova al varco della motovedetta, al timone di gommone e moto, appeso al verricello ──
   av: n nome, d corpo (0 uomo, 1 donna), p pelle, h capelli, b barba, t tuta, g giubbotto, k casco, m nella lobby: 0 casco sotto braccio, 1 in testa */
const SCELTE={d:['Uomo','Donna'],p:['#dcae8f','#c28f6e','#a9795c','#87573b','#5a3826'],h:['#17120d','#3a2618','#6b4426','#a9743a','#8d877d','#c8ad82'],b:['Sì','No'],
 t:[['Corvo','#dd4a0d','#123c48','#dd4a0d'],['Burrasca','#1d3a40','#1d3a40','#dd4a0d'],['Fanale','#cf1f22','#20262b','#e8e6dc'],['Sole','#e0ab0a','#1c2b44','#e0ab0a'],['Ghiaccio','#dfe6e6','#2a6f86','#dfe6e6'],['Notte','#23292e','#23292e','#c3cf12']],
 g:[['Giallo','#c3cf12','#1d2529'],['Arancio','#e2480c','#1d2529'],['Nero','#1f272b','#dd3d0c'],['Azzurro','#2b8db0','#14252c'],['Verde','#3c7a48','#17231b'],['Bianco','#dfe3df','#dd3d0c']],
 k:[['Arancio','#dd3d0c','#eef0ea'],['Bianco','#e6e8e2','#dd3d0c'],['Giallo','#e7b20a','#14181b'],['Petrolio','#0b3c48','#eef0ea'],['Nero','#1b1f22','#c3cf12'],['Rosso','#a81418','#eef0ea']],m:['Sotto braccio','In testa']};
const AV0={n:'',d:0,p:1,h:1,b:0,t:0,g:0,k:0,m:0},av=()=>{const a=PG.av??={...AV0};for(const k in AV0)if(a[k]===undefined||k!=='n'&&!SCELTE[k][a[k]])a[k]=AV0[k];return a};
const tinteG=a=>{const g=SCELTE.g[a.g],k=SCELTE.k[a.k];return{...TI,giubba:[g[1],.74,0,'cordura'],giubba2:[g[2],.76,0,'cordura'],guscio:[k[1],.22,0,'vernice'],guscio2:[k[2],.24,0,'vernice'],chioma:[SCELTE.h[a.h],.52,0,0],fascia:[SCELTE.t[a.t][1],.82,0,'cordura']}},matTuo=()=>MT.tuo??=MEZ.mat(D,tinteG(av()),.06);
const colori=a=>{const t=SCELTE.t[a.t];return{maglia:t[1],calzoni:t[2],pelle:SCELTE.p[a.p],capelli:SCELTE.h[a.h],barba:SCELTE.h[a.h],mano:'#1a1f23',occhio:'#ffffff'}};
const miei=[];   // chi porta la faccia di chi gioca: [Naufrago, ruolo, dopo]
function tuo(r,vicino=0){const a=av(),nudo=r==='lobby'&&!a.m,pin=r==='soccorritore',P=new Persona({d:a.d,vicino,col:colori(a),gu:1,guC:'#15181a',cerata:1,via:[...(pin?VIA.slice(0,3):VIA),'berretto',...(nudo?[]:['capelli']),...(a.b||a.d?['barba']:[])],equ:[nudo?0:1,pin?0:1,1,0],fil:SCELTE.t[a.t][3]});
 const m=matTuo(),capi={giub:1,cint:1,gino:1,...(pin?{cosc:1}:{stiv:1}),...(nudo?{}:{casco:1}),...(a.d?{coda:1,fascia:nudo}:{})};for(const c in capi)if(capi[c])for(const o of OSSO[c])mette(P,c,o,m,a.d);if(capi.stiv)for(const o of OSSO.gamb)mette(P,'gamb',o,m,a.d);sotto(P);return P}
/* il casco da solo, da tenere sotto braccio */
function cascoIn(P,osso){const q=new T.Group();P.b[P.i(osso)].add(q);const c=MEZ.pz(D,'casco',matTuo(),q),t=MEZ.pz(D,'dec_casco',s.dec,q,{ombra:0});for(const x of[c,t]){x.layers.enable(1);(P.addosso??=[]).push(x)}return q}
const mio=(n,r,dopo)=>{miei.push([n,r,dopo]);return n};
const rifai=n=>{const q=miei.find(q=>q[0]===n);if(q){n.cambia(tuo(q[1],q[1]==='lobby'?1:0));q[2]?.(n.P)}};
/* dopo una scelta: i colori cambiano al volo, il corpo si rifa' solo se serve */
let firma='';const chi_=a=>[a.d,a.b].join();function aggiorna(){const a=av();if(!s.pronta)return;MT.tuo?.tinge(tinteG(a));const c=colori(a),rifa=firma&&firma!==chi_(a);firma=chi_(a);for(const q of miei){const[n,r,dopo]=q;if(rifa)rifai(n);const u=n.P.mat.userData.u;TIN.forEach((k,i)=>{if(c[k])u.pal.value[i].set(c[k])});u.fil.value.set(SCELTE.t[a.t][3])}}
return Object.assign(s,{carica,veste,crea,mat,TI,SQ,SCELTE,AV0,av,tuo,mio,cascoIn,aggiorna,rifai,firma:()=>{firma=chi_(av())}})})();
G.dev={...G.dev,FIG};
