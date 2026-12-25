/* Generatore dei pezzi della barca: serve solo all'esportazione per Blender (esporta.js), nella pagina non finisce.
   TAG da' un nome ai pezzi che si muovono, si staccano o compaiono con i miglioramenti; MOD e' il modello (0 Maestrale, 1 Tramontana, 2 Levante) */
const parts={},MOD=cfg.mod|0;let RAW=0,TAG='',DEN=0,OFF=null;
/* suPl(f): f disegna nelle coordinate della plancia del Maestrale e tutto finisce dove sta quella di questo modello; con(o,f) sposta di o */
const con=(o,f)=>{const v=OFF;OFF=o;f();OFF=v},suPl=f=>con(PLOV[MOD],f);
const inDen=f=>{const o=DEN;DEN=1;f();DEN=o};   // pezzi dentro la cabina: maglie a parte, senza pioggia
const tg=(t,f)=>{const o=TAG;TAG=t;f();TAG=o};
const raw=f=>(...a)=>{RAW=1;f(...a);RAW=0};
function add(m,g,p=[0,0,0],r=[0,0,0],keepUV){if(g.index)g=g.toNonIndexed();if(r[0]||r[1]||r[2])g.applyMatrix4(new T.Matrix4().makeRotationFromEuler(new T.Euler(...r)));g.translate(...p);
 if(!keepUV){const P=g.attributes.position,Q=g.attributes.normal,u=g.attributes.uv;for(let i=0;i<P.count;i++){const ax=Math.abs(Q.getX(i)),ay=Math.abs(Q.getY(i)),az=Math.abs(Q.getZ(i));let a,b;if(ax>=ay&&ax>=az){a=P.getZ(i);b=P.getY(i)}else if(ay>=az){a=P.getX(i);b=P.getZ(i)}else{a=P.getX(i);b=P.getY(i)}u.setXY(i,a*.21+.13,b*.21+.37)}}
 if(OFF)g.translate(...OFF);g.userData={raw:RAW,uv:keepUV?1:0,tag:TAG,den:DEN};(parts[m]??=[]).push(g)}
const sg=x=>Math.max(1,Math.min(14,Math.ceil(x/.36)));
const box=(m,w,h,d,p,r)=>add(m,new T.BoxGeometry(w,h,d,sg(w),sg(h),sg(d)),p,r);
const cyl=(m,r0,r1,h,p,r,s=20)=>add(m,new T.CylinderGeometry(r0,r1,h,s,sg(h)),p,r);
const tor=(m,r,t,p,q)=>add(m,new T.TorusGeometry(r,t,10,28),p,q);
function rod(m,a,b,r=.03){const A=V3(...a),B=V3(...b),L=A.distanceTo(B),g=new T.CylinderGeometry(r,r,L,r>.06?22:r>.022?12:8,sg(L*.5));g.applyQuaternion(new T.Quaternion().setFromUnitVectors(V3(0,1,0),B.clone().sub(A).normalize()));const c=A.add(B).multiplyScalar(.5);add(m,g,[c.x,c.y,c.z])}
function tube(m,pts,r,n=90){RAW=1;add(m,new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>V3(...p))),n,r,r>.05?16:10));RAW=0}
function grid(nu,nv,f,uvf){const P=[],U=[],I=[];for(let i=0;i<=nu;i++)for(let j=0;j<=nv;j++){const p=f(i/nu,j/nv);P.push(...p);U.push(...(uvf?uvf(p,i/nu,j/nv):[i/nu,j/nv]))}for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const a=i*(nv+1)+j,b=a+nv+1;I.push(a,b,a+1,b,b+1,a+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return g}
function flip(g){const a=g.index.array;for(let i=0;i<a.length;i+=3){const t=a[i];a[i]=a[i+1];a[i+1]=t}g.computeVertexNormals();return g}
const dk=t=>hu.sg&&t>hu.gt+.045?sheer(t)-.30:bordoB(t)-.95,ponte=z=>{let t=.8;for(let i=0;i<8;i++)t=tAt(z,dk(t));return dk(t)+.05};
// cavi e cime: tubo con trefoli; uv.x conta i passi dell'intreccio
function rope(m,pts,r,n,sm=7,closed){const c=new T.CatmullRomCurve3(pts.map(p=>V3(...p)),!!closed),L=c.getLength(),g=new T.TubeGeometry(c,n||Math.ceil(L/.08),r,sm,!!closed),u=g.attributes.uv,k=Math.round(L/(r*5.5));for(let i=0;i<u.count;i++)u.setX(i,u.getX(i)*k);RAW=1;add(m,g,undefined,undefined,1);RAW=0}
const line=(m,a,b,r,sag=0)=>rope(m,[0,.25,.5,.75,1].map(t=>[lerp(a[0],b[0],t),lerp(a[1],b[1],t)-sag*4*t*(1-t),lerp(a[2],b[2],t)]),r,24);
const nut=(p,ax,r=.017,m='steel')=>add(m,new T.CylinderGeometry(r,r*1.1,.022,6),p,ax==='x'?[0,0,Math.PI/2]:ax==='z'?[Math.PI/2,0,0]:[0,0,0]);
const rbox=(m,w,h,d,p,r,b=.03)=>{const s=new T.Shape(),x=w/2-b,y=h/2-b;s.moveTo(-x,-h/2);s.lineTo(x,-h/2);s.quadraticCurveTo(w/2,-h/2,w/2,-y);s.lineTo(w/2,y);s.quadraticCurveTo(w/2,h/2,x,h/2);s.lineTo(-x,h/2);s.quadraticCurveTo(-w/2,h/2,-w/2,y);s.lineTo(-w/2,-y);s.quadraticCurveTo(-w/2,-h/2,-x,-h/2);const e=Math.min(b*.5,d*.3),g=new T.ExtrudeGeometry(s,{depth:d-2*e,bevelEnabled:true,bevelSize:e,bevelThickness:e,bevelOffset:-e,bevelSegments:2,curveSegments:4});g.translate(0,0,-d/2+e);add(m,g,p,r)};
function tyre(p,ry){RAW=1;const g=new T.TorusGeometry(.36,.135,16,156),P=g.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),R=Math.hypot(x,y),a=Math.atan2(y,x);let k=R;if(R>.42&&Math.abs(z)<.1)k=.485-(Math.abs(Math.sin(a*26+(z>0?.8:0)))<.33?.022:0)-(Math.abs(Math.abs(z)-.04)<.014?.018:0);const zz=clamp(z,-.105,.105);P.setXYZ(i,x*k/R,y*k/R,zz)}g.computeVertexNormals();add('rubber',g,p,[0,ry,0]);add('rubber',new T.TorusGeometry(.245,.02,8,40),[p[0],p[1],p[2]],[0,ry,0]);RAW=0}
function chain(a,b,n,r=.05){RAW=1;const A=V3(...a),B=V3(...b),d=B.clone().sub(A),q=new T.Quaternion().setFromUnitVectors(V3(1,0,0),d.clone().normalize());for(let i=0;i<n;i++){const g=new T.TorusGeometry(r,r*.27,8,16);g.scale(1.45,1,1);if(i%2)g.rotateX(Math.PI/2);g.applyQuaternion(q);const c=A.clone().addScaledVector(d,(i+.5)/n);add('steel',g,[c.x,c.y,c.z])}RAW=0}
function crateBox(m,p,ry,fill){const W=.86,H=.3,D=.56,q=new T.Euler(0,ry,0),pl=(w,h,d,x,y,z)=>{const v=V3(x,y,z).applyEuler(q);rbox(m,w,h,d,[p[0]+v.x,p[1]+v.y,p[2]+v.z],[0,ry,0],.015)};pl(W,.03,D,0,-H/2,0);for(const s of[1,-1]){pl(W,H,.028,0,0,s*D/2);pl(.028,H,D,s*W/2,0,0);pl(W+.05,.035,.05,0,H/2,s*D/2);pl(.05,.035,D+.05,s*W/2,H/2,0);for(let i=-2;i<3;i++)pl(.022,H*.8,.018,i*.17,-.02,s*(D/2+.018));pl(W,.022,.02,0,.05,s*(D/2+.018));pl(.014,.05,.2,s*(W/2+.016),.06,0)}
 if(fill)for(let i=0;i<26;i++){const g=new T.SphereGeometry(1,8,6);g.scale(rnd(.17,.12),rnd(.03,.022),rnd(.05,.035));const v=V3(rnd(.27,-.27),rnd(.06,-.02),rnd(.18,-.18)).applyEuler(q);add('steel',g,[p[0]+v.x,p[1]+v.y,p[2]+v.z],[rnd(.3,-.3),rnd(3),rnd(.3,-.3)])}}
function buoy(m,p,r,rot){add(m,new T.SphereGeometry(r,26,18),p,rot);add('blue',new T.CylinderGeometry(r*.2,r*.42,r*.45,16),[p[0],p[1]+r*1.02,p[2]]);tor('blue',r*.13,r*.055,[p[0],p[1]+r*1.33,p[2]])}
/* listello che segue il bordo dello scafo: o altezza dal bordo, pr profilo chiuso [in fuori, in su] che parte in basso fuori e sale; facce separate, cosi' gli spigoli restano vivi */
/* ascissa lungo lo scafo: piu' fitta a prua e, con la poppa tonda, anche dove gira la poppa */
const passo=(u,e)=>hu.rt?(u<.28?hu.rt*Math.pow(u/.28,2.3):hu.rt+(1-hu.rt)*(1-Math.pow(1-(u-.28)/.72,e))):1-Math.pow(1-u,e);
function listello(m,s,o,pr,t0=0,t1=.985,n=110,e=0,yf=sheer){const C=Array.from({length:n+1},(_,i)=>{const t=lerp(t0,t1,passo(i/n,1.7)),y=yf(t)+o;return[s*(halfW(t,y)+e),y,zAt(t,y)]}),Q=(i,k)=>{const p=C[i],c=C[Math.max(0,i-1)],d=C[Math.min(n,i+1)],tz=d[2]-c[2],tx=d[0]-c[0],L=Math.hypot(tz,tx)||1;return[p[0]+s*Math.abs(tz)/L*k[0],p[1]+k[1],p[2]-s*tx/L*k[0]]};RAW=1;
 for(let q=0;q<pr.length;q++){const a=pr[q],b=pr[(q+1)%pr.length],g=grid(n,1,(u,v)=>Q(Math.round(u*n),v?b:a));add(m,s>0?flip(g):g)}
 {const P=[];for(let k=1;k<pr.length-1;k++)for(const j of s<0?[0,k,k+1]:[0,k+1,k])P.push(...Q(0,pr[j]));const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(new Float32Array(P.length/3*2),2));g.computeVertexNormals();add(m,g)}RAW=0}
/* materiali che cambiano col modello: arco di poppa, bozzelli, oblo', porta di poppa, corrimano */
const ARC=MOD===2?'white':'orange',BOZ=MOD===2?'legno':'orange',OBL=MOD===2?'ottone':'steel',POR=MOD===2?'legno':'steel',COR=['white','inox','legno'][MOD];
{ // scafo
 const uvH=p=>[tAt(p[2],p[1]),(p[1]+2)/6.4];
 for(const s of[1,-1]){
  const side=grid(MOD?190:130,26,(t,v)=>{t=(hu.rt?0:.0001)+passo(t,1.9)*.9998;const y=lerp(KEEL,sheer(t),Math.pow(v,1.25));return[s*halfW(t,y),y,zAt(t,y)]},uvH);RAW=1;add('hull',s>0?flip(side):side,undefined,undefined,1);RAW=0;
  const L=(o,r,m,t0=0,t1=1)=>tube(m,Array.from({length:40},(_,i)=>{const t=lerp(t0,t1,1-Math.pow(1-i/39,1.8)),y=sheer(t)+o;return[s*(halfW(t,y)+(o<0?.03:-.06)),y,zAt(t,y)]}),r);
  if(MOD===0){L(.02,.085,'white');L(-.72,.075,'dark',0,.97)}
  else if(MOD===1){L(.02,.085,'white');L(-.72,.088,'rubber',0,.985);L(-.30,.026,'white',0,.985);for(const[o,r,m]of[[-.72,.088,'rubber'],[-.30,.026,'white']])for(const t of[0,.985]){const y=sheer(t)+o,g=new T.SphereGeometry(r,20,14);RAW=1;add(m,g,[s*(halfW(t,y)+.03),y,zAt(t,y)]);RAW=0}bulbo(s);
   // battagliola d'acciaio lucido sul capo di banda, da mezza barca a poppa
   const Q=(t,h)=>{const y=sheer(t);return[s*(halfW(t,y)-.07),y+h,zAt(t,y)]};for(const h of[.24,.44])tube('inox',Array.from({length:24},(_,i)=>Q(lerp(.085,.30,i/23),h)),h>.3?.024:.014,70);for(let i=0;i<6;i++){const t=lerp(.085,.30,i/5);rod('inox',Q(t,.08),Q(t,.44),.018);cyl('inox',.045,.045,.014,Q(t,.108),0,14)}}
  else{ // legno: capo di banda a tavolone, trincarino, due cinte col ferro mezzo tondo
   listello('legno',s,0,[[.07,.012],[.07,.088],[-.23,.088],[-.23,.012]]);for(const[o,h,e]of[[-.72,.075,.085],[-.33,.05,.06]]){listello('legno',s,o,[[-.01,-h-.012],[e,-h],[e,h],[-.01,h+.012]]);listello('steel',s,o,[[e-.005,-.020],[e+.014,-.012],[e+.014,.012],[e-.005,.020]],0,.98)}
   listello('legno',s,.012,[[.04,0],[.04,.055],[-.15,.055],[-.19,0]],.004,.972,110,-.12,dk)}
  for(const[q,z]of[-7.4,-3.6,.4].entries()){if(MOD){parabordo(s,q,z);continue}TAG='gom'+(s>0?'P':'M')+q;const t=tAt(z,1.1);const x=s*(halfW(t,1.45)+.14);perno(TAG,[s*(halfW(t,sheer(t))+.03),sheer(t)+.06,z]);tyre([x,.93,z],Math.PI/2);for(const o of[-.05,.05])rope('rope',[[x+s*.0,1.2,z+o],[x+s*.02,1.45,z+o*1.6],[s*(halfW(t,sheer(t))+.03),sheer(t)+.06,z+o*2],[s*(halfW(t,sheer(t))-.12),sheer(t)+.09,z+o*2],[s*(halfW(t,sheer(t))-.2),sheer(t)-.25,z+o*2]],.02);TAG=''}
  for(const z of SCUP){const t=tAt(z,.95),y=sheer(t)-.8,x=halfW(t,y);box('dark',.05,.13,.62,[s*(x+.0),y,z]);for(const o of[-.34,.34])box('red',.07,.19,.03,[s*(x+.01),y,z+o])}
  for(let i=0;i<(MOD===1?16:24);i++){const t=.03+i*.039,y=dk(t),w=halfW(t,y+.02)+.02,z=zAt(t,y+.02);if(MOD===2)box('legno',.10,.90,.105,[s*(w-.13),y+.43,z]);else{box('white',.085,.88,.02,[s*(w-.12),y+.42,z]);box('white',.02,.88,.08,[s*(w-.2),y+.42,z])}}
  // battagliola di prua
  TAG=s>0?'batP':'batM';const top=[];for(let i=0;i<9;i++){const t=.72+i*.034,y=sheer(t),x=s*Math.max(.02,halfW(t,y)-.08),z=zAt(t,y);rod('white',[x,y,z],[x,y+.62,z],.025);top.push([x,y+.62,z])}tube(COR,top,MOD===2?.036:.03,50);tube('white',top.map(p=>[p[0],p[1]-.3,p[2]]),.018,50);TAG='';
 }
 RAW=1;if(MOD!==2)add('hull',flip(grid(18,10,(u,v)=>{const y=lerp(KEEL,sheer(0),v);return[(u*2-1)*halfW(0,y),y,-HL]},p=>[.034+.008*p[0],(p[1]+2)/6.4])),undefined,undefined,1);
 if(MOD===1)ponte1();else add('deck',(grid(MOD?130:90,12,(t,u)=>{t=MOD?.006+passo(t,1.15)*.984:.004+t*.985;const y=dk(t);return[(u*2-1)*Math.max(0,halfW(t,y)-.1),y+.05*(1-(u*2-1)**2),zAt(t,y)]})));RAW=0;
 if(MOD<2)box('white',2*halfW(0,1.5)-.24,.9,.12,[0,1.45,-10.85]);
 if(MOD===2)dritto();if(MOD===1)tube('steel',Array.from({length:26},(_,i)=>{const y=lerp(-1.85,sheer(1)+.06,i/25);return[0,y,zBow(y)-.012]}),.062,90);
 // paraonde davanti alla tuga
 if(!MOD)box('white',3.0,.75,.1,[0,1.95,6.1],[-.25,0,0]);
}
/* dritto di prua in legno che spunta sopra il bordo, con la testa ferrata */
function dritto(){const top=sheer(1)+.62,zz=y=>zBow(Math.min(y,3.9))+Math.max(0,y-3.9)*.20,c=[[.08,.15],[-.08,.15],[-.08,-.14],[.08,-.14]];RAW=1;for(let q=0;q<4;q++)add('legno',grid(64,1,(u,v)=>{const y=lerp(-1.75,top,u),k=c[(q+v)%4];return[k[0],y,zz(y)+k[1]]}));RAW=0;box('ottone',.19,.045,.33,[0,top+.015,zz(top)+.005]);for(const y of[1.2,2.0,2.8,3.6])for(const s of[1,-1])nut([s*.085,y,zz(y)+.02],'x',.022);
 // bitta di prua: due colonne e una traversa
 const y0=ponte(8.45);for(const s of[1,-1])rbox('legno',.15,.80,.15,[s*.24,y0+.31,8.45],0,.02);rbox('legno',.86,.13,.13,[0,y0+.47,8.45],0,.02)}
