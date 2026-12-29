/* ───────── LEG: i mezzi leggeri, gommone «Sterna» G-02 e moto d'acqua «Guizzo» M-03 ─────────
   Si guidano con la fisica della barca del giocatore (physics in index.src.html) e i loro numeri: corti, plananti, saltano sull'onda.
   MZ.t resta 'ved' (una barca), MZ.pic dice quale: '' motovedetta, 'gom', 'moto'. Chi non e' in mare sta al suo posto in base:
   motovedetta e gommone ormeggiati al pontile (corpi galleggianti che non spariscono al cambio di scena), la moto d'acqua sulla pedana di cubi.
   Recupero a mano: ci si accosta piano, il soccorritore si sporge e lo tira a bordo. Fasi s.f: 0 niente, 1 pronto, 2 lo afferra, 3 lo issa, 4 lo sistema.
   Sul gommone i salvati siedono per terra nel pozzetto di prua con la coperta; sulla moto uno solo, disteso sulla barella galleggiante a rimorchio ───────── */
const LEG=(()=>{
const s={pronta:0,f:0,t:0,d:null,lato:1,g:1,pan:[],k:{},eq:[],fermi:{},pic:''},a1=V3(),a2=V3(),a3=V3(),a4=V3(),q1=new T.Quaternion(),q2=new T.Quaternion(),e1=new T.Euler(),ZERO=V3();let prP=null;
const KN=.52,SC=.50,POSTI={gom:[-35.6,16.4],moto:[-32.92,22.4]};   // KN: quanto sta dentro il tubolare chi si inginocchia. SC: quanto il soccorritore sta a poppavia del punto dove sale il naufrago (cosi' non si passano attraverso). POSTI, in misure della base: il gommone sta sul lato del mare, a prua della motovedetta; la moto aspetta ai piedi della pedana, con la prua allo scivolo (il canale fra pontile e diga e' un vicolo cieco largo quattro metri)
/* numeri di ogni mezzo. FB: galleggiamento e guida (stesse voci di FB0). Lo smorzamento c1, c2 e' alto apposta: uno scafo cosi' leggero, con la molla poco frenata, rimbalzava da un'onda all'altra e volava per metri; dm alto perche' i tubolari lo riportano su subito.
   zs: stazioni delle sonde da poppa a prua. Z: dove si recupera (mezza larghezza, z, mezza lunghezza, quanto fuori).
   hc: colore della carena vista attraverso l'acqua, sotto e sopra la linea. LU: i tre fari del motore (cercatore, lavoro, prua). Il fascio del cercatore del gommone parte dalla punta di prua e non dall'arco dove sta il proiettore: da la' avrebbe attraversato l'equipaggio, abbagliandolo.
   da: da dove si parte, gia' staccati dal pontile (misure della base). ur: punti dello scafo lungo la chiglia, mezza larghezza per gli ostacoli, margine dalla riva (shoreD tiene gia' 2,7 m di largo per la motovedetta: i piccoli possono andare piu' sotto) */
const CF={
 gom:{cap:3,ond:.45,wm:1.1,hw:1.36,zl:[-3.5,3.4],zs:[-3.1,-2.1,-1.05,0,1.05,2.05,2.9],Z:{x:1.07,z:1.05,l:.12,o:.30},hc:[.03,.034,.04,-.02,.34,.35,.36],T3:3.6,ra:12,ur:[[3.1,1,-1.2,-3.3],1.3,-.6],da:[-40.1,22.4],
  FB:{yb:.32,dm:1.8,dr:.42,dz:.34,c1:11,c2:12,ip:4.6,ir:1.5,sp:4.4,re:.0085,rl:.06,pl:1,sb:.07,ti:.60,tv:6,h1:1.25,h2:1.05,k1:.62,k2:.85,kd:.42,pr:.36,rm:.4,af:6,hc:2.4},
  LU:[{p:[0,.98,3.40],t:[0,0,40],i:5200,a:.17,d:420,lk:[.9660,.9925],c:0xe9f1ff},{p:[0,2.0,-3.0],t:[0,.3,.9],i:22,a:.92,d:14,lk:[.60,.97],c:0xfff0d8},{p:[0,.66,3.44],t:[0,-1.0,18],i:120,a:.52,d:60,lk:[.72,.98],c:0xfff0d8}]},
 moto:{cap:1,ond:.28,wm:.6,hw:.66,zl:[-3.75,1.75],zs:[-1.55,-1.05,-.52,0,.5,1.0,1.42],Z:{x:.53,z:-2.81,l:.25,o:.20},hc:[.16,.17,.18,-.02,.5,.5,.5],T3:2.8,ra:9,ur:[[1.5,0,-1.7,-3.6],.72,-1.2],da:[-36.5,27.0],
  FB:{yb:.21,dm:1.3,dr:.27,dz:.22,c1:12,c2:13,ip:1.25,ir:.40,sp:5.15,re:.0078,rl:.07,pl:1,sb:.12,ti:.75,tv:6,h1:1.05,h2:.80,k1:.62,k2:.85,kd:.34,pr:.17,rm:.3,af:6,hc:2.2},
  LU:[{p:[0,.64,1.36],t:[0,.2,40],i:3400,a:.20,d:300,lk:[.9550,.9900],c:0xe9f1ff},{p:[0,1.25,-1.4],t:[0,-.2,-2.9],i:12,a:.9,d:9,lk:[.60,.97],c:0xfff0d8},{p:[0,.62,1.38],t:[0,-1,14],i:150,a:.55,d:44,lk:[.72,.98],c:0xfff0d8}]}};
const mio_=()=>MZ.pic&&MZ.t==='ved'?s.k[MZ.pic]:null;
/* gommone: centro del tubolare (x, y) a quota z, lato sinistro */
function tubo(J,z){const L=J.tub,n=(L.length-1)>>1;let i=0;while(i<n-1&&L[i+1][2]<z)i++;const a=L[i],b=L[i+1],k=clamp((z-a[2])/((b[2]-a[2])||1),0,1);return[lerp(a[0],b[0],k),lerp(a[1],b[1],k)]}
const largo=(c,z)=>{if(c.k==='gom')return tubo(c.J,z)[0];const[kx,ky,kz,oy]=c.J.k,Y=(.05-oy)/ky;return kx*halfW(tAt(z/kz,Y),Y)};
/* sonde di galleggiamento sullo scafo montato (lo scafo del mare deve essere gia' il suo: scafoDi) */
function punti(c){const L=[];for(const z of c.cf.zs)for(const q of[-1,0,1]){const w=Math.max(.12,largo(c,z));L.push({l:V3(q*w*.86,-.3,z),k:Math.max(.10,w/c.cf.wm)*(q?1:1.15)})}const t=L.reduce((a,p)=>a+p.k,0);L.forEach(p=>p.k/=t);const cz=L.reduce((a,p)=>a+p.k*p.l.z,0);L.forEach(p=>p.r=p.l.clone().setZ(p.l.z-cz).setY(0));L.cz=cz;return L}
/* i numeri dello scafo nel motore: galleggiamento, maschera del mare, onda di prua (come VED.scafo) */
function vesti(c){const[kx,ky,kz,oy]=c.J.k,h=c.cf.hc;scafoDi(c.hul);Object.assign(FB,FB0,c.cf.FB);const P=punti(c);pts.forEach((p,i)=>{p.l.copy(P[i].l);p.r.copy(P[i].r);p.k=P[i].k});B.cz=P.cz;scaM.makeScale(1/kx,1/ky,1/kz).multiply(new T.Matrix4().makeTranslation(0,-oy,0));uScF.value.set(1/kx,-.2,1/kz,c.cf.ond);uHcA.value.set(h[0],h[1],h[2],(h[3]-oy)/ky);uHcB.value.set(h[4],h[5],h[6])}
const carica=()=>prP??=(async()=>{const[a,b]=await Promise.all([MEZ.carica('gommone'),MEZ.carica('motoacqua'),MEZ.attrezzi(),loadGente(),QUADRI.pronti()]);fai('gom',a);fai('moto',b);gente();s.pronta=1})().catch(e=>{prP=null;throw e});
function fai(k,D){const M=MEZ,J=D.J,g=new T.Group(),c=s.k[k]={k,D,J,g,cf:CF[k],bgA:{value:new T.Vector4(.08,.08,.08,.08)},bgB:{value:new T.Vector4(.03,.03,.03,.03)},bagn:{value:.3},fuori:new T.Color(0,0,0),cabL:new T.Color(),pz:[],vr:0,ti:1,el:0};
 c.hul=HUL.length;{const h=J.hu;HUL.push({b0:h[0],b1:h[1],be:h[2],wd:h[3],ps:h[4],e0:h[5],e1:h[6],pf:h[7],s1:h[8],se:h[9],sg:0,gt:.7,rt:0,zr:0,vm:1})}
 c.mat=M.mat(D,{},.10,{barca:{bgA:c.bgA,bgB:c.bgB,bagn:c.bagn,time:uT},cab:c.fuori});c.mm=M.mat(D,{},.10,{cab:c.fuori});
 c.pz.push(M.pz(D,'bar',c.mat,g));{const q=c.det=M.pz(D,'det',c.mm,g);q.castShadow=false;q.layers.disable(1)}{const d=M.pz(D,'dec',M.decM(QUADRI.tela(J.fe,1024,1)),g,{ombra:0});d.layers.disable(1);c.pz.push(d)}
 if(k==='gom'){c.mi=M.matI(D,c.cabL,{},.10);{const q=M.pz(D,'con',c.mi,g);q.castShadow=false;c.pz.push(q)}
  c.vol=M.gr(J.vol,g);{const[X,Y,Z]=J.avol.map(a=>V3(...a));c.voq=new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(X,Y,Z));c.vx=X;c.vy=Y}M.pz(D,'vol',c.mm,c.vol);c.man=M.gr(J.man,g);M.pz(D,'man',c.mm,c.man);
  c.vet=M.vetro({den:.30});{const v=M.pz(D,'vtr',c.vet,g,{ombra:0});v.renderOrder=2;v.layers.disable(1);c.pz.push(v)}c.ant=M.gr(J.ant,g);M.pz(D,'ant',c.mm,c.ant);c.far=M.gr(J.far,g);M.pz(D,'far',c.mm,c.far);
  c.mot=J.mot.map(p=>{const m=M.gr(p,g);M.pz(D,'mot',c.mm,m);const e=M.gr(J.eli,m);M.pz(D,'eli',c.mm,e);return{m,e}});
  c.orlo=[];for(let z=J.poppa+.05;z<J.prua-.25;z+=.42){const[x,y]=tubo(J,z);c.orlo.push([x,y,z])}
  c.lam=[M.bagliore(0x3a74ff,2.2,g,J.lamp)];c.fan=[[J.fan,0xfff0d8,.22],[[.34,1.2,.3],0xff2412,.16],[[-.34,1.2,.3],0x16ff5a,.16]].map(([p,co,r])=>{const q=M.bagliore(co,r,g,p);q.userData.r=r;return q});c.occ=M.bagliore(0xe9f1ff,1,g,[J.far[0],J.far[1],J.far[2]+.08])}
 else{c.man=M.gr(J.man,g);{const[X,Y,Z]=J.aman.map(a=>V3(...a));c.maq=new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(X,Y,Z));c.vx=X;c.vy=Y;c.vz=Z}M.pz(D,'man',c.mm,c.man);c.sli=M.gr(J.sli,g);M.pz(D,'sli',c.mm,c.sli);c.sa=0;
  c.lam=[M.bagliore(0x3a74ff,1.8,g,[J.lamp[0],J.lamp[1]+.05,J.lamp[2]])];c.fan=[[J.fan?.[0]||[.235,.72,.93],0xff2412,.14],[J.fan?.[1]||[-.235,.72,.93],0x16ff5a,.14]].map(([p,co,r])=>{const q=M.bagliore(co,r,g,p);q.userData.r=r;return q});c.occ=M.bagliore(0xe9f1ff,1,g,[J.far[0],J.far[1]+.02,J.far[2]+.06])}
 c.sch=M.schermi(J.sch,(gx,i,w,h)=>VED.schermo(gx,k==='gom'?[1,4,9][i]:8,w,h),g);return c}
