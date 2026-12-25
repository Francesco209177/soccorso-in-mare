/* Montagne di Skarvøy: creste e speroni disegnati a mano, poi scavati da acqua e frane; neve che si posa, scivola e riempie i canaloni; orizzonte verso il sole.
   uso: node nord_monti.mjs mondi_dati.json cartella  -> quota.f32 (2048x1024, 2 m), carta.rgb (due mezzi fogli: forma+orizzonte, neve+cavita'+tinta), maglia.bin (triangoli scelti: fitti vicino al porto e sulle creste).
   x da -2048 a 2048, z da -1748 a 300. In fondo (z < -1130) stanno quattro isole di scorta: il gioco le mette all'orizzonte. */
import fs from 'node:fs';
const [,,FD,OUT]=process.argv,M_=JSON.parse(fs.readFileSync(FD)).nord,D=M_.coast;
const NX=2048,NZ=1024,DX=2,X0=-2048,Z0=-1748,N=NX*NZ;
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},lerp=(a,b,t)=>a+(b-a)*t;
const coast=x=>{const a=Math.abs(x);let r=0,z=D.b;for(const[k,f,p]of D.sin)r+=k*Math.sin(x*f+p);z+=ss(D.s[0],D.s[1],a)*r;for(const[k,o,w]of D.g)z+=k*Math.exp(-(((x-o)/w)**2));return z+D.t[0]*ss(D.t[1],D.t[2],a)};
/* rumore a gradiente */
const h2=(i,j,s)=>{let h=Math.imul(i,374761393)+Math.imul(j,668265263)+Math.imul(s,1274126177)|0;h=Math.imul(h^h>>>13,1274126177);return(h^h>>>16)>>>0};
const G8=[...Array(16).keys()].map(i=>[Math.cos(i*Math.PI/8+.2),Math.sin(i*Math.PI/8+.2)]);
function gn(x,y,s=0){const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j,a=u*u*u*(u*(u*6-15)+10),b=v*v*v*(v*(v*6-15)+10),g=(p,q)=>{const e=G8[h2(i+p,j+q,s)&15];return e[0]*(u-p)+e[1]*(v-q)};return lerp(lerp(g(0,0),g(1,0),a),lerp(g(0,1),g(1,1),a),b)*1.5}
const fb=(x,y,o,s=0)=>{let a=1,r=0,t=0;for(let k=0;k<o;k++){r+=a*gn(x,y,s+k);t+=a;a*=.5;x=x*2.03+3.1;y=y*2.03+7.7}return r/t};
const rid=(x,y,o,s=0)=>{let a=1,r=0,t=0,w=1;for(let k=0;k<o;k++){let n=1-Math.abs(gn(x,y,s+k))*1.7;n=Math.max(0,n)**2*w;w=cl(n*1.6);r+=a*n;t+=a;a*=.5;x=x*2.03+3.1;y=y*2.03+7.7}return r/t};
/* creste: x, z, quota */
const CR=[
 [[-2200,-250,360],[-1900,-330,470],[-1650,-420,585],[-1450,-370,470],[-1300,-350,415],[-1050,-540,640],[-880,-500,480],[-760,-520,395],[-590,-650,600],[-455,-690,470],[-330,-760,395],[-215,-790,505],[-120,-800,655],[-40,-835,560],[60,-860,455],[170,-850,350],[235,-815,372],[345,-770,540],[440,-720,430],[540,-650,372],[700,-570,625],[830,-500,520],[950,-440,430],[1200,-400,600],[1370,-330,470],[1500,-280,410],[1780,-340,565],[2200,-250,380]],
 [[-120,-800,655],[-150,-700,520],[-185,-585,390],[-205,-470,265],[-232,-370,170],[-250,-290,88],[-262,-225,30]],
 [[-120,-800,655],[-78,-690,440],[-48,-600,285],[-20,-520,160],[6,-440,78]],
 [[345,-770,540],[330,-660,420],[285,-545,310],[262,-440,215],[250,-350,150],[238,-270,70],[232,-215,22]],
 [[-590,-650,600],[-560,-520,440],[-500,-400,330],[-452,-290,232],[-430,-190,140],[-415,-110,50]],
 [[-590,-650,600],[-700,-440,340],[-735,-300,190],[-742,-180,70]],
 [[700,-570,625],[640,-440,430],[560,-330,300],[505,-235,205],[470,-150,110],[452,-90,40]],
 [[700,-570,625],[760,-380,380],[800,-230,240],[812,-90,90]],
 [[-1050,-540,640],[-985,-370,430],[-935,-220,280],[-900,-90,150],[-885,20,50]],
 [[1200,-400,600],[1130,-240,390],[1080,-100,240],[1040,30,110]],
 [[-1650,-420,585],[-1500,-220,360],[-1400,-60,210],[-1330,60,90]],
 [[1780,-340,565],[1640,-160,340],[1560,-20,190],[1520,90,80]]];