/* ───── Plancia: pareti vere con le finestre aperte, fodere interne, vetri, arredi ─────
   u,v,n sono gli assi del pannello: n guarda sempre fuori */
const PLM=[{fx:[-1.46,-.73,0,.73,1.46],fw:.62,fh:1.02,fr:.05,fy:4.86,sz:[3.0,2.0,1.0],sw:.84,sh:.95,sr:.05,mu:'white',co:'dark',fo:'crate',am:.42},
 {fx:[-1.21,0,1.21],fw:1.12,fh:1.10,fr:.13,fy:4.84,sz:[2.62,1.16],sw:1.32,sh:.98,sr:.13,mu:'white',co:'dark',fo:'crate',am:.72},
 {fx:[-1.16,0,1.16],fw:.98,fh:.90,fr:.17,fy:4.88,sz:[2.95,1.90,.92],sw:.80,sh:.84,sr:.15,mu:'legno',co:'legno',fo:'legno',am:.66}][MOD];
const RA_=Math.atan2(.4,2.45),CA_=Math.cos(RA_),SA_=Math.sin(RA_),ZDP=-.19;
const PAR={d:new T.Matrix4().makeBasis(V3(1,0,0),V3(0,CA_,SA_),V3(0,-SA_,CA_)).setPosition(0,3.3-SA_*.06,3.55+CA_*.06),
 P:new T.Matrix4().makeBasis(V3(0,0,-1),V3(0,1,0),V3(1,0,0)).setPosition(1.91,3.3,0),M:new T.Matrix4().makeBasis(V3(0,0,1),V3(0,1,0),V3(-1,0,0)).setPosition(-1.91,3.3,0),
 r:new T.Matrix4().makeBasis(V3(-1,0,0),V3(0,1,0),V3(0,0,-1)).setPosition(0,3.3,-.72)};
/* rettangolo coi cantoni tondi, come sagoma o come foro */
const rr=(s,[x,y,w,h,r])=>{const a=w/2,b=h/2,H=Math.PI/2;r=Math.min(r,a*.98,b*.98);s.moveTo(x-a+r,y-b);s.lineTo(x+a-r,y-b);s.absarc(x+a-r,y-b+r,r,-H,0);s.lineTo(x+a,y+b-r);s.absarc(x+a-r,y+b-r,r,0,H);s.lineTo(x-a+r,y+b);s.absarc(x-a+r,y+b-r,r,H,2*H);s.lineTo(x-a,y-b+r);s.absarc(x-a+r,y-b+r,r,2*H,3*H);return s};
const estr=(m,s,n0,n1,M,rw=1)=>{const g=new T.ExtrudeGeometry(s,{depth:n1-n0,bevelEnabled:false,curveSegments:5,steps:1});g.translate(0,0,n0);g.applyMatrix4(M);const o=RAW,e=DEN;RAW=rw;if(n1<-.0705)DEN=1;add(m,g);RAW=o;DEN=e};
const pann=(m,sag,fori,n0,n1,M)=>{const s=new T.Shape(sag.map(p=>new T.Vector2(...p)));for(const f of fori)s.holes.push(rr(new T.Path(),f));estr(m,s,n0,n1,M)};
const cornice=(m,f,d,n0,n1,M)=>{const s=rr(new T.Shape(),[f[0],f[1],f[2]+2*d,f[3]+2*d,f[4]+d]);s.holes.push(rr(new T.Path(),f));estr(m,s,n0,n1,M)};
const vetro=(f,n,M)=>{const g=new T.ShapeGeometry(rr(new T.Shape(),f),5);g.translate(0,0,n);g.applyMatrix4(M);RAW=1;add('vetro',g,undefined,undefined,1);RAW=0};
/* trave scatolata da a a b, larga w e alta h */
const trave=(m,a,b,w,h,b0=.02)=>{const A=V3(...a),B=V3(...b),d=B.clone().sub(A),L=d.length(),z=d.clone().normalize(),x=V3(1,0,0).cross(z).length()<.05?V3(0,0,1):V3(1,0,0),y=z.clone().cross(x).normalize();x.copy(y).cross(z);const s=rr(new T.Shape(),[0,0,w,h,b0]),g=new T.ExtrudeGeometry(s,{depth:L,steps:Math.max(1,Math.ceil(L/.4)),bevelEnabled:false,curveSegments:3});g.applyMatrix4(new T.Matrix4().makeBasis(x,y,z).setPosition(A));RAW=1;add(m,g);RAW=0};
/* barra a led con le alette dietro: guarda verso z+, rx la inclina in giu' */
const led=(p,w,rx,ry=0)=>{const e=new T.Euler(rx,ry,0,'YXZ'),M=new T.Matrix4().makeRotationFromEuler(e).setPosition(...p),f=(m,a,b,c,x,y,z,r=.01)=>{const g=new T.ExtrudeGeometry(rr(new T.Shape(),[0,0,a,b,r]),{depth:c,bevelEnabled:false,curveSegments:3});g.translate(x,y,z-c/2);g.applyMatrix4(M);RAW=1;add(m,g);RAW=0};f('dark',w,.13,.07,0,0,0,.02);f('steel',w+.02,.15,.012,0,0,.036,.02);for(let k=0;k<Math.round(w/.05);k++)f('dark',.012,.12,.05,-w/2+.03+k*.05,0,-.055,.004)};
/* fumaioli dei modelli nuovi: p(giro 0-1, altezza 0-1, in fuori) */
const FUM={1:{h:1.95,p:(u,v,o=0)=>{const a=u*2*Math.PI,c=Math.cos(a),q=Math.sin(a),k=1-.05*v;return[(.49*k+o)*Math.sign(q)*Math.abs(q)**.28,3.3+1.95*v,-1.88-.20*v+(.68*k+o)*Math.sign(c)*Math.abs(c)**.28]}},
 2:{h:2.45,p:(u,v,o=0)=>{const a=u*2*Math.PI,r=.265-.03*v+o;return[r*Math.sin(a),3.3+2.45*v,-1.88-.10*v+r*Math.cos(a)]}}};
function fumaiolo(){const F=FUM[MOD].p,G=(m,v0,v1,o,n=6)=>{RAW=1;add(m,grid(56,n,(u,v)=>F(u,lerp(v0,v1,v),o)));RAW=0},orlo=(m,v,r,o=.008)=>tube(m,Array.from({length:57},(_,i)=>F(i/56,v,o)),r,112),fondo=(v,i)=>{const zc=F(0,v,0)[2]+(F(.5,v,0)[2]-F(0,v,0)[2])/2;RAW=1;add('dark',grid(56,2,(u,w)=>F(u,lerp(1,v,w),-i)));add('dark',grid(56,1,(u,w)=>{const p=F(u,v+.005,-i);return[p[0]*(1-w),p[1],lerp(p[2],zc,w)]}));RAW=0;return zc};
 if(MOD===1){G('orange',0,.86,0,8);G('dark',.86,1,.006,2);G('white',.50,.52,.008,1);G('blue',.52,.70,.008,2);G('white',.70,.72,.008,1);const zc=fondo(.90,.03);orlo('steel',.015,.02,.012);orlo('dark',.86,.016,.012);orlo('dark',1,.024,.004);
  for(const[x,r,h]of[[-.17,.105,.42],[.17,.075,.32]]){cyl('inox',r,r,h+.3,[x,5.05+h/2,zc-.05],0,24);tor('inox',r,.011,[x,5.2+h,zc-.05],[Math.PI/2,0,0])}
  for(const s of[1,-1]){const X=y=>.49*(1-.05*(y-3.3)/1.95);rbox('dark',.02,.46,.62,[s*(X(3.8)+.004),3.80,-1.95],0,.008);for(let i=0;i<9;i++)box('orange',.03,.010,.60,[s*(X(3.8)+.022),3.60+i*.05,-1.95],[0,0,s*-.6]);for(let i=0;i<5;i++)nut([s*(X(4.1)+.01),4.12,-2.35+i*.2],'x',.012)}
  rbox('steel',.46,.86,.03,[0,3.86,-2.62],[.05,0,0],.05);rod('steel',[.16,3.78,-2.66],[.16,3.96,-2.665],.012)}
 else{G('buff',0,.80,0,8);G('dark',.80,1,.006,2);G('white',.60,.64,.006,1);G('white',.70,.74,.006,1);G('orange',.64,.70,.006,1);fondo(.93,.02);for(const v of[.02,.30,.80])orlo(v>.7?'ottone':'steel',v,.014,.006);orlo('ottone',1,.018,.002);cyl('buff',.36,.38,.06,[0,3.35,-1.88],0,32);for(let k=0;k<10;k++)nut([Math.cos(k*.628)*.32,3.385,-1.88+Math.sin(k*.628)*.32],'y',.014);
  cyl('steel',.035,.035,1.5,[.30,4.25,-1.93],0,14);for(const y of[3.7,4.7])box('steel',.12,.02,.05,[.25,y,-1.93]);
  for(const a of[.6,2.55,4.7])line('wire',[Math.cos(a)*.25,5.05,-1.97+Math.sin(a)*.25],[Math.cos(a)*1.02,3.36,-1.9+Math.sin(a)*(a>4?1.25:1.0)],.008)}}
/* profilo (z,y) tirato lungo x */
const lungo=(m,pts,x0,x1)=>{const s=new T.Shape(pts.map(p=>new T.Vector2(...p))),g=new T.ExtrudeGeometry(s,{depth:x1-x0,steps:Math.max(1,Math.round((x1-x0)/.4)),bevelEnabled:false});g.translate(0,0,-(x1-x0)/2);g.rotateY(-Math.PI/2);g.translate((x0+x1)/2,0,0);add(m,g)};
const pt=(M,u,v,n)=>V3(u,v,n).applyMatrix4(M).toArray();
function plancia(){const W=PLM,vy=y=>y-3.3,vf=y=>(y-3.3)/CA_,TOP=2.45,
  fd=W.fx.map(x=>[x,vf(W.fy),W.fw,W.fh,W.fr]),por=s=>[-s*ZDP,vy(4.93),.44,.56,.07],lat=s=>[...W.sz.map(z=>[-s*z,vy(4.88),W.sw,W.sh,W.sr]),por(s)],die=[[-.95,vy(4.92),.86,.74,W.sr],[.95,vy(4.92),.86,.74,W.sr]];
 const sm=(f,d)=>[f[0],f[1],f[2]-2*d,f[3]-2*d,f[4]];
 // davanti
 pann(W.mu,[[-1.91,0],[1.91,0],[1.91,TOP/CA_],[-1.91,TOP/CA_]],fd,-.07,0,PAR.d);pann(W.fo,[[-1.83,.96],[1.83,.96],[1.83,2.42],[-1.83,2.42]],fd.map(f=>sm(f,.012)),-.088,-.071,PAR.d);
 for(const f of fd){cornice(W.co,f,.038,-.004,.022,PAR.d);cornice(MOD===2?'ottone':'steel',sm(f,.012),.020,-.100,-.086,PAR.d);vetro(sm(f,-.006),-.036,PAR.d)}
 if(MOD===1){pann('blue',[[-1.905,vf(3.80)],[1.905,vf(3.80)],[1.905,vf(4.08)],[-1.905,vf(4.08)]],[],.001,.012,PAR.d);for(const s of[1,-1])box('blue',.014,.28,3.10,[s*1.914,3.94,2.02])}
 // fianchi con la porta
 for(const s of[1,-1]){const M=s>0?PAR.P:PAR.M,zf=(y,d)=>3.55+.4*(y-3.3)/2.45+.03-d,q=(z,y)=>[-s*z,vy(y)],or=a=>s>0?a.reverse():a,F=lat(s);
  pann(W.mu,or([q(-.72,3.3),q(zf(3.3,0),3.3),q(zf(5.75,0),5.75),q(-.72,5.75)]),F,-.07,0,M);
  pann(W.fo,or([q(-.64,4.30),q(zf(4.30,.10),4.30),q(zf(5.71,.10),5.71),q(-.64,5.71)]),F.map(f=>sm(f,.012)),-.088,-.071,M);
  pann('legno',or([q(-.64,3.39),q(zf(3.39,.10),3.39),q(zf(4.30,.10),4.30),q(-.64,4.30)]),[],-.090,-.071,M);
  inDen(()=>{box('legno',.035,.045,3.34,[s*1.812,4.30,1.91]);box('legno',.03,.09,3.28,[s*1.812,3.44,1.87])});
  for(const f of F.slice(0,-1)){cornice(W.co,f,.042,-.004,.026,M);cornice(MOD===2?'ottone':'steel',sm(f,.012),.020,-.100,-.086,M);vetro(sm(f,-.006),-.036,M);
   for(const a of[-.36,0,.36])for(const e of[-1,1]){const p=pt(M,f[0]+e*(f[2]/2+.022),f[1]+a*W.sh,.028);nut(p,'x',.009)}
   {const p=pt(M,f[0],f[1]+f[3]/2+.075,.045);box(W.mu,.09,.022,f[2]+.12,p,[0,0,s*-.3])}}
  // battente della porta: cornice, vetro, cerniere, maniglia; dentro un pannello di legno
  {const f=por(s),D=[-s*ZDP,vy(4.375),.80,1.93,.07];const S=rr(new T.Shape(),D);S.holes.push(rr(new T.Path(),f));estr(W.mu,S,.004,.034,M);cornice(MOD===2?'legno':'white',D,.045,-.002,.020,M);cornice(W.co,f,.032,.034,.046,M);cornice('steel',sm(f,.012),.018,-.108,-.092,M);vetro(sm(f,-.006),-.030,M);
   const S2=rr(new T.Shape(),[D[0],D[1],.76,1.86,.05]);S2.holes.push(rr(new T.Path(),sm(f,.012)));estr('legno',S2,-.106,-.090,M);
   for(const y of[3.68,4.32,5.02]){cyl('steel',.016,.016,.12,[s*1.952,y,ZDP-.41],0,12);box('steel',.012,.09,.10,[s*1.948,y,ZDP-.36])}
   for(const o of[1,-1]){const X=o>0?s*1.944:s*1.804,q=o>0?s:-s;DEN=o<0?1:0;tube('steel',[[X,4.22,ZDP+.30],[X+q*.05,4.23,ZDP+.30],[X+q*.055,4.28,ZDP+.30],[X+q*.055,4.46,ZDP+.30],[X+q*.05,4.51,ZDP+.30],[X,4.52,ZDP+.30]],.011,24);cyl('steel',.03,.03,.015,[X,4.12,ZDP+.30],[0,0,Math.PI/2],16)}DEN=0}}
 // dietro
 pann(W.mu,[[-1.91,0],[1.91,0],[1.91,TOP],[-1.91,TOP]],die,-.07,0,PAR.r);pann(W.fo,[[-1.83,1.0],[1.83,1.0],[1.83,2.41],[-1.83,2.41]],die.map(f=>sm(f,.012)),-.088,-.071,PAR.r);pann('legno',[[-1.83,.09],[1.83,.09],[1.83,1.0],[-1.83,1.0]],[],-.090,-.071,PAR.r);inDen(()=>{box('legno',3.62,.045,.035,[0,4.30,-.622]);box('legno',3.62,.09,.03,[0,3.44,-.622])});
 for(const f of die){cornice(W.co,f,.042,-.004,.026,PAR.r);cornice(MOD===2?'ottone':'steel',sm(f,.012),.020,-.100,-.086,PAR.r);vetro(sm(f,-.006),-.036,PAR.r)}
 // tergicristalli: perno sopra il vetro, braccio e gomma puntati in giu', li fa girare la pagina
 for(const[i,f]of fd.entries()){const vt=f[1]+f[3]/2+.045,L=f[3]*.93;box('dark',.09,.07,.07,pt(PAR.d,f[0],vt,.045),[RA_,0,0]);TAG='ter'+i;perno(TAG,pt(PAR.d,f[0],vt,.05),[0,SA_,CA_]);{const a=(m,u0,v0,u1,v1,n,r)=>rod(m,pt(PAR.d,u0,v0,n),pt(PAR.d,u1,v1,n),r);cyl('steel',.016,.016,.05,pt(PAR.d,f[0],vt,.085),[Math.PI/2+RA_,0,0],10);a('dark',f[0],vt,f[0],vt-L*.62,.082,.0085);a('dark',f[0],vt-L*.60,f[0],vt-L*.66,.060,.011);a('steel',f[0],vt-L*.28,f[0],vt-L*1.0,.050,.0055);a('rubber',f[0],vt-L*.26,f[0],vt-L*1.02,.034,.0075)}TAG=''}
 tettoPl();inDen(arredi)}