/* due di equipaggio per tutti e due i mezzi: 0 governa, 1 recupera. Giubbotto giallo e casco come sulla motovedetta */
function gente(){if(!GENTE)return;
 s.eq=[0,1].map(i=>{const P=i?FIG.crea('mozzo',2):FIG.tuo('mozzo'),n=new Naufrago('mozzo',P);if(!i)FIG.mio(n,'mozzo');P.g.visible=false;n.i=i;n.st='s';n.sl=1;n.px=0;n.wk=0;return n})}
/* ── chi non si guida sta fermo al suo posto ── */
const orm=(k=MZ.pic)=>{const[X,Z]=PIAZ.porto(...POSTI[k]),m=k==='moto';return{x:X,z:Z,a:PIAZ.orm.a+(m?Math.PI:0),s:m?1:0}};   // s: un verso solo (la moto entra di prua)
const posto=k=>{const o=k==='ved'?PIAZ.orm:orm(k),w=HB(o.x,o.z);return[w.x,w.z,o.a]};
function ferma(k,g,o){if(s.fermi[k])return;const h=new T.Group();scene.add(h);h.add(g);g.position.set(0,o.y||0,0);g.quaternion.identity();const c=CORPI.nuovo({g:h,fisso:1,deriva:0,traverso:0,...o});if(!c){h.removeFromParent();return}const[x,z,a]=posto(k);c.metti(x,z,a);c.orm={x,z,a};s.fermi[k]=c}
function libera(k){const c=s.fermi[k];if(!c)return;s.fermi[k]=null;for(const m of c.g.children)if(m.userData.coperchio)m.geometry.dispose();c.via()}
const aBordo=g=>{boat.add(g);g.position.set(0,0,0);g.quaternion.identity()};
/* mette ogni mezzo dove deve stare: pic '' si guida la motovedetta (o si vola), 'gom', 'moto' */
function assetto(pic=''){if(!s.pronta||!PIAZ.pronta||!VED.pronta){s.pic='';return}s.pic=pic;const G_=s.k.gom,M_=s.k.moto;
 if(pic)ferma('ved',VED.g,{L:16.4,B:5.4,dr:1.12,bordo:1.4,segue:.3});else{libera('ved');if(VED.g.parent!==boat)aBordo(VED.g)}
 if(pic==='gom'){libera('gom');aBordo(G_.g)}else ferma('gom',G_.g,{L:6.8,B:2.5,dr:.42,bordo:.5,segue:.5,y:-.10,orlo:G_.orlo});
 if(pic==='moto')aBordo(M_.g);else{const p=PIAZ.J.moto[0];PIAZ.pon.add(M_.g);M_.g.position.set(p[0],p[1],p[2]);M_.g.quaternion.setFromAxisAngle(SU_,Math.PI)}
 for(const n of s.eq){const P=n.P;P.g.visible=false;n.st='s';n.sl=1;n.px=0;(pic?s.k[pic].g:G_.g).add(P.g);P.g.position.set(0,0,0);P.g.quaternion.identity();n.T.fill(0);n.nuovo=1}
 SNB.giri=pic==='moto'?1.75:pic==='gom'?1.4:1;SNB.scoppi=pic?.8:1;
 G_.ti=pic==='gom'?0:1;
 if(pic){
  const c=s.k[pic];vesti(c);
  const luci=pic==='moto'?c.cf.LU.map((l,i)=>i===1?l:{...l,p:c.J.far}):c.cf.LU;
  VED.fari(luci,boat);s.mira=null
 }}
