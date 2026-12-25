/* ───────── Carta nautica apribile ─────────
   Terra, case, moli e scogli vengono dalla geometria del porto gia' caricata, cosi' la carta mostra sempre il paese vero; il fondale da una formula che passa per le tre zone.
   Le forme stanno nel riferimento del porto (X,Z in metri); la carta e' in metri a est (E=-x) e a nord (N=z). Tutto chiuso in un blocco: fuori resta solo G.carta. */
{
const sx=seaD.x,sy=seaD.y,EN=(X,Z)=>[-X*sy-Z*sx,Z*sy-X*sx]; // e' una riflessione: la stessa formula riporta indietro
const[LAT0,LON0]=[[44*60+7.4,9*60+41.6],[68*60+4.2,13*60+33.1],[14*60+3.8,-61*60+2.7]][MO],MLON=1852*Math.cos(LAT0/60*Math.PI/180),DECL=3+40/60;
const tela=(w,h)=>{const c=document.createElement('canvas');c.width=Math.max(1,w|0);c.height=Math.max(1,h|0);return c};
const ha=(x,y)=>{let h=Math.imul(x|0,374761393)+Math.imul(y|0,668265263)|0;h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296};
const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j,a=u*u*(3-2*u),b=v*v*(3-2*v);return lerp(lerp(ha(i,j),ha(i+1,j),a),lerp(ha(i,j+1),ha(i+1,j+1),a),b)};
const fb=(x,y,o=3)=>{let s=0,a=.5,n=0;for(;o--;){s+=a*vn(x,y);n+=a;x=x*2.03+7.1;y=y*2.03+3.7;a*=.5}return s/n};

/* ── Fondale ── profondita' in metri: pendio che segue la costa, secca, banco piatto e fossa; al centro di ogni zona vale quanto dice l'ecoscandaglio */
const zXZ=z=>[-z.d*Math.sin(z.a),z.d*Math.cos(z.a)];
function fonR(X,Z){const c=coastZ(X),d0=Z-c;if(d0<=0)return d0;const w=d0*.6,m=(2*c+coastZ(X-w)+coastZ(X+w)+coastZ(X-w/2)+coastZ(X+w/2))/6,d=Math.max(2,lerp(d0,Z-m,sstep(10,90,d0)));
 let b=.19*d+1e-4*Math.max(0,Math.min(d,900)-250)**2+.17*Math.max(0,d-900);b*=1+.40*(fb(X*.0036+11,Z*.0036,2)-.5)*sstep(15,180,d);b+=(fb(X*.013,Z*.013,2)-.5)*Math.min(12,b*.20);
 const g=(x,z,a,b,t)=>{const p=X-x,q=Z-z,C=Math.cos(t),S=Math.sin(t);return((p*C+q*S)/a)**2+((q*C-p*S)/b)**2};
 b-=34*Math.exp(-g(122,337,88,50,.35))+9*Math.exp(-g(58,380,26,22,0));b+=24*Math.exp(-g(-225,385,120,52,-.2));{const q=g(-240,502,150,84,-.25);b-=34*Math.exp(-q*q*.8)}
 if(Z>520){const x=117+(Z-771)*.2+34*Math.sin((Z-771)*.0085),s=60+.1*(Z-560);b+=(235*sstep(540,771,Z)+.22*Math.max(0,Z-771))*Math.exp(-(((X-x)/s)**2))}
 // dentro i moli il fondo e' dragato
 const p=nelPorto(X,Z)?1:sstep(104,56,Z)*sstep(56,20,Math.abs(X))*(Z>40);return p?lerp(b,4.3+.045*(Z+46)+.9*(vn(X*.06,Z*.06)-.5),p):b}
const BAC=[[-77,-60],[-88,-14],[-82,20],[-60,45],[-26,57],[26,57],[63,38],[85,12],[89,-20],[77,-60]],nelPorto=(X,Z)=>{if(Z>57||Math.abs(X)>89)return false;let k=false;for(let i=0,j=9;i<10;j=i++){const[a,b]=BAC[i],[c,d]=BAC[j];if(b>Z!==d>Z&&X<(c-a)*(Z-b)/(d-b)+a)k=!k}return k};
let corr=null;const fondo=(X,Z)=>{corr??=ZONE.map(z=>{const c=zXZ(z);return[...c,z.h-fonR(...c)]});let b=fonR(X,Z);if(b>0)for(const[x,z,k]of corr)b+=k*Math.exp(-((X-x)**2+(Z-z)**2)/6400);return b};G.fondo=fondo;
const ROC=[176,coastZ(176)-15];
/* Mare libero: fondali del largo, senza terra */
const fonL=(E,N)=>{const r=1-Math.abs(2*fb(E*.00042+3,N*.00042+8,3)-1);return 420+560*fb(E*.0005,N*.0005,3)+190*(r-.5)+38*(fb(E*.0042,N*.0042,3)-.5)-250*Math.exp(-(((E+16890)/330)**2+((N-2430)/230)**2))};

/* ── Curve di livello ── griglia g (w per h), soglia l: spezzate in unita' di cella; .c se chiusa */
function*curveP(g,w,h,l){const nx=new Int32Array(w*h*2).fill(-1),pr=new Uint8Array(w*h*2),R=[],P=k=>{const i=k>>1,x=i%w,y=i/w|0,a=g[i],b=g[k&1?i+w:i+1],t=(l-a)/(b-a);return k&1?[x,y+t]:[x+t,y]},e=(x,y)=>{nx[x]=y;pr[y]=1};
 for(let j=0;j<h-1;j++){if(w>999&&j%90===89)yield;for(let q=j*w,f=q+w-1;q<f;q++){const c=(g[q]>l)|(g[q+1]>l)<<1|(g[q+w+1]>l)<<2|(g[q+w]>l)<<3;if(!c||c===15)continue;const t=q*2,r=t+3,b=(q+w)*2,s=t+1;
  switch(c){case 1:e(s,t);break;case 2:e(t,r);break;case 4:e(r,b);break;case 8:e(b,s);break;case 3:e(s,r);break;case 6:e(t,b);break;case 12:e(r,s);break;case 9:e(b,t);break;case 7:e(s,b);break;case 14:e(t,s);break;case 13:e(r,t);break;case 11:e(b,r);break;case 5:e(s,t);e(r,b);break;case 10:e(t,r);e(b,s)}}}if(w>999)yield;
 const via=k=>{const p=[P(k)];for(let m=nx[k];nx[k]=-1,m>=0;){p.push(P(m));if(m===k)break;const n=nx[m];nx[m]=-1;m=n}if(p.length>3&&p[0][0]===p.at(-1)[0]&&p[0][1]===p.at(-1)[1])p.c=1;R.push(p)};
 for(let k=0;k<nx.length;k++)if(nx[k]>=0&&!pr[k])via(k);for(let k=0;k<nx.length;k++)if(nx[k]>=0)via(k);return R}
const curve=(...a)=>{const g=curveP(...a);for(;;){const r=g.next();if(r.done)return r.value}};
/* toglie i punti che non servono (scarto massimo t) */
function snel(p,t){const n=p.length;if(n<4)return p;const K=new Uint8Array(n);K[0]=K[n-1]=1;const h=n>>1,S=p.c?[[0,h],[h,n-1]]:[[0,n-1]];if(p.c)K[h]=1;while(S.length){const[a,b]=S.pop(),[x,y]=p[a],dx=p[b][0]-x,dy=p[b][1]-y,l=Math.hypot(dx,dy)||1;let m=0,k=0;for(let i=a+1;i<b;i++){const d=Math.abs((p[i][0]-x)*dy-(p[i][1]-y)*dx)/l;if(d>m){m=d;k=i}}if(m>t){K[k]=1;S.push([a,k],[k,b])}}const r=p.filter((_,i)=>K[i]);r.c=p.c;return r}
const metri=(L,x,y,s)=>L.map(p=>{const r=p.map(q=>[x+q[0]*s,y+q[1]*s]);r.c=p.c;return r});
/* spezzate in un tracciato: morbide (curve per i punti medi) o dritte */
function segno(t,p,m){const n=p.length;if(n<2)return;if(!m){t.moveTo(...p[0]);for(let i=1;i<n;i++)t.lineTo(...p[i]);if(p.c)t.closePath();return}
 const h=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];if(p.c){t.moveTo(...h(p[0],p[1]));for(let i=1;i<n;i++)t.quadraticCurveTo(...p[i],...h(p[i],p[i===n-1?1:i+1]));t.closePath()}else{t.moveTo(...p[0]);for(let i=1;i<n-1;i++)t.quadraticCurveTo(...p[i],...h(p[i],p[i+1]));t.lineTo(...p[n-1])}}
const lung=p=>{let s=0;for(let i=1;i<p.length;i++)s+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);return s};

/* ── Terra dalla geometria vera ── */
const TX0=-832,TX1=648,TZ0=-560,TZ1=76; // riquadro della terra che sta sul foglio
const terra={ok:0};
/* genera a passi, cosi' il lavoro si spalma su piu' fotogrammi */
function*rilievo(){const L=terra,no=PORT.strati?.nomi||{},cl=new Uint8Array(256).fill(3);for(const n in no)cl[no[n]]=/^(falesia|scoglio|roccia)/.test(n)?2:/^(coppi|ardesia|tetto|tegol)/.test(n)?5:/^(o_|q_|persian|porton|serrand|ringhier|insegn|rete|tessut)/.test(n)?0:3;cl[no.cemento??9]=6;cl[240]=cl[241]=cl[244]=0;cl[242]=4;cl[243]=0;
 const pezzi=new Map();for(const m of land.children){const g=m.geometry,a=g?.attributes;if(m.isInstancedMesh||m.material!==landM||!a?.aux||!g.index)continue;pezzi.set(a.position,g)}
 // quote del terreno ogni 4 metri
 const p=4,w=(TX1-TX0)/p+1|0,h=(14-TZ0)/p+1|0,H=new Float32Array(w*h).fill(-5);
 for(const[at,g]of pezzi){const P=at.array,I=g.index.array,A=g.attributes.aux.array;for(let i=0;i<I.length;i+=3){if(!(i%9000))yield;const a=I[i],b=I[i+1],c=I[i+2];if(cl[A[a*4+1]]!==4)continue;const ax=(P[a*3]-TX0)/p,az=(P[a*3+2]-TZ0)/p,bx=(P[b*3]-TX0)/p,bz=(P[b*3+2]-TZ0)/p,cx=(P[c*3]-TX0)/p,cz=(P[c*3+2]-TZ0)/p,d=(bx-ax)*(cz-az)-(cx-ax)*(bz-az);if(!d)continue;
   for(let y=Math.max(0,Math.ceil(Math.min(az,bz,cz))),Y=Math.min(h-1,Math.floor(Math.max(az,bz,cz)));y<=Y;y++)for(let x=Math.max(0,Math.ceil(Math.min(ax,bx,cx))),X=Math.min(w-1,Math.floor(Math.max(ax,bx,cx)));x<=X;x++){const u=((x-ax)*(cz-az)-(cx-ax)*(y-az))/d,v=((bx-ax)*(y-az)-(x-ax)*(bz-az))/d;if(u<-1e-4||v<-1e-4||u+v>1.0002)continue;H[y*w+x]=P[a*3+1]*(1-u-v)+P[b*3+1]*u+P[c*3+1]*v}}}
 L.H=H;L.hw=w;L.hh=h;const quota=L.quota=(X,Z)=>{const x=clamp((X-TX0)/p,0,w-1.01),y=clamp((Z-TZ0)/p,0,h-1.01),i=x|0,j=y|0,u=x-i,v=y-j,q=j*w+i;return Math.max(0,(H[q]*(1-u)+H[q+1]*u)*(1-v)+(H[q+w]*(1-u)+H[q+w+1]*u)*v)};yield;
 // pianta: rosso costa e scogliere, verde piazzali e strade, blu costruzioni (la lettura di un punto obbliga a dipingere subito, un pezzo per passo)
 const S=1.7,W_=(TX1-TX0)*S|0,z0=-330,H_=(TZ1-z0)*S|0,c=tela(W_,H_),g=c.getContext('2d',{willReadFrequently:true});g.fillStyle='#000';g.fillRect(0,0,W_,H_);g.setTransform(S,0,0,S,-TX0*S,-z0*S);g.globalCompositeOperation='lighter';
 g.beginPath();g.moveTo(TX0-9,z0-9);for(let x=TX0-9;x<=TX1+9;x+=2)g.lineTo(x,coastZ(x));g.lineTo(TX1+9,z0-9);g.fillStyle='#f00';g.fill();
 const COL=['','#0f0','#f00','#00f'];let tr=0;
 for(const[at,G_]of pezzi){const P=at.array,I=G_.index.array,A=G_.attributes.aux.array,F=[0,new Path2D,new Path2D,new Path2D];let n=0;const via=()=>{for(let k=1;k<4;k++){g.fillStyle=COL[k];g.fill(F[k]);F[k]=new Path2D}n=0;g.getImageData(0,0,1,1)};
  for(let i=0;i<I.length;i+=3){const a=I[i]*3,b=I[i+1]*3,q=I[i+2]*3;let k=cl[A[I[i]*4+1]];if(k<2||k===4)continue;const X=P[a],Z=P[a+2];if(X<TX0||X>TX1||Z<z0)continue;const ux=P[b]-X,uz=P[b+2]-Z,vx=P[q]-X,vz=P[q+2]-Z,ar=ux*vz-uz*vx,ya=P[a+1],yb=P[b+1],yq=P[q+1],y=(ya+yb+yq)/3;
   if(k===2){if(Math.abs(ar)<.12||Math.max(ya,yb,yq)<.35)continue}else{const uy=yb-ya,vy=yq-ya,nx=uy*vz-uz*vy,nz=ux*vy-uy*vx;if(Math.abs(ar)<.24||y<.3||Math.abs(ar)<.24*Math.hypot(nx,ar,nz))continue;const d=y-quota((X+P[b]+P[q])/3,(Z+P[b+2]+P[q+2])/3);if(d>26&&y>90)continue;k=k===5||d>2.7&&!(k===6&&Math.abs(X)>78&&d<12)?3:1} // il cemento fuori dal paese e' la strada costiera, anche dove corre alta sul muraglione
   const f=F[k];f.moveTo(X,Z);if(ar>0){f.lineTo(P[b],P[b+2]);f.lineTo(P[q],P[q+2])}else{f.lineTo(P[q],P[q+2]);f.lineTo(P[b],P[b+2])}f.closePath();tr++;if(++n>2500){via();yield}}via();yield}
 const C=[0,1,2].map(()=>new Uint8Array(W_*H_));for(let y=0;y<H_;y+=90){const n=Math.min(90,H_-y),D=g.getImageData(0,y,W_,n).data;for(let i=0,j=y*W_;i<D.length;i+=4,j++){C[0][j]=D[i];C[1][j]=D[i+1];C[2][j]=D[i+2]}yield}c.width=1;
 const giro=function*(k,t,min){const R=yield*curveP(C[k],W_,H_,127);yield;return metri(R.map(q=>snel(q,t*S)),TX0,z0,1/S).filter(q=>lung(q)>min)};
 L.costa=yield*giro(0,.35,5);yield;L.piazze=yield*giro(1,.3,7);yield;L.muri=[];L.case=(yield*giro(2,.32,9)).filter(q=>{let x=0,z=0;for(const p of q){x+=p[0];z+=p[1]}x/=q.length;z/=q.length;if(z<coastZ(x)+3||Math.abs(x)>104)return 1;L.muri.push(q)});yield;L.tr=tr;L.mura=C[2];L.occ=(X,Z,r)=>{let n=0,t=0;for(let y=Math.max(0,(Z-r-z0)*S|0);y<Math.min(H_,(Z+r-z0)*S);y+=2)for(let x=Math.max(0,(X-r-TX0)*S|0);x<Math.min(W_,(X+r-TX0)*S);x+=2){t++;n+=C[2][y*W_+x]>127}return t?n/t:0};
 // tratteggio del rilievo: da ogni curva di livello si scende per la massima pendenza
 for(let k=0;k<2;k++){const q=H.slice();for(let y=1;y<h-1;y++)for(let x=1;x<w-1;x++){const i=y*w+x;if(H[i]>0)q[i]=(H[i]*4+H[i-1]+H[i+1]+H[i-w]+H[i+w])/8}H.set(q)}yield;
 const T_=[],oc=new Uint8Array((TX1-TX0>>1)*(20-TZ0>>1)),gr=(X,Z)=>[(quota(X+3,Z)-quota(X-3,Z))/6,(quota(X,Z+3)-quota(X,Z-3))/6];L.livelli=[];
 for(let l=5;l<260;l+=11){const V=metri(curve(H,w,h,l),TX0,TZ0,p).filter(q=>lung(q)>30);if(l%22===5)L.livelli.push(...V);let k=0;for(const q of V){let r=1.5;for(let i=1;i<q.length;i++){const[ax,az]=q[i-1],dx=q[i][0]-ax,dz=q[i][1]-az,s=Math.hypot(dx,dz);for(;r<s;r+=2.6*(.75+.5*ha(k,l))){let X=ax+dx*r/s,Z=az+dz*r/s,m=0;const o=[X,Z];for(let j=0;j<3;j++){const[a,b]=gr(X,Z),n=Math.hypot(a,b);if(n<.05)break;m=Math.max(m,n);const f=Math.min(7,3.55/n)*(.86+.28*ha(k+j,l+7));X-=a/n*f;Z-=b/n*f;const y=(Z-TZ0>>1)*(TX1-TX0>>1)+(X-TX0>>1);if(j&&oc[y]>1)break;oc[y]++;o.push(X,Z);if(quota(X,Z)<1.2)break}if(o.length>5){const e=o[0]-X,f=o[1]-Z,[ex,nn]=EN(e,f);T_.push({o,m,k:k++,l:clamp(.5+.5*(ex*.7-nn*.7)/(Math.hypot(e,f)||1),0,1)})}else k++}r-=s}}yield}
 L.tratti=T_;
 // cime quotate
 L.cime=[];for(let y=6;y<h-6;y++)for(let x=6;x<w-6;x++){const v=H[y*w+x];if(v<26)continue;let ok=1;for(let b=-6;b<7&&ok;b++)for(let a=-6;a<7;a++)if(H[(y+b)*w+x+a]>v){ok=0;break}if(ok)L.cime.push([TX0+x*p,TZ0+y*p,Math.round(v)])}L.cime.sort((a,b)=>b[2]-a[2]);
 // scogli sparsi: contorni irregolari
 L.scogli=[];for(const m of massi)for(const k of m.l){const s=Math.abs(k.m.elements[0])+Math.abs(k.m.elements[1])+Math.abs(k.m.elements[2]);if(k.p.y<-.75)continue;L.scogli.push([k.p.x,k.p.z,Math.min(3.4,Math.max(.7,s*.62)),k.p.y])}
 L.ok=1}
