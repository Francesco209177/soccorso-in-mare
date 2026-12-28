/* ───────── SCA: la scaletta di recupero della motovedetta ─────────
   Undici stecche legate da quattro cinghie, fissate al bordo del varco: una per lato, sempre a bordo, ripiegata a pacco sul bordo quando non serve.
   Buttata fuori e' una catena vera: cade, si srotola, urta la fiancata, nell'acqua galleggia poco e si lascia portare. Chi ha forza la usa come scala a pioli; per chi non ne ha i marinai tirano su
   il bordo esterno con due cime e diventa una culla che lo arrotola fino in coperta.
   Conti in misure della barca, dal lato in uso: X verso fuori, Y in alto, Z lungo la barca. Ogni stecca ha due punti (i capi delle cinghie). Stati s.st: 'pacco' 'giu' 'culla' 'su' ───────── */
const SCA=(()=>{const N=11,PS=.235,ME=.62,FZ=[0,.32,.68,1],RS=.031,s={st:'pacco',g:1,t:0,su:0,peso:[],pronta:0,hl:0,um:0},n2=N*2,P=new Float32Array(n2*3),V=new Float32Array(n2*3),Q=new Float32Array(n2*3),
 a1=V3(),a2=V3(),a3=V3(),gL=V3(),wL=V3(),q1=new T.Quaternion(),mI=new T.Matrix4(),mR=new T.Matrix4(),X_=V3(),Y_=V3(),Z_=V3();let ste=null,nas=null,cim=null,prof=null;
const XV=()=>VED.J.varco[2],YV=()=>VED.J.varco[3]+.05,ZV=()=>(VED.J.varco[0]+VED.J.varco[1])/2;
/* ripiegata: tre colonne sul bordo, a zig zag. La prima stecca e' quella attaccata alla barca, in basso; l'ultima sta in cima, pronta a volare per prima */
const piega=(i,o)=>{const r=Math.floor(i/3),c=r%2?2-i%3:i%3;return o.set(XV()-.045-c*.066,YV()+.012+r*.060,0)};
const zk=k=>ZV()+(k%2?-ME:ME);
/* larghezza dello scafo alle varie quote, una volta sola: sotto il galleggiamento rientra, e la scaletta resta staccata */
const scafo=y=>{const u=clamp((y+1.6)/.2,0,14.99),i=u|0;return lerp(prof[i],prof[i+1],u-i)};
function fai(){if(s.pronta||!VED.pronta)return;prof=[];for(let i=0;i<=16;i++)prof.push(VED.mW(ZV(),-1.6+i*.2)||0);
 ste=new T.InstancedMesh(SBQ.geoI(VED.D.p,['sta'],0),VED.mm,N*2);ste.frustumCulled=false;ste.castShadow=true;ste.layers.enable(1);VED.g.add(ste);
 // cinghie: nastri a due facce, un tratto fra una stecca e l'altra diviso in tre, per i due lati
 {const S=N*3+1,nv=S*2*2*FZ.length*2,G_=new T.BufferGeometry(),t=new Uint8Array(nv*4),u=new Float32Array(nv*2),ix=[],M=VED.D.M;nas={S,p:new Float32Array(nv*3),n:new Float32Array(nv*3)};let v=0;
  for(let l=0;l<2;l++)for(let f=0;f<FZ.length;f++)for(let e=0;e<2;e++){const o=v;for(let i=0;i<S;i++)for(let w=0;w<2;w++,v++){t[v*4]=225;t[v*4+1]=f===0||f===3?M.cinghia:M.giallo;t[v*4+2]=128;u[v*2]=(w-.5)*.044;u[v*2+1]=i*PS/3;if(i<S-1&&w===0){const a=o+i*2;e?ix.push(a,a+2,a+1,a+1,a+2,a+3):ix.push(a,a+1,a+2,a+1,a+3,a+2)}}}
  G_.setAttribute('position',new T.BufferAttribute(nas.p,3).setUsage(T.DynamicDrawUsage));G_.setAttribute('normal',new T.BufferAttribute(nas.n,3).setUsage(T.DynamicDrawUsage));G_.setAttribute('uv',new T.BufferAttribute(u,2));G_.setAttribute('tin',new T.BufferAttribute(t,4,true));G_.setIndex(ix);nas.m=new T.Mesh(G_,VED.mm);nas.m.frustumCulled=false;nas.m.castShadow=true;nas.m.layers.enable(1);VED.g.add(nas.m)}
 cim=[0,1].map(()=>{const c=SBQ.cima({mat:VED.mm,mi:VED.D.M.cima,r:.011,n:22});c.g.visible=false;VED.g.add(c.g);return c});s.pronta=1;impacca(1);for(const l of[1,-1])disegna(l,true)}
function impacca(g){s.g=g;s.st='pacco';s.t=s.su=s.um=0;s.peso.length=0;for(let k=0;k<n2;k++){piega(k>>1,a1);P[k*3]=Q[k*3]=a1.x;P[k*3+1]=Q[k*3+1]=a1.y;P[k*3+2]=Q[k*3+2]=zk(k);V[k*3]=V[k*3+1]=V[k*3+2]=0}if(cim)for(const c of cim)c.g.visible=false}
/* centro della stecca i (0 in alto) nel lato in uso; sopra la prima: -1 il bordo, -2 e oltre la coperta */
function piolo(i,o){if(i<0)return o.set(i===-1?XV()-.10:i===-2?XV()-.34:XV()-.52,YV()-.012,0);i=Math.min(i,N-1);const a=i*6;return o.set((P[a]+P[a+3])/2,(P[a+1]+P[a+4])/2,(P[a+2]+P[a+5])/2-ZV())}
/* fuori bordo: l'ultima stecca vola piu' lontano e si tira dietro le altre */
function butta(g){if(s.st==='giu')return;if(g!==s.g||s.st!=='pacco'){const v=s.g;impacca(g);if(v!==g)disegna(v,true)}s.st='giu';s.t=0;s.tuf=0;for(let k=0;k<n2;k++){const i=k>>1,o=k*3;V[o]=1.5+.17*i+rnd(.12,-.12);V[o+1]=1.5+.10*i+rnd(.1,-.1);V[o+2]=rnd(.08,-.08)}if(AC)SNB.via('legno',.42)}
const ritira=()=>{if(s.st==='pacco')return;s.st='su';s.t=0;s.su=0;for(const c of cim)c.g.visible=false};
/* ── un passo della catena (h secondi) ── */
function passo_(h){const xv=XV(),yv=YV(),sott=s.st==='su'?s.su*N:0,I=boat.matrixWorld.elements;
 for(let k=0;k<n2;k++){const o=k*3,i=k>>1;if(i<sott){piega(i,a1);const w=14;for(let j=0;j<3;j++){const m=j===0?a1.x:j===1?a1.y:zk(k),d=P[o+j]-m;V[o+j]+=(-w*w*d-2*w*V[o+j])*h;P[o+j]+=V[o+j]*h}Q[o]=P[o];Q[o+1]=P[o+1];Q[o+2]=P[o+2];continue}
  const x=P[o]*s.g,y=P[o+1],z=P[o+2],yw=I[1]*x+I[5]*y+I[9]*z+I[13],w=clamp((s.hw-yw)/.10+.5,0,1);let ax=gL.x*s.g*(1-w*.88),ay=gL.y*(1-w*.88),az=gL.z*(1-w*.88);const c=lerp(.35,4.6,w);ax-=(V[o]-wL.x*s.g*w)*c;ay-=(V[o+1]-wL.y*w)*c;az-=(V[o+2]-wL.z*w)*c;
  for(const p of s.peso)if(p.i===i){ax+=(p.x||0);ay-=p.f}
  V[o]+=ax*h;V[o+1]+=ay*h;V[o+2]+=az*h;Q[o]=P[o];Q[o+1]=P[o+1];Q[o+2]=P[o+2];P[o]+=V[o]*h;P[o+1]+=V[o+1]*h;P[o+2]+=V[o+2]*h;
  if(w>.5&&!s.bagn_?.[k]&&s.st==='giu'){(s.bagn_??=[])[k]=1;if(V[o+1]<-1.2){a3.set(x,y,z).applyMatrix4(boat.matrixWorld);for(let e=0;e<7;e++)emit(a3.x+rnd(.2,-.2),s.hw+.05,a3.z+rnd(.2,-.2),rnd(1.4,-1.4),rnd(2.6,.8),rnd(1.4,-1.4),rnd(.8,.4),1);if(!s.tuf&&AC){s.tuf=1;SNB.via('secchio',.35)}}}}
 for(let r=0;r<14;r++){for(let k=0;k<n2;k++){const i=k>>1;if(i<sott)continue;const o=k*3;let ax,ay,az,wa=1,L=PS;if(i){const q=o-6;ax=P[q];ay=P[q+1];az=P[q+2];wa=i-1<sott?0:1}else{ax=xv-.01;ay=yv-.02;az=zk(k);wa=0;L=.13}
   const dx=P[o]-ax,dy=P[o+1]-ay,dz=P[o+2]-az,l=Math.sqrt(dx*dx+dy*dy+dz*dz)||1e-6;if(l>L){const e=(l-L)/l/(1+wa),x=dx*e,y=dy*e,z=dz*e;P[o]-=x;P[o+1]-=y;P[o+2]-=z;if(wa){P[o-6]+=x;P[o-5]+=y;P[o-4]+=z}}}
  for(let i=Math.ceil(sott);i<N;i++){const a=i*6,b=a+3,dx=P[a]-P[b],dy=P[a+1]-P[b+1],dz=P[a+2]-P[b+2],l=Math.sqrt(dx*dx+dy*dy+dz*dz)||1e-6,e=(l-ME*2)/l/2;P[a]-=dx*e;P[a+1]-=dy*e;P[a+2]-=dz*e;P[b]+=dx*e;P[b+1]+=dy*e;P[b+2]+=dz*e}
  // fiancata e coperta: una stecca non ci passa attraverso
  for(let k=0;k<n2;k++){if((k>>1)<sott)continue;const o=k*3,y=P[o+1];if(y<yv-.03){const m=(y>.95?xv+.012:scafo(y))+RS+.006;if(P[o]<m)P[o]=m}else if(P[o]<xv+.005&&y<yv+.012)P[o+1]=yv+.012}}
 const u=1/h;for(let k=0;k<n2;k++){if((k>>1)<sott)continue;const o=k*3;for(let j=0;j<3;j++)V[o+j]=clamp((P[o+j]-Q[o+j])*u,-9,9)}}
/* ── culla: le stecche seguono un percorso che dal bordo scende fra scafo e corpo, gli gira sotto, risale fuori e arriva alle mani. C centro del corpo, H le mani, k quanto e' gia' culla ── */
const PT=Array.from({length:16},()=>[0,0]);let nPT=0;const pun=(x,y)=>{PT[nPT][0]=x;PT[nPT][1]=y;nPT++};
function percorso(cx,cy,hx,hy,de){const R=.265,ax=XV()+.015,ay=YV()+.01;nPT=0;pun(ax,ay);if(de<1){let dx=ax-cx,dy=ay-cy,d=Math.max(Math.hypot(dx,dy),R*1.02);const t1=Math.atan2(dy,dx)+Math.acos(R/d);dx=hx-cx;dy=hy-cy;d=Math.max(Math.hypot(dx,dy),R*1.02);let t2=Math.atan2(dy,dx)-Math.acos(R/d);while(t2<t1)t2+=6.28319;while(t2-t1>6.28319)t2-=6.28319;for(let i=0;i<=9;i++){const a=lerp(t1,t2,i/9);pun(cx+Math.cos(a)*R,cy+Math.sin(a)*R)}pun(hx,hy)}
 if(de>0){// il corpo e' in coperta: la scaletta gli resta stesa sotto e il capo e' ai piedi dei marinai
  const n=nPT>1?nPT:12;for(let i=1;i<n;i++){const u=i/(n-1),x=ax-.92*u,y=YV()+.022+.03*Math.sin(u*9)*u;if(de>=1){pun(x,y)}else{PT[i][0]=lerp(PT[i][0],x,de);PT[i][1]=lerp(PT[i][1],y,de)}}}}
function lungo(l,o){for(let i=1;i<nPT;i++){const a=PT[i-1],b=PT[i],d=Math.hypot(b[0]-a[0],b[1]-a[1]);if(l<=d||i===nPT-1){const t=d>1e-4?Math.min(l/d,1):0;o.set(lerp(a[0],b[0],t),lerp(a[1],b[1],t),i===nPT-1&&l>d?l-d:0);return o}l-=d}return o}
function culla(c,dt){s.st='culla';percorso(c.x,c.y,c.hx,c.hy,c.de||0);const w=lerp(5,13,sstep(0,1.2,s.um+=dt)),E=Math.exp(-w*dt);for(let k=0;k<n2;k++){const o=k*3,i=k>>1;lungo(.10+PS*i,a1);const av=a1.z;if(av>0){a1.x-=Math.min(av,.35)*.35;a1.y=Math.max(YV()+.03,a1.y-av*1.2)}for(let j=0;j<3;j++){const m=j===0?a1.x:j===1?a1.y:zk(k),d=P[o+j]-m,q=V[o+j]+w*d;P[o+j]=m+(d+q*dt)*E;V[o+j]=(V[o+j]-w*q*dt)*E}}
 /* le due cime vanno dai capi dell'ultima stecca alle mani, finche' la stecca non ci arriva */
 cim.forEach((q,e)=>{const o=(N*2-2+e)*3,h=c.mani?.[e];if(!h){q.g.visible=false;return}a1.set(P[o]*s.g,P[o+1],P[o+2]);const d=a1.distanceTo(h);if(d<.18){q.g.visible=false;return}q.tendi(a1,h,.02)})}
/* ── disegno: stecche e cinghie di un lato; fermo = ripiegata ── */
const cr=(a,b,c,d,t)=>{const u=t*t,v=u*t;return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*u+(3*b-a-3*c+d)*v)},pk=(i,e,j,fermo)=>{if(i<0)return j===0?XV()-.01:j===1?YV()-.02:ZV()+(e?-ME:ME);i=Math.min(i,N-1);if(fermo){piega(i,a2);return j===0?a2.x:j===1?a2.y:ZV()+(e?-ME:ME)}return P[(i*2+e)*3+j]};
function disegna(g,fermo){const l=g>0?0:1;for(let i=0;i<N;i++){a1.set(pk(i,0,0,fermo)*g,pk(i,0,1,fermo),pk(i,0,2,fermo));a2.set(pk(i,1,0,fermo)*g,pk(i,1,1,fermo),pk(i,1,2,fermo));Z_.copy(a1).sub(a2).normalize();X_.set(1,0,0).addScaledVector(Z_,-Z_.x).normalize();Y_.crossVectors(Z_,X_);mI.makeBasis(X_,Y_,Z_).setPosition((a1.x+a2.x)/2,(a1.y+a2.y)/2,(a1.z+a2.z)/2);ste.setMatrixAt(l*N+i,mI)}ste.instanceMatrix.needsUpdate=true;
 const{S,p,n}=nas;let v=l*S*2*2*FZ.length;for(let f=0;f<FZ.length;f++){const F=FZ[f],c=[];for(let i=0;i<S;i++){const u=i/3,j=Math.min(Math.floor(u),N-1),t=u-j,r=[];for(let q=0;q<3;q++){const e=m=>lerp(pk(m,0,q,fermo),pk(m,1,q,fermo),F);r.push(cr(e(j-2<-1?-1:j-2),e(j-1),e(j),e(j+1),t))}r[0]*=g;c.push(r)}
  for(let e=0;e<2;e++)for(let i=0;i<S;i++){const A=c[Math.max(0,i-1)],B_=c[Math.min(S-1,i+1)],tx=B_[0]-A[0],ty=B_[1]-A[1],L=Math.hypot(tx,ty)||1,k=e?-1:1,nx=-ty/L*k*g,ny=tx/L*k*g;for(let w=0;w<2;w++,v++){p[v*3]=c[i][0];p[v*3+1]=c[i][1];p[v*3+2]=c[i][2]+(w-.5)*.044;n[v*3]=nx;n[v*3+1]=ny;n[v*3+2]=0}}}
 nas.m.geometry.attributes.position.needsUpdate=nas.m.geometry.attributes.normal.needsUpdate=true}
/* ── un fotogramma ── */
let ac=0;function muovi(dt){if(!s.pronta||dt<=0)return;
 // l'acqua accanto al varco: serve a chi sale, alla culla e alla ripresa. La sonda segue la barca anche con la scaletta riposta: posata solo al lancio, per qualche fotogramma dava il livello di un altro punto del mare
 a1.set(s.g*(XV()+.6),0,ZV()).applyMatrix4(boat.matrixWorld);probeD[50*4]=a1.x;probeD[50*4+1]=a1.z;s.hw=waterAt(50);
 if(s.st==='pacco')return;s.t+=dt;
 if(s.st!=='culla'){if(s.st==='su'){s.su=Math.min(1.02,s.su+dt/2.6)}
  // gravita' e acqua viste dalla barca
  q1.copy(boat.quaternion).invert();gL.set(0,-9.81,0).applyQuaternion(q1);acquaV(s.hw,wL);wL.x-=B.v.x;wL.z-=B.v.z;wL.y=clamp(pV[50],-3,3)-B.v.y;wL.applyQuaternion(q1);
  ac=Math.min(ac+dt,.09);while(ac>=1/90){passo_(1/90);ac-=1/90}
  if(s.st==='su'&&s.su>1&&s.t>3.1){impacca(s.g);s.bagn_=null}}
}
const mostra=()=>{if(s.pronta&&(s.st!=='pacco'||s.dis)){disegna(s.g,false);s.dis=s.st!=='pacco'}},zero=()=>{if(!s.pronta)return;impacca(s.g);s.bagn_=null;disegna(1,true);disegna(-1,true)};
Object.assign(s,{N,PS,piolo,butta,ritira,culla,impacca,muovi,mostra,zero,fai,XV,YV,ZV,capo:(e,o)=>{const k=(N*2-2+e)*3;return o.set(P[k]*s.g,P[k+1],P[k+2])}});return s})();
G.dev={...G.dev,SCA};
