/* ───────── La barca viva: ogni pezzo a bordo si muove col mare, i pezzi che l'onda si porta via, acqua in coperta, fumo ───────── */
/* Tutto nasce dalla gravita' apparente nel riferimento della barca (peso girato, meno accelerazione, meno rotazione), calcolata nel punto di ogni pezzo.
   Regole per nome: tipo 0 pendolo appeso al perno (x, z limiti dell'angolo; s smorzamento; l lunghezza; at attrito), 1 oggetto appoggiato che scivola (r raggio, R quanto gli lascia la cima, m attrito; pa palla),
   2 cosa piantata che trema (m radianti per m/s2, f frequenza). fu=1: i limiti z valgono verso fuori bordo. u quanto pesa nel rumore. d=1 sta in cabina (lo dice la barca) */
const MOR=[
 [/^sal[PM]$/,0,{x:[-.6,.6],z:[0,.20],fu:1,s:.7,at:.05,u:.35}],[/^gom[PM]\d$/,0,{x:[-.30,.30],z:[-.02,.34],fu:1,s:1.5,at:.03,u:.6}],[/^div[PM]$/,0,{x:[-.10,.13],z:[-.03,.13],fu:1,s:.9,at:.02,u:1}],
 [/^boz[03]$/,0,{x:[-.20,.20],z:[-.22,.22],s:.7,u:.6}],[/^boz\d$/,0,{x:[-.45,.45],z:[-.55,.55],s:.6,u:.55}],[/^tenda$/,0,{x:[-.30,.30],z:[-.07,.07],s:1.0,l:1.3,ve:1}],[/^giuE$/,0,{x:[0,.32],z:[-.30,.30],s:1.6,ve:1}],[/^tubo$/,0,{x:[0,.16],z:[-.12,.12],s:2,at:.05,u:.2}],
 [/^boa\d$/,1,{pa:1,R:.85,m:.075,u:.45}],[/^cas\d$/,1,{r:.36,R:.15,m:.42,u:.7}],[/^cesta$/,1,{r:.25,R:.42,m:.26,u:.25}],[/^secc$/,1,{r:.16,R:.40,m:.28,u:.3}],[/^secl$/,1,{r:.14,R:.40,m:.30,u:.35}],[/^bid\d$/,1,{r:.215,R:.09,m:.35,u:.7}],[/^sgab$/,1,{r:.24,R:.38,m:.34,u:.45}],[/^tan0$/,1,{r:.18,R:.35,m:.33,u:.5}],[/^gas0$/,1,{r:.19,R:.045,m:.3,u:.8}],[/^stiv$/,1,{r:.16,R:.30,m:.42,u:.15}],[/^cima$/,1,{r:.38,R:.12,m:.5,u:.1}],[/^attr$/,1,{r:.27,R:.26,m:.30,u:.7}],
 [/^gaffa$/,1,{r:0,R:.05,m:.25,u:.2,li:1}],[/^ant\d$/,2,{m:.011,f:2.0,s:.05,ve:1}],[/^muc$/,2,{m:.0045,f:.9,s:.3}],[/^telo$/,2,{m:.0040,f:1.6,s:.18,ve:.4}],[/^manich$/,2,{m:.0020,f:1.3,s:.3}],[/^(scat|dom0|est|rad[123])$/,2,{m:.0007,f:4.5,s:.06}],
 // cabina: parete dietro (z -.62, dentro e' z+), fianchi, soffitto, tavolo, cruscotto
 [/^aglio$/,0,{x:[-.35,0],z:[-.55,.55],s:.7,at:.02}],[/^cerata$/,0,{x:[-.18,0],z:[-.24,.24],s:1.3}],[/^calen$/,0,{x:[-.22,0],z:[-.26,.26],s:1.2,at:.02}],[/^qua\d$/,0,{x:[-.16,0],z:[-.30,.30],s:.9,at:.045,u:.3}],[/^icona$/,0,{x:[-.14,0],z:[-.3,.3],s:.8,at:.04,u:.2}],
 [/^tazz\d$/,0,{x:[-.40,.16],z:[-.75,.75],s:.5,at:.01,u:.5}],[/^ten\d$/,0,{x:[-.42,.03],z:[-.20,.20],s:1.5}],[/^strof$/,0,{x:[-.4,.03],z:[-.16,.16],s:1.3}],[/^batac$/,0,{x:[-.55,.55],z:[-.55,.55],s:.18,l:.10,u:.6}],[/^campa$/,0,{x:[-.30,.30],z:[-.45,.45],s:.7,at:.03}],[/^corda$/,0,{x:[-.6,.6],z:[-.6,.6],s:.6}],
 [/^lant$/,0,{x:[-.55,.55],z:[-.60,.60],s:.28,u:.4}],[/^pend$/,0,{x:[-.4,.4],z:[-1.0,1.0],s:.22}],[/^mic\d$/,0,{x:[-.5,.5],z:[-.6,.6],s:.8}],[/^chiav$/,0,{x:[-.5,.12],z:[-1.1,1.1],s:.5,u:.35}],[/^clin$/,0,{x:[0,0],z:[-1.2,1.2],s:3.2,l:.12}],[/^giub$/,0,{x:[-.28,.28],z:[-.30,0],s:1.4}],
 [/^tazza$/,1,{r:.045,R:.055,m:.22,u:.35}],[/^(binoc|occh)$/,1,{r:.10,R:.045,m:.24,u:.25}],[/^(busol|term)$/,1,{r:.06,R:.03,m:.25,u:.3}],[/^penne$/,1,{r:.04,R:.03,m:.22,u:.25}],[/^matit$/,1,{r:.05,R:.05,m:.16,u:.1}],[/^libr$/,1,{r:.16,R:.035,m:.30,u:.1}],
 [/^(proie|guant|boom|gall)$/,1,{r:.10,R:.035,m:.32,u:.2}],[/^pupo$/,1,{r:.05,R:.11,m:.20,u:.1}],[/^(frut|colt)$/,1,{r:.05,R:.035,m:.20,u:.2}],[/^(cusc|giuC|cappe)$/,1,{r:.15,R:.07,m:.34,u:.05}],[/^attrI$/,1,{r:.16,R:.16,m:.30,u:.7}],[/^stiv[SD]$/,1,{r:.06,R:.07,m:.40,u:.2}],[/^(torci|cesto|psocc)$/,1,{r:.05,R:.018,m:.25,u:.2}],[/^fornel$/,2,{m:.004,f:2.4,s:.08}]];
