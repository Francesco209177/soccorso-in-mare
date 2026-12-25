
/* ───────── Manovre del sub fra barca e acqua: capriola all'indietro dal capo di banda, risalita dalla scaletta ─────────
   Tutto sta in coordinate della barca e si misura sullo scafo vero (le sue facce) quando il sub si prepara: cambiando barca o forma dello scafo non c'e' niente da ritoccare.
   o = distanza dalla mezzeria verso fuori, y in su, z verso prua; s = lato (-1 dritta) */
const MANV=(()=>{
/* z preferita della scaletta, una per barca; se li' c'e' un parabordo, una ringhiera o la coperta e' ingombra si cerca il posto buono piu' vicino */
const POSTO=[-5.0,-5.0,-5.0,-2.15],LATO=-1,DY=.29,R1=.0175,TAU=Math.PI*2;
let P=null,acq=.36;const smo=(a,b,x)=>sstep(a,b,x),s=LATO;
/* livello medio dell'acqua sulla barca */
G.ogni.push(dt=>{const w=pts.reduce((a,p,i)=>a+waterAt(i)*p.k,0)-B.p.y;acq+=(w-acq)*(1-Math.exp(-dt*.3))});
const bordo=z=>PICC.on?.27*sheer(tAt(z/.285,1.8))+.10:sheer(tAt(z,1.8)),largo=(y,z)=>PICC.on?PIC.mW(z,y):halfW(tAt(z,y),y),ponte=z=>PICC.on?.05:dk(tAt(z,1.8))+.05;
/* facce vicine alla murata da quel lato, in coordinate della barca */
function facce(z0,z1){boat.updateMatrixWorld(true);const L=[],iv=new T.Matrix4().copy(boat.matrixWorld).invert(),M=new T.Matrix4(),l=[],v=[V3(),V3(),V3()];if(PICC.on)PIC.g.traverse(o=>{if(o.isMesh&&!o.isSkinnedMesh&&!o.material.transparent)l.push(o)});else for(const m of bm)if(m.userData.r.m!=='vetro')l.push(m);
 const X0=largo(bordo(z0)-.05,z0)-1.1,Y0=ponte(z0)-.1,Y1=bordo(z1)+1.4;
 for(const m of l){let p=m;while(p&&p!==boat&&p.visible)p=p.parent;if(p!==boat)continue;M.multiplyMatrices(iv,m.matrixWorld);const g=m.userData.l?.[0]||m.geometry,A=g.attributes.position,I=g.index?.array,n=g.drawRange.count===Infinity?(I?I.length:A.count):Math.min(g.drawRange.count,I?I.length:A.count),id=M.elements.every((e,i)=>Math.abs(e-(i%5?0:1))<1e-6);
  for(let i=g.drawRange.start;i<n;i+=3){let a=0,b=0,c=0,f=0;for(let k=0;k<3;k++){const j=I?I[i+k]:i+k,q=v[k].fromBufferAttribute(A,j);if(!id)q.applyMatrix4(M);if(q.x*s>X0)f=1;if(q.z<z0)a++;if(q.z>z1)b++;if(q.y>Y1||q.y<-2.4)c++}if(f&&a<3&&b<3&&c<3)L.push([v[0].x*s,v[0].y,v[0].z,v[1].x*s,v[1].y,v[1].z,v[2].x*s,v[2].y,v[2].z])}}
 return L}
/* taglio della barca alla quota z: segmenti [o,y,o,y] */
function taglio(F,z){const S_=[];for(const f of F){const a=f[2]-z,b=f[5]-z,c=f[8]-z;if(a>0&&b>0&&c>0||a<0&&b<0&&c<0)continue;const e=[];for(const[i,j]of[[0,3],[3,6],[6,0]]){const p=f[i+2]-z,q=f[j+2]-z;if(p>0===q>0||p===q)continue;const k=p/(p-q);e.push(f[i]+(f[j]-f[i])*k,f[i+1]+(f[j+1]-f[i+1])*k)}if(e.length===4)S_.push(e)}return S_}
/* misure della murata a z: cima G, bordo fuori Xg e dentro Xi, larghezza massima Xm, ringhiera, sporgenze, posto libero in coperta */
function misura(F,z,W_){const y0=bordo(z),X0=largo(y0-.03,z),S_=taglio(F,z),I=[];for(const[a,b,c,d]of S_)if(Math.max(a,c)>X0-.3&&Math.min(a,c)<X0+.16)I.push([Math.min(b,d),Math.max(b,d)]);I.sort((a,b)=>a[0]-b[0]);let Gy=y0-.12;for(const[a,b]of I){if(b<Gy)continue;if(a>Gy+.035)break;Gy=b}if(!(Gy>y0-.1&&Gy<y0+.3))Gy=y0+.09;
 let Xg=0,Xi=9,Xm=0,ri=0,li=0;const D_=ponte(z);for(const[a,b,c,d]of S_){const x0=Math.min(a,c),x1=Math.max(a,c),h0=Math.min(b,d),h1=Math.max(b,d);if(h1>Gy-.10&&h0<Gy+.01&&x1<X0+.25&&x0>X0-.4){Xg=Math.max(Xg,x1);if(h1>Gy-.05)Xi=Math.min(Xi,x0)}if(h1>W_-.35&&h0<Gy+.02&&x1<X0+.9)Xm=Math.max(Xm,x1)}
 if(!Xg){Xg=X0+.06;Xi=X0-.10}Xi=Math.max(Xi,Xg-.34);for(const[a,b,c,d]of S_){const x0=Math.min(a,c),x1=Math.max(a,c),h0=Math.min(b,d),h1=Math.max(b,d);if(h1>Gy+.09&&h0<Gy+1.1&&x1>Xi-.12&&x0<Xg+.15)ri=1;if(h1>D_+.14&&h0<Gy+.5&&x1<Xi-.14)li=Math.max(li,x1)}
 let H=0;for(let y=W_-.35;y<Gy;y+=.1)H=Math.max(H,largo(y,z));return{z,G:Gy,Xg,Xi,Xm:Math.max(Xm,H),ri,gon:Math.max(0,Xm-H),lib:Xi-li,D:D_}}
/* sceglie il posto e prepara le misure P */
function prepara(){const mod=PICC.on?3:MODB.v|0,W_=clamp(acq,-.15,.65),zp=POSTO[mod],pic=PICC.on,zA=pic?-2.5:-8.6,zB=pic?.9:-3.0,F=facce(zA-.6,zB+.6),C=new Map,mis=z=>{z=Math.round(z*20)/20;let m=C.get(z);if(!m)C.set(z,m=misura(F,z,W_));return m};let b=null;
 for(let z=zA;z<=zB;z+=.1)for(const v of[1,-1]){const zs=z+v*.92;if(zs<zA||zs>zB)continue;let c=Math.abs(z-zp)*.16+(v<0?.12:0);for(const[q,w]of[[z,.32],[zs,.42]])for(const e of[-w,-w/2,0,w/2,w]){const m=mis(q+e);c+=(m.ri?1.1:0)+(m.gon>.13?1:0)*(e?.8:1.4)+clamp(.46-m.lib,0,.4)*1.6}if(!b||c<b.c)b={c,z,zs,v}}
 const a=mis(b.z),e=mis(b.zs);let Xm=0;for(const q of[-.26,0,.26])Xm=Math.max(Xm,mis(b.z+q).Xm);const top=a.G-.10,n=Math.ceil((top-(W_-1.38))/DY);
 P={s,mod,pic,W:W_,z:b.z,zs:b.zs,v:b.v,G:a.G,Gs:e.G,Xg:a.Xg,Xi:a.Xi,Xc:(a.Xg+a.Xi)/2,Xgs:e.Xg,Xis:e.Xi,Xcs:(e.Xg+e.Xi)/2,Xr:Xm+.135,D:a.D,Ds:e.D,yb:top-n*DY-.12,n,top,ri:[-.35,0,.35].some(q=>mis(b.z+q).ri||mis(b.zs+q).ri),costo:b.c};
 P.boa=[s*(P.Xg+1.7),P.z-(pic?2.9:4.4)]; // verso poppa, dietro la scaletta: cosi' non passa mai davanti alla telecamera nel tuffo e nella risalita
 P.yp=Math.max(P.D,P.G-.42);P.pre=P.yp>P.D+.16;P.y=i=>top-(n-i)*DY;P.f0=clamp(Math.round((W_-1.22-P.y(0))/DY),0,n-1);P.F=F;return P}
/* punto dell'arco dei montanti: v 0 sul lato mare, 1 sul lato coperta, oltre si scende lungo il montante di dentro */
const arco=v=>{const a=Math.PI*clamp(v,0,1);return[lerp(P.Xr,P.Xi-.19,(1-Math.cos(a))/2),P.G+.42+.365*Math.sin(a)-Math.max(0,v-1)+Math.min(0,v)]};
/* ── La scaletta: due montanti che scavalcano il capo di banda come quelli delle piscine, pioli, staffe allo scafo e un predellino dentro ── */
function geoScala(sotto=0){const p=P,L=[],cy=(r,h,q=8)=>new T.CylinderGeometry(r,r,h,q),X=(o,y,z)=>[s*o,y,z],A='#b4bbbf',tr=(a,b,r,c=A)=>{const u=V3(...a),v=V3(...b),d=v.clone().sub(u),l=d.length(),e=new T.Euler().setFromQuaternion(new T.Quaternion().setFromUnitVectors(V3(0,1,0),d.normalize()));L.push([cy(r,l),{p:u.add(v).multiplyScalar(.5).toArray(),r:[e.x,e.y,e.z],c}])},xi=p.Xi-.19;
 for(const e of[-.26,.26]){const z=p.z+e;if(sotto){tr(X(p.Xr,p.yb,z),X(p.Xr,p.G,z),.021)}
  else{const c=new T.CatmullRomCurve3([[p.Xr,p.yb],[p.Xr,p.W],[p.Xr,p.G+.30],...[0,1,2,3,4,5,6,7,8].map(i=>arco(i/8)),[xi,p.G+.30],[xi,p.D+.02]].map(q=>V3(s*q[0],q[1],z)),false,'centripetal');L.push([new T.TubeGeometry(c,mobile?40:84,.021,mobile?7:10),{c:A}]);
   // ganascia sul capo di banda, piede in coperta
   L.push([new T.BoxGeometry(p.Xr-xi+.03,.014,.05),{p:X((p.Xr+xi)/2,p.G+.007,z),c:'#8d9599'}]);L.push([cy(.045,.02,12),{p:X(xi,p.D+.01,z),c:'#23272a'}])}
  // staffe: tengono i montanti staccati dallo scafo
  for(const y of[p.G-.42,p.W+.12,p.yb+.25]){const h=largo(y,z);if(p.Xr-h<.9){tr(X(h-.02,y,z),X(p.Xr,y,z),.014);L.push([cy(.042,.028,12),{p:X(h+.012,y,z),r:[0,0,Math.PI/2],c:'#23272a'}])}}
  L.push([cy(.026,.05,10),{p:X(p.Xr,p.yb+.02,z),c:'#23272a'}])}
 for(let i=0;i<=p.n;i++){L.push([cy(R1,.52,10),{p:X(p.Xr,p.y(i),p.z),r:[Math.PI/2,0,0],c:A}]);L.push([cy(R1+.0035,.36,10),{p:X(p.Xr,p.y(i),p.z),r:[Math.PI/2,0,0],c:'#2b3033'}])}
 if(!sotto&&p.pre){const a=Math.min(p.z,p.zs)-.34,b=Math.max(p.z,p.zs)+.34,x=xi-.13;L.push([new T.BoxGeometry(.27,.03,b-a),{p:X(x,p.yp-.015,(a+b)/2),c:'#6f777b'}]);for(let i=0;i<Math.round((b-a)/.09);i++)L.push([new T.BoxGeometry(.25,.008,.03),{p:X(x,p.yp+.003,a+.06+i*.09),c:'#2b3033'}]);for(const z of[a+.05,b-.05])for(const q of[-.11,.11])tr(X(x+q,p.D,z),X(x+q,p.yp-.03,z),.014,'#8d9599')}
 // dove la ringhiera e' aperta: due candelieri col pomello
 if(!sotto&&p.ap)for(const z of p.ap){tr(X(p.Xc,p.G,z),X(p.Xc,p.apY,z),.019,'#c4c9cc');L.push([new T.SphereGeometry(.03,12,8),{p:X(p.Xc,p.apY+.01,z),c:'#c4c9cc'}])}
 return nauPz(L)}
/* su che cosa si posa una cosa lasciata cadere in coperta */
function appoggio(o,z,ym=P.G+.35){let y=P.D;for(const f of P.F){const ax=f[3]-f[0],az=f[5]-f[2],bx=f[6]-f[0],bz=f[8]-f[2],d=ax*bz-az*bx;if(Math.abs(d)<1e-7)continue;const px=o-f[0],pz=z-f[2],u=(px*bz-pz*bx)/d,v=(ax*pz-az*px)/d;if(u<0||v<0||u+v>1)continue;const h=f[1]+u*(f[4]-f[1])+v*(f[7]-f[1]);if(h<ym&&h>y)y=h}return y}
/* apre la ringhiera fra la scaletta e il posto dove ci si siede: si tolgono le facce, e si rimettono alla fine */
let aperte=[];
function varco(on){for(const[g,a,n]of aperte){g.index.array.set(a);g.index.needsUpdate=true;g.setDrawRange(0,n)}aperte=[];if(!on||!P.ri||P.pic)return;const a=Math.min(P.z,P.zs)-.52,b=Math.max(P.z,P.zs)+.52;let z0=a,z1=b,yy=0;
 for(const m of bm){if(m.userData.r.m==='vetro')continue;m.userData.l.forEach((g,l)=>{const A=g.attributes.position.array,I=g.index.array,n0=Math.min(g.drawRange.count,I.length);let n=0,cop=null;for(let i=0;i<n0;i+=3){let y=9,x=0,z=0,Y=-9,za=99,zb=-99;for(let k=0;k<3;k++){const j=I[i+k]*3;y=Math.min(y,A[j+1]);Y=Math.max(Y,A[j+1]);x+=A[j]*s/3;z+=A[j+2]/3;za=Math.min(za,A[j+2]);zb=Math.max(zb,A[j+2])}
   if(z>a&&z<b&&x>P.Xi-.12&&x<P.Xg+.15&&Y>P.G+.1&&y>P.G-.03&&Y<P.G+1.1){cop??=I.slice();z0=Math.min(z0,za);z1=Math.max(z1,zb);yy=Math.max(yy,Y);continue}if(n!==i){I[n]=I[i];I[n+1]=I[i+1];I[n+2]=I[i+2]}n+=3}if(cop){aperte.push([g,cop,n0]);g.setDrawRange(0,n);g.index.needsUpdate=true}})}
 if(aperte.length){P.ap=[z0,z1];P.apY=yy}}
let gr=null,matS=null;
function scala(on){if(!on){if(gr){gr.removeFromParent();gr.children.forEach(m=>m.geometry.dispose());gr=null}varco(0);return}if(!P)prepara();scala(0);varco(1);matS??=new T.MeshStandardMaterial({vertexColors:true,roughness:.36,metalness:.62});gr=new T.Group();const m=new T.Mesh(geoScala(),matS);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.layers.enable(1);gr.add(m);boat.add(gr);if(mobile&&typeof ordina==='function')ordina(gr);return gr}
/* ── Pose. Una posa: petto p, assetto q, schiena sp, sguardo te, mani h (0 sinistra, 1 destra), piedi g; vettori in coordinate della barca finche' suMondo non li porta fuori ── */
const mh=()=>({p:V3(),f:V3(0,1,0),k:V3(0,0,1),c:[.4,.4,.3],fu:.4,gi:0,w:0,testa:0,corpo:0}),mg=()=>({p:V3(),n:V3(0,1,0),d:V3(0,0,1),k:V3(0,0,1),w:0,corpo:0});
const nuovaPosa=()=>({p:V3(),q:new T.Quaternion(),w:0,sp:new Float32Array(12),te:V3(0,0,1),h:[mh(),mh()],g:[mg(),mg()],arma:{p:[0,0,0],d:[0,1,0],w:0},aria:1});
const v1=V3(),v2=V3(),v3=V3(),v4=V3(),v5=V3(),v6=V3(),mm=new T.Matrix4(),X=(v,o,y,z)=>v.set(s*o,y,z);
/* busto con la schiena inclinata di th: 0 dritto verso dentro, positivo all'indietro verso il mare */
const gira=(q,th,yaw=0,rol=0)=>{v1.set(0,Math.cos(th),0);v1.x=s*Math.sin(th);v2.set(-s*Math.cos(th),Math.sin(th),0);v3.crossVectors(v1,v2);mm.makeBasis(v3,v1,v2);q.setFromRotationMatrix(mm);if(yaw||rol)q.multiply(qR.setFromEuler(eR.set(0,yaw,rol)));return q},qR=new T.Quaternion(),eR=new T.Euler();
/* punto del corpo (spazio a riposo) portato in coordinate della barca con la posa L */
const delCorpo=(o,L,x,y,z)=>o.set(x,y-1.25,z).applyQuaternion(L.q).add(L.p);
/* presa di un tondo in C: a verso l'indice, n dove spinge il palmo, r raggio */
function presa(h,q,C,a,n,r,ch=1){h.k.copy(a).normalize();v1.copy(n).addScaledVector(h.k,-n.dot(h.k)).normalize();if(q)h.f.crossVectors(v1,h.k);else h.f.crossVectors(h.k,v1);h.p.copy(C).addScaledVector(h.f,-.079).addScaledVector(v1,-(.025+.56*r));h.c[0]=.98*ch;h.c[1]=1.02*ch;h.c[2]=.75*ch;h.testa=h.corpo=0}
/* piede col mezzo della pianta sul punto C, punta verso d, suola in giu' lungo n */
function posaPiede(g,C,d,n,av=.085){g.d.copy(d).normalize();g.n.copy(n).normalize();g.p.copy(C).addScaledVector(g.n,.085).addScaledVector(g.d,-av);g.corpo=0}
/* porta la coppia di versi a,b (perpendicolari) verso c,d girando, mai passando per lo zero */
const qa=new T.Quaternion(),qb=new T.Quaternion(),w1=V3(),w2=V3(),w3=V3(),base=(q,a,b)=>{w1.copy(a).normalize();w2.copy(b).addScaledVector(w1,-b.dot(w1)).normalize();w3.crossVectors(w1,w2);mm.makeBasis(w1,w2,w3);return q.setFromRotationMatrix(mm)};
const volta=(a,b,c,d,k)=>{if(k<=0)return;base(qa,a,b);base(qb,c,d);qa.slerp(qb,Math.min(1,k));a.set(1,0,0).applyQuaternion(qa);b.set(0,1,0).applyQuaternion(qa)};
/* come volta, ma piegando la strada verso una posa di mezzo (e,g) */
const qc=new T.Quaternion(),voltaP=(a,b,e,g,c,d,k)=>{base(qa,a,b);base(qc,e,g);base(qb,c,d);qa.slerp(qc,k);qc.slerp(qb,k);qa.slerp(qc,k);a.set(1,0,0).applyQuaternion(qa);b.set(0,1,0).applyQuaternion(qa)};
/* punta del piede in giu' di f radianti */
const punta=(g,f)=>{w1.crossVectors(g.n,g.d).normalize();g.n.applyAxisAngle(w1,f);g.d.applyAxisAngle(w1,f)};
const mescola=(A,B,k)=>{A.p.lerp(B.p,k);A.q.slerp(B.q,k);for(let i=0;i<12;i++)A.sp[i]=lerp(A.sp[i],B.sp[i],k);A.te.lerp(B.te,k);for(let q=0;q<2;q++){const a=A.h[q],b=B.h[q];a.p.lerp(b.p,k);volta(a.f,a.k,b.f,b.k,k);for(let i=0;i<3;i++)a.c[i]=lerp(a.c[i],b.c[i],k);a.w=lerp(a.w,b.w,k);a.fu=lerp(a.fu,b.fu,k);a.gi=lerp(a.gi,b.gi,k);const c=A.g[q],d=B.g[q];c.p.lerp(d.p,k);volta(c.d,c.n,d.d,d.n,k);c.k.lerp(d.k,k);c.w=lerp(c.w,d.w,k)}return A};
/* porta la posa L nel mondo M: posizione e rotazione della barca (o del fondale) */
function suMondo(L,M,p,q){M.p.copy(L.p).applyQuaternion(q).add(p);M.q.copy(q).multiply(L.q);M.w=L.w;M.sp.set(L.sp);M.te.copy(L.te).applyQuaternion(q);M.aria=L.aria;Object.assign(M.arma,L.arma);for(let i=0;i<2;i++){const a=L.h[i],b=M.h[i],c=L.g[i],d=M.g[i];b.p.copy(a.p);b.f.copy(a.f);b.k.copy(a.k);b.c[0]=a.c[0];b.c[1]=a.c[1];b.c[2]=a.c[2];b.w=a.w;b.fu=a.fu;b.gi=a.gi;b.testa=a.testa;b.corpo=a.corpo;if(!a.testa&&!a.corpo){b.p.applyQuaternion(q).add(p);b.f.applyQuaternion(q);b.k.applyQuaternion(q)}
  d.p.copy(c.p);d.n.copy(c.n);d.d.copy(c.d);d.k.copy(c.k);d.w=c.w;d.corpo=c.corpo;if(!c.corpo){d.p.applyQuaternion(q).add(p);d.n.applyQuaternion(q);d.d.applyQuaternion(q);d.k.applyQuaternion(q)}}return M}
/* mano piatta su maschera ed erogatore */
function manoMaschera(h,q,w){h.testa=1;h.corpo=0;h.p.set((q?-1:1)*.045,1.405,.225);h.f.set((q?1:-1)*.22,.97,-.05);h.k.set(q?-1:1,q?.2:.2,0);h.c[0]=.28;h.c[1]=.30;h.c[2]=.25;h.fu=.55;h.gi=.1;h.w=w}
/* seduto sul capo di banda, le spalle al mare. o: th inclinazione, z posto, gi sguardo a destra o sinistra (-1..1), re respiro, racc quanto e' raccolto, ms mano sulla maschera, piedi quanto poggiano */
function seduto(L,{th=0,z=P.zs,gi=0,re=0,racc=0,ms=1,piedi=1,man0=0,fuori=0,cosce=0}={}){const qui=z===P.zs,G_=qui?P.Gs:P.G,xc=(qui?P.Xcs:P.Xc)+fuori,xi=qui?P.Xis:P.Xi,yp=Math.max(P.yp,qui?P.Ds:P.D);gira(L.q,th);
 L.p.set(0,.468,.045).applyQuaternion(L.q).add(X(v4,xc,G_,z));L.sp.set([.04+.10*racc,.10*gi,0,.10+.20*racc+.012*re,.20*gi,0,.06+.16*racc-.012*re,.26*gi,0,.05*racc,0,0]);
 v4.set(.95*gi,.42*Math.abs(gi)*-.55+.05-.45*racc,1-.75*Math.abs(gi)).normalize().applyQuaternion(L.q);L.te.copy(v4);
 for(let q=0;q<2;q++){const S_=q?-1:1,g=L.g[q];const pu=qui?.60:.06,cp=Math.cos(pu),sp=Math.sin(pu);X(v1,-cp,sp,0);v1.z=S_*s*.16;X(v2,xi-(qui?.17:.21)-cp*.085,yp+sp*.085,z+S_*s*(.13+.02*q));posaPiede(g,v2,v3.copy(v1),X(v4,sp,cp,0));g.k.set(-s*.8,.62,S_*s*.24);
  if(racc>0||piedi<1){const k=Math.max(racc,1-piedi);delCorpo(v2,L,S_*.115,.60+.10*racc,.40);g.p.lerp(v2,k);v3.set(0,.93,.36).applyQuaternion(L.q);g.n.lerp(v3,k);v3.set(S_*.12,-.36,.93).applyQuaternion(L.q);g.d.lerp(v3,k);v3.set(S_*.22,.35,1).applyQuaternion(L.q);g.k.lerp(v3,k)}g.w=1}
 const mq=man0?1:0,a=L.h[mq],b=L.h[1-mq];manoMaschera(a,mq,ms);if(cosce>0)for(let q=0;q<2;q++)manoCoscia(L.h[q],q,cosce,re);else b.w=0;return L}
function manoCoscia(h,q,w,re=0){const S_=q?-1:1;h.corpo=1;h.testa=0;v1.set(0,-1,.12).normalize();h.f.set(-S_*.30,-.12,.95).normalize();if(q)h.k.crossVectors(h.f,v1);else h.k.crossVectors(v1,h.f);h.p.set(S_*.155,.955+.004*re,.30).addScaledVector(h.f,-.079).addScaledVector(v1,-.030);h.c[0]=.32;h.c[1]=.36;h.c[2]=.25;h.fu=.5;h.gi=.2;h.w=w}
/* la capriola: t secondi da quando ci si lascia andare. Prima fa perno sul bordo, poi cade libero girando */
const TP=.80,TH=1.12,EP=1.9;
function tuffo(L,t,man0){const k=clamp(t/TP,0,1),r=smo(.18,.9,k);if(t<=TP){const th=TH*Math.pow(k,EP);seduto(L,{th,racc:r,piedi:1-smo(.30,.72,k),man0,fuori:.05*smo(.4,1,k)});return th}
 const w=TH*EP/TP,u=t-TP,th=TH+w*u*(1-.10*u);seduto(L,{th:TH,racc:1,piedi:0,man0,fuori:.05});v4.copy(L.p);const c=Math.cos(TH),n=Math.sin(TH),vo=w*.468*c+.25,vy=-w*.468*n;gira(L.q,th);const p0=L.p;p0.copy(v4);p0.x+=s*vo*u;p0.y+=vy*u-4.9*u*u;
 raccolto(L,1,man0);v4.set(0,-.30,1).normalize().applyQuaternion(L.q);L.te.copy(v4);return th}
/* gambe e mani raccolte, legate al corpo */
function raccolto(L,k,man0){for(let q=0;q<2;q++){const S_=q?-1:1,g=L.g[q];g.corpo=1;g.p.set(S_*.115,.70,.40);g.n.set(0,.93,.36);g.d.set(S_*.12,-.36,.93);g.k.set(S_*.22,.35,1);g.w=k}manoMaschera(L.h[man0?1:0],man0?1:0,k);L.h[man0?0:1].w=0}
/* momento in cui la bombola tocca: quota dell'acqua yw in coordinate della barca */
function impatto(yw){const L=nuovaPosa();for(let t=TP*.8;t<2.4;t+=.01){tuffo(L,t,0);delCorpo(v1,L,0,1.45,-.26);delCorpo(v2,L,0,1.05,-.26);if(Math.min(v1.y,v2.y)<yw)return t}return 1.4}
/* ── Salita ── fi = pioli saliti (0..N); piedi alternati, la mano opposta segue mezzo passo dopo; piede e mano saltano un piolo alla volta */
const quale=(fi,q,rit)=>{const N=P.n-P.f0,f=clamp(fi-rit,0,N+.999),k=Math.floor(f),r=f-k,m=k%2===0?1:0;let da,a;if(q===m){da=k?k-1:0;a=Math.min(N,k+1);if(k>=N)da=N-1;const u=smo(.08,.72,r);return{i:lerp(da,a,u),u,a:da,b:a}}da=Math.min(N,k);return{i:da,u:0,a:da,b:da}};
/* petto sopra il piolo del piede d'appoggio: a gamba quasi tesa quando l'altro piede parte */
const HC=.885,yh=()=>P.y(P.f0)+HC;
function inScala(L,fi,{re=0}={}){const N=P.n-P.f0,f=clamp(fi,0,N),base=P.y(P.f0)+DY*f,pend=Math.sin(fi*Math.PI)*.5;gira(L.q,-.10,0,pend*.05);X(L.p,P.Xr+.335,base+HC-.03*Math.pow(Math.sin(f*Math.PI),2),P.z+s*pend*-.045);
 L.sp.set([.10,.05*pend,.05*pend,.05+.01*re,-.07*pend,-.04*pend,.02,-.06*pend,-.03*pend,0,0,0]);X(L.te,-.80,.62+.1*Math.sin(f*2),s*.12*pend);
 for(let q=0;q<2;q++){const S_=q?-1:1,g=L.g[q],a=quale(fi,q,0),li=Math.sin(Math.PI*a.u);X(v2,P.Xr+.15*li,P.y(P.f0)+DY*a.i+R1+.05*li,P.z+S_*s*.115);X(v3,-1,-.06,S_*s*.16);posaPiede(g,v2,v3,v4.set(-s*.06,1,0));punta(g,.30*li);g.k.set(-s*.72,.34,S_*s*.46);g.w=1;
  manoSale(L.h[q],q,quale(fi,1-q,.38),1)}return L}
const HM=5; // pioli fra piedi e mani
/* mano sul piolo, o sul montante quando i pioli sono finiti */
function manoSale(h,q,a,w){const S_=q?-1:1,y=P.y(P.f0)+DY*(a.i+HM),li=Math.sin(Math.PI*a.u),alto=i=>P.y(P.f0)+DY*(i+HM)>P.top+.02?1:0,su=lerp(alto(a.a??a.i),alto(a.b??a.i),a.u),yy=y-.06*Math.log1p(Math.exp((y-P.G-.60)/.06));presa(h,q,X(v4,P.Xr+.09*li,y,P.z+S_*s*.135),v2.set(0,0,-S_*s),v3.set(-s*.86,-.50,0),R1,1-.62*li);h.fu=.55;h.gi=.35;h.w=w;
 if(su>0){const o=hP;presa(o,q,X(v4,P.Xr+.07*li,yy,P.z+S_*s*.26),v2.set(-s*.12,1,0),v3.set(-s*.72,0,-S_*s*.70),.021,1-.62*li);h.p.lerp(o.p,su);volta(h.f,h.k,o.f,o.k,su)}}
const hP=mh(),hR=mh();
/* mano sull'arco del montante: v come in arco(); dalla cima in poi il pollice torna in su */
function manoArco(h,q,v,w){const S_=q?-1:1,[o,y]=arco(v),a=Math.PI*clamp(v,0,1),b=smo(.5,.95,v);v2.set(-s*Math.sin(a),lerp(Math.cos(a),1,b),0);v3.set(-s*.72,0,-S_*s*.70).lerp(v4.set(0,-1,-S_*s*.35),Math.sin(a)*(1-b));presa(h,q,X(v4,o,y,P.z+S_*s*.26),v5.copy(v2),v6.copy(v3),.021,1);h.fu=lerp(.7,.4,b);h.gi=.1;h.w=w}
/* k 0..1: dal piolo in cima a seduto sul capo di banda, una gamba alla volta */
const pA=[V3(),V3(),V3(),V3()];
function scavalca(L,k,{re=0}={}){const A=LA,C=LB,yb=Math.max(P.yp,P.D);inScala(A,P.n-P.f0+.999,{re});seduto(C,{z:P.z,ms:0,re,cosce:0});
 // in piedi a cavallo del capo di banda, poi dentro, poi si siede all'indietro
 const m=smo(.08,.60,k),e=smo(.74,1,k),b=Math.sin(Math.PI*smo(.02,.9,k));X(v4,P.Xi-.23,yb+1.17,P.z);L.p.lerpVectors(A.p,v4,m);L.p.y+=.04*Math.sin(Math.PI*m);L.p.lerp(C.p,e);gira(qb,-.24);L.q.copy(A.q).slerp(qb,m).slerp(C.q,e).multiply(qR.setFromEuler(eR.set(0,0,-.07*Math.sin(TAU*smo(.02,.95,k)))));for(let i=0;i<12;i++)L.sp[i]=lerp(A.sp[i],C.sp[i],e)+(i===0||i===3||i===6?.09*b:0);L.te.copy(A.te).lerp(v4.set(-s*.8,-.60,0),smo(0,.3,k)).lerp(C.te,smo(.76,1,k)).normalize();
 for(let q=0;q<2;q++){const S_=q?-1:1,g=L.g[q],a=A.g[q],c=C.g[q],u=q?smo(.02,.42,k):smo(.44,.86,k),su=Math.sin(Math.PI*u);/* prima la destra a ginocchio alto; la sinistra segue col tallone in su */
  pA[0].copy(a.p);if(q){X(pA[1],P.Xg+.13,P.G+.27,a.p.z+S_*s*.03);X(pA[2],P.Xi-.05,P.G+.24,c.p.z+S_*s*.03)}else{X(pA[1],P.Xg+.12,P.G+.23,a.p.z+S_*s*.03);X(pA[2],P.Xi-.03,P.G+.17,c.p.z+S_*s*.03)}pA[3].copy(c.p);const t=u*3,i=Math.min(2,t|0),f=t-i;const p0=pA[Math.max(0,i-1)],p1=pA[i],p2=pA[i+1],p3=pA[Math.min(3,i+2)];for(const ax of['x','y','z']){const m1=i?(p2[ax]-p0[ax])/2:p2[ax]-p1[ax],m2=i<2?(p3[ax]-p1[ax])/2:p2[ax]-p1[ax],f2=f*f,f3=f2*f;g.p[ax]=(2*f3-3*f2+1)*p1[ax]+(f3-2*f2+f)*m1+(3*f2-2*f3)*p2[ax]+(f3-f2)*m2}
  g.n.copy(a.n);g.d.copy(a.d);volta(g.d,g.n,c.d,c.n,u);punta(g,(q?-.25:1.05)*su);g.k.copy(a.k).lerp(c.k,u);if(q){g.k.y+=.8*su;g.k.z+=S_*s*.35*su}else{g.k.y-=.55*su;g.k.z+=S_*s*.10*su}g.w=1;
  const h=L.h[q],ha=A.h[q];h.testa=h.corpo=0;h.p.copy(ha.p);h.f.copy(ha.f);h.k.copy(ha.k);h.c[0]=ha.c[0];h.c[1]=ha.c[1];h.c[2]=ha.c[2];h.fu=ha.fu;h.gi=ha.gi;h.w=1;const o=hP,z=q?smo(.10,.32,k):smo(.02,.22,k),y_=q?smo(.36,.56,k):smo(.46,.68,k);manoArco(o,q,lerp(.10,.55,smo(.10,.50,k)),1);if(y_>0){manoArco(hR,q,1.06,1);o.p.lerp(hR.p,y_);o.p.x+=s*.09*Math.sin(Math.PI*y_);volta(o.f,o.k,hR.f,hR.k,y_);o.fu=lerp(o.fu,hR.fu,y_)}h.p.lerp(o.p,z);volta(h.f,h.k,o.f,o.k,z);h.fu=lerp(h.fu,o.fu,z)}
 L.w=1;return L}
const LA=nuovaPosa(),LB=nuovaPosa(),LC=nuovaPosa();
/* attaccato alla scaletta con mezzo corpo in acqua: yw pelo dell'acqua li', fs piolo da cui partira', mi pioli delle due mani ({a,b,u} da a verso b), k quanto e' gia' montato (piedi sui pioli), pi = quale pinna si sfila (0 nessuna, 1 destra, 2 sinistra), kp avanzamento */
const parte=yw=>clamp(Math.round((yw+.10-yh())/DY),0,Math.max(0,P.n-P.f0-3));
function appeso(L,{yw,fs=0,fh=fs,mi=null,k=0,pi=0,kp=0,t=0}){inScala(L,fs);const hy=yh()-HC+DY*(fh+HM),morb=(v,a,b,w=.05)=>{v=a+w*Math.log1p(Math.exp((v-a)/w));return b-w*Math.log1p(Math.exp((b-v)/w))},y=morb(yw+.02+(pi?.12*smo(0,.3,kp)*(1-smo(.75,1,kp)):0),hy-.52,hy+.30);L.p.y=lerp(y+.02*Math.sin(t*1.7),L.p.y,k);L.p.x+=s*.10*(1-k);
 for(let q=0;q<2;q++){const S_=q?-1:1,h=L.h[q],g=L.g[q];if(k<1){const io=hR,m=mi?.[q],u=m?smo(0,1,m.u):0;manoSale(io,q,{i:m?lerp(m.a,m.b,u):fs,u,a:m?m.a:fs,b:m?m.b:fs},1);h.p.lerp(io.p,1-k);volta(h.f,h.k,io.f,io.k,1-k);for(let j=0;j<3;j++)h.c[j]=lerp(h.c[j],io.c[j],1-k)}
  // gambe che pendono e si muovono piano, poi vanno sui pioli
  if(k<1){const a=Math.sin(t*1.5+q*Math.PI);delCorpo(v2,L,S_*.15,.16+.05*Math.max(0,a),-.12-.16*a);g.p.lerpVectors(v2,g.p,k);v3.set(S_*.1,-.80,.55).applyQuaternion(L.q);v5.set(0,.55,.80).applyQuaternion(L.q);volta(g.d,g.n,v3,v5,1-k);v3.set(S_*.2,.1,1).applyQuaternion(L.q);g.k.lerpVectors(v3,g.k,k)}}
 if(pi){const q=pi===1?1:0,S_=q?-1:1,g=L.g[q],h=L.h[q],u=smo(0,.34,kp)*(1-smo(.50,.88,kp));L.sp[0]+=.16*u;L.sp[3]+=.26*u;L.sp[6]+=.22*u;L.sp[5]+=S_*.10*u;delCorpo(v2,L,S_*-.02,.83,.30);g.p.lerp(v2,u);v3.set(-S_*.93,-.25,.12).applyQuaternion(L.q);v5.set(-S_*.1,.62,-.75).applyQuaternion(L.q);volta(g.d,g.n,v3,v5,u);v3.set(S_*1,.35,.45).applyQuaternion(L.q);g.k.lerp(v3,u);
  const r=smo(0,.36,kp)*(1-smo(.69,1,kp));if(r>0){const o=hP;/* al tallone, sfila di lato, poi su e lancia oltre la murata */const a=smo(.36,.47,kp),b=smo(.45,.65,kp),c=smo(.60,.72,kp);const ar=Math.sin(Math.PI*b);delCorpo(v4,L,S_*(lerp(lerp(.10,.30,a),.38,b)+.05*ar),lerp(lerp(.84,.92,a),1.50,b)+.20*c,lerp(lerp(.27,.32,a),.32,b)+.15*ar+.14*c);v2.set(-S_*.35*(1-b),lerp(.35,.80,b),lerp(.85,-.55,b)).applyQuaternion(L.q);v3.set(-S_*lerp(.80,.92,b),lerp(-.10,.10,b),lerp(.55,.25,b)).applyQuaternion(L.q);presa(o,q,v6.copy(v4),v4.copy(v2),v2.copy(v3),.02,lerp(1,.35,smo(.67,.73,kp)));h.p.lerp(o.p,r);/* dal piolo al fianco il braccio scende in avanti, palmo in giu' */v5.set(0,-.25,1).applyQuaternion(L.q);v6.set(-S_,0,0).applyQuaternion(L.q);voltaP(h.f,h.k,v5,v6,o.f,o.k,r);for(let j=0;j<3;j++)h.c[j]=lerp(h.c[j],o.c[j],r)}v3.set(S_*.25,-.35*u,1).applyQuaternion(L.q);L.te.lerp(v3,.8*u).normalize()}
 return L}
return{POSTO,arco,appoggio,bordo,inBarca:v=>v.sub(B.p).applyQuaternion(qR.copy(B.q).invert()),nelMondo:v=>v.applyQuaternion(B.q).add(B.p),pelo:(x,z,w)=>{v1.set(x,w,z).sub(B.p).applyQuaternion(qR.copy(B.q).invert());return v1.y},prepara,P:()=>P,largo,scala,geoScala,nuovaPosa,suMondo,mescola,seduto,coscia:manoCoscia,tuffo,impatto,raccolto,volta,voltaP,inScala,scavalca,appeso,parte,delCorpo,gira,TP,DY,acqua:()=>clamp(acq,-.15,.65)}})();
G.dev={...G.dev,MANV};
