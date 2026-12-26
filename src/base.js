/* ───────── PIAZ: la base operativa del soccorso (base.json da pipeline/base3d.py): terrapieno attaccato al molo di levante, uguale posto in tutte le mappe, colori e dettagli diversi.
   PIAZ.w centro della H nel mondo, y quota del piazzale, a prua dell'elicottero fermo, orm posto della motovedetta al pontile (misure del porto X Z e prua).
   loc(x,z) porta un punto del mondo in misure della base (x verso il largo, z verso la bocca del porto); mondo(u,y,v) torna indietro; porto(u,v) in misure del porto.
   sopra(x,z) sulla H; suolo(x,z) quota di quello che c'e' li' sotto, -99 fuori; urto(p,R) edificio troppo vicino; riva(X,Z) distanza dell'acqua libera per una barca ───────── */
const PIAZ=(()=>{const POS=[[97,36.2],[99.1,37.95],[97.5,36.6]][MO],nx=.763,nz=.646,Y0=3.6;
const s={pronta:0,g:new T.Group(),y:Y0,X:POS[0],Z:POS[1],r:10.2,q:new T.Quaternion()},w=HB(s.X,s.Z),cab=new T.Color(),cab2=new T.Color(),casa=new T.Vector4(0,MO===1?1:0,0,0),casaD=new T.Vector4(0,0,0,0);let prP=null,J=null;s.w=w;s.g.visible=false;s.g.position.copy(w);scene.add(s.g);
const ax=HB(nx,nz).setY(0).normalize(),az=HB(-nz,nx).setY(0).normalize(),vA=V3(),vB=V3(),qA=new T.Quaternion(),eA=new T.Euler();s.q.setFromRotationMatrix(new T.Matrix4().makeBasis(ax,V3(0,1,0),az));s.g.quaternion.copy(s.q);s.ax=ax;s.az=az;
s.a=Math.atan2(-ax.x,-ax.z)+Math.PI/2;
s.loc=(x,z)=>{const a=x-w.x,b=z-w.z;return[a*ax.x+b*ax.z,a*az.x+b*az.z]};s.mondo=(u,y,v)=>V3(w.x+ax.x*u+az.x*v,y,w.z+ax.z*u+az.z*v);s.porto=(u,v)=>[s.X+u*nx-v*nz,s.Z+u*nz+v*nx];
/* posto della motovedetta al pontile: prua verso la bocca del porto */
const ORM=[-36.92,3.2];{const[X,Z]=s.porto(...ORM);s.orm={x:X,z:Z,a:Math.atan2(az.x,az.z)};VED.MOW.copy(HB(X,Z))}
/* via le barche che stavano dove ora c'e' il pontile, e il gommone della base al suo posto */
{const L=FLOTTA.POSTI;for(let i=L.length;i--;){const[,x,z]=L[i],[a,b]=[(x-s.X)*nx+(z-s.Z)*nz,-(x-s.X)*nz+(z-s.Z)*nx];if(a>-60&&a<-26&&b>-24&&b<34)L.splice(i,1)}const[X,Z]=s.porto(-34.9,-13.6);L.push(['gommone',X,Z,Math.atan2(-nz,nx),'rosso',1,['cose']])}
/* colori per mappa: intonaci di Riviera, legno rosso del Nord, legno chiaro e turchese dei Tropici */
const TINTE=[{muro:['#ecd9b4',.88,0,'intonaco'],doghe:['#dd8f63',.88,0,'intonaco'],fascia:['#f0e8d6',.6,0,'polimero'],lamtet:['#b5512f',.55,.1,'lamiera'],cemento:['#a39c8c',.90,0,'cemento'],legno:['#9a7a55',.80,0,'legno']},
 {muro:['#8a2a1c',.82,0,'doghe'],doghe:['#8a2a1c',.82,0,'doghe'],fascia:['#eeece4',.55,0,'polimero'],lamiera:['#a8342022',.5,.1,'lamiera'],lamtet:['#3f474b',.5,.2,'lamiera'],cemento:['#8d9092',.90,0,'cemento'],legno:['#8f8371',.84,0,'legno']},
 {muro:['#f5eedd',.84,0,'intonaco'],doghe:['#37b1ae',.72,0,'doghe'],fascia:['#fbf7ec',.5,0,'polimero'],lamiera:['#f3efe2',.45,.1,'lamiera'],lamtet:['#1f8f9a',.45,.15,'lamiera'],cemento:['#c9bc9f',.90,0,'cemento'],asfalto:['#6f6a60',.93,0,'asfalto'],legno:['#b08a5c',.80,0,'legno']}][MO];if(MO===1)TINTE.lamiera[0]='#a5382a';
const F=(g,z,t,x,y,c,al)=>VED.F(g,z,t,x,y,c,al);
/* schermi della sala di controllo */
function schermo(g,i,W,H){g.fillStyle='#04090c';g.fillRect(0,0,W,H);const tit=(t,c='#8fd0e0')=>{g.fillStyle='#0d2a36';g.fillRect(0,0,W,38);F(g,28,t,12,29,c)};if(i%3===0){const R_=H*.42,cx=W*.40,cy=H*.54;tit('RADAR');g.save();g.translate(cx,cy);g.strokeStyle='rgba(90,220,150,.4)';g.lineWidth=2;for(const q of[1/3,2/3,1]){g.beginPath();g.arc(0,0,R_*q,0,7);g.stroke()}const a=time*2,q=g.createConicGradient?.(a-1.5,0,0);if(q){q.addColorStop(0,'rgba(90,240,150,0)');q.addColorStop(.238,'rgba(90,240,150,.55)');q.addColorStop(.2385,'rgba(90,240,150,0)');g.fillStyle=q;g.beginPath();g.arc(0,0,R_,0,7);g.fill()}g.restore();F(g,24,'PORTATA',W-12,90,'#4f9a70','right');F(g,40,'6 MN',W-12,128,'#dfffe9','right');return}
 if(i%3===1){g.fillStyle='#a9cfe0';g.fillRect(0,0,W,H);MZ.carta?.(g,W,H);g.fillStyle='rgba(13,42,54,.9)';g.fillRect(0,0,W,36);F(g,28,'CARTA DELLE OPERAZIONI',12,28,'#cfe6ec');return}
 tit(i===2?'METEO DEL PORTO':'STATO DEI MEZZI');if(i===2){const k=uWind.value,v=Math.hypot(k.x,k.z)*1.944;F(g,24,'VENTO',14,78,'#6d9ab4');F(g,78,String(Math.round(v)),14,150,'#ffd76a');F(g,26,'nodi',130,150,'#6d9ab4');F(g,24,'ONDA',250,78,'#6d9ab4');F(g,78,nf(waves.Hs.value),250,150,'#eaf6ff');F(g,26,'m',400,150,'#6d9ab4');F(g,24,'PRESSIONE',14,200,'#6d9ab4');F(g,56,String(Math.round(1008-34*cur)),14,254,'#8fe0a8');F(g,24,'NUBI',250,200,'#6d9ab4');F(g,56,Math.round(300-180*cur)+' m',250,254,'#8fe0a8');return}
 [['ALBATRO A-04',ELI.ac?'IN VOLO':'PRONTO',ELI.ac?'#ffd76a':'#8fe0a8'],['PROCELLA S-17',modo==='uscita'&&MZ.t==='ved'?'IN MARE':'PRONTA','#8fe0a8'],['GOMMONE G-02','PRONTO','#8fe0a8'],['AMBULANZA','IN ATTESA','#8fd0e0']].forEach(([a,b,c],k)=>{F(g,30,a,16,88+k*54,'#cfe6ec');F(g,30,b,W-16,88+k*54,c,'right')})}
s.carica=()=>prP??=(async()=>{const[D]=await Promise.all([MEZ.carica('base'),QUADRI.pronti(),loadGente()]),g=s.g,M=MEZ;J=s.J=D.J;s.D=D;if(Math.abs(J.orm[0]-ORM[0])>.05)console.warn('base: posto della motovedetta diverso dal modello',J.orm);
 s.mat=M.matI(D,cab,TINTE,.12,{casa});s.md=M.matI(D,cab2,TINTE,.12,{casa:casaD});s.pz=[];const pz=(n,p,m=s.mat)=>{const q=M.pz(D,n,m,p);s.pz.push(q);return q};
 s.bas=pz('bas',g);s.arr=pz('arr',g);s.arr.castShadow=false;s.hin=pz('hin',g,s.md);s.hin.castShadow=false;s.hin.layers.disable(1);s.solo=pz('n'+MO,g);s.dec=M.pz(D,'dec',M.decM(QUADRI.tela(J.fe,2048,1)),g,{ombra:0});
 s.pon=M.gr(null,g);pz('pon',s.pon);s.rab=M.gr(J.rab,g);pz('rab',s.rab);s.man=M.gr(J.man,g);pz('man',s.man);
 s.ban=J.ban.map(([a,b],i)=>M.bandiera(g,a,b,1.75,i===1?M.vessillo:(q,W,H)=>bandiere[i?1:0](q,W,H)));
 s.sch=M.schermi(J.sch,schermo,g,{giro:[0,3,1,0,4,2,3,5]});
 // luci: bordo della H, fari alti, ostacoli rossi, faro bianco e verde della torre
 const P=[],C=[],pu=(p,c)=>{P.push(...p);C.push(...c)};for(const p of J.lup)pu(p,[.25,1.6,.55]);for(let i=0;i<12;i++){const a=i*Math.PI/6;pu([Math.cos(a)*5.6,Y0+.05,Math.sin(a)*5.6],[1.5,1.2,.25])}for(const p of J.far)pu(p,[2.4,2.5,2.7]);
 const G_=new T.BufferGeometry();G_.setAttribute('position',new T.Float32BufferAttribute(P,3));G_.setAttribute('color',new T.Float32BufferAttribute(C,3));s.lu=new T.Points(G_,new T.PointsMaterial({map:glow,size:1.5,vertexColors:true,transparent:true,blending:T.AdditiveBlending,depthWrite:false,fog:false,sizeAttenuation:true}));s.lu.frustumCulled=false;g.add(s.lu);
 s.ros=J.lur.map(p=>M.bagliore(0xff2008,1.6,g,p));s.lam=M.bagliore(0xcfffe0,3,g,J.lap);s.amb=[-.42,.42].map(x=>M.bagliore(0x3a74ff,2,g,[-14.35+x,Y0+2.78,-17.55]));squadra();s.pronta=1})().catch(e=>{prP=null;console.warn('base',e)});
/* ── la gente della base: segnalatore con le palette luminose, meccanico al banco, marinaio sul pontile, due operatori in torre, uno col caffe' davanti alla palazzina ── */
const sP=V3(),sQ=V3(),sK=V3(),sL=V3();
function squadra(){const T_={maglia:'#1d3a40',calzoni:'#1d3a40',pelle:'#b98767',stivali:'#15181a',giubbotto:'#d9480f',strisce:'#dfe5e2',cinghie:'#1a1d20'},g=s.g,N=(o,x,y,z,a,ruo)=>{const P=new Persona(o);P.g.position.set(x,y,z);P.g.rotation.y=a;(ruo==='marinaio'?s.pon:g).add(P.g);P.ruo=ruo;P.f=Math.random()*9;return P};
 s.gente=[N({col:{...T_,maglia:'#c6cf1c',giubbotto:'#c6cf1c',barba:'#3a2a1e'},gu:1,guC:'#20262a',via:['berretto','capelli']},2.2,Y0,13.4,Math.PI+.16,'segnalatore'),
  N({col:{...T_,maglia:'#27455a',calzoni:'#27455a',capelli:'#2a2019',barba:'#5a4634'},gu:1,guC:'#3a3f42',via:['berretto','giubbotto']},-1.62,Y0+.01,-27.5,-Math.PI/2,'meccanico'),
  N({col:{...T_,calzoni:'#123c48',capelli:'#8d877d',berretto:'#1d2b34'},gu:1,guC:'#23282c',cerata:1,via:['capelli']},-32.9,.62,6.2,-Math.PI/2,'marinaio'),
  N({d:1,col:{...T_,maglia:'#e8ece6',calzoni:'#22313a',capelli:'#3a2618'},via:['berretto','giubbotto']},-9.2,Y0+8.612,-27.2,0,'operatore'),
  N({col:{...T_,maglia:'#e8ece6',calzoni:'#22313a',capelli:'#20160f',pelle:'#8a5f42'},via:['berretto','giubbotto','barba']},-8.2,Y0+8.612,-26.75-1.45,Math.PI/2,'operatore'),
  N({d:1,col:{...T_,capelli:'#a9743a',pelle:'#d0a184'},via:['berretto','giubbotto']},-10.7,Y0,-23.4,-.35,'riposo')];
 MEZ.indossa(s.gente[0],'testa','cascop');
 // palette luminose nelle mani del segnalatore
 const G_=new T.CylinderGeometry(.021,.018,.34,10);G_.translate(0,.20,0);const m1=s.pal=new T.MeshStandardMaterial({color:0xff5a14,emissive:0xff4a08,emissiveIntensity:1,roughness:.4});s.palG=['S','D'].map(q=>{const a=new T.Group(),b=new T.Mesh(G_,m1),h=new T.Mesh(new T.CylinderGeometry(.014,.014,.12,8),new T.MeshStandardMaterial({color:0x15181a,roughness:.6}));a.add(b,h);b.layers.enable(1);g.add(a);const l=MEZ.bagliore(0xff5a14,.8,g);return{a,l,q}})}
const inPiedi=(P,k,gu,ch=0)=>{P.zero();const h=P.r[0].y-.022;P.rad.set(.022*k,h,-.02+ch*.05);P.e('bacino',ch*.10,0,.028*k).e('vita',.02+ch*.12,0,-.03*k).e('torace',.02+ch*.12,.03*k,-.02*k).e('collo',ch*.12,gu*.45,0).e('testa',.03+ch*.14,gu*.55,0);P.fk(0,5);P.fk(5);P.piede('S',sP.set(.115,.09,.02),sQ.set(.25,0,1),.16);P.piede('D',sP.set(-.115,.09,-.03),sQ.set(-.25,0,1),-.18)};
const braccio=(P,q,x,y,z,px=.8,py=-.6,pz=-.6,f=[0,1,0],k_=[1,0,0])=>{const k=q==='S'?1:-1;P.mano(q,sP.set(x*k,y,z),sQ.set(f[0]*k,f[1],f[2]),sK.set(k_[0]*k,k_[1],k_[2]),sL.set(px*k,py,pz))};
function anima(dt,d){const vis=d<130;for(const P of s.gente){const dp=P.ruo==='operatore'?d<60:P.ruo==='meccanico'?d<80:vis;P.g.visible=dp;if(!dp)continue;const t=time+P.f,k=Math.sin(t*.43),gu=Math.sin(t*.31)*.6+.3*Math.sin(t*.83);
  if(P.ruo==='operatore'){MEZ.seduto(P,{s:.50,z:.02,pz:.40,py:.09,lar:.13,bec:.04});P.e('collo',.02,gu*.35,0).e('testa',.10,gu*.45,0);P.fk(3,5);for(const[q,a]of[['S',1],['D',-1]]){braccio(P,q,.17,.80+.012*Math.max(0,Math.sin(t*5.1+a*2)),.44+.02*Math.sin(t*.7+a),.7,-.7,-.3,[-.1,-.25,1],[-1,0,0]);P.dita(q,.45+.15*Math.sin(t*6+a),.5,.3)}}
  else if(P.ruo==='meccanico'){inPiedi(P,k*.6,0,.75);braccio(P,'S',.16+.05*Math.sin(t*.9),1.04+.02*Math.sin(t*2.1),.42,.8,-.6,-.4,[0,-.4,1],[-1,0,0]);braccio(P,'D',.14+.07*Math.sin(t*1.9),1.06+.04*Math.abs(Math.sin(t*1.9)),.44+.04*Math.sin(t*1.9+1),.8,-.6,-.4,[0,-.3,1],[-1,0,0]);P.dita('S',.9,1,.6);P.dita('D',1.1,1.2,.7)}
  else if(P.ruo==='marinaio'){const v=boat.position,vi=MZ.t==='ved'&&modo==='uscita'&&Math.hypot(v.x-VED.MOW.x,v.z-VED.MOW.z)<70?1:0;P.sa=(P.sa||0)+(vi-(P.sa||0))*(1-Math.exp(-dt*2));inPiedi(P,k,gu*.7);const e=P.sa;braccio(P,'S',.27,.86+.01*k,.05,.9,-.2,-.6,[0,-1,.1],[-1,0,0]);braccio(P,'D',lerp(.27,.42+.16*Math.sin(t*5.2),e),lerp(.86,1.86,e),lerp(.05,.16,e),.9,-.4,-.5,[lerp(0,.25*Math.sin(t*5.2),e),lerp(-1,1,e),lerp(.1,.1,e)],[lerp(-1,0,e),0,lerp(0,-1,e)]);P.dita('S',.4,.5,.3);P.dita('D',lerp(.4,.05,e),lerp(.5,.05,e),.15)}
  else if(P.ruo==='riposo'){inPiedi(P,k,gu);braccio(P,'S',.27,.86,.05,.9,-.2,-.6,[0,-1,.1],[-1,0,0]);const b=Math.max(0,Math.sin(t*.37)-.72)/.28;braccio(P,'D',lerp(.16,.06,b),lerp(1.08,1.44,b),lerp(.28,.18,b),.8,-.7,-.1,[-.5,lerp(.1,.5,b),1],[-.6,0,-.6]);P.dita('S',.4,.5,.3);P.dita('D',1.0,1.1,.6)}
  else{// segnalatore: a riposo le braccia giu'; quando il rotore gira o l'elicottero arriva, fa i segni
   const e=ELI.p,D=s.dist(e.x,e.z),q=e.y-Y0,at=MZ.t==='eli'&&modo==='uscita'&&D<70&&q<45?1:0,su=ELI.terra||q<6&&ELI.v.y>.2?1:0,fermo=ELI.terra&&ELI.giri<.9?1:0;P.sa=(P.sa||0)+(at-(P.sa||0))*(1-Math.exp(-dt*1.8));P.su=(P.su??su)+(su-(P.su??su))*(1-Math.exp(-dt*2.2));const a=Math.atan2(e.x-w.x,e.z-w.z);inPiedi(P,k*(1-P.sa),lerp(gu*.6,0,P.sa));
   // girare il corpo verso l'elicottero
   {const[lx,lz]=s.loc(e.x,e.z),an=at&&D>3?Math.atan2(lx-P.g.position.x,lz-P.g.position.z):Math.PI+.16;P.an=(P.an??an)+wrapA(an-(P.an??an))*(1-Math.exp(-dt*1.6));P.g.rotation.y=P.an}
   const fa=Math.sin(t*(fermo?2.2:3.4)),x=P.sa;for(const[c,j]of[['S',1],['D',-1]]){// su: braccia aperte che salgono; giu': braccia alte che scendono verso i fianchi
     const xs=lerp(.62,.70,P.su),ys=lerp(1.62-.30*fa,1.28+.26*fa,P.su);braccio(P,c,lerp(.27,xs,x),lerp(.84,ys,x),lerp(.06,.14,x),.9,lerp(-.2,-.8,x),-.5,[lerp(.05,.75,x),lerp(-1,.35+.5*fa*(P.su*2-1),x),.1],[lerp(-1,0,x),0,lerp(0,1,x)]);P.dita(c,1.25,1.35,.8)}P.parla=0}
  P.fine()}
 const P=s.gente[0];if(P.g.visible){P.g.updateMatrixWorld();for(const{a,l,q}of s.palG){const i=P.i('man'+q),b=P.b[i];b.updateWorldMatrix(true,false);sP.set(0,0,0);a.visible=true;b.matrixWorld.decompose(a.position,a.quaternion,sQ);const R=P.R['man'+q];sP.copy(P.r[P.i('dit'+q)]??P.r[i]).sub(P.r[i]).multiplyScalar(.75).applyQuaternion(a.quaternion);a.position.add(sP);sK.copy(R.as).applyQuaternion(a.quaternion);
   // la paletta esce dal pugno lungo il pollice
   sQ.copy(sK).multiplyScalar(q==='S'?-1:1);a.position.sub(w).applyQuaternion(qB.copy(s.q).invert());sQ.applyQuaternion(qB).normalize();if(sQ.y<-.2&&P.sa<.3)sQ.negate();a.quaternion.setFromUnitVectors(V_Y,sQ);l.position.copy(a.position).addScaledVector(sQ,.22);l.material.opacity=.55*(S.tod==='day'?.15:1)*Math.min(1,nkS*4);l.scale.setScalar(.55+d*.012)}}else for(const{a,l}of s.palG){a.visible=false;l.material.opacity=0}
 s.pal.emissiveIntensity=1.6*MEZ.led()}
const qB=new T.Quaternion(),V_Y=V3(0,1,0);
/* le altre due bandiere: rossa da burrasca e pilota (bianca e rossa), inventate */
const bandiere=[(g,W,H)=>{g.fillStyle='#d8330f';g.fillRect(0,0,W,H);g.fillStyle='#14171a';g.fillRect(W*.32,H*.30,W*.36,H*.40)},(g,W,H)=>{g.fillStyle='#f2f1ea';g.fillRect(0,0,W/2,H);g.fillStyle='#c81a0e';g.fillRect(W/2,0,W/2,H)}];
s.dist=(x,z)=>Math.hypot(x-w.x,z-w.z);s.sopra=(x,z)=>s.pronta&&s.g.visible&&Math.hypot(x-w.x,z-w.z)<s.r;
const BO=[-18.5,17.5,-44,16,2.6],CASE=()=>J?.case||[];
s.suolo=(x,z)=>{if(!s.pronta||!s.g.visible)return-99;const[a,b]=s.loc(x,z);if(a<BO[0]||a>BO[1]||b<BO[2]||b>BO[3]||a+b>BO[1]+BO[3]-BO[4]||a-b>BO[1]-BO[2]-BO[4])return-99;let h=Y0;for(const[x0,x1,z0,z1,y]of CASE())if(a>x0&&a<x1&&b>z0&&b<z1)h=Math.max(h,y);return h};
s.urto=(p,R)=>{if(!s.pronta||!s.g.visible)return null;const[a,b]=s.loc(p.x,p.z);if(Math.abs(a)>40||Math.abs(b)>70)return null;let m=null;for(const[x0,x1,z0,z1,y]of CASE()){if(p.y>y+.6)continue;const r=p.y+2.2>y?2.4:R,d=[a-(x0-r),(x1+r)-a,b-(z0-r),(z1+r)-b],k=Math.min(...d);if(k<=0)continue;const i=d.indexOf(k),n=[[-1,0],[1,0],[0,-1],[0,1]][i];if(!m||k<m.d)m={d:k,x:ax.x*n[0]+az.x*n[1],z:ax.z*n[0]+az.z*n[1],y}}return m};
/* scatole piene per chi va in barca: terrapieno coi tetrapodi, pontile */
const scat=(a,b,x0,x1,z0,z1)=>{const p=Math.max(x0-a,a-x1),q=Math.max(z0-b,b-z1);return Math.hypot(Math.max(p,0),Math.max(q,0))+Math.min(Math.max(p,q),0)};
s.riva=(X,Z)=>{const a=(X-s.X)*nx+(Z-s.Z)*nz,b=-(X-s.X)*nz+(Z-s.Z)*nx;return Math.min(scat(a,b,-18.5,22,-48,20.5)-2.8,scat(a,b,-33.9,-30.4,-9.6,15.6)-2.72)};
G.ogni.push(dt=>{if(!s.pronta||!s.g.visible)return;const c=camera.position,[a,b]=s.loc(c.x,c.z),d=Math.hypot(Math.max(0,Math.abs(a+.5)-18),Math.max(0,Math.abs(b+14)-30),c.y-Y0),l=d>120?1:0;if(l!==s.lod){s.lod=l;MEZ.lod(s.pz,l)}s.arr.visible=s.solo.visible=d<520;s.hin.visible=d<170;s.dec.visible=d<200;
 const n=townS*Math.min(1,nkS*6),nt=S.tod==='day'?0:n,e=clamp(1.5/pal.exp,.05,1.1),lavora=modo!=='uscita'||MZ.t==='eli'&&ELI.h<60&&s.dist(ELI.p.x,ELI.p.z)<260?1:.6;casa.x=casaD.x=nt*e*1.25;casa.z+=(clamp(SKU.rain.value*1.5,0,1)*(MO===1?.5:1)-casa.z)*(1-Math.exp(-dt*.5));
 cab.setRGB(.8,.9,1).multiplyScalar(.035*nt*e);cab2.setRGB(1,.96,.88).multiplyScalar((.10+.20*(1-nt))*lerp(1,e,nt));const L=s.mat.userData.lu,L2=s.md.userData.lu;L[0].setRGB(1,.80,.56).multiplyScalar(2.6*nt*e);L[1].setRGB(.92,.97,1).multiplyScalar(1.9*nt*e*lavora);L2[0].setRGB(1,.90,.74).multiplyScalar(lerp(.9,2.0*e,nt));L2[1].copy(L[1]);s.mat.userData.u.led.value=s.md.userData.u.led.value=MEZ.led();
 s.lu.material.opacity=nt;s.lu.material.size=1.1+d*.012;s.rab.rotation.y-=dt*2.2;s.pon.position.y=.05*Math.sin(time*.83)+.03*Math.sin(time*1.37+1);s.pon.rotation.z=.004*Math.sin(time*.61);
 const f=(time*.75)%1;s.ros.forEach((q,i)=>{q.material.opacity=nt*(f<.5?1:.12);q.scale.setScalar(1.2+d*.014)});{const k=(time*.35)%1,v=k<.10?1:k>.5&&k<.60?1:0;s.lam.material.color.setHex(k<.3?0xeafff2:0x3dff8a);s.lam.material.opacity=nt*v;s.lam.scale.setScalar(2+d*.03)}
 if(dt>0||!s.ani){s.ani=1;anima(dt,d)}{const u=U,on=modo==='uscita'&&u&&u.fine>=1&&u.salvi?1:0,f=(time*1.5)%1;s.amb.forEach((q,i)=>{q.material.opacity=on&&(f>i*.5&&f<i*.5+.08||f>i*.5+.15&&f<i*.5+.23)?Math.min(1,.4+nkS):0;q.scale.setScalar(2+d*.02)})}
 s.sch.passo(dt,d<34);
 // vento: manica e bandiere
 const v=uWind.value,V_=Math.hypot(v.x,v.z),k=clamp(V_/16,.05,1),an=Math.atan2(v.x,v.z)+.10*Math.sin(time*2.1)+.05*Math.sin(time*5.3);s.man.quaternion.copy(s.q).invert().multiply(qA.setFromEuler(eA.set((1-k)*1.25+.05*Math.sin(time*6.1),an,0,'YXZ')));for(const q of s.ban){q.m.visible=d<420;if(d<420&&dt>0)q.passo(dt,vA.copy(v).multiplyScalar(.8))}});
return s})();
G.dev={...G.dev,PIAZ};