const moT=[],moN={},moF=[],moG=V3(0,-9.81,0),moA=V3(),moW=V3(),moL=V3(),moV0=V3(),moW0=V3(),moP0=V3(1e9),mo1=V3(),mo2=V3(),mo3=V3(),moQi=new T.Quaternion(),moQ=new T.Quaternion(),moQ2=new T.Quaternion(),moM=new T.Matrix4(),moM2=new T.Matrix4(),moU=V3(1,1,1);
let moSb=0,moN0=0,moDt=0,moMs=0,moH=0;
/* ostacoli fissi in coperta (x0,x1,z0,z1): boccaporto con le casse del pesce, tamburo, verricello */
const MOO=[[-1.27,1.5,-6.42,-4.08],[-1.5,1.5,-8.44,-6.66],[-1.05,1.05,-4.4,-3.6]],moLarg=z=>halfW(tAt(z,1.2),1.2)-.16;
function moPrepara(){{const a=PZ.dato('ter0'),b=PZ.dato('ter1');if(a?.p&&b?.p)uTw.value.y=Math.asin(clamp(Math.abs(a.p[0]-b.p[0])*.41/(a.b[1]*2.02),.2,.8))}   // i tergicristalli restano dentro la loro finestra
 moT.length=0;for(const k in moN)delete moN[k];PZ.t.forEach((t,i)=>{if(!i||!t.n)return;const g=MOR.find(g=>g[0].test(t.n));if(!g)return;const[,k,q]=g,c=t.c,b=t.b,lt=c[0]<0?-1:1,z=q.z||[0,0],
  p=k===1?(q.pa?t.p||c:[c[0],c[1]-b[1],c[2]]):k===2?[c[0],c[1]-b[1],c[2]]:t.p||[c[0],c[1]+b[1],c[2]],r=q.pa?Math.min(b[0],b[2]):q.r||0;
  const o={i,n:t.n,k,q,d:t.d|0,p,c,r,R:q.R||0,u:q.u||0,x0:q.x?.[0]||0,x1:q.x?.[1]||0,z0:q.fu&&lt<0?-z[1]:z[0],z1:q.fu&&lt<0?-z[0]:z[1],l:q.l||Math.max(.08,.72*(p[1]-c[1]+b[1])),s:q.s||0,at:q.at||0,w:k===2?6.2832*q.f:0,
   a:0,b:0,va:0,vb:0,y:0,vy:0,j:0,vj:0,ta:0,tb:0,wa:0,wb:0,Q:q.pa?new T.Quaternion():null,oc:q.pa?2*b[1]-2*r:0,dy:q.pa&&!t.d&&p[1]-r>1&&p[1]-r<1.3?1.0+r-p[1]:0,no:null,cd:0,P:V3(...c),via:0,fermo:0,se:(i*.618)%1-.5};
  moT.push(o);moN[t.n]=o});
 // chi si tocca gia' da fermo (cesta sotto il tamburo, bidoni vicini) non si respinge
 const S=moT.filter(o=>o.k===1&&!o.d&&o.r);for(const o of S){o.no=new Set();for(const e of S)if(e!==o&&Math.hypot(o.p[0]-e.p[0],o.p[2]-e.p[2])<o.r+e.r+.01)o.no.add(e);MOO.forEach((m,j)=>{const x=clamp(o.p[0],m[0],m[1])-o.p[0],z=clamp(o.p[2],m[2],m[3])-o.p[2];if(Math.hypot(x,z)<o.r+.01)o.no.add(j)})}moS=S;
 PZ.persi=new Set();moF.length=0;moPersi();moCaFa()}
let moS=[];
/* dov'e' adesso un pezzo (coordinate della barca); null se manca */
PZ.pos=n=>{if(PZ.persi?.has(n)||PZ.via.has(n))return null;const o=moN[n];if(o)return o.P;const t=PZ.dato(n);return t?.c?t.P??=V3(...t.c):null};
/* un altro filone prende in mano un pezzo: il risolutore lo lascia stare */
PZ.mano=(n,si=true)=>{const o=moN[n];if(o)o.fermo=si?1:0};
function moUrto(o,v){if(v<.16||!o.u||o.cd>0||moSb<1)return;o.cd=.13;moSb--;o.vj+=o.se*Math.min(v,3)*2.2;G.di('sbatte',o.n,clamp(v*.42*(.4+o.u),.04,1),o.P)}
/* gravita' apparente nel punto r della barca */
function moGr(x,y,z){const w=moW,l=moL,k=w.x*x+w.y*y+w.z*z,q=w.x*w.x+w.y*w.y+w.z*w.z;mo1.set(moG.x-moA.x-(l.y*z-l.z*y)-w.x*k+x*q,moG.y-moA.y-(l.z*x-l.x*z)-w.y*k+y*q,moG.z-moA.z-(l.x*y-l.y*x)-w.z*k+z*q)}
function moPend(o,dt,ve){const p=o.p;moGr(p[0],p[1]-o.l,p[2]);const ux=Math.sin(o.b),uz=-Math.sin(o.a),uy=-Math.cos(o.a)*Math.cos(o.b);let a=(uy*mo1.z-uz*mo1.y)/o.l,b=(ux*mo1.y-uy*mo1.x)/o.l;
 if(o.q.ve){const n=ve*(Math.sin(time*2.3+o.se*9)+.6*Math.sin(time*5.1+o.i))*.9/o.l;a+=n*o.q.ve;b+=n*.4}
 const f=o.at*9.81/o.l;if(f){if(Math.abs(o.va)<.05&&Math.abs(a)<f){a=0;o.va=0}else a-=Math.sign(o.va)*f*.5;if(Math.abs(o.vb)<.05&&Math.abs(b)<f){b=0;o.vb=0}else b-=Math.sign(o.vb)*f*.5}
 const e=Math.exp(-o.s*dt);o.va=clamp((o.va+a*dt)*e,-12,12);o.vb=clamp((o.vb+b*dt)*e,-12,12);o.a+=o.va*dt;o.b+=o.vb*dt;
 if(o.a<o.x0){moUrto(o,-o.va*o.l);o.a=o.x0;o.va=o.va<-.3?-o.va*.32:0}else if(o.a>o.x1){moUrto(o,o.va*o.l);o.a=o.x1;o.va=o.va>.3?-o.va*.32:0}
 if(o.b<o.z0){moUrto(o,-o.vb*o.l);o.b=o.z0;o.vb=o.vb<-.3?-o.vb*.32:0}else if(o.b>o.z1){moUrto(o,o.vb*o.l);o.b=o.z1;o.vb=o.vb>.3?-o.vb*.32:0}
 moQ.set(o.a*.5,0,o.b*.5,1).normalize()}