/* ── Fogli ── o: riquadro interno (E0,N0,E1,N1); M: dal riferimento del foglio allo schermo; ve: da est e nord al riferimento */
const ISO=[2,5,10,20,30,40,50,75,100,150,200,250,300,350,400,450,500,600,700,800,900,1000],MAG=new Set([10,20,50,100,200,300,400,500,700,1000]);
function*batimetria(f,x0,z0,x1,z1,p){const w=(x1-x0)/p+1|0,h=(z1-z0)/p+1|0,g=new Float32Array(w*h);let m=0;for(let j=0;j<h;j++){for(let i=0;i<w;i++){const v=g[j*w+i]=f.fondo(x0+i*p,z0+j*p);if(v>m)m=v}if(j%6===5)yield}
 f.iso=[];for(const l of ISO){if(l>=m)break;const L=metri(curve(g,w,h,l),x0,z0,p).filter(q=>lung(q)>45),P=new Path2D;for(const q of L)segno(P,q,1);f.iso.push({l,L,P});yield}
 // velo d'acqua: piu' colore dove e' basso, con un gradino a 10, 20 e 50 metri
 const c=f.velo=tela(w,h),x=c.getContext('2d'),D=x.createImageData(w,h);for(let i=0;i<g.length;i++){const d=Math.max(0,g[i]);D.data[i*4]=D.data[i*4+1]=D.data[i*4+2]=255;D.data[i*4+3]=255*Math.min(1,.40*Math.exp(-d/9)+.17*sstep(11,8.5,d)+.15*sstep(21.5,18.5,d)+.11*sstep(53,47,d)+.12*Math.exp(-d/150))}x.putImageData(D,0,0);f.vq=[x0-p/2,z0-p/2,w*p,h*p]}
const costiero={id:'c',o:[-1340,-640,460,760],M:[-sy,sx,-sx,-sy],ve:EN,fondo,terra,oe:0,on:0,rosa:[-585,-300,118],get nomi(){return this.nn??=[...ZONE.map(z=>{const[E,N]=EN(...zXZ(z));return[z.n,E,N,{i:1,b:1,z:1,dy:1}]}),[['Mare di Ponente','Mare di Norvegia','Mar dei Caraibi'][MO],-905,470,{i:1,z:2},.28,1.7]]}};
function*foglioCosta(){const f=costiero;if(f.ok)return;if(!terra.ok)yield*rilievo();yield*batimetria(f,-832,-192,848,1456,8);
 const L=terra,P=(l,m)=>{const p=new Path2D;for(const q of l)segno(p,q,m);return p};
 // terra: la costa aperta si chiude lontano, dietro le montagne
 const a=L.costa.filter(q=>!q.c).sort((a,b)=>lung(b)-lung(a))[0];L.Pc=P(L.costa);const t=L.Pt=new Path2D;if(a){t.moveTo(...a[0]);for(const q of a)t.lineTo(...q);const s=a.at(-1)[0]>a[0][0]?1:-1;t.lineTo(1500*s,a.at(-1)[1]);t.lineTo(1500*s,-1500);t.lineTo(-1500*s,-1500);t.lineTo(-1500*s,a[0][1]);t.closePath()}for(const q of L.costa)if(q.c)segno(t,q);
 L.Pmare=new Path2D;L.Pmare.rect(-4000,-4000,8000,8000);L.Pmare.addPath(t);L.Pp=P(L.piazze);L.Pm=P(L.muri);{const m=q=>{let a=0,x=0,z=0;for(let i=0;i<q.length;i++){const[b,c]=q[i],[d,e]=q[(i+1)%q.length];a+=b*e-d*c;x+=b/q.length;z+=c/q.length}return[Math.abs(a/2),x,z]},f=L.case.filter(q=>{const[a,x,z]=m(q);return a>60&&(Math.hypot(x+55,z+170)<50&&a>500||Math.hypot(x-ROC[0],z-ROC[1])<20)}),n=new Set(f);L.Pf=P(f);L.Pk=P(L.case.filter(q=>!n.has(q)))}L.Pl=P(L.livelli,1);yield;
 L.Ps=[new Path2D,new Path2D];for(const[X,Z,r]of L.scogli){const p=L.Ps[r>1.5?0:1],n=r>1.5?8:6,a=ha(X*7,Z*7)*6;for(let i=0;i<n;i++){const s=r*(.72+.5*ha(X*9+i*13,Z*9)),t=a+i/n*6.283,q=[X+Math.cos(t)*s,Z+Math.sin(t)*s];i?p.lineTo(...q):p.moveTo(...q)}p.closePath()}
 f.ok=1}
/* Foglio del largo per il mare libero: si ridisegna quando la barca ne esce */
const LARGO=[-16200,2140],largo={id:'l',M:[1,0,0,-1],ve:(E,N)=>[E,N],fondo:fonL,terra:null,oe:LARGO[0],on:LARGO[1],nomi:[]};
function*foglioLargo(E,N){const f=largo,q=1000,ce=Math.round(E/q)*q,cn=Math.round(N/q)*q;f.o=[ce-1300,cn-950,ce+1300,cn+950];f.rosa=[ce-790,cn-440,170];f.nomi=[[MND.pa,ce+330,cn+640,{i:1,z:2}],[['Santuario dei Cetacei','Rotta dei Merluzzi','Corrente delle Antille'][MO],ce+560,cn-660,{i:1,z:1,l:1}],['Banco del Capodoglio',-16890,2415,{i:1,b:1,z:1,dy:1}]].filter(q=>q[1]>f.o[0]+120&&q[1]<f.o[2]-120&&q[2]>f.o[1]+60&&q[2]<f.o[3]-60);yield*batimetria(f,ce-1300,cn-950,ce+1300,cn+950,12);f.ok=1;f.c=[ce,cn]}

/* ── Colori ── */
const PALG={n:0,tavolo:'#241a13',ven:'#3a2a1d',carta:'#efe3c4',mare:'#2a7ea2',vela:.60,acqua:'#6e6a4e',terra:'#dfc690',ink:'#33271d',iso:'#3f7480',isoL:'#2c5c68',sonda:'#3b3530',tratto:'#5b3d22',tetto:'#b0603f',forte:'#7c4a33',tettoB:'#4a2114',piazza:'#d3c6a4',muro:'#8b8068',rosa:'#8a2f55',rete:'#6b5a3c',nomeM:'#1f5562',nomeT:'#2e2118',luce:'#c2318b',giallo:'#c98a00',rosso:'#c23222',verde:'#187a4c',alone:'rgba(239,227,196,.86)',aloneT:'rgba(226,205,156,.86)',ferro:'#33271d'};
const PALN={n:1,tavolo:'#050302',ven:'#0e0705',carta:'#160a07',mare:'#6e1f12',vela:.5,acqua:'#7a2c1c',terra:'#2c130b',ink:'#e0694a',iso:'#8f3a27',isoL:'#c0553c',sonda:'#dd6f52',tratto:'#7a3322',tetto:'#8a321f',forte:'#b8513a',tettoB:'#e0694a',piazza:'#451c10',muro:'#7a3322',rosa:'#cf5a44',rete:'#a8452f',nomeM:'#f08a6c',nomeT:'#f08a6c',luce:'#ff7a5c',giallo:'#ffb070',rosso:'#ff5a3c',verde:'#f0a080',alone:'rgba(22,10,7,.86)',aloneT:'rgba(44,19,11,.86)',ferro:'#e0694a'};
const FC='"Times New Roman",Times,"Noto Serif",serif',vir=(x,n=1)=>x.toFixed(n).replace('.',','),VENTI=['N','NE','E','SE','S','SO','O','NO'];
const gradi=(m,s,n)=>{m=Math.abs(m);const g=Math.floor(m/60),p=m-g*60;return String(g).padStart(s?2:1,'0')+'°'+vir(p,n).padStart(n+3,'0')+'′'};
/* scritta con l'alone del colore della carta, perche' si legga sopra le linee */
function scr(g,t,x,y,o,pal){g.font=`${o.i?'italic ':''}${o.b?'600 ':''}${o.s||14}px ${FC}`;const sp='letterSpacing'in g;if(sp)g.letterSpacing=(o.l||0)+'px';g.textAlign=o.a||'center';g.textBaseline=o.v||'middle';if(o.r){g.save();g.translate(x,y);g.rotate(o.r);x=y=0}if(o.h!==0){g.strokeStyle=o.h||pal.alone;g.lineWidth=o.w||3.4;g.lineJoin='round';g.strokeText(t,x,y)}g.fillStyle=o.c||pal.ink;g.fillText(t,x,y);if(o.r)g.restore();if(sp)g.letterSpacing='0px'}
/* passo del reticolo in primi, perche' fra due righe ci siano almeno px pixel */
const passoR=(k,mp,px)=>[.02,.05,.1,.2,.5,1,2].find(s=>s*mp*k>=px)||5;
let grana=null;function granaFa(){const T=(n,f)=>{const c=tela(n,n),g=c.getContext('2d'),D=g.createImageData(n,n);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const v=f(x,y,n),o=(y*n+x)*4;D.data[o]=v>0?255:70;D.data[o+1]=v>0?250:48;D.data[o+2]=v>0?235:20;D.data[o+3]=Math.min(255,Math.abs(v)*62)}g.putImageData(D,0,0);return c},t=(x,y,f,n)=>{const w=n/f,i=Math.floor(x/f),j=Math.floor(y/f),u=x/f-i,v=y/f-j,q=(a,b)=>ha((a+w)%w+f*91,(b+w)%w);return lerp(lerp(q(i,j),q(i+1,j),u),lerp(q(i,j+1),q(i+1,j+1),u),v)};
 const c=T(256,(x,y,n)=>(ha(x,y+999)-.5)*.46+(t(x,y,4,n)-.5)*.46+(t(x,y,16,n)-.5)*.34),g=c.getContext('2d'),n=256;for(let i=0;i<90;i++){const x=ha(i,5)*n,y=ha(i,6)*n,a=ha(i,7)*6.28,l=5+ha(i,8)*13;g.strokeStyle=i%3?'rgba(90,62,30,.10)':'rgba(255,250,235,.16)';g.lineWidth=.7;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+Math.cos(a)*l*.5+2,y+Math.sin(a)*l*.5-2,x+Math.cos(a)*l,y+Math.sin(a)*l);g.stroke()}
 return[c,T(128,(x,y,n)=>(t(x,y,8,n)-.5)*.34+(t(x,y,16,n)-.5)*.5+(t(x,y,32,n)-.5)*.62)]}

