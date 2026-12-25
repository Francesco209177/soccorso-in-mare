/* ───────── Abissi: il gioco sott'acqua. Il mondo e' in fondale.js, il sub in sub.js, le bestie in bestie.js e mostri.js, i numeri in fauna.js ───────── */
const ABI=(()=>{
/* attrezzatura per livello. MUTA profondita' che regge; ARMI: nome, danno, gittata, secondi di ricarica, velocita' dell'asta */
const O2=[165,210,270,350],MUTA=[34,56,90,150],PINNE=[1.75,2.05,2.4,2.8],SACCA=22,
 ARMI=[['Fiocina a elastico',26,5.5,1.5,17],['Arbalete 75',36,9,2.5,24],['Arbalete 110',56,13,2.6,28],['Fucile pneumatico',84,16,2.1,34],['Arpione del capitano',130,20,1.5,40]];
const Z0=V3(0,0,1),SU3=V3(0,1,0),a1=V3(),a2=V3(),a3=V3(),a4=V3(),a5=V3(),mA=new T.Matrix4(),qA2=new T.Quaternion();
let D=null,pronto=null;const K={},J={id:null,x:0,y:0,x0:0,y0:0},L_={id:null,x:0,y:0};
const cose=()=>pronto??=Promise.all([FON.carica(),caricaSub()]).catch(e=>{pronto=null;throw e});
const cap=s=>s[0].toUpperCase()+s.slice(1),nomeP=p=>cap(p.f.n);
/* fortuna: quanto sono probabili i rari */
const fortuna=()=>mol('vista')*(D?.sito?.fort||1);

/* ── Punti buoni: tre per uscita, uno sempre noto. Gli altri si scoprono passando vicino ── */
const TIPO={secca:['Secca','una secca'],relitto:['Relitto','un relitto'],baratro:['Baratro','un baratro']};
/* dalla barchetta: due secche e un relitto, meno fortunati di quelli che si raggiungono col peschereccio */
G.su('prepara',u=>{const pi=u.pic,n=(u.k===0?3:4)+(haR('mappa')?1:0),T_=pi?['secca','secca','relitto','relitto']:u.k===0?['secca','relitto','secca','relitto']:u.k===1?['relitto','secca','baratro','relitto']:['baratro','relitto','baratro','secca'];T_[4]='relitto';u.siti=[];for(let i=0,g=0;i<n&&g<300;g++){const a=u.r()*6.2832,d=(i?90:40)+u.r()*170,x=u.cx+Math.cos(a)*d,z=u.cz+Math.sin(a)*d;const[,Z]=toH(x,z);if(Z<230||u.siti.some(q=>Math.hypot(q.x-x,q.z-z)<95))continue;const tipo=T_[i];u.siti.push({x,z,tipo,seme:u.r()*1e6|0,visto:i===0?1:0,fatto:0,rel:tipo==='relitto'?u.k:-1,fort:(1+.5*u.r())*(pi?.65:1)});i++}u.prede=[];u.tes=[];u.pr=0;u.ko=0});
/* la nave fantasma, a seguirla, porta su un relitto */
G.su('fantasma',(x,z)=>{if(U?.siti&&x!==undefined)U.siti.push({x,z,tipo:'relitto',seme:Math.random()*1e6|0,visto:1,fatto:0,rel:1,fort:2})});
const sitoQui=(R_=42)=>{let b=null,m=R_;for(const s of U.siti||[]){const d=Math.hypot(s.x-B.p.x,s.z-B.p.z);if(d<m){m=d;b=s}}return b};
G.ogni.push(dt=>{const u=U;if(!u?.siti||modo!=='uscita'||u.fine||D)return;const R_=(55+.32*PORTATA[liv('rad')])*mol('vista');let b=null,m=260;for(const s of u.siti){const d=Math.hypot(s.x-B.p.x,s.z-B.p.z);if(!s.visto&&d<R_){s.visto=1;say(`L'ecoscandaglio segna ${TIPO[s.tipo][1]} a ${met(d)}`,'bene',3.5);SU.nota2?.()}if(s.visto&&!s.fatto&&d<m){m=d;b=s}}
 segnaX('mkI','#7fe9e4',b?.x||0,5,b?.z||0,b&&u.net.s===0&&!G.att&&u.sos.s!==1&&m>14?`${TIPO[b.tipo][0]} ${met(m)}`:'')});
G.radar.push((punto,g)=>{for(const s of U.siti||[])if(s.visto)punto(s.x,s.z,s.fatto?'#6d8f92':'#7fe9e4',(a,b)=>{g.beginPath();g.moveTo(a,b-8);g.lineTo(a+7,b);g.lineTo(a,b+8);g.lineTo(a-7,b);g.fill()})});
/* sull'ecoscandaglio il relitto si disegna davvero: gobba spezzata sul fondo */
G.eco.push((g,x,f,H,n)=>{const s=sitoQui(60);if(!s)return;const d=Math.hypot(s.x-B.p.x,s.z-B.p.z),k=1-d/60;if(s.tipo==='relitto'){const h=k*(20+9*Math.sin(n*.9)+(n%7<2?12:0));g.fillStyle='#ff8a3a';g.fillRect(x,f-h,3,h)}else if(s.tipo==='secca'){const h=k*(26+7*Math.sin(n*.23)+4*Math.sin(n*.7));g.fillStyle='#c9482a';g.fillRect(x,f-h,3,h)}else{g.fillStyle='#071a26';g.fillRect(x,f-2,3,H*k*.3)}});
G.mete.push(u=>{if(G.att||u.net.s||u.fine||u.sos.s===1||pienoB(u))return'';const s=sitoQui();return s&&!s.fatto&&!u.ko?(Math.abs(B.spd)>1.7?`${TIPO[s.tipo][0]} sotto di te: ferma la barca`:`${TIPO[s.tipo][0]} sotto la barca: manda giù il sub`):''});
azione('sub',{testo:'Sub',sotto:()=>{const s=sitoQui();return s?TIPO[s.tipo][0].toLowerCase():'fondale'},tasto:'KeyQ',lettera:'Q',quando:()=>!pienoB(U)&&U.dP>235&&!U.net.s&&!U.onda.on&&U.sos.s!==1&&Math.abs(B.spd)<1.9&&!U.ko&&!MALUS.impegno()&&(sitoQui()||U.dP>280),fai:()=>giu()});

/* ── Giu' ── */
async function giu(){if(D||occupato||G.att)return;if(cur>.74)return say('Mare troppo grosso: così il sub non torna a bordo','male',3);if(typeof FON==='undefined'||typeof creaSub==='undefined')return;
 occupato=1;G.att='sub';lucchetto(1);const u=U,s=sitoQui()||{tipo:'secca',seme:Math.random()*1e6|0,rel:-1,fort:.7,x:B.p.x,z:B.p.z},gas=S.thr,l=k=>liv(k)|0,o={muta:l('muta'),bomb:l('bomb'),pinne:l('pinne'),arma:l('arma'),torcia:l('torcia')};thrS(0);document.activeElement?.blur?.();for(const k in keys)keys[k]=0;let sa=null;
 // il fondale si prepara mentre il sub sta seduto sul capo di banda
 const av=setTimeout(()=>say('Il sub si prepara…','',6),700);try{await caricaSub();sa=creaSub({...o,aria:1});await compila(sa.g);clearTimeout(av);if(U!==u)throw 0;const m=siede(sa,o);
  const fatto=new Promise((ok,no)=>{m.ok=ok;m.no=no});(async()=>{await cose();await FON.crea({zona:u.k,tipo:s.tipo,seme:s.seme,relitto:s.rel});if(MA!==m)return;nuova(u,s,gas,sa,o);await popola();m.scalda=4})().catch(e=>m.no(e));await fatto}
 catch(e){clearTimeout(av);if(e)console.error(e);viaMA();if(D){D.sa=null;fuori()}else FON.libera?.();sa?.via();sopraB(0);D=null;G.sott=null;G.att='';occupato=0;pronto=null;camInit=0;return U===u&&say('Il sub non può scendere adesso','male',3)}
 occupato=0;say(s.tipo==='relitto'?cap(FON.nomeRelitto||'un relitto'):TIPO[s.tipo][0]+', '+Math.round(-FON.fondo)+' metri','',3.2);if(!PG.sub?.n)D.aiuto=0;(PG.sub??={n:0,kg:0,max:0}).n++;salva()}
function nuova(u,s,gas,sa,o){D={u,sito:s,rr:u.sf?dado(s.seme):Math.random,k:u.k,gas,lv:o,s:creaSub(o),p:V3(-8.4,-2.4,-4),v:V3(-1.1,-2.6,.2),dir:V3(-.75,-.65,0).normalize(),su:V3(0,1,0),yaw:-Math.PI/2,pit:-.55,stato:'nuota',sk:0,mira:0,vm:0,slow:1,conc:1,o2M:O2[o.bomb],o2:O2[o.bomb],vitaM:100,vita:100,f:[],bra:[],preso:[],tes:[],sac:0,pal:2+(o.torcia>1?1:0)+(mol('sub')>1?1:0),palV:[],t:0,sang:0,sc:0,sch:0,ric:0,colpi:o.arma===4?2:1,asta:null,cine:null,usa:0,ret:{x:0,y:0},ary:V3(),tir:V3(),num:[],prof:0,maxP:0,asf:0,ten:0,cacT:rnd(65,34),att:0,strum:'fiocina',len:null,pop:[],visti:{},aiuto:-1,urto:V3(),boc:0,lamT:4,vs:V3(),mA:{x:1,v:0},mL:{x:0,v:0},mY:{x:0,v:0},rO:V3(),rQ:new T.Quaternion()};
 D.s.g&&FON.scena.add(D.s.g);D.cima=typeof creaCima==='function'?creaCima():null;if(D.cima)FON.scena.add(D.cima.g);D.astaO=creaAsta(o.arma);D.astaO.visible=false;FON.scena.add(D.astaO);D.sa=sa;strum();tx('sNo',ARMI[o.arma][0])}

/* ── Popolazione ── */
const fatte={};
async function bestia(id,p,{rr,tana=null,lod=0,rot=null,casa=null}={}){const pr=creaPreda(id,rr||D.rr),M_=BESTIE[pr.f.m];if(!M_)return null;await(fatte[pr.f.m]??=M_.carica?.());if(!D)return null;const b=M_.crea({s:pr.L/(M_.L||1),tin:pr.f.tin||'',lod,sotto:true});if(tana&&b.alt){tana={...tana,p:tana.p.clone()};tana.p.y+=b.alt*.8;p=tana.p}const f={pr,b,id,F:pr.f,L:pr.L,p:p.clone(),dir:V3(rnd(1,-1),0,rnd(1,-1)).normalize(),vel:pr.f.v*.25,st:tana?'tana':'giro',t:rnd(4),tana,rot,casa:(casa||p).clone(),ir:0,gi:0,ferT:0,tocT:rnd(.2),sch:null,ang:rnd(6.28),bocca:0,mor:0,vis:0,sg:Math.random()<.5?-1:1,fuori:0,om:clamp(3.4-pr.L*.34,1,3)};if(tana){f.p.copy(tana.p);f.dir.copy(tana.dir)}b.g.position.copy(f.p);FON.scena.add(b.g);D.f.push(f);return f}
const ca=(a=1,b=0)=>b+(a-b)*D.rr();
/* il fondo sotto un punto: nelle grotte e sotto gli strapiombi e' il pavimento, non il tetto del colle */
const fondoA=(x,y,z)=>{const q=FON.quota(x,z);if(y>=q+.5)return q;if(FON.sdf(x,y,z)<=0)return q-y<.6?q:y-.5;const f=FON.suolo(x,y,z)-.12;return q-f<.9?q:f};
const punto3=(r0,r1,h0,h1)=>{const a=ca(6.28),r=ca(r1,r0),x=Math.cos(a)*r,z=Math.sin(a)*r,q=FON.quota(x,z);return V3(x,Math.min(-2.5,q+ca(h1,h0)),z)};
async function popola(){const z=D.k,m=mobile||lv>4,R_=Math.min(FON.raggio*.7,46),pf=-FON.fondo;
 // branchi di contorno, che si aprono al passaggio
 if(typeof besBranco==='function')for(const[a,n0,o={}]of z===2?RUOLI.bra2:RUOLI.bra)try{if(!BESTIE[a]||m&&o.forma)continue;const b=besBranco({m:a,n:m?Math.min(50,n0>>1):n0,sotto:true,...o});b.o_=o;b.at=rnd(16,7);b.c=punto3(9,24,o.alto?6:3,o.alto?10:8);if(o.gira&&FON.rotte.length){b.ro={r:FON.rotte[1+(D.rr()*Math.min(2,FON.rotte.length-1)|0)]||FON.rotte[0],i:D.rr()*12|0};b.c.copy(b.ro.r[b.ro.i%b.ro.r.length])}FON.spingi(b.c,b.raggio*.7);b.metti?.(b.c.x,b.c.y,b.c.z);b.g.position.set(0,0,0);b.centro?.copy?.(b.c);FON.scena.add(b.g);D.bra.push(b)}catch(e){console.warn('branco',e)}
 const l1=m?1:0;for(let i=0,n=m?3:5;i<n;i++){const id=pescaRara(z,'s',Math.max(8,pf*ca(1,.55)),D.rr,.35);if(id)await bestia(id,punto3(6,R_*.7,.8,4),{lod:l1,rot:rotta()})}
 // almeno un pezzo raro, piu' lontano
 for(let i=0,n=m?1:2;i<n;i++){let id=null;for(let g=0;g<30;g++){id=pescaRara(z,'s',Math.max(14,pf*.95),D.rr,fortuna()*(i?1:1.6));if(id&&FAU[id].r>=(i?1:2)&&FAU[id].ind!=='caccia'&&FAU[id].ind!=='agguato')break}if(id&&FAU[id].ind!=='caccia')await bestia(id,punto3(R_*.5,R_,1,5),{rot:rotta()})}
 // tane
 const T_=[...FON.tane].sort(()=>D.rr()-.5);let nt=0;for(const t of T_){if(nt>=(m?1:3))break;const id=t.tipo==='polpo'?(z>0&&D.rr()<.3?RUOLI.polpone:RUOLI.polpo):t.tipo==='cernia'?(D.lv.arma>0&&D.rr()<.2*fortuna()?RUOLI.cerniona:RUOLI.cernia):z>0&&D.rr()<.5?RUOLI.grongo:RUOLI.murena;if(FAU[id].z.includes(z)){await bestia(id,t.p,{tana:t});nt++}}
 // il guardiano della cassa piu' ricca
 if(FON.casse.length>1&&D.sito.tipo!=='secca'){const c=FON.casse[FON.casse.length-1],id=z===0?(PG.arma>0&&(PG.sub.n|0)>2?RUOLI.cerniona:RUOLI.cernia):z===1?(D.rr()<.5?RUOLI.cerniona:RUOLI.polpone):(D.rr()<.4&&FAU[RUOLI.grongo].z.includes(2)?RUOLI.grongo:RUOLI.cerniona);const f=await bestia(id,c.p.clone().add(V3(0,1.2,0)),{casa:c.p});if(f)f.guard=1}
 if(RUOLI.osp)await ospiti()}
/* ospiti dei mari nuovi (RUOLI.osp): passano, guardano e se ne vanno. Il fucile non li prende e non fanno male a nessuno. mo: passa attraversa da lontano, gioca gira attorno al sub, rotta segue la sua strada */
async function ospiti(){D.osp=[];for(const o of RUOLI.osp){if(!o.z.includes(D.k)||mobile&&o.mo==='passa'||D.rr()>o.p)continue;const M_=BESTIE[o.m];if(!M_)continue;try{await(fatte[o.m]??=M_.carica?.())}catch(e){continue}if(!D)return;const pa=rotta();for(let i=0;i<(mobile?1:o.n||1);i++){const s=(o.s||1)*(i?rnd(.95,.7):1),b=M_.crea({s,tin:o.tin||'',lod:mobile?1:0,sotto:true}),p=punto3(14,26,3,9);FON.scena.add(b.g);const q={o,b,L:(M_.L||1)*s,p,dir:V3(1,0,0),v:o.v,vs:o.v,t:rnd(9),gi:0,ang:rnd(6.28),sg:Math.random()<.5?-1:1,i,a:V3(),via:o.mo!=='passa'?0:i?(D.osp[D.osp.length-1].via+.01):14+rnd(16),fase:0,rot:pa&&{r:pa.r,i:i+(D.rr()*9|0)},ro:0,off:i?V3((i%2?1:-1)*(1+i)*o.L_*.42,rnd(1.2,-1.2),-i*o.L_*.55):null};b.g.position.copy(p);if(q.via)b.g.visible=false;D.osp.push(q)}}}
/* la prima volta che il relitto esce dal blu: il suo nome, e come e' finito li' */
const STOR=[["Carica d'anfore, qui da duemila anni",'Affondato nel 1641 con la paga dell\'armata','Spezzato in due da una mina nel 1917'],['Colato a picco con le botti ancora chiuse',"Preso dai ghiacci nell'inverno del 1652",'Perso nella nebbia nel 1923, mai più cercato'],['Nessuno sa da quale porto venisse','Caduto sulla barriera in una notte di uragano',"L'ultimo viaggio fu nel 1931"]][MO];
function nomeRel(){const r=FON.rel;if(D.nomeR||!FON.nomeRelitto||!(r?.i>=0)||D.em||D.stato==='sviene')return;const x=D.p.x-r.x,z=D.p.z-r.z,l=clamp(x*Math.sin(r.a)+z*Math.cos(r.a),-r.L*.8,r.L*.8);if(Math.hypot(x-Math.sin(r.a)*l,z-Math.cos(r.a)*l)>FON.vista*.5||D.p.y-r.y>26)return;D.nomeR=1;
 const e=document.createElement('div');e.id='sTit';const b=document.createElement('b'),i=document.createElement('i');b.textContent=FON.nomeRelitto;i.textContent=STOR[r.i]||'';e.append(b,i);$('sotto').append(e);setTimeout(()=>e.classList.add('su'),40);setTimeout(()=>e.classList.remove('su'),5600);setTimeout(()=>e.remove(),7600);SU.relitto?.()}
/* un branco: il pesce azzurro gira il fondale, gli altri stanno al loro posto. Si aprono davanti al sub, all'asta e a chi li caccia; ogni tanto i predatori del posto ci passano in mezzo */
const pauL=[];
function brancoPasso(b,w){const lon=b.centro.distanceTo(D.p),R=b.raggio;
 if(b.ro){const r=b.ro;a1.copy(r.r[r.i%r.r.length]).sub(b.c);a1.y+=1.2;const l=a1.length();if(l<2.5)r.i++;else b.c.addScaledVector(a1,Math.min(1,(b.o_.v||.8)*(1+b.paura)*w/l));FON.spingi(b.c,R*.55);b.c.y=Math.min(b.c.y,-R*.7-1);b.centro.copy(b.c)}
 const via=lon>FON.vista*1.35+R;if(b.mesh)b.mesh.visible=!via;if(via){b.lon=1;return}if(b.lon){b.lon=0;b.metti(b.c.x,b.c.y,b.c.z)}
 pauL.length=0;if(lon<R+9)pauL.push(D.p);const as=D.asta;if(as?.p&&!as.f&&as.p.distanceToSquared(b.centro)<(R+3)**2)pauL.push(as.p);
 for(const f of D.f){if(pauL.length>2)break;if(f.pr.hp>0&&f.L>.6&&f.st!=='tana'&&(f.vs||0)>1.3&&f.p.distanceToSquared(b.centro)<(R+3.5)**2)pauL.push(f.p)}
 if(b.ro&&(b.at-=w)<0){b.at=rnd(26,13);if(lon<30){let n=0;for(const f of D.f)if(n<3&&f.st==='giro'&&f.pr.hp>0&&f.L>.55&&!f.F.suo&&f.F.ind!=='quieto'&&f.F.ind!=='territoriale'&&f.p.distanceTo(b.centro)<26){f.rad={b,t:6+n,d:V3().copy(b.centro).sub(f.p).normalize()};n++}}}
 b.passo(w,pauL.length?pauL:null)}
/* chi passa entra dal buio, sfila a distanza di sguardo e sparisce dall'altra parte; il branco tiene la formazione */
function ospParte(q){const c=q.i&&D.osp.find(e=>e.o===q.o&&!e.i);if(c){q.p.copy(q.off).applyQuaternion(c.b.g.quaternion).add(c.p);q.a.copy(c.a).add(a5.copy(q.p).sub(c.p));q.dir.copy(c.dir);orienta(q.b.g,q.dir)}else{const a=rnd(6.28),R0=Math.min(FON.vista*1.3,48),k=(rnd(9,5)+q.L*.3)*q.sg,x=Math.cos(a),z=Math.sin(a),y=(X,Z,h)=>Math.min(-2.2-q.L*.12,Math.max(FON.quota(X,Z)+2+q.L*.35,D.p.y+h));q.p.set(D.p.x+x*R0-z*k,0,D.p.z+z*R0+x*k);q.p.y=y(q.p.x,q.p.z,rnd(5,0));q.a.set(D.p.x-x*R0-z*k,0,D.p.z-z*R0+x*k);q.a.y=y(q.a.x,q.a.z,rnd(4,-2));q.dir.copy(q.a).sub(q.p).normalize();orienta(q.b.g,q.dir)}q.t=0;q.b.g.visible=true}
function ospPasso(q,w){const o=q.o,L=q.L;q.t+=w;if(q.via>0){if((q.via-=w)<=0)ospParte(q);return}const d=q.p.distanceTo(D.p);let v=o.v,om=o.om||.8,ro=0;
 if(!D.visti['o_'+o.m]&&d<9+L*1.2&&d<FON.vista*.8){D.visti['o_'+o.m]=1;say(o.di,'bene',4)}
 if(o.mo==='passa'){des.copy(q.a).sub(q.p);if(des.length()<4+L*.4||q.t>80){q.b.g.visible=false;q.via=q.i?1e9:rnd(80,45);if(!q.i)for(const e of D.osp)if(e.o===o&&e.i){e.via=q.via+.01;e.b.g.visible=false}return}des.normalize()}
 else if(o.mo==='gioca'){ /* gira attorno, fa la capriola, poi sale a respirare e torna */
  if(q.fase===0){q.ang+=w*(.55+.25*Math.sin(q.t*.4))*q.sg*(6/o.r);const r=o.r*(1+.35*Math.sin(q.t*.5+q.i));des.set(D.p.x+Math.cos(q.ang+q.i*.8)*r,D.p.y+.6+1.8*Math.sin(q.t*.6+q.i),D.p.z+Math.sin(q.ang+q.i*.8)*r).sub(q.p);v*=clamp(des.length()/5,.45,1.5);ro=q.t%11<1.9?sstep(0,1.9,q.t%11)*6.283:0;if(q.t>26+q.i){q.fase=1;q.t=0;const a=rnd(6.28);q.a.set(D.p.x+Math.cos(a)*22,-1.1,D.p.z+Math.sin(a)*22)}}
  else{des.copy(q.a).sub(q.p);if(des.length()<3)q.a.y=-1.1;if(q.t>20){q.fase=0;q.t=0;q.sg*=-1}}des.normalize()}
 else{const r=q.rot;if(r){a1.copy(r.r[r.i%r.r.length]).sub(q.p);if(a1.length()<4+L)r.i++;des.copy(a1).normalize()}else des.copy(q.dir);if(d<17&&d>3+L*.4&&q.t%60<34)des.lerp(a1.copy(D.p).add(a2.set(0,1.6+L*.25,0)).sub(q.p).normalize(),.6)}
 if(d<1.1+L*.45){des.copy(q.p).sub(D.p);des.y*=.4;des.normalize();v*=1.3}
 const f=fondoA(q.p.x+q.dir.x*(L*.6+v),q.p.y,q.p.z+q.dir.z*(L*.6+v))+.6+L*.2;if(q.p.y<f)des.y+=(f-q.p.y)*.8;if(q.p.y>-.8-L*.1)des.y-=.9;des.normalize();
 q.vs+=(v-q.vs)*(1-Math.exp(-w*1.6));verso2(q,w,om);q.p.addScaledVector(q.dir,q.vs*w);if(o.mo!=='passa')FON.spingi(q.p,Math.min(1.2,L*.2));q.b.g.position.copy(q.p);orienta(q.b.g,q.dir,-q.gi*.45+ro);
 st3.v=q.vs;st3.gira=q.gi;st3.su=q.dir.y;st3.preda=D.p;q.b.passo(w,st3)}
const st3={v:0,gira:0,su:0,bocca:0,ira:0,ferito:0,morto:0,aria:0,fuori:0,presa:0,preda:null,scatto:undefined,inchiostro:0,rp:.24,coricato:0};
const rotta=()=>FON.rotte.length?{r:FON.rotte[D.rr()*FON.rotte.length|0],i:0}:null;
/* chi arriva dopo: lo squalo sente il sangue */
async function cacciatore(){const z=D.k,p=RUOLI.caccia.filter(i=>FAU[i].z.includes(z)&&BESTIE[FAU[i].m]);if(!p.length)return;const w=p.map(i=>PESR[FAU[i].r]*Math.pow(1+D.sang*.4,FAU[i].r));let t=w.reduce((a,b)=>a+b,0)*Math.random(),id=p[0];for(let i=0;i<p.length;i++)if((t-=w[i])<=0){id=p[i];break}
 const a=rnd(6.28),r=Math.min(FON.vista*1.25,42),q=V3(D.p.x+Math.cos(a)*r,0,D.p.z+Math.sin(a)*r);q.y=clamp(D.p.y+rnd(4,-2),FON.quota(q.x,q.z)+2,-3);const f=await bestia(id,q,{});if(!f)return;f.st='ronda';f.t=0;f.r=r*.8;say(id==='calamaro'?'Qualcosa di enorme si muove nel buio':'Un\'ombra gira intorno a te','male',3);SU.ringhio?.(f.F.m);SU.tensione?.(.6)}

/* ── Comandi ── */
const puo=()=>D&&!occupato&&!G.pause;
G.tasti.push(e=>{if(MA||D?.ris){if(/^(KeyE|Space|Enter|Escape)$/.test(e.code)){e.preventDefault();if(!e.repeat)salta_()}return true}if(!D)return false;if(e.code==='Escape'||e.code==='KeyV'||e.code==='KeyP'&&G.pause)return false;if(G.pause)return false;const c=e.code;if(/^F\d+$/.test(c))return false;e.preventDefault();if(e.repeat)return true;K[c]=1;if(D.em)return true;if(D.presa&&(c==='Space'||c==='KeyE'))lotta();else if(c==='KeyQ')cambia();else if(c==='KeyT'){D.luce=!(D.luce??(D.k>0||D.buio>.5))}else if(c==='KeyJ'||c==='Enter')spara();else if(c==='KeyR')ricarica();return true});
addEventListener('keyup',e=>{K[e.code]=0});addEventListener('blur',()=>{for(const k in K)K[k]=0});
canvas.addEventListener('contextmenu',e=>{if(D)e.preventDefault()});
/* il mouse si aggancia se il browser lo permette; altrimenti il mirino segue il puntatore e la vista gira quando si va verso il bordo */
let lucT=0;const agg=()=>document.pointerLockElement===canvas;function lucchetto(v){if(mobile)return;if(!v){if(agg())try{document.exitPointerLock()}catch(e){}return}if(time-lucT<.5&&time>=lucT)return;lucT=time;try{canvas.requestPointerLock?.()?.catch?.(()=>{})}catch(e){}}
document.addEventListener('pointerlockchange',()=>{if(!agg()&&D&&!G.pause&&D.agg){D.agg=0;pausa(true)}else if(agg()&&D){D.agg=1;D.ret.x=D.ret.y=0}});
$('pRi').addEventListener('click',()=>{if(D)lucchetto(1)});$('sPu').onclick=()=>pausa(true);
const lato2=x=>x<innerWidth*.46;
G.puntaSub=(t,e)=>{if(!D)return false;if(e.pointerType==='mouse'||t==='rotella'){if(t==='giu'){if(e.button===2)D.miraM=1;else if(e.button===0){if(!agg())lucchetto(1);if(D.em);else if(D.presa)lotta();else if(D.miraM||D.strum==='lenza'||D.vm>.4)spara();else D.miraM=2}}else if(t==='su'){if(e.button===2)D.miraM=0;else if(D.miraM===2){if(!D.em)spara();D.miraM=0}if(D.len)D.tira=0}else if(t==='muovi'){if(agg())guarda(e.movementX,e.movementY,.0021);else{D.ret.x=clamp(e.clientX/innerWidth*2-1,-1,1);D.ret.y=clamp(1-e.clientY/innerHeight*2,-1,1);D.pun=1}}if(t==='giu'&&D.len)D.tira=1;return true}
 // tocco: mezzo schermo a sinistra nuota, a destra guarda
 if(t==='giu'){try{canvas.setPointerCapture(e.pointerId)}catch(x){}if(lato2(e.clientX)&&J.id===null){J.id=e.pointerId;J.x0=e.clientX;J.y0=e.clientY;J.x=J.y=0;const l=$('sLe');l.style.transform=`translate(${J.x0}px,${J.y0}px)`;l.classList.add('on')}else if(L_.id===null){L_.id=e.pointerId;L_.x=e.clientX;L_.y=e.clientY}}
 else if(t==='muovi'){if(e.pointerId===J.id){let x=(e.clientX-J.x0)/52,y=(e.clientY-J.y0)/52;const l=Math.hypot(x,y);if(l>1){x/=l;y/=l}J.x=x;J.y=y;$('sLe').firstChild.style.transform=`translate(${x*34}px,${y*34}px)`}else if(e.pointerId===L_.id){guarda(e.clientX-L_.x,e.clientY-L_.y,.0052);L_.x=e.clientX;L_.y=e.clientY}}
 else if(t==='su'){if(e.pointerId===J.id){J.id=null;J.x=J.y=0;$('sLe').classList.remove('on')}if(e.pointerId===L_.id)L_.id=null}return true};
const salta_=()=>{const R=D?.ris;if(MA){if(MA.t>.25)MA.salta=1}else if(R&&R.t>.25)R.salta=1};
{const p0=G.punta;G.punta=(t,e)=>MA||D?.ris?(t==='giu'&&salta_(),true):D?G.puntaSub(t,e):p0?p0(t,e):false}
/* la sensibilita' cala mirando, e vicino a un punto debole il mirino fa un po' di attrito */
function guarda(dx,dy,k){if(D.cine)return;const m=lerp(1,.42,D.vm)*(D.sopra?.55:1);D.yaw-=dx*k*m;D.pit=clamp(D.pit-dy*k*m,-1.35,1.35)}
function cambia(){if(D.len||D.asta||typeof creaLenza!=='function')return;D.strum=D.strum==='fiocina'?'lenza':'fiocina';strum();SU.ricarica?.()}
const strum=()=>{tx('sNo',D.strum==='lenza'?'Lenza a mano':ARMI[D.lv.arma][0]);$('sLn').classList.toggle('on',D.strum==='lenza');D.s.equip?.({...D.lv,lenza:D.strum==='lenza'})};
{const b=(id,giu_,su_)=>{const e=$(id);e.addEventListener('pointerdown',x=>{x.preventDefault();x.stopPropagation();try{e.setPointerCapture(x.pointerId)}catch(y){}if(puo()){e.classList.add('giu');giu_()}});for(const t of['pointerup','pointercancel'])e.addEventListener(t,()=>{e.classList.remove('giu');if(D)su_?.()})};
 b('sMi',()=>{D.miraM=D.miraM?0:1});b('sSp',()=>{if(D.presa)return lotta();if(D.len)D.tira=1;spara()},()=>{D.tira=0});b('sSu',()=>{K.Space=1;if(D.presa)lotta()},()=>K.Space=0);b('sGi',()=>K.KeyC=1,()=>K.KeyC=0);b('sSc',()=>K.ShiftLeft=1,()=>K.ShiftLeft=0);b('sUs',()=>K.KeyE=1,()=>K.KeyE=0);b('sLn',()=>cambia());b('sTo',()=>D.luce=!(D.luce??D.k>0))}

/* ── Tiro ── */
const raggioMira=(o,d)=>{const c=FON.cam;o.copy(c.position);d.set(D.ret.x*(agg()||mobile?0:1),D.ret.y*(agg()||mobile?0:1),.5).unproject(c).sub(o).normalize();return d};
function ricarica(){if(!D.ric&&!D.asta&&D.colpi<(D.lv.arma===4?2:1)){D.ric=ARMI[D.lv.arma][3]*mol('mira2');D.ricT=D.ric;SU.ricarica?.(D.lv.arma)}}
function spara(){if(!puo()||D.cine||D.presa||D.stato==='sviene')return;if(D.strum==='lenza')return lancia2();if(D.asta)return;if(D.ric||D.colpi<1){ricarica();return}
 const W_=ARMI[D.lv.arma];D.colpi--;raggioMira(a1,a2);let t=W_[2]+D.camD;const h=mirato(a1,a2,t);if(h)t=h.t;else{const g=FON.tocca(a1,a2,t);if(g>0)t=g}a3.copy(a1).addScaledVector(a2,Math.max(t,D.camD+1.5));
 D.s.volata(a4);a5.copy(a3).sub(a4).normalize();D.asta={p:a4.clone(),d:a5.clone(),v:W_[4],l:0,t:0,h:h?{f:h.f,i:h.i}:null,arma:D.lv.arma,m:D.vm>.5};D.astaO.visible=true;D.stato='spara';D.sk=0;D.v.addScaledVector(a5,-.55-.12*D.lv.arma);D.sc=.25;SU.sparo?.(D.lv.arma);FON.bolle(a4,8,.7);vib(35);
 // il tiro giusto si guarda da vicino: la camera va dietro all'asta
 if(h&&D.vm>.5&&!calm&&(h.i>=0||h.f.F.r>=3)&&(D.t-(D.ultC??-99)>5||h.f.F.r>=3)&&h.t-D.camD>2.2){D.ultC=D.t;D.cine={t:0,f:h.f,fine:0,lat:Math.random()<.5?-1:1}}}
/* il primo animale sulla linea di mira, con un aiuto per chi gioca col dito */
function mirato(o,d,max){let b=null;for(const f of D.f){if(f.st==='preso')continue;const h=f.b.raggio(o,d,max);if(h&&(!b||h.t<b.t))b={t:h.t,i:h.i??-1,p:h.p,f}}const g=FON.tocca(o,d,b?b.t:max);return b&&!(g>0&&g<b.t-.25)?b:null}
function astaPasso(w){const a=D.asta;if(!a)return;a.t+=w;const W_=ARMI[a.arma];
 if(a.f){ // piantata nel pesce: la cima tira
  const f=a.f;a.tien-=w;f.b.g.updateMatrixWorld(true);D.astaO.getWorldPosition(a1);const d=a1.distanceTo(D.p);if(f.pr.hp>0&&d>4){a2.copy(a1).sub(D.p).normalize();const k=clamp(f.pr.kg/70,0,1.6)*sstep(4,9,d);D.v.addScaledVector(a2,k*5*w);f.freno=.55}if(a.tien<=0||d>W_[2]+3){f.freno=1;f.b.stacca?.(D.astaO);FON.scena.add(D.astaO);D.astaO.visible=false;if(D.cima)D.cima.g.visible=false;D.asta=null;ricarica()}return}
 if(a.torna){a.torna-=w;if(a.torna<=0){D.astaO.visible=false;if(D.cima)D.cima.g.visible=false;D.asta=null;ricarica()}return}
 const st=a.v*w;let hit=null;for(const f of D.f){if(f.st==='preso')continue;const h=f.b.raggio(a.p,a.d,st+.25);if(h&&(!hit||h.t<hit.t))hit={...h,f}}
 // se la mira era buona e il pesce si e' appena spostato, il tiro resta buono
 if(!hit&&a.h&&a.m){const f=a.h.f,q=a.h.i>=0?f.b.punto(a.h.i,a1):a1.copy(f.p);a2.copy(q).sub(a.p);const l=a2.length();if(l<st+.35)hit={t:l,p:q.clone(),i:a.h.i,f};else if(l<6)a.d.lerp(a2.divideScalar(l),1-Math.exp(-w*9)).normalize()}
 const g=FON.tocca(a.p,a.d,st+.05);if(g>0&&(!hit||g<hit.t)){a.p.addScaledVector(a.d,g);FON.sabbia(a.p,.5);SU.colpito?.(.2,false);a.torna=.7;poni(a);return}
 if(hit){a.p.addScaledVector(a.d,hit.t);poni(a);colpito(hit,a);return}
 a.p.addScaledVector(a.d,st);a.l+=st;a.v*=Math.exp(-w*.55);FON.scia(a.p,a1.copy(a.p).addScaledVector(a.d,-st));poni(a);if(a.l>W_[2])a.torna=.5}
const poni=a=>{D.astaO.position.copy(a.p);D.astaO.quaternion.setFromUnitVectors(Z0,a.d);if(D.cima){D.cima.g.visible=true;D.s.volata(a4);D.cima.tendi(a4,a1.copy(a.p).addScaledVector(a.d,-1),.12)}};
function colpito(h,a){const f=h.f,W_=ARMI[a.arma],k=h.i>=0?f.b.debole[h.i].k:1,far=1-.35*clamp(a.l/W_[2],0,1),x=Math.round(W_[1]*k*far*mol('mira')*(a.m?1:.85)*(f.st==='carica'&&h.i>=0?1.25:1)),viva=f.pr.hp>0;
 f.pr.hp-=x;f.ferT=time;f.b.colpo?.(h.p,clamp(x/60,.3,1.4));FON.sangue(h.p,clamp(x/45,.4,2));SU.colpito?.(clamp(x/90,.3,1),h.i>=0);if(h.i>=0&&viva)G.di('debole',f);D.num.push({p:h.p.clone(),t:0,x,w:h.i>=0?f.b.debole[h.i].n:'',m:f.pr.hp<=0&&viva});D.sc=Math.max(D.sc,.3);vib(h.i>=0?[30,30,60]:30);if(D.cine)D.cine.fine=.001;D.sang=Math.min(3,D.sang+clamp(f.pr.kg/60,.1,.8));
 f.b.attacca?.(D.astaO,h.p);a.f=f;a.tien=f.pr.hp>0?clamp(2.6-f.pr.kg/300,.9,2.6):1.2;
 if(f.pr.hp<=0&&viva)muore(f,h.i);else if(viva){f.ir=1;if(h.i>=0&&(f.st==='carica'||f.st==='mira')){f.st='ritira';f.t=0;D.num.push({p:h.p.clone(),t:-.25,w:'Respinto',x:0,v:1})}else if(f.F.att==='inchiostro'){f.inT=D.t+.6;if(!f.b.inchiostro)FON.inchiostro(f.p,1);fuga(f,5)}else if(f.F.dan&&f.F.ind!=='quieto'&&f.F.ind!=='scappa'){if(f.st!=='carica')carica2(f)}else fuga(f,4)}
 if(D.presa===f&&(h.i>=0||x>60))libera()}
function muore(f,i){f.st='morto';f.t=0;f.mor=0;if(D.presa===f)libera();const r=f.F.r;D.num.push({p:f.p.clone(),t:-.35,w:i>=0?'Colpo perfetto':'Preso',x:0,v:2});if(r>=2)SU.rarita?.(r);D.ultM=f;for(const g of D.f)if(g!==f&&g.F.ind==='scappa'&&g.p.distanceTo(f.p)<14)fuga(g,3)}

/* ── Lenza: esca, abboccata, ferrata, recupero. Il pesce preso cosi' vale di piu' ── */
function lancia2(){const n=D.len;if(n){if(n.s===2){n.s=3;n.ten=.35;SU.mulinello?.(1,.2);say('Ferrato: tieni premuto per recuperare, molla se la lenza si tende','bene',3)}else if(n.s===1)viaLenza();return}
 raggioMira(a1,a2);const l=creaLenza();D.s.manoS(a3);l.g.position.copy(a3);FON.scena.add(l.g);D.len={o:l,p:a3.clone(),v:a2.clone().multiplyScalar(9),s:1,t:0,f:null,ten:0,D0:0};SU.lancio?.();D.stato='lenza';D.sk=0}
function viaLenza(){const n=D.len;if(!n)return;FON.scena.remove(n.o.g);n.o.via?.();if(n.f){n.f.amo=0;n.f=null}D.len=null;D.tira=0;if(D.cima&&!D.asta)D.cima.g.visible=false;D.stato='nuota'}
function lenzaPasso(w,r){const n=D.len;if(!n)return;n.t+=w;D.s.manoS(a1);const RES=[14,34,80,170][liv('canna')|0]*mol('canna');
 if(n.s===1){n.v.multiplyScalar(Math.exp(-w*2.1));n.v.y-=w*.55;n.p.addScaledVector(n.v,w);const q=fondoA(n.p.x,n.p.y,n.p.z)+.25;if(n.p.y<q)n.p.y=q;if(n.t>1&&!n.f){let b=null,m=10;for(const f of D.f){if(!['giro','fugge'].includes(f.st)||f.pr.hp<=0||['caccia','agguato'].includes(f.F.ind)||f.pr.kg>240)continue;const d=f.p.distanceTo(n.p);if(d<m){m=d;b=f}}if(b&&n.t>1.4+Math.random()*1.5){n.f=b;b.st='esca';b.t=0}}
  if(n.f){const f=n.f;if(f.st!=='esca'){n.f=null}else{f.b.bocca(a2);if(a2.distanceTo(n.p)<.32+f.L*.1){n.s=2;n.t=0;SU.abbocca?.();vib([30,40,30]);say('Abbocca: ferra adesso!','sos',1.2)}}}if(n.t>14||n.p.distanceTo(D.p)>15)return viaLenza()}
 else if(n.s===2){n.f.b.bocca(n.p);if(n.t>1.05){say('Se n\'è andato','',1.5);fuga(n.f,3);return viaLenza()}}
 else if(n.s===3){const f=n.f,d=f.p.distanceTo(D.p),F_=clamp(f.pr.kg/RES,.15,1.8)*(f.pr.hp/f.pr.hp0*.7+.3);f.st='amo';f.b.bocca(n.p);if(D.tira){n.ten+=r*(.42+.55*F_);f.pr.hp-=f.pr.hp0*r*.075/Math.max(.3,F_);a2.copy(D.p).sub(f.p).normalize();f.p.addScaledVector(a2,w*lerp(2.6,.4,clamp(F_-.3,0,1)))}else n.ten-=r*.75;n.ten=Math.max(.05,n.ten);if(!D.tira&&f.pr.hp>f.pr.hp0*.15){a2.copy(f.p).sub(D.p).normalize();f.p.addScaledVector(a2,w*F_*2.2)}SU.lenza?.(n.ten);
  if(n.ten>1||d>19){SU.strappo?.();say('Lenza spezzata','male',2);fuga(f,6);return viaLenza()}if(d<1.7+f.L*.35){f.vivo=1;f.pr.hp=0;f.st='morto';f.mor=.6;f.t=9;viaLenza();raccogli(f);return}}
 n.o.g.position.copy(n.p);if(D.cima&&!D.asta){D.cima.g.visible=true;D.cima.tendi(a1,n.p,n.s===3?.02+.25*(1-Math.min(1,n.ten)):.5)}}

/* ── Bestie: stati e movimento ── */
const fuga=(f,t)=>{if(f.pr.hp<=0||f.st==='amo')return;f.st='fugge';f.t=0;f.ft=t};
const carica2=f=>{f.st='mira';f.t=0;D.att=f;SU.ringhio?.(f.F.m)};
const des=V3(),nor=V3();
function verso2(f,w,om){const c=clamp(f.dir.dot(des),-1,1),an=Math.acos(c);nor.crossVectors(f.dir,des);const k=an>1e-3?Math.min(1,om*w/an):1;f.gi+=((an>.02?clamp(nor.y*2.2,-1,1):0)-f.gi)*(1-Math.exp(-w*5));f.dir.lerp(des,k);if(f.dir.lengthSq()<1e-4)f.dir.set(1,0,0);f.dir.normalize()}
function orienta(o,dir,rollio=0){a4.crossVectors(SU3,dir);if(a4.lengthSq()<1e-4)a4.set(1,0,0);a4.normalize();a5.crossVectors(dir,a4);mA.makeBasis(a4,a5,dir);o.quaternion.setFromRotationMatrix(mA);if(rollio)o.quaternion.multiply(qA2.setFromAxisAngle(Z0,rollio))}
function bestiaPasso(f,w,r){const F_=f.F,L=f.L,d=f.p.distanceTo(D.p);f.t+=w;f.d=d;let v=F_.v*.22,om=f.om,mor=0,ira=0;des.copy(f.dir);
 if(!f.vis&&d<Math.min(13+L,FON.vista*.72)&&f.pr.hp>0&&F_.r>=2){f.vis=1;avviso2(f)}
 switch(f.st){
 case'giro':{ // gira per conto suo lungo una rotta o attorno a casa
  if(f.rad){const q=f.rad;a1.copy(q.b.centro).addScaledVector(q.d,5).sub(f.p);if((q.t-=w)<0||a1.dot(q.d)<1)f.rad=null;des.copy(a1).normalize();v=F_.v*.62;om*=1.7;mor=a1.length()<7?.6:0}else if(f.rot){const q=f.rot.r[f.rot.i%f.rot.r.length];a1.copy(q).sub(f.p);if(a1.length()<3.5+L)f.rot.i++;des.copy(a1).normalize()}else{f.ang+=w*.35*f.sg;a1.set(f.casa.x+Math.cos(f.ang)*(F_.ind==='territoriale'?4:9),f.casa.y+Math.sin(f.ang*.7)*1.2,f.casa.z+Math.sin(f.ang)*(F_.ind==='territoriale'?4:9)).sub(f.p);des.copy(a1).normalize()}
  const rum=2.4+D.v.length()*1.7+(D.vm>.5?-1.2:0);if(F_.ind==='scappa'&&d<rum+L*.5)fuga(f,2.6);else if(F_.ind==='curioso'){if(d<13&&d>6){des.lerp(a1.copy(D.p).sub(f.p).normalize(),.6);v*=1.3}else if(d<rum*.75)fuga(f,2)}else if(F_.ind==='territoriale'&&(d<4.2+L*.5||f.guard&&d<6.5)&&f.t>(f.rip||1.5))carica2(f);else if(F_.ind==='quieto'){v*=.5;if(F_.att==='scossa'&&d<1.1+L*.32&&f.t>1.6)scossa(f)}else if(F_.ind==='caccia'&&f.t>1)f.st='ronda';break}
 case'esca':{const n=D.len;if(!n||n.f!==f){f.st='giro';break}des.copy(n.p).sub(f.p).normalize();v=F_.v*(f.p.distanceTo(n.p)<2?.5:.3);mor=f.p.distanceTo(n.p)<1.2?.7:0;om*=1.6;break}
 case'amo':{des.copy(f.p).sub(D.p).normalize();des.y+=.4*Math.sin(time*3+f.ang);des.x+=.8*Math.sin(time*1.7+f.ang);des.normalize();v=0;f.vs=F_.v*.7;break}
 case'fugge':des.copy(f.p).sub(D.p);des.y*=.35;des.normalize();v=F_.v*(f.t<.8?1:.6);om*=2;if(f.t>f.ft){f.st=f.tana?'tana':'giro';f.t=0;if(f.tana)f.torna=1}break;
 case'tana':{ // sta nel buco, esce quando passi davanti
  if(f.torna){des.copy(f.tana.p).sub(f.p);const l=des.length();des.normalize();v=2.6;if(l<.5){f.torna=0;f.dir.copy(f.tana.dir)}break}
  a1.copy(D.p).sub(f.tana.p);const da=a1.length(),fr=a1.normalize().dot(f.tana.dir);f.fuori+=((da<7?.45:.16)-f.fuori)*(1-Math.exp(-w*1.5));v=0;f.p.copy(f.tana.p);des.copy(f.tana.dir);if(da<6&&fr>.2)des.lerp(a1,.35).normalize();mor=.25+.2*Math.sin(time*2.1+f.ang);
  if(da<2.6+L*.8&&fr>.1&&f.t>2.2&&D.stato!=='sviene'){if(F_.att==='inchiostro'){if(da<2.2){f.inT=D.t+.6;if(!f.b.inchiostro)FON.inchiostro(f.p,1);SU.bolle?.(.6);fuga(f,5)}}else{f.st='agguato';f.t=0;D.att=f;SU.ringhio?.(F_.m)}}break}
 case'agguato':{a1.copy(D.p).sub(f.tana.p);const k=f.t<.35?-.15*Math.sin(f.t/.35*Math.PI):sstep(.35,.62,f.t)*(1-sstep(1.05,1.9,f.t)),R_=Math.min(L*.72,a1.length()+.1);des.copy(a1).normalize();f.p.copy(f.tana.p).addScaledVector(des,k*R_);f.fuori=clamp(k,.2,1);v=0;om=9;mor=sstep(.2,.5,f.t)*(1-sstep(.75,.95,f.t));ira=1;if(!f.fat&&f.t>.5&&f.t<.95&&f.b.vicino(D.p)<.55){f.fat=1;if(F_.att==='presa')afferra(f);else ferisci(f,F_.dan)}if(f.t>2){f.st='tana';f.t=0;f.fat=0;if(D.att===f)D.att=0}break}
 case'ronda':{ // lo squalo stringe il cerchio
  f.r=Math.max(7+L*.7,(f.r??20)-w*(.35+D.sang*.35));f.ang=Math.atan2(f.p.z-D.p.z,f.p.x-D.p.x)+f.sg*.55;a1.set(D.p.x+Math.cos(f.ang)*f.r,D.p.y+1.4*Math.sin(f.t*.35),D.p.z+Math.sin(f.ang)*f.r).sub(f.p);des.copy(a1).normalize();v=F_.v*(.28+.12*clamp(a1.length()/8,0,1));ira=.3;const pron=8.5-D.sang*1.4;if(f.r<9+L*.8&&f.t>pron&&!D.att&&!D.cine&&D.stato!=='sviene'){f.t=0;carica2(f)}break}
 case'mira':{ // preavviso: si volta, rallenta, apre la bocca
  des.copy(D.p).sub(f.p).normalize();v=F_.v*.16;om*=1.9;ira=sstep(0,.9,f.t);mor=ira*.45;if(f.t>1.15){f.st='carica';f.t=0;f.fat=0;f.cd=des.clone();SU.boa?.();FON.bolle(f.b.bocca(a1),6,.6)}break}
 case'carica':{a1.copy(D.p).sub(f.p);const l=a1.length();des.copy(a1).normalize();const fr=des.dot(f.dir);v=Math.min(F_.v,10)*lerp(.55,1,sstep(0,.5,f.t));om=lerp(1.9,.75,sstep(7,2,l));if(fr<.1)des.copy(f.dir);ira=1;mor=sstep(5+L,1.5+L*.4,l);
  if(!f.fat&&(F_.att==='speronata'?f.b.vicino(D.p)<.5:f.b.bocca(a2).distanceTo(D.p)<.62+L*.10)){f.fat=1;if(F_.att==='presa')afferra(f);else ferisci(f,F_.dan)}if(f.t>2.6||fr<-.2&&f.t>.5||f.fat){if(!f.fat&&l<3+L){D.num.push({p:D.p.clone().add(V3(0,.8,0)),t:0,w:'Schivato',x:0,v:1})}if(D.presa!==f){f.st='ritira';f.t=0}}break}
 case'ritira':des.copy(f.p).sub(D.p).normalize();des.y=clamp(des.y,-.2,.3);des.normalize();v=F_.v*.5;if(D.att===f)D.att=0;if(f.t>2.4){f.t=0;if(F_.ind==='caccia'){f.st=f.pr.hp<f.pr.hp0*.22?'fugge':'ronda';f.ft=99;f.r=14+L}else{f.st=f.tana?'tana':'giro';f.rip=6}if(f.tana)f.torna=1}break;
 case'presa':{f.b.bocca(a1);v=0;des.copy(D.p).sub(f.p).normalize();ira=1;break}
 case'morto':{f.mor=Math.min(1,f.mor+w*.7);v=0;if(!f.pal){const q=fondoA(f.p.x,f.p.y,f.p.z)+L*.09;f.p.y=Math.max(q,f.p.y-w*(.16+.1*f.mor))}break}
 case'preso':return}
 // non finire dentro la roccia ne' fuori dall'acqua
 if(v>.05&&!f.torna){const q=fondoA(f.p.x+f.dir.x*(L*.7+v*.45),f.p.y,f.p.z+f.dir.z*(L*.7+v*.45))+.35+L*.16;if(f.p.y<q)des.y+=(q-f.p.y)*.9;if(f.p.y>-1.6)des.y-=1;if((f.tocT-=w)<0){f.tocT=rnd(.32,.18);const g=FON.tocca(f.p,f.dir,L*.7+v*.7);f.sch=g>0?(f.sch||a2.crossVectors(f.dir,SU3).multiplyScalar(f.sg).clone()):null}if(f.sch){des.addScaledVector(f.sch,1.1);des.y+=.7}const R0=Math.hypot(f.p.x,f.p.z);if(R0>FON.raggio&&f.st!=='ronda'){des.x-=f.p.x/R0*1.5;des.z-=f.p.z/R0*1.5}des.normalize()}
 f.vs=(f.vs??v)+((f.st==='amo'?F_.v*.6:v)*(f.freno||1)-(f.vs??v))*(1-Math.exp(-w*(f.st==='carica'?5:2.2)));if(f.pr.hp>0)verso2(f,w,om);f.p.addScaledVector(f.dir,f.pr.hp>0&&f.st!=='amo'?f.vs*w:0);if(f.pr.hp>0&&f.st!=='tana'&&f.st!=='agguato'&&f.st!=='presa')FON.spingi(f.p,Math.min(.8,L*.14));
 /* chi vive sul fondo (suo 1 piatto, 2 cammina) */const su_=F_.suo&&f.pr.hp>0&&f.st!=='amo'&&f.st!=='presa'?F_.suo:0;if(su_){const q=fondoA(f.p.x,f.p.y,f.p.z)+(su_===2?(f.b.alt||.1)*1:.10+L*.05+(f.st==='giro'?.25+.25*Math.sin(f.ang*2):.9)),k=su_===2?9:f.st==='carica'||f.st==='mira'?0:2.2;f.p.y+=(q-f.p.y)*(1-Math.exp(-w*k));if(su_===2){f.dir.y=0;f.dir.normalize()}}
 f.bocca+=(mor-f.bocca)*(1-Math.exp(-w*9));f.ir+=(ira-f.ir)*(1-Math.exp(-w*4));const g=f.b.g;g.position.copy(f.p);if(f.pr.hp>0)orienta(g,f.dir,-f.gi*clamp(f.vs/6,0,.45));
 st2.v=f.pr.hp>0?Math.max(f.vs,.12):0;st2.gira=f.gi;st2.su=f.dir.y;st2.bocca=f.pr.hp>0?f.bocca:.35;st2.ira=f.ir;st2.ferito=f.pr.hp<f.pr.hp0?.4+.6*(1-f.pr.hp/f.pr.hp0):0;st2.morto=f.mor;st2.fuori=f.fuori;st2.presa=D.presa===f?1:0;st2.preda=D.p;st2.scatto=f.st==='agguato'?(f.t<.35?sstep(0,.3,f.t):1-sstep(.35,.6,f.t)):undefined;st2.inchiostro=f.inT>D.t?1:0;st2.coricato=su_===1?1:0;f.b.passo(w,st2)}
const st2={v:0,gira:0,su:0,bocca:0,ira:0,ferito:0,morto:0,aria:0,fuori:0,presa:0,preda:null,scatto:undefined,inchiostro:0,rp:.24};
function scossa(f){f.t=0;ferisci(f,f.F.dan,1);SU.scossa?.();FON.lampo?.()}
function ferisci(f,x,sc){if(!D||D.esce)return;if(D.stato==='sviene')return;x*=(1-.13*D.lv.muta)*mol('bestie')*[.75,1,1.3][PG.dif??1];D.vita-=x;D.o2=Math.max(0,D.o2-(4+x*.22));D.sc=1;D.rosso=1;D.urto.copy(D.p).sub(f.p).normalize().multiplyScalar(sc?2:4.5);D.v.add(D.urto);D.stato='colpito';D.sk=0;D.miraM=0;if(!sc){FON.sangue(D.p,.9);SU.morso?.(clamp(x/40,.3,1))}FON.bolle(D.p,26,1);vib([90,40,140]);D.usa=0;if(D.len)viaLenza();if(D.vita<=0)sviene('Ferito: ti tirano su di peso');else if(x>14)say(`${cap(f.F.a+(f.F.a.endsWith("'")?'':' ')+f.F.n)} ti ha ${sc?'dato la scossa':f.F.att==='speronata'?'speronato':'morso'}`,'male',2.4)}
function afferra(f){D.presa=f;f.st='presa';f.t=0;D.lot=0;D.sc=.8;SU.morso?.(.4);say(mobile?'Ti ha preso: tocca veloce Su per liberarti':'Ti ha preso: premi Spazio in fretta per liberarti','sos',4)}
function lotta(){D.lot+=.115*(1+.12*D.lv.muta);D.sc=.3;vib(15);FON.bolle(D.p,4,.5);if(D.lot>=1)libera()}
function libera(){const f=D.presa;if(!f)return;D.presa=null;D.v.copy(D.p).sub(f.p).normalize().multiplyScalar(4);if(f.pr.hp>0){f.st='ritira';f.t=0}say('Libero','bene',1.4)}
function avviso2(f){const R_=RAR[f.F.r],e=$('sAv');e.style.setProperty('--r',R_.c);tx(e.children[0],R_.n);tx(e.children[1],nomeP(f.pr));e.classList.remove('on');void e.offsetWidth;e.classList.add('on');if(f.F.r>=3)SU.rarita?.(f.F.r-2)}

/* ── Grotte: buio, sacca d'aria dove si respira, scoperte ── */
function grotte2(w,r){const L=FON.aperto?1-Math.min(1,FON.aperto(D.p)*3.2):0;D.buio=(D.buio||0)+(L-(D.buio||0))*(1-Math.exp(-w*1.6));let ar=0;
 for(const q of FON.grotte||[]){const d=q.c.distanceTo(D.p);if(d<4.6&&!q.vista){q.vista=1;D.grot=(D.grot||0)+1;say('Una grotta sommersa','bene',3.2);SU.rarita?.(1);G.di('grotta',q)}
  const a=q.aria;if(a&&Math.hypot(D.p.x-a.p.x,D.p.z-a.p.z)<a.r&&D.p.y>a.y-1.15)ar=1}
 if(FON.arco&&!D.arco&&FON.arco.distanceTo(D.p)<2.9){D.arco=1;G.di('arco');say('Sei passato sotto l\'arco','bene',2.6)}
 if(ar&&D.stato!=='sviene'){if(!D.aria){say(D.o2<D.o2M*.97?'Una sacca d\'aria: respira':'Una sacca d\'aria: qui si respira','bene',3);SU.bolle?.(.7);G.di('aria')}D.o2=Math.min(D.o2M,D.o2+w*D.o2M/7);D.asf=Math.max(0,D.asf-w)}D.aria=ar}
/* ── Raccolta, casse, scaletta ── */
const BARCA0=V3(0,-.8,0),casaB=()=>FON.scala||BARCA0;
function vicina(){if(D.presa||D.cine||D.stato==='sviene')return null;let b=null,m=2.5;for(const f of D.f)if(f.st==='morto'&&!f.pal){const d=Math.max(0,f.b.vicino?f.b.vicino(D.p):f.p.distanceTo(D.p)-f.L*.4);if(d<m){m=d;b={t:'pesce',f,s:f.pr.kg>SACCA?1.1:.45,n:f.pr.kg>SACCA?(D.pal>0?`Pallone: ${nomeP(f.pr)}`:'Palloni finiti'):`Prendi ${f.F.n}`,no:f.pr.kg>SACCA&&D.pal<1}}}
 FON.casse.forEach((c,i)=>{if(c.aperta||c.presa)return;const d=c.p.distanceTo(D.p);if(d<3&&d<m+.8){m=d;b={t:'cassa',i,c,s:2.8,n:c.tipo==='anfora'?"Prendi l'anfora":'Apri il forziere'}}});
 if(!b&&D.p.y>-3.4&&(D.p.distanceTo(casaB())<3.6||Math.hypot(D.p.x,D.p.z)<5))b={t:'su',s:.5,n:'Sali a bordo'};return b}
function raccogli(f){const p=f.pr;f.st='preso';const x={id:p.id,L:p.L,kg:p.kg,r:p.r,eur:Math.round(p.eur*(f.vivo?1.4:1)),vivo:f.vivo?1:0};D.preso.push(x);popo(`${nomeP(p)}, ${pesoT(p.kg)}`,p.r,x.eur,0,figuraB(p.id));SU.tesoro?.(0);G.di('preda',p,'sub');if(p.kg>SACCA){f.st='morto';f.pal=.01;D.pal--;const q=typeof creaPallone==='function'?creaPallone():null;if(q){q.g.position.copy(f.p).add(V3(0,f.L*.2+.4,0));FON.scena.add(q.g)}D.palV.push({q,f,t:0});SU.bolle?.(1)}else{D.sac+=p.kg;toglib(f)}}
function toglib(f){FON.scena.remove(f.b.g);if(D.asta?.f===f){f.b.stacca?.(D.astaO);FON.scena.add(D.astaO);D.astaO.visible=false;D.asta=null;if(D.cima)D.cima.g.visible=false;ricarica()}f.b.via?.();D.f=D.f.filter(x=>x!==f);if(D.att===f)D.att=0}
function palloni(w){for(const q of D.palV){q.t+=w;const k=sstep(0,1.6,q.t);q.q?.gonfia(k);q.v=(q.v||0)+(2.6*k-(q.v||0))*(1-Math.exp(-w*.8));q.f.p.y+=q.v*w;q.f.mor=1;q.q?.g.position.copy(q.f.p).add(a1.set(0,q.f.L*.2+.55,0));if(Math.random()<w*9)FON.bolle(q.q?q.q.g.position:q.f.p,2,.4);if(q.f.p.y>-1.4)q.fine=1}for(const q of D.palV)if(q.fine){if(q.q)FON.scena.remove(q.q.g);toglib(q.f)}D.palV=D.palV.filter(q=>!q.fine)}
function apriCassa(b){const c=b.c;c.aperta=true;G.di('cassa',c,D);FON.apri(b.i);SU.cassa2?.();const n=c.tipo==='anfora'?1:1+(Math.random()<.45)+(b.i===FON.casse.length-1&&FON.casse.length>1?1:0);setTimeout(()=>{if(!D)return;for(let i=0;i<n;i++){const id=typeof trovaTesoro==='function'?trovaTesoro(D.k,c.tipo,fortuna()):null;if(!id)continue;const t=TES[id];D.tes.push(id);setTimeout(()=>{popo(cap(t.n),t.r,t.v,1,icona(TK.indexOf(id)));SU.tesoro?.(t.r)},i*650)}FON.svuota?.(b.i)},c.tipo==='anfora'?200:950)}
function popo(t,r,eur,te,fig){const u=$('sPo'),l=mk('li');if(fig)l.append(fig);l.style.setProperty('--r',RAR[r].c);l.append(mk('b','',t),mk('span','',`${RAR[r].n}${te?', tesoro':''}, ${eu(eur)}`));u.append(l);while(u.children.length>4)u.firstChild.remove();setTimeout(()=>l.classList.add('via'),5200);setTimeout(()=>l.remove(),5800)}

/* ── Fine ── */
function sviene(t){if(!D||D.esce)return;if(D.stato==='sviene')return;D.stato='sviene';D.sk=0;D.miraM=0;D.presa=null;D.cine=null;if(D.len)viaLenza();say(t,'male',4);SU.cuore?.(0);setTimeout(()=>{if(D)su(1)},3400)}
const conta=(d,ko)=>{const u=d.u;if(d.conto||U!==u)return;d.conto=1;let kg=0;if(ko){d.preso=d.preso.filter(p=>p.kg>SACCA);d.tes=[];u.ko=1;u.spese+=250}for(const p of d.preso){u.prede.push({...p,da:'sub'});kg+=p.kg;(PG.sub.kg+=p.kg);registra(p)}for(const t of d.tes)u.tes.push(t);kg+=d.tes.length*12;u.pr+=kg;PG.sub.max=Math.max(PG.sub.max||0,Math.round(d.maxP));d.sito.fatto=1;salva()},
 bilancio=(d,ko)=>{const n=d.preso.length,v=d.preso.reduce((a,p)=>a+p.eur,0)+d.tes.reduce((a,t)=>a+TES[t].v,0);say(ko?'Il sub è salvo ma stordito: per oggi niente immersioni':n||d.tes.length?`A bordo: ${n?n+(n>1?' pesci':' pesce'):''}${n&&d.tes.length?' e ':''}${d.tes.length?d.tes.length+(d.tes.length>1?' tesori':' tesoro'):''}, ${eu(v)}`:'Il sub è risalito a mani vuote',ko?'male':n||d.tes.length?'bene':'',4.5)};
/* a bordo: con le sue gambe dalla scaletta; ko: lo ripescano svenuto */
async function su(ko=0){if(!D||occupato||D.ris)return;const d=D,u=d.u;if(!ko){if(!d.em)emergi();if(d.em)risali();return}occupato=1;d.esce=1;await buio(1,'Il sub viene ripescato…');
 conta(d,1);fuori();if(U===u){thrS(0);camInit=0;scatto(20);await quadri(3)}await buio(0);occupato=0;if(U===u&&!u.fine)bilancio(d,1)}
/* spegne tutto e torna in superficie, anche se si abbandona dalla pausa */
function fuori(){viaMA();const d=D;if(!d)return;if(d.ris){conta(d,0);viaRis(d)}lucchetto(0);if(d.em)viaG(d);d.sa?.via();sopraB(0);vl.su=0;veloP(0);d.agg=0;D=null;G.sott=null;G.att='';document.body.classList.remove('sotto');for(const k in K)K[k]=0;J.id=L_.id=null;J.x=J.y=0;$('sLe').classList.remove('on');for(const f of d.f){FON.scena.remove(f.b.g);f.b.via?.()}for(const b of[...d.bra,...(d.osp||[]).map(q=>q.b)]){FON.scena.remove(b.g);b.via?.()}for(const q of d.palV)if(q.q)FON.scena.remove(q.q.g);if(d.len)FON.scena.remove(d.len.o.g);FON.scena.remove(d.s.g,d.astaO);if(d.cima)FON.scena.remove(d.cima.g);d.s.via?.();FON.libera();SU.sottAcqua?.(0);SU.tensione?.(0);SU.rallenta?.(0);$('sPo').textContent='';tela();G.di('su',d)}
/* ── In superficie: testa fuori dall'acqua e tutto il mondo di sopra intorno. Si nuota, ci si guarda in giro, si sale a bordo o si torna giu' ──
   Sotto e sopra sono due scene: il punto dove sta il sub si riporta dall'una all'altra con la barca come riferimento */
const mond=(x,z,o)=>{const h=B.hd||0,c=Math.cos(h),s=Math.sin(h);o.x=B.p.x+c*x+s*z;o.z=B.p.z-s*x+c*z;return o},loc=(x,z,o)=>{const h=B.hd||0,c=Math.cos(h),s=Math.sin(h);x-=B.p.x;z-=B.p.z;o.x=c*x-s*z;o.z=s*x+c*z;return o};
const sG={p:V3(),dir:V3(0,1,0),su:V3(0,0,-1),v:V3(),stato:'fermo',k:0,tiro:null,mira:0,scatto:0},lG=V3(),cG=V3(),SCALA=[-3.95,-4.96],BOA=[-5.6,-2.2];
/* scaletta di ferro alla murata e segnasub: stanno fuori solo mentre il sub e' in acqua */
let sopraG=null;
function sopraB(on){if(!on){if(sopraG)sopraG.b.visible=false;if(!RES)MANV.scala(0);return}{const P=MANV.P()||MANV.prepara();SCALA[0]=P.s*(P.Xr+.55);SCALA[1]=P.z;BOA[0]=P.boa[0];BOA[1]=P.boa[1]}if(!sopraG){const M=(g,m,x=0,y=0,z=0,rx=0,rz=0,p)=>{const q=new T.Mesh(g,m);q.position.set(x,y,z);q.rotation.set(rx,0,rz);q.castShadow=q.receiveShadow=true;p.add(q);return q};
  const b=new T.Group(),a=new T.MeshStandardMaterial({color:0xe2480c,roughness:.42}),n=new T.MeshStandardMaterial({color:0x20242a,roughness:.6});M(new T.SphereGeometry(.24,24,16),a,0,.04,0,0,0,b).scale.y=.86;M(new T.CylinderGeometry(.012,.012,1.25,6),n,0,.72,0,0,0,b);M(new T.TorusGeometry(.243,.016,8,28),n,0,.04,0,Math.PI/2,0,b);
  // bandiera rossa con la striscia bianca: sub in immersione
  const P=[],C=[],I=[],L=.46,H_=.32,N_=10;for(let i=0;i<=N_;i++)for(let j=0;j<=6;j++){const x=i/N_*L,y=j/6*H_;P.push(x,y,0);const k=Math.abs(x/L-(1-y/H_))<.17;C.push(...(k?[.86,.86,.84]:[.62,.022,.016]))}for(let i=0;i<N_;i++)for(let j=0;j<6;j++){const p=i*7+j;I.push(p,p+7,p+1,p+1,p+7,p+8)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.setIndex(I);g.computeVertexNormals();const ba=M(g,new T.MeshStandardMaterial({vertexColors:true,roughness:.7,side:T.DoubleSide}),0,1.0,0,0,0,b);ba.position.y=1.0;
  scene.add(b);sopraG={b,ba}}sopraG.b.visible=true}
/* il pelo dell'acqua attraversa l'obiettivo: di qua dalla riga la scena che si lascia (una foto dell'ultimo fotogramma), di la' quella nuova. su: 1 esce, -1 rientra */
const vC=$('sVe'),gV=vC.getContext('2d'),foV=document.createElement('canvas'),gF=foV.getContext('2d'),vl={su:0,k:0,t:0,q:0,on:0};
function velo(su){const w=Math.round(Math.min(innerWidth,mobile?720:1280)),h=Math.round(w*innerHeight/innerWidth);vC.width=foV.width=w;vC.height=foV.height=h;try{gF.drawImage(canvas,0,0,w,h)}catch(e){}Object.assign(vl,{su,k:0,t:0,q:Math.random()*9,on:1});veloP(0)}
function veloP(r){if(!vl.su){if(vl.on){vl.on=0;vC.width=vC.height=1;foV.width=foV.height=1}return}vl.t+=r;vl.k+=r/(calm?.4:.8);const g=gV,w=vC.width,h=vC.height,k=vl.k;if(k>=1){vl.su=0;return veloP(0)}g.clearRect(0,0,w,h);
 if(calm){g.globalAlpha=1-k;g.drawImage(foV,0,0);g.globalAlpha=1;return}
 const e=lerp(k,sstep(0,1,k),.6),y0=(vl.su>0?lerp(-.2,1.22,e):lerp(1.22,-.2,e))*h,q=vl.q,t=vl.t,inc=Math.sin(q)*.13,Y=x=>{const u=x/w;return y0+h*(inc*(u-.5)+.040*Math.sin(u*4.6+q+t*5)+.017*Math.sin(u*12.7-t*8+q*2)+.006*Math.sin(u*31+t*13))},N=48,riga=()=>{for(let i=0;i<=N;i++){const x=i/N*w;i?g.lineTo(x,Y(x)):g.moveTo(x,Y(x))}};
 g.save();g.beginPath();riga();const f=vl.su>0?h+4:-4;g.lineTo(w,f);g.lineTo(0,f);g.closePath();g.clip();g.drawImage(foV,0,0);g.restore();
 g.lineJoin=g.lineCap='round';const tr=(dy,l,c)=>{g.setTransform(1,0,0,1,0,dy*h);g.beginPath();riga();g.lineWidth=h*l;g.strokeStyle=c;g.stroke()},ru=(i,o)=>{const a=Math.sin(i*o+q*3)*43758.5453;return a-Math.floor(a)};
 // il menisco: sotto la riga l'acqua si schiarisce poco a poco, sopra resta un filo scuro, il riflesso e' vivo solo a tratti
 for(let i=11;i>=0;i--)tr(.004+i*.0052,.0085,`rgba(214,242,246,${(.15*Math.pow(1-i/12,1.6)).toFixed(3)})`);tr(-.0042,.0045,'rgba(8,34,44,.22)');tr(0,.0026,'rgba(240,250,251,.5)');g.setTransform(1,0,0,1,0,0);g.strokeStyle='#fff';
 for(let i=0;i<N*2;i++){const x=i/(N*2)*w,x1=x+w/(N*2),k=.5+.5*Math.sin(i*.37+q*5+t*3)*Math.sin(i*.11-t*2+q);if(k<.3)continue;g.globalAlpha=(k-.3)*1.25;g.lineWidth=h*(.0012+.0052*(k-.3)*ru(i>>1,12.99));g.beginPath();g.moveTo(x,Y(x));g.lineTo(x1,Y(x1));g.stroke()}
 g.fillStyle='#f4fbfc';for(let i=0,n=mobile?55:130;i<n;i++){const b=ru(i,78.233),x=(i*.61803+q+.05*Math.sin(i*2.4))%1*w,s=ru(i,39.425)*2-1,r_=h*(.0009+.0046*b*b*b);g.globalAlpha=(.12+.5*b)*(1-Math.abs(s)*.55);g.beginPath();g.ellipse(x+Math.sin(t*7+i)*2,Y(x)+(s*Math.abs(s)*.075+.010)*h,r_,r_*(s<0?1.5:1),0,0,6.2832);g.fill()}g.globalAlpha=1}
/* tiene chi nuota fuori dallo scafo; x e z di lG sono gia' riferiti alla barca */
function scafoG(){const x=lG.x,z=lG.z,k=PICC.on,z0=k?-3.5:-10.7,z1=k?2.9:9.6,w=MANV.largo(.3,clamp(z,z0,z1))+.62;if(z<z0-1||z>z1+.5||Math.abs(x)>=w)return 0;if(z<z0&&Math.abs(x)<(k?.9:2.7))lG.z=z0-1;else lG.x=(x<0?-1:1)*w;return 1}
function emergi(){const d=D,h=B.hd||0;if(!d||d.em||occupato)return;if(d.len)viaLenza();velo(1);lG.x=d.p.x;lG.z=d.p.z;scafoG();mond(lG.x,lG.z,a1);
 const e=d.em={t:0,x:a1.x,z:a1.z,y:0,yc:0,w:0,vy:2.6,q:0,nx:0,nz:0,v:V3(Math.cos(h)*d.v.x+Math.sin(h)*d.v.z,0,-Math.sin(h)*d.v.x+Math.cos(h)*d.v.z),cac:d.f.find(f=>f.pr.hp>0&&f.F.ind==='caccia'&&['ronda','mira','carica'].includes(f.st)&&f.d<34)||null,ct:0,giu:0,sc:S.cam,cam:null,fr:0,lo:0,su:.10};
 d.yaw+=h;d.pit=clamp(d.pit,-.2,.16);d.miraM=0;d.vm=0;d.usa=0;d.vic=null;d.prof=0;d.sopra=null;d.spr=0;S.cam=0;G.sott=null;G.cam=camG;G.dopo=dopoG;G.shake=0;if(d.eraL){d.eraL=0;SU.rallenta?.(0)}SU.tensione?.(0);d.vy=undefined;
 camera.position.set(e.x-Math.sin(d.yaw)*3,1.6,e.z-Math.cos(d.yaw)*3);scatto(mobile?8:16);e.w=e.yc=waterAt(23);e.y=e.w+Math.min(-.55,d.p.y);e.vy=clamp(d.v.y,.8,2);sG.dir.set(0,1,0);sG.su.set(-Math.sin(d.yaw),0,-Math.cos(d.yaw));sG.stato='fermo';sG.man=null;d.sa.primo=1;d.sa.g.visible=true;wet=1.35;
 document.body.classList.add('emerso');tx('sMi','Zoom');SU.sottAcqua?.(0);vib(20);
 for(let i=0;i<(mobile?24:64);i++){const a=rnd(6.283),q=Math.sqrt(Math.random())*.45;emit(e.x+Math.cos(a)*q,e.w+.05,e.z+Math.sin(a)*q,Math.cos(a)*rnd(1.4,.3)+e.v.x*.5,rnd(2.8,.8)*(1.1-q),Math.sin(a)*rnd(1.4,.3)+e.v.z*.5,rnd(1.2,.5),Math.random()<.92?1.25:0)}
 G.di('emerso',d);const n=PG.sub.em=(PG.sub.em||0)+1;if(n<4)say(mobile?'Testa fuori: guardati intorno. Giù per tornare sotto':'Testa fuori: guardati intorno. C per tornare sotto','bene',4.5)}
function viaG(d){const e=d.em;d.em=null;G.cam=null;G.dopo=null;S.cam=e.sc;camInit=0;d.miraM=0;d.vm=0;d.usa=0;d.vic=null;if(d.sa)d.sa.g.visible=false;document.body.classList.remove('emerso');tx('sMi','Mira');tela()}
const dopoG=()=>{if(D?.em?.giu&&!D.esce)immergi()};
function immergi(){const d=D,e=d.em,h=B.hd||0,f=e.giu===2?e.cac:null;velo(-1);loc(e.x,e.z,lG);d.yaw-=h;const sy=Math.sin(d.yaw),cy=Math.cos(d.yaw);viaG(d);d.p.set(lG.x,-1.35,lG.z);d.pit=f?-.25:-.5;d.v.set(sy*.7,f?-3.4:-2.3,cy*.7);d.emT=d.t;d.mL.x=1.6;d.mL.v=0;d.rie=0;d.vy=undefined;G.sott=passo;SU.sottAcqua?.(1);FON.bolle(d.p,mobile?30:60,1.5);
 if(f&&d.f.includes(f)&&f.pr.hp>0){const q=fondoA(d.p.x,-3,d.p.z)+.6;f.p.set(d.p.x-sy*.5,Math.max(q,-2.6-f.L*.35),d.p.z-cy*.5);f.dir.set(sy*.4,.9,cy*.4).normalize();f.st='ritira';f.t=0;f.r=12+f.L;ferisci(f,f.F.dan*.6);if(D&&D.stato!=='sviene')say('Ti ha tirato sotto!','sos',3)}}
{const p0=G.probes;G.probes=()=>{p0?.();const e=D?.em||MA&&{x:MA.p0.x,z:MA.p0.z,v:MA.v};if(!e)return;const P=(i,x,z)=>{probeD[i*4]=x;probeD[i*4+1]=z};P(23,e.x+e.v.x*.016,e.z+e.v.z*.016);P(24,e.x+1.5,e.z);P(25,e.x,e.z+1.5);mond(...BOA,a5);P(26,a5.x,a5.z)}}
const boaS=()=>{if(!sopraG)return;const t=time;mond(...BOA,a1);const b=sopraG.b,y=waterAt(26);b.position.set(a1.x,y-.03,a1.z);b.rotation.set(.16*Math.sin(t*1.7)+.1*cur,0,.14*Math.cos(t*1.35));sopraG.ba.rotation.y=Math.atan2(-uWind.value.z,uWind.value.x)+.16*Math.sin(t*6.1)};
G.ogni.push(dt=>{if(D?.em)galla(dt)});
function galla(dt){const d=D,e=d.em,u=d.u,r=Math.min(dt,.05),P_=MANV.P();if(U!==u)return;e.t+=r;d.t+=r;
 // la barca resta all'ancora; onde anomale e colpi di mano aspettano
 {const k=Math.exp(-r*1.1);B.v.x*=k;B.v.z*=k;B.w.y*=k;u.onda.t=Math.max(u.onda.t||0,8)}
 d.vm+=((d.miraM===1||K.KeyF?1:0)-d.vm)*(1-Math.exp(-r*7));
 if(!mobile&&!agg()&&d.pun){const f=x=>{const a=Math.abs(x);return a<.3?0:Math.sign(x)*Math.pow((a-.3)/.7,1.5)};d.yaw-=f(d.ret.x)*r*2.2;d.pit=clamp(d.pit+f(d.ret.y)*r*1.4,-1.35,1.35)}
 // nuoto a pelo d'acqua
 const sy=Math.sin(d.yaw),cy=Math.cos(d.yaw),av=(K.KeyW||K.ArrowUp?1:0)-(K.KeyS||K.ArrowDown?1:0)-J.y,la=(K.KeyD||K.ArrowRight?1:0)-(K.KeyA||K.ArrowLeft?1:0)+J.x,sale=d.usa>.02;want.set(sy*av-cy*la,0,cy*av+sy*la);{const l=want.length();if(l>1)want.divideScalar(l)}if(d.esce||sale)want.set(0,0,0);const R=d.ris;if(R?.f==='verso'){mond(P_.s*(P_.Xr+.60),P_.z,a1);want.set(a1.x-e.x,0,a1.z-e.z);const l=R.vic=want.length();want.multiplyScalar(R.t<R.bg?0:Math.min(1/l,2.2));const h=(B.hd||0)-P_.s*Math.PI/2-P_.s*P_.v*.42,a=Math.atan2(Math.sin(h-d.yaw),Math.cos(h-d.yaw));d.yaw+=a*(1-Math.exp(-r*1.5));d.pit+=(-.10-d.pit)*(1-Math.exp(-r*1.5))}const spr=d.spr=!!(K.ShiftLeft||K.ShiftRight)&&want.lengthSq()>.05;
 want.multiplyScalar(PINNE[d.lv.pinne]*.92*mol('sub')*(1-.28*clamp(d.sac/60,0,1))*(spr?1.85:1)*lerp(1,.5,d.vm));e.v.lerp(want,1-Math.exp(-r*1.8));e.x+=e.v.x*r;e.z+=e.v.z*r;
 loc(e.x,e.z,lG);{const R0=Math.hypot(lG.x,lG.z),Rm=FON.raggio-2;let m=R&&R.f!=='verso'?0:scafoG();if(R0>Rm){lG.x*=Rm/R0;lG.z*=Rm/R0;m=1;if(!(e.lo>d.t)){e.lo=d.t+8;say('Troppo lontano: la barca non ti vede più','',3)}}if(m){mond(lG.x,lG.z,a1);e.x=a1.x;e.z=a1.z}}
 // galleggia: segue l'onda con un po' di ritardo
 const w=e.w=waterAt(23);e.nx+=((waterAt(24)-w)/1.5-e.nx)*(1-Math.exp(-r*6));e.nz+=((waterAt(25)-w)/1.5-e.nz)*(1-Math.exp(-r*6));const sp=Math.hypot(e.v.x,e.v.z);e.q+=(sstep(.35,1.1,sp)-e.q)*(1-Math.exp(-r*4));
 {const yT=w-lerp(.03,.07,e.q)+.025*Math.sin(d.t*1.9);const q=smo(.9,2.2,e.t),k=lerp(17,60,q),c=lerp(4.6,10.5,q);e.vy+=((yT-e.y)*k-e.vy*c)*r;e.y=clamp(e.y+e.vy*r,yT-1.5,yT+.45)}
 d.p.set(lG.x,-.4,lG.z);
 // verso del corpo: dritto se sta fermo, disteso con la testa alta se nuota
 a1.set(sy*.14-e.nx*.35,1,cy*.14-e.nz*.35);if(sp>.05){a2.set(e.v.x/sp,0,e.v.z/sp);a2.y=.34+clamp(e.nx*a2.x+e.nz*a2.z,-.5,.5)*.8;a1.lerp(a2,e.q)}sG.dir.lerp(a1.normalize(),1-Math.exp(-r*4)).normalize();a2.set(-sy,0,-cy).lerp(SU3,e.q);sG.su.lerp(a2,1-Math.exp(-r*4)).normalize();
 sG.p.set(e.x,e.y,e.z);sG.v.set(e.v.x,e.vy*.4,e.v.z);const gui=R&&risale(r,w);if(!D||!D.em)return;if(!gui){sG.stato=sp>.35?'nuota':'fermo';sG.k=d.usa;sG.scatto=spr?1:0;sG.man=null;d.sa.passo(r,sG)}
 // schiuma, gocce, pinnate
 if(!gui){const q=e.t<.5?.3:0;/* la schiuma alza anche l'acqua: poca, se no copre la testa */G.schiuma?.(e.x-sG.dir.x*.3*e.q,e.z-sG.dir.z*.3*e.q,.45+.3*e.q+q,.012+.2*e.q*(spr?1.5:1)+q);if(e.q>.2){const x=e.x-sG.dir.x*1.35,z=e.z-sG.dir.z*1.35;G.schiuma?.(x,z,.45,.35*e.q);if((e.fr+=r*(spr?46:20)*e.q*(mobile?.45:1))>1){e.fr=0;emit(x+rnd(.25,-.25),w+.04,z+rnd(.25,-.25),rnd(.8,-.8)-e.v.x*.2,rnd(spr?3.4:2,.7),rnd(.8,-.8)-e.v.z*.2,rnd(.8,.35),Math.random()<.92?1.25:0)}}if(e.t<1.6&&Math.random()<r*(mobile?22:60)*(1-e.t/1.6)){const a=rnd(6.283);emit(e.x+Math.cos(a)*.2,e.y+rnd(.6,.1),e.z+Math.sin(a)*.2,Math.cos(a)*.3,-.2,Math.sin(a)*.3,.45,1.25)}}
 // segnasub
 boaS();
 // si respira col boccaglio: la bombola non cala, ma nemmeno si riempie
 d.asf=Math.max(0,d.asf-r*.6);if(d.vita<d.vitaM)d.vita=Math.min(d.vitaM,d.vita+r*.35*mol('cura'));d.rosso=Math.max(0,(d.rosso||0)-r*1.3);d.sc=Math.max(0,d.sc-r*2.2);d.sang=Math.max(0,d.sang-r*.02);
 // chi dava la caccia al sub non se n'e' andato
 if(e.cac&&!d.esce){e.ct+=r;if(!e.av&&e.ct>4){e.av=1;say(mobile?'Qualcosa gira sotto di te: sali a bordo o torna giù':'Qualcosa gira sotto di te: sali a bordo o torna giù con C','sos',4.5);SU.boa?.()}if(e.ct>14&&!sale)e.giu=2}
 // scaletta
 mond(...SCALA,a3);const ds=Math.hypot(e.x-a3.x,e.z-a3.z);d.vic=!d.esce&&!(u.fine>1)&&e.t>.5&&ds<3.1?{t:'su',s:.9,n:'Sali a bordo'}:null;if(d.vic&&K.KeyE){d.usa+=r/(d.vic.s*mol('mani'));if(d.usa>=1){d.usa=0;K.KeyE=0;$('sUs').classList.remove('giu');su()}}else d.usa=Math.max(0,d.usa-r*2);
 if(!e.giu&&!d.esce&&e.t>.9&&(K.KeyC||av>.5&&d.pit<-.66))e.giu=1;
 veloP(r);telaG();hudG(r)}
/* ── Le due manovre in superficie: giu' di schiena dal capo di banda, su per la scaletta. Le pose le fa manovre.js; qui stanno tempi, camera, spruzzi e suoni ── */
let MA=null,RES=null;const nM=()=>({t:0,w:0,L:MANV.nuovaPosa(),M:MANV.nuovaPosa(),E:null,T:null,vE:V3(),vT:V3(),st:{p:V3(),dir:V3(0,1,0),su:V3(0,0,1),v:V3(),stato:'fermo',k:0,tiro:null,mira:0,scatto:0,man:null}}),m1=V3(),m2=V3(),m3=V3(),m4=V3(),qC=new T.Quaternion(),cM={o:V3(),q:new T.Quaternion(),t:9};
const smo=sstep,mollaV=(o,v,y,w,r)=>{const n=r>.02?2:1,h=r/n;for(let i=0;i<n;i++)for(const a of['x','y','z']){v[a]=(v[a]+(y[a]-o[a])*w*w*h)/(1+2*w*h);o[a]+=v[a]*h}return o},manova=on=>{document.body.classList.toggle('manovra',!!on);if(on)$('sMa').innerHTML=mobile?'Tocca per saltare':'<b>E</b>salta'};
/* camera guidata: E e T_ in coordinate della barca. Parte da dov'era la camera di prima e ci arriva senza stacco */
function inquadra(m,E,T_,fov,w,r,stacco=.30){const por=innerWidth<innerHeight;if(por){m1.copy(E).sub(T_).multiplyScalar(1.22);E.copy(T_).add(m1)}if(!m.E){m.E=E.clone();m.T=T_.clone()}mollaV(m.E,m.vE,E,w,r);mollaV(m.T,m.vT,T_,w*1.7,r);MANV.nelMondo(camP.copy(m.E));MANV.nelMondo(camT.copy(m.T));/* le onde la alzano senza urtarla */camP.y+=.13*Math.log1p(Math.exp(Math.min(20,(Math.max(waterAt(21),waterAt(22)-.2)+stacco-camP.y)/.13)));camera.up.copy(SU3);fovT=por?fov*1.18:fov;
 if(cM.t>8)return;m1.copy(camera.position);qC.copy(camera.quaternion);camera.position.copy(camP);camera.lookAt(camT);if(cM.t<0){cM.o.copy(m1).sub(camP);giro(camera.quaternion,qC,cM.g);cM.v.copy(cVe[1]).sub(cVe[0]).divideScalar(cVe.dt).clampLength(0,9);giro(cVe.q0,cVe.q1,cM.w).divideScalar(cVe.dt).clampLength(0,2);cM.t=0}cM.t+=r;const t=cM.t,k=Math.exp(-2.5*t);cM.a.copy(cM.o).multiplyScalar(1+2.5*t).addScaledVector(cM.v,t).multiplyScalar(k);cM.b.copy(cM.g).multiplyScalar(1+2.5*t).addScaledVector(cM.w,t).multiplyScalar(k);const an=cM.b.length();if(t>1&&cM.a.length()<.002&&an<.0004){cM.t=9;return}const d=camP.distanceTo(camT);if(an>1e-6)camera.quaternion.multiply(qC.setFromAxisAngle(m1.copy(cM.b).divideScalar(an),an));camP.add(cM.a);camT.copy(camP).addScaledVector(m1.set(0,0,-1).applyQuaternion(camera.quaternion),d)}
/* tonfo: corona di gocce verso fuori, schizzi alti in mezzo e poca nebbia. Il tipo 1.25 sono gocce che si vedono anche da vicino */
const cVe=[V3(),V3()];Object.assign(cVe,{q0:new T.Quaternion(),q1:new T.Quaternion(),dt:1});Object.assign(cM,{g:V3(),v:V3(),w:V3(),a:V3(),b:V3()});
/* rotazione da a verso b come vettore, nello spazio di a */
const giro=(a,b,o)=>{qA2.copy(a).invert().multiply(b);const l=Math.hypot(qA2.x,qA2.y,qA2.z),s=qA2.w<0?-1:1;return o.set(qA2.x,qA2.y,qA2.z).multiplyScalar(l>1e-7?s*2*Math.atan2(l,Math.abs(qA2.w))/l:0)};
G.ogni.push(dt=>{cVe[0].copy(cVe[1]);cVe[1].copy(camera.position);cVe.q0.copy(cVe.q1);cVe.q1.copy(camera.quaternion);cVe.dt=Math.max(cVe.dn||.016,.004);cVe.dn=dt});
const spruzza=(p,q,k)=>{const n=Math.round((mobile?46:150)*k),y=waterAt(23)+.04;for(let i=0;i<n;i++){const a=rnd(6.283),g=i%4,c=(g?.30+.25*Math.random():.2*Math.random())*q,f=g?rnd(2.5,.8):rnd(.7,.1),u=(g?rnd(3.6,1.4):rnd(5.4,2.2))*Math.sqrt(k);emit(p.x+Math.cos(a)*c,y,p.z+Math.sin(a)*c,Math.cos(a)*f*k,u,Math.sin(a)*f*k,rnd(1.15,.55),i%23===7?0:1.25)}};
/* gocce che colano dalla muta e dalla bombola; k quanta acqua c'e' ancora addosso */
const cola=(sa,L,k,r)=>{let n=k*r*(mobile?26:70)+Math.random()*.999|0;while(n-->0){const q=Math.random();MANV.delCorpo(m4,L,...(q<.3?[rnd(.09,-.09),rnd(1.1,.95),-.25]:q<.6?[rnd(.22,-.22),rnd(.95,.8),rnd(.12,-.12)]:q<.8?[rnd(.3,-.3),rnd(1.2,1.05),rnd(.2,.0)]:[rnd(.1,-.1),1.42,.16]));MANV.nelMondo(m4);emit(m4.x,m4.y,m4.z,rnd(.12,-.12),rnd(0,-.5),rnd(.12,-.12),rnd(.9,.5),1.25)}};
function siede(sa,o){if(RES){RES.sa.via();RES.pi.forEach(q=>q.g.removeFromParent());RES=null}const P=MANV.prepara();MANV.scala(1);sopraB(1);const m=MA=Object.assign(nM(),{sa,P,u:U,f:'siede',tt:0,man0:o.arma===0?1:0,pronto:0,scalda:0,salta:0,sc:S.cam,p0:V3(),v:V3(),imp:0,sg:0});m.L.arma={p:[-.215,.97,.20],d:[.05,1,.02],w:1};m.L.aria=1;m.st.man=m.M;scene.add(sa.g);if(mobile&&typeof ordina==='function')ordina(sa.g);
 S.cam===0||S.cam===3||S.cam===4?cM.t=-1:cM.t=9;S.cam=0;G.cam=camI;G.shake=0;manova(1);if(U===m.u)zitto();ingresso(.001);return m}
function viaMA(){const m=MA;if(!m)return;MA=null;G.cam=null;S.cam=m.sc;manova(0);m.sa.g.visible=false}
/* di tre quarti dal mare: si vede il viso quando si gira, poi si scende con lui fino al pelo dell'acqua */
const camI=dt=>{const m=MA;if(!m)return;const r=Math.min(dt,.05),P=m.P,c=m.f==='tuffo'?smo(.05,TUF.c,m.tt):0,k=m.imp?smo(0,.3,m.tt-m.imp):0,y=lerp(P.Gs+.80,P.W+.62,c)-.35*k;inquadra(m,m2.set(P.s*(P.Xgs+2.55+.25*c),y,P.zs+P.v*(2.05-.25*c)),m3.copy(m.L.p).setY(lerp(m.L.p.y+.08,Math.max(m.L.p.y,P.W-.1),c)),lerp(37,46,c),c>0?5:3,r,.13)};
const TUF={c:.85};
function ingresso(r){const m=MA,{L,M,P,sa,st}=m;if(U!==m.u){m.no?.(0);return}m.t+=r;{const k=Math.exp(-r*1.1);B.v.x*=k;B.v.z*=k;B.w.y*=k;U.onda.t=Math.max(U.onda.t||0,8)}
 if(m.scalda>0&&D){m.scalda--;passo(.033,true,m.scalda>1);if(!m.scalda){D.p.set(-9,-3,0);D.v.set(0,0,0);D.t=0;D.emK=0;m.pronto=1}}
 boaS();const re=sa.respira||0;if(m.f==='siede'){const t=m.t,a=smo(.5,1.15,t)-1.9*smo(1.75,2.55,t)+.9*smo(2.75,3.25,t);m.sg=t<3.6?a:m.sg+(.45*Math.sin(t*.8)*smo(3.6,5,t)*(m.pronto?0:1)-m.sg)*(1-Math.exp(-r*2.5));const ms=smo(2.85,3.6,t);
  MANV.seduto(L,{gi:m.sg,re,ms:1,man0:m.man0});if(ms<1){const q=m.man0?1:0,h=L.h[q];Object.assign(HB,{testa:0});MANV.coscia(HB,q,1,re);if(ms<=0){copiaM(h,HB)}else mescM(h,HB,ms,sa,L,q)}
  if(m.pronto&&(m.salta||t>3.7&&Math.abs(m.sg)<.06)){if(m.salta){m.th=2.2;MANV.tuffo(L,MANV.TP+.28,m.man0);m.v.set(-P.s*0,-2.2,0);MANV.suMondo(L,M,B.p,B.q);return sotto1(m)}m.f='tuffo';m.tt=0;SU.respiro?.(.6)}}
 if(m.f==='tuffo'){m.tt+=r;m.th=MANV.tuffo(L,m.tt,m.man0)}
 L.w=1;MANV.suMondo(L,M,B.p,B.q);if(m.t<.01)m.p0.copy(M.p);m1.copy(M.p).sub(m.p0).divideScalar(Math.max(r,.004));if(m.f==='tuffo')m.v.lerp(m1,1-Math.exp(-r*30));else m.v.set(0,0,0);m.p0.copy(M.p);st.p.copy(M.p);st.v.copy(m.v);sa.passo(r,st);sa.g.visible=true;
 if(m.f==='tuffo'){let y=9;for(const q of[1.47,1.02]){MANV.nelMondo(MANV.delCorpo(m4,L,0,q,-.27));if(m4.y<y){y=m4.y;m3.copy(m4)}}const w=waterAt(23);
  if(!m.imp&&y<w+.02){m.imp=m.tt;spruzza(m3,1,1);G.schiuma?.(m3.x,m3.z,1.0,1.1);SU.salto?.(m3,95);vib(25);wet=1.2}if(m.imp){G.schiuma?.(M.p.x,M.p.z,.9,.7);if(Math.random()<r*30)spruzza(M.p,.8,.35);if(m.tt>m.imp+.27)return sotto1(m)}}}
/* mano dal ginocchio alla maschera: i due punti stanno in spazi diversi, si passa per quello del corpo */
const HB={p:V3(),f:V3(),k:V3(),c:[0,0,0],fu:0,gi:0,w:0,testa:0,corpo:0},copiaM=(h,b)=>{h.p.copy(b.p);h.f.copy(b.f);h.k.copy(b.k);for(let i=0;i<3;i++)h.c[i]=b.c[i];h.fu=b.fu;h.gi=b.gi;h.w=b.w;h.testa=b.testa;h.corpo=b.corpo},mescM=(h,b,k,sa,L,q)=>{const O=sa.O;if(h.testa){m1.copy(h.p);O.punto(h.p,'testa',m1.x,m1.y,m1.z);m1.copy(h.f);O.verso(h.f,'testa',m1.x,m1.y,m1.z);m1.copy(h.k);O.verso(h.k,'testa',m1.x,m1.y,m1.z);h.testa=0;h.corpo=1}const u=k;h.p.lerpVectors(b.p,m1.copy(h.p),u);h.p.z+=.10*Math.sin(Math.PI*u);m1.copy(h.f);m2.copy(h.k);h.f.copy(b.f);h.k.copy(b.k);MANV.volta(h.f,h.k,m1,m2,u);for(let i=0;i<3;i++)h.c[i]=lerp(b.c[i],h.c[i],u);h.fu=lerp(b.fu,h.fu,u);h.gi=lerp(b.gi,h.gi,u)};
/* il cambio di scena: si riparte sott'acqua dallo stesso punto, con la stessa camera e la stessa capriola, dentro la nuvola di bolle */
function sotto1(m){D.agg=agg()?1:0;const d=D,h=B.hd||0,M=m.M,w=waterAt(23),c=FON.cam,k=Math.cos(h),n=Math.sin(h);velo(-1);loc(M.p.x,M.p.z,lG);const cx=camera.position.clone(),cq=camera.quaternion.clone();
 d.p.set(lG.x,Math.min(-.35,M.p.y-w-.1),lG.z);const vx=m.v.x,vz=m.v.z;d.v.set((k*vx-n*vz)*.45,clamp(m.v.y*.62,-3,-1.6),(n*vx+k*vz)*.45);loc(cx.x,cx.z,lG);qA2.setFromAxisAngle(SU3,-h);cq.premultiply(qA2);m1.set(0,0,-1).applyQuaternion(cq);
 c.position.set(lG.x,Math.min(-.3,cx.y-w-.35),lG.z);c.quaternion.copy(cq);c.fov=camera.fov;d.yaw=Math.atan2(m1.x,m1.z);d.pit=-.16;d.vy=undefined;d.mL={x:0,v:0};d.mA={x:1,v:0};d.mY={x:0,v:0};d.vs.copy(d.v);d.rie=1;d.vm=0;d.miraM=0;
 const R0=TAU2-m.th;d.entra={t:0,R:R0,w0:m.salta?2.4:2.7,O:2.1,man0:m.man0,L:MANV.nuovaPosa(),M:MANV.nuovaPosa(),d:MANV.P().s};d.dir.set(0,1,0);d.s.primo=1;
 viaMA();m.sa.g.visible=false;camInit=0;d.em=null;document.body.classList.add('sotto');zitto();G.sott=passo;SU.sottAcqua?.(1);G.di('giu',d);for(let i=0;i<(mobile?2:4);i++){m1.copy(d.p);m1.y+=.25*i;FON.bolle(m1,mobile?24:60,2.6)}FON.spuma?.(d.p,1.6,1);SU.bolle?.(1.2);m.ok()}
const TAU2=Math.PI*2;
/* la seconda meta' della capriola, sott'acqua: da' le pose finche' il sub e' dritto, poi lascia */
function entraP(w){const e=D.entra;e.t+=w*(want.lengthSq()>.05||K.KeyE?1.5:1);const t=e.t,L=e.L;if(t>1.75){D.entra=null;stS.man=null;return}const th=TAU2+(-e.R+(e.w0-e.O*e.R)*t)*Math.exp(-e.O*t);MANV.gira(L.q,th);L.p.copy(D.p);const k=1-smo(.45,1.25,t),h=1-smo(.7,1.35,t);MANV.raccolto(L,k,e.man0);L.h[e.man0?1:0].w=h;L.sp.set([.14*k,0,0,.28*k,0,0,.18*k,0,0,.05*k,0,0]);L.te.set(0,-.2,1).applyQuaternion(L.q);L.aria=0;L.w=1-smo(.85,1.6,t);L.arma.w=k;L.arma.p=[-.215,.97,.20];L.arma.d=[.05,1,.02];MANV.suMondo(L,e.M,Z00,Q00);stS.man=e.M;
 if(t<1.15){const q=1-t/1.15;let n=w*(mobile?70:190)*q+Math.random()|0;if(n>0){MANV.delCorpo(m1,L,rnd(.25,-.25),rnd(1.5,.7),rnd(.1,-.3));FON.bolle(m1,Math.min(n,30),1.3+1.4*q)}if(Math.random()<w*9*q)FON.spuma?.(m1,.4,.55)}}
const Z00=V3(),Q00=new T.Quaternion();

/* ── Su per la scaletta ── */
const TPI=1.7,TSC=2.7;
function risali(){const d=D,e=d?.em;if(!e||d.ris||occupato)return;occupato=1;d.esce=1;d.usa=0;d.vic=null;d.miraM=0;d.ris=Object.assign(nM(),{f:'verso',tf:0,fi:0,pi:[],bg:e.t<.5?.7:0,pa:-1,umi:1});d.ris.L.arma={p:[-.165,1.02,-.155],d:[.02,1,-.06],w:1};manova(1)}
function viaRis(d){const R=d.ris;if(!R)return;d.ris=null;occupato=0;manova(0);if(!R.fatto)R.pi.forEach(q=>q.g.removeFromParent())}
/* la camera sta sul mare a poppavia della scaletta e sale con lui; per lo scavalco si alza sopra il capo di banda */
const camS_=dt=>{const d=D,R=d?.ris;if(!R)return;const r=Math.min(dt,.05),P=MANV.P(),L=R.L,a=R.f==='sale'?smo(0,.35,R.fi/P.n):R.f==='scavalca'||R.f==='seduto'?1:0,b=R.f==='scavalca'?smo(0,.7,R.tf/TSC):R.f==='seduto'?1:0;inquadra(R,m2.set(P.s*(P.Xr+lerp(lerp(1.70,1.95,a),1.45,b)),lerp(L.p.y+lerp(.62,.45,a),P.G+1.55,b),P.z-P.v*lerp(lerp(1.75,2.0,a),2.25,b)),m3.set(L.p.x+P.s*-.12,L.p.y+lerp(.10,-.10,b),L.p.z),lerp(46,48,a),3,r)};
function risale(r,w){const d=D,e=d.em,R=d.ris,{L,M}=R,P=MANV.P(),sa=d.sa;R.t+=r;R.tf+=r;let t=R.tf;const va=f=>{R.f=f;R.tf=t=0};
 if(R.salta&&!R.fatto){R.salta=0;if(R.f!=='verso'||R.t>.2){cM.t=9;R.E=null;sa.scalzo(2);R.w=1;R.pi.forEach(q=>q.f=2);while(R.pi.length<2)lascia(R,sa,R.pi.length?1:-1,1);va('seduto');sa.primo=1;R.saltato=1}}
 if(R.f==='verso'){if(R.vic<.30||R.t>7){va('presa');cM.t=-1;R.E=null;G.cam=camS_}else return false}
 const yw=MANV.pelo(e.x,e.z,w),y0=R.yw;R.yw=y0===undefined?yw:y0+(yw-y0)*(1-Math.exp(-r*7));if(y0!==undefined&&r>0)R.vw=(R.vw||0)+((R.yw-y0)/r-(R.vw||0))*(1-Math.exp(-r*5));
 // le onde alzano e abbassano: le mani cambiano piolo per tenere la testa fuori
 if(R.f==='presa'||R.f==='pinna'||R.f==='attesa'){const f=MANV.parte(R.yw);R.mi??=[0,1].map(()=>({a:f,b:f,u:1}));R.fs??=f;if(f>R.fs||f<R.fs-1)R.fs+=Math.sign(f-R.fs);R.fhm??={x:f,v:0};R.fh=smorza(R.fhm,R.fs,6,r);const o=R.mi;for(let q=0;q<2;q++){const m=o[q];if(m.u<1)m.u=Math.min(1,m.u+r/.38);else if(m.b!==R.fs&&o[1-q].u>=1){m.a=m.b;m.b+=Math.sign(R.fs-m.b);m.u=0}}}
 const ap={yw:R.yw,t:R.t,fs:R.fs,fh:R.fh,mi:R.mi};if(R.f==='presa'){MANV.appeso(L,ap);if(t>.9)va('pinna')}
 else if(R.f==='pinna'){const n=R.np|0,kp=t/TPI;MANV.appeso(L,{...ap,pi:n+1,kp:Math.min(1,kp)});if(kp>.40&&R.pi.length===n)lascia(R,sa,n?1:-1);if(kp>=1){R.np=n+1;va(n?'attesa':'pinna')}}
 // parte quando l'onda ha smesso di salire
 else if(R.f==='attesa'){MANV.appeso(L,ap);if(R.vw<.04&&R.mi.every(m=>m.u>=1)||t>2.2)va('monta')}
 else if(R.f==='monta'){MANV.appeso(L,{...ap,k:smo(0,1,t/.9)});if(t>.92)va('sale')}
 else if(R.f==='sale'){const N=P.n-P.f0;R.fi=Math.min(N+.999,R.fs+t/(P.pic?.62:.54));MANV.inScala(L,R.fi,{re:sa.respira||0});const i=Math.floor(R.fi+.28);if(i!==R.pa&&i>0&&i<=N){R.pa=i;MANV.nelMondo(m4.copy(L.p));SU.gradino?.(m4,.8)}if(R.fi>=N+.99)va('scavalca')}
 else if(R.f==='scavalca'){MANV.scavalca(L,clamp(t/TSC,0,1),{re:sa.respira||0});if(t>.42*TSC&&R.pa<90){R.pa=99;SU.gradino?.(MANV.nelMondo(m4.copy(L.p)),1)}if(t>TSC)va('seduto')}
 else{MANV.scavalca(L,1,{re:sa.respira||0});if(!R.fatto&&t>(R.saltato?.05:.8)){R.fatto=1;finito(d,R);return true}}
 R.w=Math.min(1,R.w+r/.95);L.w=smo(0,1,R.w);MANV.suMondo(L,M,B.p,B.q);R.umi=Math.max(0,R.umi-r*(L.p.y>R.yw+.5?.13:0));if(L.p.y>P.W-.1)cola(sa,L,R.umi*smo(P.W-.2,P.W+.5,L.p.y),r);
 if(R.f==='sale'&&L.p.y-1.2<P.W&&Math.random()<r*14){MANV.nelMondo(m4.set(L.p.x+rnd(.2,-.2),P.W,L.p.z+rnd(.2,-.2)));emit(m4.x,w+.04,m4.z,rnd(.7,-.7),rnd(1.5,.6),rnd(.7,-.7),rnd(.6,.3),1.25)}
 sG.man=M;sG.stato='fermo';sG.scatto=0;sG.k=0;if(L.w>=1)sG.p.copy(M.p);sG.v.set(0,0,0);sa.passo(r,sG);volaP(R,r,sa);if(L.w>.5){e.x+=(M.p.x-e.x)*(1-Math.exp(-r*6));e.z+=(M.p.z-e.z)*(1-Math.exp(-r*6))}return true}
/* la pinna si stacca dal piede restando in mano, poi vola in coperta. l -1 destra, 1 sinistra; f 0 in mano, 1 in volo, 2 posata */
function lascia(R,sa,l,giu=0){const P=MANV.P(),g=sa.pinna(l),q={g,l,f:giu?2:0,t:0,p:V3(),q:new T.Quaternion(),v:V3(),z:V3()};sa.scalzo(l<0?1:2);const o=P.Xi-(l<0?.62:.86),z=P.z-P.v*(l<0?.10:-.12);q.z.set(P.s*o,MANV.appoggio(o,z)+.045,z);q.qz=new T.Quaternion().setFromEuler(new T.Euler(0,l<0?.6:2.2,0));
 const b=l<0?'pieD':'pieS',m=l<0?'manD':'manS',O=sa.O,I=SBQ.dati().B;q.dq=O.mq[I[m]].clone().invert().multiply(O.mq[I[b]]);O.punto(m1,b,l*.175,.05,-.03);q.dp=m1.sub(O.mp[I[m]]).applyQuaternion(qC.copy(O.mq[I[m]]).invert()).clone();boat.add(g);R.pi.push(q);if(mobile&&typeof ordina==='function')ordina(g);if(giu){g.position.copy(q.z);g.quaternion.copy(q.qz)}else SU.gradino?.(MANV.nelMondo(m4.copy(R.L.p)),.4)}
function volaP(R,r,sa){const O=sa.O,I=SBQ.dati().B;for(const q of R.pi){const g=q.g;if(q.f===2){g.position.lerp(q.z,1-Math.exp(-r*18));g.quaternion.slerp(q.qz,1-Math.exp(-r*14));continue}if(q.f===0){const i=I[q.l<0?'manD':'manS'];m1.copy(q.dp).applyQuaternion(O.mq[i]).add(O.mp[i]);sa.M_(m1);MANV.inBarca(m1);qC.copy(sa.g.quaternion).multiply(O.mq[i]).multiply(q.dq).premultiply(qA2.copy(B.q).invert());if(q.t>0)q.v.lerp(m2.copy(m1).sub(g.position).divideScalar(Math.max(r,.004)),1-Math.exp(-r*20));g.position.copy(m1);g.quaternion.copy(qC);q.t+=r;if(R.f!=='pinna'||q.l<0&&(R.np|0)>0||R.tf/TPI>.69){q.f=1;q.t=0;const T_=.72;q.v.copy(q.z).sub(g.position).divideScalar(T_);q.v.y+=4.9*T_;}}
 else{q.t+=r;q.v.y-=9.8*r;g.position.addScaledVector(q.v,r);g.quaternion.slerp(q.qz,1-Math.exp(-r*3.2)).multiply(qC.setFromAxisAngle(m1.set(1,0,0),-r*5*Math.max(0,1-q.t/.72)));if(q.t>.72||g.position.y<q.z.y&&q.v.y<0){q.f=2;SU.gradino?.(MANV.nelMondo(m4.copy(q.z)),.7)}}}}
/* e' a bordo: resta seduto a riprendere fiato mentre la barca torna in mano a chi gioca */
function finito(d,R){const u=d.u,salto=R.saltato;RES={sa:d.sa,L:R.L,M:R.M,pi:R.pi,t:0,u,st:Object.assign(sG,{man:R.M})};d.sa=null;conta(d,0);viaRis(d);fuori();if(!salto)camInit=1;thrS(0);bilancio(d,0)}
G.ogni.push(dt=>{const r=Math.min(dt,.05);if(MA)ingresso(r);const q=RES;if(!q||D)return;q.t+=r;const P=MANV.P(),vis=q.t<2.5||(()=>{m1.copy(q.M.p);const d=m1.distanceTo(camera.position);if(d>45)return 0;m1.project(camera);return m1.z<1&&Math.abs(m1.x)<1.25&&Math.abs(m1.y)<1.35})();
 if(U!==q.u||modo!=='uscita'||!vis&&q.t>3||P.pic!==PICC.on&&!!P.pic!==!!PICC.on){q.sa.via();q.pi.forEach(a=>a.g.removeFromParent());RES=null;MANV.scala(0);return}
 const L=q.L,k=smo(1.2,2.6,q.t),re=q.sa.respira||0;MANV.scavalca(L,1,{re});if(k>0){MANV.seduto(LR,{z:P.z,ms:0,re,cosce:1,gi:.5*Math.sin(q.t*.5)*smo(3,5,q.t)});riposo(L,LR,k,q.sa)}L.w=1;MANV.suMondo(L,q.M,B.p,B.q);q.st.p.copy(q.M.p);q.st.v.set(0,0,0);q.sa.passo(r,q.st);cola(q.sa,L,.35*Math.max(0,1-q.t/9),r);volaP(q,r,q.sa)});
const LR=MANV.nuovaPosa(),riposo=(L,Z,k,sa)=>{for(let q=0;q<2;q++){const h=L.h[q];/* dal montante al ginocchio, nello spazio del corpo */m1.copy(h.p).sub(L.p).applyQuaternion(qC.copy(L.q).invert());m1.y+=1.25;h.p.copy(m1);h.f.applyQuaternion(qC);h.k.applyQuaternion(qC);h.corpo=1;copiaM(HB,h);copiaM(h,Z.h[q]);mescM(h,HB,k,sa,L,q)}L.sp.set(Z.sp);L.te.copy(Z.te)};
/* camera bassa sull'acqua dietro al sub; tasto destro o Zoom avvicinano la costa */
function camG(dt){const d=D,e=d?.em;if(!e)return;const r=Math.min(dt,.05),z=d.vm,por=innerWidth<innerHeight;vista(r);e.yc=segue(e.yc,e.w0??e.w,e.w,4.5,r);e.w0=e.w;d.vs.lerp(e.v,1-Math.exp(-r*5));const al=lerp(.20,.78,smo(.15,1.7,e.t));let L=0;
 for(let i=0,b=lerp(2.9,1.35,z)*(por?1.2:1);i<8;i++,b*=.76){L=b;cG.set(e.x-d.vs.x*.075,e.yc+al,e.z-d.vs.z*.075).addScaledVector(cR,lerp(.62,.75,z)*(por?.5:1)).addScaledVector(cF,-b);loc(cG.x,cG.z,lG);if(!(Math.abs(lG.x)<3.75&&lG.z>-11.6&&lG.z<9.8&&scafoG()))break}
 if(!e.mL){e.mL={x:L,v:0};e.mY={x:0,v:0};camera.fov=0}smorza(e.mL,L,L<e.mL.x?18:4,r);cG.addScaledVector(cF,L-e.mL.x);{const y=Math.max(0,Math.max(waterAt(21),waterAt(22)-.25)+lerp(.14,.42,smo(.15,1.7,e.t))-cG.y);smorza(e.mY,y,y>e.mY.x?20:6,r);cG.y+=e.mY.x}
 camP.copy(cG);camT.copy(cG).addScaledVector(cF,40);camera.up.set(0,1,0).addScaledVector(cR,calm?0:clamp(e.nx*cR.x+e.nz*cR.z,-.4,.4)*.2);fovT=lerp(por?76:62,por?34:20,z);if(!camera.fov)camera.fov=fovT}
const pG=(p,o)=>{o.copy(p).project(camera);const v=o.z<1&&o.z>-1;o.x=(o.x*.5+.5)*cW;o.y=(.5-o.y*.5)*cH;return v};
function telaG(){const g=g2,d=D;if(!d)return;if(!cW)misuraT();g.setTransform(cK,0,0,cK,0,0);g.clearRect(0,0,cW,cH);sporca=1;if(vl.su&&vl.k<.6)return;g.lineCap=g.lineJoin='round';g.textAlign='center';g.textBaseline='middle';if(d.ris)return;mond(...SCALA,a3);a3.y=B.p.y+1.3;const ds=Math.hypot(d.em.x-a3.x,d.em.z-a3.z),v=pG(a3,s1);
 if(d.vic){const x=v?clamp(s1.x,120,cW-120):cW/2,y=v?clamp(s1.y,110,cH-170):cH*.5;g.font='600 17px "Barlow Condensed",sans-serif';scr(g,d.vic.n,x,y-24,'#fff');g.lineWidth=4;g.strokeStyle='rgba(10,20,24,.7)';g.beginPath();g.arc(x,y,15,0,6.2832);g.stroke();g.strokeStyle='#7fe9e4';g.beginPath();g.arc(x,y,15,-1.5708,-1.5708+6.2832*d.usa);g.stroke();if(!mobile){g.font='600 15px "Barlow Condensed",sans-serif';scr(g,'E',x,y+1,'#fff')}}
 else if(d.vm<.3){let x=s1.x,y=s1.y-26;if(!v||x<60||x>cW-60){a2.copy(a3).applyMatrix4(camera.matrixWorldInverse);x=a2.x>0?cW-70:70;y=cH*.45}y=clamp(y,cH*.2,cH*.62);g.globalAlpha=.9;g.font='600 15px "Barlow Condensed",sans-serif';scr(g,'Scaletta '+Math.round(ds)+' m',x,y-14,'#fff');g.fillStyle='#fff';g.beginPath();g.moveTo(x,y+7);g.lineTo(x+6,y-3);g.lineTo(x-6,y-3);g.fill();g.globalAlpha=1}}
let huG=0;function hudG(r){if((huG-=r)>0)return;huG=.1;const d=D;if(!d)return;const k=d.o2/d.o2M,o=$('sO2'),v=$('sVi');o.style.setProperty('--k',k);o.classList.toggle('male',k<.3);tx('sOt',Math.ceil(d.o2)+' s');v.style.setProperty('--k',Math.max(0,d.vita/d.vitaM));v.classList.toggle('male',d.vita<35);tx('sPr','0 m');$('sPr').classList.remove('male');tx('sMx','respiri col boccaglio');tx('sTm',MARE(cur));$('sMi').setAttribute('aria-pressed',!!d.miraM);tx('sUt','Sali');$('sUs').classList.toggle('ora',!!d.vic)}
G.su('entra',()=>{if(D)fuori()});

/* ── Camera: sopra la spalla destra, piu' vicina quando si mira, dietro all'asta nel tiro buono ── */
const smorza=(o,y,w,r)=>{const n=r>.02?2:1,h=r/n;for(let i=0;i<n;i++){o.v=(o.v+(y-o.x)*w*w*h)/(1+2*w*h);o.x+=o.v*h}return o.x},
/* insegue un valore che si muove: il ritardo non dipende dalla durata dei fotogrammi, quindi con tempi irregolari non trema */
 segue=(x,y0,y1,k,r)=>{const E=Math.exp(-k*r);return y1+(x-y0)*E-(y1-y0)*(1-E)/(k*r||1)};
/* direzione dello sguardo, appena smussata: cF, cR, cU */
function vista(r){if(D.vy===undefined){D.vy=D.vy0=D.yaw;D.vp=D.vp0=D.pit}D.vy=segue(D.vy,D.vy0,D.yaw,30,r);D.vp=segue(D.vp,D.vp0,D.pit,30,r);D.vy0=D.yaw;D.vp0=D.pit;cF.set(Math.sin(D.vy)*Math.cos(D.vp),Math.sin(D.vp),Math.cos(D.vy)*Math.cos(D.vp));cR.crossVectors(cF,SU3).normalize();cU.crossVectors(cR,cF);camD2.copy(cF)}
const camD2=V3(0,0,1),cF=V3(),cR=V3(),cU=V3(),cA=V3();
function camera2(r,w){const c=FON.cam;cF.set(Math.sin(D.yaw)*Math.cos(D.pit),Math.sin(D.pit),Math.cos(D.yaw)*Math.cos(D.pit));cR.crossVectors(cF,SU3).normalize();cU.crossVectors(cR,cF);const m=sstep(0,1,D.vm),por=innerWidth<innerHeight;
 if(D.cine){const q=D.cine;q.t+=r;const a=D.asta,o=a?a.p:q.o;if(o){(q.o??=V3()).copy(o)}const f=q.f;if(!q.fine){a1.copy(q.o).addScaledVector(a?a.d:cF,-.95);a2.crossVectors(a?a.d:cF,SU3).normalize();cA.copy(a1).addScaledVector(a2,.32*q.lat).addScaledVector(SU3,.13);c.position.lerp(cA,1-Math.exp(-r*13));a3.copy(q.o).addScaledVector(a?a.d:cF,3)}
  else{q.fine+=r;a2.crossVectors(f.dir,SU3).normalize().multiplyScalar(q.lat);cA.copy(q.o).addScaledVector(a2,1.1+f.L*.32).addScaledVector(f.dir,.5+f.L*.18).addScaledVector(SU3,.35+f.L*.05);FON.spingi(cA,.3);c.position.lerp(cA,1-Math.exp(-r*4.5));a3.copy(q.o)}
  c.up.copy(SU3);q.tg??=c.position.clone().addScaledVector(camD2,a3.distanceTo(c.position));q.tg.lerp(a3,1-Math.exp(-r*12));c.lookAt(q.tg);c.fov+=(46-c.fov)*(1-Math.exp(-r*8));if(q.fine>(f.pr.hp<=0&&f.F.r>=2?1.5:.85)||q.t>3){D.cine=null;D.rie=1}}
 else{vista(r);const back=lerp(2.75,1.5,m)*(por?1.25:1),dx=lerp(.62,.68,m)*(por?.55:1),up=lerp(.42,.36,m);D.vs.lerp(D.v,1-Math.exp(-r*5));a4.copy(D.p).addScaledVector(D.vs,-.075); // il perno resta un filo indietro quando si accelera
  a2.set(0,0,0).addScaledVector(cR,dx).addScaledVector(cU,up);{const q=a2.length(),t=FON.tocca(D.p,a2.multiplyScalar(1/q),q+.25),k=t>0?Math.max(.05,t-.25)/q:1;smorza(D.mA,k,k<D.mA.x?20:6,r);a1.copy(a4).addScaledVector(a2,q*D.mA.x)}
  const g=FON.tocca(a1,a2.copy(cF).negate(),back+.35),l=g>0?Math.max(.45,g-.3):back;if(!D.mL.x)D.mL.x=l;smorza(D.mL,l,l<D.mL.x?26:5.5,r);D.camL=D.mL.x;cA.copy(a1).addScaledVector(cF,-D.camL);
  {const y=Math.max(0,fondoA(cA.x,cA.y,cA.z)+.28-cA.y);smorza(D.mY,y,y>D.mY.x?24:7,r);cA.y+=D.mY.x}{const q=(-.28-cA.y)/.3;cA.y=-.28-.3*(q>30?q:Math.log(1+Math.exp(q)))} // sotto il pelo dell'acqua ci arriva piano
  c.up.copy(SU3).addScaledVector(cR,clamp(D.vs.dot(cR)*.018,-.05,.05));
  if(D.rie){D.rO.copy(c.position).sub(cA);D.rQ.copy(c.quaternion)}c.position.copy(cA);a3.copy(cA).add(camD2);c.lookAt(a3);
  if(D.rie){D.rQ.premultiply(qA2.copy(c.quaternion).invert());D.rT=0;D.rie=0}if(D.rT!==undefined){D.rT+=r;const k=Math.exp(-6*D.rT)*(1+6*D.rT);if(k<.002)D.rT=undefined;else{c.position.addScaledVector(D.rO,k);c.quaternion.multiply(qA2.identity().slerp(D.rQ,k))}}
  const s=calm?0:D.sc*.09;c.position.x+=s*Math.sin(time*37);c.position.y+=s*Math.sin(time*43+1);D.camD=D.camL;const f=lerp(por?74:64,por?52:42,m)+(D.spr?5:0);c.fov+=(f-c.fov)*(1-Math.exp(-r*8))}
 c.aspect=W/H;c.updateProjectionMatrix();c.updateMatrixWorld(true)}

/* il corpo gira verso dove si vuole andare: rotta e pendenza separate, cosi' non si ribalta ne' passando dritto in su ne' tornando indietro. L'inerzia la mette il corpo stesso (sub.js) */
const vA=V3();
function assetto(w,la){const vM=Math.max(1,PINNE[D.lv.pinne]);vA.copy(D.v).divideScalar(vM);if(!(D.presa||D.stato==='sviene'))vA.addScaledVector(want,.55/vM);const m=vA.length(),mo=sstep(.10,.42,m)*(1-sstep(.15,.5,D.vm)),ch=Math.max(.05,Math.hypot(cF.x,cF.z)),fx=cF.x/ch,fz=cF.z/ch;
 const hx=vA.x*mo+fx*(1.02-mo*.86),hz=vA.z*mo+fz*(1.02-mo*.86),h=Math.hypot(hx,hz)<.02?D.yaw:Math.atan2(hx,hz),e0=Math.atan2(cF.y*.6+.35,ch),e1=Math.atan2(vA.y,Math.hypot(vA.x,vA.z)),e=lerp(e0,e1,mo),b=D.ban=(D.ban||0)+(clamp(la*.30,-.35,.35)*mo-(D.ban||0))*(1-Math.exp(-w*4));
 const s=Math.sin(h),c=Math.cos(h),ce=Math.cos(e),se=Math.sin(e);D.dir.set(s*ce,se,c*ce);D.su.set(-s*se-c*b,ce,-c*se+s*b).normalize()}

/* ── Un fotogramma ── */
const stS={p:null,dir:null,su:null,v:null,stato:'nuota',k:0,tiro:null,mira:0},want=V3();
function passo(dt,sync,muto){if(!D)return;const r=Math.min(dt,.05),u=D.u;D.t+=r;
 // tempo rallentato mentre si mira, finche' dura la concentrazione
 const mir=(D.miraM||K.KeyF||K.MouseR)&&D.strum==='fiocina'&&!D.presa&&D.stato!=='sviene'&&D.stato!=='colpito'?1:0;D.vm+=(mir-D.vm)*(1-Math.exp(-r*10));let pr=0;for(const f of D.f)if(f.pr.hp>0&&f.p.distanceTo(D.p)<ARMI[D.lv.arma][2]+f.L+5){a1.copy(f.p).sub(D.p).normalize();if(a1.dot(camD2)>.35)pr=1}
 const len=mir&&pr&&D.conc>0&&!D.scar;D.conc=clamp(D.conc+(len?-r/(4.2*mol('conc')):r/7.5),0,1);if(D.conc<=0)D.scar=1;if(D.scar&&D.conc>.35)D.scar=0;const sl=D.cine?(D.cine.fine?.16:.13):len?.24:1;if((sl<.5)!==!!D.eraL){D.eraL=sl<.5;SU.rallenta?.(D.eraL?1:0)}D.slow+=(sl-D.slow)*(1-Math.exp(-r*(sl<D.slow?14:7)));const w=r*D.slow;time-=dt-w;uT.value=time;
 // di sopra il tempo passa e la tempesta cresce
 {const z=u.z;u.t+=w*.5;const k=sstep(.15*z.T,z.T,u.t);u.sT=lerp(.13,z.max,k);cur=S.storm=u.sT;FON.meteo?.(sstep(.15,.9,cur));if(cur>.6){D.risc=(D.risc||0)+w;if(D.risc>9){D.risc=0;danno(1.6);if(U!==u||u.fine>1)return;say('La barca di sopra prende botte: risali','male',2.6);SU.boa?.()}}if(S.bolt&&cur>.4&&(D.lamT-=w)<0){D.lamT=rnd(14,5);FON.lampo?.()}}
 if(msgT>0&&(msgT-=r)<=0){msgP=0;$('msg').classList.remove('on')}
 // mirino libero: verso il bordo la vista gira
 if(!mobile&&!agg()&&D.pun&&!D.cine){const f=x=>{const a=Math.abs(x),z=D.vm>.5?.5:.22;return a<z?0:Math.sign(x)*Math.pow((a-z)/(1-z),1.5)};D.yaw-=f(D.ret.x)*r*lerp(2.6,1.5,D.vm);D.pit=clamp(D.pit+f(D.ret.y)*r*lerp(1.7,1,D.vm),-1.35,1.35)}
 cF.set(Math.sin(D.yaw)*Math.cos(D.pit),Math.sin(D.pit),Math.cos(D.yaw)*Math.cos(D.pit));cR.crossVectors(cF,SU3).normalize();
 if(mobile&&D.cal&&D.vm>.5&&D.cal.d<cH*.2){const k=(L_.id===null?3.2:1.3)*r;D.yaw-=clamp(D.cal.x,-.12,.12)*k;D.pit+=clamp(D.cal.y,-.12,.12)*k}
 // nuoto
 const av=(K.KeyW||K.ArrowUp?1:0)-(K.KeyS||K.ArrowDown?1:0)-J.y,la=(K.KeyD||K.ArrowRight?1:0)-(K.KeyA||K.ArrowLeft?1:0)+J.x,al=(K.Space?1:0)-(K.KeyC?1:0),fer=D.stato==='sviene'||D.presa||D.entra&&D.entra.t<.85;
 want.set(0,0,0);if(!fer){want.addScaledVector(cF,av).addScaledVector(cR,la);want.y+=al*.85;const l=want.length();if(l>1)want.divideScalar(l)}const spr=D.spr=!!(K.ShiftLeft||K.ShiftRight)&&want.lengthSq()>.05&&D.vm<.5&&!fer&&D.o2>0,vM=PINNE[D.lv.pinne]*mol('sub')*(1-.28*clamp(D.sac/60,0,1))*(spr?2.05:1)*lerp(1,.45,D.vm);
 D.v.lerp(want.multiplyScalar(vM),1-Math.exp(-w*(spr?3:1.9)));if(D.stato==='sviene')D.v.set(0,1.5,0);D.p.addScaledVector(D.v,w);if(D.presa){D.presa.b.bocca(a1);D.p.lerp(a1.addScaledVector(D.presa.dir,.5),1-Math.exp(-w*4));D.lot=Math.max(0,D.lot-r*.16);if((D.stT=(D.stT||0)-w)<0){D.stT=1.1;D.vita-=D.presa.F.dan/7*(1-.13*D.lv.muta);D.o2-=3;D.rosso=.7;D.sc=.5;if(D.vita<=0)sviene('Non ce la fai: ti tirano su')}}
 D.emK=D.p.y>-1&&want.y>.25&&!fer&&!D.cine&&D.stato!=='colpito'&&!D.esce&&D.t-(D.emT??-9)>1.3?(D.emK||0)+r:0;if(D.emK>.1)D.emV=1;{const y=D.entra?lerp(-.3,-.85,smo(0,1.2,D.entra.t)):-.85;if(D.p.y>y)D.p.y=y}const n=FON.spingi(D.p,.42);if(n){const k=D.v.dot(n);if(k<0)D.v.addScaledVector(n,-k)}{const q0=FON.quota(D.p.x,D.p.z),q1=fondoA(D.p.x,D.p.y,D.p.z),q=q1+(q1<q0?.32:.45);if(D.p.y<q){D.p.y=q;if(D.v.y<0)D.v.y=0;if(D.v.length()>1.2&&Math.random()<w*6)FON.sabbia(a1.copy(D.p).setY(q-.35),.5)}const R0=Math.hypot(D.p.x,D.p.z);if(R0>FON.raggio){D.p.x*=FON.raggio/R0;D.p.z*=FON.raggio/R0}}FON.scosta?.(D.p,D.v);
 // verso del corpo
 assetto(w,la);if(D.entra)entraP(w);{const l=D.v.length();stS.sale=(1-D.vm)*smo(.62,.9,l>.2?D.v.y/l:0)*smo(.3,.7,D.v.y)*(spr?0:1)*(fer?0:1);stS.vetta=smo(-7,-3,D.p.y)}
 // aria, profondita', freddo
 grotte2(w,r);
 D.prof=-D.p.y;D.maxP=Math.max(D.maxP,D.prof);const lim=MUTA[D.lv.muta],giuT=D.prof>lim;if(!D.esce&&!D.aria)D.o2=Math.max(0,D.o2-w*(1+D.prof/95)*(spr?2.3:1)*(giuT?2.2:1)*mol('ossigeno')*[.85,1,1.15][PG.dif??1]);EQP.sotto(D,w);if(giuT&&D.stato!=='sviene'){D.vita-=w*1.6;if(!(D.gT>D.t)){D.gT=D.t+7;say(`Troppo profondo per questa muta: regge ${lim} metri`,'male',3)}if(D.vita<=0)sviene('La pressione ti ha vinto')}else if(D.vita<D.vitaM&&D.stato!=='colpito')D.vita=Math.min(D.vitaM,D.vita+w*.35*mol('cura'));
 if(D.o2<=0&&!D.obolo&&haR('obolo')){D.obolo=1;D.o2=60;say("L'Obolo di Caronte ti ridà un minuto",'bene',3)}
 if(D.o2<=0&&D.stato!=='sviene'){D.asf+=w/11;if(D.asf>=1)sviene('Aria finita')}else D.asf=Math.max(0,D.asf-w*.4);{const k=D.o2/D.o2M,a=k<=0?3:k<.12?2:k<.3?1:0;if(a!==D.al){D.al=a;if(a)say(['','Aria al 30%: pensa a risalire','Aria quasi finita: risali subito','Aria finita! Su, su, su!'][a],a>1?'male':'sos',3);SU.allarmeO2?.(a)}if(a>1&&(D.cuT=(D.cuT||0)-r)<0){D.cuT=a>2?.55:.85;SU.cuore?.(a>2?1:.6)}}
 D.rosso=Math.max(0,(D.rosso||0)-r*1.3);D.sc=Math.max(0,D.sc-r*2.2);
 // respiro: un ciclo ogni quattro secondi, piu' corto se si fatica
 D.resT=(D.resT??1)-w*(spr?2:1)*(D.al>1?1.7:1);if(D.resT<0&&D.o2>0&&D.stato!=='sviene'){D.resT=3.8;SU.respiro?.(spr?1:D.al>1?.8:.25);D.boc=.9}if(D.boc>0){D.boc-=w;if(Math.random()<w*26){D.s.erogatore?.(a1);FON.bolle(a1,2,.5)}}
 // uso
 const vi=D.vic=vicina();if(vi&&!vi.no&&K.KeyE){if(D.usT!==vi.t+(vi.i??vi.f?.id??''))D.usa=0;D.usT=vi.t+(vi.i??vi.f?.id??'');D.usa+=w/(vi.s*mol('mani'));if(D.usa>=1){D.usa=0;K.KeyE=0;$('sUs').classList.remove('giu');if(vi.t==='pesce')raccogli(vi.f);else if(vi.t==='cassa')apriCassa(vi);else{su();return}}}else D.usa=Math.max(0,D.usa-w*2);if(vi?.no&&K.KeyE&&!(D.noT>D.t)){D.noT=D.t+2;say('Palloni finiti: il pesce grosso resta qui','',2)}
 // bestie
 if((D.cacT-=w*(1+D.sang))<0&&D.f.filter(f=>f.F.ind==='caccia'&&f.pr.hp>0).length<(D.k===2?2:1)){D.cacT=rnd(95,55);if(D.f.length<(mobile?9:13)&&D.stato!=='sviene')cacciatore()}D.sang=Math.max(0,D.sang-w*.02);for(const f of[...D.f])if(D.f.includes(f))bestiaPasso(f,w,r);if(!D)return;if(D.osp)for(const q of D.osp)ospPasso(q,w);for(const b of D.bra)brancoPasso(b,w);if(!D.nomeR)nomeRel();palloni(w);astaPasso(w);lenzaPasso(w,r);if(D.ric&&(D.ric-=w)<=0){D.ric=0;D.colpi=D.lv.arma===4?2:1}
 {let t=0;for(const f of D.f)if(f.pr.hp>0&&f.F.dan>15)t=Math.max(t,f.st==='carica'||f.st==='mira'||f.st==='presa'?1:f.st==='ronda'?.55:0);D.ten+=(t-D.ten)*(1-Math.exp(-r*1.5));if((D.teT=(D.teT||0)-r)<0){D.teT=.3;SU.tensione?.(D.ten)}}
 // sub
 D.sk+=w;let s=D.stato;if(s==='spara'&&D.sk>.35||s==='colpito'&&D.sk>.8){D.stato=s='nuota';D.sk=0}if(s==='nuota'||s==='fermo'){s=D.usa>.02&&vi?(vi.t==='cassa'?'apre':'raccoglie'):D.ric?'ricarica':D.len?(D.tira?'strattona':'lenza'):D.v.length()>.3?'nuota':'fermo'}
 camera2(r,w);raggioMira(a1,a2);D.tir.copy(a1).addScaledVector(a2,12);stS.p=D.p;stS.dir=D.dir;stS.su=D.su;stS.v=D.v;stS.stato=s;stS.k=s==='ricarica'?1-D.ric/(D.ricT||1):s==='apre'||s==='raccoglie'?D.usa:clamp(D.sk/(s==='spara'?.35:.8),0,1);stS.tiro=D.tir;stS.mira=D.vm;stS.scatto=spr?1:0;D.s.passo(w,stS);D.s.g.visible=!(D.cine&&!D.cine.fine&&D.cine.t>.12)&&(D.camL??2)>.6;
 // torcia
 {const t=FON.torcia,on=D.luce??(D.k>0||D.buio>.5);if(t){t.on=on?1:0;t.liv=D.lv.torcia;D.s.torcia?.(t.p,t.d);t.d.copy(a2)}}
 FON.passo(w);if(!muto){FON.disegna();tela(r)}veloP(r);hud2(r);if(D.emV){D.emV=0;emergi()}}

/* ── Strumenti ── */
const cv2=$('sCan'),g2=cv2.getContext('2d');let cW=0,cH=0,cK=1,sporca=0;
function misuraT(){cK=Math.min(devicePixelRatio||1,1280/innerWidth,1.5);cW=innerWidth;cH=innerHeight;cv2.width=cW*cK|0;cv2.height=cH*cK|0}addEventListener('resize',()=>{cW=0});
const pj=(p,o)=>{o.copy(p).project(FON.cam);const v=o.z<1&&o.z>-1;o.x=(o.x*.5+.5)*cW;o.y=(.5-o.y*.5)*cH;return v},s1=V3(),s2=V3();
function tela(r){const g=g2;if(!D){if(sporca){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,cv2.width,cv2.height);sporca=0}return}if(!cW)misuraT();g.setTransform(cK,0,0,cK,0,0);g.clearRect(0,0,cW,cH);sporca=1;const m=D.vm,c=FON.cam,x0=cW/2+(agg()||mobile?0:D.ret.x*cW/2),y0=cH/2-(agg()||mobile?0:D.ret.y*cH/2);D.sopra=null;D.cal=null;
 g.lineCap=g.lineJoin='round';g.textAlign='center';g.textBaseline='middle';
 // punti deboli: si accendono mirando
 if(m>.05&&!D.cine){const foc=cH/2/Math.tan(c.fov*Math.PI/360),pt=[],eti=[];let so=null;
  for(const f of D.f){if(f.pr.hp<=0||!f.b.debole.length||f.d>ARMI[D.lv.arma][2]+f.L+6)continue;a1.copy(f.p).sub(c.position).normalize();if(a1.dot(camD2)<.5)continue;
   f.b.debole.forEach((q,i)=>{f.b.punto(i,a2);if(!pj(a2,s1))return;const dz=a2.distanceTo(c.position),R_=clamp(q.r*foc/dz,7,64);a3.copy(a2).sub(c.position).divideScalar(dz);const h=f.b.raggio(c.position,a3,dz+2),vis=!h||h.i===i||h.t>dz-q.r*1.6,do_=Math.hypot(s1.x-x0,s1.y-y0),o={f,i,q,x:s1.x,y:s1.y,R_,vis,do_};pt.push(o);if(vis&&do_<(D.cal?.d??1e9))D.cal={d:do_,x:(s1.x-x0)/foc,y:(y0-s1.y)/foc};if(vis&&do_<R_*1.1+4&&(!so||q.k>so.q.k))so=o})}
  D.sopra=so;const p=.5+.5*Math.sin(D.t*7);
  for(const o of pt){const{x,y,R_,q,vis}=o,f_=o===so;g.globalAlpha=m*(vis?so&&!f_?.55:1:.25);g.strokeStyle=f_?'#fff':'#ff6a3c';g.lineWidth=f_?3:2;g.setLineDash(vis?[]:[4,5]);g.beginPath();g.arc(x,y,R_*(f_?1:1.05+.08*p),0,6.2832);g.stroke();g.setLineDash([]);if(!vis)continue;
   const gr=g.createRadialGradient(x,y,R_*.2,x,y,R_);gr.addColorStop(0,'rgba(255,90,50,0)');gr.addColorStop(1,f_?'rgba(255,90,50,.42)':'rgba(255,90,50,.2)');g.fillStyle=gr;g.beginPath();g.arc(x,y,R_*.96,0,6.2832);g.fill();g.fillStyle=f_?'#fff':'#ffc9b5';g.beginPath();g.arc(x,y,2.2,0,6.2832);g.fill();
   if(f_||!so&&o.f.d<10&&R_>8){const sx=f_?(x>cW*.5?1:-1):o.i%2?1:-1,lx=x+sx*(R_+24);let ly=y-R_-14;for(const e of eti)if(Math.abs(e.x-lx)<120&&Math.abs(e.y-ly)<24)ly=e.y+(ly<e.y?-25:25);eti.push({x:lx,y:ly});g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=1.3;g.beginPath();g.moveTo(x+sx*R_*.75,y-R_*.75);g.lineTo(lx,ly);g.lineTo(lx+sx*16,ly);g.stroke();g.textAlign=sx>0?'left':'right';g.font=`600 ${f_?20:16}px "Barlow Condensed",sans-serif`;scr(g,q.n,lx+sx*21,ly-1,f_?'#fff':'#ffd9c9');if(f_){g.font='600 15px "Barlow Condensed",sans-serif';scr(g,'danno × '+String(q.k).replace('.',','),lx+sx*21,ly+18,'#ff9d7c')}g.textAlign='center'}}
  g.globalAlpha=1}
 // mirino
 if(!D.cine&&D.stato!=='sviene'){const so=D.sopra,R_=lerp(4,16,m),car=D.ric?1-D.ric/(D.ricT||1):D.colpi>0?1:0;g.globalAlpha=lerp(.65,1,m);g.strokeStyle=so?'#ff6a3c':'#eef6f5';g.lineWidth=2;if(m>.1){g.beginPath();g.arc(x0,y0,R_,-1.5708,-1.5708+6.2832*car);g.stroke();for(let i=0;i<4;i++){const a=i*1.5708;g.beginPath();g.moveTo(x0+Math.cos(a)*(R_+4),y0+Math.sin(a)*(R_+4));g.lineTo(x0+Math.cos(a)*(R_+11),y0+Math.sin(a)*(R_+11));g.stroke()}
   g.strokeStyle='#7fe9e4';g.lineWidth=3;g.globalAlpha=m*.9;g.beginPath();g.arc(x0,y0,R_+17,2.2,2.2+(6.2832-1.25)*D.conc);g.stroke()}g.globalAlpha=1;g.fillStyle=so?'#ff6a3c':'#fff';g.beginPath();g.arc(x0,y0,2,0,6.2832);g.fill()}
 // danni e scritte sul colpo
 for(const n of D.num){n.t+=r;if(n.t<0||!pj(n.p,s1))continue;const k=n.t/1.3,y=s1.y-46*sstep(0,1,k)-(n.v?26:0),a=1-sstep(.65,1,k),z=n.x?lerp(1.5,1,sstep(0,.12,n.t)):1;g.globalAlpha=a;g.font=`600 ${Math.round((n.w?26:20)*z)}px "Barlow Condensed",sans-serif`;if(n.x)scr(g,'−'+n.x,s1.x,y,n.w?'#ff7a4a':'#fff');g.font='600 19px "Barlow Condensed",sans-serif';if(n.w)scr(g,n.w,s1.x,y+(n.x?21:0),n.v===2?'#8ff0b8':n.v?'#7fe9e4':'#ffd76a');if(n.t<.22&&n.x){g.strokeStyle=n.w?'#ff6a3c':'#fff';g.lineWidth=3;const q=8+n.t*70;for(let i=0;i<4;i++){const b=.785+i*1.5708;g.beginPath();g.moveTo(s1.x+Math.cos(b)*q,s1.y+Math.sin(b)*q);g.lineTo(s1.x+Math.cos(b)*(q+11),s1.y+Math.sin(b)*(q+11));g.stroke()}}g.globalAlpha=1}D.num=D.num.filter(n=>n.t<1.3);
 // chi arriva alle spalle
 for(const f of D.f){if(f.pr.hp<=0||!['mira','carica','ronda'].includes(f.st)||!f.F.dan)continue;a1.copy(f.p).applyMatrix4(c.matrixWorldInverse);const den=pj(f.p,s1)&&s1.x>20&&s1.x<cW-20&&s1.y>20&&s1.y<cH-20&&a1.z<0,al_=f.st==='ronda'?.55:1,bl=f.st==='ronda'||Math.sin(D.t*16)>-.3;if(den){if(f.st!=='ronda'&&bl){g.strokeStyle='#ff4a2e';g.lineWidth=2.5;const q=clamp(f.L*220/Math.max(2,f.d),22,120);g.beginPath();g.arc(s1.x,s1.y,q,-.5,.5);g.moveTo(s1.x-q*Math.cos(.5),s1.y+q*Math.sin(.5));g.arc(s1.x,s1.y,q,2.64,3.64);g.stroke()}continue}const an=Math.atan2(-a1.y,a1.x),ex=cW*.5+Math.cos(an)*cW*.36,ey=cH*.5+Math.sin(an)*cH*.34;if(!bl)continue;g.save();g.translate(ex,ey);g.rotate(an);g.globalAlpha=al_;g.fillStyle=f.st==='ronda'?'#ffcf5c':'#ff4a2e';g.beginPath();g.moveTo(18,0);g.lineTo(-10,-15);g.lineTo(-4,0);g.lineTo(-10,15);g.fill();g.restore()}
 // barca di sopra
 {a1.copy(casaB());const d=a1.distanceTo(D.p),v=pj(a1,s1),re=v&&s1.x>40&&s1.x<cW-40&&s1.y>cH*.26&&s1.y<cH*.7;let x=s1.x,y=s1.y;if(!re){a2.copy(a1).applyMatrix4(c.matrixWorldInverse);const an=Math.atan2(-a2.y,a2.x);x=clamp(cW*.5+Math.cos(an)*cW*.44,70,cW-70);y=clamp(cH*.5+Math.sin(an)*cH*.40,cH*.26,cH*.62)}if(m<.3&&!D.cine){g.globalAlpha=D.al>0?1:.8;g.font='600 15px "Barlow Condensed",sans-serif';scr(g,'Barca '+Math.round(d)+' m',x,y+15,D.al>1&&Math.sin(D.t*9)>0?'#ff6a4d':'#fff');g.fillStyle='#fff';g.beginPath();g.moveTo(x,y-8);g.lineTo(x+7,y+3);g.lineTo(x-7,y+3);g.fill();g.globalAlpha=1}}
 // cosa si puo' fare qui
 if(D.vic&&!D.cine){const q=D.vic,p=q.f?q.f.p:q.c?q.c.p:a1.copy(casaB());if(pj(p,s1)){const x=clamp(s1.x,120,cW-120),y=clamp(s1.y-44,90,cH-160);g.font='600 17px "Barlow Condensed",sans-serif';scr(g,q.n,x,y-24,'#fff');g.lineWidth=4;g.strokeStyle='rgba(10,20,24,.7)';g.beginPath();g.arc(x,y,15,0,6.2832);g.stroke();g.strokeStyle='#7fe9e4';g.beginPath();g.arc(x,y,15,-1.5708,-1.5708+6.2832*D.usa);g.stroke();if(!mobile){g.font='600 15px "Barlow Condensed",sans-serif';scr(g,'E',x,y+1,'#fff')}}}
 // vista che si chiude: botte, asfissia, bordo della concentrazione
 const ve=clamp(D.asf*1.1+(D.stato==='sviene'?D.sk*.4:0),0,1),ro_=D.rosso*(calm?.35:.8)+(D.vita<30?.22+.12*Math.sin(D.t*5):0),ro=FON.resa?0:ro_;if(FON.resa){FON.resa.dan.value=clamp(ro_,0,1);FON.resa.mas.value=.5+.35*D.vm}if(ro>.02||ve>.02||m>.05){const q=g.createRadialGradient(cW/2,cH/2,cH*lerp(.42,.05,ve),cW/2,cH/2,Math.hypot(cW,cH)*.52);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,ve>.02?`rgba(2,6,9,${.96*Math.min(1,ve*2)})`:ro>.02?`rgba(150,16,6,${clamp(ro,0,.8)})`:`rgba(4,14,20,${.5*m})`);g.fillStyle=q;g.fillRect(0,0,cW,cH)}}
const scr=(g,t,x,y,c)=>{g.lineWidth=3.5;g.strokeStyle='rgba(4,12,16,.8)';g.strokeText(t,x,y);g.fillStyle=c;g.fillText(t,x,y)};
let hu=0;const AIUTI=mobile?['A sinistra nuoti, a destra guardi','Tieni d\'occhio l\'aria, in alto a sinistra','Tocca Mira: il tempo rallenta e vedi i punti deboli','Tocca Spara per tirare','Il pesce preso si raccoglie da vicino con Usa','Tieni Su fino in cima: esci con la testa e vedi la costa','Cerca le grotte: dentro c\'è un forziere e una sacca d\'aria','Risali alla barca prima che finisca l\'aria']:['W A S D nuoti, Spazio sali, C scendi, Maiusc scatto','Tieni d\'occhio l\'aria, in alto a sinistra','Tieni premuto il tasto destro: il tempo rallenta e vedi i punti deboli','Clic sinistro per tirare','Il pesce preso si raccoglie da vicino tenendo E','Tieni Spazio fino in cima: esci con la testa e vedi la costa','Cerca le grotte: dentro c\'è un forziere e una sacca d\'aria','Risali alla barca prima che finisca l\'aria'];
function hud2(r){if((hu-=r)>0)return;hu=.1;G.di('sotto',D);const k=D.o2/D.o2M,o=$('sO2'),v=$('sVi');o.style.setProperty('--k',k);o.classList.toggle('male',k<.3);tx('sOt',Math.ceil(D.o2/(1+D.prof/95))+' s');v.style.setProperty('--k',Math.max(0,D.vita/D.vitaM));v.classList.toggle('male',D.vita<35);tx('sPr',Math.round(D.prof)+' m');$('sPr').classList.toggle('male',D.prof>MUTA[D.lv.muta]-4);tx('sMx','muta '+MUTA[D.lv.muta]+' m');tx('sTm','Sopra: '+MARE(cur).toLowerCase());tx('sPa',D.pal+(D.pal===1?' pallone':' palloni'));tx('sSa',pesoT(D.sac||0).replace(/^1 g$/,'0 kg')+' in sacca');
 $('sMi').setAttribute('aria-pressed',!!D.miraM);tx('sUt',D.vic?.t==='cassa'?'Apri':D.vic?.t==='su'?'Sali':D.vic?.t==='pesce'?'Prendi':'Usa');$('sUs').classList.toggle('ora',!!D.vic&&!D.vic.no);tx('sSt',D.len?(D.len.s===2?'Ferra':D.len.s===3?'Tira':'Riavvolgi'):D.strum==='lenza'?'Lancia':D.presa?'Lotta':'Spara');
 // bersaglio: nome, rarita', vita
 let f=D.sopra?.f||D.presa||null;if(!f){let m=.94;for(const q of D.f)if(q.pr.hp>0&&q.d<Math.min(16,FON.vista*.8)+q.L*.5){a1.copy(q.p).sub(FON.cam.position).normalize();const c=a1.dot(camD2);if(c>m){m=c;f=q}}}const e=$('sBe');e.classList.toggle('on',!!f&&!D.cine);if(f){e.style.setProperty('--r',RAR[f.F.r].c);tx('sBn',nomeP(f.pr));tx('sBr',RAR[f.F.r].n+', '+pesoT(f.pr.kg));e.style.setProperty('--k',Math.max(0,f.pr.hp/f.pr.hp0))}
 {const n=D.len,e=$('sTe');e.hidden=!(n&&n.s===3);if(n)e.style.setProperty('--k',clamp(n.ten,0,1)),e.classList.toggle('male',n.ten>.75)}{const e=$('sLo');e.hidden=!D.presa;if(D.presa)e.style.setProperty('--k',clamp(D.lot,0,1))}
 if(D.aiuto>=0&&msgT<=0&&D.t>2+D.aiuto*7){if(D.aiuto<AIUTI.length)say(AIUTI[D.aiuto++],'',5.5);else D.aiuto=-1}}
/* prove: un'uscita finta gia' ferma sopra il punto */
const prova=async(k=0,tipo='secca',lv={},seme=7)=>{Object.assign(PG,lv);U={k,z:ZONE[k],t:20,sT:.2,hull:100,hold:0,ferite:0,spese:0,pe:{},big:{},prede:[],tes:[],pr:0,X:0,Z:300,dP:400,fine:0,net:{s:0},onda:{on:0},sos:{s:0},banchi:[],casse:[],r:Math.random,siti:[{x:B.p.x,z:B.p.z,tipo,seme,visto:1,rel:tipo==='relitto'?k:-1,fort:1.2}]};modo='uscita';started=true;$('intro').style.display='none';$('poster')?.remove();document.body.classList.remove('pre','inporto');document.body.classList.add('gioco');for(const p of['porto','esito','pausa'])$(p).hidden=true;cur=S.storm=cfg.mare??.2;occupato=0;B.spd=0;let f=0;const g=giu().then(()=>f=1);if(cfg.manual)while(!f){await attesa(2);if(MA&&!cfg.entrata){MA.salta=1;window.__sim.tick(.033)}}await g;if(D&&!cfg.entrata){D.entra=null;stS.man=null;D.rie=0;D.p.set(-8.4,-2.4,-4);D.v.set(-1.1,-2.6,.2);D.yaw=-Math.PI/2;D.pit=-.55;D.vy=undefined;D.s.primo=1}return!!D};
return{prova,ARMI,O2,MUTA,PINNE,giu,su,fuori,spara,bestia,cacciatore,K,D:()=>D,MA:()=>MA,RES:()=>RES,sitoQui,colpito,ferisci}})();
G.dev={...G.dev,ABI,BESTIE:typeof BESTIE==="undefined"?null:BESTIE};