function moScivola(o,dt,ba){const p=o.p;moGr(p[0]+o.a,p[1],p[2]+o.b);const gx=o.q.li?0:mo1.x,gz=mo1.z,at=Math.hypot(gx,gz),N=clamp(-mo1.y,.8,22),ac=o.d?0:moAc.fondo(p[0]+o.a,p[2]+o.b),m=o.q.m*(1-.6*Math.min(1,ac*6));let v=Math.hypot(o.va,o.vb);
 if(v<.02&&at<m*1.35*N){o.va=o.vb=0;v=0}else{o.va+=gx*dt;o.vb+=gz*dt;v=Math.hypot(o.va,o.vb);const k=v>1e-5?Math.max(0,1-m*N*dt/v):0;o.va*=k;o.vb*=k}
 o.va=clamp(o.va,-3.5,3.5);o.vb=clamp(o.vb,-3.5,3.5);const da=o.va*dt,db=o.vb*dt;o.a+=da;o.b+=db;
 // la cima che lo tiene: oltre R tira indietro
 const d=Math.hypot(o.a,o.b);if(d>o.R){const nx=o.a/d,nz=o.b/d,w=o.va*nx+o.vb*nz;o.a=nx*o.R;o.b=nz*o.R;if(w>0){moUrto(o,w);o.va-=nx*w*1.3;o.vb-=nz*w*1.3}}
 if(o.no&&(v>0||d>.004)){let x=p[0]+o.a,z=p[2]+o.b;const X=Math.max(moLarg(z)-o.r,Math.abs(p[0]));
  if(Math.abs(x)>X){const s=Math.sign(x);if(o.va*s>0){moUrto(o,o.va*s);o.va*=-.35}x=s*X}
  const z1=Math.max(-3.5-o.r,p[2]),z0=Math.min(-10.75+o.r,p[2]);if(z>z1){if(o.vb>0){moUrto(o,o.vb);o.vb*=-.35}z=z1}else if(z<z0){if(o.vb<0){moUrto(o,-o.vb);o.vb*=-.35}z=z0}
  for(let j=0;j<MOO.length;j++){if(o.no.has(j))continue;const q=MOO[j],dx=x-clamp(x,q[0],q[1]),dz=z-clamp(z,q[2],q[3]),l=Math.hypot(dx,dz);if(l>o.r||l<1e-4)continue;const nx=dx/l,nz=dz/l,w=-(o.va*nx+o.vb*nz);x+=nx*(o.r-l);z+=nz*(o.r-l);if(w>0){moUrto(o,w);o.va+=nx*w*1.35;o.vb+=nz*w*1.35}}
  for(const e of moS){if(e===o||e.via||o.no.has(e))continue;const dx=x-e.p[0]-e.a,dz=z-e.p[2]-e.b,l=Math.hypot(dx,dz),r=o.r+e.r;if(l>r||l<1e-4)continue;const nx=dx/l,nz=dz/l,w=-((o.va-e.va)*nx+(o.vb-e.vb)*nz);x+=nx*(r-l);z+=nz*(r-l);if(w>0){moUrto(o,w);o.va+=nx*w*.7;o.vb+=nz*w*.7;if(!e.q.li){e.va-=nx*w*.45;e.vb-=nz*w*.45}}}
  o.a=x-p[0];o.b=z-p[2]}
 // salto: quando la barca cade sotto i piedi o picchia di prua
 if(ba>0)o.vy=Math.max(o.vy,ba*(1+o.se));if(o.y>0||o.vy>0||mo1.y>.4){o.vy+=mo1.y*dt;o.y+=o.vy*dt;if(o.y>.16){o.y=.16;o.vy=Math.min(0,o.vy)}if(o.y<=0){moUrto(o,-o.vy*.8);o.y=0;o.vy=o.vy<-.7?-o.vy*.25:0}}
 if(o.Q){ // rotola davvero: niente strisciare, il gancio passa sotto e la fa saltellare
  const r=o.r;moQ2.set(db/r*.5,o.vj*dt*.5,-da/r*.5,1).normalize();o.Q.premultiply(moQ2).normalize();o.vj*=Math.exp(-dt*2);moQ.copy(o.Q);const g=o.Q.x*o.Q.x+o.Q.z*o.Q.z,yy=1-2*g;o.sa=yy<0?Math.max(0,(r+o.oc)*-yy-r):0;return}
 // si inclina sullo spigolo e gira un poco su se stesso
 const ti=clamp(at/N-.30,0,.45)*.20,k=520,ta=at>.01?gz/at*ti:0,tb=at>.01?-gx/at*ti:0;o.wa+=((ta-o.ta)*k-o.wa*9)*dt;o.wb+=((tb-o.tb)*k-o.wb*9)*dt;o.ta=clamp(o.ta+o.wa*dt,-.13,.13);o.tb=clamp(o.tb+o.wb*dt,-.13,.13);
 o.vj+=o.se*v*dt*3;o.vj*=Math.exp(-dt*(v>.02?2:9));o.j=clamp(o.j+o.vj*dt,-.45,.45);if(o.q.li||o.d&&o.r>.12)o.j*=.9;o.sa=Math.max(Math.abs(o.ta),Math.abs(o.tb))*(o.r||.05);moQ.set(o.ta*.5,o.j*.5,o.tb*.5,1).normalize()}
function moMolla(o,dt,ve){const p=o.p;moGr(p[0],p[1],p[2]);const w=Math.min(o.w,1.1/dt),k=o.q.m*w*w,n=o.q.ve?ve*o.q.ve*(Math.sin(time*7.1+o.i)+Math.sin(time*11.3+o.i*2))*.0022*w*w:0;o.va+=(-w*w*o.a-2*o.s*w*o.va+k*mo1.z+n)*dt;o.vb+=(-w*w*o.b-2*o.s*w*o.vb-k*mo1.x+n*.6)*dt;o.a=clamp(o.a+o.va*dt,-.16,.16);o.b=clamp(o.b+o.vb*dt,-.16,.16);moQ.set(o.a*.5,0,o.b*.5,1).normalize()}
/* scrive la posa: gira attorno al perno e sposta */
function moPosa(o,x,y,z){const p=o.p;moM.makeRotationFromQuaternion(moQ);const e=moM.elements,c=o.c,a=c[0]-p[0],b=c[1]-p[1],d=c[2]-p[2];o.P.set(p[0]+x+e[0]*a+e[4]*b+e[8]*d,p[1]+y+e[1]*a+e[5]*b+e[9]*d,p[2]+z+e[2]*a+e[6]*b+e[10]*d);
 e[12]=p[0]+x-(e[0]*p[0]+e[4]*p[1]+e[8]*p[2]);e[13]=p[1]+y-(e[1]*p[0]+e[5]*p[1]+e[9]*p[2]);e[14]=p[2]+z-(e[2]*p[0]+e[6]*p[1]+e[10]*p[2]);PZ.m(o.i,moM)}
function moRiposo(){for(const o of moT){o.a=o.b=o.va=o.vb=o.y=o.vy=o.j=o.vj=o.ta=o.tb=o.wa=o.wb=0;o.Q?.identity()}moA.set(0,0,0);moL.set(0,0,0);moP0.x=1e9}
/* moto della barca filtrato */
function moMoto(dt){moQi.copy(B.q).invert();moG.set(0,-9.81,0).applyQuaternion(moQi);mo2.copy(B.w).applyQuaternion(moQi);if(moP0.distanceToSquared(B.p)>400){moV0.copy(B.v);moW0.copy(mo2);moA.set(0,0,0);moL.set(0,0,0)}moP0.copy(B.p);
 const k=1-Math.exp(-dt/.07);mo1.copy(B.v).sub(moV0).divideScalar(dt).applyQuaternion(moQi).clampLength(0,16);moA.lerp(mo1,k);mo1.copy(mo2).sub(moW0).divideScalar(dt).clampLength(0,5);moL.lerp(mo1,k);moV0.copy(B.v);moW0.copy(mo2);moW.copy(mo2)}
function moPasso(dt){if(dt<=0||!moT.length)return;dt=Math.min(dt,.06);const t0=performance.now();moMoto(dt);moSb=Math.min(5,moSb+dt*16);moN0++;
 const D=camera.position.distanceTo(B.p),eco=lv>=4||D>60;moDt+=dt;if(!(eco&&moN0&1)){const h=Math.min(moDt,.066);moDt=0;const n=h>.036?2:1,s=h/n,ba=B.hit>.22&&!moH?B.hit*1.5:0,ve=cur,mt=(.3+.7*Math.abs(S.thr))*.0005;moH=B.hit>.1?1:0;
  for(const o of moT){if(o.via||o.fermo||PZ.via.has(o.n))continue;if(o.d&&!cabOn)continue;if(eco&&D>60&&o.u<.3&&!o.q.ve)continue;o.cd-=h;
   for(let i=0;i<n;i++)if(o.k===0)moPend(o,s,ve);else if(o.k===1)moScivola(o,s,i?0:ba);else moMolla(o,s,ve);
   if(o.k===1)moPosa(o,o.a,o.y+o.dy+(o.sa||0)+(o.d?Math.sin(time*113+o.i*2)*mt:0),o.b);else moPosa(o,0,0,0)}}
 if(PZ.id('rad1r')&&!PZ.via.has('rad1r')){const p=PZ.dato('rad1r').p||PZ.dato('rad1r').c;moM.makeRotationY(time*3.1%6.2832);moM.setPosition(p[0],0,p[2]);moM.multiply(moM2.makeTranslation(-p[0],0,-p[2]));PZ.m('rad1r',moM)}
 moVola(dt);moEffetti(dt);moMs+=(performance.now()-t0-moMs)*.02}