/* tetto: piatto con gronda, con visiera, oppure bombato di legno */
function tettoPl(){
 if(MOD===0){box('roof',4.5,.14,5.6,[0,5.86,1.7]);box('dark',4.52,.06,5.62,[0,5.77,1.7])}
 else if(MOD===1){lungo('roof',[[-1.12,5.77],[4.52,5.77],[4.52,5.92],[-1.12,5.92]],-2.2,2.2);lungo('white',[[4.40,5.74],[4.92,5.60],[5.00,5.64],[4.98,5.72],[4.52,5.98],[4.40,5.98]],-2.24,2.24);for(const s of[1,-1])lungo('white',[[-1.16,5.74],[4.52,5.74],[4.52,5.98],[-1.16,5.98]],s*2.22-.04,s*2.22+.04);lungo('white',[[-1.20,5.74],[-1.12,5.74],[-1.12,5.98],[-1.20,5.98]],-2.26,2.26)}
 else{const a=(o,n=26)=>Array.from({length:n+1},(_,i)=>{const x=-2.16+4.32*i/n;return[x,5.79+o+.15*(1-(x/2.16)**2)]}),s=new T.Shape([...a(0),...a(.075).reverse()].map(p=>new T.Vector2(...p))),g=new T.ExtrudeGeometry(s,{depth:5.5,steps:13,bevelEnabled:false});g.translate(0,0,-1.1);add('roof',g);
  for(const z of[4.41,-1.11]){const b=new T.Shape([...a(-.10),...a(.09).reverse()].map(p=>new T.Vector2(...p))),h=new T.ExtrudeGeometry(b,{depth:.045,steps:1,bevelEnabled:false});h.translate(0,0,z-.022);RAW=1;add('legno',h);RAW=0}for(const e of[1,-1])box('legno',.05,.15,5.52,[e*2.17,5.78,1.65]);box('white',3.80,.10,4.7,[0,5.77,1.58])}}
/* Tramontana: albero a traliccio, quattro montanti con le diagonali */
function traliccio(){const q=(k,a,b)=>[a*lerp(.37,.14,k),lerp(5.93,10.45,k),.6+b*lerp(.31,.12,k)],A=[[1,1],[1,-1],[-1,-1],[-1,1]],N=9;for(const a of A){rod('white',q(0,...a),q(1,...a),.036);rbox('white',.17,.03,.17,[a[0]*.37,5.945,.6+a[1]*.31],0,.012);for(const x of[-.055,.055])for(const z of[-.055,.055])nut([a[0]*.37+x,5.97,.6+a[1]*.31+z],'y',.011)}
 for(let i=0;i<=N;i++){const k=(i/N)**.92,k1=((i+1)/N)**.92;for(let j=0;j<4;j++){const a=A[j],b=A[(j+1)%4];if(i)rod('white',q(k,...a),q(k,...b),.017);if(i<N)rod('white',(i+j)%2?q(k,...a):q(k,...b),(i+j)%2?q(k1,...b):q(k1,...a),.015)}}
 rbox('white',.40,.36,.035,[0,10.46,.6],[Math.PI/2,0,0],.04);cyl('white',.042,.05,.50,[0,10.72,.6],0,18);trave('white',[-1.5,9.2,.6],[1.5,9.2,.6],.09,.10,.018);trave('white',[-.9,10.3,.6],[.9,10.3,.6],.07,.075,.014);for(const s of[1,-1])rod('white',[s*.98,9.16,.6],[s*.20,8.55,.6],.020);
 // terrazzino dei radar con la ringhierina
 rbox('white',.86,.62,.03,[0,6.86,1.02],[Math.PI/2,0,0],.05);for(const s of[1,-1])rod('white',[s*.36,6.85,1.28],[s*.27,6.42,.86],.020)}
/* Levante: albero di legno con crocette, sartie e griselle, boma con la mezzana color ruggine serrata, picco, amantiglio e scotta */
function mezzana(){cyl('legno',.088,.150,5.05,[0,8.47,.6],0,30);for(const[y,r]of[[6.35,.147],[7.05,.138],[9.2,.110],[10.3,.096]]){cyl('ottone',r+.006,r+.008,.07,[0,y,.6],0,28)}{const g=new T.SphereGeometry(.10,24,14);g.scale(1,.55,1);RAW=1;add('ottone',g,[0,11.02,.6]);RAW=0}
 trave('legno',[-1.5,9.2,.6],[1.5,9.2,.6],.085,.075,.02);trave('legno',[-.9,10.3,.6],[.9,10.3,.6],.065,.06,.015);
 for(const s of[1,-1]){const S=(j,y)=>{const Z=j?-.85:.25,k=(9.2-y)/3.28;return[s*lerp(1.46,2.08,k),y,lerp(.6,Z,k)]};for(const j of[0,1]){line('wire',[s*.06,10.5,.6],[s*1.46,9.22,.6],.011);line('wire',S(j,9.2),S(j,5.92),.012);rod('ottone',S(j,6.02),S(j,6.36),.024);box('steel',.03,.16,.07,[s*2.09,5.90,j?-.86:.25])}for(let y=6.5;y<8.9;y+=.36){const a=S(0,y),b=S(1,y);rope('rope',[a,[(a[0]+b[0])/2,y-.025,(a[2]+b[2])/2],b],.011,10,6)}}
 const A=[0,6.92,.46],E=[0,7.30,-5.35],P=k=>[0,lerp(A[1],E[1],k),lerp(A[2],E[2],k)],L=5.82;{const g=new T.CylinderGeometry(.050,.068,L,24,14);g.rotateX(-Math.PI/2+Math.atan2(E[1]-A[1],L));g.translate(...P(.5));RAW=1;add('legno',g);RAW=0}for(const k of[.012,.5,.985]){const g=new T.CylinderGeometry(.073,.073,.05,22);g.rotateX(-Math.PI/2+.065);g.translate(...P(k));RAW=1;add('ottone',g);RAW=0}rod('steel',[0,6.92,.46],[0,6.92,.62],.03);
 // tela raccolta a pieghe sul boma, strozzata dai matafioni
 const M=[.10,.21,.32,.43,.54,.65,.76,.86];{const g=grid(150,44,(u,v)=>{const k=lerp(.035,.90,u),a=v*2*Math.PI,c=P(k);let r=.105+.115*Math.pow(Math.sin(Math.PI*Math.min(1,u*1.02+.02)),.45)*(1.1-.35*u);let w=1;for(const m of M)w-=.26*Math.exp(-(((k-m)/.0135)**2));const pi=.020*Math.sin(a*5+u*31+2*Math.sin(u*13))+.013*Math.sin(a*9-u*47)+.012*Math.sin(u*90+a*2);r=(r+pi*(.6+w*.6))*w;return[Math.cos(a)*r*.86,c[1]+.115+Math.sin(a)*r*1.12-.02*Math.sin(u*40),c[2]]},(p,u,v)=>[u*5,v*1.3]);RAW=1;add('vela',g,undefined,undefined,1);RAW=0}
 for(const m of M){const c=P(m);rope('rope',Array.from({length:16},(_,i)=>{const a=i/16*6.2832;return[Math.cos(a)*.150,c[1]+.075+Math.sin(a)*.190,c[2]+.012*Math.sin(a*2)]}),.012,44,6,1);rope('rope',[[.15,c[1]+.04,c[2]],[.17,c[1]-.10,c[2]+.02],[.155,c[1]-.24,c[2]-.01]],.009,12,5)}
 rod('legno',[0,7.44,.30],[0,7.66,-3.55],.042);line('wire',[0,10.25,.50],[0,7.36,-5.22],.010,.05);rope('rope',[[.05,10.2,.52],[.12,8.8,.5],[.10,7.6,.44],[.13,6.6,.42],[.12,6.15,.44]],.012,60);
 for(const s of[1,-1]){const a=[0,7.16,-5.2],b=[s*.52,4.44,-3.34];for(const o of[0,.03])line('rope',[a[0]+s*.03,a[1],a[2]+o],[b[0]+o*s,b[1],b[2]],.012,.02);const g=new T.SphereGeometry(.075,18,12);g.scale(.6,1.25,.95);RAW=1;add('legno',g,[b[0],b[1]+.02,b[2]]);RAW=0}{const g=new T.SphereGeometry(.09,18,12);g.scale(.6,1.2,.95);RAW=1;add('legno',g,[0,7.10,-5.2]);RAW=0}}