/* ── Disegno della parte ferma ── tela c di w per h pixel di pagina, densita' r, vista v (centro e,n in metri, k pixel per metro) */
function ferma(c,v,w,h,r,f,pal){const g=c.getContext('2d'),k=v.k,[e0,n0,e1,n1]=f.o,M=f.M,L=f.terra,px=(E,N)=>[(E-v.e)*k+w/2,(v.n-N)*k+h/2],fp=(X,Z)=>px(...EN(X,Z)),base=()=>g.setTransform(r,0,0,r,0,0),et=c.et=[],mondo=()=>g.setTransform(r*M[0]*k,r*M[1]*k,r*M[2]*k,r*M[3]*k,r*(w/2-v.e*k),r*(h/2+v.n*k)),occ=[];
 const lib=(x,y,a,b,m)=>{if(m!==2)for(const q of occ)if(x<q[2]&&a>q[0]&&y<q[3]&&b>q[1])return false;if(m!==0)occ.push([x,y,a,b]);return true};
 const scritta=(t,x,y,o={})=>scr(g,t,x,y,o,pal);
 const largh=(t,s,o={})=>{g.font=`${o.i?'italic ':''}${o.b?'600 ':''}${s}px ${FC}`;return g.measureText(t).width+(o.l||0)*t.length};
 base();g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle=pal.tavolo;g.fillRect(0,0,w,h);
 // il tavolo da carteggio attorno al foglio
 const m=34,[ax,ay]=px(e0-m,n1+m),[bx,by]=px(e1+m,n0-m);if(ax>0||ay>0||bx<w||by<h){g.strokeStyle=pal.ven;const o=v.n*k;for(let y=-((-o%7)+7)%7;y<h;y+=7){const j=Math.round((y-o)/7);g.globalAlpha=.25+.6*ha(j,3);g.lineWidth=.6+1.8*ha(j,4);g.beginPath();g.moveTo(0,y);for(let x=0;x<=w+40;x+=40)g.lineTo(x,y+3*Math.sin((x+v.e*k)*.006+j*.31));g.stroke()}g.globalAlpha=1}
 // foglio, con il bordo un po' consumato
 const F=new Path2D,lato=(x0,y0,x1,y1,s)=>{const n=Math.max(2,Math.hypot(x1-x0,y1-y0)/(16*k)|0),nx=(y1-y0),ny=-(x1-x0),l=Math.hypot(nx,ny);for(let i=0;i<n;i++){const q=(ha(i,s)-.5)*2.4*k+(ha(i>>3,s+9)-.5)*2.2*k,t=i/n;F.lineTo(x0+(x1-x0)*t+nx/l*q,y0+(y1-y0)*t+ny/l*q)}};lato(ax,ay,bx,ay,1);lato(bx,ay,bx,by,2);lato(bx,by,ax,by,3);lato(ax,by,ax,ay,4);F.closePath();
 g.save();if(ax>-30||ay>-30||bx<w+30||by<h+30){g.shadowColor='rgba(0,0,0,.75)';g.shadowBlur=26*r;g.shadowOffsetY=8*r}g.fillStyle=pal.carta;g.fill(F);g.restore();g.save();g.clip(F);
 // riquadro disegnato
 const[qx,qy]=px(e0,n1),[zx,zy]=px(e1,n0);g.save();g.beginPath();g.rect(qx,qy,zx-qx,zy-qy);g.clip();
 if(L){ // onde incise lungo la costa: righe parallele sempre piu' rade
  mondo();g.lineJoin='round';const R=[2.6,5.8,9.8,14.6,20.4,27.4,35.6].map(q=>q*Math.min(1.5,.75+k*.3));for(let i=R.length;i--;){for(const s of[1,0]){g.lineWidth=(2*R[i]+(s?1:-1)*(1.15-.10*i))/k;g.globalAlpha=1;g.strokeStyle=s?pal.acqua:pal.carta;if(s)g.globalAlpha=.78-.1*i;g.stroke(L.Pc);g.stroke(L.Pp)}}g.globalAlpha=1;base()}
 // velo d'acqua, colorato sul momento
 {const c=tela(f.velo.width,f.velo.height),x=c.getContext('2d');x.drawImage(f.velo,0,0);x.globalCompositeOperation='source-in';x.fillStyle=pal.mare;x.fillRect(0,0,c.width,c.height);mondo();g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.globalAlpha=pal.vela;if(!pal.n)g.globalCompositeOperation='multiply';g.drawImage(c,...f.vq);g.globalAlpha=1;g.globalCompositeOperation='source-over'}
 // isobate
 mondo();for(const{l,P}of f.iso){const b=MAG.has(l);if(k<.42&&!b)continue;g.strokeStyle=b?pal.isoL:pal.iso;g.globalAlpha=b?.85:.55;g.lineWidth=(b?1.15:.75)/k;if(l===5)g.setLineDash([2/k,2.5/k]);else if(l===10)g.setLineDash([9/k,3/k,1.5/k,3/k]);g.stroke(P);g.setLineDash([])}g.globalAlpha=1;base();
 // reticolo
 const pr=passoR(k,1852,110),pl=passoR(k,MLON,110);g.strokeStyle=pal.rete;g.lineWidth=.7;g.globalAlpha=.42;g.beginPath();for(let i=Math.ceil((LAT0+n0/1852)/pr-1e-6);i*pr<=LAT0+n1/1852;i++){const y=px(0,(i*pr-LAT0)*1852)[1];g.moveTo(qx,y);g.lineTo(zx,y)}for(let i=Math.ceil((LON0+e0/MLON)/pl-1e-6);i*pl<=LON0+e1/MLON;i++){const x=px((i*pl-LON0)*MLON,0)[0];g.moveTo(x,qy);g.lineTo(x,zy)}g.stroke();g.globalAlpha=1;
 // rosa dei venti
 if(f.rosa){const[x,y]=px(f.rosa[0],f.rosa[1]),R=clamp(f.rosa[2]*k,38,230);if(x>-R*1.4&&x<w+R*1.4&&y>-R*1.4&&y<h+R*1.4)rosa(g,x,y,R,pal,scritta);lib(x-R*1.2,y-R*1.3,x+R*1.2,y+R*1.32,2)}
 if(L)terraDis(g,v,w,h,k,L,pal,{px,fp,base,mondo,lib,scritta,largh,f,et});else altoMare(g,w,h,k,pal,{px,lib,scritta,f});
 for(const q of f.nomi)nome(q);
 function nome([t,E,N,o,min=0,max=99]){if(k<min||k>max)return;if(o.z)o={...o,...(o.z>1?{s:clamp(12+30*k,22,38),l:clamp(18*k,5,15)}:{s:clamp(8+16*k,15,25),l:clamp(7*k-3,0,7)})};const[x,y0]=px(E,N),y=y0+(o.dy?15+17*Math.min(k,1.4):0),s=o.s,W=largh(t,s,o);if(x<-W||x>w+W||y<-40||y>h+40)return;const X=o.a==='left'?x:o.a==='right'?x-W:x-W/2;occ.push([X-4,y-s*.6,X+W+4,y+s*.6]);et.push(occ.at(-1));scritta(t,x,y,{...o,c:o.t?pal.nomeT:pal.nomeM,h:o.t?pal.aloneT:pal.alone})}
 // numeri sulle isobate
 {const V=(X,Z)=>px(...(f===largo?[X,Z]:EN(X,Z)));for(const{l,L:C}of f.iso){if(!MAG.has(l)||l<10&&k<1)continue;for(const q of C){let s=170+90*ha(l,q.length),a=null,n=0;const st=s;s=60;for(let i=1;i<q.length;i++){const p=V(...q[i]);if(a){const d=Math.hypot(p[0]-a[0],p[1]-a[1]);s+=d;if(s>st&&(f===largo||shoreD(...q[i])*k>15)&&p[0]>12&&p[0]<w-12&&p[1]>12&&p[1]<h-12){const b=V(...q[Math.min(q.length-1,i+1)]);let t=Math.atan2(b[1]-a[1],b[0]-a[0]);if(t>Math.PI/2)t-=Math.PI;if(t<-Math.PI/2)t+=Math.PI;const W=l<100?9:13;if(lib(p[0]-W,p[1]-7,p[0]+W,p[1]+7)){scritta(String(l),p[0],p[1],{s:12,i:1,c:pal.isoL,r:t,w:4});s=0;if(++n>5)break}}}a=p}}}}
 // scandagli
 sonde(v,w,h,k,f,px,lib,scritta,pal);
 g.restore();
 // pieghe, macchie e grana della carta
 usura(g,ax,ay,bx,by,k,pal,w,h);
 // cornice
 g.strokeStyle=pal.ink;g.globalAlpha=pal.n?.6:1;g.lineWidth=1.1;g.strokeRect(qx,qy,zx-qx,zy-qy);g.lineWidth=pal.n?1.6:2.4;const u=20*Math.max(.5,Math.min(1,k));g.strokeRect(qx-u,qy-u,zx-qx+2*u,zy-qy+2*u);
 g.restore()}

/* numeri di profondita': chi compare da lontano resta anche da vicino */
function sonde(v,w,h,k,f,px,lib,scritta,pal){const T=[];let s0=232,l=0;while(s0*k>104){s0/=2;l++}const pos=(i,j,l)=>{let s=232/2**l;while(l>0&&!(i&1)&&!(j&1)){i/=2;j/=2;l--;s*=2}return[(i+(ha(i*3+l*977,j)-.5)*.62)*s,(j+(ha(i,j*3+l*577)-.5)*.62)*s]},[e0,n0,e1,n1]=f.o,E0=v.e-w/2/k,N0=v.n-h/2/k,s=232/2**l,oe=f.oe,on=f.on;
 for(let j=Math.floor((N0-on)/s)-1;j<=(N0-on+h/k)/s+1;j++)for(let i=Math.floor((E0-oe)/s)-1;i<=(E0-oe+w/k)/s+1;i++){const p=pos(i,j,l),E=p[0]+oe,N=p[1]+on;if(E<e0+6||E>e1-6||N<n0+6||N>n1-6)continue;const q0=f.ve(E,N),D=f.fondo(...q0);if(D<1||f.terra&&shoreD(...q0)*k<13)continue;const[x,y]=px(E,N);if(x<8||x>w-8||y<8||y>h-8)continue;
  if(D<10){const a=Math.floor(D),b=Math.floor((D-a)*10);if(!lib(x-10,y-9,x+12,y+11))continue;scritta(String(a),x-3.5,y,{s:15,c:pal.sonda,w:2.6});scritta(String(b),x+4.5,y+4,{s:12,c:pal.sonda,w:2.2})}
  else{const t=String(Math.round(D)),W=t.length*3.9;if(!lib(x-W-3,y-9,x+W+3,y+9))continue;scritta(t,x,y,{s:15,c:pal.sonda,w:2.6})}T.push(p);
  // natura del fondo ogni tanto
  const q=ha(i*11+3,j*7+l);if(q<.16){const t=D<16?['r.','S.al.','gh.'][q*18|0]:D<60?['S.','r.co.','S.ch.'][q*18|0]:D<160?['S.f.','f.','S.'][q*18|0]:'f.',X=x+4,Y=y+17;if(lib(X-14,Y-7,X+14,Y+7))scritta(t,X,Y,{s:12.5,i:1,c:pal.sonda,w:2.4})}}}

/* rosa dei venti: anello vero fuori, anello magnetico dentro ruotato della declinazione */
function rosa(g,x,y,R,pal,scritta){g.save();g.translate(x,y);g.strokeStyle=g.fillStyle=pal.rosa;g.globalAlpha=.82;const cer=(q,l)=>{g.lineWidth=l;g.beginPath();g.arc(0,0,q,0,6.2832);g.stroke()},tacche=(q,a,ro,fine)=>{for(const[st,l,sp]of[[fine,.45,.7],[5,.7,.8],[10,1,1.1]]){g.lineWidth=sp;g.beginPath();for(let d=0;d<360;d+=st){const t=(d+ro)*Math.PI/180,s=Math.sin(t),c=-Math.cos(t);g.moveTo(s*q,c*q);g.lineTo(s*(q-a*l),c*(q-a*l))}g.stroke()}};
 cer(R,1.3);cer(R*.915,.7);tacche(R,R*.085,0,R>105?1:R>70?2:5);cer(R*.74,.9);cer(R*.675,.6);tacche(R*.74,R*.065,DECL,R>150?1:R>90?2.5:5);
 // stella a sedici punte, mezza piena e mezza vuota
 for(const[n,of,l,b]of[[8,22.5,.40,.055],[4,45,.52,.085],[4,0,.64,.11]])for(let i=0;i<n;i++){g.save();g.rotate((i*360/n+of)*Math.PI/180);g.lineWidth=.8;for(const s of[-1,1]){g.beginPath();g.moveTo(0,-R*l);g.lineTo(s*R*b,-R*b);g.lineTo(0,0);g.closePath();g.fillStyle=s<0?pal.rosa:pal.carta;g.fill();g.stroke()}g.restore()}
 g.fillStyle=pal.rosa;
 // giglio del nord
 {const s=R*.13;g.save();g.translate(0,-R*1.0);g.beginPath();g.moveTo(0,-s*2.1);g.bezierCurveTo(s*.62,-s*1.3,s*.42,-s*.7,s*.14,-s*.30);g.bezierCurveTo(s*.55,-s*1.05,s*1.35,-s*.95,s*1.05,-s*.18);g.bezierCurveTo(s*.92,-s*.5,s*.6,-s*.42,s*.42,-s*.12);g.lineTo(-s*.42,-s*.12);g.bezierCurveTo(-s*.6,-s*.42,-s*.92,-s*.5,-s*1.05,-s*.18);g.bezierCurveTo(-s*1.35,-s*.95,-s*.55,-s*1.05,-s*.14,-s*.30);g.bezierCurveTo(-s*.42,-s*.7,-s*.62,-s*1.3,0,-s*2.1);g.fill();g.restore()}
 g.restore();g.save();g.globalAlpha=.9;const st=R>165?10:R>74?30:90;for(let d=0;d<360;d+=st){if(!d)continue;const t=d*Math.PI/180;scritta(String(d).padStart(3,'0'),x+Math.sin(t)*(R+13),y-Math.cos(t)*(R+11),{s:12,c:pal.rosa,w:3,r:R>165?t+(d>90&&d<270?Math.PI:0):0})}
 if(R>86)for(const[d,t]of[[90,'E'],[180,'S'],[270,'O']]){const a=(d+DECL)*Math.PI/180;scritta(t,x+Math.sin(a)*R*.59,y-Math.cos(a)*R*.59,{s:clamp(R*.12,12,20),b:1,c:pal.rosa,h:pal.carta})}
 if(R>66)scritta(R>110?'Decl. 3°40′ E 2026, varia di 8′ E l\'anno':'Decl. 3°40′ E',x,y+R+(R>165?31:27),{s:12.5,i:1,c:pal.rosa});g.restore()}

/* simboli: ancoraggio e relitto */
function ancora(g,x,y,s,c){g.save();g.translate(x,y);g.strokeStyle=g.fillStyle=c;g.lineWidth=s*.15;g.lineCap='round';g.beginPath();g.arc(0,-s*.82,s*.17,0,6.3);g.moveTo(0,-s*.64);g.lineTo(0,s*.72);g.moveTo(-s*.40,-s*.36);g.lineTo(s*.40,-s*.36);g.moveTo(-s*.72,s*.16);g.quadraticCurveTo(-s*.5,s*.70,0,s*.74);g.quadraticCurveTo(s*.5,s*.70,s*.72,s*.16);g.stroke();for(const q of[-1,1]){g.beginPath();g.moveTo(q*s*.86,-s*.10);g.lineTo(q*s*.92,s*.36);g.lineTo(q*s*.50,s*.22);g.fill()}g.restore()}
function relitto(g,x,y,s,c,pal){g.save();g.translate(x,y);g.strokeStyle=c;g.lineWidth=1.3;g.setLineDash([1.5,2.6]);g.beginPath();g.ellipse(0,0,s*1.45,s*.95,0,0,6.3);g.fillStyle=pal.n?'rgba(207,90,68,.10)':'rgba(42,126,162,.13)';g.fill();g.stroke();g.setLineDash([]);g.lineWidth=1.5;g.beginPath();g.moveTo(-s,0);g.lineTo(s,0);for(const[q,l]of[[-.5,.34],[0,.56],[.5,.34]]){g.moveTo(q*s,-l*s);g.lineTo(q*s,l*s)}g.stroke();g.restore()}
/* largo: rotta dei traghetti, cavo, relitti e santuario, sempre negli stessi punti del mare */
function altoMare(g,w,h,k,pal,{px,lib,scritta,f}){const retta=(a,b,c,d,t,col,onde)=>{const[x,y]=px(a,b),[X,Y]=px(c,d),l=Math.hypot(X-x,Y-y),z=Math.atan2(Y-y,X-x);g.strokeStyle=col;g.lineWidth=1.4;g.globalAlpha=.8;g.beginPath();if(onde){const p=11,n=l/p|0;g.moveTo(x,y);for(let i=0;i<n;i++){const u=(i+.5)*p/l,v=(i+1)*p/l,s=i&1?3.2:-3.2;g.quadraticCurveTo(x+(X-x)*u-Math.sin(z)*s,y+(Y-y)*u+Math.cos(z)*s,x+(X-x)*v,y+(Y-y)*v)}}else{g.setLineDash([13,6]);g.moveTo(x,y);g.lineTo(X,Y)}g.stroke();g.setLineDash([]);g.globalAlpha=1;let r=z;if(Math.abs(r)>Math.PI/2)r-=Math.PI*Math.sign(r);for(let s=l*.5%430;s<l;s+=430){const q=x+(X-x)*s/l,e=y+(Y-y)*s/l;if(q>50&&q<w-50&&e>20&&e<h-20&&lib(q-60,e-14,q+60,e+14)){scritta(t,q+Math.sin(r)*11,e-Math.cos(r)*11,{s:13,i:1,c:col,r})}}};
 retta(-20000,5150,-12000,-1250,['Traghetti Genova-Bastia','Traghetto Bodø-Moskenes','Traghetto delle isole'][MO],pal.rosa);retta(-20000,600,-12000,3500,'Cavo',pal.luce,1);
 const[e0,n0,e1,n1]=f.o,q=700;for(let j=Math.floor(n0/q);j<=n1/q;j++)for(let i=Math.floor(e0/q);i<=e1/q;i++){if(ha(i*5,j*3)>.30)continue;const E=(i+.2+.6*ha(i,j+50))*q,N=(j+.2+.6*ha(i+50,j))*q,[x,y]=px(E,N);if(E<e0+50||E>e1-50||N<n0+50||N>n1-50||!lib(x-22,y-14,x+22,y+30))continue;relitto(g,x,y,11,pal.isoL,pal);scritta('Relitto',x,y+20,{s:12.5,i:1,c:pal.sonda,w:2.6})}}