/* tamburo e rete avvolta: giro in radianti; k 0 tutta avvolta, 1 tutta in mare */
let moGiro=0,moK=0,moKs=0;const moTam=()=>{const t=PZ.dato('tam');if(!t?.c)return;const p=t.p||t.c;for(const n of['tam','tamN']){const s=n==='tamN'?lerp(1,.44,moK):1;moM.makeRotationX(moGiro).scale(mo2.set(1,s,s)).setPosition(p[0],p[1],p[2]).multiply(moM2.makeTranslation(-p[0],-p[1],-p[2]));PZ.m(n,moM)}};
G.tamburo=g=>{moGiro=-g;if(!moKs)moK=clamp(g/20,0,1);moTam()};G.tamburoRete=k=>{moKs=1;moK=clamp(k,0,1);moTam()};

/* ───────── Pezzi che cadono in mare ───────── */
/* nome, singolare, plurale, prezzo per rimetterlo, dati del galleggiamento: g quanto sporge il centro, su asse che sta in verticale, af secondi prima di affondare (0 mai), l 1 se sta appeso fuori bordo, w quanto e' facile che parta */
const MOC=[[/^sal[PM]$/,'salvagente','salvagenti',60,{g:.05,su:'x',l:1,w:3}],[/^gom[PM]\d$/,'copertone','copertoni',40,{g:-.02,su:'x',af:16,l:1,w:1.6}],[/^zat[PM]$/,'zattera','zattere',350,{g:.16,su:'y',l:1,w:1.1,h:.55}],[/^ven[PM]$/,'presa d\'aria','prese d\'aria',90,{g:-.05,su:'z',af:3.5,l:1,w:.7,h:.45}],[/^ant\d$/,'antenna','antenne',120,{g:0,su:'x',af:5,l:1,w:.8,h:.45}],
 [/^div[PM]$/,'divergente','divergenti',280,{g:-.5,su:'z',af:.6,l:1,w:.6,h:.62,pe:.5}],[/^boa\d$/,'boa','boe',25,{g:.10,su:'y',w:2.4}],[/^cas\d$/,'pila di cassette','pile di cassette',35,{cas:1,w:1.8}],[/^bid\d$/,'bidone','bidoni',40,{g:.02,su:'x',w:.9,h:.3}],[/^cesta$/,'cesta','ceste',20,{g:.03,su:'y',af:26,w:1.1}],[/^sgab$/,'sgabello','sgabelli',20,{g:.05,su:'y',w:.9}],[/^sec[cl]$/,'secchio','secchi',10,{g:0,su:'x',af:14,w:.7}],[/^tan0$/,'tanica','taniche',20,{g:.03,su:'x',w:.7}]];
const moCad=n=>MOC.find(m=>m[0].test(n)),MOSL=32,MON=12,moSlot=new Uint8Array(MON),moAxis={x:V3(1,0,0),y:V3(0,1,0),z:V3(0,0,1)};let moMsg=null,moLu=0,moLuT=0;
/* pezzi mancanti dalle uscite prima (PG.persi), battagliole piegate. moRimonta() li rimette tutti */
function moPersi(u=U0()){const v=[...PZ.persi];PZ.persi.clear();for(const n of v){PZ.nas(n,false);PZ.m(n,null)}for(const f of moF)if(f.sl>=0)moSlot[f.sl]=0;moF.length=0;for(const o of moT)o.via=0;const P=u?.nuova?[]:moPG().persi||[];for(const n of P){if(n[0]==='~'||!PZ.id(n))continue;PZ.persi.add(n);PZ.nas(n);if(moN[n])moN[n].via=1}
 for(const n of['rinP0','rinP1','rinM0','rinM1'])moPiega(n,P.includes('~'+n)?1:0);moVetro(P.includes('~vetro'))}
const moPG=()=>{try{return PG}catch(e){return{}}},U0=()=>{try{return U}catch(e){return null}};   // al primo giro il gioco non e' ancora nato
function moPiega(n,k){const t=PZ.dato(n);if(!t?.c)return;if(!k)return PZ.m(n,null);const s=t.c[0]<0?-1:1,x=t.c[0],y=t.c[1]-t.b[1],z=t.c[2];moQ.set(.035,.02*s,-s*.17*k,1).normalize();moM.makeRotationFromQuaternion(moQ).setPosition(x,y,z).multiply(moM2.makeTranslation(-x,-y,-z));PZ.m(n,moM)}
const moRicorda=n=>{const u=U0();if(!u)return;const p=moPG();(p.persi??=[]).includes(n)||p.persi.push(n);salva()};
/* colpo dal lato sbagliato: d verso dell'onda nel mondo, s forza 0-1 */
function moStrappa(dx,dz,s,n){const la=Math.sign(mo1.set(-dx,0,-dz).applyQuaternion(moQi.copy(B.q).invert()).x)||1,cand=[];for(let i=1;i<PZ.t.length;i++){const t=PZ.t[i],m=t.n&&moCad(t.n);if(!m||PZ.persi.has(t.n)||PZ.via.has(t.n)||PZ.nasc.has(i)||s<(m[4].h||0))continue;const lt=Math.sign(t.c[0]),q=m[4];if(q.l&&lt!==la)continue;if(!q.l&&lt!==la&&Math.random()<.6)continue;cand.push([t,m,q.w*rnd(1.5,.5)*(/^gom/.test(t.n)&&t.c[2]>0?.5:1)])}
 cand.sort((a,b)=>b[2]-a[2]);const pr=[],vi={};for(const c of cand){if(pr.length>=n)break;if((vi[c[1][1]]=(vi[c[1][1]]||0)+1)>2)continue;pr.push(c)}
 const el={};for(const[t,m]of pr){moStacca(t,m,la,dx,dz,s);(el[m[1]]??=[0,m])[0]++}return el}
function moStacca(t,m,la,dx,dz,s){const n=t.n,q=m[4],o=moN[n],P=mo3.copy(o?.P||mo1.set(...t.c)).applyMatrix4(boat.matrixWorld);PZ.persi.add(n);if(o)o.via=1;moRicorda(n);
 // appesi fuori: li strappa il rimbalzo dell'onda; in coperta: l'acqua li solleva e li porta sottovento
 const v=V3();let w0=1;if(q.l){const pe=q.pe||1,a=rnd(4.2,2.4)*(.6+s*.6)*pe;mo1.set(la,0,rnd(.35,-.5)).applyQuaternion(B.q);v.set(mo1.x*a,rnd(6.6,4.6)*(.7+.4*s)*pe,mo1.z*a);if(pe<1)w0=.3}else v.set(dx*rnd(6.8,4.6)+rnd(1,-1),rnd(7.4,5.8),dz*rnd(6.8,4.6)+rnd(1,-1));v.x+=B.v.x*.9;v.z+=B.v.z*.9;v.y+=Math.max(0,B.v.y)*.6;
 for(let i=0;i<(mobile?10:26);i++)emit(P.x+rnd(.5,-.5),P.y+rnd(.4,-.3),P.z+rnd(.5,-.5),v.x*rnd(1.1,.3)+rnd(1.5,-1.5),v.y*rnd(1,.3),v.z*rnd(1.1,.3)+rnd(1.5,-1.5),rnd(1.5,.6),Math.random()<.6);
 if(q.cas){PZ.nas(n);return}
 let sl=moSlot.indexOf(0);if(sl<0){const v=moF.reduce((a,f)=>f.t>a.t?f:a);moVia(v);sl=moSlot.indexOf(0)}moSlot[sl]=1;const f={i:PZ.id(n),n,q,c:t.c,r:Math.max(.2,Math.min(...[...t.b].sort((a,b)=>a-b).slice(1))),gr:Math.max(...t.b),p:P.clone(),v,Q:B.q.clone(),w:V3(rnd(5,-5),rnd(3,-3),rnd(6,-6)),t:0,st:0,sl,g:q.g,ur:0,X:1};f.w.multiplyScalar(f.gr>1?.35*w0:w0);moF.push(f);probeD[(MOSL+sl)*4]=P.x;probeD[(MOSL+sl)*4+1]=P.z}