/* arredi: consolle, timone, leva, bussola, strumenti, carteggio, panca, sedile, orologio e barometro */
function arredi(){const O='ottone',L='legno',H=Math.PI/2;
 box('deck',3.62,.03,4.34,[0,3.385,1.42]);box(MOD===2?L:'crate',3.62,.02,4.36,[0,5.725,1.42]);for(let i=0;i<7;i++)box(L,3.60,.022,.05,[0,5.705,-.45+i*.62]);
 for(let i=0;i<8;i++)box(L,.98,.020,.058,[0,3.425,1.28+i*.088]);for(const x of[-.42,0,.42])box(L,.05,.018,.70,[x,3.408,1.585]);
 // consolle
 lungo(L,[[2.94,3.40],[2.94,3.50],[2.80,3.56],[2.74,4.10],[2.78,4.15],[3.64,4.15],[3.54,3.40]],-1.80,1.80);lungo('dark',[[2.71,4.12],[2.71,4.165],[3.16,4.345],[3.70,4.345],[3.70,4.12]],-1.81,1.81);
 rod(O,[-1.72,4.215,2.69],[1.72,4.215,2.69],.012);for(let i=0;i<7;i++){const x=-1.68+i*.56;if(Math.abs(x)>.2)rod(O,[x,4.15,2.72],[x,4.215,2.69],.009)}
 for(const[x,w]of[[-1.28,.80],[.0,.0],[1.28,.80]])if(w){rbox(L,w,.40,.02,[x,3.84,2.755],[-.11,0,0],.02);cyl(O,.012,.014,.03,[x+.3,3.86,2.73],[H,0,0],12)}
 // colonnina e ruota del timone (TAG timo: gira attorno al suo asse)
 rbox(L,.34,.84,.36,[0,3.82,2.60],0,.03);box(O,.36,.02,.38,[0,4.245,2.60]);cyl(O,.075,.085,.10,[0,4.20,2.40],[H-.26,0,0],20);
 {const C=V3(0,4.20,2.24),q=new T.Matrix4().makeRotationX(.26).setPosition(C),R=(m,g)=>{g.applyMatrix4(q);RAW=1;add(m,g);RAW=0};TAG='timo';perno('timo',[0,4.20,2.24],[0,-Math.sin(.26),Math.cos(.26)]);
  R(L,new T.TorusGeometry(.245,.021,12,56));for(const z of[-.017,.017]){const g=new T.TorusGeometry(.245,.006,6,56);g.translate(0,0,z);R(O,g)}
  const gi=new T.LatheGeometry([[.008,.030],[.011,.045],[.0105,.13],[.013,.15],[.0095,.165],[.0095,.262],[.014,.268],[.0145,.275],[.010,.284],[.0125,.310],[.0135,.335],[.010,.352],[.001,.358]].map(p=>new T.Vector2(...p)),10);for(let k=0;k<8;k++){const g=gi.clone();g.rotateZ(k*Math.PI/4);R(L,g)}
  {const g=new T.CylinderGeometry(.052,.052,.05,24);g.rotateX(H);R(L,g);const h=new T.CylinderGeometry(.030,.034,.066,20);h.rotateX(H);R(O,h)}TAG=''}
 // leva del gas (TAG leva) e telegrafo
 rbox('dark',.13,.10,.26,[-.47,4.26,2.70],[.36,0,0],.02);TAG='leva';perno('leva',[-.47,4.29,2.70],[1,0,0]);rod('steel',[-.47,4.29,2.70],[-.47,4.50,2.70],.0085);{const g=new T.SphereGeometry(.027,18,12);RAW=1;add('red',g,[-.47,4.515,2.70]);RAW=0}TAG='';
 rbox('dark',.13,.10,.20,[.47,4.26,2.72],[.36,0,0],.02);for(let k=0;k<3;k++)rod('steel',[.43+k*.04,4.31,2.70],[.43+k*.04,4.345,2.685],.005);
 // bussola a cupola
 cyl('dark',.115,.13,.05,[0,4.36,3.02],0,28);cyl(O,.098,.108,.06,[0,4.41,3.02],0,28);tor(O,.100,.009,[0,4.44,3.02],[H,0,0]);{const g=new T.SphereGeometry(.094,24,10,0,7,0,H);RAW=1;add('vetro',g,[0,4.44,3.02],undefined,1);RAW=0}
 // staffe e gusci degli schermi (radar, eco, carta): il vetro acceso lo mette la pagina
 for(const[x,z,ry]of[[-.70,3.10,.16],[.70,3.10,-.16],[1.30,2.98,-.42]]){const e=new T.Euler(.20,ry,0,'YXZ'),P=(a,b,c)=>V3(a,b,c).applyEuler(e).add(V3(x,4.60,z)).toArray();{const s=rr(new T.Shape(),[0,0,.52,.39,.025]);const g=new T.ExtrudeGeometry(s,{depth:.07,bevelEnabled:true,bevelSize:.008,bevelThickness:.008,bevelSegments:2,curveSegments:4});g.translate(0,0,-.015);g.applyMatrix4(new T.Matrix4().makeRotationFromEuler(e).setPosition(x,4.60,z));RAW=1;add('dark',g);RAW=0}
  for(const k of[-1,1]){const g=new T.CylinderGeometry(.022,.022,.03,14);g.rotateZ(H);g.applyMatrix4(new T.Matrix4().makeRotationFromEuler(e).setPosition(...P(k*.285,-.02,.03)));RAW=1;add('dark',g);RAW=0;rod('dark',P(k*.285,-.02,.03),P(k*.25,-.26,.05),.011)}for(let k=0;k<5;k++){const g=new T.CylinderGeometry(.010,.011,.016,10);g.rotateX(H);g.applyMatrix4(new T.Matrix4().makeRotationFromEuler(e).setPosition(...P(-.16+k*.08,-.178,-.026)));RAW=1;add(k===4?'red':'steel',g);RAW=0}}
 // quadro sopra i vetri: radio, spie, microfoni col cavo a spirale
 rbox('dark',2.5,.23,.30,[0,5.595,3.42],0,.02);for(const x of[-.86,.86]){rbox('dark',.34,.13,.03,[x,5.60,3.262],0,.012);for(let k=0;k<2;k++)cyl('steel',.018,.020,.022,[x+(k?.13:.085),5.585,3.24],[H,0,0],16);
  TAG='mic'+(x>0?0:1);perno(TAG,[x-.10+.16*Math.sign(x),5.62,3.23]);rope('rubber',Array.from({length:60},(_,i)=>{const k=i/59,a=i*1.05,c=Math.sin(k*Math.PI);return[x-.10+.16*k*Math.sign(x)+Math.cos(a)*.011,5.53-.26*c+Math.sin(a)*.004,3.235+Math.sin(a)*.011]}),.0042,240,5);rbox('dark',.055,.09,.035,[x-.10+.16*Math.sign(x),5.55,3.225],[.15,0,0],.012);TAG=''}
 for(let k=0;k<11;k++){const x=-.50+k*.10;cyl('steel',.007,.009,.03,[x,5.55,3.255],[H-.5*(k%3?1:-1),0,0],8)}
 // tientibene d'ottone sul soffitto
 for(const x of[-.62,.62]){rod(O,[x,5.60,.05],[x,5.60,2.95],.014);for(let k=0;k<4;k++){rod(O,[x,5.60,.10+k*.92],[x,5.715,.10+k*.92],.010);cyl(O,.026,.026,.01,[x,5.708,.10+k*.92],0,14)}}
 // plafoniera e lucina rossa
 cyl(O,.13,.14,.035,[0,5.695,.95],0,28);cyl(O,.055,.06,.03,[0,5.695,2.45],0,20);
 // tavolo di carteggio a sinistra
 rbox(L,.70,.74,1.16,[1.45,3.77,.98],0,.015);box(L,.75,.03,1.22,[1.435,4.155,.98]);for(const z of[.38,1.58])box(L,.75,.035,.022,[1.435,4.187,z]);box(L,.022,.035,1.22,[1.07,4.187,.98]);for(let k=0;k<3;k++){box(L,.018,.17,1.04,[1.093,3.98-k*.215,.98]);for(const z of[.72,1.24]){cyl(O,.013,.010,.02,[1.076,3.98-k*.215,z],[0,0,H],12)}}
 {rod('steel',[1.30,4.182,1.18],[1.42,4.182,1.02],.004);rod('steel',[1.42,4.182,1.18],[1.40,4.182,1.00],.004);cyl(O,.012,.012,.02,[1.41,4.186,1.01],0,10);rod('yellow',[1.24,4.180,.62],[1.40,4.180,.70],.005);box('vetro',.36,.006,.05,[1.52,4.178,.86],[0,.5,0])}
 // lampada a stelo
 tube('dark',[[1.74,4.17,1.44],[1.75,4.40,1.45],[1.66,4.56,1.36],[1.52,4.56,1.24]],.007,30);{const g=new T.CylinderGeometry(.022,.062,.08,20,1,true);RAW=1;add('red',g,[1.49,4.525,1.215],[.35,0,-.35]);RAW=0}
 // panca a dritta, cuscini, giubbotti
 rbox(L,.60,.36,1.86,[-1.50,3.58,1.22],0,.015);for(let k=0;k<3;k++)rbox('pelle',.58,.11,.60,[-1.50,3.82,.62+k*.61],0,.04);for(let k=0;k<3;k++)rbox('pelle',.09,.36,.60,[-1.76,4.05,.62+k*.61],[0,0,-.10],.03);
 
 // sedile del timoniere
 cyl('steel',.21,.23,.03,[0,3.42,.72],0,28);cyl('steel',.045,.05,.52,[0,3.68,.72],0,20);cyl('dark',.075,.075,.18,[0,3.80,.72],0,20);rbox('pelle',.50,.12,.46,[0,4.00,.74],0,.05);rbox('pelle',.47,.60,.10,[0,4.36,.50],[.14,0,0],.05);rbox('pelle',.30,.14,.09,[0,4.74,.45],[.14,0,0],.04);for(const e of[1,-1]){rod('steel',[e*.27,3.98,.60],[e*.29,4.17,.66],.012);rbox('pelle',.055,.045,.32,[e*.29,4.19,.74],0,.015)}
 // parete di dietro: orologio, barometro, mensola coi registri, cerata al gancio, quadro elettrico
 for(const x of[-.24,.24]){cyl(O,.105,.112,.045,[x,5.17,-.612],[H,0,0],32);tor(O,.098,.010,[x,5.17,-.588]);cyl('crate',.090,.090,.006,[x,5.17,-.586],[H,0,0],28)}
 box(L,.70,.022,.15,[0,4.50,-.56]);box(L,.70,.04,.012,[0,4.52,-.49]);
 for(const[x,m]of[[1.63,'yellow'],[1.72,'yellow']]){cyl(O,.012,.012,.05,[x,5.36,-.60],[H,0,0],10)}
 TAG='cerata';perno('cerata',[1.655,5.36,-.60],[0,0,1]);{const g=grid(26,22,(u,v)=>{const a=(u-.5)*Math.PI,w=.115+.10*Math.sin(Math.min(1,v*1.6)*H)+.02*Math.sin(v*7),f=.018*Math.sin(u*31+v*3)*v;return[1.655+Math.sin(a)*(w+f)*1.0,5.34-v*.92+.03*Math.sin(u*9)*v,-.615+Math.cos(a)*(.075+.045*v+f)]});RAW=1;add('yellow',flip(g));RAW=0;tube('yellow',[[1.53,5.18,-.55],[1.50,4.95,-.54],[1.515,4.72,-.53],[1.53,4.60,-.52]],.045,24);tube('yellow',[[1.77,5.18,-.55],[1.79,4.95,-.54],[1.775,4.72,-.53],[1.76,4.60,-.52]],.045,24)}
 TAG='';cyl('red',.05,.05,.30,[-1.70,4.02,-.55],0,18);cyl('dark',.018,.026,.06,[-1.70,4.20,-.55],0,12);
 // cornetto rosso appeso: oscilla col rollio (TAG pend, perno in alto)
 TAG='pend';perno('pend',[.33,5.49,3.22]);rod(O,[.33,5.49,3.22],[.33,5.36,3.22],.0025);tor(O,.010,.0025,[.33,5.355,3.22]);{const P=Array.from({length:9},(_,i)=>{const k=i/8;return[.33+.018*Math.sin(k*2.6),5.345-.085*k,3.22]}),g=new T.TubeGeometry(new T.CatmullRomCurve3(P.map(p=>V3(...p))),20,.010,9),A=g.attributes.position;for(let i=0;i<A.count;i++){const j=Math.floor(i/10),c=new T.CatmullRomCurve3(P.map(p=>V3(...p))).getPointAt(j/20),k=1.05-j/20;A.setXYZ(i,c.x+(A.getX(i)-c.x)*k,c.y+(A.getY(i)-c.y)*k,c.z+(A.getZ(i)-c.z)*k)}g.computeVertexNormals();RAW=1;add('red',g);RAW=0}TAG='';arredi2()}
{ // tuga e plancia
 // Tramontana: finestre rettangolari coi cantoni tondi al posto degli oblo'
 const finestrino=(s,z)=>{const M=s>0?PAR.P:PAR.M,f=[-s*z,-1.0,.84,.50,.12],g=new T.ShapeGeometry(rr(new T.Shape(),f),5);g.translate(0,0,.322);g.applyMatrix4(M);RAW=1;add('glass',g,undefined,undefined,1);RAW=0;cornice('dark',f,.030,.300,.336,M);cornice('steel',[f[0],f[1],f[2]+.06,f[3]+.06,f[4]+.03],.035,.300,.326,M);for(let k=0;k<12;k++){const a=k/12*6.2832,c=Math.cos(a),q=Math.sin(a),e=Math.max(Math.abs(c)/.49,Math.abs(q)/.32);if(Math.abs(Math.abs(c)/.49-Math.abs(q)/.32)>.5)nut(pt(M,f[0]+c/e*.965,f[1]+q/e*.965,.33),'x',.011)}rod('white',[s*2.225,2.62,z-.48],[s*2.27,2.615,z-.48],.012);box('white',.09,.018,1.0,[s*2.255,2.63,z],[0,0,s*-.28])};
 const prof=(pts,w,m)=>{const s=new T.Shape(pts.map(p=>new T.Vector2(p[0],p[1]))),g=new T.ExtrudeGeometry(s,{depth:w,steps:8,bevelEnabled:true,bevelSize:.06,bevelThickness:.06,bevelSegments:3,curveSegments:4});g.translate(0,0,-w/2);g.rotateY(-Math.PI/2);add(m,g)};
 // coordinate profilo: x = prua, y = alto
 suPl(plancia);if(MOD)con([0,0,0],()=>(MOD===1?tuga1:tuga2)(prof,finestrino));
 else{prof([[-3.4,.95],[3.95,.95],[3.95,3.05],[3.7,3.3],[-3.4,3.3]],4.3,'white');
 for(const s of[1,-1]){
  for(let i=0;i<4;i++){const z=3.4-i*1.6;if(MOD===1){finestrino(s,z);continue}add('glass',new T.CylinderGeometry(.21,.21,.06,24),[s*2.22,2.3,z],[0,0,Math.PI/2],1);tor(OBL,.235,.04,[s*2.235,2.3,z],[0,Math.PI/2,0]);for(let k=0;k<8;k++){const a=k*.785;nut([s*2.275,2.3+Math.sin(a)*.235,z+Math.cos(a)*.235],'x',.014)}rope('white',Array.from({length:9},(_,k)=>{const a=k/8*Math.PI;return[s*2.27,2.33+Math.sin(a)*.3,z+Math.cos(a)*.3]}),.014,20)}
  rod('steel',[s*2.24,1.55,-3.2],[s*2.24,1.55,3.6],.022);for(let i=0;i<8;i++)rod('steel',[s*2.14,1.55,-3+i*.92],[s*2.24,1.55,-3+i*.92],.016);
  rod('white',[s*2.2,3.12,-3.3],[s*2.2,3.12,3.4],.028);rbox('white',.1,.28,.2,[s*2.23,2.85,.05]);rod('white',[s*2.24,2.99,.05],[s*2.2,3.12,.05],.014);
  // passerella e ringhiere
  box('roof',.55,.07,4.6,[s*2.15,3.36,1.4]);
  // ringhiera in due tratti: un'onda di fianco se ne puo' portare via uno
  for(let j=0;j<2;j++){TAG='rin'+(s>0?'P':'M')+j;const z0=j?.165:-3.3,z1=j?3.6:.125;for(const y of[.35,.7,1.0])rod(y>.9||MOD===1?COR:'white',[s*2.42,3.35+y,z0],[s*2.42,3.35+y,z1],y>.9?MOD===2?.040:.032:.018);for(let i=0;i<4;i++){const z=-3.3+(i+j*4)*.985;rod('white',[s*2.42,3.3,z],[s*2.42,4.35,z],.024)}}TAG='sal'+(s>0?'P':'M');perno(TAG,[s*2.0,4.29,-1.05],[1,0,0]);
  tor('float',.3,.078,[s*2.0,3.95,-1.05],[0,Math.PI/2,0]);for(let k=0;k<4;k++){const a=k*Math.PI/2+.785,g=new T.TorusGeometry(.3,.083,10,6,.32);g.rotateZ(a-.16);g.rotateY(Math.PI/2);add('crate',g,[s*2.0,3.95,-1.05])}rope('rope',Array.from({length:17},(_,k)=>{const a=k/16*6.2832;const r=.40+.035*Math.abs(Math.sin(a*2));return[s*2.03,3.95+Math.sin(a)*r,-1.05+Math.cos(a)*r]}),.011,70);TAG='zat'+(s>0?'P':'M');perno(TAG,[s*1.45,3.85,-2.6]);
  cyl('white',.32,.32,1.15,[s*1.45,3.85,-2.6],[Math.PI/2,0,0],20);for(const dz of[-.35,0,.35])tor('dark',.325,dz?.016:.028,[s*1.45,3.85,-2.6+dz]);for(const e of[1,-1]){const g=new T.SphereGeometry(.32,24,8,0,6.2832,0,1.5708);g.scale(1,.35,1);add('white',g,[s*1.45,3.85,-2.6+e*.575],[e*Math.PI/2,0,0])}TAG='';for(const dz of[-.3,.3]){box('steel',.6,.07,.08,[s*1.45,3.45,-2.6+dz]);for(const e of[1,-1])box('steel',.05,.25,.08,[s*1.45+e*.27,3.55,-2.6+dz],[0,0,-e*.35])}
  }
 for(const y of[.35,.7,1.0])rod(y>.9||MOD===1?COR:'white',[-2.42,3.35+y,-3.3],[2.42,3.35+y,-3.3],y>.9?MOD===2?.040:.032:.018);if(MOD===1)for(const s of[1,-1])box('blue',.014,.24,7.0,[s*2.213,1.80,.25]);if(MOD===2)for(const s of[1,-1]){box('legno',.05,.14,7.35,[s*2.225,3.27,.15]);box('legno',.03,.16,7.25,[s*2.222,1.36,.22])}}
 const yP=MOD===2?1.90:2.03,hP=MOD===2?.88:1;rbox('white',1.08,2.02*hP,.10,[.9,yP,-3.47],0,.16);rbox(POR,.9,1.84*hP,.08,[.9,yP,-3.53],0,.13);rbox(POR,.72,.5,.03,[.9,1.5,-3.575],0,.06);
 add('glass',new T.CylinderGeometry(.15,.15,.03,24),[.9,yP+.47*hP,-3.575],[Math.PI/2,0,0],1);tor(OBL,.17,.03,[.9,yP+.47*hP,-3.58]);for(let k=0;k<8;k++)nut([.9+Math.cos(k*.785)*.17,yP+.47*hP+Math.sin(k*.785)*.17,-3.61],'z',.011);
 for(const x of[.42,1.38])for(const y of[1.35,yP+.02,yP+.72*hP]){cyl('steel',.03,.03,.09,[x,y,-3.56],[Math.PI/2,0,0]);if(x<1)rod('steel',[x,y,-3.6],[x+.17,y-.1,-3.62],.014);else rbox('steel',.12,.14,.05,[x,y,-3.56])}
 rod('steel',[.62,2.12,-3.62],[.62,1.82,-3.62],.014);for(const y of[2.12,1.82])rod('steel',[.62,y,-3.62],[.62,y,-3.56],.012);
 // dotazioni sulla paratia
 TAG='est';cyl('red',.085,.085,.46,[1.72,1.75,-3.58]);cyl('dark',.03,.045,.09,[1.72,2.02,-3.58]);TAG='';box('steel',.2,.03,.05,[1.72,1.8,-3.5]);
 rbox('white',.3,.42,.14,[-.2,2.35,-3.5]);rod('white',[-.2,2.56,-3.5],[-.2,MOD===2?2.84:3.3,-3.48],.02);rbox('red',.5,.55,.18,[-1.75,2.35,-3.52]);nut([-1.55,2.35,-3.62],'z',.02);
 TAG='tubo';perno('tubo',[-.25,1.80,-3.55]);for(let i=0;i<5;i++)rope('yellow',Array.from({length:21},(_,k)=>{const a=k/20*6.2832;return[-.25+Math.cos(a)*(.2+i*.012),1.55+Math.sin(a)*(.24+i*.01),-3.52-i*.032]}),.019,60);TAG='';nut([-.25,1.8,-3.55],'z',.03);
 for(const x of[-1.95,1.98])rod('white',[x,1.0,-3.45],[x,MOD===2?2.84:3.3,-3.45],.032);
 // scala
 if(!MOD){for(const x of[-1.3,-.8])rod('white',[x,.9,-3.7],[x,4.3,-3.7],.025);for(let i=0;i<10;i++)rod('white',[-1.3,1.1+i*.32,-3.7],[-.8,1.1+i*.32,-3.7],.018);
 // fumaiolo
 TAG='fum0';{cyl('orange',.48,.56,1.9,[0,4.2,-1.9],[0,0,0],26);cyl('dark',.5,.5,.35,[0,5.25,-1.9],[0,0,0],26);cyl('steel',.1,.1,.7,[.14,5.6,-1.9]);cyl('steel',.07,.07,.6,[-.18,5.55,-1.85])}
 for(const s of[1,-1]){TAG='ven'+(s>0?'P':'M');if(MOD===1){cyl('white',.12,.15,.50,[s*1.55,3.55,-1.5],0,24);cyl('white',.27,.25,.09,[s*1.55,3.90,-1.5],0,30);{const g=new T.SphereGeometry(.27,28,10,0,6.2832,0,1.57);g.scale(1,.34,1);RAW=1;add('white',g,[s*1.55,3.945,-1.5]);RAW=0}cyl('dark',.20,.20,.05,[s*1.55,3.83,-1.5],0,24);tor('red',.07,.010,[s*1.55,4.06,-1.5],[Math.PI/2,0,0]);continue}tube('white',[[s*1.55,3.3,-1.6],[s*1.55,3.95,-1.6],[s*1.55,4.2,-1.52],[s*1.55,4.26,-1.3]],.13,24);const g=new T.CylinderGeometry(.24,.13,.26,22,3,true);add('white',g,[s*1.55,4.27,-1.2],[Math.PI/2,0,0]);add('red',new T.CylinderGeometry(.225,.12,.24,22,1),[s*1.55,4.27,-1.215],[Math.PI/2,0,0]);tor(MOD===2?'ottone':'white',.24,.018,[s*1.55,4.27,-1.07])}TAG='';}
 suPl(()=>{for(const s of[1,-1])box('dark',.3,.35,.4,[s*2.12,5.62,3.0]);
 {const X=MOD===2?2.06:2.2,Y=MOD===2?5.84:5.93,m=MOD===2?'ottone':COR;for(const s of[1,-1])for(let i=0;i<5;i++)rod(m,[s*X,Y,-.8+i*1.2],[s*X,6.25,-.8+i*1.2],.016),i<4&&rod(m,[s*X,6.25,-.8+i*1.2],[s*X,6.25,.4+i*1.2],.016)}
 if(!MOD)for(let y=6.3;y<10;y+=.42)rod('buff',[-.17,y,.6],[.17,y,.6],.014);rod('dark',[.07,5.9,.72],[.07,10.8,.68],.016);
 // albero
 if(MOD===0){cyl('buff',.09,.15,5.2,[0,8.5,.6]);rod('buff',[-1.5,9.2,.6],[1.5,9.2,.6],.05);rod('buff',[-.9,10.3,.6],[.9,10.3,.6],.035)}
 else if(MOD===1)traliccio();
 for(const s of[1,-1]){if(!MOD)rod('buff',[s*1.2,5.9,-.4],[0,9.6,.6],.055);if(!MOD){rod('dark',[s*1.4,9.2,.6],[s*2.4,2.7,-3],.012);rod('dark',[0,10.9,.6],[s*2.12,5.95,4.05],.012)}}
 if(!MOD){line('wire',[0,10.9,.6],[0,4.5,11],.013,.1);line('wire',[0,10.6,.6],[0,5.8,-9.4],.013,.14)}
 for(const[k,[x,h]]of[[-1.4,3.4],[1.5,4.2],[1.1,2.2]].entries()){TAG='ant'+k;rod('white',[x,5.9,.2],[x*1.06,5.9+h,-.1],.013);cyl('dark',.022,.03,.16,[x,5.98,.2],[0,0,0],12)}TAG='';
 TAG='dom0';cyl('white',.42,.42,.3,[-1.1,6.25,2.4],[0,0,0],26);add('white',new T.SphereGeometry(.42,22,12,0,7,0,1.57),[-1.1,6.4,2.4]);TAG='';cyl('steel',.07,.07,.5,[.9,6.15,2.7]);
 rod('steel',[0,7.0,.95],[0,7.0,1.35],.06);cyl('white',.17,.2,.28,[0,7.15,1.35]);});
}
{ // coperta di poppa e prua
 if(MOD===2){rbox('legno',2.5,2.3,.34,[0,1.12,-5.25],[Math.PI/2,0,0],.05);for(let i=0;i<9;i++)rbox('legno',.272,2.36,.075,[-1.136+i*.284,1.333,-5.25],[Math.PI/2,0,0],.012);for(const z of[-6.05,-4.45])box('steel',2.5,.010,.07,[0,1.372,z])}else{rbox('steel',2.5,2.3,.34,[0,1.12,-5.25],[Math.PI/2,0,0],.12);rbox('roof',2.56,2.36,.08,[0,1.33,-5.25],[Math.PI/2,0,0],.14)}tor('steel',.2,.022,[0,1.5,-5.6],[Math.PI/2,0,0]);cyl('steel',.03,.03,.16,[0,1.44,-5.6]);for(let k=0;k<3;k++)rod('steel',[0,1.5,-5.6],[Math.cos(k*2.09)*.2,1.5,-5.6+Math.sin(k*2.09)*.2],.012);for(const x of[-1.1,-.4,.4,1.1])for(const z of[-6.35,-4.15]){cyl('steel',.028,.028,.13,[x,1.4,z]);rod('steel',[x-.07,1.46,z],[x+.07,1.46,z],.013)}
 for(const s of[1,-1]){box('steel',.12,1.2,.7,[s*1.35,1.55,-7.55]);if(MOD===0){rod('orange',[s*2.45,.9,-9.3],[s*2.05,5.6,-9.5],.13);rod('orange',[s*2.4,.9,-8.0],[s*2.12,4.2,-9.4],.08)}else if(MOD===1){trave('orange',[s*2.45,.9,-9.3],[s*2.05,5.62,-9.5],.24,.30,.03);trave('orange',[s*2.4,.9,-8.0],[s*2.12,4.2,-9.4],.13,.16,.02);{const g=new T.ExtrudeGeometry(new T.Shape([[0,0],[-.62,0],[-.56,-.10],[-.10,-.62],[0,-.68]].map(p=>new T.Vector2(p[0]*s,p[1]))),{depth:.03,bevelEnabled:false});g.translate(s*1.99,5.50,-9.515);add('orange',g)}for(const z of[-9.0,-9.6])box('orange',.34,.04,.16,[s*2.44,1.02,z])}else{rod('white',[s*2.4,.9,-8.0],[s*2.12,4.2,-9.4],.055);cyl('white',.17,.19,.05,[s*2.44,1.03,-9.31],0,22);for(let k=0;k<6;k++)nut([s*2.44+Math.cos(k*1.047)*.145,1.065,-9.31+Math.sin(k*1.047)*.145],'y',.014)}perno('div'+(s>0?'P':'M'),[s*2.08,3.95,-9.42]);tg('div'+(s>0?'P':'M'),()=>box(MOD===2?'legno':'steel',.12,1.4,1.0,[s*(DIVX[MOD]-.13),1.75,-10.2],[0,0,s*.12]));
  for(const z of[-6.55,-6.15]){cyl('steel',.095,.105,.5,[s*2.4,1.22,z],0,20);cyl('steel',.135,.135,.045,[s*2.4,1.48,z],0,20)}box('steel',.34,.05,.8,[s*2.4,.99,-6.35]);
  {const P=[];for(let k=0;k<64;k++){const a=k/64*8*6.2832/2,l=Math.sin(a),z=-6.35-Math.cos(a/1)*.335;P.push([s*2.4+Math.sin(2*a)*.125,1.08+k*.0047,z])}rope('rope',P,.024,260)}}
 if(MOD===0){cyl('orange',.12,.12,4.3,[0,5.6,-9.5],[0,0,Math.PI/2]);cyl('orange',.08,.08,4.4,[0,4.2,-9.4],[0,0,Math.PI/2])}
 else if(MOD===1){trave('orange',[-2.17,5.6,-9.5],[2.17,5.6,-9.5],.26,.28,.03);trave('orange',[-2.12,4.2,-9.4],[2.12,4.2,-9.4],.15,.15,.02);for(let i=0;i<5;i++)box('orange',.02,.24,.30,[-1.2+i*.6,5.6,-9.5])}
 else{const c=[[2.45,.9,-9.3],[2.30,2.7,-9.377],[2.13,4.65,-9.46],[2.05,5.25,-9.485],[1.84,5.54,-9.5],[1.45,5.62,-9.5]];tube('white',[...c,[.7,5.62,-9.5],[0,5.62,-9.5],[-.7,5.62,-9.5],...c.slice().reverse().map(p=>[-p[0],p[1],p[2]])],.092,170);cyl('white',.062,.062,4.36,[0,4.2,-9.4],[0,0,Math.PI/2])}
 // rete avvolta sul tamburo: fasci irregolari, lima dei sugheri e galleggianti
 TAG='tam';perno('tam',[0,1.75,-7.55],[1,0,0]);perno('tamN',[0,1.75,-7.55],[1,0,0]);cyl('steel',.3,.3,2.5,[0,1.75,-7.55],[0,0,Math.PI/2],24);TAG='tamN';
 for(let L=2;L<4;L++)for(let q=0;q<4;q++){const P=[],R0=.42+L*.085,turns=12,ph=q*2.1+L;for(let k=0;k<=turns*14;k++){const a=k/14*6.2832+ph,x=-1.14+2.28*((k/(turns*14)+q*.021+L*.05)%1),R1=R0+.045*Math.sin(a*1.7+L*3)+.035*Math.sin(a*.37+q*5)+rnd(.02,-.02);if(P.length&&Math.abs(x-P[P.length-1][0])>1){rope(L%3==2&&q==1?'rope':'net',P.splice(0),.03,Math.ceil(P.length*2.4),5)}P.push([x+rnd(.03,-.03),1.75+Math.sin(a)*R1,-7.55+Math.cos(a)*R1])}if(P.length>3)rope('net',P,.032,Math.ceil(P.length*2.4),5)}
 for(let k=0;k<15;k++){const a=.5+k*.62,x=-1+((k*.618)%1)*2,r=.80;buoyF([x,1.75+Math.sin(a)*r,-7.55+Math.cos(a)*r])}
 function buoyF(p){const g=new T.SphereGeometry(.105,18,12);add('float',g,p);tor('dark',.105,.008,p,[0,Math.PI/2,0])}
 // rete e cima lasciate in coperta
 TAG='muc';
 for(let k=0;k<6;k++){const P=[],x=rnd(.7,-.7),z=-9.6+rnd(.35,-.35),R1=rnd(.62,.25);for(let i=0;i<14;i++){const a=i/14*6.2832;P.push([-1.0+x*.6+Math.cos(a)*R1*rnd(1.25,.75),1.02+k*.021+rnd(.07),z+Math.sin(a)*R1*.7*rnd(1.25,.75)])}rope(k%5==2?'rope':'net',P,k%5==2?.022:.038,80,6,1)}
 for(const p of[[-1.7,1.2,-9.5],[-.6,1.38,-9.35],[-1.25,1.45,-9.75]])buoyF(p);
 TAG='tam';
 for(const s of[1,-1])cyl('steel',.85,.85,.06,[s*1.28,1.75,-7.55],[0,0,Math.PI/2],40);
 for(const s of[1,-1]){for(let k=0;k<6;k++){const a=k*1.047;rod('steel',[s*1.32,1.75+Math.sin(a)*.12,-7.55+Math.cos(a)*.12],[s*1.32,1.75+Math.sin(a)*.8,-7.55+Math.cos(a)*.8],.028)}tor('steel',.85,.025,[s*1.28,1.75,-7.55],[0,Math.PI/2,0]);cyl('steel',.14,.14,.2,[s*1.42,1.75,-7.55],[0,0,Math.PI/2],20)}
 TAG='';
 // verricello con cavo d'acciaio avvolto
 for(const s of[1,-1]){cyl('steel',.2,.2,.56,[s*.6,1.42,-3.98],[0,0,Math.PI/2],22);for(const e of[-.29,.29])cyl('orange',.37,.37,.035,[s*.6+e,1.42,-3.98],[0,0,Math.PI/2],34);
  const P=[];for(let k=0;k<=15*12;k++){const a=k/12*6.2832;P.push([s*.6-.25+.5*k/180,1.42+Math.sin(a)*.27,-3.98+Math.cos(a)*.27])}rope('wire',P,.018,480,6);line('wire',[s*.6,1.69,-4.0],[s*1.6,4.22,-9.35],.014,.12);
  tor('steel',.16,.045,[s*1.6,4.1,-9.42],[0,.3,0]);box('steel',.08,.42,.3,[s*1.02,1.2,-3.98])}
 rbox('orange',.26,.5,.56,[0,1.3,-3.98]);cyl('steel',.12,.12,.35,[0,1.62,-3.85],[Math.PI/2,0,0],18);for(const x of[-.06,.06])rod('red',[x,1.55,-4.2],[x*1.4,1.95,-4.32],.012),cyl('dark',.022,.022,.05,[x*1.4,1.95,-4.32]);rod('steel',[-1.1,1.42,-3.98],[1.1,1.42,-3.98],.05);
 tube('dark',[[.1,1.1,-3.8],[.5,1.0,-3.65],[.9,1.0,-3.62],[1.9,1.0,-3.6],[2.0,1.5,-3.5]],.02,40);tube('dark',[[.12,1.15,-3.75],[.5,1.06,-3.62],[.9,1.05,-3.58],[1.86,1.05,-3.56],[1.9,1.6,-3.48]],.02,40);
 const cr=MOD===2?[['legno',0],['legno',1],['crate',0],['legno',1],['legno',0]]:[['blue',0],['crate',1],['float',0],['blue',1],['crate',0]];for(let i=0,k=0;i<3;i++)for(let j=0;j<2+(i%2);j++,k++){const top=j===1+(i%2);TAG='cas'+i;crateBox(cr[k%5][0],[-2.12,1.17+j*.315,-4.1-i*.72],rnd(.07,-.07),top)}TAG='cima';
 {const P=[];for(let l=0;l<5;l++)for(let k=0;k<22;k++){const a=k/22*6.2832,r=.36-.018*l+k*.0004+rnd(.012,-.012);P.push([2.0+Math.cos(a)*r,1.02+l*.052+k*.0023,-4.35+Math.sin(a)*r])}rope('rope',P,.027,420)}
 TAG='boa0';perno('boa0',[2.25,1.42,-5.3]);buoy('float',[2.25,1.42,-5.3],.27,[.2,0,.1]);TAG='boa1';perno('boa1',[2.2,1.4,-7.4]);buoy('float',[2.2,1.4,-7.4],.25);TAG='boa2';perno('boa2',[-2.3,1.42,-7.9]);buoy('yellow',[-2.3,1.42,-7.9],.24);TAG='secc';
 cyl('yellow',.15,.12,.28,[1.62,1.14,-4.15],0,22);tor('steel',.15,.008,[1.62,1.3,-4.15],[.5,0,0]);
 TAG='gaffa';rod('buff',[2.35,1.55,-9.1],[2.5,1.62,-5.0],.018);rod('steel',[2.5,1.62,-5.0],[2.42,1.6,-4.8],.012);TAG='';
 con([0,0,BZV[MOD]],()=>{const zz=BZV[MOD],py=z=>ponte(z+zz)-.03;const y0=py(7.35);box('steel',1.2,.55,.8,[0,y0+.2,7.35]);cyl('steel',.24,.24,1.5,[0,y0+.6,7.35],[0,0,Math.PI/2],20);for(const s of[1,-1]){cyl('steel',.34,.34,.1,[s*.72,y0+.6,7.35],[0,0,Math.PI/2],22);cyl('steel',.1,.12,.5,[s*.9,y0+.3,8.4])}
 box('steel',.25,.25,1.6,[0,py(9.6)+.75,9.95],[-.15,0,0]);
 rope('rope',[[-.6,y0+.04,6.6],[-1.1,y0+.05,6.9],[-.9,y0+.05,7.6],[-.4,y0+.1,8.4],[0,y0+.3,9.2]],.03);chain([.16,y0+.72,7.55],[.12,py(9.6)+.62,10.2],26,.052);chain([-.16,y0+.72,7.55],[-.12,py(9.6)+.62,10.2],26,.052);for(const s of[1,-1]){const P=[];for(let k=0;k<=90;k++){const a=k/10*6.2832/1;P.push([s*(.32+.3*k/90),y0+.6+Math.sin(a)*.265,7.35+Math.cos(a)*.265])}rope('rope',P,.027,260)}});
 const yA=MOD===1?.75:0,an=(s)=>{const x=s*(halfW(MOD?.90:.92,2.4+yA)+.08);box('dark',.1,1.0,.12,[x,2.1+yA,zAt(.9,2.1+yA)],[0,0,s*-.25]);box('dark',.12,.14,.8,[x-s*.12,1.62+yA,zAt(.9,2.1+yA)],[0,0,0])};an(1);an(-1);
}
for(const x of[1.7,-1.7]){if(MOD===1){led([x,5.36,-9.40],.52,.60);for(const o of[-.2,.2])rod('steel',[x+o,5.39,-9.44],[x+o,5.52,-9.47],.012);continue}if(MOD===2){cyl('ottone',.145,.09,.19,[x,5.37,-9.43],[Math.PI/2+.54,0,0],24);tor('ottone',.145,.012,[x,5.32,-9.35],[.54,0,0]);rod('ottone',[x,5.42,-9.46],[x,5.58,-9.49],.018);continue}rbox('dark',.34,.26,.16,[x,5.36,-9.42],[.54,0,0]);for(let k=-2;k<3;k++)box('dark',.02,.22,.07,[x+k*.06,5.42,-9.52],[.54,0,0]);rod('steel',[x,5.45,-9.45],[x,5.6,-9.48],.02)}suPl(()=>{cyl(MOD===2?'ottone':'dark',.17,.14,.24,[.9,6.22,4.28],[1.4,0,0],22);rod('steel',[.9,5.93,4.25],[.9,6.1,4.25],.03)});
/* ── Dettagli minuti ── */
{const clip=(p,ax)=>{ax==='x'?box('steel',.012,.05,.07,p):box('steel',.07,.05,.012,p)};
 const flange=(x,y,z,r=.05,m='white')=>{cyl(m,r,r,.014,[x,y,z],0,14);for(let k=0;k<4;k++)nut([x+Math.cos(k*1.571+.785)*r*.72,y+.012,z+Math.sin(k*1.571+.785)*r*.72],'y',.008)};
 const shackle=(p,r=.04)=>{tor('steel',r,r*.26,p,[0,rnd(3),0]);rod('steel',[p[0]-r*1.3,p[1]-r*.9,p[2]],[p[0]+r*1.3,p[1]-r*.9,p[2]],r*.25)};
 const block=(p,r=.16,ry=0)=>{const c=Math.cos(ry),s=Math.sin(ry);for(const o of[-.045,.045]){const g=new T.CylinderGeometry(r,r,.014,26);g.scale(1,1,1.18);g.rotateZ(Math.PI/2);g.rotateY(ry);add(BOZ,g,[p[0]+o*c,p[1],p[2]-o*s])}const g=new T.TorusGeometry(r*.8,.022,8,26);g.rotateY(Math.PI/2+ry);add('steel',g,p);const h=new T.CylinderGeometry(.03,.03,.16,12);h.rotateZ(Math.PI/2);h.rotateY(ry);add('steel',h,p);shackle([p[0],p[1]+r*1.28,p[2]],.045)};
 const valve=(p,ax)=>{cyl('steel',.035,.035,.1,p,ax==='x'?[0,0,Math.PI/2]:[Math.PI/2,0,0]);const q=[p[0]+(ax==='x'?.07*Math.sign(p[0]):0),p[1],p[2]-(ax==='x'?0:.07)],r=ax==='x'?[0,Math.PI/2,0]:0;tor('red',.07,.011,q,r||[0,0,0]);for(let k=0;k<3;k++){const a=k*2.094;rod('red',q,ax==='x'?[q[0],q[1]+Math.sin(a)*.07,q[2]+Math.cos(a)*.07]:[q[0]+Math.cos(a)*.07,q[1]+Math.sin(a)*.07,q[2]],.007)}};
 for(const s of[1,-1]){
  // tubi, cavi e canaline sulla tuga
  if(!MOD){for(const[y,r]of[[3.2,.018],[3.24,.012],[1.18,.03]]){rod('steel',[s*2.225,y,-3.25],[s*2.225,y,3.5],r);for(let i=0;i<11;i++)clip([s*2.225,y,-3.1+i*.64],'x')}}
  if(!MOD){valve([s*2.25,1.18,-1.1],'x');valve([s*2.25,1.18,1.7],'x');}
  // montanti ringhiera con flange, bulloni e cavetto
  if(!MOD){for(let i=0;i<8;i++)flange(s*2.42,3.405,-3.3+i*.985);}
  // lampade stagne a gabbia sotto il tetto
  if(MOD<2){for(const z of[-2.4,1.7]){cyl('steel',.075,.075,.05,[s*2.24,2.93,z],[0,0,Math.PI/2],16);add('crate',new T.SphereGeometry(.058,14,10),[s*2.29,2.93,z]);for(let k=0;k<4;k++){const a=k*.785,g=new T.TorusGeometry(.072,.006,5,14,Math.PI);g.rotateY(Math.PI/2);g.rotateX(a);if(s>0)g.rotateY(0);else g.rotateY(Math.PI);add('steel',g,[s*2.27,2.93,z],[0,0,-s*Math.PI/2*0])}}}
  // grondaia, golfari e tientibene plancia
  suPl(()=>{rod('white',[s*2.24,5.72,-1.1],[s*2.24,5.72,4.48],.028);rod('steel',[s*1.98,4.12,-.4],[s*1.98,4.12,3.4],.018);for(let i=0;i<5;i++)rod('steel',[s*1.88,4.12,-.4+i*.95],[s*1.98,4.12,-.4+i*.95],.013);});
  // passacavi e gallocce sul capodibanda
  for(const t of[[.05,.42,.62,.86],[.05,.25,.80,.90],[.16,.42,.62,.86]][MOD]){const y=sheer(t),x=s*(halfW(t,y)-.07),z=zAt(t,y);box('steel',.16,.03,.44,[x,y+.095,z]);for(const o of[-.09,.09])cyl('steel',.024,.03,.09,[x,y+.14,z+o]);rod('steel',[x,y+.19,z-.2],[x,y+.19,z+.2],.026);for(const o of[-.18,.18])for(const q of[-.05,.05])nut([x+q,y+.115,z+o],'y',.011)}
  // zinchi, piastre di rinforzo, scarichi
  for(const z of[-8.5,-5.5,-2.5,.5]){const y=-.75,t=tAt(z,y);rbox('steel',.07,.13,.42,[s*(halfW(t,y)+.02),y,z],0,.02)}
  for(const[z,y,r]of[[-1.4,.62,.075],[-8.2,.7,.05],[3.2,.8,.05]]){const t=tAt(z,y),x=s*(halfW(t,y)+.03);tor('steel',r,r*.25,[x,y,z],[0,Math.PI/2,0]);cyl('dark',r*.9,r*.9,.03,[x,y,z],[0,0,Math.PI/2],18)}
  if(MOD<2){const t=tAt(-10,.6);for(const y of[.1,.5,.9,1.3])rod('steel',[s*(halfW(t,y)+.08),y,-10.2],[s*(halfW(t,y)+.08),y,-9.85],.016)}
  // staffe sotto la cinta parabordo
  for(let i=0;i<20;i++){const t=.03+i*.046,y=sheer(t)-.8;box('hull',.05,.1,.018,[s*(halfW(t,y)+.02),y,zAt(t,y)])}
  // divergenti: telaio, nervature, catene
  TAG='div'+(s>0?'P':'M');{const x=s*DIVX[MOD],z=-10.15;for(const y of[1.12,1.42,1.72,2.02,2.34])box('orange',.05,.05,1.06,[x,y,z],[0,0,s*.12]);for(const o of[-.5,0,.5])box('orange',.055,1.36,.05,[x,1.73,z+o],[0,0,s*.12]);for(const y of[1.25,1.88,2.2])for(const o of[-.4,-.12,.15,.42])nut([x+s*.035,y,z+o],'x',.022);chain([x-s*.04,2.42,z-.2],[s*2.08,3.95,-9.42],22,.042);shackle([x-s*.02,2.44,z-.2],.055)}TAG='';
  // archetto di poppa: giunti flangiati, scaletta, bozzelli, tubi idraulici
  for(const[k,Y]of[[.42,3.05],[.8,4.7]]){const X=s*lerp(2.45,2.05,k),Z=lerp(-9.3,-9.5,k);if(MOD===2){cyl('white',.108,.108,.06,[X,Y,Z],[0,0,s*.085],22);continue}if(MOD===1){box('orange',.36,.05,.42,[X,Y,Z],[0,0,s*.085]);for(const a of[-.145,.145])for(const b of[-.17,0,.17])nut([X+a,Y+.035,Z+b],'y',.014);continue}cyl('orange',.2,.2,.05,[X,Y,Z],[0,0,s*.085],22);for(let q=0;q<10;q++)nut([X+Math.cos(q*.628)*.165,Y+.035,Z+Math.sin(q*.628)*.165],'y',.014)}
  for(let i=0;i<11;i++){const y=1.35+i*.36,k=(y-.9)/4.7,X=s*lerp(2.45,2.05,k),Z=lerp(-9.3,-9.5,k);tube(ARC,[[X-.09,y,Z+.09],[X-.17,y,Z+.10],[X-.19,y,Z+.12],[X-.19,y,Z+.22],[X-.16,y,Z+.25],[X+.16,y,Z+.25],[X+.19,y,Z+.22],[X+.19,y,Z+.12],[X+.17,y,Z+.10],[X+.09,y,Z+.09]],.013,36)}
  for(const[q,p,r,a]of[[0,[s*1.6,3.86,-9.4],.17,0],[1,[s*.85,5.2,-9.5],.15,.5],[2,[s*.3,5.2,-9.5],.12,1.1]]){TAG='boz'+(s>0?q:3+q);perno(TAG,[p[0],p[1]+r*1.28+.045,p[2]]);block(p,r,a);TAG=''}
  for(const o of[0,.05])rope('rubber',[[s*2.28-o,1.0,-9.0],[s*2.3-o,2.0,-9.22],[s*2.15-o,3.4,-9.3],[s*1.98-o,4.9,-9.36],[s*1.5,5.42+o,-9.4]],.017,60);
  // tenditori alle sartie
  if(!MOD)for(const[a,b]of[[[1.4,9.2,.6],[2.4,2.7,-3]],[[0,10.9,.6],[2.12,5.95,4.05]]]){const A=V3(s*a[0],a[1],a[2]),B0=V3(s*b[0],b[1],b[2]),d=A.sub(B0).normalize();rod('steel',B0.clone().addScaledVector(d,.12).toArray(),B0.clone().addScaledVector(d,.42).toArray(),.028);shackle(B0.clone().addScaledVector(d,.05).toArray(),.04)}
  // trombe, altoparlanti
  suPl(()=>{{const g=new T.CylinderGeometry(.035,.12,.34,20,3,true);add('red',g,[s*.55,6.12,4.1],[-Math.PI/2,0,0]);cyl('steel',.035,.035,.14,[s*.55,6.12,3.86],[Math.PI/2,0,0]);rod('steel',[s*.55,5.93,3.95],[s*.55,6.1,3.95],.018);tor('red',.12,.01,[s*.55,6.12,4.27])}});
  // antenne con basi e funghi GPS
  suPl(()=>{cyl('crate',.09,.1,.07,[s*1.7,6.32,-.4],0,20);add('crate',new T.SphereGeometry(.09,20,10,0,6.2832,0,1.57),[s*1.7,6.35,-.4]);rod('steel',[s*1.7,5.93,-.4],[s*1.7,6.3,-.4],.018);});
 }
 // cassette e strumenti sul tetto, passacavi
  suPl(()=>{tg('scat',()=>rbox('white',.5,.22,.36,[-.5,6.04,-.6]));rbox('crate',.3,.16,.22,[.75,6.01,-.5]);for(const[a,b]of[[[-.5,5.95,-.4],[0,5.96,.45]],[[.75,5.95,-.35],[.08,5.96,.5]],[[-1.1,5.95,2.0],[-.1,5.96,.7]]])rope('rubber',[a,[(a[0]+b[0])/2+.1,5.95,(a[2]+b[2])/2],b],.013,24);});
 // scarico, collari e fumaiolo
 if(!MOD){TAG='fum0';for(const y of[3.55,4.35,4.95]){tor('steel',.515-(y-3.3)*.03,.016,[0,y,-1.9],[Math.PI/2,0,0]);for(let k=0;k<12;k++){const a=k*.5236,r=.53-(y-3.3)*.03;nut([Math.cos(a)*r,y+.03,-1.9+Math.sin(a)*r],'y',.01)}}
 for(let i=0;i<5;i++)box('dark',.34,.028,.03,[0,3.75+i*.075,-2.42],[.5,0,0]);TAG=''}
 // quadri, targhe, conduit sulla paratia poppiera
 if(MOD<2){for(const[x,y]of[[-1.2,2.75],[.15,2.85]]){rbox('steel',.22,.28,.09,[x,y,-3.49],0,.02);for(const a of[-.08,.08])for(const b of[-.11,.11])nut([x+a,y+b,-3.545],'z',.009);rod('steel',[x,y+.14,-3.49],[x,3.28,-3.47],.013)}}
 valve([-1.0,1.6,-3.52],'z');rod('steel',[-1.0,1.0,-3.48],[-1.0,1.6,-3.48],.03);
 if(MOD<2){for(const y of[1.12,2.98])for(const x of[-2.0,-1.35,-.6,.15,1.6,2.0])nut([x,y,-3.47],'z',.012);}
 if(MOD<2){for(const x of[-2.1,2.1]){for(let i=0;i<6;i++)clip([x,1.2+i*.36,-3.47],'z');for(const[o,r,m]of[[-.018,.011,'rubber'],[.008,.013,'steel'],[.03,.007,'rubber']])rod(m,[x+o,1.06,-3.485],[x+o,3.3,-3.485],r)}}
 // cassetta attrezzi, secchio, cesta, bidoni, estintori di riserva
 TAG='attr';rbox('red',.62,.26,.3,[1.75,1.12,-6.1],[0,.2,0]);rod('steel',[1.5,1.28,-6.05],[2.0,1.28,-6.15],.014);
 for(let k=0;k<2;k++){TAG='bid'+k;cyl('blue',.2,.2,.62,[-2.25,1.27,-6.2-k*.46],0,26);for(const y of[1.05,1.27,1.5])tor('blue',.2,.012,[-2.25,y,-6.2-k*.46],[Math.PI/2,0,0]);cyl('dark',.03,.03,.03,[-2.18,1.59,-6.2-k*.46])}
 TAG='cesta';for(let r=0;r<6;r++)tor('yellow',.19+r*.014,.012,[1.05,1.02+r*.07,-6.75],[Math.PI/2,0,0]);for(let k=0;k<20;k++){const a=k*.314;rod('yellow',[1.05+Math.cos(a)*.19,1.0,-6.75+Math.sin(a)*.19],[1.05+Math.cos(a)*.26,1.38,-6.75+Math.sin(a)*.26],.009)}
 // manichetta con lancia
 TAG='manich';
 rope('red',[[-1.0,1.62,-3.6],[-1.05,1.1,-3.75],[-1.3,1.02,-4.6],[-1.62,1.02,-5.4],[-1.5,1.02,-6.1],[-1.75,1.02,-6.7]],.028,90);cyl('steel',.03,.018,.22,[-1.78,1.04,-6.85],[1.5,.25,0]);TAG='';
 // prua: verricello salpancore, passacatena, boccaporto, tappi
 con([0,0,BZV[MOD]],()=>{const zz=BZV[MOD],py=z=>ponte(z+zz)-.03;if(MOD<2||1){const y=py(5.3);rbox('white',.95,.95,.16,[0,y+.12,5.65-.35],[Math.PI/2,0,0],.1);for(const x of[-.4,.4])for(const z of[4.95,5.65])cyl('steel',.03,.03,.1,[x,y+.22,z]);tor('steel',.13,.016,[0,y+.27,5.3],[Math.PI/2,0,0]);
  for(const s of[1,-1]){cyl('steel',.09,.1,.42,[s*1.1,py(6.95)+.24,6.95],0,20);cyl('steel',.13,.13,.04,[s*1.1,py(6.95)+.46,6.95],0,20);cyl('steel',.06,.08,.14,[s*.16,py(9.0)+.1,9.0],0,16);valve([s*.62,py(7.35)+.62,7.02],'z')}
  for(let k=0;k<14;k++){const a=k*.4488;nut([.84,py(7.35)+.6+Math.sin(a)*.28,7.35+Math.cos(a)*.28],'x',.012);nut([-.84,py(7.35)+.6+Math.sin(a)*.28,7.35+Math.cos(a)*.28],'x',.012)}}});
 // albero: staffe, anemometro, riflettore radar, scatole
 suPl(()=>{if(!MOD)for(const y of[6.6,8.0,9.2,10.3]){cyl('steel',.15-(y-6)*.012,.155-(y-6)*.012,.07,[0,y,.6],0,20);for(const s of[1,-1])nut([s*.15,y,.6],'x',.015)}
 for(const r of[0,1,2])add('steel',new T.CircleGeometry(.16,4),[-1.3,9.45,.6],r===0?[0,0,0]:r===1?[0,Math.PI/2,0]:[Math.PI/2,0,0]);rod('steel',[-1.3,9.2,.6],[-1.3,9.62,.6],.01);
 rod('steel',[1.3,9.2,.6],[1.3,9.75,.6],.012);for(let k=0;k<3;k++){const a=k*2.094;rod('dark',[1.3,9.75,.6],[1.3+Math.cos(a)*.12,9.75,.6+Math.sin(a)*.12],.006);add('dark',new T.SphereGeometry(.032,10,8),[1.3+Math.cos(a)*.13,9.75,.6+Math.sin(a)*.13])}
 rope('rubber',[[.16,6,.55],[.18,7.5,.52],[.12,9,.55],[.08,10.4,.55]],.012,40);rbox('white',.2,.28,.12,[0,7.75,.74]);});
}
/* ── Finiture da vicino ── */
{const bead=(m,a,b,r=.009)=>{const A=V3(...a),B=V3(...b),L=A.distanceTo(B),n=Math.min(260,Math.ceil(L/.03)),g=new T.CylinderGeometry(r,r,L,6,n,true),P=g.attributes.position;for(let i=0;i<P.count;i++){const k=1.12+(Math.round((P.getY(i)/L+.5)*n)%2?.10:-.10);P.setX(i,P.getX(i)*k);P.setZ(i,P.getZ(i)*k)}g.applyQuaternion(new T.Quaternion().setFromUnitVectors(V3(0,1,0),B.clone().sub(A).normalize()));const c=A.add(B).multiplyScalar(.5);RAW=1;add(m,g,[c.x,c.y,c.z]);RAW=0};
 const hinge=(m,p,ax='y',h=.09)=>{cyl(m,.013,.013,h,p,ax==='y'?0:ax==='x'?[0,0,Math.PI/2]:[Math.PI/2,0,0],12);for(const o of[-.28,0,.28])tor(m,.0135,.0022,ax==='y'?[p[0],p[1]+o*h,p[2]]:ax==='x'?[p[0]+o*h,p[1],p[2]]:[p[0],p[1],p[2]+o*h],ax==='y'?[Math.PI/2,0,0]:ax==='x'?[0,Math.PI/2,0]:[0,0,0])};
 for(const s of[1,-1]){
  // cordoni di saldatura e zoccolo imbullonato della tuga
  if(!MOD){bead('white',[s*2.215,1.02,-3.4],[s*2.215,1.02,3.95]);bead('white',[s*2.215,3.36,-3.4],[s*2.215,3.36,3.7]);bead('white',[s*1.915,3.40,-.7],[s*1.915,3.40,3.5]);bead('white',[s*2.16,1.0,-3.46],[s*2.16,3.3,-3.46],.007);}
  if(!MOD){box('white',.03,.10,7.2,[s*2.225,1.05,.25]);for(let i=0;i<18;i++)nut([s*2.245,1.055,-3.2+i*.41],'x',.012,'white');}
  // oblo': controplacca e cerniere
  if(!MOD){for(let i=0;i<4&&MOD!==1;i++){const z=3.4-i*1.6;tor(MOD===2?'legno':'white',.285,.012,[s*2.215,2.3,z],[0,Math.PI/2,0]);hinge('steel',[s*2.30,2.3,z+.27],'y',.08);cyl('steel',.012,.012,.09,[s*2.31,2.3,z-.27],[0,0,Math.PI/2],10);rod('steel',[s*2.34,2.26,z-.27],[s*2.34,2.34,z-.27],.008)}}
  // tergicristallo e fascette sui cavi
  if(!MOD){for(let i=0;i<12;i++)box('rubber',.03,.075,.012,[s*2.228,3.22,-3.0+i*.55]);}
  // cassette stagne con pressacavi
  if(MOD<2){for(const z of[-1.9,2.55]){rbox('crate',.09,.19,.24,[s*2.25,2.72,z],0,.02);for(const a of[-.075,.075])for(const b of[-.1,.1])nut([s*2.297,2.72+a,z+b],'x',.007);for(const o of[-.05,.05]){cyl('dark',.014,.017,.035,[s*2.25,2.835,z+o],0,10);rod('rubber',[s*2.25,2.85,z+o],[s*2.24,3.2,z+o],.007)}}}
  // golfari in coperta e griglie
  for(const z of[-9.0,-6.9,-4.6]){const y=dk(tAt(z,1))+.045;box('steel',.13,.012,.13,[s*1.78,y,z]);tube('steel',[[s*1.78-.035,y,z],[s*1.78-.035,y+.05,z],[s*1.78,y+.075,z],[s*1.78+.035,y+.05,z],[s*1.78+.035,y,z]],.011,20);for(const a of[-.05,.05])for(const b of[-.05,.05])nut([s*1.78+a,y+.012,z+b],'y',.008)}
  // corrimano del capodibanda: giunti saldati
  for(let i=1;i<(MOD?6:16)&&MOD<2;i++){const t=i*.06,y=sheer(t)+.02;const x=s*(halfW(t,y)-.06);tor('white',.0865,.0035,[x,y,zAt(t,y)])}
  // zattere: fascette, sgancio idrostatico
  if(!MOD){rbox('steel',.10,.10,.08,[s*1.08,3.55,-2.35],0,.015);rope('rope',[[s*1.12,3.6,-2.35],[s*1.17,3.72,-2.32],[s*1.2,3.95,-2.28],[s*1.45,4.2,-2.25]],.008,30);}
  if(!MOD){for(const dz of[-.35,.35])tg('zat'+(s>0?'P':'M'),()=>rbox('steel',.07,.055,.035,[s*1.45,4.185,-2.6+dz],0,.01));}
  // verricello: mozzo con dadi e freno a nastro
  for(let k=0;k<6;k++){const a=k*1.047;nut([s*.915,1.42+Math.sin(a)*.24,-3.98+Math.cos(a)*.24],'x',.02)}tor('dark',.375,.012,[s*.31,1.42,-3.98],[0,Math.PI/2,0]);cyl('steel',.07,.07,.05,[s*.92,1.42,-3.98],[0,0,Math.PI/2],18);
  // tamburo: bordo rinforzato, mozzo imbullonato
  TAG='tam';for(let k=0;k<8;k++){const a=k*.785+.2;nut([s*1.53,1.75+Math.sin(a)*.10,-7.55+Math.cos(a)*.10],'x',.018)}tor('steel',.845,.02,[s*1.315,1.75,-7.55],[0,Math.PI/2,0]);TAG='';
  // fari di lavoro: staffa e cavo
  rope('rubber',[[s*1.7,5.45,-9.5],[s*1.85,5.35,-9.42],[s*1.98,5.2,-9.38]],.009,20);
  // stivali accanto alla porta
 }
 TAG='stiv';for(const[x,z,a]of[[1.62,-3.72,.25],[1.80,-3.74,-.1]]){const c=Math.cos(a),q=Math.sin(a),P=(dx,y,dz)=>[x+dx*c+dz*q,1.0+y,z-dx*q+dz*c];const leg=new T.LatheGeometry([[.056,.06],[.052,.12],[.055,.2],[.066,.3],[.070,.335],[.074,.337],[.074,.350],[.062,.352],[.058,.30],[.046,.14]].map(v=>new T.Vector2(...v)),22);RAW=1;add('yellow',leg,P(0,0,0));const f=new T.SphereGeometry(1,20,14);f.scale(.056,.062,.135);f.rotateY(a);add('yellow',f,P(0,.062,-.075));const g=new T.CylinderGeometry(1,1,.03,24);g.scale(.06,1,.145);g.rotateY(a);add('rubber',g,P(0,.018,-.075));const h=new T.CylinderGeometry(.05,.054,.05,18);add('rubber',h,P(0,.03,.012));RAW=0}
 TAG='';
 // paratia poppiera: saldature, zoccolo, cerniere degli armadietti
 if(MOD<2){bead('white',[-2.1,1.03,-3.465],[.3,1.03,-3.465]);bead('white',[1.5,1.03,-3.465],[2.1,1.03,-3.465]);bead('white',[-2.15,3.35,-3.46],[2.15,3.35,-3.46]);}
 for(const y of[2.17,2.53])hinge('red',[-2.005,y,-3.6],'y',.08);tube('steel',[[-1.55,2.28,-3.61],[-1.55,2.28,-3.65],[-1.55,2.42,-3.65],[-1.55,2.42,-3.61]],.008,16);
 for(const y of[2.24,2.46])hinge('white',[-.355,y,-3.565],'y',.06);rbox('steel',.03,.05,.02,[-.07,2.35,-3.58],0,.006);
 // boccaporto: maniglie, guarnizione, cerniere
 rbox('rubber',2.5,2.3,.02,[0,1.283,-5.25],[Math.PI/2,0,0],.12);for(const x of[-.7,.7]){hinge('steel',[x,1.36,-4.09],'x',.2);tube('steel',[[x-.12,1.37,-6.1],[x-.12,1.43,-6.1],[x-.09,1.45,-6.1],[x+.09,1.45,-6.1],[x+.12,1.43,-6.1],[x+.12,1.37,-6.1]],.012,24)}
 // cassetta attrezzi: coperchio, chiusure
 TAG='attr';{const c=Math.cos(.2),q=Math.sin(.2),L=(dx,y,dz)=>[1.75+dx*c+dz*q,y,-6.1-dx*q+dz*c];rbox('red',.635,.02,.315,L(0,1.19,0),[0,.2,0],.008);for(const o of[-.2,.2]){rbox('steel',.05,.07,.012,L(o,1.18,-.157),[0,.2,0],.006)}tube('steel',[L(-.1,1.25,0),L(-.1,1.30,0),L(-.08,1.315,0),L(.08,1.315,0),L(.1,1.30,0),L(.1,1.25,0)],.009,20)}
 TAG='';
 // tetto: passacavi, piastre dell'albero, morsettiere
 suPl(()=>{if(MOD===2){box('legno',.60,.09,.60,[0,6.03,.6]);cyl('ottone',.19,.21,.06,[0,6.10,.6],0,28);for(let k=0;k<8;k++){const a=k*.785;nut([Math.cos(a)*.245,6.085,.6+Math.sin(a)*.245],'y',.016)}}if(!MOD){box('buff',.62,.03,.62,[0,5.95,.6]);for(const a of[-.25,.25])for(const b of[-.25,.25])nut([a,5.975,.6+b],'y',.022);for(let k=0;k<4;k++){const a=k*1.571+.785;box('buff',.16,.2,.018,[Math.cos(a)*.2,6.05,.6+Math.sin(a)*.2],[0,-a,0])}}
 if(!MOD)for(const s of[1,-1]){box('buff',.24,.025,.24,[s*1.2,5.945,-.4]);for(const a of[-.09,.09])for(const b of[-.09,.09])nut([s*1.2+a,5.965,-.4+b],'y',.014)}
 for(const[x,z]of[[-.5,-.78],[.75,-.61]])for(const o of[-.08,.08]){cyl('dark',.016,.02,.05,[x+o,6.03,z-.02],[Math.PI/2,0,0],10)}});
 // salpancore: carter, dadi, leva
 con([0,0,BZV[MOD]],()=>{const zz=BZV[MOD],py=z=>ponte(z+zz)-.03;for(const s of[1,-1])for(let k=0;k<8;k++){const a=k*.785;nut([s*.775,py(7.35)+.6+Math.sin(a)*.1,7.35+Math.cos(a)*.1],'x',.016)}
 for(const o of[-.5,.5])for(const z of[7.02,7.68])nut([o,py(7.35)+.49,z],'y',.022);rod('red',[.35,py(7.35)+.45,7.72],[.42,py(7.35)+.95,7.85],.014);cyl('dark',.022,.022,.08,[.425,py(7.35)+.98,7.86],[.25,0,-.13],12);});
 // paraonde e murata poppiera: montanti
 if(MOD<2){for(let i=0;i<7;i++)box('white',.02,.8,.07,[-2.1+i*.7,1.43,-10.76]);}
}