function zero(){s.f=0;s.t=0;s.d=null;s.pan.length=0;s.avv=0;for(const n of s.eq){n.st='s';n.sl=1;n.px=0;n.nuovo=1;if(s.pic&&n.P.g.parent!==s.k[s.pic].g){s.k[s.pic].g.add(n.P.g);n.P.g.position.set(0,0,0);n.P.g.quaternion.identity()}}}
/* rientro (anche della motovedetta): abbastanza vicino al proprio posto e con gli ultimi metri liberi da pontile e mezzi fermi, cosi' l'ormeggio non passa attraverso niente. Coordinate del porto */
function arrivo(X,Z){const k=MZ.pic||'',o=k?orm(k):PIAZ.orm,r=k==='gom'?2.2:k?1.2:3.2,rp=k?CF[k].ur[1]+.2:2.6,dx=o.x-X,dz=o.z-Z,l=Math.hypot(dx,dz);if(l>(k?CF[k].ra:26))return false;for(let t=0,n=Math.min(l,8);t<=n;t+=.5){const x=X+dx/(l||1)*t,z=Z+dz/(l||1)*t;if(fermo(x,z)<r||PIAZ.riva(x,z)+2.72<rp)return false}return true}
/* i mezzi fermi sono ostacoli: distanza dal piu' vicino, in coordinate del porto */
function fermo(X,Z){if(!PIAZ.uv||!PIAZ.g.visible)return 99;const[u,v]=PIAZ.uv(X,Z);let d=99;if(s.fermi.ved)d=PIAZ.scat(u,v,-39.4,-34.4,-4.9,11.3);if(s.fermi.gom)d=Math.min(d,PIAZ.scat(u,v,POSTI.gom[0]-1.3,POSTI.gom[0]+1.3,POSTI.gom[1]-3.9,POSTI.gom[1]+3.4));return d}
/* ── il comando del giocatore ── */
const libero=()=>{const c=mio_();return c?s.pan.length<c.cf.cap:false};
const puo=()=>s.f===1&&!!s.d&&s.d.D_<2.6&&Math.abs(B.spd)<2.5&&libero()&&s.eq[1]?.st==='p';
function lancia(){if(!puo())return;s.f=2;s.t=0;s.co=0;s.g=s.lato;say(MZ.pic==='gom'?'Lo afferra: tieni fermo il gommone':'Lo afferra: tieni ferma la moto','sos',2.4)}
function perde(t){const d=s.d;if(d&&d.st==='acqua')d.tirato=null;s.f=1;s.t=0;if(t)say(t,'male',3)}
const W=(o,x,y,z)=>o.set(x,y,z).applyMatrix4(boat.matrixWorld);
function loc(d){const Z=mio_().cf.Z;a1.copy(d.c.p);boat.worldToLocal(a1);d.lx=a1.x;d.lz=a1.z;d.D_=Math.hypot(Math.max(0,Math.abs(a1.x)-Z.x),Math.max(0,Math.abs(a1.z-Z.z)-Z.l))}
/* ── pose ── */
/* disteso sulla schiena, testa verso -z della sua cornice */
function disteso(N,m,t){const h=N.g.gi.bacino.y/.94,Q=nauP_.base(N,0,0,0,0);Q.bacino(0,.02,-.22,1.5708-.06,0,0);N.T[3]=-1.5708+.05;Q.schiena(.06,0,.02*Math.sin(t*1.2),.06,0,0);N.T[13]=-.05;Q.piede('S',.10,.0,.70*h,.1,1,.2,.1,-1.15).piede('D',-.10,.0,.70*h,-.1,1,.2,-.1,-1.15);Q.mano('S',.09,.22,-.44,-.8,.1,.4,0,-1,0,.9,-.2,.1,.5,.5,.3).mano('D',-.10,.23,-.36,.8,.1,.4,0,-1,0,-.9,-.2,.1,.5,.5,.3);N.gu.set(0,3,-.4);N.soc=m<.15?1:.2}
/* seduto con le ginocchia alzate; l'origine e' al petto. k 0 gambe a penzoloni (sul tubolare), 1 raccolte. ma: le braccia, 0 alzate verso chi lo tira su, 1 mani appoggiate accanto ai fianchi, 2 strette al petto. hs: altezza del sedile, 0 = per terra */
function seduto(N,i,{k=1,ma=2,hs=0}={}){const Q=nauP_.base(N,0,0,0,0),t=time+i*3,tr=.006*Math.sin(t*23)*sstep(.3,.9,Math.sin(t*.8)*.5+.5),se=hs/.45;Q.bacino(tr,-.42,-.06*(1-se),lerp(.05,lerp(-.22,.02,se),k),0,0).schiena(.10+.04*se,0,0,.16,.05*Math.sin(t*.4),0);N.T[13]=.20;
 Q.piede('S',.14,lerp(-1.02,-.50-hs+N.an,k),lerp(.30,lerp(.50,.40,se),k),.2,1,.3,.12).piede('D',-.14,lerp(-1.05,-.50-hs+N.an,k),lerp(.28,lerp(.46,.36,se),k),-.2,1,.3,-.12);
 {const a=clamp(ma,0,1),b=clamp(ma-1,0,1),L3=(p,q,r)=>lerp(lerp(p,q,a),r,b);for(const[m,g]of[['S',1],['D',-1]]){const x=g*L3(.27,.31,.06),y=L3(.30,-.40,g>0?-.10:-.14),z=L3(-.06,.03,.265);
  if(ma>1.5)Q.mano(m,x,y,z,-g*.8,.2,.3,0,-.2,-1,g*.8,-.7,0,.9,.9,.5);else if(ma>.5)Q.mano(m,x,y,z,0,-.2,1,0,-1,0,g,-.2,-.4,.8,.8,.4);else Q.mano(m,x,y,z,g*.3,-1,.2,-g,0,0,g*.9,-.3,-.3,.5,.5,.3)}}N.gu.set(Math.sin(t*.3)*2,.2,4);N.soc=.15}
/* dal mare al pozzetto del gommone passando SOPRA il tubolare: il bacino segue la curva del tubo con la schiena verso chi tira, le gambe penzolano fuori, poi si raccolgono e passano di la'.
   Fermate nella sezione del gommone (X in fuori dal centro del tubo, Y in su, tubo di raggio .255): [u, bacino X Y, quanto si appoggia indietro, caviglie X Y, punte dei piedi in giu'] */
const SCAV=[[.14,.47,-.76,0,.50,-1.58,.8],[.28,.44,-.36,.10,.47,-1.17,.8],[.40,.37,.06,.28,.44,-.76,.7],[.50,.17,.335,.32,.44,-.38,.55],[.58,.0,.372,.20,.45,-.09,.35],[.665,-.10,.355,.44,.46,.16,.15],[.74,-.23,.27,.60,.30,.45,.05],[.82,-.42,.08,.58,.02,.47,.0],[.90,-.66,-.13,.36,-.25,.24,.0],[1,-.92,-.235,0,-.36,-.23,0]];
/* passa per tutte le fermate senza angoli (Hermite, tangenti dai vicini, ferma ai due capi) */
function filo(K,u,o){let i=0;const n=K.length;u=clamp(u,K[0][0],K[n-1][0]);while(i<n-2&&u>K[i+1][0])i++;const A=K[i],B=K[i+1],Z=K[i-1],C=K[i+2],h=B[0]-A[0],t=(u-A[0])/h,t2=t*t,t3=t2*t;for(let j=1;j<A.length;j++){const a=Z?(B[j]-Z[j])/(B[0]-Z[0]):0,b=C?(C[j]-A[j])/(C[0]-A[0]):0;o[j-1]=(2*t3-3*t2+1)*A[j]+(t3-2*t2+t)*h*a+(3*t2-2*t3)*B[j]+(t3-t2)*h*b}return o}
const F_=[];function scavalca(N,u,g,J,z){const[bx,by,th,fx,fy,pu]=filo(SCAV,u,F_),[xt,yc]=tubo(J,z),c=Math.cos(th),s_=Math.sin(th),h=N.g.gi.bacino.y/.94,X=bx-.42*s_+.06*c,Y=by+.42*c+.06*s_,dx=fx-X,dy=fy-Y,lz=dx*c+dy*s_,ly=-dx*s_+dy*c;
 N.P.g.position.set(g*(xt+X),yc+Y,z);N.P.g.quaternion.setFromAxisAngle(SU_,g*Math.PI/2).multiply(q2.setFromAxisAngle(a4.set(1,0,0),-th));
 seduto(N,0,{k:sstep(.62,1,u),ma:sstep(.30,.50,u)+sstep(.70,.97,u)});const Q=nauP_.base(N,0,0,0,0),e=sstep(.90,1,u),y=lerp(ly+N.an*.4,-.50+N.an,e),l=lerp(.11,.14,sstep(.3,.6,u));Q.piede('S',l,y,lz,.2,1,.35,.12,pu).piede('D',-l,y,lz,-.2,1,.35,-.12,pu)}
