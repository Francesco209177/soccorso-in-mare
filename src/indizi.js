/* ───────── Indizi: le cose che il mare restituisce prima delle persone ─────────
   Il salvagente lanciato dal peschereccio, i rottami dell'aereo: galleggiano alti e il vento li porta piu' in fretta di chi e' immerso fino al collo,
   quindi stanno sottovento a chi si cerca. Trovarne uno dice da che parte guardare e stringe la zona da battere (stringi, in gioco.js).
   Una chiamata li elenca in MIS.xxx.ind; ogni tipo ha il suo modello, fatto qui con pochi solidi. ───────── */
const IND=(()=>{const s={l:[]},v=V3(),pool={};let mat=null;
/* cuscino: una scatola con le facce che si gonfiano e i bordi che si assottigliano */
const cuscinoG=(w,h,d)=>{const g=new T.BoxGeometry(w,h,d,8,4,8),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i)/(w/2),y=p.getY(i)/(h/2),z=p.getZ(i)/(d/2),e=Math.max(Math.abs(x),Math.abs(z)),k=1-.62*e*e*e*e;p.setXYZ(i,p.getX(i)*(1-.05*y*y),p.getY(i)*k*(1+.25*(1-x*x)*(1-z*z)),p.getZ(i)*(1-.05*y*y))}g.computeVertexNormals();return g};
const TIPI={
 salvagente:{n:'Salvagente vuoto',d:[70,125],dr:.030,luce:[.92,.34,0],
  radio:'Il salvagente del peschereccio, vuoto. Un salvagente scarroccia più di una persona: chi cerchiamo è rimasto sopravvento, fra qui e il punto di caduta.',
  geo:()=>nauPz([[new T.TorusGeometry(.30,.085,14,32),{r:[1.5708,0,0],p:[0,.02,0],c:'#e2521a'}],...[0,1,2,3].map(i=>[new T.TorusGeometry(.30,.089,12,6,.40),{r:[1.5708,0,i*1.5708+.585],p:[0,.02,0],c:'#eef0ea'}]),
   ...[0,1,2,3].map(i=>[new T.TorusGeometry(.115,.008,5,10,3.1416),{p:[Math.cos(i*1.5708)*.405,.015,-Math.sin(i*1.5708)*.405],r:[1.5708,0,-i*1.5708+1.5708],c:'#f1ead2'}]),
   [cyg(.006,.006,.50,5),{p:[.64,.0,0],r:[0,0,1.5708],c:'#f1ead2'}],[cyg(.046,.052,.24,12),{p:[.92,.06,0],c:'#e7b20a'}],[cyg(.052,.03,.05,12),{p:[.92,-.085,0],c:'#3a3f42'}],[new T.SphereGeometry(.036,10,8),{p:[.92,.20,0],c:'#fff3c4'}],[cyg(.03,.046,.03,12),{p:[.92,.185,0],c:'#2a2d30'}]])},
 cuscino:{n:'Cuscino dell\'aereo',d:[45,95],dr:.026,
  radio:'Rottami in acqua: un cuscino dell\'aereo. Il vento porta i rottami più in fretta delle persone: cercate sopravvento.',
  geo:()=>nauPz([[cuscinoG(.46,.13,.44),{p:[0,.02,0],c:'#e3b512'}],[bxg(.47,.012,.05),{p:[0,.085,.10],c:'#1c1f22'}],[bxg(.47,.012,.05),{p:[0,.085,-.10],c:'#1c1f22'}],[new T.TorusGeometry(.05,.008,5,10,3.1416),{p:[.235,.03,0],r:[0,1.5708,0],c:'#1c1f22'}]])},
 sacca:{n:'Sacca dell\'aereo',d:[95,165],dr:.023,
  radio:'Una sacca che galleggia: siamo sulla scia dei rottami. Risalite il vento, piano.',
  geo:()=>nauPz([[new T.CapsuleGeometry(.15,.42,6,14),{r:[0,0,1.5708],p:[0,.03,0],c:'#b3261e'}],[new T.TorusGeometry(.153,.012,5,18),{r:[0,1.5708,0],p:[.12,.03,0],c:'#2a2f33'}],[new T.TorusGeometry(.153,.012,5,18),{r:[0,1.5708,0],p:[-.12,.03,0],c:'#2a2f33'}],[new T.TorusGeometry(.09,.009,5,12,3.1416),{p:[0,.17,0],c:'#2a2f33'}],[bxg(.30,.006,.012),{p:[0,.182,0],c:'#c9ced1'}]])},
 pagaia:{n:'Pagaia',d:[9,20],dr:.021,
  radio:'Una pagaia che galleggia. Va piano, quasi come una persona: chi cerchiamo è qui vicino, appena sopravvento.',
  geo:()=>nauPz([[cyg(.016,.016,1.86,8),{r:[0,0,1.5708],p:[0,.012,0],c:'#1d2023'}],[new T.SphereGeometry(1,14,8),{s:[.25,.012,.088],p:[1.10,.012,0],r:[.5,0,0],c:'#f2c21a'}],[new T.SphereGeometry(1,14,8),{s:[.25,.012,.088],p:[-1.10,.012,0],r:[-.55,0,0],c:'#f2c21a'}],
   [cyg(.022,.022,.05,8),{r:[0,0,1.5708],p:[.84,.012,0],c:'#c9ced1'}],[cyg(.022,.022,.05,8),{r:[0,0,1.5708],p:[-.84,.012,0],c:'#c9ced1'}],[new T.TorusGeometry(.05,.008,5,12),{r:[0,1.5708,0],p:[.62,.012,0],c:'#1d2023'}],[new T.TorusGeometry(.05,.008,5,12),{r:[0,1.5708,0],p:[-.62,.012,0],c:'#1d2023'}]])},
 stagna:{n:'Sacca stagna del kayak',d:[52,88],dr:.027,
  radio:'La sacca stagna del kayak, arancione. È leggera e corre col vento: chi cerchiamo è più indietro, sopravvento.',
  geo:()=>nauPz([[new T.CapsuleGeometry(.125,.30,6,14),{r:[0,0,1.5708],p:[0,.04,0],c:'#f07f10'}],[cyg(.045,.045,.23,10),{r:[1.5708,0,0],p:[.31,.06,0],c:'#1d2023'}],[bxg(.05,.03,.045),{p:[.31,.06,.13],c:'#c9ced1'}],[bxg(.05,.03,.045),{p:[.31,.06,-.13],c:'#c9ced1'}],
   [new T.TorusGeometry(.128,.010,5,18),{r:[0,1.5708,0],p:[-.02,.04,0],c:'#f3efe2'}],[new T.TorusGeometry(.07,.008,5,12,3.1416),{p:[.31,.10,0],r:[0,1.5708,0],c:'#1d2023'}]])},
 parabordo:{n:'Parabordo della barca',d:[22,46],dr:.027,
  radio:'Un parabordo della barca a vela. Siamo fra il rogo e loro: avanti sopravvento, piano.',
  geo:()=>nauPz([[new T.CapsuleGeometry(.105,.40,6,14),{r:[0,0,1.5708],p:[0,.035,0],c:'#f3f1e8'}],[cyg(.05,.085,.07,12),{r:[0,0,-1.5708],p:[.335,.035,0],c:'#1f4e8c'}],[cyg(.05,.085,.07,12),{r:[0,0,1.5708],p:[-.335,.035,0],c:'#1f4e8c'}],
   [new T.TorusGeometry(.03,.008,5,10),{p:[.39,.035,0],c:'#1f4e8c'}],[cyg(.007,.007,.62,5),{r:[0,.35,1.5708],p:[.70,.02,-.10],c:'#e9e2cc'}],[new T.TorusGeometry(.108,.006,5,18),{r:[0,1.5708,0],p:[.10,.035,0],c:'#1f4e8c'}]])},
 cassetta:{n:'Cassetta del pesce',d:[30,62],dr:.028,
  radio:'Una cassetta del pesce, di polistirolo. Viene dal peschereccio e il vento la porta lontano: loro sono sopravvento.',
  /* cassa di polistirolo: il coperchio appena spostato con la sua riga d'ombra, due reggette azzurre che girano tutto intorno, le prese sui fianchi corti, l'etichetta */
  geo:()=>nauPz([[bxg(.58,.22,.38),{p:[0,.03,0],c:'#f2f1ea'}],[bxg(.572,.014,.372),{p:[0,.146,0],c:'#7d7f78'}],[bxg(.61,.05,.41),{p:[.014,.177,.008],r:[0,.035,0],c:'#ecebe3'}],
   ...[-.17,.17].flatMap(x=>[[bxg(.034,.006,.43),{p:[x+.014,.205,.008],c:'#1f6fa8'}],[bxg(.034,.30,.006),{p:[x+.008,.055,.214],c:'#1f6fa8'}],[bxg(.034,.30,.006),{p:[x+.008,.055,-.200],c:'#1f6fa8'}]]),
   [bxg(.008,.045,.15),{p:[.291,.075,0],c:'#6f716b'}],[bxg(.008,.045,.15),{p:[-.291,.075,0],c:'#6f716b'}],[bxg(.15,.085,.006),{p:[0,.05,.1925],c:'#c2331f'}],[bxg(.11,.012,.007),{p:[0,.062,.193],c:'#f2f1ea'}]])},
 galleggianti:{n:'Galleggianti della rete',d:[58,105],dr:.024,
  radio:'I galleggianti di una rete, in fila. Il peschereccio è passato di qui: risalite il vento.',
  geo:()=>nauPz([[cyg(.008,.008,1.62,5),{r:[0,0,1.5708],p:[0,.0,0],c:'#3a4a38'}],...[-.74,-.38,0,.38,.74].map((x,i)=>[new T.SphereGeometry(1,12,8),{s:[.115,.07,.075],p:[x,.02,i%2?.035:-.03],r:[0,i*.5,0],c:i%2?'#f2c230':'#e8731a'}]),[cyg(.008,.008,.5,5),{r:[1.2,0,1.2],p:[.98,-.02,.14],c:'#3a4a38'}]])}};