/* isole di scorta: centro, raggi, creste */
const IS=[[-1500,-1440,470,250,[[-1880,-1430,120],[-1700,-1400,380],[-1530,-1470,520],[-1350,-1420,330],[-1180,-1460,150]],[[-1530,-1470,520],[-1490,-1330,260],[-1470,-1240,80]]],
 [-440,-1450,430,240,[[-810,-1460,90],[-660,-1480,260],[-480,-1440,300],[-330,-1470,470],[-170,-1430,280],[-60,-1440,90]],[[-330,-1470,470],[-300,-1330,230],[-280,-1250,60]],[[-480,-1440,300],[-540,-1300,120]]],
 [560,-1440,420,235,[[190,-1450,140],[330,-1420,410],[450,-1460,560],[600,-1430,350],[760,-1450,430],[930,-1430,130]],[[450,-1460,560],[500,-1300,240],[520,-1220,60]],[[760,-1450,430],[800,-1310,170]]],
 [1540,-1445,420,240,[[1170,-1450,80],[1330,-1470,230],[1500,-1430,330],[1650,-1460,300],[1800,-1440,180],[1910,-1450,70]],[[1500,-1430,330],[1450,-1310,130]]]];
const seg=(x,z,L)=>{let b=0;for(let i=1;i<L.length;i++){const a=L[i-1],c=L[i],dx=c[0]-a[0],dz=c[1]-a[1],t=cl(((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz)),d=Math.hypot(x-a[0]-dx*t,z-a[1]-dz*t),h=lerp(a[2],c[2],t),q=Math.pow(d*1.55/Math.max(h,60),1.12),v=h*(Math.exp(-q)-.07)/.93;b=v>b?v:b+0}return b};
const smax=(a,b,k)=>{const h=cl(.5+.5*(a-b)/k);return lerp(b,a,h)+k*h*(1-h)},smin=(a,b,k)=>-smax(-a,-b,k);
/* poggi del paese (chiesa, casa del capitano, scuola) e strade, che si spianano nel terreno */
const POG=[[10,-136,7,27],[-62,-124,5,19],[58,-126,4,18]];
const STR=[[[-141,-93],[-124,-92],[-100,-96],[-78,-101],[-50,-104],[-24,-105],[4,-102],[30,-103],[56,-102],[78,-93],[92,-80],[101,-64],[110,-47],[119,-29],[130,-13],[139,-2],[147,4]],[[72,-79],[74,-86],[79,-93]],[[-9.5,-80],[-10,-92],[-7,-104]]];
/* isolotti del porto (mondi_dati.json, isole): gobbe di granito lisciate dal ghiaccio */
const iso=(x,z)=>{let v=-9;for(const[a,b,r]of M_.isole){const k=r-Math.hypot(x-a,z-b)-r*.30*fb(x*.07,z*.07,3,77)-.6;if(k<-14)continue;v=Math.max(v,k>0?1.15*ss(0,2.4,k)+r*.25*ss(.5,r*.62,k)*(.72+.75*cl(.5+fb(x*.09,z*.09,3,78))):k*.62)}return v};
function base(x,z){const w=26*fb(x*.006,z*.006,3,11),w2=26*fb(x*.006+40,z*.006,3,12),X=x+w,Z=z+w2;
 if(z<-1130){let h=-6;for(const[cx,cz,rx,rz,...L]of IS){if(Math.abs(x-cx)>rx+60)continue;let v=0;for(const l of L)v=smax(v,seg(X,Z,l),14);const e=Math.hypot((X-cx)/rx,(Z-cz)/rz)+.42*fb(x*.0065,z*.0065,4,66)+.05,d=(1-e)*rz;v*=.86+.5*(rid(x*.0062,z*.0062,4,60)-.42);v=smin(v,Math.max(0,d)*1.9+2,10);h=Math.max(h,d>0?v+1.5*ss(0,6,d):Math.max(-6,d*.4))}return h}
 let h=0;for(const l of CR)h=smax(h,seg(X,Z,l),18);const d=coast(x)-z;if(d<0)return Math.max(-7,d*.45,iso(x,z));
 h*=.90+.62*(rid(x*.0050+2,z*.0050,5,20)-.42);
 // conca sospesa con la soglia da cui cade l'acqua gelata
 {const e=Math.hypot((x-112)/118,(z+640)/125),k=ss(1.12,.72,e);h=lerp(h,Math.max(h*.35,176+30*fb(x*.012,z*.012,3,5)+.10*Math.max(0,-z-600)),k*.92)}
 // ripiano del paese: gobbe di granito basse, poi il pendio; fuori paese la costa e' ripida
 // coste e canalini anche sui pendii bassi, che non sembrino dune
 const co=cl(.52+1.25*(rid(x*.0135+w*.02,z*.0135,5,37)-.12),.45,1.35);
 const pa=Math.exp(-Math.pow(Math.abs(x+4)/176,5)),ban=ss(96,80,Math.abs(x)),ter=ss(30,62,d)*ban+(1-ban)*ss(3,26,d),go=Math.pow(cl(.5+.75*fb(x*.021+5,z*.024,3,31)),1.5),
  cp=1.3*ss(0,2.6,d)+ter*(1.2+3.4*(rid(x*.045,z*.045,4,38)-.35)+13.5*go+.075*Math.max(0,d-34)+POG.reduce((t,[a,b,q,k])=>t+q*Math.exp(-Math.pow(Math.hypot(x-a,z-b)/k,3)),0))+Math.max(0,d-lerp(26,128+34*fb(x*.011,3,2,44),pa))*1.75*co;
 const sc=1.3*ss(0,2.6,d)+(9+15*cl(.5+fb(x*.017,z*.013,3,33)))*ss(1,11,d+5*fb(x*.05,z*.05,2,35))+Math.max(0,d-9)*1.5*co;
 return smin(Math.max(h,ter*3),lerp(sc,cp,pa),lerp(9,5,pa))}
/* griglie */
function campo(n){const nx=NX/n,nz=NZ/n,H=new Float32Array(nx*nz);for(let j=0;j<nz;j++)for(let i=0;i<nx;i++)H[j*nx+i]=base(X0+(i+.5)*DX*n,Z0+(j+.5)*DX*n);return H}
const su=(A,nx,nz)=>{const B=new Float32Array(nx*nz*4);for(let j=0;j<nz*2;j++)for(let i=0;i<nx*2;i++){const x=(i-.5)/2,y=(j-.5)/2,a=cl(Math.floor(x),0,nx-1),b=cl(Math.floor(y),0,nz-1),c=Math.min(nx-1,a+1),d=Math.min(nz-1,b+1),u=cl(x-a),v=cl(y-b);B[j*nx*2+i]=lerp(lerp(A[b*nx+a],A[b*nx+c],u),lerp(A[d*nx+a],A[d*nx+c],u),v)}return B};
const giu=(A,nx,nz)=>{const B=new Float32Array(nx*nz/4);for(let j=0;j<nz/2;j++)for(let i=0;i<nx/2;i++){const k=j*2*nx+i*2;B[j*nx/2+i]=(A[k]+A[k+1]+A[k+nx]+A[k+nx+1])/4}return B};
const VI=[[1,0,1],[-1,0,1],[0,1,1],[0,-1,1],[1,1,1.4142],[1,-1,1.4142],[-1,1,1.4142],[-1,-1,1.4142]];
/* riempie le buche (coda a secchi per quota) */
function riempi(H,nx,nz){const n=nx*nz,F=new Float32Array(n).fill(1e9),nb=9000,Q=Array.from({length:nb},()=>[]),b=h=>cl(((h+10)*10)|0,0,nb-1);for(let i=0;i<n;i++){const x=i%nx,y=i/nx|0;if(H[i]<=0||!x||!y||x===nx-1||y===nz-1){F[i]=H[i];Q[b(H[i])].push(i)}}
 for(let q=0;q<nb;q++){const L=Q[q];for(let e=0;e<L.length;e++){const i=L[e],x=i%nx,y=i/nx|0;for(const[a,c,l]of VI){const X=x+a,Y=y+c;if(X<0||Y<0||X>=nx||Y>=nz)continue;const j=Y*nx+X;if(F[j]<1e8)continue;F[j]=Math.max(H[j],F[i]+.002*l);Q[Math.max(q,b(F[j]))].push(j)}}}return F}
/* incisione dei torrenti: ognuno scava secondo quanta acqua raccoglie; frane dove e' troppo ripido */
function scava(H,nx,nz,dx,K,passi,duro,cade){const n=nx*nz,R=new Int32Array(n),L=new Float32Array(n),A=new Float32Array(n),O=new Uint32Array(n);H=riempi(H,nx,nz);
 for(let p=0;p<passi;p++){const lo=-10,S=new Uint32Array(70001),q=i=>cl(((H[i]-lo)*90)|0,0,69999);for(let i=0;i<n;i++)S[q(i)+1]++;for(let i=0;i<70000;i++)S[i+1]+=S[i];for(let i=0;i<n;i++)O[S[q(i)]++]=i;
  for(let i=0;i<n;i++){const x=i%nx,y=i/nx|0;let b=0,r=i,l=1;for(const[a,c,e]of VI){const X=x+a,Y=y+c;if(X<0||Y<0||X>=nx||Y>=nz)continue;const j=Y*nx+X,s=(H[i]-H[j])/e;if(s>b){b=s;r=j;l=e}}R[i]=r;L[i]=l*dx;A[i]=dx*dx}
  for(let e=n-1;e>=0;e--){const i=O[e];if(R[i]!==i)A[R[i]]+=A[i]}
  for(let e=0;e<n;e++){const i=O[e];if(H[i]<=.2||R[i]===i)continue;const f=K*Math.pow(A[i],.46)/L[i]*duro[i],r=H[R[i]];H[i]=(H[i]+f*r)/(1+f)}
  for(let g=0;g<cade;g++)for(let i=nx+1;i<n-nx-1;i++){if(H[i]<=.2)continue;const x=i%nx;if(!x||x===nx-1)continue;let m=0,r=0,l=1;for(const[a,c,e]of VI){const j=i+c*nx+a,s=(H[i]-H[j])/(e*dx);if(s>m){m=s;r=j;l=e*dx}}const t=1.9+1.5*(duro[i]<.8?1:0)+.9*(((h2(i%nx>>2,(i/nx|0)>>2,3)&255)/255)-.5);if(m>t){const d=(m-t)*l*.32;H[i]-=d;H[r]+=d*.55}}}
 return H}
console.time('monti');let H8=campo(4),nx=NX/4,nz=NZ/4;const duro=(m,nx,nz)=>{const B=new Float32Array(nx*nz);for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const x=X0+(i+.5)*DX*m,z=Z0+(j+.5)*DX*m,d=coast(x)-z,pa=Math.exp(-Math.pow(Math.abs(x+4)/190,6));B[j*nx+i]=(.55+.9*cl(.5+fb(x*.008,z*.008,3,70)))*(z<-1130?1:lerp(ss(0,60,d)*.7+.3,ss(110,220,d),pa))}return B};
const piu=(H,m,nx,nz,a,f)=>{for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const k=j*nx+i;if(H[k]<4)continue;const x=X0+(i+.5)*DX*m,z=Z0+(j+.5)*DX*m,d=z<-1130?99:coast(x)-z,pa=z<-1130?0:Math.exp(-Math.pow(Math.abs(x+4)/180,6))*ss(190,110,d);H[k]+=a*(rid(x*f,z*f,3,90+m)-.45)*ss(9,48,H[k])*(1-pa*.55)}};
H8=scava(H8,nx,nz,8,.060,26,duro(4,nx,nz),2);let H4=su(H8,nx,nz);nx*=2;nz*=2;piu(H4,2,nx,nz,17,.021);H4=scava(H4,nx,nz,4,.030,14,duro(2,nx,nz),3);
let H=su(H4,nx,nz);nx*=2;nz*=2;piu(H,1,nx,nz,8,.055);H=scava(H,nx,nz,2,.016,6,duro(1,nx,nz),4);console.timeLog('monti','scavo');
/* il filo dell'acqua resta quello di coast(x) */
for(let j=0;j<NZ;j++)for(let i=0;i<NX;i++){const k=j*NX+i,x=X0+(i+.5)*DX,z=Z0+(j+.5)*DX;if(z<-1130)continue;const d=coast(x)-z;if(d<=0)H[k]=Math.max(-5,d*.5,iso(x,z));else if(Math.abs(x)<80&&d<34)H[k]=Math.min(H[k],1.32);else H[k]=Math.max(H[k],1.3*ss(0,2.6,d))}
{const q0=(x,z)=>{const u=(x-X0)/DX-.5,v=(z-Z0)/DX-.5,a=Math.floor(u),b=Math.floor(v),p=u-a,q=v-b,k=b*NX+a;return lerp(lerp(H[k],H[k+1],p),lerp(H[k+NX],H[k+NX+1],p),q)},LS=[];
 for(const C of STR){const P=[];for(let i=0;i<C.length-1;i++){const a=C[Math.max(0,i-1)],b=C[i],c=C[i+1],d=C[Math.min(C.length-1,i+2)],n=Math.max(2,Math.round(Math.hypot(c[0]-b[0],c[1]-b[1])/3));for(let k=0;k<n;k++){const t=k/n,t2=t*t,t3=t2*t,f=j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t2+(3*b[j]-a[j]-3*c[j]+d[j])*t3);P.push([f(0),f(1)])}}P.push(C[C.length-1]);
  let Y=P.map(p=>Math.max(1.5,q0(...p)));for(let g=0;g<60;g++)Y=Y.map((y,i)=>i&&i<Y.length-1?(Y[i-1]+2*y+Y[i+1])/4:y);LS.push(P.map((p,i)=>[+p[0].toFixed(2),+Y[i].toFixed(2),+p[1].toFixed(2)]))}
 LS.forEach((L,n)=>{const w=n===0?3.1:n===1?2.6:1.6;for(let j=0;j<NZ;j++)for(let i=0;i<NX;i++){const x=X0+(i+.5)*DX,z=Z0+(j+.5)*DX;if(x<-150||x>156||z<-116||z>12)continue;let b=1e9,y=0;for(let k=1;k<L.length;k++){const a=L[k-1],c=L[k],dx=c[0]-a[0],dz=c[2]-a[2],t=cl(((x-a[0])*dx+(z-a[2])*dz)/(dx*dx+dz*dz)),d=Math.hypot(x-a[0]-dx*t,z-a[2]-dz*t);if(d<b){b=d;y=lerp(a[1],c[1],t)}}
  const q=j*NX+i;if(b<w+5&&H[q]>.3){const k=1-ss(w,w+4.6,b);H[q]=lerp(H[q],y-.12,k)}}});fs.writeFileSync(OUT+'/strade.json',JSON.stringify(LS))}