/* chi governa il gommone: a cavalcioni del sedile, sinistra sul volante, destra sulla manetta */
function timoneG(c,n,dt){const J=c.J,sd=J.sed[0],py=J.pav,h=sd[1]-py,bo=B.slam||0,sp=Math.abs(B.spd),Q=nauP_.base(n,sd[0],py,sd[2],0),rl=clamp(-B.rud*sp*.012,-.16,.16),al=.05*bo+.03*sstep(8,16,sp);
 Q.bacino(0,h+.095+al,.05,.24,0,rl).schiena(.13,0,-rl*.5,.16,0,-rl*.5);n.T[13]=-.16;Q.piede('S',.27,n.an,.16,.6,.3,1,.3).piede('D',-.27,n.an,.16,-.6,.3,1,-.3);
 const f=.40-c.vr*.55,X=c.vx,Y=c.vy,x=J.vol[0]+(X.x*Math.cos(f)+Y.x*Math.sin(f))*.165-sd[0],y=J.vol[1]+(X.y*Math.cos(f)+Y.y*Math.sin(f))*.165-py,z=J.vol[2]+(X.z*Math.cos(f)+Y.z*Math.sin(f))*.165-sd[2];Q.mano('S',x,y,z-.01,-.5,.55,.65,-.25,-.55,.8,1,-.6,-.3,1.3,1.3,.7);
 const a=c.man.rotation.x;Q.mano('D',J.man[0]-sd[0],J.man[1]+.150*Math.cos(a)-py+.02,J.man[2]+.150*Math.sin(a)-sd[2]-.01,.15,.15,1,0,-1,.1,-1,-.5,-.4,1.3,1.3,.7);n.gu.set(-B.rud*6,py+1.5,sd[2]+14);n.om=8;n.omM=10}
/* chi governa la moto: in sella, mani sulle manopole */
function timoneM(c,n,dt){const J=c.J,sd=J.sella,bo=B.slam||0,sp=Math.abs(B.spd),Q=nauP_.base(n,0,0,sd[2],0),rl=clamp(-B.rud*sp*.02,-.28,.28),su=.06*bo+.05*sstep(9,17,sp);
 Q.bacino(-rl*.12,sd[1]+.095+su,.04,.30,0,rl).schiena(.16,0,-rl*.5,.20,0,-rl*.4);n.T[13]=-.26;Q.piede('S',.275,.335,.36,.5,.4,1,.2).piede('D',-.275,.335,.36,-.5,.4,1,-.2);
 const th=-c.vr*.26;for(const[m,k]of[['S',1],['D',-1]]){const lx=k*.31,lz=-.032,x=lx*Math.cos(th)+lz*Math.sin(th),z=-lx*Math.sin(th)+lz*Math.cos(th),y=.006;Q.mano(m,J.man[0]+c.vx.x*x+c.vy.x*y+c.vz.x*z-k*.01,J.man[1]+c.vx.y*x+c.vy.y*y+c.vz.y*z+.012,J.man[2]+c.vx.z*x+c.vy.z*y+c.vz.z*z-sd[2],-k*.9,.1,.4,0,-.9,.4,k,-.7,-.5,1.45,1.45,.8)}n.gu.set(-B.rud*5,sd[1]+.9,sd[2]+12);n.om=8;n.omM=10}
/* il soccorritore in navigazione: sul gommone seduto sul tubolare di sinistra accanto alla console, sulla moto in sella dietro */
const SEDE=c=>[tubo(c.J,.15)[0]-.50,.15];
function sedutoG(c,n){const J=c.J,z=.15,[xt,yc]=tubo(J,z),yt=yc+J.rt-J.pav,bo=B.slam||0,Q=nauP_.base(n,xt-.06,J.pav,z,-Math.PI/2);Q.bacino(0,yt+.07+.03*bo,-.02,.16,0,0).schiena(.10,0,0,.12,0,0);n.T[13]=-.08;
 Q.piede('S',.16,n.an,.42,.2,.8,1,.15).piede('D',-.16,n.an,.44,-.2,.8,1,-.15);Q.mano('D',-.36,yt+.025,-.03,-.3,-.3,-1,0,-1,0,-.6,-.2,-.6,1.1,1.1,.6).mano('S',.17,yt+.04,.36,-.2,-.3,1,0,-1,.2,.9,-.3,-.2,.6,.6,.3);n.gu.set(-2,yt+.9,6);n.om=7;n.omM=9}
function sedutoM(c,n){const J=c.J,sd=J.sella,bo=B.slam||0,z=sd[2]-.50,Q=nauP_.base(n,0,0,z,0);Q.bacino(0,sd[1]+.085+.05*bo,0,.20,0,0).schiena(.12,0,0,.14,0,0);n.T[13]=-.14;Q.piede('S',.285,.335,.20,.5,.4,1,.2).piede('D',-.285,.335,.20,-.5,.4,1,-.2);Q.mano('S',.17,sd[1]+.36,.40,-.5,-.1,1,-1,0,.1,1,-.5,-.2,1.2,1.2,.6).mano('D',-.17,sd[1]+.36,.40,.5,-.1,1,1,0,.1,-1,-.5,-.2,1.2,1.2,.6);n.gu.set(0,sd[1]+.9,z+9);n.om=7;n.omM=9}
/* in ginocchio, sporto fuori bordo: u 0 pronto con le mani sul bordo, 1 giu' verso l'acqua. M: i due punti da afferrare (nella cornice del mezzo). yt: altezza del bordo, hp del bacino, p0 quanto e' gia' chino */
function ginocchio(n,x,y,z,w,u,M,yt=.52,hp=.54,p0=.42){const Q=nauP_.base(n,x,y,z,w),t=time;Q.bacino(0,hp,.10,p0+(1.28-p0)*u*.62,0,0).schiena(.16+.20*u,0,.02*Math.sin(t*1.4),.18+.22*u,0,0);n.T[13]=-.30-.25*u;Q.piede('S',.14,.07,-.14,.15,-.5,1,.1,1.3).piede('D',-.14,.07,-.14,-.15,-.5,1,-.1,1.3);
 if(M){const c=Math.cos(w),s_=Math.sin(w),i=M[0].x*c-M[0].z*s_>=M[1].x*c-M[1].z*s_?0:1,Q2=nauP_.base(n,0,0,0,0);Q2.mano('S',M[i].x,M[i].y,M[i].z,s_*.5,-.8,c*.5,c,0,-s_,c,.3,-s_,1.4,1.4,.8).mano('D',M[1-i].x,M[1-i].y,M[1-i].z,s_*.5,-.8,c*.5,-c,0,s_,-c,.3,s_,1.4,1.4,.8)}
 else Q.mano('S',.24,yt+.03,.50,0,-.2,1,0,-1,0,1,-.2,-.4,.8,.8,.4).mano('D',-.24,yt+.03,.50,0,-.2,1,0,-1,0,-1,-.2,-.4,.8,.8,.4);n.om=6;n.omM=8}