function moVia(f){const i=moF.indexOf(f);if(i>=0)moF.splice(i,1);moSlot[f.sl]=0;PZ.nas(f.n)}
/* schiuma sull'acqua dove serve: fino a otto chiazze per fotogramma, le disegna il passo della scia */
let moSc=0;function moSchiuma(x,z,r,k){OV.colpo(x,z,r*.7,r*k*.10*(.5+Math.random()));if(moSc<8)mWake.uniforms.tf.value[moSc++].set(x,z,r,k)}G.schiuma=moSchiuma;
function moSpruzzo(p,f,v){const n=Math.round((mobile?16:46)*f);for(let i=0;i<n;i++){const a=rnd(6.283),q=Math.random(),r=.25*f+q*.35;emit(p.x+Math.cos(a)*r,p.y+.05,p.z+Math.sin(a)*r,Math.cos(a)*rnd(2.6,.5)*f+v.x*.25,rnd(6.2,1.6)*(.45+f*.55)*(1-q*.4),Math.sin(a)*rnd(2.6,.5)*f+v.z*.25,rnd(1.5,.6),q<.72?1:0)}}
function moVola(dt){const tf=mWake.uniforms.tf.value;for(let i=0;i<moSc;i++)tf[i].w=0;moSc=0;
 for(let i=moF.length-1;i>=0;i--){const f=moF[i],s=MOSL+f.sl,p=f.p,v=f.v;f.t+=dt;const h=waterAt(s);probeD[s*4]=p.x+v.x*.016;probeD[s*4+1]=p.z+v.z*.016;
  mo2.copy(p).applyMatrix4(boatInv.value);const zi=mo2.z>-11&&mo2.z<9.5;
  if(!f.st){v.y-=9.81*dt;v.multiplyScalar(Math.exp(-dt*.12));
   // urta la barca: tuga, murata, coperta
   if(zi&&f.ur<4&&f.t>.12){const X=halfW(tAt(mo2.z,1.5),1.5);if(mo2.y<sheer(tAt(mo2.z,1.8))+.15&&Math.abs(mo2.x)<X+f.r*.5&&f.t>.35){const s=Math.sign(mo2.x)||1;mo1.copy(v).sub(B.v).applyQuaternion(moQi);const w=mo1.length();if(mo2.y<1.25||mo1.y<-1){mo1.y=Math.abs(mo1.y)*.32+2.4;mo1.x=s*(Math.abs(mo1.x)*.5+2.2);f.ur++;v.copy(mo1).applyQuaternion(B.q).add(B.v);f.w.set(rnd(6,-6),rnd(4,-4),rnd(6,-6));G.di('sbatte',f.n,clamp(w*.13,.25,1),mo2)}}}
   if(p.y<h+f.g&&f.t>.25){f.st=1;f.t=0;const fo=clamp((.35+f.r*.9)*(.5+Math.abs(v.y)*.07),.3,1.25);p.y=Math.min(p.y,h);moSpruzzo(mo1.set(p.x,h,p.z),fo,v);f.X=fo;v.x*=.45;v.z*=.45;v.y*=.42;f.w.multiplyScalar(.5);G.di('tonfo',mo1.set(p.x,h,p.z).clone(),clamp(fo,0,1))}}
  else{ // galleggia sull'onda vera: spinta, corrente dell'onda, si mette di piatto secondo la pendenza
   const af=f.q.af&&f.t>f.q.af;if(af){f.g-=dt*(f.q.af<4?.9:.28);if(Math.random()<dt*9)emit(p.x+rnd(.3,-.3),h+.04,p.z+rnd(.3,-.3),rnd(.3,-.3),rnd(1.1,.4),rnd(.3,-.3),.5,1)}
   v.y+=((h+f.g-p.y)*34-(v.y-pV[s])*4.6)*dt;const k=1-Math.exp(-dt*1.1),om=Math.sqrt(9.81*6.2832/waves.lp.value),on=clamp(h*om,-3.4,3.4),fo=.35+1.1*cur;v.x+=(windD.x*(fo+on)-v.x)*k;v.z+=(windD.y*(fo+on)-v.z)*k;
   const pk=6.2832/waves.lp.value*1.3;mo1.set(-pDx[s]*pk+.10*Math.sin(time*1.7+f.i),1,-pDz[s]*pk+.10*Math.cos(time*1.4+f.i*2)).normalize();const a=mo3.copy(moAxis[f.q.su]).applyQuaternion(f.Q);if(a.y<0)a.negate();a.cross(mo1);f.w.addScaledVector(a,dt*15).multiplyScalar(Math.exp(-dt*2.6));
   // lo scafo lo spinge via, non lo attraversa
   if(zi&&mo2.y>-2.2&&!af){const X=halfW(tAt(mo2.z,.1),.1)+f.r*.8,q=X-Math.abs(mo2.x);if(q>0){const s=Math.sign(mo2.x)||1;mo1.set(s*q*Math.min(1,dt*9),0,0).applyQuaternion(B.q);p.x+=mo1.x;p.z+=mo1.z;v.x+=mo1.x*2;v.z+=mo1.z*2}}
   moSchiuma(p.x,p.z,f.t<1.4?.9+f.X*1.1:.55+f.gr*.4,f.t<1.4?1.3*(1-f.t*.55):af?.7:.16+.2*cur);if(p.y<h-3.2||f.t>110||p.distanceToSquared(B.p)>4e4){moVia(f);continue}}
  p.addScaledVector(v,dt);const w=f.w.length();if(w>1e-4)f.Q.premultiply(moQ2.setFromAxisAngle(mo1.copy(f.w).divideScalar(w),w*dt)).normalize();
  moM.compose(p,f.Q,moU).premultiply(boatInv.value).multiply(moM2.makeTranslation(-f.c[0],-f.c[1],-f.c[2]));PZ.m(f.i,moM)}
 if(moMsg&&(moMsg.t-=dt)<0){const m=moMsg.x;moMsg=null;if(U0()&&modo==='uscita')say(m,'male',3.6)}}
const MONU=['','','due','tre','quattro','cinque'],moElenco=el=>{const L=Object.values(el).map(([n,m])=>n>1?(MONU[n]||n)+' '+m[2]:m[1]);return L.length>1?L.slice(0,-1).join(', ')+' e '+L[L.length-1]:L[0]||''};
G.su('colpo',(R,c,s,h)=>{const a=clamp(s,0,1);moFr=30;moAc.imbarca(c>.68?.05+.10*a:c<-.88?.07:.10+.16*a,R.dx,R.dz);moBagna(c>.68?1:.7);if(c>.68){moProra(a);return}if(c<-.88)return;moOndata(R,a);const g=1-.4*Math.abs(c),fz=clamp(h*g+.12,0,1),el=moStrappa(R.dx,R.dz,fz,clamp(Math.round(1.7+3.4*fz+rnd(.6,-.4)),2,5)),x=moElenco(el);if(x)moMsg={t:2.3,x:(Object.values(el).reduce((a,q)=>a+q[0],0)>1?'Persi':'Perso')+' in mare: '+x};
 moLu=1.2+2*fz;if(fz>.55){mo1.set(-R.dx,0,-R.dz).applyQuaternion(moQi.copy(B.q).invert());const n='rin'+(mo1.x>0?'P':'M')+(mo1.z>0?1:0);if(PZ.id(n)&&!moPG().persi?.includes('~'+n)){moPiega(n,1);moRicorda('~'+n)}}
 if(fz>.6&&c>-.35&&Math.random()<.55&&!moVe?.visible){moVetro(1);moRicorda('~vetro');G.di('sbatte','vetro',1,mo2.set(-.7,4.9,3.8))}});
