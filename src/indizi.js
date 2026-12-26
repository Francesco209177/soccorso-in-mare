/* ───────── Indizi: le cose che il mare restituisce prima delle persone ─────────
   Il salvagente lanciato dal peschereccio, i rottami dell'aereo: galleggiano alti e il vento li porta piu' in fretta di chi e' immerso fino al collo,
   quindi stanno sottovento a chi si cerca. Trovarne uno dice da che parte guardare e stringe la zona da battere (stringi, in gioco.js).
   Una chiamata li elenca in MIS.xxx.ind; ogni tipo ha il suo modello, fatto qui con pochi solidi. ───────── */
const IND=(()=>{const s={l:[]},v=V3(),pool={};let mat=null;
/* cuscino: una scatola con le facce che si gonfiano e i bordi che si assottigliano */
const cuscinoG=(w,h,d)=>{const g=new T.BoxGeometry(w,h,d,8,4,8),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i)/(w/2),y=p.getY(i)/(h/2),z=p.getZ(i)/(d/2),e=Math.max(Math.abs(x),Math.abs(z)),k=1-.62*e*e*e*e;p.setXYZ(i,p.getX(i)*(1-.05*y*y),p.getY(i)*k*(1+.25*(1-x*x)*(1-z*z)),p.getZ(i)*(1-.05*y*y))}g.computeVertexNormals();return g};
const TIPI={
 salvagente:{n:'Salvagente vuoto',d:[70,125],dr:.030,luce:[.92,.34,0],
  radio:'Il salvagente del peschereccio, vuoto. Un salvagente scarroccia più di un uomo: lui è rimasto sopravvento, fra qui e il punto di caduta.',
  geo:()=>nauPz([[new T.TorusGeometry(.30,.085,14,32),{r:[1.5708,0,0],p:[0,.02,0],c:'#e2521a'}],...[0,1,2,3].map(i=>[new T.TorusGeometry(.30,.089,12,6,.40),{r:[1.5708,0,i*1.5708+.585],p:[0,.02,0],c:'#eef0ea'}]),
   ...[0,1,2,3].map(i=>[new T.TorusGeometry(.115,.008,5,10,3.1416),{p:[Math.cos(i*1.5708)*.405,.015,-Math.sin(i*1.5708)*.405],r:[1.5708,0,-i*1.5708+1.5708],c:'#f1ead2'}]),
   [cyg(.006,.006,.50,5),{p:[.64,.0,0],r:[0,0,1.5708],c:'#f1ead2'}],[cyg(.046,.052,.24,12),{p:[.92,.06,0],c:'#e7b20a'}],[cyg(.052,.03,.05,12),{p:[.92,-.085,0],c:'#3a3f42'}],[new T.SphereGeometry(.036,10,8),{p:[.92,.20,0],c:'#fff3c4'}],[cyg(.03,.046,.03,12),{p:[.92,.185,0],c:'#2a2d30'}]])},
 cuscino:{n:'Cuscino dell\'aereo',d:[45,95],dr:.026,
  radio:'Rottami in acqua: un cuscino dell\'aereo. Il vento porta i rottami più in fretta delle persone: cercate sopravvento.',
  geo:()=>nauPz([[cuscinoG(.46,.13,.44),{p:[0,.02,0],c:'#e3b512'}],[bxg(.47,.012,.05),{p:[0,.085,.10],c:'#1c1f22'}],[bxg(.47,.012,.05),{p:[0,.085,-.10],c:'#1c1f22'}],[new T.TorusGeometry(.05,.008,5,10,3.1416),{p:[.235,.03,0],r:[0,1.5708,0],c:'#1c1f22'}]])},
 sacca:{n:'Sacca dell\'aereo',d:[95,165],dr:.023,
  radio:'Una sacca che galleggia: siamo sulla scia dei rottami. Risalite il vento, piano.',
  geo:()=>nauPz([[new T.CapsuleGeometry(.15,.42,6,14),{r:[0,0,1.5708],p:[0,.03,0],c:'#b3261e'}],[new T.TorusGeometry(.153,.012,5,18),{r:[0,1.5708,0],p:[.12,.03,0],c:'#2a2f33'}],[new T.TorusGeometry(.153,.012,5,18),{r:[0,1.5708,0],p:[-.12,.03,0],c:'#2a2f33'}],[new T.TorusGeometry(.09,.009,5,12,3.1416),{p:[0,.17,0],c:'#2a2f33'}],[bxg(.30,.006,.012),{p:[0,.182,0],c:'#c9ced1'}]])}};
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
return Object.assign(s,{zero,metti,TIPI})})();
G.dev={...G.dev,IND};