/* seduto sui talloni accanto a chi ha salvato, una mano sul tubolare */
function accanto(c,n){const J=c.J,g=n.sl,[,yc]=tubo(J,n.pos.z),yt=yc+J.rt-J.pav,bo=B.slam||0;n.w+=wrapA(-g*.5-n.w)*.1;const Q=nauP_.base(n,n.pos.x,J.pav,n.pos.z,n.w);Q.bacino(0,.31+.03*bo,-.04,.14,0,0).schiena(.10,0,0,.10,0,0);n.T[13]=.05;Q.piede('S',.13,.07,-.20,.2,-.3,1,.1,1.4).piede('D',-.13,.07,-.20,-.2,-.3,1,-.1,1.4);
 Q.mano(g>0?'D':'S',-g*.15,.37,.16,0,-.3,1,0,-1,.2,-g,-.3,-.4,.5,.5,.3);nauP_.base(n,n.pos.x,J.pav,n.pos.z,0).mano(g>0?'S':'D',g*(KN-.10),yt+.025,.14,g*.6,-.3,.5,0,-1,0,g*.3,-.2,-1,1.1,1.1,.6);n.gu.set(0,J.pav+.7,2.1);n.om=6;n.omM=8}
/* camminare nel gommone: segue i punti sul pagliolo */
function va_(c,n,dt,v){const q=n.pas[n.ip];if(!q)return true;const o=n.pos,dx=q[0]-o.x,dz=q[1]-o.z,l=Math.hypot(dx,dz);if(l<.08){n.ip++;return n.ip>=n.pas.length}const st=Math.min(l,v*dt);o.x+=dx/l*st;o.z+=dz/l*st;o.y=c.J.pav;n.w+=wrapA(Math.atan2(dx,dz)-n.w)*(1-Math.exp(-dt*7));n.fa+=st/(.55*n.g.gi.bacino.y/.94)*Math.PI;andatura(n,.8,.5);n.om=7;n.omM=9;return false}
const vaiA=(n,P,poi)=>{n.st='v';n.pas=P;n.ip=0;n.poi=poi};
/* dove lo si afferra, nella cornice del mezzo: le due spalle; k 1 ascella e schiena dalla parte di chi tira, quando ormai si appoggia indietro (cosi' il braccio non gli passa davanti alla faccia) */
const SP=[V3(),V3()];function spalle(d,par,k=0,g=1){const P=d.n.P;P.g.updateWorldMatrix(true,false);par.updateWorldMatrix(true,false);for(const i of[0,1]){SP[i].set(lerp(i?-.15:.15,g*(i?.12:.19),k),lerp(.15,i?-.10:.0,k),lerp(0,i?-.13:.07,k)).applyMatrix4(P.g.matrixWorld);par.worldToLocal(SP[i])}return SP}
/* dove siedono i salvati nel gommone, tutti per terra nel pozzetto di prua: il primo in punta, il secondo contro il tubolare opposto a quello da cui e' salito, il terzo contro l'altro, sfalsato piu' a poppa (sul sedile davanti alla console avrebbe coperto la visuale di chi governa). Rende l'altezza del sedile */
function postoG(c,x,i,o,q){const J=c.J;if(i===0){o.set(0,J.pav+.50,2.58);q.setFromAxisAngle(SU_,Math.PI);return 0}const g=i===1?-x.g_:(s.pan[1]?.g_||1),z=i===1?1.78:1.08,[xt]=tubo(J,z);o.set(g*(xt-.43),J.pav+.50,z);q.setFromAxisAngle(SU_,-g*Math.PI/2);return 0}
/* ── un fotogramma ── */
function parti(c,dt,mio,d,k){const J=c.J,gom=c.k==='gom',sp=mio?B.spd:0;c.vr+=((mio?B.rud*2.0:0)-c.vr)*k(10);
 if(gom){c.vol.quaternion.copy(c.voq).multiply(q1.setFromAxisAngle(AVANTI,-c.vr));c.man.rotation.x+=((mio?clamp(S.thr*.62,-.5,.62):0)-c.man.rotation.x)*k(9);c.ti+=((mio?0:1)-c.ti)*k(1.1);c.el+=dt*(mio?S.thr*70:0);
  for(const m of c.mot){m.m.rotation.set(c.ti*.95-(mio?.05*sstep(5,14,sp):0),c.vr*.24,0);m.e.rotation.z=c.el}c.ant.rotation.x=mio?-.012*sp+.07*Math.sin(time*11)*(B.slam||0):0;c.ant.rotation.z=mio?.03*Math.sin(time*7.3)*(B.slam||0):0}
 else{c.man.quaternion.copy(c.maq).multiply(q1.setFromAxisAngle(SU_,-c.vr*.26));
  // la barella segue l'acqua: la punta lontana sta a galla
  let yl;if(c.g.parent===boat){W(a1,0,0,J.sli[2]-1.85);probeD[52*4]=a1.x;probeD[52*4+1]=a1.z;a1.y=waterAt(52);boat.worldToLocal(a1);yl=a1.y}else yl=-(c.g.position.y+(PIAZ.pon?.position.y||0));
  const an=Math.asin(clamp((yl-.035*s.pan.length*(mio?1:0)-J.sli[1]+.17)/1.85,-.60,.45));c.sa+=(an-c.sa)*k(mio?7:3);c.sli.rotation.x=c.sa}
 if(d<40)c.sch.passo(dt,d<14&&mio);
 const L=MEZ.led(),e=Math.pow(clamp(1.4/pal.exp,.05,1),.9);c.mm.userData.u.led.value=c.mat.userData.u.led.value=L;if(c.mi){c.mi.userData.u.led.value=L;c.cabL.setRGB(.74,.86,1).multiplyScalar(.07*e);const lu=c.mi.userData.lu;lu[0].setRGB(0,0,0);lu[1].setRGB(.42,.84,1).multiplyScalar(.5*e)}if(c.vet)c.vet.userData.u.cab.value.setRGB(1,.94,.84).multiplyScalar(.04*e);
 const o=Math.min(1,lightK*nkS*1.6),nn=S.tod==='day'?.25:1;if(mio)c.g.worldToLocal(a1.copy(camera.position));for(const f of c.fan){/* rosso e verde si vedono solo dal loro lato, da prua fino a poco dietro il traverso */const sx=Math.sign(Math.abs(f.position.x)>.05?f.position.x:0),an=sx?Math.atan2((a1.x-f.position.x)*sx,a1.z-f.position.z):0,se=sx?sstep(-.30,-.04,an)*sstep(2.15,1.90,an):1;f.material.opacity=mio?o*nn*.7*se:0;f.scale.setScalar(f.userData.r*(1+d*.012))}const la=mio&&modo==='uscita'&&S.lamp!==false,fa=(time*1.45)%1,v=la&&(fa<.07||fa>.14&&fa<.21)?1:0;for(const x of c.lam){x.material.opacity=v*Math.min(1,.35+nkS);x.scale.setScalar(1+d*.02)}if(!mio)c.occ.material.opacity=0}
