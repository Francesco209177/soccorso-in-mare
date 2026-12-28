/* ───────── FIG: il guardaroba del Soccorso del Corvo (equipaggio.json, da pipeline/equipaggio3d.py) ─────────
   FIG.veste(P,{giub:1,casco:1,stiv:1...},{tinte}) attacca i capi alle ossa di una Persona; FIG.crea(ruolo,i) fa una persona gia' vestita: mozzo, soccorritore, pilota, operatrice, addetto, barelliere.
   Capi: giub giubbotto galleggiante con radio, gile alta visibilita', casco da mare, cascop da volo, stiv stivali, gino ginocchiere, cint cintura, cosc cosciali. Il sottocasco, le bande su maniche e gambe e i pantaloni piu' larghi li fa il materiale della persona (genteM, voce equ).
   Il corpo e' lo stesso per tutti: quello di donna e' un po' piu' piccolo e i capi si stringono con lui ───────── */
const FIG=(()=>{let D=null,prP=null;const MT={},s={pronta:0};
const TI={giubba:['#c3cf12',.74,0,'cordura'],giubba2:['#1d2529',.78,0,'cordura'],cordnera:['#14181b',.84,0,'cordura'],fettnera:['#14171a',.74,0,'fettuccia'],strisce:['#e4e9e6',.26,.30,0],guscio:[LIVREA.arancio,.22,0,'vernice'],guscio2:['#eef0ea',.24,0,'vernice'],bordo:['#101315',.62,0,'gomma'],visiera:['#26343b',.06,.85,0],imbott:['#1a1e21',.92,0,0],suola:['#0e1012',.72,0,'gomma'],suola2:['#e2ae0c',.5,0,'gomma'],tasto:['#d6dcd9',.5,0,0],lente:['#e3ebee',.07,.1,0],gomma:['#15181a',.42,0,'gomma'],cima:['#e8571a',.8,0,'filo',1.6]};
/* tinte di squadra: il giubbotto giallo e' di chi sta in coperta, quello scuro del soccorritore che si cala e di chi vola */
const SQ={mare:{},buio:{giubba:['#1f272b',.76,0,'cordura'],giubba2:[LIVREA.arancio,.74,0,'cordura']},volo:{giubba:['#2b3a34',.78,0,'cordura'],giubba2:['#1b2422',.78,0,'cordura'],guscio:['#e6e8e2',.22,0,'vernice'],guscio2:[LIVREA.arancio,.22,0,'vernice']},base:{giubba:['#e2480c',.76,0,'cordura'],giubba2:['#cfd816',.74,0,'cordura']},medico:{giubba:['#c9d315',.76,0,'cordura'],giubba2:['#1f6f8c',.74,0,'cordura']}};
const carica=()=>prP??=(async()=>{D=await MEZ.carica('equipaggio');await QUADRI.pronti();s.dec=MEZ.decM(QUADRI.tela(D.J.fe,1024,1));s.pronta=1})().catch(e=>{prP=null;throw e});
const mat=k=>MT[k]??=MEZ.mat(D,{...TI,...SQ[k]},.06);
const OSSO={giub:['torace'],gile:['torace'],casco:['testa'],cascop:['testa'],cint:['bacino'],stiv:['pieS','pieD'],gamb:['gamS','gamD'],gino:['gamS','gamD'],cosc:['cosS','cosD']},SCR={giub:1,gile:1,casco:1,cascop:1};
/* quanto stringere i capi sul corpo di donna, e quanto spostarli [scala x,y,z, dx,dy,dz] */
const DO={giub:[.93,.965,.90,0,.004,.004],gile:[.93,.965,.90,0,.004,.004],casco:[.965,.965,.985,0,0,.002],cascop:[.965,.965,.985,0,0,.002],cint:[.90,1,.92,0,0,.012],stiv:[.90,.98,.93,0,-.006,0],gamb:[.92,.97,.90,-.004,0,.004],gino:[.93,.97,.96,0,0,.002],cosc:[.94,1,.93,0,0,0]};
function mette(P,capo,osso,m,dn,k){const dx=osso.endsWith('D')&&capo!=='giub',q=MEZ.pz(D,capo,m,P.b[P.i(osso)]);q.layers.enable(1);const d=dn&&DO[capo];if(d){q.scale.set(d[0],d[1],d[2]);q.position.set(d[3],d[4],d[5])}if(dx){q.scale.x*=-1;q.position.x*=-1}(P.addosso??=[]).push(q);(P.capi??={})[capo]=[...(P.capi[capo]||[]),q];
 if(SCR[capo]){const t=MEZ.pz(D,'dec_'+capo,s.dec,P.b[P.i(osso)],{ombra:0});t.scale.copy(q.scale);t.position.copy(q.position);t.layers.enable(1);P.addosso.push(t);P.capi[capo].push(t)}return q}
function veste(P,capi,{squadra='mare',donna=0}={}){if(!s.pronta)return P;const m=mat(squadra);for(const c in capi){if(!capi[c]||P.capi?.[c])continue;for(const o of OSSO[c])mette(P,c,o,m,donna)}if(capi.stiv&&!P.capi.gamb)for(const o of OSSO.gamb)mette(P,'gamb',o,m,donna);return P}
/* ── i ruoli ── */
const VIA=['giubbotto','strisce','cinghie','stivali'],PE=['#b98767','#a9795c','#c9a07e','#8a5a3e'],BA=['#8d877d','#4a3424','#2a2019','#5d5046'];
const crea=(r,i=0,o={})=>{const F={
 mozzo:()=>new Persona({col:{maglia:'#dd4a0d',calzoni:'#123c48',pelle:PE[i%4],barba:BA[i%4],mano:'#1d2226'},gu:1,cerata:1,via:[...VIA,'berretto','capelli',...(o.sbarbato?['barba']:[])],equ:[1,1,1,0],fil:'#dd4a0d'}),
 soccorritore:()=>new Persona({col:{maglia:'#dd4a0d',calzoni:'#dd4a0d',pelle:PE[(i+2)%4],barba:'#3a2a1e',mano:'#15181a'},gu:1,guC:'#15181a',cerata:1,via:[...(o.pinne?VIA.slice(0,3):VIA),'berretto','capelli'],equ:[1,o.pinne?0:1,1,0],fil:'#1a2125'}),
 pilota:()=>new Persona({col:{maglia:'#28423f',calzoni:'#28423f',pelle:PE[i%4],barba:i?'#5a4634':'#2a2019',mano:'#20262a'},gu:1,guC:'#20262a',cerata:0,via:[...VIA,'berretto','capelli',...(i?['barba']:[])],equ:[1,1,.7,0],fil:'#1c302d'}),
 operatrice:()=>new Persona({d:1,col:{maglia:'#dd4a0d',calzoni:'#1d3a40',pelle:'#c79a7c',mano:'#20262a'},gu:1,guC:'#20262a',via:[...VIA,'berretto','capelli'],equ:[1,1,.8,0],fil:'#dd4a0d'}),
 addetto:()=>new Persona({col:{maglia:'#1d3a40',calzoni:'#1d3a40',pelle:PE[i%4],barba:BA[i%4],berretto:'#15282d'},gu:0,via:[...VIA,...(i%2?['barba']:[])],equ:[0,1,.8,0],fil:'#dd4a0d'}),
 barelliere:()=>new Persona({d:o.donna||0,col:{maglia:'#eef1ec',calzoni:'#1f6f8c',pelle:o.donna?'#c99a7a':'#b98767',capelli:o.donna?'#7a4a22':'#2a2019'},via:['giubbotto','strisce','cinghie','berretto','barba'],equ:[0,0,.7,0],fil:'#c9d315'})}[r]();
 const V={mozzo:[{giub:1,casco:1,stiv:1,gino:1,cint:1},{squadra:'mare'}],soccorritore:[{giub:1,casco:1,stiv:o.pinne?0:1,gino:1,cint:1,cosc:1},{squadra:'buio'}],pilota:[{giub:1,cascop:1,stiv:1,cint:1},{squadra:'volo'}],operatrice:[{giub:1,cascop:1,stiv:1,cint:1},{squadra:'volo',donna:1}],addetto:[{gile:1,stiv:1},{squadra:'base'}],barelliere:[{gile:1,stiv:0},{squadra:'medico',donna:o.donna||0}]}[r];return veste(F,V[0],V[1])};
return Object.assign(s,{carica,veste,crea,mat,TI,SQ})})();
G.dev={...G.dev,FIG};