/* ── Terra, porto, fari ── */
function terraDis(g,v,w,h,k,L,pal,u){const{fp,base,mondo,lib,scritta,largh,et}=u,pen=(p,c,l,a=1)=>{g.strokeStyle=c;g.lineWidth=l/k;g.globalAlpha=a;g.stroke(p);g.globalAlpha=1};mondo();g.lineJoin='round';g.lineCap='round';
 g.fillStyle=pal.terra;g.fill(L.Pt);g.save();g.clip(L.Pt);
 // tratteggio, piu' scuro sui versanti in ombra
 const z=k<.55?4:k<1.05?3:k<1.9?2:1,B=[new Path2D,new Path2D,new Path2D,new Path2D],X0=v.e-w/2/k-20,X1=v.e+w/2/k+20,Y0=v.n-h/2/k-20,Y1=v.n+h/2/k+20;for(const q of L.tratti){if(q.k%z||k<.9&&q.m<.15)continue;const o=q.o,[E,N]=EN(o[0],o[1]);if(E<X0||E>X1||N<Y0||N>Y1)continue;const p=B[clamp(q.m*1.9+q.l*1.7,0,3.99)|0];p.moveTo(o[0],o[1]);if(o.length>6)p.bezierCurveTo(o[2],o[3],o[4],o[5],o[6],o[7]);else for(let i=2;i<o.length;i+=2)p.lineTo(o[i],o[i+1])}
 B.forEach((p,i)=>pen(p,pal.tratto,[.45,.7,1,1.4][i]*clamp(.6+k*.28,.7,1.5),[.42,.55,.66,.78][i]));if(k>1.6)pen(L.Pl,pal.tratto,.6,.25);g.restore();
 // scogli
 for(const i of k>.9?[1,0]:[0]){g.fillStyle=pal.terra;g.fill(L.Ps[i]);pen(L.Ps[i],pal.ink,i?.5:.8,i?.7:.85)}
 // ferrovia: binario con traversine, in galleria ai due lati
 const T=PORT.treno;if(T){const[a,,b,c,d]=T,l=Math.hypot(c-a,d-b),dx=(c-a)/l,dz=(d-b)/l,p=new Path2D,q=new Path2D,t=new Path2D;p.moveTo(a,b);p.lineTo(c,d);for(let s=0;s<=l;s+=Math.max(4,7/k)){t.moveTo(a+dx*s-dz*3,b+dz*s+dx*3);t.lineTo(a+dx*s+dz*3,b+dz*s-dx*3)}q.moveTo(a,b);q.quadraticCurveTo(a-70*dx,b-70*dz,a-150,b-46);q.quadraticCurveTo(-120,-262,-330,-236);q.quadraticCurveTo(-560,-205,-900,-250);q.moveTo(c,d);q.quadraticCurveTo(c+80*dx,d+80*dz,c+170,d-66);q.quadraticCurveTo(520,-230,900,-300);g.setLineDash([6/k,6/k]);pen(q,pal.ferro,1.3,.65);g.setLineDash([]);L.via={p,t}}
 // piazzali, strade e moli
 g.fillStyle=pal.piazza;pen(L.Pp,pal.ink,1.5,.8);g.fill(L.Pp);if(L.via){pen(L.via.p,pal.ferro,2);pen(L.via.t,pal.ferro,.9)}
 pen(L.Pc,pal.ink,k<.7?1.3:1.9);g.fillStyle=pal.muro;g.fill(L.Pm);pen(L.Pm,pal.ink,.8);
 g.fillStyle=pal.tetto;pen(L.Pk,pal.tettoB,k<.8?1:1.7);g.fill(L.Pk);g.fillStyle=pal.forte;pen(L.Pf,pal.ink,k<.8?1.6:2.6);g.fill(L.Pf);base();
 // faro, fanali dei moli, chiesa, castelli
 const luce=(X,Z,o)=>{const[x,y]=fp(X,Z);g.save();g.translate(x,y);if(o.set){const[a,b]=o.set,R=o.R;g.lineWidth=1;g.strokeStyle=pal.ink;g.globalAlpha=.55;g.setLineDash([2,4]);g.beginPath();for(const t of[a,b]){g.moveTo(0,0);g.lineTo(Math.sin(t)*(R+16),-Math.cos(t)*(R+16))}g.stroke();g.setLineDash([]);g.globalAlpha=.85;g.strokeStyle=pal.giallo;g.lineWidth=4;g.beginPath();g.arc(0,0,R,a-Math.PI/2,b-Math.PI/2);g.stroke();g.strokeStyle=pal.ink;g.lineWidth=.8;g.globalAlpha=.7;for(const q of[-2.4,2.4]){g.beginPath();g.arc(0,0,R+q,a-Math.PI/2,b-Math.PI/2);g.stroke()}g.globalAlpha=1}
   g.rotate(o.a);const s=o.s;g.fillStyle=o.c;g.globalAlpha=.8;g.beginPath();g.moveTo(0,-s*.45);g.bezierCurveTo(s*.62,-s*1.5,s*.42,-s*2.5,0,-s*2.6);g.bezierCurveTo(-s*.42,-s*2.5,-s*.62,-s*1.5,0,-s*.45);g.fill();g.globalAlpha=1;g.rotate(-o.a);g.fillStyle=pal.ink;g.beginPath();for(let i=0;i<10;i++){const a=i*Math.PI/5,q=i%2?s*.2:s*.52;g.lineTo(Math.sin(a)*q,-Math.cos(a)*q)}g.fill();g.fillStyle=pal.carta;g.beginPath();g.arc(0,0,s*.12,0,7);g.fill();g.restore();lib(x-s*.7,y-s*.7,x+s*.7,y+s*.7,2)};
 const testo=(X,Z,dx,dy,t,o)=>{const[x,y]=fp(X,Z),W=largh(t,o.s,o),a=x+dx-(o.a==='right'?W:o.a==='center'?W/2:0);if(a<-W||a>w+W||y+dy<-20||y+dy>h+20)return;lib(a-3,y+dy-o.s*.6,a+W+3,y+dy+o.s*.6,2);et.push([a,y+dy-o.s*.5,a+W,y+dy+o.s*.5]);scritta(t,x+dx,y+dy,o)};
 const lh=PORT.lh;for(const[i,m]of(PORT.mole||[]).entries()){const e=m[4];luce(e[0],e[1],{a:-1.42,s:10,c:i?pal.verde:pal.rosso});if(k>.95)testo(e[0],e[1],-18,i?15:-15,`Lam.${i?'v':'r'}. 2,4s 8m`,{s:12.5,i:1,a:'right',c:pal.ink})}
 if(lh){const q=EN(0,1),c=Math.atan2(q[0],q[1]),R=clamp(64*k,40,120);luce(lh[0],lh[2],{a:.9,s:16,c:pal.luce,set:[c-1.63,c+1.63],R});testo(lh[0],lh[2],-R-11,-9,['Punta del Faro','Skarvøy fyr','Faro della Baia'][MO],{s:k<.55?14:17,a:'right',c:pal.nomeT});testo(lh[0],lh[2],-R-11,k<.55?6:9,'Lam. 3s 42m 12M',{s:12.5,i:1,a:'right',c:pal.ink})}
 // rada e relitto davanti al porto
 {const a=fp(94,104),b=fp(262,214);if(k>.45){ancora(g,...a,k<1?9:12,pal.rosa);lib(a[0]-13,a[1]-13,a[0]+13,a[1]+13,2);relitto(g,...b,k<1?9:12,pal.isoL,pal);lib(b[0]-18,b[1]-13,b[0]+18,b[1]+13,2);if(k>.9)scritta('Relitto',b[0],b[1]+22,{s:12.5,i:1,c:pal.sonda,w:2.6})}}
 // nomi e simboli a terra
 const cas=L.occ(-55,-170,26)>.4,ro=ROC,cr=(X,Z)=>{const[x,y]=fp(X,Z),s=k<1.1?5:7;g.strokeStyle=pal.n?pal.tettoB:'#fff3d6';g.lineWidth=k<1.1?1.6:2.2;g.beginPath();g.moveTo(x,y-s);g.lineTo(x,y+s);g.moveTo(x-s*.7,y-s*.3);g.lineTo(x+s*.7,y-s*.3);g.stroke()};if(!MO){if(k>.6)cr(31.4,-94);
 testo(...ro,-17-9*k,0,cas?'Rocca':'Castello',{s:k<.55?14:17,a:'right',c:pal.nomeT});if(cas)testo(-55,-170,12+30*k,0,'Castello',{s:k<.55?14:17,a:'left',c:pal.nomeT,h:pal.aloneT})}else for(const[t,X,Z,a]of MND.lab||[])testo(X,Z,a==='right'?-12:a?12:0,0,t,{s:k<.55?14:17,a:a||'center',c:pal.nomeT,h:pal.aloneT});
 testo(-34,2,0,0,'Porto',{s:clamp(9+12*k,14,30),b:1,a:'center',c:pal.nomeT,l:k>1?2:0});
 if(!MO&&k>1.5){testo(31.4,-94,0,-16-2*k,'Chiesa',{s:14,i:1,b:1,a:'center',c:pal.nomeT,h:pal.aloneT,w:5});testo(150,-116,14,0,'Viadotto',{s:13,i:1,a:'left',c:pal.nomeT,h:pal.aloneT});{const q=EN(61,99),[x,y]=fp(...q);if(x>0&&x<w)scritta('Strada del faro',x,y,{s:13,i:1,r:.93,c:pal.nomeT,h:pal.aloneT})}}
 for(const[X,Z,q]of L.cime){const[x,y]=fp(X,Z);if(x<20||x>w-20||y<10||y>h-10)continue;const s=String(q);if(!lib(x-5,y-8,x+10+s.length*7,y+8))continue;g.fillStyle=pal.tratto;g.beginPath();g.moveTo(x,y-5);g.lineTo(x+4.6,y+3.4);g.lineTo(x-4.6,y+3.4);g.fill();scritta(s,x+8,y,{s:13,a:'left',c:pal.tratto,h:pal.aloneT})}
 cartiglio(g,w,h,k,u,pal)}
/* titolo, sul monte dove non copre niente */
function cartiglio(g,w,h,k,{px,scritta,lib},pal){const[x,y]=px(322,-490),W=222*k,H=236*k;if(k<.4||x+W/2<0||x-W/2>w||y+H/2<0||y-H/2>h)return;const X=x-W/2,Y=y-H/2;lib(X,Y,X+W,Y+H,2);g.fillStyle=pal.carta;g.strokeStyle=pal.ink;const c=11*k,q=o=>{const X0=X+o,Y0=Y+o,X1=X+W-o,Y1=Y+H-o;g.beginPath();g.arc(X0,Y0,c,Math.PI/2,0,true);g.arc(X1,Y0,c,Math.PI,Math.PI/2,true);g.arc(X1,Y1,c,-Math.PI/2,Math.PI,true);g.arc(X0,Y1,c,0,-Math.PI/2,true);g.closePath()};q(0);g.fill();g.lineWidth=2.2;g.stroke();q(5*k);g.lineWidth=.8;g.stroke();
 const r=(t,d,z,o={})=>{const m=z*k;if(m>=8.8)scritta(t,x,y+d*k,{s:Math.max(12,m),h:0,c:pal.nomeT,...o})};r('Carta nautica',-90,17,{i:1});{const n=['COSTA','ISOLA DI','BAIA'],q=['DEL CORVO','SKARVØY','CORALINA'];r(n[MO],-60,29,{b:1,l:1.5*k});r(q[MO],-28,29,{b:1,l:1.5*k})}g.lineWidth=1;g.beginPath();for(const s of[-1,1]){g.moveTo(x+s*4*k,y-6*k);g.quadraticCurveTo(x+s*28*k,y-11*k,x+s*58*k,y-6*k)}g.stroke();r(['dal porto alla Fossa','dal porto ai Ghiacci','dal porto alla Fossa Blu'][MO],13,17,{i:1});r('Profondità e altezze in metri',37,13.5);r('Scandagli del 2026',54,13.5);r('S. sabbia   f. fango   r. roccia   gh. ghiaia',73,10.6,{i:1});r('al. alghe   co. coralli   ch. conchiglie',87,10.6,{i:1});r('Non usare per la navigazione vera',104,11.5)}