function passo(dt){if(!s.pronta)return;const k=q=>1-Math.exp(-dt*q),cm=modo==='uscita'||modo==='libero'||modo==='esito'?mio_():null;
 for(const n in s.fermi)if(s.fermi[n])s.fermi[n].g.visible=PIAZ.g.visible;
 for(const n in s.k){const c=s.k[n],mio=c===cm;c.g.getWorldPosition(a1);const d=camera.position.distanceTo(a1),l=d>(n==='gom'?22:15)||!MEZ.vede(a1,n==='gom'?4.5:3)?1:0;if(l!==c.lod){c.lod=l;MEZ.lod(c.pz,l,l);MEZ.lod([c.det],l,1)}c.det.visible=d<90;
  if(mio){uBgA.value.copy(c.bgA.value);uBgB.value.copy(c.bgB.value);G.scafoBagna?.(dt,n==='gom'?.30:.20);c.bgA.value.copy(uBgA.value);c.bgB.value.copy(uBgB.value)}else if(c.g.parent===boat||n==='gom'){const y=n==='gom'&&c.g.parent!==boat?.10:0;c.bgA.value.setScalar(.08+y);c.bgB.value.setScalar(.03+y)}else{c.bgA.value.setScalar(-1);c.bgB.value.setScalar(-1)}
  c.bagn.value+=(clamp(Math.max(SKU.rain.value,mio?.30+.55*cur+.5*(B.hit||0):.25),0,1)-c.bagn.value)*k(mio&&B.hit>.3?4:.25);
  {const v=S.tod==='day'?0:townS*Math.min(1,nkS*6)*clamp(1.5/pal.exp,.05,1.1)*sstep(44,16,Math.hypot(a1.x-VED.MOW.x,a1.z-VED.MOW.z));c.fuori.setRGB(1,.92,.80).multiplyScalar(Math.max(.34*v,mio?.17*VERE.coperta():0));if(mio){VERE.luce(s.eq||[],c.fuori,1.6);VERE.luce(DIS.l.filter(d=>d.st==='bordo'),c.fuori,1.6)}}
  parti(c,dt,mio,d,k)}
 if(s.pic&&VED.g.parent!==boat){uBgA.value.setScalar(.12);uBgB.value.setScalar(.07)}   // la motovedetta ferma all'ormeggio: bagnata solo alla linea d'acqua
 const c=cm;if(!c||dt<=0){if(!c)for(const n of s.eq)n.P.g.visible=false;return}if(s.f>=2&&s.f<=4&&modo==='uscita')dt*=mol('recupero');s.t+=dt;const J=c.J,gom=c.k==='gom',cd=camera.position.distanceTo(boat.position),usc=modo==='uscita',Z=c.cf.Z;
 // chi e' piu' vicino, da che lato
 if(usc&&(!s.d||s.d.st==='perso'||s.f<=1)){const d=libero()?DIS.vicino(B.p.x,B.p.z,110):null;s.d=d;if(d){loc(d);const lt=d.lx>=0?1:-1;if(s.f===0&&d.D_<55){s.f=1;s.lato=lt}else if(s.f===1&&lt!==s.lato&&Math.abs(d.lx)>c.cf.hw+.4)s.lato=lt}else if(s.f===1)s.f=0}
 const d=s.d,v=Math.abs(B.spd);if(d&&d.st==='acqua')loc(d);
 if(s.f===2){W(a3,s.g*(Z.x+Z.o),0,gom?clamp(d.lz,Z.z-Z.l,Z.z+Z.l):Z.z);a4.copy(a3).sub(d.c.p).setY(0);const D=a4.length();if(d.st!=='acqua')perde('');else if(v>3.3||d.D_>7)perde('Ti è sfuggito: andavi troppo veloce');else{a4.divideScalar(D||1).multiplyScalar(lerp(.5,1.25,sstep(.2,2,D))*Math.min(1,D*2));a4.x+=B.v.x;a4.z+=B.v.z;(d.tirato??=V3()).copy(a4);if(D<.45)s.co+=dt;
   if(s.co>.3||s.t>9&&D<1.4){s.f=3;s.t=0;s.u=0;d.tirato=null;d.st='preso';d.c.fermo=1;const P=d.n.P,par=gom?c.g:c.sli;par.attach(P.g);s.p0=P.g.position.clone();s.q0=P.g.quaternion.clone();s.zr=gom?clamp(s.p0.z,Z.z-Z.l,Z.z+Z.l):-1.12;d.n.om=5;d.n.omM=6;d.g_=s.g;G.di('agganciato',d);vib(30);say('Preso: su, piano','sos',2.2)}}}
 if(s.f===3){s.u=Math.min(1,s.u+dt/c.cf.T3);const u=s.u,N=d.n,P=N.P,g=s.g;
  if(gom){const k0=sstep(0,.24,u);scavalca(N,u,g,J,s.zr);a1.copy(P.g.position);q1.copy(P.g.quaternion);P.g.position.lerpVectors(s.p0,a1,k0);P.g.quaternion.slerpQuaternions(s.q0,q1,k0);N.gu.set(0,.6,3);N.om=lerp(5,12,sstep(.12,.34,u));N.omM=lerp(6,9,sstep(.12,.34,u))}
  else{const k0=sstep(0,.35,u),k1=sstep(.25,1,u);a1.set(g*.74,s.p0.y+.05,s.zr);a2.set(g*.25,J.slit[0]+.02,s.zr);P.g.position.lerpVectors(s.p0,a1,k0).lerp(a2,k1);P.g.position.y+=.10*Math.sin(k1*Math.PI);e1.set(0,Math.PI,-g*1.1*(1-k1),'YXZ');q1.setFromEuler(e1);P.g.quaternion.slerpQuaternions(s.q0,q1,sstep(.05,.6,u));disteso(N,d.mente,time)}
  N.lod(0);N.risolvi(dt);if(Math.random()<dt*30&&u<.6){P.g.getWorldPosition(a2);emit(a2.x+rnd(.3,-.3),a2.y-.3,a2.z+rnd(.3,-.3),B.v.x,-.4,B.v.z,.7,1)}
  if(u>=1){s.f=4;s.t=0;d.st='bordo';d.posto=undefined;d.i_=s.pan.length;s.pan.push(d);d.pA=P.g.position.clone();d.qA=P.g.quaternion.clone();d.tp=0;U.salvi=(U.salvi||0)+1;G.di('salvataggio',d);SU.ok();say(d.nome.charAt(0).toUpperCase()+d.nome.slice(1)+' a bordo','bene',3.4)}}
 if(s.f===4&&s.t>(gom?2.4:1.2)){s.d=null;s.f=0}
 // chi e' a bordo
 s.pan.forEach((x,i)=>{const N=x.n,P=N.P;if(x.st!=='bordo'||x.giu)return;x.tp+=dt;P.g.visible=cd<160;const vic=cd<70||frameN%3===0;
  if(gom){const hs=postoG(c,x,i,a1,q1),kk=sstep(0,1,x.tp/3);if(kk<1){P.g.position.lerpVectors(x.pA,a1,kk);P.g.position.y+=.05*Math.sin(kk*Math.PI*3)**2;P.g.quaternion.slerpQuaternions(x.qA,q1,kk)}else{P.g.position.copy(a1);P.g.quaternion.copy(q1)}
   if(vic){seduto(N,i,{k:1,ma:2,hs:hs*kk});if(x.tp>2.0&&!N.cop.visible)N.cop.visible=true;if(N.cop.visible){const u=N.cop.material.userData.u;u.apre.value=sstep(2.0,3.4,x.tp);u.ven.value=.18+.32*cur+Math.min(.16,v*.012)}if(x.tp>3.2){N.om=8;N.omM=9}N.u.bagno.value=Math.max(.35,N.u.bagno.value-dt*.01);N.risolvi(dt)}}
  else{P.g.position.set(x.g_*.25,J.slit[0]+.02,s.zr);if(vic){disteso(N,x.mente,time+i);N.risolvi(dt)}}
  const lo=cd>30?1:0;if(lo!==N.l)N.lod(lo)});
 // equipaggio
 if(!s.eq.length)return;const A_=s.eq[0],R_=s.eq[1],vis=cd<220,nB=s.pan.length;for(const n of s.eq){n.P.g.visible=vis;n.P.b[n.P.i('testa')].scale.setScalar(1)}   // anche da lontano l'equipaggio fa il suo lavoro (solo non si calcolano le ossa): il recupero non deve dipendere da dove guarda la ripresa

 if(gom)timoneG(c,A_,dt);else timoneM(c,A_,dt);
 const serve=usc&&s.f>=1&&s.f<=4&&!!d&&(d.st!=='acqua'||d.D_<45),g=s.f>=2?s.g:s.lato;
 if(gom){const K=(g_,z)=>g_*(tubo(J,z)[0]-KN),strada=(g_,z)=>{const P=[];if(R_.pos.x*g_<-.15)P.push([R_.pos.x*.5,Math.max(R_.pos.z,1.0)],[0,1.28]);P.push([K(g_,z),z]);return P};
  if(R_.st==='s'){sedutoG(c,R_);if(serve){const S_=SEDE(c);R_.pos.set(S_[0],J.pav,S_[1]);R_.w=-Math.PI/2;R_.fa=0;vaiA(R_,strada(g,Z.z-SC),'p');R_.sl=g}}
  else if(R_.st==='v'){if(R_.poi==='p'&&R_.sl!==g&&s.f<2){vaiA(R_,strada(g,Z.z-SC),'p');R_.sl=g}if(va_(c,R_,dt,1.3))R_.st=R_.poi}
  else if(R_.st==='a'){if(serve){vaiA(R_,strada(g,Z.z-SC),'p');R_.sl=g}else accanto(c,R_)}
  else{if(!serve&&s.f<1){if(nB)vaiA(R_,[[K(R_.sl,.50),.50]],'a');else{const P=R_.sl<0?[[-.3,1.0],[0,1.28],[.33,1.0]]:[];P.push(SEDE(c));vaiA(R_,P,'s')}}
   else if(R_.sl!==g&&s.f<2){vaiA(R_,strada(g,Z.z-SC),'p');R_.sl=g}
   else{const zt=s.f===3?s.zr-SC-.25*sstep(.40,.85,s.u):s.f===4?R_.pos.z:s.f===2&&d?clamp(d.lz,Z.z-Z.l,Z.z+Z.l)-SC:Z.z-SC;R_.pos.z+=clamp(zt-R_.pos.z,-dt*.8,dt*.8);R_.pos.x=K(g,R_.pos.z);R_.pos.y=J.pav;R_.w+=wrapA(g*(Math.PI/2-(s.f===2||s.f===3?.42:0))-R_.w)*k(5);let u=0,M=null;
    if(s.f===2){u=sstep(0,.7,s.t)*lerp(.30,1,sstep(1.7,.6,d.D_));if(d.D_<1.3)M=spalle(d,c.g)}else if(s.f===3){u=1-sstep(.22,.58,s.u)*.72-sstep(.62,.90,s.u)*.28;M=s.u<.82?spalle(d,c.g,sstep(.50,.64,s.u),g):null}const[,yc]=tubo(J,R_.pos.z);ginocchio(R_,R_.pos.x,J.pav,R_.pos.z,R_.w,u,M,yc+J.rt-J.pav)}}
  if(R_.st==='p'||R_.st==='v'){if(d&&d.n){d.n.P.g.getWorldPosition(a1);boat.worldToLocal(a1);a1.y+=.2;R_.gu.lerp(a1,k(5))}else R_.gu.lerp(a1.set(R_.pos.x*2,J.pav+1.2,R_.pos.z+5),k(3))}}
 else{// moto: in sella dietro, poi in ginocchio sulla barella
  const sl=c.sli,ys=J.slit[0],su=serve||nB>0;
  if(R_.st==='s'){sedutoM(c,R_);if(su){R_.st='v';R_.ts=0;R_.px=0;R_.wk=g*1.25}}
  else if(R_.st==='v'){R_.ts+=dt;const u=R_.ts/1.5;if(u<.45){const Q=nauP_.base(R_,0,.36,J.poppa+.34,Math.PI);Q.bacino(0,.88,0,.22,0,0).schiena(.12,0,0,.12,0,0);Q.piede('S',.13,R_.an,.05,.1,.1,1,.1).piede('D',-.13,R_.an,-.10,-.1,.1,1,-.1);Q.mano('S',.30,.95,.2,0,-1,.3,-1,0,0,1,-.2,-.5,.6,.6,.3).mano('D',-.30,.95,.2,0,-1,.3,1,0,0,-1,-.2,-.5,.6,.6,.3);R_.om=5;R_.omM=6}else if(R_.P.g.parent!==sl)R_.cornice(sl,ZERO);if(u>=1)R_.st='p'}
  else if(R_.st==='r'){R_.ts+=dt;if(R_.P.g.parent!==c.g)R_.cornice(c.g,ZERO);sedutoM(c,R_);R_.om=4;R_.omM=5;if(R_.ts>1.4)R_.st='s'}
  else if(!su){R_.st='r';R_.ts=0}
  if(R_.P.g.parent===sl&&R_.st!=='r'){const fermo_=nB>0&&s.f<2,gb=nB?s.pan[0].g_:g,xt=s.f===3?-g*.27*sstep(.3,.8,s.u):fermo_||s.f===4?-gb*.27:0,wt=fermo_?gb*.5:g*1.25;R_.px+=(xt-R_.px)*k(6);R_.wk+=(wt-R_.wk)*k(4);let u=0,M=null;if(s.f===2){u=sstep(0,.7,s.t)*lerp(.30,1,sstep(1.7,.6,d.D_));if(d.D_<1.3)M=spalle(d,sl)}else if(s.f===3){u=1-sstep(.3,.9,s.u);M=s.u<.7?spalle(d,sl):null}
   ginocchio(R_,R_.px,ys,-1.05,R_.wk,u*.8,M,.10,.31,.62);
   if(fermo_){const Q=nauP_.base(R_,0,0,0,0);Q.mano(gb>0?'S':'D',gb*.20,ys+.27,-.74,gb*.6,-.6,.4,0,-1,0,gb,.2,-.6,1,1,.5).mano(gb>0?'D':'S',-gb*.40,ys+.10,-.48,0,-.3,1,0,-1,0,-gb,-.3,-.5,1.2,1.2,.6)}}
  if(d&&d.n&&R_.st!=='s'&&R_.st!=='r'){d.n.P.g.getWorldPosition(a1);R_.P.g.parent.worldToLocal(a1);a1.y+=.2;R_.gu.lerp(a1,k(4))}else R_.gu.lerp(a1.set(0,1.2,R_.P.g.parent===sl?4:9),k(3))}
 for(const n of s.eq){if(n.nuovo){n.nuovo=0;n.subito()}if(vis&&(cd<70||frameN%2))n.risolvi(dt)}
 // passare sopra qualcuno e' l'errore da non fare mai
 if(usc&&d&&d.st==='acqua'&&s.f<2&&Math.abs(d.lx)<c.cf.hw+.1&&d.lz>c.cf.zl[0]&&d.lz<c.cf.zl[1]&&v>2.2){const e=boat.matrixWorld.elements,sg=Math.sign(d.lx||1);d.v.x+=e[0]*sg*40*dt;d.v.z+=e[2]*sg*40*dt;if((s.avv=(s.avv||0)-dt)<0){s.avv=3;d.T-=.4;danno(1);say('Attento: ci sei sopra! Togli motore','male',2.5)}}}