function zero(){for(const q of s.l){q.c?.via();q.g.visible=false;if(q.lu)q.lu.visible=false}s.l.length=0}
/* mette in acqua gli indizi della chiamata, sottovento a dove sta davvero chi si cerca */
function metti(u){zero();const L=u.m_.ind;if(!L||!NAU)return;const w=uWind.value,wl=Math.hypot(w.x,w.z)||1,wx=w.x/wl,wz=w.z/wl;mat??=nauCol();
 for(const k of L){const t=TIPI[k];if(!t)continue;const o=pool[k]??=(()=>{const g=new T.Group(),m=new T.Mesh(t.geo(),mat);m.castShadow=true;m.layers.enable(1);g.add(m);return{g,lu:t.luce?MEZ.bagliore(0xffdf9a,1,scene):null}})();
  const c=CORPI.nuovo({g:o.g,L:.7,B:.7,dr:.08,bordo:.12,punti:[[0,0,1]],segue:0,deriva:0,c1:3.6});if(!c)continue;const d=rnd(t.d[1],t.d[0]),la=rnd(22,-22);c.metti(u.vx+wx*d-wz*la,u.vz+wz*d+wx*la,rnd(6.28));o.g.visible=true;
  const q={k,t,n:t.n,g:o.g,lu:o.lu,c,p:c.p,tr:0,f:rnd(1)};s.l.push(q);u.zona.ind.push(q)}}