fs.writeFileSync(OUT+'/quota.f32',Buffer.from(H.buffer));
/* neve: cade dappertutto, di piu' in alto e nelle conche riparate, scivola dai pendii ripidi e si ferma nei canaloni */
const Sn=new Float32Array(N),qs=(x,z)=>{const u=(x-X0)/DX-.5,v=(z-Z0)/DX-.5,a=cl(Math.floor(u),0,NX-2),b=cl(Math.floor(v),0,NZ-2),p=cl(u-a),q=cl(v-b),k=b*NX+a;return lerp(lerp(H[k],H[k+1],p),lerp(H[k+NX],H[k+NX+1],p),q)};
let H16=giu(giu(giu(H,NX,NZ),NX/2,NZ/2),NX/4,NZ/4);const m16=(i,j)=>{const nx=NX/8,x=(i-3.5)/8,y=(j-3.5)/8,a=cl(Math.floor(x),0,nx-2),b=cl(Math.floor(y),0,NZ/8-2),u=cl(x-a),v=cl(y-b),k=b*nx+a;return lerp(lerp(H16[k],H16[k+1],u),lerp(H16[k+nx],H16[k+nx+1],u),v)};
for(let j=0;j<NZ;j++)for(let i=0;i<NX;i++){const k=j*NX+i;if(H[k]<=.4)continue;const x=X0+i*DX,z=Z0+j*DX;if(H[k]<3.2&&z>-1130&&!(Math.abs(x)<84&&z<-62)&&(coast(x)-z<5||coast(x)-z<0))continue;const cv=cl((m16(i,j)-H[k])/9,-1,1.4);Sn[k]=(.95+.75*ss(40,420,H[k]))*(1+.55*cv)*(.8+.5*fb(x*.03,z*.03,3,120))}
const TV=1.30;for(let g=0;g<34;g++){const rev=g&1;for(let e=0;e<N;e++){const k=rev?N-1-e:e,x=k%NX;if(H[k]<=.4||x<1||x>NX-2||k<NX||k>=N-NX)continue;const a=H[k]+Sn[k];let m=0,r=0,l=1;for(const[p,q,w]of VI){const o=k+q*NX+p,s=(a-H[o]-Sn[o])/(w*DX);if(s>m){m=s;r=o;l=w*DX}}if(m>TV&&Sn[k]>0){const d=Math.min(Sn[k],(m-TV)*l*.42)*.6;Sn[k]-=d;if(H[r]>.4)Sn[r]+=d*.93}}}
console.timeLog('monti','neve');
/* carta: forma (roccia sotto, neve sopra), orizzonte verso il sole, neve, cavita', tinta della roccia */
const T=Buffer.alloc(N*6),SX=.695/Math.hypot(.695,.714),SZ=.714/Math.hypot(.695,.714),Hs=new Float32Array(N);for(let k=0;k<N;k++)Hs[k]=H[k]+Math.min(3.5,Sn[k]*1.1);
let H4b=giu(giu(H,NX,NZ),NX/2,NZ/2);const m4=(i,j)=>{const nx=NX/4,x=(i-1.5)/4,y=(j-1.5)/4,a=cl(Math.floor(x),0,nx-2),b=cl(Math.floor(y),0,NZ/4-2),u=cl(x-a),v=cl(y-b),k=b*nx+a;return lerp(lerp(H4b[k],H4b[k+1],u),lerp(H4b[k+nx],H4b[k+nx+1],u),v)};
for(let j=0;j<NZ;j++)for(let i=0;i<NX;i++){const k=j*NX+i,a=Math.max(0,i-1),b=Math.min(NX-1,i+1),c=Math.max(0,j-1),d=Math.min(NZ-1,j+1);const s=cl(Sn[k]/1.1),Q=s>.5?Hs:H;const gx=(Q[j*NX+b]-Q[j*NX+a])/((b-a)*DX),gz=(Q[d*NX+i]-Q[c*NX+i])/((d-c)*DX),l=1/Math.sqrt(1+gx*gx+gz*gz);
 let m=0;const x=X0+(i+.5)*DX,z=Z0+(j+.5)*DX,h=H[k]+1.5;if(H[k]>-1)for(let r=5;r<1500;r*=1.115){const X=x+SX*r,Z=z+SZ*r;if(X>2046||Z>298||z<-1130&&Z>-1130)break;const q=(qs(X,Z)-h)/r;if(q>m)m=q}
 const ca=cl(.62-(m4(i,j)-H[k])*.055-(m16(i,j)-H[k])*.012,.12,1),y=k*3;T[y]=Math.round((-gx*l*.5+.5)*255);T[y+1]=Math.round((-gz*l*.5+.5)*255);T[y+2]=Math.round(Math.atan(m)/1.5708*255);const o=N*3+y;T[o]=Math.round(cl(Sn[k]/1.6)*255);T[o+1]=Math.round(ca*255);T[o+2]=Math.round(cl(.5+.9*fb(x*.004,z*.011,4,140))*255)}