/* pieghe a fisarmonica, aloni e grana */
function usura(g,ax,ay,bx,by,k,pal,w,h){const W=bx-ax,H=by-ay,n=pal.n;g.save();if(!n)g.globalCompositeOperation='multiply';
 for(let i=1;i<4;i++){const x=ax+W*i/4;if(x<-60||x>w+60)continue;const s=11*Math.max(.8,k),q=g.createLinearGradient(x-s,0,x+s,0),c=n?'0,0,0':'96,66,30';q.addColorStop(0,`rgba(${c},0)`);q.addColorStop(.48,`rgba(${c},${i%2?.20:.10})`);q.addColorStop(.5,`rgba(${c},.34)`);q.addColorStop(.52,`rgba(${c},${i%2?.08:.17})`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.fillRect(x-s,ay,2*s,H)}
 {const y=ay+H/2,s=10*Math.max(.8,k),q=g.createLinearGradient(0,y-s,0,y+s),c=n?'0,0,0':'96,66,30';q.addColorStop(0,`rgba(${c},0)`);q.addColorStop(.49,`rgba(${c},.12)`);q.addColorStop(.5,`rgba(${c},.30)`);q.addColorStop(.54,`rgba(${c},.12)`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.fillRect(ax,y-s,W,2*s)}
 if(!n){for(let i=0;i<4;i++){const q=g.createLinearGradient(ax+W*i/4,0,ax+W*(i+1)/4,0);q.addColorStop(0,`rgba(120,86,40,${i%2?.02:.10})`);q.addColorStop(1,`rgba(120,86,40,${i%2?.10:.02})`);g.fillStyle=q;g.fillRect(ax+W*i/4,ay,W/4+.5,H)}
  for(const[u,v,s,a]of[[.05,.08,.24,.22],[.97,.95,.30,.26],[.02,.97,.20,.20],[.46,.98,.16,.12],[.99,.04,.16,.16],[.30,.03,.12,.10],[.72,.62,.07,.07]]){const x=ax+W*u,y=ay+H*v,R=W*s,q=g.createRadialGradient(x,y,0,x,y,R);q.addColorStop(0,`rgba(140,92,36,${a})`);q.addColorStop(.7,`rgba(140,92,36,${a*.45})`);q.addColorStop(1,'rgba(140,92,36,0)');g.fillStyle=q;g.fillRect(x-R,y-R,2*R,2*R)}
  // il segno del bicchiere
  {const x=ax+W*.115,y=ay+H*.80,R=44*k;if(x>-R*2&&x<w+R*2&&y>-R*2&&y<h+R*2)for(let i=0;i<40;i++){const a=i*.157;g.strokeStyle=`rgba(116,70,24,${.10+.20*ha(i,77)*(i>26&&i<34?.2:1)})`;g.lineWidth=(1.4+2.6*ha(i,78))*k;g.beginPath();g.arc(x,y,R*(1+.006*Math.sin(i)),a,a+.165);g.stroke()}}}
 g.globalCompositeOperation='source-over';grana??=granaFa();g.translate(ax,ay);g.imageSmoothingEnabled=true;grana.forEach((c,i)=>{const q=i?7.3*clamp(k,.6,1.6):1;g.globalAlpha=n?.35:1;g.save();g.scale(q,q);g.fillStyle=g.createPattern(c,'repeat');g.fillRect(-ax/q,-ay/q,w/q,h/q);g.restore()});g.restore()}
/* ══ La carta a schermo ══ due tele: sotto la parte ferma (si ricompone solo quando la carta si muove), sopra quello che vive (al massimo dieci volte al secondo) */
const Ca={on:0,not:null,w:0,h:0,r:1,b:null,z:null,vx:0,vy:0,zt:0,sg:null,msg:0,rows:[],lab:[]},V={e:0,n:0,k:1},el={};let F=costiero;
const larg=(t,s,o={})=>{const g=misG;g.font=`${o.i?'italic ':''}${o.b?'600 ':''}${s}px ${FC}`;return g.measureText(t).width+(o.l||0)*t.length},misG=tela(4,4).getContext('2d');
const notte=()=>Ca.not??(S.tod==='night'?1:0),pal_=()=>notte()?PALN:PALG,px_=(E,N)=>[(E-V.e)*V.k+Ca.w/2,(V.n-N)*V.k+Ca.h/2],wEN=(x,z)=>[-x+F.oe,z+F.on],pW=(x,z)=>px_(...wEN(x,z)),sEN=(x,y)=>[(x-Ca.w/2)/V.k+V.e,V.n-(y-Ca.h/2)/V.k];
const ril=(dx,dz)=>(Math.atan2(-dx,dz)*180/Math.PI+360)%360,g3=a=>String(Math.round(a)%360).padStart(3,'0')+'°',dista=d=>d<950?Math.round(d/(d<100?1:10))*(d<100?1:10)+' m':vir(d/1852,d<9260?2:1)+' miglia',versoT=(x,z)=>{const dx=x-B.p.x,dz=z-B.p.z;return[Math.hypot(dx,dz),ril(dx,dz)]},maiu=t=>t[0].toUpperCase()+t.slice(1),INGR=()=>toW(0,57);
const kMin=()=>clamp(Math.min((Ca.w-30)/(F.o[2]-F.o[0]+80),(Ca.h-30)/(F.o[3]-F.o[1]+80)),.3,.62),kMax=6,dentro=()=>{V.k=clamp(V.k,kMin(),kMax);V.e=clamp(V.e,F.o[0],F.o[2]);V.n=clamp(V.n,F.o[1],F.o[3])};

/* ── Memoria: scia dell'uscita, banchi visti, posti buoni, segnaposto ── */
let scia=[],sciaP=7,lT=0,preP=0,tiro=null;
const nuovaScia=()=>{scia=[];sciaP=7;preP=0;tiro=null};
G.su('salpa',()=>{nuovaScia();Ca.not=null;if(Ca.on)chiudi(1)});G.su('porto',()=>{if(Ca.on)chiudi(1);G.segno=PG.segno||null;prepara()});G.su('libero',()=>{nuovaScia();if(Ca.on)chiudi(1);G.segno=null;largo.ok=0});
G.ogni.push(dt=>{const u=modo==='uscita'&&U;if(G.coperto)gHold=30;if(!u&&(!started||G.on)){if(!el.mkM.hidden)el.mkM.hidden=true;return}
 {const l=scia.at(-1);if(!l||Math.hypot(B.p.x-l[0],B.p.z-l[1])>sciaP){scia.push([B.p.x,B.p.z]);if(scia.length>900){scia=scia.filter((_,i)=>i%2===0);sciaP*=1.6}}}
 // il segnaposto resta anche sul mare finche' non ci arrivi
 {const s=G.segno;if(s&&!(u&&u.fine>1)){const d=Math.hypot(s.x-B.p.x,s.z-B.p.z);if(d<20&&!Ca.on){metteSegno(null);if(u)say('Segnaposto raggiunto','bene',2.2)}else{segna(el.mkM,s.x,7,s.z,'Segnaposto '+met(d));if(u)scosta()}}else if(!el.mkM.hidden)el.mkM.hidden=true}
 if(!u||(lT-=dt)>0)return;lT=.25;const n=u.net,pr=PORTATA[liv('rad')];
 // conosciuti: quelli entro la portata del radar, il piu' vicino indicato a schermo, e quello che l'ecoscandaglio ha sotto la chiglia
 {let b=null,m=210;for(const q of u.banchi){const d=Math.hypot(q.x-B.p.x,q.z-B.p.z);if(q.kg>25&&(d<pr||d<q.r))q.vi=1;if(q.kg>60&&d<m){m=d;b=q}}if(b)b.vi=1}
 // l'ecoscandaglio dice il fondo che la carta segna in quel punto
 if(!u.fine||u.dP>60)tx('ecoD',Math.max(2,Math.round(fondo(u.X,u.Z)))+' m');
 if(!PG.car&&!Ca.sug&&u.t>16&&!n.s&&!u.fine&&!G.att){Ca.sug=1;say(mobile?'Tocca il radar per aprire la carta nautica':'M apre la carta nautica','',4.5)}
 if(n.s===2)tiro=[rtN.on?rtN.x:B.p.x,rtN.on?rtN.z:B.p.z];const k=u.preso-preP;if(k>=1){preP=u.preso;if(k>=110&&tiro)ricorda(tiro,k,u)}});
/* se cade addosso a un altro indicatore, il segnaposto sale di una riga */
const dove=e=>/\((-?[\d.]+)px, ?(-?[\d.]+)px/.exec(e.style.transform);
function scosta(){const a=dove(el.mkM);if(!a)return;const x=+a[1];let y=+a[2],m=0;for(const e of[el.mkA,el.mkP,el.mkS]){const b=!e.hidden&&dove(e);if(b&&Math.abs(b[1]-x)<(e.textContent.length+el.mkM.textContent.length)*3.9&&Math.abs(b[2]-y)<25){y=b[2]-27;m=1}}if(m)el.mkM.style.transform=`translate(${x}px,${y}px)`}
function ricorda([x,z],kg,u){const sp=+Object.entries(u.net.pe).sort((a,b)=>b[1]-a[1])[0]?.[0]||0,P=PG.posti=Array.isArray(PG.posti)?PG.posti:[],v=P.find(q=>Math.hypot(q[0]-x,q[1]-z)<34),d=oggi().slice(5);if(v){if(kg>v[2]){v[2]=Math.round(kg);v[3]=sp}v[4]=d;v[5]=(v[5]||1)+1}else P.push([Math.round(x),Math.round(z),Math.round(kg),sp,d,1]);if(P.length>24)P.splice(P.reduce((a,q,i)=>q[2]<P[a][2]?i:a,0),1);salva()}
function metteSegno(s){G.segno=s;if(F===costiero||G.on){PG.segno=s;salva()}el.maSeg.hidden=!s;Ca.sig='';if(Ca.on)ingombri()}

/* ── Preparazione a passi, mentre il gioco gira: la prima apertura trova quasi tutto pronto ── */
let lavoro=null;const passi=ms=>{const t=performance.now();while(lavoro&&performance.now()-t<ms)if(lavoro.next().done)lavoro=null};
function prepara(){if(costiero.ok||lavoro||!PORT?.ready)return;lavoro=foglioCosta();const f=()=>{if(!lavoro)return;passi(mobile?modo==='porto'?6:3:4);setTimeout(f,mobile&&modo!=='porto'?80:40)};setTimeout(f,1200)}
function foglio(){if(G.on){F=costiero;if(!F.ok){lavoro??=foglioCosta();passi(1e9)}}else{F=largo;const[E,N]=[-B.p.x+F.oe,B.p.z+F.on];if(!F.ok||Math.abs(E-F.c[0])>1000||Math.abs(N-F.c[1])>700){for(const _ of foglioLargo(E,N));Ca.b=Ca.z=null}}}

/* ── Parte ferma ── */
const chiave=()=>F.id+(F.c||'')+notte();
function fondi(){const W=Ca.w,H=Ca.h,r=Ca.r;let q=1.44;q=clamp(Math.sqrt(4.8e6/(W*H*r*r)),1.1,q);const w=Math.ceil(W*q),h=Math.ceil(H*q),b=Ca.b??={c:tela(1,1)},cw=w*r|0,ch=h*r|0;if(b.c.width!==cw||b.c.height!==ch){b.c.width=cw;b.c.height=ch}b.v={...V};b.w=w;b.h=h;b.s=chiave();const t=performance.now();ferma(b.c,b.v,w,h,r,F,pal_());Ca.mf=performance.now()-t}
/* il foglio intero in piccolo: riempie i bordi mentre si trascina o si allarga, finche' non arriva il disegno fine */
function piccolo(){const o=F.o,m=90,k=mobile?.42:.6,z=Ca.z??={c:tela(1,1)};z.w=(o[2]-o[0]+2*m)*k;z.h=(o[3]-o[1]+2*m)*k;z.c.width=z.w;z.c.height=z.h;z.v={e:(o[0]+o[2])/2,n:(o[1]+o[3])/2,k};z.s=chiave();ferma(z.c,z.v,z.w,z.h,1,F,pal_())}
function componi(){const g=el.gF,r=Ca.r,W=Ca.w,H=Ca.h;g.setTransform(r,0,0,r,0,0);const d=b=>{const q=V.k/b.v.k,x=(b.v.e-V.e)*V.k+W/2-b.w/2*q,y=(V.n-b.v.n)*V.k+H/2-b.h/2*q;return[x,y,b.w*q,b.h*q]},c=d(Ca.b);if(c[0]>.5||c[1]>.5||c[0]+c[2]<W-.5||c[1]+c[3]<H-.5){g.fillStyle=pal_().tavolo;g.fillRect(0,0,W,H);if(Ca.z?.s===chiave())g.drawImage(Ca.z.c,...d(Ca.z))}if(Ca.b.s===chiave())g.drawImage(Ca.b.c,...c)}

/* ── Cornice graduata: segue il margine del foglio e, da vicino, resta al bordo dello schermo ── */
function cornice(g,pal){const W=Ca.w,H=Ca.h,k=V.k,o=F.o,b=20,[t,r_,bo,l]=Ca.sa,[x0,y0]=px_(o[0],o[3]),[x1,y1]=px_(o[2],o[1]),X0=Math.max(l+b,Math.min(x0,W)),Y0=Math.max(t+b,Math.min(y0,H)),X1=Math.min(W-r_-b,Math.max(x1,0)),Y1=Math.min(H-bo-b,Math.max(y1,0));Ca.cor=[X0,Y0,X1,Y1];if(X1-X0<60||Y1-Y0<60)return;
 g.save();g.beginPath();g.rect(0,0,W,H);g.rect(X0,Y0,X1-X0,Y1-Y0);const p=new Path2D;p.rect(X0-b,Y0-b,X1-X0+2*b,Y1-Y0+2*b);p.rect(X0,Y0,X1-X0,Y1-Y0);g.fillStyle=pal.carta;g.globalAlpha=.95;g.fill(p,'evenodd');g.globalAlpha=1;g.strokeStyle=pal.ink;g.lineWidth=1;g.strokeRect(X0,Y0,X1-X0,Y1-Y0);g.strokeRect(X0-4,Y0-4,X1-X0+8,Y1-Y0+8);g.lineWidth=1.8;g.strokeRect(X0-b+1,Y0-b+1,X1-X0+2*b-2,Y1-Y0+2*b-2);
 g.fillStyle=pal.ink;const lato=(P0,m0,px,A,B,oriz)=>{const s=passoR(k,px,oriz?116:96),f=s/5,n=s<.1?2:1;for(let i=Math.ceil((oriz?m0+(A-P0)/(px*k):m0-(B-P0)/(px*k))/f)-1;;i++){const q=v=>oriz?P0+(v*f-m0)*px*k:P0-(v*f-m0)*px*k,a=clamp(q(i),A,B),c=clamp(q(i+1),A,B);if(oriz?a>=B:a<=A)break;
   if(i&1){if(oriz){g.fillRect(a,Y0-4,c-a,4);g.fillRect(a,Y1,c-a,4)}else{g.fillRect(X0-4,c,4,a-c);g.fillRect(X1,c,4,a-c)}}
   if(i%5===0){const z=q(i),t=gradi(i*f,oriz?0:0,n);if(z>A+36&&z<B-36)for(const y of oriz?[Y0-b+9,Y1+b-8]:[X0-b+9,X1+b-9])oriz?scr(g,t,z,y,{s:12,h:0},pal):scr(g,t,y,z,{s:12,h:0,r:y<W/2?-Math.PI/2:Math.PI/2},pal)}
   if(i-m0/f>1e5)break}};
 lato(px_(0,0)[0],LON0,MLON,X0,X1,1);lato(px_(0,0)[1],LAT0,1852,Y0,Y1,0);g.restore()}
/* scala in metri e in miglia: tante tacche quante ne stanno nello spazio libero */
function scala(g,pal){const k=V.k,[X0,,,Y1]=Ca.cor,D=Ca.pan[0],C=Ca.pan[1],y=Math.min(Ca.sc?.[1]??1e9,Y1-8)-50,sx_=Ca.sc?.[0]??(D&&D[3]>y-2&&D[2]>X0+10?D[2]+6:X0+10),disp=Math.min(330,(!Ca.sc&&C&&C[3]>y?C[0]-6:Ca.w-34)-sx_),tacche=(U,f,N,m)=>{for(let n=N;n;n--){const u=U.find(q=>q*f*k>=46&&q*f*k*n+m<=disp);if(u)return[u,n]}return[U.find(q=>q*f*k>=38)||U.at(-1),1]},[s,n]=tacche([5,10,20,50,100,200,500,1000],1,3,44),[mi,l]=tacche([.005,.01,.02,.05,.1,.2,.5,1],1852,2,66),w=Math.max(s*k*n+44,mi*1852*k*l+66);Ca.rsc=[sx_,y,sx_+w,y+50];
 g.save();g.fillStyle=pal.carta;g.globalAlpha=.86;g.beginPath();g.roundRect?g.roundRect(sx_,y,w,50,4):g.rect(sx_,y,w,50);g.fill();g.globalAlpha=1;g.strokeStyle=g.fillStyle=pal.ink;g.lineWidth=1;const x=sx_+12,riga=(Y,u,n,f,su)=>{for(let i=0;i<n;i++){g.strokeRect(x+i*u,Y,u,4);if(i%2===0)g.fillRect(x+i*u,Y,u,4)}for(let i=0;i<=n;i++)scr(g,f(i),x+i*u+(i===n?(su?8:18):0),su?Y-8:Y+13,{s:12,h:0,a:i===0?'left':'center'},pal)},num=q=>String(+q.toFixed(3)).replace('.',',');
 riga(y+17,s*k,n,i=>i<n?String(i*s):i*s+' m',1);riga(y+27,mi*1852*k,l,i=>num(i*mi)+(i<l?'':' miglia'),0);g.restore()}

/* ── Quello che vive ── */
const FERMO='#1b5fa8';
function viva(){const g=el.gV,r=Ca.r,W=Ca.w,H=Ca.h,k=V.k,pal=pal_(),N_=pal.n,u=G.on&&U&&modo==='uscita'?U:null,C=F===costiero,occ=[...Ca.pan],LB=[],t0=performance.now();g.setTransform(r,0,0,r,0,0);g.clearRect(0,0,W,H);g.lineJoin='round';g.lineCap='round';
 const ink=(c,l,a=1,d)=>{g.strokeStyle=c;g.lineWidth=l;g.globalAlpha=a;g.setLineDash(d||[])},linea=(P,c,l,a,d)=>{ink(c,l,a,d);g.beginPath();P.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.stroke();g.setLineDash([]);g.globalAlpha=1},cer=(x,y,R)=>{g.beginPath();g.arc(x,y,R,0,6.2832)},sim=(x,y,R,p)=>occ.push([x-R,y-R,x+R,y+R,p]),et=(t,x,y,d,o)=>LB.push([t,x,y,d,o]),vis=(x,y,m=0)=>x>-m&&x<W+m&&y>-m&&y<H+m;
 const bp=pW(B.p.x,B.p.z),fuori=[];
 cornice(g,pal);const[X0,Y0,X1,Y1]=Ca.cor,dv=(x,y)=>x>X0&&x<X1&&y>Y0&&y<Y1;g.save();g.beginPath();g.rect(X0,Y0,X1-X0,Y1-Y0);g.clip();
 if(C){
  // limite di pericolo: da qui in fuori onde sopra i 3 metri, e onde anomale quando la tempesta le fa nascere
  const L=Ca.lim=u&&!u.fine?limite():null;if(L){const P=L.P.map(p=>px_(...EN(...p))),Q=L.P.map(p=>{const l=Math.hypot(...p);return px_(...EN(p[0]/l*2600,p[1]/l*2600))});P.unshift(Q[0]);P.push(Q.at(-1));g.save();mondoC(g);g.clip(terra.Pmare,'evenodd');g.setTransform(r,0,0,r,0,0);g.beginPath();for(const p of P)g.lineTo(...p);for(const p of Q.reverse())g.lineTo(...p);g.closePath();g.fillStyle=pal.rosso;g.globalAlpha=N_?.13:.10;g.fill();g.globalAlpha=1;linea(P,pal.rosso,2.2,.95,[11,6]);
   ink(pal.rosso,1.4,.8);g.beginPath();let s=0;for(let i=1;i<P.length;i++){const[a,b]=P[i-1],[c,d]=P[i],l=Math.hypot(c-a,d-b);for(s+=l;s>24;s-=24){const nx=(d-b)/l,ny=-(c-a)/l,[ox,oy]=pW(...toW(0,0)),q=(c-ox)*nx+(d-oy)*ny>0?1:-1;g.moveTo(c,d);g.lineTo(c+nx*q*8,d+ny*q*8)}}g.stroke();g.globalAlpha=1;g.restore();
   const z=[.5,.34,.66,.42,.58,.26,.74].map(q=>P[Math.round(P.length*q)]).filter(p=>vis(...p,-70)&&!Ca.pan.some(r=>p[0]>r[0]-40&&p[0]<r[2]+40&&p[1]>r[1]-20&&p[1]<r[3]+20)).sort((a,b)=>Math.hypot(b[0]-bp[0],b[1]-bp[1])-Math.hypot(a[0]-bp[0],a[1]-bp[1]))[0];if(z)et('Limite di pericolo',z[0],z[1],14,{s:14,i:1,b:1,c:pal.rosso})}
  // zone di pesca
  ZONE.forEach((z,i)=>{const[E,N]=EN(...zXZ(z)),[x,y]=px_(E,N),R=150*k,ok=PG.tot>=z.need,qui=u?u.k===i:PG.zona===i;if(!vis(x,y,R))return;if(u&&!qui)return;if(qui&&!u){g.fillStyle=pal.giallo;g.globalAlpha=N_?.10:.13;cer(x,y,R);g.fill();g.globalAlpha=1}ink(qui?pal.giallo:ok?pal.rosa:pal.rete,qui?2.6:1.5,ok?.95:.6,qui?[]:[7,6]);cer(x,y,R);g.stroke();g.setLineDash([]);g.globalAlpha=1;sim(x,y,u?13:17);
   if(u){boa(g,x,y,pal)}else if(ok){ink(pal.giallo,1);g.fillStyle=qui?pal.giallo:pal.carta;cer(x,y,qui?15:14);g.fill();ink(qui?pal.ink:pal.rosa,1.6);cer(x,y,qui?15:14);g.stroke();pesce(g,x,y,10,qui?(N_?'#160a07':'#3a2300'):pal.rosa)}else lucchetto(g,x,y,pal);
   if(!u&&!ok&&k>.36)et('Apre a '+eu(z.need),x,y+30+34*Math.min(k,1.2),0,{s:13,c:pal.sonda,f:1})});
  // posti dove hai pescato bene
  for(const q of PG.posti||[]){const[x,y]=pW(q[0],q[1]);if(!vis(x,y))continue;pesce(g,x,y,9,N_?'#ffb28c':FERMO,1);sim(x,y,9);if(k>1.15)et(`${maiu(SPE[q[3]]?.[1]||'pesce')}, ${q[2]} kg`,x,y,11,{s:12.5,i:1,c:N_?'#ffb28c':FERMO})}
  // rotta consigliata dal porto
  if(!u&&modo==='porto'&&PG.tot>=ZONE[PG.zona]?.need){const z=ZONE[PG.zona],a=px_(...EN(0,57)),b=px_(...EN(...zXZ(z))),l=Math.hypot(b[0]-a[0],b[1]-a[1]),f=Math.max(0,1-(150*k)/l);const m=[lerp(a[0],b[0],f),lerp(a[1],b[1],f)];linea([a,m],pal.rosso,2,.9,[9,6]);freccia(g,m[0],m[1],Math.atan2(b[1]-a[1],b[0]-a[0]),9,pal.rosso)}}
 // raggio del radar
 if(u){const R=PORTATA[liv('rad')]*k;ink(N_?'#ffb28c':'#2c6a55',1.2,.75,[3,5]);cer(...bp,R);g.stroke();g.setLineDash([]);g.globalAlpha=1;if(R>40&&bp[1]-R>Y0+12)et(`Radar ${PORTATA[liv('rad')]} m`,bp[0],bp[1]-R,3,{s:12.5,i:1,c:N_?'#ffb28c':'#2c6a55'})}
 // banchi conosciuti
 if(u)for(const q of u.banchi)if(q.vi&&!u.fine){const[x,y]=pW(q.x,q.z),R=Math.max(9,q.r*k),pi=q.kg>25;if(!vis(x,y,R))continue;g.fillStyle=pi?'#e79a1d':pal.rete;g.globalAlpha=pi?(N_?.30:.34):.12;cer(x,y,R);g.fill();ink(pi?(N_?'#ffc27a':'#a9630a'):pal.rete,1.3,.9,[2,3]);cer(x,y,R);g.stroke();g.setLineDash([]);g.globalAlpha=1;const c=pi?(N_?'#ffc27a':'#7a4300'):pal.rete,n=pi?q.kg>260?3:q.kg>110?2:1:0;for(let i=0;i<n;i++)pesce(g,x+(n>1?[-5,6,-1][i]:0)*Math.min(1.4,.7+k*.4),y+(n>1?[-3,1,7][i]:0)*Math.min(1.4,.7+k*.4),clamp(R*.42,5.5,10),c);sim(x,y,R*.8);et(pi?maiu(SPE[q.sp][1]):'Banco vuoto',x,y,R*.72+3,{s:13.5,b:pi,c:pi?(N_?'#ffc27a':'#7a4300'):pal.sonda})}
 // punti da immersione: relitto col segno delle carte nautiche, secca con la croce, baratro col ciglio
 if(u&&u.siti)for(const q of u.siti)if(q.visto&&!u.fine){const[x,y]=pW(q.x,q.z);if(!vis(x,y,14))continue;const c=q.fatto?pal.sonda:N_?'#8fe6ea':'#0d5a78',R=11;g.fillStyle=pal.carta;g.globalAlpha=.8;cer(x,y,R);g.fill();ink(c,1.4,1,[1.5,2.6]);cer(x,y,R);g.stroke();ink(c,1.9);g.beginPath();if(q.tipo==='relitto'){g.moveTo(x-8,y);g.lineTo(x+8,y);for(const d of[-4,0,4]){const h=d?3.4:5.4;g.moveTo(x+d,y-h);g.lineTo(x+d,y+h)}}else if(q.tipo==='secca'){g.moveTo(x-5,y);g.lineTo(x+5,y);g.moveTo(x,y-5);g.lineTo(x,y+5)}else for(const d of[-4,0,4]){g.moveTo(x-6,y+d);g.quadraticCurveTo(x,y+d+4,x+6,y+d)}g.stroke();sim(x,y,R+2);et(q.fatto?'Già esplorato':{secca:'Secca',relitto:'Relitto',baratro:'Baratro'}[q.tipo],x,y,R+3,{s:13.5,b:!q.fatto,c})}
 for(const f of G.segni||[])f({g,pW,k,et,cer,ink,linea,vis,sim,pal,N:N_,bp,u});
 // scia
 if(scia.length>1){const P=[];let l=null;for(const q of scia){const p=pW(q[0],q[1]);if(!l||Math.hypot(p[0]-l[0],p[1]-l[1])>2.5)P.push(l=p)}if(u||F===largo)P.push(bp);linea(P,pal.carta,5,.55);linea(P,N_?'#ffcdb5':'#a4262c',2,.95,[1,4.5]);if(vis(...P[0])){g.fillStyle=N_?'#ffcdb5':'#a4262c';cer(...P[0],3.2);g.fill()}}
 // rotte verso porto e zona
 if(u&&u.fine<2){const p=pW(...INGR()),z=pW(u.cx,u.cz),dz=Math.hypot(u.cx-B.p.x,u.cz-B.p.z);linea([bp,p],pal.ink,1.2,.6,[6,5]);if(!u.fine&&dz>150)linea([bp,z],N_?'#ffc27a':'#a9630a',1.4,.8,[6,5])}
 // prua e vettore di un minuto di rotta
 {const hd=B.hd||0,v=Math.hypot(B.v.x,B.v.z),fx=-Math.sin(hd),fy=-Math.cos(hd);if(modo!=='porto'){const n=Math.max(34,Math.abs(B.spd)*60*k),e=[bp[0]+fx*n,bp[1]+fy*n];linea([bp,e],pal.carta,4,.7);linea([bp,e],N_?'#ffe3d6':'#14202a',1.6,1);freccia(g,...e,Math.atan2(fy,fx),8,N_?'#ffe3d6':'#14202a');if(n>60)et('1 min',...e,8,{s:12.5,i:1,q:[fx,fy],c:N_?'#ffe3d6':'#14202a'})}}
 // rete in acqua
 if(u&&u.net.s>0&&rtN.on){const n=pW(rtN.x,rtN.z),l=Math.hypot(n[0]-bp[0],n[1]-bp[1])||1,f=Math.max(1,30/l),q=[bp[0]+(n[0]-bp[0])*f,bp[1]+(n[1]-bp[1])*f];linea([bp,q],N_?'#ffc27a':'#17543f',1.6,1,[4,3]);rete_(g,...q,Math.atan2(q[1]-bp[1],q[0]-bp[0]),N_?'#ffc27a':'#17543f',pal);sim(...q,11);et(`Rete ${['','in calata','in pesca','in salita'][u.net.s]}${u.net.kg>5?', '+Math.round(u.net.kg)+' kg':''}`,q[0],q[1],13,{s:13.5,b:1,c:N_?'#ffc27a':'#17543f'})}
 // segnaposto
 if(G.segno){const[x,y]=pW(G.segno.x,G.segno.z);if(modo!=='porto')linea([bp,[x,y]],pal.luce,1.3,.75,[2,5]);spillo(g,x,y,pal);sim(x,y-9,11);if(vis(x,y,-10))et('Segnaposto',x,y+4,9,{s:13,b:1,c:pal.luce})}
 // zattera
 if(u&&u.sos.s===1){const s=u.sos,[x,y]=pW(s.x,s.z),c=N_?'#ffb347':'#c24a00';linea([bp,[x,y]],c,1.8,.95,[8,5]);g.fillStyle=pal.carta;cer(x,y,13);g.fill();ink(c,2.6);cer(x,y,13);g.stroke();cer(x,y,6);ink(c,3.4);g.stroke();sim(x,y,14);et(`SOS, ${Math.ceil(s.left)} s`,x,y,17,{s:15.5,b:1,c});if(!dv(x,y))fuori.push([x,y,c,'SOS'])}
 // onda anomala: la cresta e il verso in cui corre
 if(u&&u.onda.on&&!u.onda.hit){const o=u.onda,c=pW(o.x,o.z),a=pW(o.x-o.dz*80,o.z+o.dx*80),b=pW(o.x+o.dz*80,o.z-o.dx*80),d=[-o.dx,-o.dz],q=[c[0]+d[0]*26,c[1]+d[1]*26],arco=(l,col)=>{ink(col,l);g.beginPath();g.moveTo(...a);g.quadraticCurveTo(...q,...b);g.stroke()};arco(9,pal.carta);arco(5,pal.rosso);for(const f of[-.3,0,.3]){const p=[c[0]+(b[0]-a[0])*f,c[1]+(b[1]-a[1])*f];linea([p,[p[0]+d[0]*30,p[1]+d[1]*30]],pal.rosso,2.4);freccia(g,p[0]+d[0]*34,p[1]+d[1]*34,Math.atan2(d[1],d[0]),9,pal.rosso)}sim(...c,16);et(`Onda anomala${o.eta>0?', '+Math.ceil(o.eta)+' s':''}`,c[0]-d[0]*14,c[1]-d[1]*14,12,{s:15,b:1,c:pal.rosso});if(!dv(...c))fuori.push([...c,pal.rosso,'Onda'])}
 // la barca
 barca_(g,...bp,B.hd||0,Math.max(26,21*k),pal);sim(...bp,15,9);if(modo==='porto')et('Sei qui',...bp,17,{s:15,b:1,c:N_?'#ffe3d6':'#a4262c'});if(!dv(...bp))fuori.push([...bp,N_?'#ffe3d6':'#a4262c','Sei qui']);
 if(C&&modo==='uscita'){const p=pW(...INGR());if(!dv(...p))fuori.push([...p,pal.ink,'Porto'])}
 if(F===largo){const[lx,ly]=px_(0,0);fuori.push([lx,ly,pal.ink,'Porto '+dista(Math.hypot(B.p.x-LARGO[0],B.p.z+LARGO[1]))])}
 // mirino per chi usa la tastiera
 if(Ca.mir){const[x,y]=Ca.cen;ink(pal.carta,4,.8);const m=()=>{g.beginPath();g.moveTo(x-15,y);g.lineTo(x-5,y);g.moveTo(x+5,y);g.lineTo(x+15,y);g.moveTo(x,y-15);g.lineTo(x,y-5);g.moveTo(x,y+5);g.lineTo(x,y+15);g.stroke()};m();ink(pal.luce,1.8);m()}
 // cose importanti finite fuori dallo schermo: freccia al bordo
 for(const[x,y,c,t]of fuori){const[a,b,q,e]=Ca.lib,cx=(a+q)/2,cy=(b+e)/2,dx=x-cx,dy=y-cy,f=Math.min((q-a)/2/Math.abs(dx||1),(e-b)/2/Math.abs(dy||1)),X=cx+dx*f,Y=cy+dy*f,z=Math.atan2(dy,dx);freccia(g,X,Y,z,13,c,pal.carta);sim(X,Y,12);et(t,X-Math.cos(z)*12,Y-Math.sin(z)*12,8,{s:13.5,b:1,c})}
 if(Ca.w>700||Ca.h>700||V.k>0){scala(g,pal);occ.push(Ca.rsc)}
 // etichette: ognuna cerca un posto libero attorno al suo simbolo
 {const b=Ca.b,q=k/b.v.k;if(b.c.et&&Math.abs(q-1)<.02)for(const z of b.c.et){const X=(b.v.e-V.e)*k+W/2-b.w/2*q,Y=(V.n-b.v.n)*k+H/2-b.h/2*q;occ.push([X+z[0]*q,Y+z[1]*q,X+z[2]*q,Y+z[3]*q])}}
 for(const[t,x,y,d,o]of LB){const s=o.s||14,w=larg(t,s,o),h=s*.62;if(o.f){scr(g,t,x,y,{...o,w:4},pal);continue}let b=null,m=1e9;for(const[a,q]of[...(o.q?[[o.q[0]*(d+w/2),o.q[1]*(d+h)]]:[]),[d+w/2,0],[-d-w/2,0],[0,-d-h],[0,d+h],[d*.7+w/2,-d*.8-h*.5],[d*.7+w/2,d*.8+h*.5],[-d*.7-w/2,-d*.8-h*.5],[-d*.7-w/2,d*.8+h*.5]]){const X=vis(x,y)?clamp(x+a,X0+w/2+5,X1-w/2-5):x+a,Y=vis(x,y)?clamp(y+q,Y0+h+3,Y1-h-3):y+q,R=[X-w/2-2,Y-h,X+w/2+2,Y+h];let v=0;for(const z of occ){const i=Math.min(R[2],z[2])-Math.max(R[0],z[0]),j=Math.min(R[3],z[3])-Math.max(R[1],z[1]);if(i>0&&j>0)v+=i*j*(z[4]||1)}if(R[0]<X0+2||R[2]>X1-2||R[1]<Y0+2||R[3]>Y1-2)v+=900;if(v<m-6){m=v;b=[X,Y,R]}if(!v)break}occ.push(b[2]);scr(g,t,b[0],b[1],{...o,w:4.4},pal)}
 g.restore();el.maB.hidden=!dv(...bp);el.maB.style.transform=`translate(${bp[0].toFixed(1)}px,${bp[1].toFixed(1)}px)`;Ca.mv=performance.now()-t0}
/* dal riferimento del porto allo schermo, per le forme della terra */
const mondoC=g=>{const r=Ca.r,k=V.k,M=costiero.M;g.setTransform(r*M[0]*k,r*M[1]*k,r*M[2]*k,r*M[3]*k,r*(Ca.w/2-V.e*k),r*(Ca.h/2+V.n*k))};
/* linea oltre la quale, adesso, l'onda supera i 3 metri; con mare grosso non sta mai oltre i 210 metri, dove nascono le onde anomale */
function limite(){const Hs=waves.Hs.value,an=cur>=.27,P=[];if(!an&&Hs<3.05)return null;for(let a=-124;a<=124;a+=4){const s=Math.sin(a*Math.PI/180),c=Math.cos(a*Math.PI/180);let r=70;for(;r<900;r+=6)if(an&&r>=210||Hs*lerp(.055,1,sstep(62,480,r))*sstep(-60,110,r*c)>3)break;if(r<900)P.push([r*s,r*c])}return P.length>4?{P,an,Hs}:null}
function barca_(g,x,y,h,L,pal){g.save();g.translate(x,y);g.rotate(-h);const s=L/2,f=p=>{g.beginPath();g.moveTo(0,-s*p);g.bezierCurveTo(s*.30*p,-s*.62*p,s*.40*p,-s*.25*p,s*.38*p,s*.2*p);g.lineTo(s*.32*p,s*.92*p);g.quadraticCurveTo(0,s*1.02*p,-s*.32*p,s*.92*p);g.lineTo(-s*.38*p,s*.2*p);g.bezierCurveTo(-s*.40*p,-s*.25*p,-s*.30*p,-s*.62*p,0,-s*p);g.closePath()};
 g.shadowColor=pal.n?'rgba(255,150,110,.55)':'rgba(60,20,5,.45)';g.shadowBlur=pal.n?14:7;f(1);g.lineWidth=5;g.strokeStyle=pal.n?'#160a07':'#fffaf0';g.stroke();g.shadowBlur=0;g.fillStyle=pal.n?'#ff8a66':'#c8281e';g.fill();g.lineWidth=1.3;g.strokeStyle=pal.n?'#fff0e6':'#3a0f0a';g.stroke();f(.70);g.fillStyle=pal.n?'#ffd9c7':'#fbf1da';g.fill();g.fillStyle=pal.n?'#8a321f':'#1f4a66';g.beginPath();g.rect(-s*.17,-s*.34,s*.34,s*.36);g.fill();g.restore()}
function freccia(g,x,y,a,s,c,al){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(s*.6,0);g.lineTo(-s*.7,-s*.62);g.lineTo(-s*.38,0);g.lineTo(-s*.7,s*.62);g.closePath();if(al){g.lineWidth=5;g.strokeStyle=al;g.stroke()}g.fillStyle=c;g.fill();g.restore()}
function pesce(g,x,y,s,c,sottile){g.save();g.translate(x,y);g.beginPath();g.moveTo(-s,0);g.quadraticCurveTo(-s*.25,-s*.72,s*.5,0);g.lineTo(s,-s*.45);g.lineTo(s*.86,0);g.lineTo(s,s*.45);g.lineTo(s*.5,0);g.quadraticCurveTo(-s*.25,s*.72,-s,0);g.closePath();if(sottile){g.lineWidth=3.6;g.strokeStyle=pal_().alone;g.stroke();g.lineWidth=1.5;g.strokeStyle=c;g.stroke()}else{g.fillStyle=c;g.fill()}g.restore()}
function boa(g,x,y,pal){g.save();g.translate(x,y);g.fillStyle=pal.giallo;g.strokeStyle=pal.ink;g.lineWidth=1.3;g.beginPath();g.moveTo(-7,6);g.lineTo(-3,-7);g.lineTo(3,-7);g.lineTo(7,6);g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(-3.5,-15);g.lineTo(3.5,-8.5);g.moveTo(3.5,-15);g.lineTo(-3.5,-8.5);g.lineWidth=1.8;g.stroke();g.beginPath();g.arc(0,6,2.2,0,7);g.fillStyle=pal.carta;g.fill();g.lineWidth=1.2;g.stroke();g.restore()}
function lucchetto(g,x,y,pal){g.save();g.translate(x,y);g.fillStyle=pal.carta;g.beginPath();g.arc(0,0,14,0,7);g.fill();g.lineWidth=1.5;g.strokeStyle=pal.rete;g.stroke();g.beginPath();g.arc(0,-3,4.2,Math.PI,0);g.lineWidth=2;g.stroke();g.fillStyle=pal.rete;g.fillRect(-6,-3,12,9);g.restore()}
function spillo(g,x,y,pal){g.save();g.translate(x,y);g.beginPath();g.moveTo(0,0);g.bezierCurveTo(-3,-9,-10,-11,-10,-18);g.arc(0,-18,10,Math.PI,0);g.bezierCurveTo(10,-11,3,-9,0,0);g.closePath();g.lineWidth=4;g.strokeStyle=pal.carta;g.stroke();g.fillStyle=pal.luce;g.fill();g.lineWidth=1.2;g.strokeStyle=pal.n?'#fff0e6':'#4a0d30';g.stroke();g.fillStyle=pal.carta;g.beginPath();g.arc(0,-18,3.8,0,7);g.fill();g.restore()}
function rete_(g,x,y,a,c,pal){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(-8,-5);g.quadraticCurveTo(4,-11,12,0);g.quadraticCurveTo(4,11,-8,5);g.closePath();g.fillStyle=pal.carta;g.fill();g.strokeStyle=c;g.lineWidth=1.6;g.stroke();g.lineWidth=.9;g.beginPath();for(const q of[-4,0,4,8]){g.moveTo(q,-8);g.lineTo(q-4,8);g.moveTo(q-4,-8);g.lineTo(q,8)}g.save();g.clip();g.restore();g.beginPath();g.moveTo(-3,-6);g.lineTo(5,6);g.moveTo(3,-7);g.lineTo(-3,6);g.moveTo(8,-4);g.lineTo(2,7);g.stroke();g.restore()}
/* ── Riquadro dei dati ── */
const DIR=['nord','nord-est','est','sud-est','sud','sud-ovest','ovest','nord-ovest'],BEAU=[1,4,7,11,17,22,28,34,41,48,56,64],NVEN={N:'tramontana',NE:'grecale',E:'levante',SE:'scirocco',S:'ostro',SO:'libeccio',O:'ponente',NO:'maestrale'};
function dati(){const u=G.on&&U&&modo==='uscita'?U:null,r=[],hs=waves.Hs.value*(u||G.on?G.qm:1),w=uWind.value,kn=Math.hypot(w.x,w.z)*1.944,di=Math.round(ril(-w.x,-w.z)/45)%8,da=VENTI[di],fz=BEAU.findIndex(q=>kn<q),p=(d,a)=>`${dista(d)} per ${g3(a)}`;
 el.maWa.setAttribute('transform',`rotate(${ril(w.x,w.z).toFixed(0)})`);tx(el.maW1,`${maiu(NVEN[da])}, ${Math.round(kn)} nodi`);tx(el.maW2,`da ${DIR[di]}, forza ${fz<0?12:fz}`);tx(el.maW3,`${MARE(cur)}, onde ${vir(hs)} m`);
 const[E,N]=wEN(B.p.x,B.p.z),nd=Math.abs(B.spd)*1.944;
 if(modo==='porto'){const z=ZONE[PG.zona],[X,Z]=zXZ(z),[a,b]=EN(X,Z-57);tx(el.maT,z.n);r.push(['Rotta',`${g3((Math.atan2(a,b)*180/Math.PI+360)%360)}, ${dista(Math.hypot(X,Z-57))}`],['Fondale',z.h+' m'],['Pesce',z.f,'lungo'],['Vale',`circa ${z.eur} € al kg`],['Mare',z.m+' in 3 minuti']);const n=ZONE.find(q=>PG.tot<q.need);if(n)r.push(['Prossima zona',`${n.n}, a\u00a0${eu(n.need)}`,'lungo'])}
 else{tx(el.maT,`${gradi(LAT0+N/1852,0,2)} N  ${gradi(LON0+E/MLON,0,2)} ${LON0<0?'O':'E'}`);r.push(['Rotta',`${g3(ril(B.v.x*(nd>.6?1:0)||Math.sin(B.hd||0),B.v.z*(nd>.6?1:0)||Math.cos(B.hd||0)))}, ${vir(nd)} nodi`],['Fondale',Math.max(2,Math.round(F.fondo(...F.ve(E,N))))+' m']);
  if(u){const s=u.sos;if(s.s===1)r.unshift(['SOS',`${p(...versoT(s.x,s.z))}, ${Math.ceil(s.left)} s`,'sos']);if(u.onda.on&&!u.onda.hit)r.unshift(['Onda anomala',`da ${DIR[Math.round(ril(-u.onda.dx,-u.onda.dz)/45)%8]}, ${Math.max(0,Math.ceil(u.onda.eta||0))} s`,'male']);r.push(['Porto',p(...versoT(...INGR()))]);r.push([u.z.n,p(...versoT(u.cx,u.cz))]);const t=$('tT').textContent;if(t&&!u.fine)r.push(['Tempesta',t.replace(/^\S/,c=>c.toLowerCase())]);if(Ca.lim)r.push(['Linea rossa','oltre, onde sopra 3 m','male'])}
  else r.push(['Porto',p(Math.hypot(E,N),(Math.atan2(-E,-N)*180/Math.PI+360)%360)]);
  if(G.segno)r.push(['Segnaposto',p(...versoT(G.segno.x,G.segno.z)),'seg'])}
 // telefono in verticale con poca altezza (barre del browser): solo quattro voci, altrimenti il riquadro coprirebbe la barca
 if(innerWidth<innerHeight&&innerHeight<760)for(const v of['Linea rossa','Fondale','Rotta','Tempesta','Vale','Mare',u&&u.z.n]){if(r.length<5)break;const i=r.findIndex(q=>q[0]===v);if(i>=0)r.splice(i,1)}
 r.forEach((q,i)=>{let d=Ca.rows[i];if(!d){d=Ca.rows[i]=document.createElement('div');d.append(document.createElement('dt'),document.createElement('dd'));el.maL.append(d)}d.hidden=false;d.className=q[2]||'';tx(d.firstChild,q[0]);tx(d.lastChild,q[1])});for(let i=r.length;i<Ca.rows.length;i++)Ca.rows[i].hidden=true;if(Ca.nr!==r.length){Ca.nr=r.length;if(Ca.w&&!el.mappa.hidden)ingombri()}}
let msgM=0;const avviso=(t,d=4200)=>{el.maM.classList.add('on');tx(el.maM,'');requestAnimationFrame(()=>tx(el.maM,t));clearTimeout(msgM);msgM=setTimeout(()=>el.maM.classList.remove('on'),d)};

/* ── Misure e inquadratura ── */
function assetto(){const s=el.maS.getBoundingClientRect(),c=getComputedStyle(el.mappa),r=Math.min(2,devicePixelRatio||1);Ca.w=s.width;Ca.h=s.height;Ca.r=r;Ca.sa=['Top','Right','Bottom','Left'].map(q=>parseFloat(c['padding'+q])||0);for(const q of[el.maF,el.maV]){const a=Ca.w*r|0,b=Ca.h*r|0;if(q.width!==a||q.height!==b){q.width=a;q.height=b}}ingombri()}
/* i riquadri che coprono la carta: le etichette li evitano e l'inquadratura usa lo spazio libero */
function ingombri(){const D=el.maD.getBoundingClientRect(),C=el.maC.getBoundingClientRect(),X=el.maX.getBoundingClientRect(),vert=Ca.w<Ca.h,q=r=>[r.left-3,r.top-3,r.right+3,r.bottom+3];Ca.pan=[D,C,X].filter(r=>r.width).map(q);Ca.lib=vert?[30,D.bottom+26,Ca.w-30,C.top-70]:[D.right+30,Ca.h<460?60:82,C.left-26,Ca.h-(Ca.h<460?34:44)];if(Ca.lib[3]-Ca.lib[1]<84)Ca.lib=[30,60,Ca.w-30,Ca.h-60];const L=Ca.lib;Ca.cen=[(L[0]+L[2])/2,(L[1]+L[3])/2];Ca.sc=vert?[D.left,C.top-10]:null}
/* porta i punti dati nello spazio libero; centro facoltativo */
function vista(P,kx=1.7,m=34){const[a,b,c,d]=Ca.lib,E=P.map(p=>p[0]),N=P.map(p=>p[1]),e0=Math.min(...E),e1=Math.max(...E),n0=Math.min(...N),n1=Math.max(...N);V.k=clamp(Math.min((c-a-2*m)/Math.max(e1-e0,1),(d-b-2*m)/Math.max(n1-n0,1)),kMin(),kx);V.e=(e0+e1)/2-(Ca.cen[0]-Ca.w/2)/V.k;V.n=(n0+n1)/2+(Ca.cen[1]-Ca.h/2)/V.k;dentro()}
function vistaIniziale(){const b=wEN(B.p.x,B.p.z);if(F===largo){V.k=1;vista([[b[0]-230,b[1]-230],[b[0]+230,b[1]+230]],1.1);return}const Z=z=>{const[E,N]=EN(...zXZ(z));return[[E-150,N-150],[E+150,N+150]]};if(modo==='porto')return vista([[70,-60],[60,150],...ZONE.flatMap(Z)],1.7,8);const u=U,P=[b,EN(0,-44),...Z(u.z)];if(u.sos.s===1)P.push(wEN(u.sos.x,u.sos.z));if(u.onda.on)P.push(wEN(u.onda.x,u.onda.z));vista(P,1.7,16)}
const centra=()=>{const b=wEN(B.p.x,B.p.z),k=Math.max(V.k,F===largo?.8:1.1);Ca.vx=Ca.vy=0;vola(b[0]-(Ca.cen[0]-Ca.w/2)/k,b[1]+(Ca.cen[1]-Ca.h/2)/k,k)};
function vola(e,n,k){Ca.toc=1;if(calm){V.e=e;V.n=n;V.k=k;dentro();return rifai()}Ca.vo={t:0,a:{...V},b:{e,n,k}};Ca.zt=0}
const rifai=()=>{fondi();componi();viva();Ca.mosso=0};
const zoomA=(f,x=Ca.cen[0],y=Ca.cen[1])=>{Ca.vo=null;Ca.toc=1;Ca.zt=clamp((Ca.zt||V.k)*f,kMin(),kMax);Ca.zx=x;Ca.zy=y;Ca.vx=Ca.vy=0;if(calm)scatta(Ca.zt)};
function scatta(k){k=clamp(k,kMin(),kMax);const[E,N]=sEN(Ca.zx,Ca.zy);V.k=k;V.e=E-(Ca.zx-Ca.w/2)/k;V.n=N+(Ca.zy-Ca.h/2)/k;dentro();Ca.mosso=1}

/* ── Ciclo proprio: gira solo a carta aperta, anche con il gioco in pausa ── */
const firma=()=>[B.p.x.toFixed(1),B.p.z.toFixed(1),(B.hd||0).toFixed(2),B.spd.toFixed(1),U?.sos.s,U?.sos.left|0,modo,PG.zona,G.segno?.x,Ca.mir,cur.toFixed(2)].join();
function giraCarta(t){if(!Ca.on)return;requestAnimationFrame(giraCarta);const dt=Math.min(50,t-(Ca.t||t));Ca.t=t;
 if(Ca.vo){const v=Ca.vo;v.t=Math.min(1,v.t+dt/420);const q=v.t*v.t*(3-2*v.t);V.k=v.a.k*Math.pow(v.b.k/v.a.k,q);V.e=lerp(v.a.e,v.b.e,q);V.n=lerp(v.a.n,v.b.n,q);dentro();if(v.t>=1)Ca.vo=null;Ca.mosso=1}
 if(Ca.zt){const q=1-Math.exp(-dt/65),k=V.k*Math.pow(Ca.zt/V.k,q);if(Math.abs(Ca.zt/k-1)<.004){scatta(Ca.zt);Ca.zt=0}else scatta(k)}
 if(!Pt.size&&(Ca.vx||Ca.vy)){V.e-=Ca.vx*dt/V.k;V.n+=Ca.vy*dt/V.k;const f=Math.exp(-dt/300);Ca.vx*=f;Ca.vy*=f;if(Math.hypot(Ca.vx,Ca.vy)<.012)Ca.vx=Ca.vy=0;dentro();Ca.mosso=1}
 if(Ca.fr){const q=.55*dt/V.k;V.e+=(Ca.fr.r-Ca.fr.l)*q;V.n+=(Ca.fr.u-Ca.fr.d)*q;if(Ca.fr.r||Ca.fr.l||Ca.fr.u||Ca.fr.d){dentro();Ca.mosso=1}}
 if(Ca.mosso===1){Ca.mosso=2;Ca.tm=t;const b=Ca.b,W=Ca.w/V.k/2,H=Ca.h/V.k/2,q=b.v.k;if(t-(Ca.tf||0)>260&&(V.k<q*.6||V.k>q*2.1||Math.abs(V.e-b.v.e)+W>b.w/q/2+40/V.k||Math.abs(V.n-b.v.n)+H>b.h/q/2+40/V.k)&&Ca.mf<45){fondi();Ca.tf=t}componi();viva();Ca.tv=t}
 else if(Ca.mosso===2&&t-Ca.tm>120&&!Pt.size){Ca.mosso=0;Ca.tf=t;rifai();Ca.tv=t}
 else if(t-(Ca.tv||0)>=100){Ca.tv=t;const s=firma();if(s!==Ca.sig){Ca.sig=s;if(F===largo&&Math.hypot(-B.p.x+F.oe-F.c[0],B.p.z+F.on-F.c[1])>1100){foglio();piccolo();fondi();componi()}viva();if(t-(Ca.td||0)>240){Ca.td=t;dati()}}if(Ca.b.s!==chiave()){piccolo();rifai();tinta()}}}

/* ── Apri e chiudi ── */
/* fruscio della carta che si srotola: rumore acuto a scricchiolii, preparato una volta e suonato per conto suo */
let carS=null;function fruscio(v){if(!AC||AC.state!=='running'||!sound)return;const r=AC.sampleRate,t=AC.currentTime;if(!carS){carS=AC.createBuffer(1,r*.42|0,r);const d=carS.getChannelData(0),q=Math.exp(-1/(r*.006));let c=0,l=0;for(let i=0;i<d.length;i++){if(Math.random()<95/r)c=.3+Math.random()*.7;c*=q;const n=Math.random()*2-1,h=n-l;l=n;d[i]=h*(.42*c+.06)*Math.pow(Math.sin(Math.PI*i/d.length),.6)}}
 const s=AC.createBufferSource(),f=AC.createBiquadFilter(),a=AC.createGain();s.buffer=carS;s.playbackRate.value=(v?.94:1.12)+Math.random()*.1;f.type='bandpass';f.Q.value=.5;f.frequency.setValueAtTime(v?1700:3600,t);f.frequency.linearRampToValueAtTime(v?3700:1600,t+.36);a.gain.value=.3;s.connect(f).connect(a).connect(A.out);s.start()}
const tinta=()=>{const n=notte();el.mappa.classList.toggle('notte',!!n);press(el.maN,!!n)};
function apri(da){if(Ca.on||occupato||!started||modo==='esito'||modo==='riva'||modo==='uscita'&&(!U||U.fine>1)||G.on&&!PORT?.ready)return false;Ca.fine?.();const f=document.activeElement;Ca.da=da||(f&&f!==document.body?f:null);Ca.on=1;Ca.mio=0;if(!PG.car){PG.car=1;salva()}
 if(G.on&&!G.pause){G.pause=1;Ca.mio=1}if(modo==='uscita'){G.menu=true;for(const k in keys)keys[k]=0}
 Ca.in=[...document.body.children].filter(e=>e!==el.mappa&&!e.inert&&!/SCRIPT|STYLE/.test(e.tagName));foglio();el.mappa.hidden=false;el.maSeg.hidden=!G.segno;tinta();Ca.mir=Ca.toc=0;Ca.sig='';Ca.vx=Ca.vy=Ca.zt=0;Ca.vo=null;Pt.clear();dati();assetto();vistaIniziale();if(Ca.z?.s!==chiave())piccolo();rifai();
 for(const e of Ca.in)e.inert=true;document.body.classList.add('carta');el.maS.focus({preventScroll:true});fruscio(1);if(Ca.mio&&modo==='uscita')setTimeout(()=>{if(Ca.on&&Ca.mio)AC?.suspend()},460);
 const m=el.mappa;m.classList.remove('chiude');if(!calm){m.classList.add('apre');clearTimeout(Ca.ta);Ca.ta=setTimeout(()=>{m.classList.remove('apre');if(!G.on)G.coperto=1},340)}else if(!G.on)G.coperto=1;
 avviso(modo==='porto'?'Tocca una zona per sceglierla, o il mare per un segnaposto':mobile?'Trascina e pizzica la carta. Tocca il mare per un segnaposto':'Trascina la carta, rotella per lo zoom, clic sul mare per un segnaposto',5200);Ca.t=0;requestAnimationFrame(giraCarta);G.di('carta',1);return true}
function chiudi(subito){if(!Ca.on)return;Ca.on=0;G.coperto=0;clearTimeout(Ca.ta);clearTimeout(msgM);const m=el.mappa,fine=()=>{if(Ca.on||!Ca.fine)return;Ca.fine=null;clearTimeout(Ca.tc);m.hidden=true;m.classList.remove('apre','chiude');document.body.classList.remove('carta');for(const e of Ca.in||[])e.inert=false;Ca.in=null;
  if(Ca.mio){G.pause=0;if(modo==='uscita')G.menu=false;Ca.mio=0}if(!G.pause)AC?.resume();const d=Ca.da;Ca.da=null;if(d?.isConnected&&d.offsetParent!==null||d?.getClientRects?.().length)d.focus({preventScroll:true});else document.activeElement?.blur?.();
  if(mobile&&Ca.b){Ca.b.c.width=Ca.b.c.height=1;Ca.b=null}el.maF.width=el.maV.width=1;G.di('carta',0)};
 Ca.fine=fine;if(Ca.mio&&AC)AC.resume().then(()=>fruscio(0),()=>{});else fruscio(0);if(subito||calm)fine();else{m.classList.remove('apre');m.classList.add('chiude');Ca.tc=setTimeout(fine,220)}}

/* ── Dita, mouse, tasti ── */
const Pt=new Map();
function tocco(x,y){const[E,N]=sEN(x,y),wx=-(E-F.oe),wz=N-F.on,C=F===costiero,s=G.segno;if(s){const[a,b]=pW(s.x,s.z);if(Math.hypot(a-x,b-10-y)<22){metteSegno(null);viva();dati();return avviso('Segnaposto tolto')}}
 if(E<F.o[0]||E>F.o[2]||N<F.o[1]||N>F.o[3])return;
 if(C&&modo==='porto'){let k=-1,m=1e9;ZONE.forEach((z,i)=>{const[a,b]=px_(...EN(...zXZ(z))),d=Math.hypot(a-x,b-y);if(d<Math.max(150*V.k,34)&&d<m){m=d;k=i}});if(k>=0){const z=ZONE[k];if(PG.tot<z.need)return avviso(`${z.n}: si apre a ${eu(z.need)} guadagnati, sei a ${eu(PG.tot)}`);PG.zona=k;salva();scheda('U');Ca.sig='';viva();dati();ingombri();return avviso(`Zona scelta: ${z.n}`)}}
 const p=C&&(PG.posti||[]).find(q=>{const[a,b]=pW(q[0],q[1]);return Math.hypot(a-x,b-y)<20});if(p){metteSegno({x:p[0],z:p[1]});viva();dati();const[g,d]=[p[4].slice(3),p[4].slice(0,2)];return avviso(`Qui il ${+g}/${+d} hai preso ${p[2]} kg di ${SPE[p[3]]?.[1]||'pesce'}`)}
 if(C&&shoreD(...EN(E,N))<3)return avviso('Lì c\'è terra: metti il segnaposto in mare');metteSegno({x:Math.round(wx),z:Math.round(wz)});viva();dati();const[d,a]=versoT(wx,wz);avviso(`Segnaposto a ${dista(d)} per ${g3(a)}`)}
function tasti(e){const c=e.code,t=e.target,b=t?.tagName==='BUTTON',fr={ArrowUp:'u',ArrowDown:'d',ArrowLeft:'l',ArrowRight:'r'}[c];if(c==='Escape'||c==='KeyM'){e.preventDefault();if(!e.repeat)chiudi();return true}
 if(fr){e.preventDefault();Ca.toc=1;(Ca.fr??={u:0,d:0,l:0,r:0})[fr]=1;Ca.vo=null;Ca.mir=1;return true}
 if(e.key==='+'||e.key==='='||c==='NumpadAdd'){e.preventDefault();zoomA(1.35)}else if(e.key==='-'||c==='NumpadSubtract'){e.preventDefault();zoomA(1/1.35)}else if(e.key==='0'||c==='Home'||c==='KeyC'){e.preventDefault();centra()}else if((c==='Enter'||c==='Space')&&!b){e.preventDefault();if(!e.repeat){if(Ca.mir)tocco(...Ca.cen);else{Ca.mir=1;viva();avviso('Sposta il mirino con le frecce, Invio per il segnaposto')}}}
 else if(!G.on&&/^Key[WASD]$/.test(c))return false;return true}
function avvia(){for(const i of['mappa','maS','maF','maV','maB','maD','maC','maX','maP','maQ','maG','maN','maSeg','maL','maT','maW1','maW2','maW3','maWa','maM','mkM','mkA','mkP','mkS','bRad'])el[i]=$(i);el.gF=el.maF.getContext('2d');el.gV=el.maV.getContext('2d');const s=el.maS;
 const pul=(id,t,dopo,cl)=>{const b=document.createElement('button');b.id=id;b.textContent=t;b.setAttribute('aria-label','Apri la carta nautica');if(cl)b.className=cl;dopo.after(b);b.onclick=()=>apri(b);return b};pul('bCaP','Carta',$('salpa'));pul('bCaL','Carta',$('bPort'));
 el.bRad.onclick=()=>apri(el.bRad);el.bRad.onkeyup=e=>{if(e.code==='Space')e.preventDefault()};
 el.maX.onclick=()=>chiudi();el.maP.onclick=()=>zoomA(1.5);el.maQ.onclick=()=>zoomA(1/1.5);el.maG.onclick=centra;el.maN.onclick=()=>{Ca.not=notte()?0:1;tinta();piccolo();rifai()};el.maSeg.onclick=()=>{metteSegno(null);viva();dati();avviso('Segnaposto tolto');el.maS.focus({preventScroll:true})};
 s.onpointerdown=e=>{if(e.button>0||!Ca.on)return;try{s.setPointerCapture(e.pointerId)}catch(_){}Pt.set(e.pointerId,{x:e.clientX,y:e.clientY,x0:e.clientX,y0:e.clientY,t:e.timeStamp});Ca.vx=Ca.vy=Ca.zt=0;Ca.vo=null;Ca.tap=Pt.size===1?e.timeStamp:0;Ca.pz=0;Ca.mir=0;s.classList.add('presa')};
 s.onpointermove=e=>{const p=Pt.get(e.pointerId);if(!p)return;const dx=e.clientX-p.x,dy=e.clientY-p.y;if(Ca.tap){if(Math.hypot(e.clientX-p.x0,e.clientY-p.y0)<(e.pointerType==='mouse'?5:9))return;Ca.tap=0}
  const dt=Math.max(1,e.timeStamp-p.t);p.x=e.clientX;p.y=e.clientY;p.t=e.timeStamp;Ca.toc=1;if(Pt.size===1){V.e-=dx/V.k;V.n+=dy/V.k;const q=Math.min(1,dt/40);Ca.vx=lerp(Ca.vx,clamp(dx/dt,-4,4),q);Ca.vy=lerp(Ca.vy,clamp(dy/dt,-4,4),q)}
  else{const[a,b]=[...Pt.values()],d=Math.hypot(a.x-b.x,a.y-b.y)||1,cx=(a.x+b.x)/2,cy=(a.y+b.y)/2;if(Ca.pz){const[E,N]=sEN(Ca.pz[1],Ca.pz[2]);V.k=clamp(V.k*d/Ca.pz[0],kMin(),kMax);V.e=E-(cx-Ca.w/2)/V.k;V.n=N+(cy-Ca.h/2)/V.k}Ca.pz=[d,cx,cy]}dentro();Ca.mosso=1};
 const su=e=>{const p=Pt.get(e.pointerId);if(!p)return;Pt.delete(e.pointerId);Ca.pz=0;if(!Pt.size)s.classList.remove('presa');if(Ca.tap&&e.type==='pointerup'&&e.timeStamp-Ca.tap<700){Ca.tap=0;return tocco(e.clientX,e.clientY)}if(e.timeStamp-p.t>70||calm||Pt.size)Ca.vx=Ca.vy=0;if(Ca.mosso===2)Ca.tm=Ca.t};s.onpointerup=s.onpointercancel=su;
 el.mappa.addEventListener('wheel',e=>{e.preventDefault();zoomA(Math.exp(-clamp(e.deltaY*(e.deltaMode?30:1),-240,240)*(e.ctrlKey?.010:.0022)),e.clientX,e.clientY)},{passive:false});
 addEventListener('keyup',e=>{const k={ArrowUp:'u',ArrowDown:'d',ArrowLeft:'l',ArrowRight:'r'}[e.code];if(k&&Ca.fr)Ca.fr[k]=0});addEventListener('blur',()=>{Ca.fr=null});
 let rT=0;addEventListener('resize',()=>{if(!Ca.on)return;clearTimeout(rT);rT=setTimeout(()=>{if(!Ca.on)return;const c=sEN(...Ca.cen);dati();assetto();if(Ca.toc){V.e=c[0]-(Ca.cen[0]-Ca.w/2)/V.k;V.n=c[1]+(Ca.cen[1]-Ca.h/2)/V.k;dentro()}else vistaIniziale();rifai()},80)});
 // M apre la carta; il muto, che stava su M, passa a V
 const muto=()=>{act.m();press($('pAu'),sound)},t0=G.tasto;G.tasto=e=>{if(e.code==='KeyV'){if(!e.repeat)muto();return true}if(Ca.on)return tasti(e);if(e.code==='KeyM'){if(!e.repeat)apri();return true}return t0?.(e)||false};
 queueMicrotask(()=>{const v=window.indietro;window.indietro=()=>{if(Ca.on){chiudi();return true}return v?.()||false}})}
avvia();
Object.assign(Ca,{viva,fondi});G.carta={apri,chiudi,fondo,Ca,V};
}