G.ogni.push(dt=>{try{passo(dt)}catch(e){if(!s.guai){s.guai=1;console.error(e)}}});
/* ── faro cercatore ── */
function punta(p,dt){const c=mio_();if(!c)return;const l=spots[0],o=c.k==='moto'?c.J.far:c.cf.LU[0].p;a1.copy(p);boat.worldToLocal(a1);l.position.set(o[0],o[1],o[2]);a2.copy(a1).sub(l.position);a2.y=Math.min(a2.y,.5);{const m=c.k==='moto'?.9:1.75,an=clamp(Math.atan2(a2.x,a2.z),-m,m),r=Math.hypot(a2.x,a2.z);a2.x=Math.sin(an)*r;a2.z=Math.cos(an)*r}s.mira??=a2.clone();s.mira.lerp(a2,1-Math.exp(-dt*4));l.userData.i+=(clamp((ELI.terreno(p.x,p.z)>-50?3:12)*a2.lengthSq(),120,c.k==='gom'?12000:7000)*clamp(.165/nkS,.2,1)-l.userData.i)*(1-Math.exp(-dt*3));l.target.position.copy(l.position).add(s.mira);
 if(c.far){c.far.rotation.order='YXZ';c.far.rotation.y=Math.atan2(s.mira.x,s.mira.z);c.far.rotation.x=-Math.atan2(s.mira.y,Math.hypot(s.mira.x,s.mira.z))}const q=c.occ,of=c.far?c.J.far:o;a3.copy(s.mira).normalize();q.position.set(of[0],of[1],of[2]).addScaledVector(a3,.12);a4.copy(camera.position);boat.worldToLocal(a4).sub(q.position).normalize();const cq=a4.dot(a3),cc=Math.max(0,cq);q.material.opacity=lightK*Math.min(1,.12*sstep(-.2,.2,cq)+cc*cc*.9)*Math.min(1,nkS*8);q.scale.setScalar(.5+3.4*cc*cc*cc)}