fs.writeFileSync(OUT+'/carta.rgb',T);console.timeLog('monti','carta');
/* maglia: triangoli rettangoli che si dividono dove l'errore, visto dal porto, si noterebbe (Evans e Townshend; RTIN) */
const TS=1024,GS=TS+1,gh=(tx,tz,x,y)=>H[Math.min(NZ-1,tz*TS+y)*NX+Math.min(NX-1,tx*TS+x)],V=[],I=[];
/* le quote stanno al centro del quadretto: vertice (i,j) -> x = X0+(i+.5)*2 */
const tol=(x,z,h)=>{if(z<-1130)return Math.max(5.5,(-z-1130)*0+5.5);const dx=Math.max(0,Math.abs(x)-150),dz=Math.max(0,-60-z),d=Math.hypot(dx,dz);return h<-.6?4:Math.max(.26,d*.0062)*(h<3?.7:1)};
for(const tx of[0,1]){const E=new Float32Array(GS*GS),tz=0,nt=TS*TS*2-2,np=nt-TS*TS,co=new Uint16Array(nt*4);
 for(let i=0;i<nt;i++){let id=i+2,ax=0,ay=0,bx=0,by=0,cx=0,cy=0;if(id&1)bx=by=cx=TS;else ax=ay=cy=TS;while((id>>=1)>1){const mx=ax+bx>>1,my=ay+by>>1;if(id&1){bx=ax;by=ay;ax=cx;ay=cy}else{ax=bx;ay=by;bx=cx;by=cy}cx=mx;cy=my}co.set([ax,ay,bx,by],i*4)}
 for(let i=nt-1;i>=0;i--){const ax=co[i*4],ay=co[i*4+1],bx=co[i*4+2],by=co[i*4+3],mx=ax+bx>>1,my=ay+by>>1,cx=mx+my-ay,cy=my+ax-mx,m=my*GS+mx,x=X0+(tx*TS+mx+.5)*DX,z=Z0+(my+.5)*DX,h=gh(tx,tz,mx,my);let e=Math.abs((gh(tx,tz,ax,ay)+gh(tx,tz,bx,by))/2-h)/tol(x,z,h);
  // la riva: dove il segno cambia si divide fino in fondo
  if(z>-1130&&Math.abs(x)<420){const u=gh(tx,tz,ax,ay)>0,w=gh(tx,tz,bx,by)>0;if(u!==w||(h>0)!==u)e=Math.max(e,Math.abs(ax-bx)+Math.abs(ay-by)>3?2:0)}
  // bordo comune fra i due quadri: stessa divisione da tutte e due le parti (si divide sempre fino a 16 m)
  if((mx===0||mx===TS)&&Math.abs(ax-bx)+Math.abs(ay-by)>(z<-1130?16:4))e=2;
  E[m]=Math.max(E[m],e);if(i<np){const l=(ay+cy>>1)*GS+(ax+cx>>1),r=(by+cy>>1)*GS+(bx+cx>>1);E[m]=Math.max(E[m],E[l],E[r])}}
 const id=new Map(),pt=(x,y)=>{const X=tx*TS+x,k=y*4096+X;let r=id.get(k);if(r===undefined){r=V.length/3;id.set(k,r);V.push(X0+(X+.5)*DX,gh(tx,tz,x,y),Z0+(y+.5)*DX)}return r},st=[[0,0,TS,TS,TS,0],[TS,TS,0,0,0,TS]];
 while(st.length){const[ax,ay,bx,by,cx,cy]=st.pop(),mx=ax+bx>>1,my=ay+by>>1;if(Math.abs(ax-cx)+Math.abs(ay-cy)>1&&E[my*GS+mx]>1)st.push([cx,cy,ax,ay,mx,my],[bx,by,cx,cy,mx,my]);else I.push(pt(ax,ay),pt(bx,by),pt(cx,cy))}}