function passo(dt){const u=U;if(!u||!s.l.length||dt<=0)return;const m=MZ.pos(),cp=camera.position;
 for(const q of s.l){const c=q.c;acquaV(waterAt(c.pt[0].s),v,q.t.dr);const k=Math.min(1,dt*2.4);c.v.x+=(v.x-c.v.x)*k;c.v.z+=(v.z-c.v.z)*k;const cd=cp.distanceTo(c.p);q.g.visible=cd<420;
  if(q.lu){const on=S.tod!=='day';q.lu.visible=on;if(on){q.g.updateMatrixWorld();q.lu.position.set(...q.t.luce).applyMatrix4(q.g.matrixWorld);const f=(time*.5+q.f)%1;q.lu.material.opacity=(f<.5?1:.06)*Math.min(1,.25+nkS*6)*Math.exp(-cd*uFog.value*.6);q.lu.scale.setScalar(.5+cd*.021)}}
  if(q.tr||u.fine)continue;const D=Math.hypot(m.x-c.p.x,m.z-c.p.z),eli=MZ.t==='eli';if(D>(eli?75:50)||eli&&ELI.h>95)continue;let ok=D<(eli?26:16);if(!ok){v.copy(c.p).project(camera);ok=v.z<1&&Math.abs(v.x)<.9&&Math.abs(v.y)<.9}
  if(ok){q.tr=1;const pr=!u.zona.ind.some(x=>x.tr&&x!==q);say(q.n+' in acqua','bene',3.4);nota(880,.09,.05);nota(1175,.12,.05,.11);radioDi(q.t.radio,eli?'Verricellista':'Vedetta');if(!u.visti)stringi(pr?.62:.5,pr?.55:.72);G.di('indizio',q)}}}
G.su('entra',zero);G.su('prepara',u=>{try{metti(u)}catch(e){console.warn(e)}});G.ogni.push(passo);
return Object.assign(s,{zero,metti,TIPI,frasi:()=>Object.values(TIPI).filter(t=>t.radio).map(t=>[t.radio,'Vedetta'])})})();
G.dev={...G.dev,IND};