/* ── riprese: 1 dagli occhi di chi governa, 2 di fianco, sul recupero ── */
const cE=V3(),cL=V3(),cT={q:new T.Quaternion(),k:0};
function cam(dt){const c=mio_();if(!c)return;const J=c.J,gom=c.k==='gom',t=S.cam===1,y=O.yaw-G.y0,p=clamp(-.10-(O.pit-G.p0)*2,-1.1,1.0);
 if(t){const n=s.eq[0];if(n)n.P.b[n.P.i('testa')].scale.setScalar(.001);cT.q.slerp(q1.copy(B.q).slerp(q2.setFromAxisAngle(SU_,B.hd||0),.45),cT.k?1-Math.exp(-dt*12):1);cT.k=1;if(gom)cE.set(0,J.sed[0][1]+.80,J.sed[0][2]+.20);else cE.set(0,J.sella[1]+.76,J.sella[2]+.24);cE.applyQuaternion(B.q).add(B.p);const cp=Math.cos(p);cL.set(-Math.sin(y)*cp,Math.sin(p),Math.cos(y)*cp).applyQuaternion(cT.q);camP.copy(cE);camT.copy(cE).addScaledVector(cL,30);camera.up.set(0,1,0).applyQuaternion(cT.q);fovT=clamp(76*clamp(O.dist/G.d0,.4,1.3),24,95);camInit=0;return}
 cT.k=0;const g=s.f>=2?s.g:s.lato,Z=c.cf.Z,R=(gom?4.9:4.1)*clamp(O.dist/G.d0,.5,1.8),a=(B.hd||0)+g*(gom?.95:2.05)+y,e=clamp(.36+(O.pit-G.p0),.05,1.2);s.cg=(s.cg??g)+(g-(s.cg??g))*(1-Math.exp(-dt*3));
 W(cL,s.cg*Z.x*.8,gom?.55:.25,Z.z);cE.set(cL.x+Math.sin(a)*Math.cos(e)*R,cL.y+Math.sin(e)*R,cL.z+Math.cos(a)*Math.cos(e)*R);const fl=Math.max(waterAt(21),waterAt(22))+.7;if(cE.y<fl)cE.y=fl;if(!camInit){camP.copy(cE);camT.copy(cL);camInit=1}camP.x+=B.v.x*dt;camP.z+=B.v.z*dt;camT.x+=B.v.x*dt;camT.z+=B.v.z*dt;camP.lerp(cE,1-Math.exp(-dt*4));camT.lerp(cL,1-Math.exp(-dt*7));camera.up.set(0,1,0);fovT=52}
/* ── spruzzi: baffi dove la carena tocca l'acqua, colpi sull'onda, scia dei fuoribordo o getto a coda di gallo ── */
function schizzi(dt){const c=mio_();if(!c)return;const gom=c.k==='gom',f=a4.set(0,0,1).applyQuaternion(B.q),fx=f.x,fz=f.z,sp=Math.max(0,B.spd),sl=B.hit>.05?B.hit:0,D_=camera.position.distanceTo(B.p);if(D_>320)return;const kq=D_>120?.4:1,W_=(o,x,y,z)=>o.set(x,y,z).applyQuaternion(B.q).add(B.p),zs=c.cf.zs,Lp=zs[6],w0=c.cf.hw;
 const pl=sstep(4,11,sp),zb=lerp(Lp*.72,Lp*.05,pl),si=clamp(Math.round((zb-zs[0])/(zs[6]-zs[0])*6),0,6);let n=(sp*sp*(gom?.50:.30)+sl*(gom?900:500))*dt*kq;n=Math.min(150,Math.floor(n+Math.random()));
 for(let i=0;i<n;i++){const q=Math.random()<.5?-1:1,z=sl?rnd(Lp,Lp*.2):zb+rnd(.5,-.5),x=q*Math.max(.1,largo(c,z))*.9,p=W_(a1,x,.02,z);p.y=Math.max(p.y,waterAt(si*3+(q>0?2:0)))+.03;a2.set(q,0,-.12).applyQuaternion(B.q);const e=sl?sl:clamp(sp/17,.1,.7),a=rnd(6.5,2)*(.3+e),u=rnd(4.2,1.1)*(.25+e)+(sl?rnd(5,1)*sl:0);emit(p.x+rnd(.2,-.2),p.y,p.z+rnd(.2,-.2),a2.x*a+fx*sp*.55+rnd(.6,-.6),u,a2.z*a+fz*sp*.55+rnd(.6,-.6),rnd(1.2,.5),Math.random()<.85)}
 const th=Math.abs(S.thr),ba=waterAt(1);
 if(gom){for(let i=Math.floor(dt*(6+70*th)*(.4+sstep(2,9,sp))*kq+Math.random());i>0;i--){const p=W_(a1,rnd(.6,-.6),0,-3.75);p.y=ba+.03;emit(p.x,p.y,p.z,rnd(.8,-.8)-fx*th*1.4,rnd(1.9,.4)*(.4+th),rnd(.8,-.8)-fz*th*1.4,rnd(.9,.4),Math.random()<.6)}}
 else if(S.thr>.05&&waterAt(1)-(B.p.y-FB.pr)>-.25){// getto: un pennacchio che sale e ricade dietro
  for(let i=Math.floor(dt*(30+150*th)*(.35+sstep(1,10,sp))*kq+Math.random());i>0;i--){const p=W_(a1,rnd(.08,-.08),.10,-1.85);p.y=Math.max(p.y,ba+.05);const up=rnd(1,.55)*(2.2+sp*.42)*th,bk=rnd(1,.5)*(1.5+sp*.25);emit(p.x,p.y,p.z,B.v.x*.55-fx*bk+rnd(.5,-.5),up,B.v.z*.55-fz*bk+rnd(.5,-.5),rnd(1.25,.6),Math.random()<.9)}}
 if(sp>3&&(frameN&1)){W_(a1,0,0,zs[0]-.8-(gom?0:1.6));G.schiuma?.(a1.x,a1.z,w0*(1.1+.5*pl),.22+.4*pl)}
 if(B.hit>.45&&!B.cool){B.cool=.9;wet=Math.min(1.1,wet+.35*B.hit)}B.cool=Math.max(0,(B.cool||0)-dt)}
/* prua da tenere uscendo dal posto: verso il largo del porto */
const via=()=>{const[a,b]=PIAZ.porto(0,0),[c,d]=PIAZ.porto(-.45,.9);return Math.atan2(c-a,d-b)};
Object.assign(s,{CF,POSTI,via,carica,assetto,zero,puo,lancia,libero,orm,fermo,arrivo,punta,cam,schizzi,vesti,tubo,mio:mio_});return s})();
G.dev={...G.dev,LEG};