const OC=[[0,9,-44],[-60,8,40],[60,8,40],[0,14,95],[-14,12,372],[14,40,372],[60,90,150],[-300,16,420],[300,16,420],[-900,25,760],[900,25,760],[-196,9,96],[120,16,40]],vv=new Uint8Array(V.length/3);
for(let i=0;i<vv.length;i++){const x=V[i*3],y=V[i*3+1]+4,z=V[i*3+2];if(z<-1130){vv[i]=1;continue}if(z<-1080)continue;for(const[a,b,c]of OC){const dx=a-x,dz=c-z,d=Math.hypot(dx,dz);let ok=1;for(let r=8;r<d-4;r+=Math.max(6,r*.03)){const X=x+dx*r/d,Z=z+dz*r/d;if(X<X0+4||X>-X0-4||Z>296)break;if(qs(X,Z)>y+(b-y)*r/d+1){ok=0;break}}if(ok){vv[i]=1;break}}}
{const J=[],W=[],m=new Int32Array(vv.length).fill(-1);for(let i=0;i<I.length;i+=3)if(vv[I[i]]|vv[I[i+1]]|vv[I[i+2]])for(let k=0;k<3;k++){const a=I[i+k];if(m[a]<0){m[a]=W.length/3;W.push(V[a*3],V[a*3+1],V[a*3+2])}J.push(m[a])}V.length=0;I.length=0;for(const x of W)V.push(x);for(const x of J)I.push(x)}
const hd=Buffer.alloc(8);hd.writeUInt32LE(V.length/3,0);hd.writeUInt32LE(I.length,4);fs.writeFileSync(OUT+'/maglia.bin',Buffer.concat([hd,Buffer.from(new Float32Array(V).buffer),Buffer.from(new Uint32Array(I).buffer)]));console.log('maglia',V.length/3,'vertici',I.length/3,'triangoli');console.timeEnd('monti');