/* ───── Miglioramenti visibili: ogni livello aggiunge pezzi col suo nome, la pagina mostra quelli comprati ───── */
{const H=Math.PI/2,I='inox';
 const faretto=(p,d,r=.12)=>{const D=V3(...d).normalize(),q=new T.Quaternion().setFromUnitVectors(V3(0,1,0),D),P=V3(...p),c=(m,a,b,h,o,s=24)=>{const g=new T.CylinderGeometry(a,b,h,s);g.applyQuaternion(q);const v=P.clone().addScaledVector(D,o);RAW=1;add(m,g,v.toArray());RAW=0};c('dark',r,r*.82,.13,0);c('steel',r*1.07,r*1.07,.03,.065);c('dark',r*.6,r*.45,.05,-.085);for(let k=0;k<4;k++)c('dark',r*.92,r*.92,.008,-.05-k*.018)};
 /* motore 1: due scarichi lucidi col paracalore; 2: prese d'aria del turbo e fasce sul fumaiolo; 3: fumaiolo grande carenato */
 TAG='mot1';con([0,[0,0,-.42][MOD],[0,0,-1.05][MOD]],()=>{for(const s of[1,-1]){const x=s*.80,z=-1.9;cyl(I,.16,.18,.05,[x,3.335,z],0,28);for(let k=0;k<6;k++)nut([x+Math.cos(k*1.047)*.145,3.37,z+Math.sin(k*1.047)*.145],'y',.014);
  tube(I,[[x,3.33,z],[x,4.2,z],[x,5.2,z],[x,5.95,z],[x+s*.02,6.16,z-.05],[x+s*.05,6.28,z-.20]],.078,60);for(let i=0;i<19;i++)tor(I,.120,.0075,[x,3.60+i*.085,z],[H,0,0]);for(let k=0;k<8;k++){const a=k*.785;rod(I,[x+Math.cos(a)*.120,3.55,z+Math.sin(a)*.120],[x+Math.cos(a)*.120,5.20,z+Math.sin(a)*.120],.007)}
  for(const y of[3.56,5.17])cyl(I,.128,.128,.03,[x,y,z],0,28);for(const y of[4.05,4.95])rod('steel',[x+s*(MOD===1?.11:-.11),y,z],[s*[.44,1.28,.22][MOD],y,z],.014)}});
 TAG='mot2';for(const s of[1,-1])con(MOD===2?[s*.75,-1.55,5.9]:[0,0,0],()=>{const x=s*[.90,.42,.40][MOD],z=[-1.08,-2.72,-1.08][MOD];rbox('white',.60,.62,.46,[x,3.62,z],0,.05);rbox('white',.66,.04,.52,[x,3.95,z],0,.015);for(let i=0;i<7;i++){box('dark',.50,.030,.03,[x,3.42+i*.066,z-.232],[.55,0,0]);box('dark',.03,.030,.36,[x+s*.302,3.42+i*.066,z],[0,0,s*-.55])}
  tube(I,[[x-s*.14,3.62,z-.20],[x-s*.14,3.62,z-.40],[x-s*.20,3.50,z-.52],[x-s*.26,3.30,z-.56]],.06,24);for(const a of[-.24,.24])for(const b of[-.17,.17])nut([x+a,3.975,z+b],'y',.012)});
 TAG='mot2f';if(MOD===0){for(const[y,h,m]of[[4.62,.30,'blue'],[4.44,.06,'white'],[4.80,.06,'white']])cyl(m,.523-(y-4.2)*.042+.008,.523-(y-4.2)*.042+.010,h,[0,y,-1.9],0,30)}else for(const o of FUMO[MOD])con(o,()=>{for(const[y,h,m]of[[4.62,.26,'blue'],[4.46,.05,'white'],[4.78,.05,'white']]){const f=FUM[MOD],k=(y-3.3)/f.h;RAW=1;add(m,grid(56,2,(u,v)=>f.p(u,k+(v-.5)*h/f.h,.014)));RAW=0}});
 TAG='mot3';con(MOD===2?[0,-.42,-1.05]:[0,0,0],()=>{const zc=-1.95,yy=v=>3.3+2.42*v,sup=(a,n)=>{const c=Math.cos(a),q=Math.sin(a);return[Math.sign(c)*Math.abs(c)**(2/n),Math.sign(q)*Math.abs(q)**(2/n)]},P=(u,v,o=0)=>{const[c,q]=sup(u*2*Math.PI,2.7),k=1-.16*v;return[(.60*k+o)*q,yy(v),zc-.20*v+(.82*k+o)*c]},G=(m,v0,v1,o,n=10)=>{RAW=1;add(m,grid(56,n,(u,v)=>P(u,lerp(v0,v1,v),o)));RAW=0};
  G('orange',0,.90,0,14);G('dark',.90,1.0,.012,3);G('white',.52,.545,.010,1);G('blue',.545,.70,.010,3);G('white',.70,.725,.010,1);{RAW=1;add('dark',grid(56,3,(u,v)=>P(u,lerp(1,.86,v),-.03)));add('dark',grid(56,1,(u,v)=>{const p=P(u,.87,-.03);return[p[0]*(1-v),p[1],lerp(p[2],zc-.17,v)]}));RAW=0}
  for(const v of[.02,.90,1.0]){const pts=Array.from({length:49},(_,i)=>P(i/48,v,.012));tube(v>.5?'dark':'steel',pts,v>.95?.028:.016,96)}
  for(const[x,z,r,h]of[[0,-1.88,.12,.60],[.17,-2.30,.075,.46],[-.17,-2.30,.075,.46]]){cyl(I,r,r,h+.35,[x,5.55+h/2,z],0,24);tor(I,r,.012,[x,5.72+h,z],[H,0,0])}
  for(const s of[1,-1]){for(let i=0;i<8;i++){const v=.10+i*.032,p=P(.25,v);rod('dark',[s*(p[0]+.012),p[1],zc-.02-.24],[s*(p[0]+.012),p[1]-.035,zc-.02+.24],.013)}const p=P(.25,.62);cyl('white',.17,.17,.02,[s*(p[0]+.012),p[1],zc-.12],[0,0,H],32);for(let k=0;k<4;k++){const a=k*H,c=Math.cos(a)*.10,q=Math.sin(a)*.10;rod('blue',[s*(p[0]+.026),p[1]-c*.3,zc-.12-q*.3],[s*(p[0]+.026),p[1]+c,zc-.12+q],.022)}}
  for(let i=0;i<8;i++){const p=P(.5,.06+i*.105);tube('steel',[[-.15,p[1],p[2]],[-.15,p[1],p[2]-.09],[.15,p[1],p[2]-.09],[.15,p[1],p[2]]],.012,14)}});
 /* scafo 1: parabordo di gomma pesante; 2: piastre di rinforzo; 3: ponte chiuso a prua (dorso di balena) */
 TAG='sca1';for(const s of[1,-1]){const Q=(o,e,t0,t1,n=70)=>Array.from({length:n+1},(_,i)=>{const t=lerp(t0,t1,1-Math.pow(1-i/n,1.6)),y=sheer(t)+o;return[s*(halfW(t,y)+e),y,zAt(t,y)]});RAW=1;
   const pr=[[-.02,-.15],[.10,-.13],[.17,-.07],[.185,0],[.17,.07],[.10,.13],[-.02,.15]];{const C=Q(-.72,0,0,.985,110),g=grid(110,6,(u,v)=>{const i=Math.min(110,Math.round(u*110)),p=C[i],a=C[Math.max(0,i-1)],b=C[Math.min(110,i+1)],tz=b[2]-a[2],tx=b[0]-a[0],L=Math.hypot(tz,tx)||1,nx=s*Math.abs(tz)/L,nz=Math.abs(tx)/L*(1),q=pr[Math.round(v*6)];return[p[0]+nx*q[0],p[1]+q[1],p[2]+nz*q[0]]});add('rubber',s>0?flip(g):g)}
   for(const o of[-.88,-.56])add('steel',new T.TubeGeometry(new T.CatmullRomCurve3(Q(o,.012,0,.982).map(p=>V3(...p))),120,.020,6));RAW=0;for(let i=0;i<34;i++){const t=.012+i*.0288;for(const o of[-.88,-.56]){const y=sheer(t)+o;nut([s*(halfW(t,y)+.036),y,zAt(t,y)],'x',.015)}}}
  {const Y=[1.15,1.6,2.05,2.5,2.95,3.35];tube('rubber',Y.map(y=>[0,y,zBow(y)+.02]),.17,40);for(const y of[1.3,1.9,2.5,3.1])tor('steel',.185,.016,[0,y,zBow(y)+.02],[H+.25,0,0])}
 TAG='sca2';for(const s of[1,-1])for(const[t0,t1,ya,yb]of[[.655,.715,.12,1.0],[.722,.782,.16,1.14],[.789,.849,.22,1.32],[.856,.916,.32,1.55],[.006,.066,.12,1.0],[.073,.115,.12,.62]]){const S=(u,v,o)=>{const t=lerp(t0,t1,u),y=lerp(ya,yb,v);return[s*(halfW(t,y)+o),y,zAt(t,y)]};RAW=1;const g=grid(8,6,(u,v)=>S(u,v,.026));add('steel',s>0?flip(g):g);
   for(const[f,fl]of[[(u,v)=>S(u,0,.026*(1-v)),1],[(u,v)=>S(u,1,.026*v),1],[(u,v)=>S(0,u,.026*v),1],[(u,v)=>S(1,u,.026*(1-v)),1]]){const e=grid(8,1,f);add('steel',s>0?flip(e):e)}RAW=0;
   for(let i=0;i<6;i++)for(const v of[.06,.94]){const p=S(.06+i*.176,v,.034);nut(p,'x',.017)}for(let i=1;i<4;i++)for(const u of[.06,.94]){const p=S(u,.06+i*.22,.034);nut(p,'x',.017)}}
 TAG='sca3';if(MOD===1)ghiaccio();else{const t0=MOD===2?.832:.803,zs=t=>zAt(t,sheer(t)),S=(t,a,o=0)=>{const y0=sheer(t)+.035,w=Math.max(.02,halfW(t,sheer(t))-.015),k=(t-t0)/(1-t0),h=lerp(1.0,.34,k*k*.4+k*.6),c=Math.cos(a*Math.PI),q=Math.sin(a*Math.PI);return[(w-o)*Math.sign(c)*Math.abs(c)**.62,y0+(h-o)*Math.abs(q)**.70,zs(t)]},T1=.988,tt=u=>lerp(t0,T1,1-(1-u)**1.35);
   RAW=1;add('white',grid(46,34,(u,v)=>S(tt(u),v)));add('white',flip(grid(46,34,(u,v)=>S(tt(u),v,.035))));add('white',grid(1,34,(u,v)=>S(t0,v,.035*(1-u))));{const p0=S(T1,.5);add('white',grid(10,20,(u,v)=>{const p=S(T1,v);return[p[0]*(1-u),lerp(p[1],sheer(1)+.12,u),lerp(p[2],zBow(sheer(1))+.06,u)]}))}
   tube('white',Array.from({length:41},(_,i)=>S(t0,i/40,-.012)),.038,90);for(const u of[.36,.68]){const t=tt(u);tube('white',Array.from({length:41},(_,i)=>S(t,i/40,-.004)),.016,80)}RAW=0;
   // centine sotto, golfare, bitta e ringhiera sopra
   for(const s of[1,-1]){const pr=[.02,.22,.44,.66,.86].map(u=>S(tt(u),s>0?.27:.73));for(const p of pr)rod('white',p,[p[0],p[1]+.60,p[2]],.020);for(const h of[.30,.60])tube('white',pr.map(p=>[p[0],p[1]+h,p[2]]),h>.5?.024:.015,50);const c=S(tt(.30),.5);cyl('steel',.075,.09,.24,[s*.34,c[1]+.08,c[2]],0,20);cyl('steel',.11,.11,.03,[s*.34,c[1]+.21,c[2]],0,20)}
   {const c=S(tt(.52),.5);rbox('white',.62,.62,.12,[0,c[1]+.02,c[2]],[H-.12,0,0],.08);tor('steel',.10,.013,[0,c[1]+.10,c[2]],[H,0,0])}
   rope('rope',[S(tt(.30),.5),S(tt(.36),.56),S(tt(.5),.66),S(tt(.7),.70)].map(p=>[p[0]+.34,p[1]+.03,p[2]]),.024,60)}
 /* stiva 1: altre pile di cassette; 2: vasche isolate; 3: gru pieghevole */
 TAG='sti1';for(const[i,z]of[[0,-6.93],[1,-7.62]])for(let j=0;j<3-i;j++)crateBox(['blue','crate','float','blue','crate'][i*2+j],[2.10,1.17+j*.315,z],rnd(.05,-.05),j===2-i);buoy('float',[2.10,1.17+.315+.40,-7.62],.22,[.3,0,.2]);
 TAG='sti2';{const vasca=(x,y,z,ry,w=.88,h=.60,d=.56)=>{const e=new T.Euler(0,ry,0),L=(a,b,c)=>{const v=V3(a,b,c).applyEuler(e);return[x+v.x,y+v.y,z+v.z]};rbox('crate',w,h,d,L(0,h/2+.07,0),[0,ry,0],.07);rbox('blue',w+.05,.075,d+.05,L(0,h+.10,0),[0,ry,0],.03);for(const a of[-.27,.27])rbox('crate',.13,.09,d,L(a,.045,0),[0,ry,0],.02);for(const a of[-.30,0,.30])for(const c of[1,-1])rbox('crate',.07,h*.78,.03,L(a,h*.5+.07,c*(d/2+.008)),[0,ry,0],.012);for(const a of[-.22,.22]){rbox('dark',.06,.11,.02,L(a,h+.06,-d/2-.035),[0,ry,0],.008)}tube('rope',[L(-.10,h+.145,0),L(-.08,h+.19,.01),L(.08,h+.19,-.01),L(.10,h+.145,0)],.011,16)};
   if(MOD===1){for(const s of[1,-1]){vasca(s*2.62,3.43,-1.25,1.57);vasca(s*2.62,3.43,-.28,1.57)}}else if(MOD===2){vasca(1.68,ponte(4.4),4.42,1.53);vasca(1.58,ponte(5.3),5.34,1.50);vasca(1.66,ponte(4.4)+.70,4.45,1.55,.84,.50,.54)}else{vasca(.49,3.31,-2.99,0,.84,.50,.54);vasca(-.49,3.31,-2.99,.04,.84,.50,.54);const y=dk(.735)+.03;vasca(1.36,y,4.80,.05);vasca(-1.36,y,4.80,-.04)}}
 TAG='sti3';{const x=2.17,z=-4.36,A=[x,2.62,z],B=[x,4.45,z-.62],C=[x,2.58,z-1.92];cyl('steel',.30,.32,.05,[x,1.03,z],0,28);for(let k=0;k<8;k++)nut([x+Math.cos(k*.785)*.27,1.065,z+Math.sin(k*.785)*.27],'y',.018);cyl('orange',.17,.21,1.0,[x,1.52,z],0,28);cyl('steel',.22,.22,.09,[x,2.03,z],0,30);rbox('orange',.34,.62,.36,[x,2.36,z],0,.04);
   trave('orange',A,B,.17,.24,.03);trave('orange',B,C,.14,.19,.025);trave('steel',[x,2.95,z-1.64],[x,2.30,z-2.09],.10,.13,.02);for(const p of[A,B])cyl('steel',.085,.085,.26,p,[0,0,H],22);cyl('steel',.05,.05,.20,C,[0,0,H],16);
   for(const[a,b,r]of[[[x,2.10,z-.17],[x,3.42,z-.45],.065],[[x,3.72,z-.52],[x,3.62,z-1.16],.055]]){const m=[0,1,2].map(i=>lerp(a[i],b[i],.56));rod('dark',a,m,r);rod(I,m,b,r*.5);cyl('steel',r*1.1,r*1.1,.10,a,[0,0,H],14)}
   for(const o of[-.055,.055])rope('rubber',[[x+o,2.15,z-.12],[x+o*1.8,2.9,z-.30],[x+o*1.6,3.8,z-.56],[x+o*1.6,4.50,z-.74],[x+o*1.5,4.0,z-1.12],[x+o*1.3,3.1,z-1.62]],.014,70);
   rod('wire',[x,2.30,z-2.08],[x,1.98,z-2.10],.009);rbox('yellow',.10,.13,.07,[x,1.93,z-2.10],0,.02);tube('steel',[[x,1.87,z-2.10],[x,1.80,z-2.10],[x,1.755,z-2.075],[x,1.745,z-2.12],[x,1.775,z-2.155]],.013,20);
   rbox('dark',.13,.20,.09,[x-.24,2.02,z+.05],0,.015);for(let k=0;k<4;k++){rod('steel',[x-.285+k*.03,2.12,z+.05],[x-.285+k*.03,2.21,z+.03],.004);cyl('red',.010,.010,.018,[x-.285+k*.03,2.215,z+.03],0,8)}box('yellow',.345,.06,.365,[x,2.55,z])}
 /* radar 1: secondo radar sull'albero; 2: cupola satellitare grande; 3: torretta termica, seconda cupola, antenne */
 suPl(()=>{TAG='rad1';rod('steel',[0,8.22,.66],[0,8.22,1.18],.045);rod('steel',[0,7.86,.68],[0,8.18,1.06],.028);cyl('white',.13,.17,.24,[0,8.38,1.16],0,24);cyl('dark',.045,.045,.06,[0,8.52,1.16],0,16);TAG='rad1r';perno('rad1r',[0,8.61,1.16],[0,1,0]);rbox('white',1.32,.11,.14,[0,8.61,1.16],0,.03);rbox('blue',.34,.112,.142,[0,8.61,1.16],0,.03);
 TAG='rad2';{const p=[-1.18,6.0,2.15];for(let k=0;k<3;k++){const a=k*2.094+.5;rod('white',[p[0]+Math.cos(a)*.42,5.93,p[2]+Math.sin(a)*.42],[p[0]+Math.cos(a)*.24,6.52,p[2]+Math.sin(a)*.24],.028);nut([p[0]+Math.cos(a)*.42,5.95,p[2]+Math.sin(a)*.42],'y',.03)}cyl('white',.36,.30,.08,[p[0],6.55,p[2]],0,34);cyl('white',.52,.44,.34,[p[0],6.76,p[2]],0,40);{const g=new T.SphereGeometry(.52,40,18,0,6.2832,0,H);RAW=1;add('white',g,[p[0],6.93,p[2]]);RAW=0}tor('steel',.522,.010,[p[0],6.93,p[2]],[H,0,0])
   for(const[x,h]of[[-1.72,2.9],[1.72,3.3]]){cyl('steel',.03,.04,.12,[x,5.99,-.86],0,14);rod('white',[x,6.04,-.86],[x,6.9,-.86],.018);rod('white',[x,6.9,-.86],[x*1.02,6.04+h,-.90],.010)}}
 TAG='rad3';{const g=new T.SphereGeometry(.19,26,18);cyl('white',.17,.21,.20,[0,6.03,3.55],0,28);cyl('dark',.15,.15,.05,[0,6.15,3.55],0,24);RAW=1;add('white',g,[0,6.32,3.55]);RAW=0;for(const o of[-.075,.075])cyl('glass',.052,.052,.03,[o,6.33,3.728],[H,0,0],20);cyl('dark',.062,.062,.02,[-.075,6.33,3.715],[H,0,0],20);cyl('dark',.062,.062,.02,[.075,6.33,3.715],[H,0,0],20);
   const p=[1.24,0,1.35];for(let k=0;k<3;k++){const a=k*2.094+1.1;rod('white',[p[0]+Math.cos(a)*.34,5.93,p[2]+Math.sin(a)*.34],[p[0]+Math.cos(a)*.18,6.42,p[2]+Math.sin(a)*.18],.024)}cyl('white',.36,.28,.30,[p[0],6.57,p[2]],0,34);{const d=new T.SphereGeometry(.36,34,16,0,6.2832,0,H);RAW=1;add('white',d,[p[0],6.72,p[2]]);RAW=0}tor('blue',.362,.012,[p[0],6.70,p[2]],[H,0,0]);
   for(let k=0;k<5;k++){const x=-.72+k*.36;if(Math.abs(x)>.1)rod('white',[x,10.33,.6],[x,10.33+.55+.25*(k%2),.6],.010)}for(const s of[1,-1]){const d=new T.SphereGeometry(.13,20,10,0,6.2832,0,H);cyl('white',.13,.10,.12,[s*.62,9.30,.6],0,20);add('white',d,[s*.62,9.36,.6])}tor('white',.20,.014,[0,10.72,.6],[0,0,0]);tor('white',.20,.014,[0,10.72,.6],[0,H,0])}});
 /* fari 1: quattro fari tondi sul tetto; 2: barre a led; 3: rastrelliera sull'arco e fari sull'albero */
 const FZ=[4.555,5.03,4.47][MOD],FY=[5.87,5.665,5.80][MOD];
 suPl(()=>{TAG='far1';for(const x of[-1.86,-1.36,1.36,1.86]){faretto([x,6.13,4.30],[0,-.12,1]);tube('steel',[[x-.13,6.14,4.29],[x-.135,5.97,4.27],[x+.135,5.97,4.27],[x+.13,6.14,4.29]],.012,16);cyl('steel',.03,.035,.03,[x,5.945,4.27],0,12)}});
 suPl(()=>{TAG='far2';led([0,FY,FZ],2.7,.10);for(const s of[1,-1]){for(const z of[.55,2.0])led([s*2.285,5.86,z],.62,.22,s*H);rod('steel',[s*1.20,FY+.02,FZ-.10],[s*1.20,FY,FZ-.02],.016)}});
 TAG='far3';rod('steel',[-1.75,5.83,-9.46],[1.75,5.83,-9.46],.028);for(const x of[-1.55,-.95,.95,1.55]){rod('steel',[x,5.70,-9.48],[x,5.83,-9.46],.018);led([x,5.90,-9.40],.42,.62)}suPl(()=>{for(const s of[1,-1]){rod('steel',[s*.10,7.92,.62],[s*.42,7.92,.86],.022);faretto([s*.42,8.02,.94],[s*.10,-.16,1],.16)}});
 TAG=''}
if(cfg.export){window.__parts=parts;window.__prn=PRN;window.__plo=PLOV[MOD];throw Error('esportata')}