/* vetro incrinato a prua: ragnatela di crepe su una finestra, si vede da dentro e da fuori */
let moVe=null;function moVetro(k){if(!k){if(moVe)moVe.visible=false;return}const t=PZ.dato('ter1');if(!t?.p)return;
 if(!moVe){moVe=new T.Mesh(new T.PlaneGeometry(.60,1),new T.MeshBasicMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,map:cv(384,640,(g,w,h)=>{g.clearRect(0,0,w,h);const cx=w*.36,cy=h*.40,R=[];g.lineCap=g.lineJoin='round';for(let i=0;i<17;i++){let b=i/17*6.283+rnd(.16,-.16),x=cx,y=cy;const P=[[x,y]];for(let k=0;k<11;k++){b+=rnd(.24,-.24);const l=rnd(1.4,.6)*(9+k*7);x+=Math.cos(b)*l;y+=Math.sin(b)*l;P.push([x,y])}R.push(P)}
   const tr=(P,l,a,v=255)=>{g.strokeStyle=`rgba(${v},${v},${v},${a})`;g.lineWidth=l;g.beginPath();P.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.stroke()};R.forEach((P,i)=>{const n=5+(Math.random()*7|0);g.save();g.translate(1.6,1.6);tr(P.slice(0,n),2.2,.8,0);g.restore();tr(P.slice(0,n),4,.16);tr(P.slice(0,n),1.7,.95);const Q=R[(i+1)%R.length];for(const k of[1,2,3,5,7])if(Math.random()<.72){const a=P[k],b=Q[k];tr([a,[(a[0]+b[0])/2+(cx-a[0])*.06,(a[1]+b[1])/2+(cy-a[1])*.06],b],1.5,rnd(.85,.45))}});const q=g.createRadialGradient(cx,cy,0,cx,cy,30);q.addColorStop(0,'rgba(255,255,255,.75)');q.addColorStop(.35,'rgba(255,255,255,.28)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h)},1)}));moVe.renderOrder=4;nave.add(moVe)}
 const s=Math.abs(t.a[1]),c=t.a[2],l=t.b[1]*1.1;moVe.scale.y=t.b[1]*2.06;moVe.position.set(t.p[0],t.p[1]-l*c+s*.077,t.p[2]-l*s-c*.077);moVe.rotation.x=Math.asin(s);moVe.visible=true}
for(const e of['porto','salpa'])G.su(e,u=>{moPersi(e==='salpa'?u:null);moRiposo();moAc.vol=0;moMsg=null;moLu=0;moFn=0;moFr=20});G.su('libero',()=>{moPersi({nuova:1});moRiposo();moFr=20;moFn=0});G.su('barca',moPrepara);
const moRimonta=()=>{PG.persi=[];salva();moPersi(null)};

/* ───────── Effetti: acqua in coperta, cascatelle dagli ombrinali, spruzzi sui vetri, fumo, luci ───────── */
/* Acqua imbarcata: un piano che resta perpendicolare alla gravita' apparente, quindi corre sul lato basso e ci ripensa in ritardo; se ne va dagli ombrinali */
const moAc=(()=>{const NZ=34,NX=16,z0=-10.86,z1=-3.56,g=new T.PlaneGeometry(1,1,NX,NZ),P=g.attributes.position;const fa=()=>{for(let j=0,i=0;j<=NZ;j++)for(let k=0;k<=NX;k++,i++){const z=lerp(z0,z1,j/NZ);P.setXYZ(i,(k/NX*2-1)*(halfW(tAt(z,1.15),1.15)-.10),1,z)}P.needsUpdate=true};fa();
 const u={...SKU,...LGT,cam:uCam,foamT:{value:foamT.texture},pi:{value:new T.Vector4()},fl:{value:new T.Vector4()},bi:boatInv},m=new T.ShaderMaterial({...PRE,uniforms:u,vertexShader:`uniform vec4 pi,fl;uniform float time;out vec3 vP,vW;out float vD;void main(){vec3 p=position;float d=pi.x+pi.y*p.x+pi.z*(p.z+7.2);float t=fl.z;d+=t*(.030*sin(p.x*3.1+time*5.3+p.z*1.7)+.022*sin(p.z*4.3-time*6.1+p.x)+.014*sin(p.x*7.+p.z*6.+time*9.));vD=d;p.y=1.012+max(d,-.03);vP=p;vec4 w=modelMatrix*vec4(p,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,
  fragmentShader:SKY+LIGHTS+`uniform sampler2D foamT;uniform vec3 cam;uniform vec4 pi,fl;in vec3 vP,vW;in float vD;out vec4 o;void main(){if(vD<.002)discard;vec2 q=vP.xz-fl.xy;float a=texture(foamT,q*.21).r,b=texture(foamT,q*.57+vec2(.3,time*.04)).g,c=texture(foamT,q*1.3-vec2(time*.06,.1)).r;float n=a*.5+b*.35+c*.3;
  float ed=smoothstep(.10,.0,vD),tr=texture(foamT,q*.34+vec2(b,c)*.02).r,tz=texture(foamT,q*.86-vec2(0.,time*.03)).r,rg=smoothstep(.40-.16*fl.z,.78-.12*fl.z,a*.75+ed*.16),fo=(smoothstep(.50,.86,tr)*.85+smoothstep(.56,.92,tz)*.42)*rg*smoothstep(.002,.02,vD);fo=min(1.,fo+smoothstep(.72-.10*fl.z,1.02,n+ed*.22)*.55*fl.z);
  float e=.018;vec2 gr=vec2(texture(foamT,(q+vec2(e,0.))*.57).g-b,texture(foamT,(q+vec2(0.,e))*.57).g-b)*1.2+vec2(sin(vP.x*9.+time*7.),cos(vP.z*8.-time*6.))*.07*fl.z;vec3 N=normalize(vec3(-gr.x-pi.y*.5,1.,-gr.y-pi.z*.5)),V=normalize(cam-vW),R=reflect(-V,N);R.y=abs(R.y);
  vec3 ir=sky(vec3(0,1,0),7.)*.95+cSun*max(sunDir.y,0.)*.10,L;for(int i=0;i<3;i++)ir+=lampAt(i,vW,L)*.10*max(L.y,.15);float fr=.03+.6*pow(1.-max(dot(N,V),0.),4.);
  float al=1.-exp(-vD*7.);vec3 cl=mix(vec3(.035,.085,.080),vec3(.10,.20,.19),smoothstep(.0,.35,vD))*ir*al;al=max(al*.86,.10);cl=mix(cl,sky(R,2.),fr);al=mix(al,1.,fr);float f=fo*(.45+.55*c)*.80;cl=mix(cl,ir*vec3(.78,.85,.86)*.62,f);al=mix(al,1.,f*.80);al*=smoothstep(.002,.018,vD);o=vec4(cl*al,al);}`});
 const M=new T.Mesh(g,m);M.frustumCulled=false;M.renderOrder=2;M.visible=false;nave.add(M);const o={M,fa,vol:0,sx:0,sz:0,vx:0,vz:0,fx:0,fz:0,tu:0,
  /* m metri medi d'acqua, spinta verso dx,dz */
  imbarca(m,dx=0,dz=0){o.vol=Math.min(.24,o.vol+m);mo1.set(dx,0,dz).applyQuaternion(moQi.copy(B.q).invert());o.vx+=mo1.x*1.3;o.vz+=mo1.z*.5;o.tu=1},
  fondo:(x,z)=>o.vol<.004?0:Math.max(0,u.pi.value.x+u.pi.value.y*x+u.pi.value.z*(z+7.2)),
  passo(dt){const W=2.5,L=3.6;if(o.vol>.0005){moGr(0,1.2,-7.2);const N=Math.max(4,-mo1.y),tx=clamp(mo1.x/N,-.42,.42),tz=clamp(mo1.z/N,-.16,.16);o.vx+=((tx-o.sx)*7.5-o.vx*1.5)*dt;o.vz+=((tz-o.sz)*7.5-o.vz*1.8)*dt;o.sx=clamp(o.sx+o.vx*dt,-.42,.42);o.sz=clamp(o.sz+o.vz*dt,-.16,.16);const a=Math.abs(o.sx)+1e-4,m=o.vol,c=Math.min(m+W*a,Math.sqrt(4*W*m*a));u.pi.value.set(c-W*a-Math.abs(o.sz)*L*.25,o.sx,o.sz*.6,0);
    o.dm=c;o.fx+=o.vx*dt*2.2;o.fz+=o.vz*dt*2.2;o.tu+=(clamp(Math.hypot(o.vx,o.vz)*.9+m*2,0,1)-o.tu)*Math.min(1,dt*1.2);u.fl.value.set(o.fx,o.fz,o.tu,0);o.vol=Math.max(0,o.vol-dt*(.0025+o.vol*(.20+.25*Math.min(1,c*3))))}else{o.vol=0;o.dm=0}M.visible=o.vol>.003&&lv<7}};return o})();
/* Rivoli e cascatelle: strisce che seguono la caduta vera; ombrinali, scarico del motore, gocce lunghe da tetto e archetto quando piove */
const MOCA=24,moCa=(()=>{const g=new T.InstancedBufferGeometry(),b=new T.PlaneGeometry(1,1,2,12);g.index=b.index;g.setAttribute('position',b.attributes.position);const A=new Float32Array(MOCA*4),D=new Float32Array(MOCA*4),F=new Float32Array(MOCA);g.setAttribute('ia',new T.InstancedBufferAttribute(A,4));g.setAttribute('id',new T.InstancedBufferAttribute(D,4));const f=new T.InstancedBufferAttribute(F,1);f.setUsage(T.DynamicDrawUsage);g.setAttribute('fl',f);g.instanceCount=0;
 const m=new T.ShaderMaterial({...PRE,uniforms:{...SKU,...LGT,cam:uCam,foamT:{value:foamT.texture},gb:{value:moG},dv:{value:V3()}},vertexShader:`in vec4 ia,id;in float fl;uniform vec3 gb,dv;out vec2 u;out float f,s;out vec3 vW;void main(){f=fl;s=ia.w;float t=(.5-position.y),T=id.w*t;vec3 o=vec3(id.x,0.,id.y)*(.6+.6*min(fl,1.)),a=vec3(-id.y,0.,id.x);float w=id.z*(.45+.55*min(fl,1.))*(1.+t*1.3);vec3 p=ia.xyz+o*T+gb*.5*T*T-dv*T*T*.25+a*position.x*w;if(fl<.01)p=vec3(0.,-99.,0.);u=vec2(position.x*2.,t);vec4 q=modelMatrix*vec4(p,1.);vW=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}`,
  fragmentShader:SKY+LIGHTS+`uniform sampler2D foamT;in vec2 u;in float f,s;in vec3 vW;out vec4 o;void main(){
   // l'acqua cade a fili: lamina scura e trasparente in alto, che si apre in ciocche bianche scendendo
   float y=u.y*(.8+.5*u.y)-time*(1.5+s*.4),a=texture(foamT,vec2(u.x*.16+s*.37,y*.13)).b,b=texture(foamT,vec2(u.x*.41+s*.71,y*.21)).b,g=texture(foamT,vec2(u.x*.95+s*.23,y*.30)).b,n=a*.45+b*.35+g*.20;
   float fil=smoothstep(.41,.62,n+.07*u.y),k=smoothstep(1.,.30,abs(u.x)+(.54-n)*1.7*(.35+u.y))*smoothstep(1.,.45,u.y+(.5-n)*.9)*min(1.,f*1.6);k*=mix(1.,smoothstep(.37,.55,n),smoothstep(.05,.8,u.y));float al=k*mix(.30,.88,fil);if(al<.01)discard;
   vec3 L,c=sky(vec3(0,1,0),7.)*.95+cSun*.10;for(int i=0;i<3;i++)c+=lampAt(i,vW,L)*.08;c*=mix(vec3(.12,.17,.17),vec3(.60,.66,.68),fil)*(.70+.6*g);o=vec4(c*al,al);}`});
 const M=new T.Mesh(g,m);M.frustumCulled=false;M.renderOrder=3;nave.add(M);return{M,g,A,D,F,f,n:0,k:[]}})();
function moCaFa(){const c=moCa;let n=0;c.k.length=0;const ag=(x,y,z,ox,oz,w,t,k)=>{if(n>=MOCA)return;c.A.set([x,y,z,Math.random()],n*4);c.D.set([ox,oz,w,t],n*4);c.F[n]=0;c.k.push(k);n++};
 for(const s of[1,-1]){for(const z of SCUP){const y=sheer(tAt(z,.95))-.86;ag(s*(halfW(tAt(z,y),y)+.03),y,z,s*1.5,-.15,.34,.62,[0,s,z])}for(const z of[.2,2.2])ag(s*2.02,5.80+PLO.y,z+PLO.z,s*.10,0,.05,.85,[2]);ag(s*2.0,5.5,-9.46,0,-.05,.04,.95,[2])}
 ag(halfW(tAt(-1.4,.62),.62)+.03,.62,-1.4,2.3,-.2,.13,.46,[1]);ag(-halfW(tAt(-8.2,.7),.7)-.03,.7,-8.2,-1.6,-.2,.09,.48,[1]);c.n=n;c.g.attributes.ia.needsUpdate=c.g.attributes.id.needsUpdate=c.f.needsUpdate=true;moAc.fa()}
const uBa={value:0};let moBa=0;const moBagna=k=>{moBa=Math.min(1,moBa+k)};G.bagna=moBagna;
let moIn=0,moFr=8,moFn=0;
/* anche senza onda anomala un frangente che scavalca la murata di fianco si porta via qualcosa: al massimo tre volte per uscita, mai di seguito */
function moFrangente(l,q){const u=U0();moFr=u?.onda?.on?6:rnd(48,30);if(u&&(u.fine||u.onda?.on||moFn>2))return;moFn++;const s=clamp(.25+q*.2,.3,.5);mo1.set(-l,0,0).applyQuaternion(B.q);const R={dx:mo1.x,dz:mo1.z},el=moStrappa(R.dx,R.dz,s,q>1.3?2:1),x=moElenco(el);moAc.imbarca(.08,R.dx,R.dz);moOndata(R,s*.7);if(x)moMsg={t:.9,x:'Un frangente ha portato via: '+x}}
/* l'onda che scavalca la murata e attraversa la coperta */
function moOndata(R,s){moQi.copy(B.q).invert();const l=Math.sign(mo1.set(-R.dx,0,-R.dz).applyQuaternion(moQi).x)||1;for(let i=(mobile?90:300)*(.5+s*.6)|0;i>0;i--){const z=rnd(7,-10.6),q=Math.random();mo1.set(l*(halfW(tAt(z,1.6),1.6)+rnd(.7,-.2)),sheer(tAt(z,1.8))+rnd(1.6,.1),z).applyMatrix4(boat.matrixWorld);const v=rnd(10.5,4)*(.55+.5*s);emit(mo1.x,mo1.y,mo1.z,R.dx*v+B.v.x*.8+rnd(1.2,-1.2),rnd(6.2,1.2)*(.5+.6*s),R.dz*v+B.v.z*.8+rnd(1.2,-1.2),rnd(1.7,.7),q<.55?1:0)}}
/* spruzzi di prua che il vento porta sui vetri della plancia */
function moProra(s){for(let i=(mobile?30:110)*(.3+s)|0;i>0;i--){const z=rnd(9.6,6.6),x=rnd(2.2,-2.2);mo1.set(x,sheer(tAt(z,3))+rnd(.9,.1),z).applyMatrix4(boat.matrixWorld);mo2.set(x*rnd(1.1,.3),rnd(6.8,3)*(.6+.5*s),-rnd(7.5,2.5)).applyQuaternion(B.q);emit(mo1.x,mo1.y,mo1.z,mo2.x+B.v.x,mo2.y+Math.max(0,B.v.y),mo2.z+B.v.z,rnd(1.6,.8),Math.random()<.5?1:0)}}
/* fin dove si e' bagnato lo scafo: sale di colpo con l'onda, asciuga adagio; il velo d'acqua sopra cola via in pochi secondi. Ordine: sinistra poppa, dritta poppa, sinistra prua, dritta prua */
const moSo=[[5,8],[3,6],[17,20],[15,18]];
function moScafo(dt,k=1){const A=uBgA.value,L=uBgB.value,u=mo1.set(0,1,0).applyQuaternion(B.q).y;for(let i=0;i<4;i++){let h=-9;for(const j of moSo[i]){const p=pts[j].l;mo1.set(p.x,0,p.z).applyQuaternion(B.q);h=Math.max(h,(waterAt(j)-B.p.y-mo1.y)/Math.max(u,.4))}
  h=clamp(h+k*(.10+.9*(B.hit||0)*(i>1?1:.4)+.05*Math.abs(B.spd||0)*(i>1?.5:.1)),-1.5*k,4.2*k);const a=A.getComponent(i),l=L.getComponent(i);A.setComponent(i,Math.max(h,a-dt*(.022*k+.05*Math.max(0,a-h))));L.setComponent(i,Math.max(h-.05*k,l-dt*(.28*k+.45*Math.max(0,l-h))))}}
G.scafoBagna=moScafo;
function moEffetti(dt){const eco=lv>=6;if(!PICC.on)moScafo(dt);
 // imbarca quando l'acqua passa la murata: sonde sui fianchi di poppa e al centro
 for(const i of[0,2,3,5,6,8]){const p=pts[i].l;mo1.set(Math.sign(p.x)*2.7,1.95,p.z).applyQuaternion(B.q).add(B.p);const q=waterAt(i)-mo1.y;if(q>.75&&moFr<=0&&cur>.42&&(G.qm??1)>.6)moFrangente(Math.sign(p.x),q);if(q>0&&(G.qm??1)>.3){moAc.vol=Math.min(.24,moAc.vol+Math.min(q,1.2)*.22*dt);moAc.tu=Math.min(1,moAc.tu+dt*2)}}
 if(B.hit>.3&&!moIn){moIn=1;moAc.imbarca(.03+.05*Math.min(1,B.hit));moBagna(.35+.6*B.hit);if(B.hit>.4)moProra(B.hit*.7)}if(B.hit<.1)moIn=0;moAc.passo(dt);
 // cascatelle: scorre dal lato dove sta l'acqua
 {const c=moCa,F=c.F;let q=0;for(let i=0;i<c.n;i++){const k=c.k[i];let v=0;if(k[0]===0){const d=k[2]<-3.4?moAc.fondo(k[1]*2.4,k[2]):moAc.vol*(moAc.sx*k[1]>-.05?.9:.2);v=clamp(d*5.5,0,1.3)}else if(k[0]===1)v=.75+.45*Math.abs(S.thr)+.12*Math.sin(time*7);else v=SKU.rain.value*.55;F[i]+=(v-F[i])*Math.min(1,dt*5);if(F[i]<.012)F[i]=0;q=Math.max(q,F[i])}c.M.visible=q>.01&&!eco;if(moVe?.visible){const l=uLaC.value;moVe.material.color.copy(pal.fog).multiplyScalar(1.2);moVe.material.color.r+=l.x*.05;moVe.material.color.g+=l.y*.05;moVe.material.color.b+=l.z*.05}c.g.instanceCount=c.n;c.f.needsUpdate=true;moCa.M.material.uniforms.dv.value.copy(moA);B.dr=Math.max(B.dr||0,Math.min(2.6,moAc.vol*20));
  // l'acqua che sbatte contro la murata salta su
  if(moAc.vol>.03&&Math.abs(moAc.vx)>.35&&!eco){const s=Math.sign(moAc.sx);if(moAc.vx*s>.35&&Math.random()<dt*60)for(let i=0;i<3;i++){const z=rnd(-3.8,-10.4);mo1.set(s*(moLarg(z)),1.25+moAc.dm*.6,z).applyMatrix4(boat.matrixWorld);emit(mo1.x,mo1.y,mo1.z,B.v.x+rnd(1,-1),B.v.y+rnd(3.6,1.4),B.v.z+rnd(1,-1),rnd(.9,.4),Math.random()<.75?1:0)}}}
 // gocce che si staccano dal bordo del tetto
 if(SKU.rain.value>.15&&lv<5&&Math.random()<dt*26*SKU.rain.value){const s=Math.random()<.5?1:-1;mo1.set(s*2.0,5.82,rnd(3.8,-.8)).applyMatrix4(boat.matrixWorld);emit(mo1.x,mo1.y,mo1.z,B.v.x,B.v.y-.4,B.v.z,.8,1)}
  moFr-=dt;
 // vetri della plancia bagnati dagli spruzzi
 moBa=Math.max(0,moBa-dt*.13);uBa.value=Math.max(SKU.rain.value,moBa*.85);
 // fumo: grigio al minimo, scuro sotto sforzo, nero se lo scafo e' malmesso
 {const u=U0(),h=u?u.hull:moPG().hull??100,da=clamp((62-h)/45,0,1),th=Math.abs(S.thr);G.fuK=.20+.08*th+.17*da;G.fuN=1+1.5*da;
 // luci che ballano dopo una botta, e ogni tanto se lo scafo e' malandato
  if(moLu>0){moLu-=dt;if((moLuT-=dt)<0){moLuT=rnd(.16,.03);if(S.bolt!==false&&Math.random()<.62)lightK*=rnd(.35,.02)}}else if(u&&h<45&&modo==='uscita'&&Math.random()<dt*.09)moLu=rnd(.9,.25)}
}
G.ogni.push(dt=>{if(nave.visible)return moPasso(dt);const tf=mWake.uniforms.tf.value;for(let i=0;i<moSc;i++)tf[i].w=0;moSc=0});moPrepara();G.mo={PZ,vetro:moVetro,T:moT,N:moN,F:moF,ac:moAc,ca:moCa,G:moG,A:moA,ms:()=>moMs,colpo:(R,c,s,h)=>G.di('colpo',R,c,s,h)};
