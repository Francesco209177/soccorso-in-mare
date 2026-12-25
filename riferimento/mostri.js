/* ───────── Mostri: murena, polpo, calamaro, kraken, razze, balene, creature strane ─────────
   Ogni animale e' una maglia sola su CATENE di nodi (posizione, gonfiore, orientamento) scritte ogni fotogramma in una piccola texture:
   lo shader appoggia la pelle sulla curva fra due nodi, e la stessa curva calcolata qui (rig.pos) da' punti deboli, colpi e aste piantate. */
const MOS=(()=>{
const TAU=Math.PI*2,{sin,cos,abs,min,max,exp,sqrt,PI,hypot,pow}=Math,V=()=>new T.Vector3(),X_=V(),Y_=V(),Z_=V(),a_=V(),b_=V(),c_=V(),d_=V(),e_=V(),q_=new T.Quaternion(),q2=new T.Quaternion(),q3=new T.Quaternion(),m_=new T.Matrix4(),m2=new T.Matrix4();
const ss=(a,b,x)=>{x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)},mx=(a,b,t)=>a+(b-a)*t,cl=(x,a=0,b=1)=>min(b,max(a,x));
/* rumore liscio nel tempo, da -1 a 1 */
const ru=(t,k)=>sin(t+k*1.7)*.5+sin(t*.61+k*4.1)*.3+sin(t*1.73+k*2.3)*.2;
/* tabella -> funzione liscia senza sbordi (cubica monotona): righe [u, a, b, c…] */
const tab=t=>{const n=t.length,c=t[0].length-1,M=[];for(let j=1;j<=c;j++){const s=[],m=[];for(let i=0;i<n-1;i++)s.push((t[i+1][j]-t[i][j])/(t[i+1][0]-t[i][0]));for(let i=0;i<n;i++)m.push(i===0?s[0]:i===n-1?s[n-2]:s[i-1]*s[i]<=0?0:2*s[i-1]*s[i]/(s[i-1]+s[i]));M.push(m)}
 return u=>{u=cl(u,t[0][0],t[n-1][0]);let i=0;while(i<n-2&&u>t[i+1][0])i++;const h=t[i+1][0]-t[i][0],f=(u-t[i][0])/h,f2=f*f,f3=f2*f,o=[];for(let j=1;j<=c;j++)o.push(t[i][j]*(2*f3-3*f2+1)+M[j-1][i]*h*(f3-2*f2+f)+t[i+1][j]*(3*f2-2*f3)+M[j-1][i+1]*h*(f3-f2));return o}};
const lin=(a,b,n,e=1)=>Array.from({length:n+1},(_,i)=>a+(b-a)*pow(i/n,e));
/* ── costruzione delle maglie. Posizioni a riposo (corpo dritto lungo z); K: nodo, mandibola, quota z del nodo; W: secondo nodo e peso (membrane fra due braccia) ── */
const nuova=()=>({p:[],u:[],k:[],w:[],g:[],i:[],nf:[],gr:1});
const vt=(b,x,y,z,u,v,k,j=0,zr=z,k2=0,w=0,g=b.gr)=>{b.p.push(x,y,z);b.u.push(u,v);b.k.push(k,j,zr,0);b.w.push(k2,w);b.g.push(g);return b.g.length-1};
const quad=(b,a,c,d,e,f)=>{f?b.i.push(a,d,c,c,d,e):b.i.push(a,c,d,c,e,d)};   // a c / d e
function finita(b){const n=b.g.length,N=new Float32Array(n*3),P=b.p,I=b.i,mp=new Map(),rep=new Int32Array(n);
 for(let i=0;i<n;i++){const k=b.g[i]+'|'+Math.round(P[i*3]*2e4)+'|'+Math.round(P[i*3+1]*2e4)+'|'+Math.round(P[i*3+2]*2e4);let r=mp.get(k);if(r===undefined)mp.set(k,r=i);rep[i]=r}
 for(let t=0;t<I.length;t+=3){const a=I[t]*3,c=I[t+1]*3,d=I[t+2]*3;a_.set(P[c]-P[a],P[c+1]-P[a+1],P[c+2]-P[a+2]);b_.set(P[d]-P[a],P[d+1]-P[a+1],P[d+2]-P[a+2]);a_.cross(b_);for(const q of[I[t],I[t+1],I[t+2]]){const r=rep[q]*3;N[r]+=a_.x;N[r+1]+=a_.y;N[r+2]+=a_.z}}
 for(let i=0;i<n;i++){const r=rep[i]*3;a_.set(N[r],N[r+1],N[r+2]).normalize();if(rep[i]===i)continue;N[i*3]=a_.x;N[i*3+1]=a_.y;N[i*3+2]=a_.z}
 for(let i=0;i<n;i++)if(rep[i]===i){a_.fromArray(N,i*3).normalize().toArray(N,i*3)}
 for(const[i,x,y,z]of b.nf){N[i*3]=x;N[i*3+1]=y;N[i*3+2]=z}
 const pos=new Float32Array(P);for(let i=0;i<n;i++)pos[i*3+2]-=b.k[i*4+2];
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('normal',new T.BufferAttribute(N,3));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(b.u),2));g.setAttribute('aK',new T.BufferAttribute(new Float32Array(b.k),4));g.setAttribute('aW',new T.BufferAttribute(new Float32Array(b.w),2));g.setIndex(n>65535?new T.BufferAttribute(new Uint32Array(I),1):new T.BufferAttribute(new Uint16Array(I),1));g.boundingSphere=new T.Sphere(V(),1e3);return g}
/* foglio dei pesci e dei cetacei */
const FO={c:[0,0,1,.6],p:[0,.615,1,.785],o:[.005,.8,.195,.99],b:[.205,.8,.395,.99],d:[.41,.81,.49,.98],a:[.505,.8,.995,.99]};
const uv=(R,u,v)=>[R[0]+(R[2]-R[0])*u,R[1]+(R[3]-R[1])*v];
/* anello del corpo: S(u) -> [alto, basso, mezza larghezza, quota del punto piu' largo 0..1, squadratura 1 tondo .6 quadrato] in frazioni di L; th 0 dorso, PI ventre */
const anello=(o,u,th,s)=>{const[yt,yb,w,ym=.5,e=1]=o.S(u),yc=yb+(yt-yb)*ym,c=cos(th),r=[s*w*pow(abs(sin(th)),e)*o.L,(c>0?yc+(yt-yc)*pow(c,e):yc-(yc-yb)*pow(-c,e))*o.L,o.zh-u*o.L];o.gonf?.(r,u,th,s);return r};
const thLab=(o,u)=>{const[yt,yb,,ym=.5,e=1]=o.S(u),yc=yb+(yt-yb)*ym,y=o.lab(u),d=y-yc,h=d>0?yt-yc:yc-yb;return Math.acos(cl((d>0?1:-1)*pow(min(1,abs(d)/max(h,1e-6)),1/e),-.999,.999))};
/* corpo a tubo, con bocca spaccata lungo la linea lab(u) fino all'angolo um: sotto gira con la mandibola, dentro c'e' palato, pavimento e gola */
function tubo(b,o){const{uu,na,nb,um=0,L,n,k0=0}=o,R=o.R||FO.c,kk=u=>k0+cl((1-u)*(n-1),0,n-1.001),df=o.df||.07;b.gr++;const g0=b.gr,g1=++b.gr;
 const tm=u=>o.lab?thLab(o,um?min(u,um):u):PI*.5;
 for(const s of[1,-1])for(const giu of[0,1]){const nj=giu?nb:na,I=[];uu.forEach((u,iu)=>{const t=tm(u),row=[];for(let j=0;j<=nj;j++){const th=giu?t+(PI-t)*j/nj:t*j/nj,p=anello(o,u,th,s);let J=0;if(um){const f=u<=um?1:1-ss(um,um+df,u);J=giu?f*(u<um?1:ss(0,.45,j/nj)):-.22*f*(u<um?1:ss(0,.45,1-j/nj))}const uf=o.uvf?.(u,th/PI),[a,c]=uv(R,uf?uf[0]:u,uf?uf[1]:th/PI);row.push(vt(b,p[0],p[1],p[2],a,c,kk(u),J,p[2],0,0,um&&giu&&u<um?g1:g0))}I.push(row)});
  for(let i=0;i<I.length-1;i++)for(let j=0;j<nj;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],s>0)}
 if(um){const B=o.Rb||FO.b,gola=um*(o.gola||.45),us=uu.filter(u=>u<=um).concat([um+gola*.4,um+gola*.75,um+gola]);for(const giu of[0,1]){b.gr++;const I=us.map(u=>{const uc=min(u,um),t=tm(uc),p=anello(o,uc,t,1),[yt,yb]=o.S(uc),yl=p[1],f=u>um?(u-um)/gola:0,h=(giu?yl-yb*L:yt*L-yl)*(giu?.62:.5)*(1-f*f)*ss(0,.25,u/um),w=p[0]*.97*(1-f*.9),z=o.zh-u*L,r=[];for(let j=0;j<=6;j++){const x=j/3-1,a=uv(B,(x*.5+.5),.04+.9*min(1,u/(um+gola)));r.push(vt(b,x*w,yl+(giu?-1:1)*h*sqrt(max(0,1-pow(abs(x),2.4))),z,a[0],a[1],kk(u),u<=um?(giu?1:-.22):(giu?1:-.22)*(1-f),z))}return r});
  for(let i=0;i<I.length-1;i++)for(let j=0;j<6;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],!giu)}
  if(o.lingua){b.gr++;const I=lin(.18,1,6).map(f=>{const u=um*f,t=tm(u),p=anello(o,u,t,1),yb=o.S(u)[1]*L,r=[];const ww=p[0]*.55*sqrt(max(0,1-pow(1-ss(0,.35,f-.15),2)));for(let j=0;j<=6;j++){const x=j/3-1,a=uv(B,.5+x*.2,.35+.3*f);r.push(vt(b,x*ww,mx(p[1],yb,.36)+(p[1]-yb)*.3*sqrt(max(0,1-x*x)),p[2],a[0],a[1],kk(u),1,p[2]))}return r});for(let i=0;i<I.length-1;i++)for(let j=0;j<6;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],0)}}
 return{kk,tm}}
/* denti lungo il labbro. d: {u0,u1,q quanti,h altezza (u,i),r raggio,dentro 0..1 quanto stanno all'interno,curva all'indietro, giu 1 mandibola} */
function denti(b,o,d){const kk=u=>(o.k0||0)+cl((1-u)*(o.n-1),0,o.n-1.001),R=o.Rd||FO.d,nl=d.lati||5;for(const s of[1,-1])for(let i=0;i<d.q;i++){b.gr++;const u=mx(d.u0,d.u1,(i+.5)/d.q),t=thLab(o,min(u,o.um)),p=anello(o,min(u,o.um),t,s),h=d.h(i/d.q,i)*o.L,r=(d.r||.2)*h,dir=d.giu?1:-1,x=p[0]*(1-(d.dentro||.1)),y=p[1]-dir*h*.18,z=p[2],J=d.giu?1:-.22,cu=(d.curva||.25)*h,R0=[];
  for(let q=0;q<3;q++){const f=[0,.55,1][q],rr=r*[1,.72,.06][q],row=[];for(let j=0;j<nl;j++){const a=j/nl*TAU,c=uv(R,j/nl,1-f);row.push(vt(b,x-s*cu*.35*f+cos(a)*rr,y+dir*h*1.18*f,z-cu*f*f+sin(a)*rr,c[0],c[1],kk(u),J,z))}R0.push(row)}
  for(let q=0;q<2;q++)for(let j=0;j<nl;j++){const k=(j+1)%nl;quad(b,R0[q][j],R0[q][k],R0[q+1][j],R0[q+1][k],dir>0?0:1)}}}
/* occhio: calotta di sfera con iride e pupilla nel foglio, e una palpebra carnosa intorno. e: {u,th,r,sp quanto sporge,dir [x,y,z],pal grossezza della palpebra} */
function occhi(b,o,e){const kk=e.k??((o.k0||0)+cl((1-e.u)*(o.n-1),0,o.n-1.001)),R=o.Ro||FO.o,r=e.r*o.L,ns=e.ns||12,nr=e.nr||5;for(const s of[1,-1]){b.gr++;const p=e.P?[e.P[0]*s,e.P[1],e.P[2]]:anello(o,e.u,e.th,s),zr=e.k===undefined?p[2]:0,D=a_.set((e.dir?.[0]??1)*s,e.dir?.[1]??.1,e.dir?.[2]??.15).normalize().clone(),U=V().set(0,1,0).addScaledVector(D,-D.y).normalize(),S=V().crossVectors(U,D),C=V().set(p[0],p[1],p[2]).addScaledVector(D,-r*(1-(e.sp??.35)));
  const I=[];for(let i=0;i<=nr;i++){const f=i/nr*PI*.52,row=[];for(let j=0;j<=ns;j++){const a=j/ns*TAU,q=C.clone().addScaledVector(D,cos(f)*r).addScaledVector(S,sin(f)*cos(a)*r).addScaledVector(U,sin(f)*sin(a)*r),t=uv(R,.5+.5*i/nr*cos(a)*s*-1,.5-.5*i/nr*sin(a));row.push(vt(b,q.x,q.y,q.z,t[0],t[1],kk,e.J||0,zr))}I.push(row)}
  for(let i=0;i<nr;i++)for(let j=0;j<ns;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],0);
  if(e.pal){b.gr++;const J=[],pr=[[.93,.36],[1.02,.44],[1.16,.36],[1.42+(e.largo||0),.02]];pr.forEach(([rr,hh],i)=>{const row=[];for(let j=0;j<=ns;j++){const a=j/ns*TAU,q=C.clone().addScaledVector(D,r*(hh*e.pal*2+(i<3?.18:-.1))).addScaledVector(S,cos(a)*rr*r*(1+(e.ovale||0))).addScaledVector(U,sin(a)*rr*r);const th=e.th/PI,t=e.tp?[e.tp[0]+.01*cos(a),e.tp[1]+.01*sin(a)]:uv(o.R||FO.c,e.u-cos(a)*s*rr*r/o.L*-s,cl(th-sin(a)*rr*r/o.L*(e.kv||6),0,1));row.push(vt(b,q.x,q.y,q.z,t[0],t[1],kk,e.J||0,zr))}J.push(row)});for(let i=0;i<pr.length-1;i++)for(let j=0;j<ns;j++)quad(b,J[i][j],J[i][j+1],J[i+1][j],J[i+1][j+1],0)}}}
/* cresta lungo il dorso (lato 1) o il ventre (lato -1): un foglio solo, visto dai due lati. h(f) altezza in frazioni di L */
function cresta(b,o,c){const kk=u=>(o.k0||0)+cl((1-u)*(o.n-1),0,o.n-1.001),R=c.R||FO.p,I=[];b.gr++;for(let i=0;i<=c.nu;i++){const f=i/c.nu,u=mx(c.u0,c.u1,f),S=o.S(u),y0=(c.lato>0?S[0]:S[1])*o.L-c.lato*.004*o.L,h=c.h(f)*o.L,row=[];for(let j=0;j<=c.nv;j++){const q=j/c.nv,un=cl(u+h/o.L*q*(c.pend||0),0,1),z=o.zh-(u+h/o.L*q*(c.pend||0))*o.L,t=uv(R,c.R?f:u,1-q*.98);row.push(vt(b,(c.onda||0)*o.L*q*sin(f*(c.fr||60)),y0+c.lato*h*q,z,t[0],t[1],kk(un),0,o.zh-un*o.L))}I.push(row)}
 for(let i=0;i<c.nu;i++)for(let j=0;j<c.nv;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],c.lato<0)}
/* pinna, pala della coda o ala su una catena sua: z lungo l'apertura, x lungo la corda, y spessore. a:{k0,n,len,av(f),ind(f) bordo davanti e dietro,sp(f) spessore,ns,nc,sg verso,R} */
function ala(b,a){const R=a.R||FO.a,I=[],nc=a.nc,g=++b.gr;for(let i=0;i<=a.ns;i++){const f=pow(i/a.ns,a.es||1),A=a.av(f),D=a.ind(f),sp=a.sp(f),row=[],k=a.k0+min(f*(a.n-1),a.n-1.001),z=f*a.len;for(let j=0;j<=nc*2;j++){const q=j<=nc?j/nc:2-j/nc,qq=.5-.5*cos(q*PI),lato=j<=nc?1:-1,th=2.6*sp*(sqrt(qq)*.6-qq*.42-qq*qq*.55+qq*qq*qq*.37)*(j===0||j===nc||j===2*nc?0:1),t=a.uv?a.uv(f,qq,lato):uv(R,f,qq);let y=lato*max(th,sp*.02)*(lato<0?a.sotto??1:1)+(a.arco?.(f,qq)||0);row.push(vt(b,mx(A,D,qq)*a.sg,y,z,t[0],t[1],k,0,z))}I.push(row)}
 for(let i=0;i<a.ns;i++)for(let j=0;j<nc*2;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],a.sg<0)}
/* ── lo scheletro ── */
class Rig{constructor(n,s){this.n=n;this.s=s;this.D=new Float32Array(n*8);this.p=Array.from({length:n},V);this.u=Array.from({length:n},()=>V().set(0,1,0));this.w=new Float32Array(n).fill(1);for(let i=0;i<n;i++)this.D[n*4+i*4+3]=1;const t=this.t=new T.DataTexture(this.D,n,2,T.RGBAFormat,T.FloatType);t.minFilter=t.magFilter=T.NearestFilter;t.needsUpdate=true}
 /* dai punti e dalle verticali agli orientamenti */
 telaio(k0,n){const D=this.D,N=this.n;for(let i=k0;i<k0+n;i++){const a=this.p[max(k0,i-1)],c=this.p[min(k0+n-1,i+1)];Z_.subVectors(c,a);if(Z_.lengthSq()<1e-12)Z_.set(0,0,1);Z_.normalize();X_.crossVectors(this.u[i],Z_);if(X_.lengthSq()<1e-6)X_.set(Z_.z,0,-Z_.x).addScalar(1e-4);X_.normalize();Y_.crossVectors(Z_,X_);q_.setFromRotationMatrix(m_.makeBasis(X_,Y_,Z_));const p=this.p[i];D[i*4]=p.x;D[i*4+1]=p.y;D[i*4+2]=p.z;D[i*4+3]=this.w[i];const j=(N+i)*4;D[j]=q_.x;D[j+1]=q_.y;D[j+2]=q_.z;D[j+3]=q_.w}}
 su(){this.t.needsUpdate=true}
 /* come nello shader: punto sulla curva al nodo k piu' lo scostamento o (metri gia' scalati) */
 pos(k,o,out,qo){const D=this.D,N=this.n,i=min(N-2,max(0,k|0)),f=k-i,a=i*4,c=(N+i)*4;q2.set(D[c],D[c+1],D[c+2],D[c+3]);q3.set(D[c+4],D[c+5],D[c+6],D[c+7]);if(q2.dot(q3)<0)q3.set(-q3.x,-q3.y,-q3.z,-q3.w);const l=hypot(D[a+4]-D[a],D[a+5]-D[a+1],D[a+6]-D[a+2]),f2=f*f,f3=f2*f,h1=2*f3-3*f2+1,h2=f3-2*f2+f,h3=3*f2-2*f3,h4=f3-f2,w=mx(D[a+3],D[a+7],f);
  d_.set(0,0,l).applyQuaternion(q2);e_.set(0,0,l).applyQuaternion(q3);const x=D[a]*h1+D[a+4]*h3+d_.x*h2+e_.x*h4,y=D[a+1]*h1+D[a+5]*h3+d_.y*h2+e_.y*h4,z=D[a+2]*h1+D[a+6]*h3+d_.z*h2+e_.z*h4;q2.set(mx(q2.x,q3.x,f),mx(q2.y,q3.y,f),mx(q2.z,q3.z,f),mx(q2.w,q3.w,f)).normalize();if(qo)qo.copy(q2);
  if(o)d_.set(o.x*w,o.y*w,o.z).applyQuaternion(q2);else d_.set(0,0,0);return out.set(x+d_.x,y+d_.y,z+d_.z)}}
/* ── materiale: pelle bagnata dal foglio (colore) e dal suo rilievo (rg normale, b ruvidita'), grana fine ripetuta, umore, lampo del colpo ── */
const GV=`uniform highp sampler2D mN;uniform float mS,mB;uniform vec2 mH;attribute vec4 aK;attribute vec2 aW;varying vec3 vO;
vec3 mRot(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
void mNodo(float k,vec3 o,vec3 n,out vec3 P,out vec3 M){int i=int(k);float f=k-float(i);vec4 A=texelFetch(mN,ivec2(i,0),0),B=texelFetch(mN,ivec2(i+1,0),0),q=texelFetch(mN,ivec2(i,1),0),r=texelFetch(mN,ivec2(i+1,1),0);if(dot(q,r)<0.)r=-r;float l=distance(A.xyz,B.xyz),g=f*f,h=g*f;vec3 a=mRot(q,vec3(0.,0.,l)),b=mRot(r,vec3(0.,0.,l));vec4 Q=normalize(mix(q,r,f));
 P=A.xyz*(2.*h-3.*g+1.)+a*(h-2.*g+f)+B.xyz*(3.*g-2.*h)+b*(h-g)+mRot(Q,vec3(o.xy*mix(A.w,B.w,f),o.z));M=mRot(Q,n);}
void mPosa(out vec3 P,out vec3 M){vec3 o=position,n=normal;if(aK.y!=0.){float a=mB*aK.y,c=cos(a),s=sin(a);vec2 d=vec2(o.y-mH.x,o.z+aK.z-mH.y);o.y=mH.x+d.x*c-d.y*s;o.z=mH.y+d.x*s+d.y*c-aK.z;n.yz=vec2(n.y*c-n.z*s,n.y*s+n.z*c);}
 mNodo(aK.x,o*mS,n,P,M);if(aW.y>0.){vec3 P2,M2;vec3 o2=vec3(-o.x,o.yz);mNodo(aW.x,o2*mS,n,P2,M2);P=mix(P,P2,aW.y);M=normalize(mix(M,M2,aW.y));}}
`;
let detT=null;const vuota=()=>{const t=new T.DataTexture(new Uint8Array([128,128,150,255]),1,1);t.needsUpdate=true;return t};
const TIN={'':[1,1,1,0,1],albino:[1.32,1.28,1.2,.9,.62],nero:[.62,.50,.47,.35,1.1],oro:[1.5,1.1,.45,.8,.8],grigio:[.82,.85,.88,.92,.9],verde:[.92,1.12,.46,.35,.62]};   // colore, quanto si spegne la tinta propria, contrasto
function pelle(rig,tx,o,opz){const t=TIN[opz.tin||'']||TIN[''],u={mN:{value:rig.t},mS:{value:rig.s},mB:{value:0},mH:{value:new T.Vector2(...(o.cer||[0,0]))},mI:{value:0},mC:{value:new T.Vector4(0,0,0,0)},mT:{value:new T.Vector3(t[0],t[1],t[2])},mD:{value:new T.Vector2(t[3],t[4])},mA:{value:opz.sotto?0:1},dT:{value:detT},mG:{value:new T.Vector3(...(o.grana||[18,9,.5]))},mU:{value:new T.Vector3(...(o.ira||[1,1,1]))},mR:{value:new T.Vector2(o.orlo||0,o.luce||0)}};
 const m=new T.MeshStandardMaterial({map:tx.c,normalMap:tx.n,roughness:o.ruv??1,metalness:0,side:T.DoubleSide,envMapIntensity:opz.sotto?.7:1.1});if(o.rilievo)m.normalScale.set(o.rilievo,o.rilievo);
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader=GV+s.vertexShader.replace('#include <beginnormal_vertex>','vec3 mP,objectNormal;mPosa(mP,objectNormal);').replace('#include <begin_vertex>','vec3 transformed=mP;vO=mP;');
  s.fragmentShader='uniform sampler2D dT;uniform float mI,mA;uniform vec4 mC;uniform vec3 mT,mG,mU;uniform vec2 mD,mR;varying vec3 vO;\n'+s.fragmentShader.replace('#include <map_fragment>',`vec4 mc=texture2D(map,vMapUv);vec4 mg=texture2D(dT,vMapUv*mG.xy);{float l=dot(mc.rgb,vec3(.3,.59,.11));vec3 c=mix(mc.rgb,vec3(pow(l,mD.y)),mD.x)*mT;c*=mix(vec3(1.),mU*(.75+.5*mc.a),mI);diffuseColor.rgb*=c*(.82+.36*mg.b);}`)
  .replace('#include <roughnessmap_fragment>','vec3 mn=texture2D(normalMap,vMapUv).rgb;float roughnessFactor=roughness*clamp(mn.b*(.8+.4*mg.b)*mix(1.,.62,mA),.05,1.);')
  .replace('#include <normal_fragment_maps>','{vec3 N=vec3(mn.xy*2.-1.,0.);N.xy*=normalScale*(1.+mI*.8);N.xy+=(mg.xy*2.-1.)*mG.z;N.z=sqrt(max(.05,1.-dot(N.xy,N.xy)));normal=normalize(tbn*N);vec3 mv=normalize(vViewPosition);float mq=dot(normal,mv);if(mq<.06)normal=normalize(normal+mv*(.06-mq));}')
  .replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\n{float d=distance(vO,mC.xyz);totalEmissiveRadiance+=mC.w*vec3(1.6,.55,.35)*exp(-d*d/max(1e-5,mR.y*mR.y));}').replace('#include <lights_fragment_end>','#include <lights_fragment_end>\n{float f=1.-abs(dot(normal,normalize(vViewPosition)));reflectedLight.indirectDiffuse*=1.+mR.x*7.*f*f*f;reflectedLight.directDiffuse*=1.+mR.x*2.*f*f;}')};
 m.customProgramCacheKey=()=>'mostro';m.mos=u;if(o.vetro){m.transparent=true;m.depthWrite=false;m.customProgramCacheKey=()=>'mostroV';const q=m.onBeforeCompile;m.onBeforeCompile=s=>{q(s);s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','{float f=1.-abs(dot(normal,normalize(vViewPosition)));diffuseColor.a=clamp(mix(mc.a-.25,1.,f*f*.85)*1.1,.10,.96);outgoingLight+=diffuseColor.rgb*(.05+mI*.5)*(.4+f)*vec3(.9,.55,1.);}\n#include <opaque_fragment>')}}let M=m;if(opz.sotto&&typeof sottoM==='function')M=sottoM(m)||m;return M}
/* fogli: mos_<nome>_c.webp colore (alfa: dove l'umore scurisce) e mos_<nome>_n.webp */
const TX={},img=async(f,srgb)=>{const t=await new T.TextureLoader().loadAsync(f);t.flipY=false;t.wrapS=t.wrapT=T.ClampToEdgeWrapping;t.anisotropy=mobile?2:6;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;if(srgb)t.colorSpace=T.SRGBColorSpace;return t};
const fogli=n=>TX[n]??=(async()=>{const o={};detT??=await img('mos_grana.webp').then(t=>{t.wrapS=t.wrapT=T.RepeatWrapping;return t}).catch(()=>vuota());
 [o.c,o.n]=await Promise.all([img('mos_'+n+'_c.webp',1),img('mos_'+n+'_n.webp')]).catch(e=>{console.warn('mostri:',n,e?.message||'manca');const c=new T.DataTexture(new Uint8Array([96,84,72,255]),1,1);c.colorSpace=T.SRGBColorSpace;c.needsUpdate=true;return[c,vuota()]});if(n==='kraken')for(const t of[o.c,o.n]){t.wrapS=T.RepeatWrapping;t.needsUpdate=true}TX[n].ok=o;return o})();
/* ── una bestia ── sp:{foglio,L,n nodi,geo(q)->maglia,cap catene per i colpi,nasce(b),anima(b,dt,st),deb punti deboli,…}; i numeri di sp sono a scala 1 */
const GEO={};
function nasce(nome,sp,opz={}){const s=opz.s||1,lod=opz.lod|0,rig=new Rig(sp.n,s),g=new T.Group(),geo=GEO[nome+lod]??=sp.geo(lod),tx=TX[sp.foglio||nome]?.ok||{c:vuota(),n:vuota()},mat=pelle(rig,tx,sp,opz),me=new T.Mesh(geo,mat),b={g,L:sp.L*s,s,rig,sp,mat:[mat],me,opz,t:Math.random()*50,ph:Math.random()*6,v:0,gi:0,su:0,bo:0,ir:0,mo:0,ar:0,con:0,lato:1,leg:[],lampo:0,U:mat.mos||mat.userData?.mos||null};
 me.boundingSphere=new T.Sphere(V(),(sp.raggio||sp.L*.75)*s);g.add(me);b.U=b.U||{};b.debole=(sp.deb||[]).map(d=>({n:d.n,k:d.k,r:d.r*s,_k:d.at[0],_o:V().set(d.at[1],d.at[2],d.at[3]).multiplyScalar(s)}));
 const inv=()=>{g.updateWorldMatrix(true,false);return m2.copy(g.matrixWorld).invert()};
 b.locale=(k,o,out)=>rig.pos(k,o,out);
 b.punto=(i,out=V())=>{const d=b.debole[i];g.updateWorldMatrix(true,false);return rig.pos(d._k,d._o,out).applyMatrix4(g.matrixWorld)};
 b.bocca=(out=V())=>{g.updateWorldMatrix(true,false);return rig.pos(sp.boc[0],a_.set(sp.boc[1],sp.boc[2],sp.boc[3]).multiplyScalar(s),out).applyMatrix4(g.matrixWorld)};
 if(sp.sof)b.soffio=(out=V())=>{g.updateWorldMatrix(true,false);return rig.pos(sp.sof[0],a_.set(sp.sof[1],sp.sof[2],sp.sof[3]).multiplyScalar(s),out).applyMatrix4(g.matrixWorld)};
 const O=V(),D=V(),o1=V(),d1=V(),C=V(),qm=new T.Quaternion();
 /* tronchi ellittici fra nodo e nodo, chiusi in cima da un ellissoide */
 const giro=f=>{for(const c of sp.cap)for(let i=0;i<c.n-1;i++){const k=c.k0+i;rig.pos(k+.5,c.xo?a_.set((c.xo[i]+c.xo[i+1])*.5*s,0,0):null,C,qm);const rx=(c.rx[i]+c.rx[i+1])*.5*s*rig.w[k],ry=(c.ry[i]+c.ry[i+1])*.5*s*rig.w[k],y=((c.yo?.[i]||0)+(c.yo?.[i+1]||0))*.5*s,h=rig.p[k].distanceTo(rig.p[k+1])*.5;q3.copy(qm).invert();f(c,i,rx+1e-4,ry+1e-4,y,h,k)}};
 b.raggio=(o,d,mxT=1e9)=>{const M=inv();O.copy(o).applyMatrix4(M);D.copy(d).transformDirection(M);let T0=mxT,ok=0;giro((c,i,rx,ry,y,h)=>{o1.copy(O).sub(C).applyQuaternion(q3);d1.copy(D).applyQuaternion(q3);o1.y-=y;const ax=d1.x/rx,ay=d1.y/ry,bx=o1.x/rx,by=o1.y/ry,A=ax*ax+ay*ay,B=ax*bx+ay*by,E=bx*bx+by*by-1;if(E<0&&abs(o1.z)<h){T0=0;ok=1;return}let q=B*B-A*E;if(A>1e-9&&q>0){const t=(-B-sqrt(q))/A;if(t>0&&t<T0&&abs(o1.z+d1.z*t)<h*1.06){T0=t;ok=1}}
   for(const e of[-1,1])if((e<0&&i===0)||(e>0&&i===c.n-2)){const rz=min(rx,ry)*.8,oz=(o1.z-e*h)/rz,dz=d1.z/rz,A2=A+dz*dz,B2=B+dz*oz,E2=E+oz*oz,q2_=B2*B2-A2*E2;if(q2_>0){const t=(-B2-sqrt(q2_))/A2;if(t>0&&t<T0){T0=t;ok=1}}}});
  let best=-1,bt=1e9;for(let i=0;i<b.debole.length;i++){const w=b.debole[i];rig.pos(w._k,w._o,C).sub(O);const t=C.dot(D);if(t<0||t>mxT)continue;const e2=C.lengthSq()-t*t;if(e2<w.r*w.r&&t-sqrt(w.r*w.r-e2)<(ok?T0+w.r*1.1:1e9)){const pun=t-w.k*.02*s;if(pun<bt){bt=pun;best=i}}}
  if(!ok){if(best<0)return null;const w=b.debole[best];rig.pos(w._k,w._o,C).sub(O);T0=max(0,C.dot(D))}
  return{t:T0,p:V().copy(d).multiplyScalar(T0).add(o),i:best}};
 b.vicino=p=>{const M=inv();O.copy(p).applyMatrix4(M);let r=1e9;giro((c,i,rx,ry,y,h)=>{o1.copy(O).sub(C).applyQuaternion(q3);o1.y-=y;const l=hypot(o1.x/rx,o1.y/ry),a=hypot(o1.x,o1.y),dd=l>1e-6?a*(1-1/l):-min(rx,ry),z=abs(o1.z)-h,e=z<=0?dd:dd<=0?z:hypot(z,dd);if(e<r)r=e});return r};
 b.colpo=(p,f=1)=>{b.con=min(1.4,b.con+.5+f*.6);b.lampo=min(1,.35+f*.6);O.copy(p).applyMatrix4(inv());b.lato=O.x>=0?1:-1;b.U.mC?.value.set(O.x,O.y,O.z,1);b.U.mR&&(b.U.mR.value.y=(sp.lampo||.05)*s);sp.colpo?.(b,O,f)};
 b.attacca=(obj,p)=>{O.copy(p).applyMatrix4(inv());let best=1e9,K=0;for(const c of sp.cap)for(let k=c.k0;k<c.k0+c.n-1.01;k+=.25){const e=rig.pos(k,null,C).distanceTo(O)-(c.rx[(k-c.k0)|0]+c.ry[(k-c.k0)|0])*.5*s;if(e<best){best=e;K=k}}
  g.attach(obj);rig.pos(K,null,C,qm);q3.copy(qm).invert();b.leg.push({obj,K,o:obj.position.clone().sub(C).applyQuaternion(q3),q:q3.clone().multiply(obj.quaternion),t:0})};
 b.stacca=obj=>{const i=b.leg.findIndex(x=>x.obj===obj);if(i>=0)b.leg.splice(i,1);(g.parent||g).attach(obj);if(!g.parent)g.remove(obj)};
 const S0={v:0,gira:0,su:0,bocca:0,ira:0,ferito:0,morto:0,aria:0};
 b.passo=(dt,st)=>{st={...S0,...st};dt=min(dt,.1);b.t+=dt;const e=k=>1-exp(-dt*k);b.v+=(st.v-b.v)*e(3);b.gi+=(st.gira-b.gi)*e(3.5);b.su+=(st.su-b.su)*e(3);b.bo+=(st.bocca-b.bo)*e(14);b.ir+=(st.ira-b.ir)*e(2.2);b.mo+=(st.morto-b.mo)*e(1.1);b.ar+=(st.aria-b.ar)*e(5);b.con*=exp(-dt*4.2);b.lampo*=exp(-dt*7);
  sp.anima(b,dt,st);if(b.U.mI){b.U.mI.value=b.ir*(1-b.mo);b.U.mC.value.w=b.lampo;b.U.mB.value=(sp.apre||.6)*cl(b.bo)}sp.dopo?.(b);
  rig.su();for(const l of b.leg){l.t+=dt;rig.pos(l.K,null,C,qm);l.obj.position.copy(l.o).applyQuaternion(qm).add(C);l.obj.quaternion.copy(qm).multiply(l.q)}return b};
 b.via=()=>{rig.t.dispose();for(const m of b.mat)m.dispose();g.removeFromParent()};
 sp.nasce?.(b);b.passo(1e-3,{});return b}
/* ── spina dorsale che nuota: angoli che corrono dalla testa alla coda, poi si sommano i passi. a:{k0,n,A0,A1 ampiezza testa/coda,nw onde lungo il corpo,f0,fv frequenza,vert,p,piega,rig parte rigida} ── */
function spina(b,dt,st,a){const s=b.s,R=b.rig,n=a.n,k0=a.k0||0,L=(a.L||b.sp.L)*s,seg=L/(n-1),vL=abs(b.v)/L,mo=b.mo,ar=b.ar;b.ph+=dt*TAU*min(a.fm||6,(a.f0||.3)+vL*(a.fv||1.1)+ar*4)*(1-mo*.85)*(1-.35*st.ferito);const am=(1-mo)*(1+.25*b.ir)*mx(a.q0||.45,1,ss(0,a.vp||1.1,vL)),t=b.t;
 const morto=mo*(.25+.12*sin(t*.5)),rol=(mo*(PI*.93+.16*sin(t*.43)))+(1-mo)*(-b.gi*(a.rollio??.35))+st.ferito*(1-mo)*.35*sin(t*1.3);
 c_.set(0,0,0);let mxx=0,my=0;for(let i=n-1;i>=0;i--){const u=1-i/(n-1),e=a.A0+(a.A1-a.A0)*pow(max(0,(u-(a.rig||0))/(1-(a.rig||0))),a.p||1.2),w=am*e*sin(b.ph-TAU*a.nw*u),bu=ss(a.rig||0,1,u),sb=ar*.75*sin(b.ph*1.1-u*2.2)*(u-.45)*2,co=b.con*b.lato*1.5*(u-.4);
  let ya=-b.gi*(a.piega??.8)*(bu-.35)*1.3+co+morto*sin(u*3+t*.4)+(a.vert?0:w+sb),pi=b.su*(a.piegaV??.35)*(bu-.4)*-1+(a.vert?w+sb:0)+mo*.12*sin(u*4+t*.33);a.extra?.(u,i);if(b._ex){ya+=b._ex[0];pi+=b._ex[1]}
  const cp=cos(pi);d_.set(sin(ya)*cp,-sin(pi),cos(ya)*cp);if(i<n-1)c_.addScaledVector(d_,-seg);const p=R.p[k0+i];p.copy(c_);mxx+=p.x;my+=p.y;R.u[k0+i].set(sin(rol)*cos(ya),cos(rol),-sin(rol)*sin(ya))}
 const mz=R.p[k0+(n>>1)].z+(n%2?0:-seg*.5);mxx/=n;my/=n;for(let i=0;i<n;i++){const p=R.p[k0+i];p.x-=mxx;p.y-=my;p.z-=mz}R.telaio(k0,n)}
/* pinna su catena: attaccata al nodo k con scarto o; D direzione, F su, in assi del corpo; piega(f) angolo di sbattuta lungo l'apertura (ritardo verso la punta) */
const Dp=V(),Up=V(),Cp=V(),qp=new T.Quaternion(),Ap=V();
function battePinna(b,c,k,o,D,U,len,ang,tor){const R=b.rig,s=b.s,n=c.n;R.pos(k,Ap.copy(o).multiplyScalar(s),Cp,qp);const seg=len*s/(n-1);for(let i=0;i<n;i++){const f=i/(n-1),a=ang(f),ca=cos(a),sa=sin(a);Dp.copy(D).multiplyScalar(ca).addScaledVector(U,sa);Up.copy(U).multiplyScalar(ca).addScaledVector(D,-sa);if(tor){const w=tor(f);Ap.crossVectors(Up,Dp);Up.multiplyScalar(cos(w)).addScaledVector(Ap,sin(w))}Dp.applyQuaternion(qp);R.p[c.k0+i].copy(Cp);Cp.addScaledVector(Dp,seg);R.u[c.k0+i].copy(Up.applyQuaternion(qp))}R.telaio(c.k0,n)}
const capDa=(o,n,k0=0)=>{const rx=[],ry=[],yo=[];for(let i=0;i<n;i++){const[yt,yb,w]=o.S(1-i/(n-1));rx.push(w*o.L*.95);ry.push((yt-yb)*.5*o.L*.95);yo.push((yt+yb)*.5*o.L)}return{k0,n,rx,ry,yo}};
/* punto debole o altro sul corpo: [nodo, x, y, z] da u e scarti in frazioni di L */
const sul=(o,u,x,y)=>[(o.k0||0)+cl((1-u)*(o.n-1),0,o.n-1.001),x*o.L,y*o.L,0];
const SP={};
const registra=(nome,sp)=>{SP[nome]=sp;BESTIE[nome]={L:sp.L,carica:()=>fogli(sp.foglio||nome),crea:opz=>nasce(nome,sp,opz)}};
return{V,X_,ss,mx,cl,ru,tab,lin,nuova,vt,quad,finita,FO,uv,anello,thLab,tubo,denti,occhi,cresta,ala,Rig,pelle,fogli,nasce,spina,battePinna,capDa,sul,registra,SP,TAU,TX,img}})();
/* ── murena (tinta grigio: grongo) ── */
{const{SP,V,ss,mx,cl,ru,tab,lin,nuova,tubo,denti,occhi,cresta,finita,spina,capDa,sul,registra,uv,FO,vt,quad,anello}=MOS,{sin,cos,PI,exp,pow,max,min,abs}=Math;
const o={L:1.2,zh:.6,n:26,um:.066,df:.05,gola:.6,
 S:tab([[0,.0015,-.0065,.0008,.5,1],[.003,.0065,-.0105,.0045,.5,.95],[.012,.0115,-.015,.0085,.48,.92],[.028,.0195,-.0195,.0125,.46,.9],[.045,.030,-.0235,.017,.44,.9],[.066,.041,-.028,.0215,.44,.92],[.10,.0505,-.0345,.0265,.45,.95],[.15,.052,-.040,.029,.47,1],[.25,.048,-.042,.029,.48,1],[.4,.043,-.040,.026,.5,1],[.6,.035,-.033,.0195,.5,1],[.8,.022,-.021,.0105,.5,1],[.93,.0095,-.0095,.0045,.5,1],[1,.0015,-.0015,.0008,.5,1]]),
 lab:tab([[0,-.0035],[.02,-.0045],[.045,-.0065],[.066,-.0095],[1,-.0095]])};
o.gonf=(r,u,th,s)=>{const g=(a,b,c,d)=>exp(-(((u-a)/b)**2)-(((th-c)/d)**2)),q=(g(.034,.011,1.12,.3)*.0035-g(.034,.006,1.2,.16)*.002+g(.07,.018,1.7,.5)*.003-g(.128,.006,1.75,.16)*.006)*o.L;r[0]+=s*q;r[1]+=q*.3};
const geo=l=>{const b=nuova(),k=l?.5:1;o.uu=[...lin(0,o.um,l?7:16,1.35),...lin(o.um,.16,l?3:9).slice(1),...lin(.16,1,l?16:46).slice(1)];tubo(b,{...o,na:l?4:9,nb:l?3:6});
 occhi(b,o,{u:.034,th:1.13,r:.0052,sp:.5,dir:[1,.22,.18],ns:l?7:14,nr:l?3:5,pal:l?0:.55,kv:7});
 cresta(b,o,{lato:1,u0:.085,u1:.995,nu:l?26:80,nv:l?1:3,pend:.55,h:f=>.028*ss(0,.14,f)*(1-.62*f)*(1+.05*sin(f*190))*(1-ss(.93,1,f)*.75),onda:l?0:.0016,fr:170});
 cresta(b,o,{lato:-1,u0:.47,u1:.995,nu:l?14:44,nv:l?1:2,pend:.55,h:f=>.013*ss(0,.12,f)*(1+.06*sin(f*120))*(1-ss(.9,1,f)*.6),onda:l?0:.0012,fr:100});
 if(!l){denti(b,o,{u0:.004,u1:.056,q:13,h:(f,i)=>.0058*(i%3===1?1.45:.9)*(1-.35*f),r:.13,curva:.55,dentro:.14});denti(b,o,{u0:.007,u1:.054,q:12,giu:1,h:(f,i)=>.0052*(i%3===0?1.5:.9)*(1-.35*f),r:.13,curva:.55,dentro:.16});
  /* narici a tubicino, davanti e sopra l'occhio */
  for(const s of[1,-1])for(const[u,th,h,r]of[[.0045,.95,.0062,.0012],[.036,.62,.0026,.0012]]){b.gr++;const p=anello(o,u,th,s),R=[];for(let i=0;i<4;i++){const f=[0,.6,1,.8][i],rr=[1.5,.9,1,.55][i]*r*o.L,row=[];for(let j=0;j<=7;j++){const a=j/7*PI*2,t=uv(FO.c,u+.01+.004*cos(a),.2+.05*f);row.push(vt(b,p[0]+s*h*o.L*.55*f+cos(a)*rr,p[1]+h*o.L*.8*f-r*o.L*.3,p[2]+h*o.L*.45*f+sin(a)*rr,t[0],i===3?t[1]:t[1],25*(1-u),-.22,p[2]))}R.push(row)}for(let i=0;i<3;i++)for(let j=0;j<7;j++)quad(b,R[i][j],R[i][j+1],R[i+1][j],R[i+1][j+1],0)}}
 return finita(b)};
registra('murena',{L:o.L,n:o.n,geo,foglio:'murena',cer:[-.0095*o.L,o.zh-o.um*o.L],apre:.72,grana:[26,5,.35],ira:[.8,.72,.66],orlo:.12,rilievo:1.1,cap:[capDa(o,o.n)],lampo:.05,
 boc:sul(o,.012,0,-.004),deb:[{n:'Occhio',k:2.6,r:.03,at:sul(o,.034,0,.013)},{n:'Cervello',k:3,r:.035,at:sul(o,.085,0,.02)},{n:'Branchie',k:2,r:.055,at:sul(o,.135,0,0)},{n:'Ventre',k:1.4,r:.075,at:sul(o,.36,0,-.02)}],
 anima(b,dt,st){/* respira a bocca socchiusa; fuori 0..1: sta nella tana e si affaccia; scatto: collo a S che si stende */
  const f=st.fuori,a=b._a??={n:o.n,A0:.1,A1:.95,nw:1.25,f0:.35,fv:.95,p:.75,q0:.5,vp:1.4,rig:.09,piega:1.25,piegaV:.5,extra:(u,i)=>{const e=b._ex??=[0,0],k=b._s||0;e[0]=k*(1.5*sin((u-.09)*17)*ss(.09,.16,u)*(1-ss(.42,.55,u)));e[1]=(b._t||0)*.5*ss(.1,.2,u)*(1-ss(.2,.5,u))}};
  b._s=(b._s||0)+((st.scatto!==undefined?st.scatto:b.ir*(1-min(1,b.bo*1.6))*.45*(1-ss(.6,2,b.v)))-(b._s||0))*(1-exp(-dt*(st.bocca>.6?16:3)));b._t=ru(b.t*.6,1)*.35*(1-ss(.3,1.5,b.v));
  const re=(.5+.5*sin(b.t*1.9))*.2*(1-b.mo)+b.mo*.3,bo=b.bo;b.bo=max(bo,re+b.ir*.12);spina(b,dt,st,a);b._re=bo;
  /* nella tana: la coda resta indietro e in basso, esce solo la testa. fuori=0 tutta dentro, 1 tutta fuori */
  if(f!==undefined&&f<1){const z=(1-f)*b.L*.8;for(let i=0;i<o.n;i++){b.rig.p[i].z-=z;const q=1-i/(o.n-1);b.rig.p[i].x*=1-.7*ss(f*.6,f*.6+.2,q)}b.rig.telaio(0,o.n)}},dopo(b){b.bo=b._re}});}
/* ── cefalopodi: mantello su una catena (nodo 0 alla corona delle braccia, l'ultimo in punta), otto braccia e gli eventuali tentacoli ognuno sulla sua ── */
const CEFA=(()=>{const{Rig,ss,mx,cl,ru,tab,lin,nuova,tubo,occhi,finita,uv,vt,quad,anello,registra,TAU,ala,battePinna}=MOS,{sin,cos,PI,exp,pow,max,min,abs,sqrt,hypot}=Math,V=()=>new T.Vector3();
const F={br:[0,.004,1,.296],ma:[.004,.31,.616,.99],oc:[.635,.325,.795,.495],ve:[.82,.33,.98,.49],me:[.635,.525,.985,.745],mi:[.635,.76,.985,.985]};
/* ventosa: orlo in rilievo e fondo a coppa, girata verso -y del braccio (o all'esterno del piano dato da a) */
function ventosa(b,x,y,z,r,k,ns,alta=.55,ang=0,sem=0){b.gr++;const R=[],ca=cos(ang),sa=sin(ang);for(let i=0;i<(sem?2:3);i++){const rr=[.72,1,.62][i]*r,h=[0,alta,alta*.72][i]*r,q=[.5,.42,.27][i],row=[];for(let j=0;j<=ns;j++){const a=j/ns*TAU,t=uv(F.ve,.5+cos(a)*q,.5+sin(a)*q),lx=cos(a)*rr,ly=-h;row.push(vt(b,x+lx*ca-ly*sa,y+lx*sa+ly*ca,z+sin(a)*rr,t[0],t[1],k,0,z))}R.push(row)}
 const h=-alta*.1*r,c=uv(F.ve,.5,.5),m=vt(b,x-h*sa,y+h*ca,z,c[0],c[1],k,0,z),N=R.length-1;for(let i=0;i<N;i++)for(let j=0;j<ns;j++)quad(b,R[i][j],R[i][j+1],R[i+1][j],R[i+1][j+1],1);for(let j=0;j<ns;j++)b.i.push(R[N][j],m,R[N][j+1])}
/* braccio: a:{k0,n,len,r(t),ns,nt,piat schiacciatura,ven:{da,a,f raggio della ventosa sul raggio,passo,ns},Rb riquadro} */
function braccio(b,a){b.gr++;const I=[],Rb=a.Rb||F.br;for(let i=0;i<=a.nt;i++){const t=pow(i/a.nt,a.ee||1.05),r=a.r(t),z=t*a.len,k=a.k0+min(t*(a.n-1),a.n-1.001),row=[];for(let j=0;j<=a.ns;j++){const g=j/a.ns*TAU,c=cos(g),q=abs(g-PI),x=sin(g)*r*(a.lar?a.lar(t):1),y=c*r*(c<0?(a.piat||.82):1),e=uv(Rb,t*(a.rip||1),1-q/PI);row.push(vt(b,-x,y,z,e[0],e[1],k,0,z))}I.push(row)}
 for(let i=0;i<a.nt;i++)for(let j=0;j<a.ns;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],1);
 const v=a.ven;if(v){let s=v.da*a.len,l=1;while(s<v.a*a.len){const t=s/a.len,r=a.r(t),rv=max(v.f(t)*r,v.min||0);const w=a.lar?a.lar(t):1;ventosa(b,l*r*.40*w,-r*(a.piat||.82)*.90,s,rv,a.k0+min(t*(a.n-1),a.n-1.001),v.ns,v.alta,l*.3,v.sem);l=-l;s+=rv*v.passo}}}
/* membrana fra il braccio i e il seguente: ogni vertice sta a meta' strada fra due catene */
function membrana(b,a,i,tm,nw,nl){const k0=q=>a.k0+q%8*a.n,j2=(i+1)%8;for(const giu of[0,1]){b.gr++;const I=[];for(let j=0;j<=nl;j++){const row=[];for(let w=0;w<=nw;w++){const f=w/nw,t=j/nl*tm*(1-.42*sin(f*PI)),r=a.r(t),z=t*a.len,e=uv(giu?F.mi:F.me,f,j/nl),kk=min(t*(a.n-1),a.n-1.001);const q=vt(b,r*.72,-r*.30-(giu?.0022*a.len:0),z,e[0],e[1],k0(i)+kk,0,z,k0(j2)+kk,f);b.nf.push([q,0,giu?-1:1,0]);row.push(q)}I.push(row)}for(let j=0;j<nl;j++)for(let w=0;w<nw;w++)quad(b,I[j][w],I[j][w+1],I[j+1][w],I[j+1][w+1],!giu)}}
const X=V(),Y=V(),Z=V(),C=V(),A=V(),B=V(),D=V(),E=V(),Pa=V(),Ua=V(),Ta=V(),Q=new T.Quaternion(),Q1=new T.Quaternion(),M1=new T.Matrix4(),AX=V().set(1,0,0),AY=V().set(0,1,0);
/* moto comune. c:{n nodi del mantello,LM lungo il mantello,rc raggio della corona,br:[{k0,n,len,az,tent}],siede,cor quota della corona nel nuoto} */
function anima(b,dt,st,c){const s=b.s,R=b.rig,t=b.t,mo=b.mo,pr=cl(st.presa||0),e=k=>1-exp(-dt*k);b._pr=(b._pr||0)+(pr-(b._pr||0))*e(4);
 const seg0=c.siede?1-ss(.18,.8,abs(b.v)+(st.nuota?1:0)):0;b._se=(b._se??seg0)+(seg0*(1-mo)*(1-b.ar)*(1-ss(0,.3,b._pr))*(1-ss(.45,.8,b.ir)*.0)-(b._se??seg0))*e(2.6);const se=b._se;
 const at=max(ss(0,.25,b._pr),c.siede?0:ss(.45,.8,b.ir)*(1-mo));b._at=(b._at||0)+(at-(b._at||0))*e(2.4);const fl=max(b._at,se);
 /* getto: stretta rapida, ripresa lenta */
 b.ph+=dt*(1-mo)*(.32+min(1.6,abs(b.v)*.35/s**.5)+b.ar*1.2);const fp=b.ph%1,ge=ss(0,.16,fp)*(1-ss(.24,.95,fp)),gk=(1-se)*(1-mo)*(.35+.65*ss(.1,1.5,abs(b.v))),resp=sin(t*1.5)*.5+.5;
 Q.setFromAxisAngle(AY,PI*fl+(b.gi*-.5)*(1-se));Q1.setFromAxisAngle(AX,-.62*se*(1-(st.piatto||0)*.6)+b.su*-.3*(1-se)*(1-2*fl)-(c.pendola||.0));Q.multiply(Q1);if(mo>.01){Q1.setFromAxisAngle(Z.set(0,0,1),mo*(2.4+.2*sin(t*.4)));Q.multiply(Q1)}if(b.con>.01){Q1.setFromAxisAngle(AY,b.con*b.lato*.35);Q.multiply(Q1)}
 X.set(1,0,0).applyQuaternion(Q);Y.set(0,1,0).applyQuaternion(Q);Z.set(0,0,1).applyQuaternion(Q);
 const yg=-c.alt*s;C.set(0,0,0).addScaledVector(Z,-c.cor*s*(1-2*fl*.5)*(1-se)).setY(mx(C.y,yg+c.rc*s*1.25+(st.piatto?0:.02*s*resp),se));
 /* mantello: respira, si stringe col getto, molleggia */
 const sg=c.LM*s/(c.n-1);D.copy(Z);A.copy(C);for(let i=0;i<c.n;i++){const f=i/(c.n-1);R.p[i].copy(A);R.u[i].copy(Y);B.copy(Z).addScaledVector(X,(ru(t*.8,2)*.10*(1-mo)+b.con*b.lato*.5)*f).addScaledVector(Y,(ru(t*.7,5)*.08-.24*se*f-mo*.35*f)).normalize();A.addScaledVector(B,sg);R.w[i]=1+(f>.3?1:0)*(.045*(resp-.5)*(1+se)-.2*ge*gk*ss(.3,.6,f)+.10*(1-ge)*gk*ss(.3,.6,f))-mo*.12*ss(.3,.7,f)-b.con*.10}
 R.telaio(0,c.n);
 M1.copy(b.g.matrixWorld);b.g.updateWorldMatrix(true,false);const M0=b._M??=b.g.matrixWorld.clone();M1.copy(b.g.matrixWorld).invert().multiply(M0);M0.copy(b.g.matrixWorld);
 const te=b._T??=V(),ha=!!st.preda&&b._pr>.01;if(ha){(b._I??=new T.Matrix4()).copy(b.g.matrixWorld).invert();te.copy(st.preda).applyMatrix4(b._I)}
 const wS=se,wP=(ha?ss(.3,.95,b._pr):0)*(1-se),wA=b._at*(1-se)*(1-wP),wN=max(0,1-wS-wP-wA),op=.12+.5*(1-ge)*gk*.7+mo*.5+(1-gk)*.35*(1-mo);
 c.br.forEach((a,ia)=>{const n=a.n,L=a.len*s,sg=L/(n-1),ca=cos(a.az),sa=sin(a.az),q=ia*1.37,te_=a.tent?1:0,al=c.siede?(ia+.5)/8*TAU:0;
  E.copy(X).multiplyScalar(ca).addScaledVector(Y,sa);Ta.copy(X).multiplyScalar(-sa).addScaledVector(Y,ca);const base=R.p[a.k0];base.copy(C).addScaledVector(E,(a.rb||c.rc*.72)*s).addScaledVector(Z,(c.rad||.02)*c.LM*s);
  R.u[a.k0].copy(E);
  /* pose: N nuoto, A aperte verso chi le guarda, S posate sul fondo, P avvinghiate */
  const N_=a._N??=V(),A_=a._A??=V(),S_=a._S??=V(),P_=a._P??=V();N_.copy(base);A_.copy(base);S_.copy(base);
  const az0=Math.atan2(E.x,E.z),posa=az0+(a._d??=(sin(q*7)*.22));let hd=posa;
  let dP=0;if(wP>.001){P_.copy(te).sub(base);dP=P_.length()||1e-3}
  for(let j=1;j<n;j++){const f=j/(n-1),p=R.p[a.k0+j],u=R.u[a.k0+j];Pa.set(0,0,0);Ua.set(0,0,0);
   if(wN>.001){const amp=te_?.25:.34,ph=op*(1-f*.9)*(te_?.5:1)+amp*f*sin(t*(1.1+b.v*.25)+q-f*4.2)*(.35+.65*(1-ge*gk))+mo*.5*f*sin(q)+b.ar*.7*f*sin(t*9+q*2-f*4),ps=amp*f*sin(t*.9+q*1.9-f*3.6)*.9+b.ar*.6*f*sin(t*8+q)-b.gi*.5*f*ca;const cf=cos(ph),sf=sin(ph);D.copy(Z).multiplyScalar(-cf).addScaledVector(E,sf*cos(ps)).addScaledVector(Ta,sin(ps));N_.addScaledVector(D,sg);Pa.addScaledVector(N_,wN);Ua.addScaledVector(E,wN*cf).addScaledVector(Z,wN*sf)}
   if(wA>.001){const ph=te_?.10+.12*sin(t*1.7+q)-.1*f:mx(.35,1.25,pow(f,.7))*(1+.12*sin(t*1.3+q))+1.3*pow(f,3)*(1+.5*sin(t*1.1+q*2)),ps=.3*f*sin(t*1.2+q*1.9-f*3);const cf=cos(ph),sf=sin(ph);D.copy(Z).multiplyScalar(-cf).addScaledVector(E,sf*cos(ps)).addScaledVector(Ta,sin(ps));A_.addScaledVector(D,sg);Pa.addScaledVector(A_,wA);Ua.addScaledVector(E,wA*cf).addScaledVector(Z,wA*sf)}
   if(wS>.001){/* scende sul fondo, serpeggia, si arriccia in punta */const ric=a._r??=(ia%2?1:-1),lib=.5+.5*sin(t*.23+q*3),g=pow(f,1.6);hd+=(.30*sin(f*5.2+q+t*.16)+.09*sin(f*9-t*.5+q))*(1-f*.4)+ric*(1.05*ss(.62,1,f)*(.55+.45*lib));const giu=ss(0,.22,f);S_.x+=sin(hd)*sg*mx(.62,1,giu);S_.z+=cos(hd)*sg*mx(.62,1,giu);const r=c.rag(f)*s*.80,on=max(0,sin(f*7.5+q*2-t*.35))*c.rag(0)*s*.9*ss(.15,.4,f)*(1-f)*lib;S_.y=mx(base.y,yg+r+on,ss(0,.30,f))+ss(.8,1,f)*lib*c.rag(0)*s*.7;Pa.addScaledVector(S_,wS);Ua.y+=wS;Ua.addScaledVector(E,wS*.35*(1-giu));Ua.x+=wS*sin(hd)*.0}
   if(wP>.001){const rp=min(st.rp||.24,L*.16)*(1+.22*(ia%3)),dd=max(.02,dP-rp),sl=f*L;D.copy(P_).multiplyScalar(1/dP);if(sl<dd){const h=sl/dd;B.copy(base).addScaledVector(D,sl).addScaledVector(E,sin(h*PI)*dd*.22);Pa.addScaledVector(B,wP);Ua.addScaledVector(E,wP)}
    else{const an=(sl-dd)/rp*(1+.04*sin(t*2+q)),e1=B.copy(D).multiplyScalar(-1);A.copy(Ta).multiplyScalar(ia%2?1:-1).addScaledVector(D,-Ta.dot(D)*(ia%2?1:-1)).normalize();A.addScaledVector(X_c.crossVectors(D,A),.0);Pa.addScaledVector(te,wP).addScaledVector(e1,wP*rp*cos(an)).addScaledVector(A,wP*rp*sin(an)).addScaledVector(X_c,wP*rp*(.10*an-.3)*(ia%4<2?1:-1));Ua.addScaledVector(e1,wP*cos(an)).addScaledVector(A,wP*sin(an))}}
   p._o??=V();const o=p._o;if(b._via){o.applyMatrix4(M1);B.copy(o).sub(Pa);const mxl=L*.22*f,l=B.length();if(l>mxl)B.multiplyScalar(mxl/l);Pa.addScaledVector(B,exp(-dt*mx(26,4.5,f)))}
   p.copy(Pa);u.copy(Ua).normalize();
   const q0=R.p[a.k0+j-1];B.copy(p).sub(q0);const l=B.length()||1e-6;p.copy(q0).addScaledVector(B,sg/l*(1-.08*b.con));if(se>.5&&p.y<yg+c.rag(f)*s*.7)p.y=yg+c.rag(f)*s*.7;o.copy(p)}
  R.telaio(a.k0,n)});b._via=1;
 c.poi?.(b,dt,st,{Z,X,Y,fl,ge})}
const X_c=V();
/* tubo del sifone, becco e fondo della corona */
function corredo(b,o,c){/* o: corpo; */b.gr++;const r=c.rc*.8,I=[];for(let i=0;i<=3;i++){const f=i/3,row=[];for(let j=0;j<=12;j++){const a=j/12*TAU,t=uv(F.mi,.5+.48*(1-f)*cos(a),.5+.48*(1-f)*sin(a)*.9);row.push(vt(b,cos(a)*r*(1-f),sin(a)*r*(1-f),-c.LM*.02+c.LM*.05*(f<.7?1:.4)*sin(f*2.6),t[0],t[1],0,0,0))}I.push(row)}for(let i=0;i<3;i++)for(let j=0;j<12;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],1);
 for(const g of[1,-1]){b.gr++;const R=[];for(let i=0;i<=4;i++){const f=i/4,row=[],rr=r*.34*(1-f*.94)*(g>0?1:.85);for(let j=0;j<=6;j++){const a=j/6*PI,t=uv(F.oc,.03+.02*f,.03);row.push(vt(b,cos(a)*rr,g*sin(a)*rr*.8+g*r*.04-g*r*.34*f*f*.9,-r*.55*sin(f*1.5)+r*.1,t[0],t[1],0,0,0))}R.push(row)}for(let i=0;i<4;i++)for(let j=0;j<6;j++)quad(b,R[i][j],R[i][j+1],R[i+1][j],R[i+1][j+1],g<0)}
 if(c.sif){const{u,x,y,l,r:rs}=c.sif,k=(1-u)*(o.n-1),z0=o.zh-u*o.L;b.gr++;const J=[];for(let i=0;i<=6;i++){const f=i/5,row=[],g=min(f,1),rr=rs*(1.5-.75*g)*(i===6?.6:1),px=x+(x?.55*Math.sign(x):0)*l*g*g,py=y-l*.35*g,pz=z0-l*g*.85+(i===6?l*.1:0);for(let j=0;j<=8;j++){const a=j/8*TAU,t=uv(F.ma,.62+.1*f,.8+.1*cos(a));row.push(vt(b,px+cos(a)*rr,py+sin(a)*rr,pz,t[0],t[1],k,0,z0))}J.push(row)}for(let i=0;i<6;i++)for(let j=0;j<8;j++)quad(b,J[i][j],J[i][j+1],J[i+1][j],J[i+1][j+1],1)}}
const capB=(a,rag,m)=>({k0:a.k0,n:a.n,rx:Array.from({length:a.n},(_,i)=>rag(i/(a.n-1))*(m||1.1)),ry:Array.from({length:a.n},(_,i)=>rag(i/(a.n-1))*(m||1.1))});
return{F,ventosa,braccio,membrana,anima,corredo,capB}})();
/* ── polpo (tinta nero: il gigante) ── */
{const{ss,mx,cl,ru,tab,lin,nuova,tubo,occhi,finita,registra,TAU,capDa}=MOS,{sin,cos,PI,exp,pow,max,min}=Math;
const LM=.25,La=.76,NA=14,NM=7,rag=t=>.0275*pow(1-t,1.05)+.0012,o={L:LM,zh:LM,n:NM,k0:0,R:CEFA.F.ma,Ro:CEFA.F.oc,
 S:tab([[0,.012,-.03,.01,.5,1],[.02,.09,-.12,.10,.5,1],[.07,.17,-.21,.19,.5,1],[.16,.25,-.30,.275,.47,1],[.30,.305,-.345,.335,.46,1],[.43,.29,-.31,.325,.47,1],[.54,.235,-.235,.265,.5,1],[.62,.205,-.19,.225,.5,1],[.72,.215,-.18,.225,.5,1],[.85,.20,-.185,.215,.5,1],[1,.175,-.175,.185,.5,1]])};
o.gonf=(r,u,th,s)=>{const g=exp(-(((u-.735)/.075)**2)-(((th-.80)/.42)**2)),n=exp(-(((u-.735)/.05)**2)-(((th)/.35)**2));r[0]+=s*g*.085*LM;r[1]+=(g*.095-n*.03)*LM};
const br=Array.from({length:8},(_,i)=>({k0:NM+i*NA,n:NA,len:La*(1-.05*(i%3)),az:(i+.5)/8*TAU}));
const corpo={n:NM,LM,rc:.045,br,siede:1,cor:.10,alt:.10,rag,poi(b,dt,st){if(st.inchiostro&&!b._in)b.inchiostro();b._in=st.inchiostro}};
const geo=l=>{const b=nuova();o.uu=l?lin(0,1,12,1.1):[...lin(0,.12,5,1.5),...lin(.12,1,24).slice(1)];tubo(b,{...o,na:l?4:9,nb:l?4:9});
 occhi(b,o,{u:.735,th:.80,r:.052,sp:.42,dir:[1,.42,.0],ns:l?8:16,nr:l?3:6,pal:l?.0:.62,ovale:.10,kv:.6,largo:.2});
 CEFA.corredo(b,o,{rc:.045,LM,sif:{u:.60,x:.035,y:-.03,l:.05,r:.0095}});
 br.forEach((a,i)=>{CEFA.braccio(b,{...a,r:rag,ns:l?5:8,nt:l?11:26,ven:l?0:{da:.045,a:.70,f:t=>.42,passo:1.66,ns:6,min:.0016}});CEFA.membrana(b,{...a,k0:NM,r:rag,len:La},i,.27,l?2:4,l?2:5)});
 return finita(b)};
registra('polpo',{L:1,n:NM+8*NA,geo,raggio:1.05,grana:[9,9,.6],ira:[.62,.36,.30],orlo:.22,rilievo:1.15,lampo:.045,cap:[capDa(o,NM),...br.map(a=>CEFA.capB(a,rag))],
 boc:[0,0,0,-.01],deb:[{n:'Occhio',k:2.6,r:.028,at:[(1-.735)*(NM-1),.06,.052,0]},{n:'Cervello',k:3,r:.03,at:[(1-.70)*(NM-1),0,.03,0]},{n:'Manto',k:1.4,r:.085,at:[(1-.32)*(NM-1),0,0,0]}],
 nasce(b){b.alt=corpo.alt*b.s;b.inchiostro=()=>{if(typeof FON==='undefined')return;const p=b.rig.pos(2.2,null,new T.Vector3()).applyMatrix4(b.g.matrixWorld);FON.inchiostro?.(p,b.s)};for(const a of br)delete a._d},
 anima(b,dt,st){const c=b._c??={...corpo,br:br.map(a=>({...a}))};CEFA.anima(b,dt,st,c)}});}
/* ── calamaro gigante (Architeuthis) ── */
{const{ss,mx,cl,ru,tab,lin,nuova,tubo,occhi,finita,registra,TAU,capDa,ala,battePinna}=MOS,{sin,cos,PI,exp,pow,max,min}=Math;
const LM=3.05,La=3.0,NA=13,NT=20,NM=9,rag=t=>(.088*pow(1-t,.85)+.007)*(.62+.38*ss(0,.07,t)),rat=t=>(.040-.012*ss(0,.5,t))*(1-ss(.8,.86,t))+ss(.8,.86,t)*(.030+.052*sin(PI*cl((t-.80)/.20))),o={L:LM,zh:LM,n:NM,k0:0,R:CEFA.F.ma,Ro:CEFA.F.oc,
 S:tab([[0,.002,-.002,.002,.5,1],[.03,.016,-.016,.017,.5,1],[.12,.042,-.043,.045,.5,1],[.28,.068,-.070,.073,.5,1],[.48,.080,-.082,.086,.5,1],[.66,.080,-.083,.086,.5,1],[.752,.078,-.082,.084,.5,1],[.762,.070,-.074,.076,.5,1],[.768,.045,-.050,.050,.5,1],[.81,.047,-.050,.052,.5,1],[.875,.054,-.055,.060,.5,1],[.94,.055,-.056,.059,.5,1],[.985,.052,-.052,.055,.5,1],[1,.040,-.040,.042,.5,1]])};
o.gonf=(r,u,th,s)=>{const g=exp(-(((u-.872)/.036)**2)-(((th-1.45)/.55)**2));r[0]+=s*g*.012*LM};
const K0=NM,KT=K0+8*NA,KF=KT+2*NT,br=[...Array.from({length:8},(_,i)=>({k0:K0+i*NA,n:NA,len:La*(1-.08*(i%2)),az:(i+.5)/8*TAU})),...[0,1].map(i=>({k0:KT+i*NT,n:NT,len:6.95,az:i?PI+.62:-.62,tent:1,rb:.07}))];
const ali=[0,1].map(i=>({k0:KF+i*5,n:5}));
const corpo={n:NM,LM,rc:.15,br,siede:0,rad:.055,cor:1.2,alt:1,rag,poi(b,dt,st,m){const f=b.t*2.2+b.ph*2;for(const i of[0,1]){const s=i?-1:1;battePinna(b,ali[i],(1-.16)*(NM-1),new T.Vector3(s*.10,.02,0),new T.Vector3(s,0,0),new T.Vector3(0,1,0),.62,q=>(1-b.mo)*(.42*sin(f-q*1.7)*q+.10)-b.mo*.5*q-m.ge*.5*q,0)}}};
const geo=l=>{const b=nuova();o.uu=l?lin(0,1,14):[...lin(0,.12,4,1.3),...lin(.12,.74,11).slice(1),.752,.757,.762,.768,.79,.82,.845,.87,.895,.92,.95,1];tubo(b,{...o,na:l?4:9,nb:l?4:9});
 occhi(b,o,{u:.872,th:1.45,r:.0415,sp:.46,dir:[1,.05,-.05],ns:l?9:20,nr:l?3:6,pal:l?0:.42,kv:1.2,largo:.12});
 CEFA.corredo(b,o,{rc:.15,LM:1.6,sif:{u:.80,x:0,y:-.15,l:.30,r:.062}});
 for(const i of[0,1])ala(b,{k0:ali[i].k0,n:5,len:.62,av:f=>.44-.06*f-.60*pow(f,2.6),ind:f=>-.64+.06*f+.33*pow(f,2),sp:f=>.035*(1-f)+.006,ns:l?4:8,nc:l?3:6,sg:i?1:-1,uv:(f,q)=>MOS.uv(CEFA.F.ma,.02+.24*q,.30-.26*f)});
 br.forEach((a,i)=>{const t=a.tent;CEFA.braccio(b,{...a,r:t?rat:rag,ns:l?5:t?6:8,nt:l?(t?16:10):t?34:22,ee:t?.95:1.05,ven:l?0:t?{da:.835,a:.975,f:()=>.40,passo:1.5,ns:6}:{da:.04,a:.84,f:t=>.45-.05*t,passo:2.75,ns:6,min:.007,alta:.7}});if(!t)CEFA.membrana(b,{...a,k0:K0,r:rag,len:La},i,.09,2,l?1:2)});
 return finita(b)};
registra('calamaro',{L:10,n:KF+10,geo,raggio:9,grana:[14,14,.45],ira:[.80,.42,.36],orlo:.26,rilievo:1,lampo:.35,cap:[capDa(o,NM),...br.map(a=>CEFA.capB(a,a.tent?rat:rag))],
 boc:[0,0,0,-.05],deb:[{n:'Occhio',k:2.6,r:.17,at:[(1-.872)*(NM-1),.175,.01,0]},{n:'Occhio',k:2.6,r:.17,at:[(1-.872)*(NM-1),-.175,.01,0]},{n:'Becco',k:3,r:.14,at:[0,0,0,-.05]},{n:'Manto',k:1.4,r:.27,at:[(1-.52)*(NM-1),0,0,0]}],
 nasce(b){b.inchiostro=()=>{if(typeof FON!=='undefined')FON.inchiostro?.(b.rig.pos(1.6,null,new T.Vector3()).applyMatrix4(b.g.matrixWorld),2)}},
 anima(b,dt,st){if(st.inchiostro&&!b._in)b.inchiostro();b._in=st.inchiostro;CEFA.anima(b,dt,st,b._c??={...corpo,br:br.map(a=>({...a}))})}});}
/* ── kraken in superficie: tentacoli enormi attorno alla barca. mosTentacoli({n,L,barca,acqua(x,z)}) → vedi il resoconto ── */
const mosTentCarica=()=>MOS.fogli('kraken');
const mosTentacoli=(()=>{const{ss,mx,cl,nuova,finita,Rig,pelle,TX,ru}=MOS,{sin,cos,PI,exp,pow,max,min,abs,hypot}=Math,V=()=>new T.Vector3(),N=20;let geo=[];
const rag=t=>.47*pow(1-t,.95)+.028,F={br:[0,.004,1,.70],ve:[.01,.72,.28,.99]};
const fai=(n,L)=>geo[n]??=(()=>{const b=nuova(),v0=CEFA.F.ve;CEFA.F.ve=F.ve;for(let i=0;i<n;i++)CEFA.braccio(b,{k0:i*N,n:N,len:L,r:rag,ns:10,nt:30,ee:1,piat:.86,rip:4,Rb:F.br,ven:{da:.17,a:.92,f:t=>.43-.06*t,passo:1.95,ns:6,alta:.5,min:.02,sem:1}});CEFA.F.ve=v0;return finita(b)})();
/* curva liscia per i punti c (Vector3[]), ricampionata a passi uguali */
const M=48,SX=new Float32Array((M+1)*3),SL=new Float32Array(M+1);
function stendi(c,nc,out,k0,n,seg){let l=0;for(let i=0;i<=M;i++){const f=i/M*(nc-1),j=min(nc-2,f|0),t=f-j,a=c[max(0,j-1)],b=c[j],d=c[j+1],e=c[min(nc-1,j+2)],t2=t*t,t3=t2*t;for(let q=0;q<3;q++){const g=['x','y','z'][q];SX[i*3+q]=.5*(2*b[g]+(d[g]-a[g])*t+(2*a[g]-5*b[g]+4*d[g]-e[g])*t2+(3*b[g]-a[g]-3*d[g]+e[g])*t3)}if(i)l+=hypot(SX[i*3]-SX[i*3-3],SX[i*3+1]-SX[i*3-2],SX[i*3+2]-SX[i*3-1]);SL[i]=l}
 let j=0;for(let i=0;i<n;i++){const s=i*seg,p=out[k0+i];while(j<M-1&&SL[j+1]<s)j++;const h=max(1e-5,SL[j+1]-SL[j]),f=(s-SL[j])/h,a=j*3;p.set(SX[a]+(SX[a+3]-SX[a])*f,SX[a+1]+(SX[a+4]-SX[a+1])*f,SX[a+2]+(SX[a+5]-SX[a+2])*f)}}
return(opz={})=>{const n=opz.n||5,L=opz.L||15,seg=L/(N-1),rig=new Rig(n*N,1),tx=TX.kraken?.ok||{c:new T.Texture(),n:new T.Texture()};if(!TX.kraken)mosTentCarica();
 const mat=pelle(rig,tx,{grana:[4,7,.75],orlo:.14,ira:[.75,.5,.45],rilievo:1.25},{tin:opz.tin}),g=new T.Group(),me=new T.Mesh(fai(n,L),mat);me.frustumCulled=false;mat.mos.mR.value.y=.7;g.add(me);
 const W=opz.acqua||(()=>0),A=[],t={g,n,L,rig,mat:[mat],ogniColpo:null,t:0},P=V(),I=V(),S=V(),D=V(),U=V(),Q=V(),cc=Array.from({length:9},V),su=Array.from({length:N},V),giu=Array.from({length:N},V),suU=Array.from({length:N},V),inv=new T.Matrix4(),qm=new T.Quaternion(),q3=new T.Quaternion();
 for(let i=0;i<n;i++){const s=i%2?-1:1,z=[-8.6,-5.4,7.2,2.6,-11.5,10.2][i%6];A.push({i,s,z,x:s*(z<-10||z>9?3.4:5.6),e:0,ev:0,st:'sotto',tt:0,hp:opz.hp||100,q:i*2.1+.7,k:0,ks:0,p:V(),f:0,dol:0,fatto:0,sch:0})}
 t.tent=A;t.stato=i=>A[i].st;
 t.sorgi=i=>{const a=A[i];if(a.st==='sotto'||a.st==='fugge'){a.st='su';a.tt=0;a.hp=opz.hp||100;a.ks=0}};
 t.ritira=i=>{const a=A[i];if(a.st!=='sotto'){a.st='fugge';a.tt=0;a.ks=0}};
 /* si abbatte su p (mondo): 1,2 s di preavviso, poi il colpo; ogniColpo(i,p) nell'istante dell'impatto */
 t.batti=(i,p)=>{const a=A[i];if(a.st!=='su')return false;a.st='batte';a.tt=0;a.fatto=0;a.p.copy(p);return true};
 t.stringi=(i,k=1,z)=>{const a=A[i];if(a.st==='fugge'||a.st==='sotto')return false;if(z!==undefined)a.z=z;a.st=k>0?'stringe':'su';a.ks=k;a.tt=0;return true};
 t.punta=(i,out=V())=>{g.updateWorldMatrix(true,false);return out.copy(rig.p[(i+1)*N-1]).applyMatrix4(g.matrixWorld)};
 const C=V(),o1=V(),d1=V(),O=V(),Dl=V();
 t.raggio=(o,d,mT=1e9)=>{g.updateWorldMatrix(true,false);inv.copy(g.matrixWorld).invert();O.copy(o).applyMatrix4(inv);Dl.copy(d).transformDirection(inv);let b=mT,bi=-1,bk=0;for(const a of A){if(a.st==='sotto')continue;for(let j=0;j<N-1;j++){const k=a.i*N+j,f=(j+.5)/(N-1),r=rag(f)*1.08;rig.pos(k+.5,null,C,qm);q3.copy(qm).invert();o1.copy(O).sub(C).applyQuaternion(q3);d1.copy(Dl).applyQuaternion(q3);const h=seg*.55,x=d1.x*d1.x+d1.y*d1.y,B=o1.x*d1.x+o1.y*d1.y,E=o1.x*o1.x+o1.y*o1.y-r*r,q=B*B-x*E;if(q<0||x<1e-9)continue;const T0=(-B-Math.sqrt(q))/x;if(T0>0&&T0<b&&abs(o1.z+d1.z*T0)<h){b=T0;bi=a.i;bk=f}}}
  return bi<0?null:{t:b,p:V().copy(d).multiplyScalar(b).add(o),i:bi,k:bk}};
 /* colpito: si contorce; finiti i punti si ritira. Restituisce vero se ha mollato */
 t.colpo=(i,f=1,p)=>{const a=A[i];a.dol=min(1.5,a.dol+.5+f*.6);a.hp-=f*(opz.danno||34);if(p){g.updateWorldMatrix(true,false);O.copy(p).applyMatrix4(inv.copy(g.matrixWorld).invert());mat.mos.mC.value.set(O.x,O.y,O.z,1)}if(a.hp<=0&&a.st!=='fugge'){t.ritira(i);return true}return false};
 const sp=(p,q,v,vy,l,go)=>{Q.copy(p).applyMatrix4(g.matrixWorld);emit(Q.x+(Math.random()-.5)*q,Q.y+(Math.random()-.5)*q*.4,Q.z+(Math.random()-.5)*q,(Math.random()-.5)*v,vy*(.4+Math.random()*.7),(Math.random()-.5)*v,l,go)};
 t.passo=dt=>{dt=min(dt,.1);t.t+=dt;const T_=t.t;g.updateWorldMatrix(true,false);const e_=k=>1-exp(-dt*k);mat.mos.mC.value.w*=exp(-dt*6);let vis=0;
  for(const a of A){a.tt+=dt;a.dol*=exp(-dt*2.2);const vuole=a.st==='sotto'||a.st==='fugge'?0:1;a.e+=(vuole-a.e)*e_(vuole?1.15:1.5);if(a.st==='fugge'&&a.e<.02){a.st='sotto';a.e=0}a.k+=((a.st==='stringe'?a.ks:0)-a.k)*e_(1.6);if(a.st==='sotto'){if(a.e<.02&&a.via){continue}a.via=1}else a.via=0;vis=1;
   I.set(-a.x,0,-a.z*.12).normalize();S.set(-I.z,0,I.x);const q=a.q,fug=a.st==='fugge'?1:0,yb=-3.4-(1-ss(0,1,a.e))*L*.92;
   /* in piedi: sale, si inarca verso la barca, serpeggia; prima del colpo si tira indietro e si irrigidisce */
   const car=a.st==='batte'?ss(0,.95,a.tt)*(1-ss(1.2,1.34,a.tt)):0,P0=P.set(a.x*(1+.10*sin(T_*.31+q)),yb,a.z);su[0].copy(P0);suU[0].copy(I).negate();
   for(let j=1;j<N;j++){const f=j/(N-1),vi=1-car*.8,ph=-.30+.55*f+(1.75+.5*sin(T_*.37+q))*ss(.42,1,f)*(1-car*1.35)+.34*f*sin(T_*1.15+q-f*4.4)*vi-car*(.55*ss(.1,.6,f)-.9*ss(.75,1,f))+a.dol*.8*f*sin(T_*17+q-f*7)+fug*.7*f*sin(T_*6-f*6),ps=.40*f*sin(T_*.8+q*1.9-f*3.4)*vi+car*.03*sin(T_*31+j)+a.dol*.5*f*sin(T_*14+q*3-f*5);const c=cos(ph),s=sin(ph);D.set(0,c*cos(ps),0).addScaledVector(I,s*cos(ps)).addScaledVector(S,sin(ps));su[j].copy(su[j-1]).addScaledVector(D,seg);suU[j].set(0,s,0).addScaledVector(I,-c)}
   let w=0,col=0;if(a.st==='batte'){const x=a.tt-1.2;col=1;w=x<0?0:x<2.1?1:1-ss(2.1,3.4,x);
    O.copy(a.p).applyMatrix4(inv.copy(g.matrixWorld).invert());D.copy(O).sub(C.set(a.x,0,a.z)).setY(0);const d=max(1.5,D.length());D.divideScalar(d);const r0=.34;cc[0].set(a.x,yb,a.z);cc[1].set(a.x,.6,a.z);cc[2].copy(cc[1]).addScaledVector(D,d*.30).setY(max(O.y+2.6,3.2));cc[3].copy(cc[1]).addScaledVector(D,d*.68).setY(O.y+1.5);cc[4].copy(O).setY(O.y+r0*.8);cc[5].copy(O).addScaledVector(D,1.9).setY(O.y+r0*.5);cc[6].copy(O).addScaledVector(D,4.2).setY(O.y-.2);cc[7].copy(O).addScaledVector(D,6.2).setY(O.y-2.4);cc[8].copy(O).addScaledVector(D,7.2).setY(O.y-5);stendi(cc,9,giu,0,N,seg);
    if(x>=.24&&!a.fatto){a.fatto=1;t.ogniColpo?.(a.i,a.p.clone());for(let h=0;h<46;h++)sp(O,2.6,9,8,1.1,h%3===0)}
    if(a.tt>4.6){a.st='su';a.tt=0}}
   else if(a.k>.002){w=ss(0,1,a.k);col=2;const b=opz.barca,z=a.z,hw=typeof halfW==='function'?halfW(tAt(z,0),0):2.8,s=a.s,m=(1-a.ks)*.5+.05*sin(T_*2.1+q),pt=[[hw+1.5,-2.2],[hw+.62+m,-.4],[hw+.52+m*.6,1.5],[hw*.80,2.55+m],[0,1.75+m],[-hw*.80,2.55+m],[-hw-.45-m*.6,1.6],[-hw-.55-m,-.3]];cc[0].set(a.x,yb,a.z);pt.forEach(([x,y],h)=>{const c=cc[h+1].set(s*x,y,z+.55*sin(h*1.1+q)+h*.16);if(b)c.applyMatrix4(b.matrixWorld).applyMatrix4(inv.copy(g.matrixWorld).invert())});stendi(cc,9,giu,0,N,seg)}
   const p0=rig.p[a.i*N].copy(su[0]);rig.u[a.i*N].copy(suU[0]);
   for(let j=1;j<N;j++){const f=j/(N-1),p=rig.p[a.i*N+j],u=rig.u[a.i*N+j];let ww=w;if(col===1){const x=a.tt-1.2-f*.10;ww=x<0?0:x<2.1?pow(cl(x/.16),2.2):1-ss(2.1,3.5,x+f*.5)}else if(col===2)ww=ss(0,1,cl(a.k*1.9-f*.9));
    C.copy(su[j]);if(ww>0)C.lerp(giu[j],ww);
    /* la punta segue in ritardo */
    const o=p._o;if(o&&a.e>.03&&!(col===1&&a.tt>1.2&&a.tt<1.6)){D.copy(o).sub(C);const l=D.length(),mxl=1.6*f;if(l>mxl)D.multiplyScalar(mxl/l);C.addScaledVector(D,exp(-dt*mx(16,3.2,f)))}
    const z=rig.p[a.i*N+j-1];D.copy(C).sub(z);const l=D.length()||1e-5;p.copy(z).addScaledVector(D,seg/l);(p._o??=V()).copy(p);
    u.copy(suU[j]);if(ww>0){/* le ventose guardano la tolda */U.set(0,1,0);if(col===2&&j>3){U.copy(p).setY(p.y-(opz.barca?0:0)-.9);U.x-=0;U.z-=a.z+.5;U.normalize()}u.lerp(U,ww).normalize()}}
   rig.telaio(a.i*N,N);
   /* acqua che cola e ribolle attorno alla base */
   if(a.e>.05&&typeof emit==='function'&&!opz.asciutto){const v=(vuole?1-ss(.7,1,a.e):1);a.sch+=dt*(10+46*v+a.dol*20)*(lv>=5?.4:1);while(a.sch>1){a.sch--;const h=Math.random();if(h<.45){for(let j=1;j<N;j++){const p=rig.p[a.i*N+j];if(p.y>0){sp(p,1.5,2.4,1.6+v*4,.9,0);break}}}else{const j=2+(Math.random()*(N-3))|0,p=rig.p[a.i*N+j];if(p.y>.8){U.copy(p);U.y-=rag(j/(N-1));sp(U,.5,.5,-.4,1.3,1)}}}}}
  me.visible=!!vis;if(vis)rig.su()};
 t.via=()=>{rig.t.dispose();mat.dispose();g.removeFromParent()};t.passo(1e-3);return t}})();
/* ── animali a spina con pinne su catene: cetacei, regaleco, pesce luna ── */
const MOF=(()=>{const{ss,mx,cl,vt,quad,uv,FO,anello,ala,battePinna,TAU}=MOS,{sin,cos,PI,exp,pow,max,min,abs,sqrt}=Math,V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
/* pinna del dorso, spessa: f lungo l'altezza; av(f), ind(f) bordi in frazioni di u; h altezza in frazioni di L */
function dorsale(b,o,d){b.gr++;const R=d.R||FO.p,I=[],kk=u=>(o.k0||0)+cl((1-u)*(o.n-1),0,o.n-1.001),um=(d.av(0)+d.ind(0))/2,y0=(d.lato<0?o.S(um)[1]:o.S(um)[0])*o.L-(d.lato<0?-1:1)*(d.giu||.012)*o.L;for(let i=0;i<=d.ns;i++){const f=i/d.ns,A=d.av(f),D=d.ind(f),row=[];for(let j=0;j<=d.nc*2;j++){const q=j<=d.nc?j/d.nc:2-j/d.nc,qq=.5-.5*cos(q*PI),la=j<=d.nc?1:-1,th=(j===0||j===d.nc||j===2*d.nc)?0:2.6*d.sp(f)*(sqrt(qq)*.6-qq*.42-qq*qq*.55+qq*qq*qq*.37),u=mx(A,D,qq),t=uv(R,qq,1-f);row.push(vt(b,la*th*o.L,y0+(d.lato<0?-1:1)*(d.h*f+(d.giu||.012))*o.L*(1-.10*f*f*qq),o.zh-u*o.L,t[0],t[1],kk(min(1,mx(um,u,.35))),0,o.zh-min(1,mx(um,u,.35))*o.L))}I.push(row)}
 for(let i=0;i<d.ns;i++)for(let j=0;j<d.nc*2;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],d.lato<0?0:1)}
/* coppia di pinne: p:{k0,n,u,x,y (frazioni di L),len,av,ind,sp,ns,nc,R,D direzione, U su} */
const coppia=(b,o,p,l)=>{for(const i of[0,1])ala(b,{k0:p.k0+i*p.n,n:p.n,len:p.len*o.L,av:f=>p.av(f)*o.L,ind:f=>p.ind(f)*o.L,sp:f=>p.sp(f)*o.L,ns:l?max(2,p.ns>>1):p.ns,nc:l?2:p.nc,sg:i?1:-1,R:p.R,uv:p.uv,es:p.es})};
const D_=V(),U_=V(),O_=V();
const batti=(b,o,p,ang,tor)=>{for(const i of[0,1]){const s=i?-1:1;D_.set(p.D[0]*s,p.D[1],p.D[2]).normalize();U_.set(p.U[0]*s,p.U[1],p.U[2]).normalize();battePinna(b,{k0:p.k0+i*p.n,n:p.n},(o.k0||0)+cl((1-p.u)*(o.n-1),0,o.n-1.001),O_.set(p.x*s*o.L,p.y*o.L,(p.z||0)*o.L),D_,U_,p.len*o.L,f=>ang(f,s),tor&&(f=>tor(f,s)))}};
return{dorsale,coppia,batti}})();
const mosCeta=(nome,c)=>{const{ss,mx,cl,tab,lin,nuova,tubo,denti,occhi,finita,spina,capDa,sul,registra,FO}=MOS,{sin,cos,PI,exp,pow,max,min}=Math,o=c.o;
 const pe=c.pet,co=c.coda;pe.k0=o.n;pe.n=4;co.k0=o.n+8;co.n=4;co.u=1;co.x=0;co.y=0;co.D??=[1,0,-.30];co.U??=[0,1,0];
 const geo=l=>{const b=nuova();o.uu=c.uu(l);tubo(b,{...o,na:l?4:10,nb:l?4:9});c.testa(b,o,l);if(c.dor)MOF.dorsale(b,o,{lato:1,ns:l?4:10,nc:l?2:5,R:FO.p,...c.dor});MOF.coppia(b,o,{R:FO.a,ns:8,nc:5,...pe},l);MOF.coppia(b,o,{R:FO.a,ns:9,nc:5,...co},l);return finita(b)};
 registra(nome,{L:o.L,n:o.n+16,geo,foglio:nome,raggio:o.L*.62,grana:c.grana||[20,12,.18],ira:[.9,.88,.88],orlo:.05,rilievo:c.ril||1,cer:c.cer,apre:c.apre||.5,ruv:c.ruv,lampo:o.L*.03,cap:[capDa(o,o.n)],boc:c.boc,sof:c.sof,deb:c.deb,
  anima(b,dt,st){const a=b._a??={n:o.n,vert:1,...c.moto};spina(b,dt,st,a);const ph=b.ph,am=(1-b.mo)*mx(.35,1,ss(0,.8,b.v/b.L)),e=b.gi,A1=a.A1;
   MOF.batti(b,o,pe,(f,s)=>-.35+pe.sb*sin(ph*.5+(s>0?0:.4))*(.4+f*.6)*am+e*s*.35-b.mo*.6*f+b.ar*.5*sin(b.t*7+s),(f,s)=>.25+b.su*.4+e*s*.3);
   MOF.batti(b,o,co,f=>am*A1*.55*sin(ph-6.283*a.nw-1.0-f*.5)*(.55+.9*f)-b.mo*.35*f,0)}})};
/* capodoglio (tinta albino: la balena bianca) */
{const{ss,mx,cl,tab,lin,sul,vt,quad,uv,FO,tubo,occhi}=MOS,{sin,cos,PI,exp,pow,max,min,sqrt}=Math;
const o={L:14,zh:7,n:18,S:tab([[0,.001,-.005,.002,.5,1],[.0004,.022,-.027,.015,.5,.9],[.0014,.038,-.043,.027,.5,.82],[.0035,.050,-.053,.035,.5,.8],[.010,.062,-.062,.043,.5,.82],[.03,.073,-.069,.050,.5,.84],[.08,.080,-.069,.055,.52,.84],[.16,.083,-.066,.058,.55,.86],[.24,.082,-.064,.060,.56,.9],[.30,.080,-.070,.063,.52,.95],[.36,.080,-.084,.069,.48,1],[.46,.080,-.098,.076,.46,1],[.56,.073,-.092,.069,.47,1],[.68,.058,-.066,.050,.48,1],[.80,.040,-.042,.029,.5,1],[.90,.025,-.024,.015,.5,1],[.97,.014,-.012,.009,.5,1],[1,.006,-.006,.006,.5,1]])};
o.gonf=(r,u,th,s)=>{const L=o.L,d=exp(-((th/.55)**2)),g=exp(-(((u-.655)/.034)**2))*.022+(u>.69&&u<.95?.0055*max(0,sin((u-.69)*125))*ss(.95,.86,u):0);r[1]+=d*g*L;/* sfiatatoio a sinistra, sulla punta */const q=exp(-(((u-.014)/.010)**2)-(((th-.33)/.22)**2));if(s>0)r[1]+=q*.006*L;
 /* occhio: rigonfio basso dietro l'angolo della bocca */const e=exp(-(((u-.292)/.016)**2)-(((th-2.05)/.20)**2));r[0]+=s*e*.0035*L};
o.uvf=(u,v)=>{if(u>=.0035)return[u,v];const q=o.S(u)[0]/.050;return[.0035+.055*(1-q),.5+(v-.5)*q]};
const m={L:o.L,zh:o.zh,n:o.n,S:tab([[.045,-.0665,-.0695,.0030,.5,1],[.05,-.0655,-.0735,.0075,.55,1],[.07,-.0650,-.0765,.0095,.55,1],[.14,-.0625,-.0762,.0098,.55,1],[.20,-.0590,-.0752,.0135,.5,1],[.26,-.0520,-.0735,.0260,.5,1],[.315,-.0450,-.0690,.0380,.5,1]])};
mosCeta('capodoglio',{o,grana:[34,16,.22],ril:1.25,cer:[-.0585*o.L,o.zh-.295*o.L],apre:.55,uu:l=>l?[0,.0004,.002,.012,.04,.12,.22,.32,...lin(.4,1,9)]:[0,.0001,.0004,.0009,.0018,.0035,.007,.012,.02,.032,.05,.08,.115,.15,.19,.225,.255,.275,.292,.31,.33,...lin(.36,.62,8),...lin(.635,.95,24),.965,.98,.99,1],
 testa(b,o,l){/* mandibola a trave, con i denti che entrano nelle tasche del palato */
  tubo(b,{...m,uu:l?[.045,.06,.15,.25,.315]:[.045,.0465,.05,.056,.07,.09,.12,.15,.18,.21,.24,.265,.29,.315],na:l?2:5,nb:l?2:5,R:FO.p});const n=b.g.length;for(let i=n-1;i>=0&&b.g[i]>=b.gr-1;i--){const u=(o.zh-b.p[i*3+2])/o.L;b.k[i*4+1]=1-ss(.262,.315,u)}
  if(!l)for(const s of[1,-1])for(let i=0;i<20;i++){b.gr++;const u=mx(.053,.215,i/19),[yt,,w]=m.S(u),h=o.L*.0068*(1-.35*Math.abs(i/19-.4)),x=s*w*.72*o.L,y=yt*o.L-h*.2,z=o.zh-u*o.L,k=(1-u)*(o.n-1),R=[];for(let q=0;q<4;q++){const f=[0,.45,.8,1][q],rr=h*[.24,.22,.14,.03][q],row=[];for(let j=0;j<6;j++){const a=j/6*PI*2,t=uv(FO.d,j/6,1-f);row.push(vt(b,x+s*h*.18*f*f+cos(a)*rr,y+h*1.2*f,z-h*.22*f*f+sin(a)*rr,t[0],t[1],k,1,z))}R.push(row)}for(let q=0;q<3;q++)for(let j=0;j<6;j++)quad(b,R[q][j],R[q][(j+1)%6],R[q+1][j],R[q+1][(j+1)%6],0)}
  occhi(b,o,{u:.292,th:2.05,r:.0036,sp:.40,dir:[1,-.10,.05],ns:l?7:14,nr:l?2:5,pal:l?0:.75,ovale:.35,kv:3.2,largo:.5})},
 pet:{u:.355,x:.050,y:-.052,len:.088,av:f=>.026-.012*f-.022*pow(f,4),ind:f=>-.028+.004*f+.030*pow(f,3),sp:f=>.010*(1-f*.75),D:[.72,-.60,-.42],U:[.60,.75,0],sb:.12},
 coda:{len:.150,av:f=>.030-.062*pow(f,1.25)-.012*f*f,ind:f=>-.052-.012*sin(f*PI)-.022*f+.027*pow(f,6),sp:f=>.0085*(1-f*.8),es:.9},
 sof:[(1-.012)*17,.016*o.L,.066*o.L,0],boc:[(1-.12)*17,0,-.066*o.L,0],deb:[{n:'Occhio',k:2.4,r:.16,at:sul(o,.292,.060,-.034)},{n:'Occhio',k:2.4,r:.16,at:sul(o,.292,-.060,-.034)},{n:'Cervello',k:3,r:.42,at:sul(o,.30,0,.035)},{n:'Ventre',k:1.4,r:.95,at:sul(o,.48,0,-.05)},{n:'Coda',k:1.2,r:.42,at:sul(o,.93,0,0)}],
 moto:{A0:.015,A1:.42,nw:.62,f0:.10,fv:1.05,p:1.7,q0:.55,vp:.6,rig:.30,piega:.5,piegaV:.35,rollio:.3}});}
/* orca */
{const{ss,mx,cl,tab,lin,sul,denti,occhi}=MOS,{sin,cos,PI,exp,pow,max,min}=Math;
const o={L:7,zh:3.5,n:18,um:.092,df:.05,gola:.5,lingua:1,S:tab([[0,.001,-.012,.003,.5,1],[.004,.013,-.020,.013,.5,1],[.014,.026,-.028,.024,.5,.95],[.035,.040,-.037,.036,.48,.95],[.065,.054,-.046,.046,.46,.95],[.10,.065,-.055,.056,.46,1],[.16,.077,-.068,.068,.47,1],[.26,.090,-.087,.083,.48,1],[.38,.095,-.098,.088,.48,1],[.52,.085,-.091,.077,.5,1],[.66,.063,-.066,.052,.5,1],[.80,.040,-.040,.026,.5,1],[.90,.025,-.023,.012,.5,1],[.97,.013,-.012,.0075,.5,1],[1,.005,-.005,.005,.5,1]]),lab:tab([[0,-.007],[.03,-.011],[.07,-.017],[.092,-.0165],[1,-.0165]])};
mosCeta('orca',{o,cer:[-.0165*o.L,o.zh-o.um*o.L],apre:.52,ruv:.85,uu:l=>[...lin(0,o.um,l?6:15,1.6),...lin(o.um,.2,l?2:8).slice(1),...lin(.2,1,l?9:26).slice(1)],
 testa(b,o,l){occhi(b,o,{u:.112,th:1.62,r:.0042,sp:.45,dir:[1,-.05,.12],ns:l?7:14,nr:l?2:5,pal:l?0:.6,ovale:.3,kv:3,largo:.4});if(!l)for(const giu of[0,1])denti(b,o,{giu,u0:giu?.012:.009,u1:.080,q:11,h:(f,i)=>.0070*(.72+.5*sin(PI*(f*.8+.15))),r:.24,curva:.35,dentro:.11,lati:6})},
 dor:{h:.165,av:f=>.385+.085*pow(f,1.15),ind:f=>.535-.055*f+.004*sin(f*PI)*1-.012*pow(f,6),sp:f=>.012*(1-f*.8)},
 pet:{u:.245,x:.066,y:-.050,len:.150,av:f=>.040+.016*sin(f*PI)-.040*pow(f,5),ind:f=>-.042-.020*sin(f*PI)+.040*pow(f,5),sp:f=>.012*(1-f*.8),D:[.80,-.50,-.42],U:[.5,.85,0],sb:.16},
 coda:{len:.150,av:f=>.030-.060*pow(f,1.2),ind:f=>-.040-.014*sin(f*PI)-.012*f+.020*pow(f,6),sp:f=>.0095*(1-f*.82),es:.9},
 sof:sul(o,.135,0,.074),boc:sul(o,.03,0,-.01),deb:[{n:'Occhio',k:2.6,r:.10,at:sul(o,.112,.055,-.004)},{n:'Occhio',k:2.6,r:.10,at:sul(o,.112,-.055,-.004)},{n:'Cervello',k:3,r:.22,at:sul(o,.15,0,.035)},{n:'Ventre',k:1.4,r:.50,at:sul(o,.40,0,-.05)}],
 moto:{A0:.02,A1:.52,nw:.72,f0:.14,fv:.95,p:1.6,q0:.5,vp:.9,rig:.20,piega:.6,piegaV:.4,rollio:.45}});}
/* delfino (tursiope) */
{const{ss,mx,cl,tab,lin,sul,denti,occhi}=MOS,{sin,cos,PI,exp,pow,max,min}=Math;
const o={L:2.8,zh:1.4,n:18,um:.122,df:.04,gola:.4,lingua:1,S:tab([[0,-.002,-.009,.002,.5,1],[.003,.004,-.013,.008,.5,1],[.012,.008,-.017,.0125,.5,1],[.035,.011,-.021,.0165,.48,1],[.058,.015,-.0245,.0205,.46,1],[.070,.022,-.028,.025,.46,1],[.084,.040,-.032,.034,.42,1],[.105,.056,-.040,.045,.42,1],[.14,.068,-.052,.056,.45,1],[.22,.080,-.070,.070,.47,1],[.34,.087,-.085,.079,.48,1],[.46,.082,-.083,.073,.5,1],[.60,.062,-.064,.051,.5,1],[.76,.040,-.040,.027,.5,1],[.88,.024,-.023,.0125,.5,1],[.97,.012,-.011,.0065,.5,1],[1,.004,-.004,.0045,.5,1]]),lab:tab([[0,-.0055],[.03,-.0068],[.07,-.0095],[.105,-.0150],[.122,-.0125],[1,-.0125]])};
mosCeta('delfino',{o,cer:[-.0125*o.L,o.zh-o.um*o.L],apre:.42,ruv:.8,uu:l=>[...lin(0,o.um,l?7:18,1.3),...lin(o.um,.2,l?2:7).slice(1),...lin(.2,1,l?8:24).slice(1)],
 testa(b,o,l){occhi(b,o,{u:.142,th:1.60,r:.0056,sp:.42,dir:[1,-.05,.15],ns:l?7:14,nr:l?2:5,pal:l?0:.6,ovale:.35,kv:3,largo:.4});if(!l)for(const giu of[0,1])denti(b,o,{giu,u0:.008,u1:.100,q:20,h:()=>.0030,r:.22,curva:.25,dentro:.10,lati:4})},
 dor:{h:.088,av:f=>.415+.118*pow(f,1.25),ind:f=>.555+.012*f-.045*sin(f*PI*.9)*f-.018*pow(f,6),sp:f=>.010*(1-f*.8)},
 pet:{u:.235,x:.056,y:-.052,len:.125,av:f=>.030-.052*pow(f,1.6),ind:f=>-.034-.022*f*(1-f)-.038*pow(f,1.3)+.046*pow(f,6),sp:f=>.009*(1-f*.8),D:[.72,-.58,-.45],U:[.55,.82,0],sb:.14},
 coda:{len:.118,av:f=>.026-.062*pow(f,1.2),ind:f=>-.034-.010*sin(f*PI)-.020*f+.016*pow(f,6),sp:f=>.0085*(1-f*.82),es:.9},
 sof:sul(o,.150,0,.070),boc:sul(o,.03,0,-.008),deb:[],moto:{A0:.03,A1:.62,nw:.75,f0:.25,fv:.95,p:1.5,q0:.45,vp:1.2,rig:.18,piega:.7,piegaV:.5,rollio:.45}});}
/* foca grigia: fuso di grasso, muso lungo, occhi neri enormi; rema con le pinne di dietro tese all'indietro */
{const{ss,mx,cl,tab,lin,sul,denti,occhi,vt,quad,uv,FO,anello}=MOS,{sin,cos,PI,exp,pow,max,min}=Math;
const o={L:2.2,zh:1.1,n:18,um:.055,df:.03,gola:.5,lingua:1,S:tab([[0,.002,-.010,.004,.5,1],[.005,.012,-.020,.014,.5,.95],[.018,.020,-.030,.025,.48,.95],[.040,.031,-.039,.034,.46,.98],[.070,.047,-.046,.043,.46,1],[.10,.056,-.050,.047,.46,1],[.14,.056,-.055,.049,.47,1],[.20,.061,-.066,.058,.48,1],[.28,.080,-.085,.081,.48,1],[.38,.096,-.101,.098,.48,1],[.48,.098,-.104,.100,.48,1],[.58,.090,-.095,.091,.48,1],[.68,.071,-.076,.071,.49,1],[.78,.047,-.051,.049,.5,1],[.87,.027,-.031,.034,.5,1],[.94,.016,-.019,.026,.5,1],[1,.006,-.008,.016,.5,1]]),lab:tab([[0,-.010],[.015,-.0165],[.035,-.0215],[.055,-.0205],[1,-.0205]])};
o.gonf=(r,u,th,s)=>{const L=o.L,e=exp(-(((u-.062)/.016)**2)-(((th-1.02)/.30)**2)),g=exp(-(((u-.022)/.013)**2)-(((th-1.62)/.42)**2));r[0]+=s*(e*.0050+g*.0060)*L;r[1]+=e*.0030*L-g*.0012*L};
mosCeta('foca',{o,cer:[-.0205*o.L,o.zh-o.um*o.L],apre:.45,ruv:1.05,grana:[30,18,.16],uu:l=>[...lin(0,o.um,l?6:15,1.4),...lin(o.um,.2,l?3:10).slice(1),...lin(.2,1,l?8:24).slice(1)],
 testa(b,o,l){occhi(b,o,{u:.062,th:1.02,r:.0092,sp:.52,dir:[.80,.50,.34],ns:l?8:16,nr:l?3:6,pal:l?0:.45,kv:3});if(l)return;for(const giu of[0,1])denti(b,o,{giu,u0:.008,u1:.042,q:6,h:(f,i)=>.0052*(i===1?1.7:.8),r:.26,curva:.3,dentro:.12,lati:5});
  /* baffi */for(const s of[1,-1])for(let i=0;i<14;i++){b.gr++;const u=.014+.016*((i*.618)%1),th=1.45+.42*((i*.37)%1),p=anello(o,u,th,s),k=(1-u)*(o.n-1),d=V3(s*(.8+.3*((i*.71)%1)),-.25-.35*((i*.53)%1),-.10-.5*((i*.29)%1)).normalize(),len=.030*o.L*(.6+.5*((i*.83)%1)),w=.0011,c=uv(FO.d,.5,.2),R=[];for(let q=0;q<4;q++){const f=q/3,x=p[0]+d.x*len*f,y=p[1]+d.y*len*f-.010*o.L*f*f,z=p[2]+d.z*len*f;R.push([vt(b,x,y+w*(1-f),z,c[0],c[1],k,0,p[2]),vt(b,x,y-w*(1-f),z,c[0],c[1],k,0,p[2])])}for(let q=0;q<3;q++)quad(b,R[q][0],R[q][1],R[q+1][0],R[q+1][1],0)}},
 pet:{u:.27,x:.070,y:-.055,len:.130,av:f=>.030-.030*pow(f,2.2),ind:f=>-.034-.020*f+.034*pow(f,5),sp:f=>.013*(1-f*.72),D:[.62,-.52,-.62],U:[.55,.82,0],sb:.20},
 coda:{len:.150,D:[.20,0,-1],U:[1,0,.2],av:f=>.030+.036*f-.046*pow(f,5),ind:f=>-.030-.036*f+.046*pow(f,5),sp:f=>.012*(1-f*.76),es:.9},
 sof:sul(o,.004,0,.010),boc:sul(o,.012,0,-.018),deb:[{n:'Occhio',k:2.6,r:.05,at:sul(o,.062,.040,.018)},{n:'Ventre',k:1.4,r:.2,at:sul(o,.42,0,-.05)}],moto:{A0:.05,A1:.62,nw:.72,f0:.30,fv:1.0,p:1.5,q0:.42,vp:1.2,rig:.10,piega:.95,piegaV:.7,rollio:.5}});}
/* granchio reale: scudo di spine su due nodi, sei zampe e due chele ognuna sulla sua catena. Cammina: tre zampe a terra e tre in volo */
{const{ss,mx,cl,tab,lin,nuova,vt,quad,uv,finita,registra,TAU,V}=MOS,{sin,cos,PI,exp,pow,max,min,abs,sqrt,hypot}=Math;
const R_={c:[.004,.004,.496,.496],v:[.504,.004,.996,.496],l:[.004,.514,.996,.736],p:[.004,.754,.616,.996],n:[.66,.78,.78,.96],d:[.83,.77,.98,.97]},NL=6,AL=.105;
/* k0 catena, s lato, x z attacco, az verso, len, rf raggio del piede */
const Z=[];for(const s of[1,-1])for(const[x,z,az,len,rf]of[[.128,.050,.62,.50,.45],[.142,-.010,.03,.54,.50],[.126,-.070,-.60,.50,.45]])Z.push({k0:2+Z.length*NL,s,x,z,az,len,rf,f:(Z.length%2)*PI+(s>0?0:PI)});
const K=[1,-1].map((s,i)=>({k0:2+6*NL+i*NL,s,x:.066,z:.112,g:s>0?1:.80})),NN=2+8*NL;
const larga=tab([[-.152,.085],[-.140,.115],[-.105,.146],[-.04,.156],[.03,.152],[.07,.128],[.10,.090],[.125,.052],[.146,.016]]),alta=tab([[-.152,.012],[-.12,.040],[-.06,.062],[0,.070],[.06,.062],[.10,.046],[.13,.028],[.146,.012]]),kb=z=>cl((z+.10)/.20);
const cono=(b,p,d,h,r,k,zr,ns=4)=>{b.gr++;const D=new T.Vector3(...d).normalize(),S=new T.Vector3(D.z,0,-D.x);if(S.lengthSq()<1e-4)S.set(1,0,0);S.normalize();const U=V().crossVectors(D,S),I=[];for(let j=0;j<=ns;j++){const a=j/ns*TAU,c=uv(R_.d,j/ns,.95);I.push(vt(b,p[0]+(S.x*cos(a)+U.x*sin(a))*r,p[1]+(S.y*cos(a)+U.y*sin(a))*r,p[2]+(S.z*cos(a)+U.z*sin(a))*r,c[0],c[1],k,0,zr))}const c=uv(R_.d,.5,.05),t=vt(b,p[0]+D.x*h,p[1]+D.y*h,p[2]+D.z*h,c[0],c[1],k,0,zr);for(let j=0;j<ns;j++)b.i.push(I[j],I[j+1],t)};
const sopra=(z,f)=>{const a=larga(z)[0],h=alta(z)[0],x=f*a,b=.010*exp(-(((abs(x)-.052)/.026)**2)-(((z+.01)/.045)**2))+.012*exp(-((x/.030)**2)-(((z-.055)/.05)**2))-.006*exp(-(((abs(x)-.022)/.007)**2)-(((z+.03)/.05)**2));return[x,h*pow(max(0,1-pow(abs(f),2.5)),.62)+b*ss(1,.7,abs(f)),z]};
/* zampa: raggio lungo t con le strozzature delle giunture */
const giu=[.09,.46,.58,.80],rz=(t,g=1)=>{let r=t<.09?.020:t<.46?.0235-.004*(t-.09)/.37:t<.58?.0205:t<.80?.0175-.003*(t-.58)/.22:.0125*pow(max(0,(1-t)/.20),.75)+.0008;for(const q of giu)r*=1-.36*exp(-(((t-q)/.013)**2))+.10*exp(-(((t-q+.035)/.016)**2));return r*g};
function zampa(b,z,l){const nt=l?14:40,ns=l?5:9,I=[];b.gr++;for(let i=0;i<=nt;i++){const t=i/nt,r=rz(t),row=[],kk=z.k0+min(t*(NL-1),NL-1.001),zz=t*z.len;for(let j=0;j<=ns;j++){const a=j/ns*TAU,c=uv(R_.l,t,j/ns);row.push(vt(b,sin(a)*r*.86,cos(a)*r*1.12,zz,c[0],c[1],kk,0,zz))}I.push(row)}for(let i=0;i<nt;i++)for(let j=0;j<ns;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],1);
 if(!l)for(let i=0;i<34;i++){const t=.05+.80*((i*.618034)%1),a=(((i*.7548777)%1)-.5)*3.6,r=rz(t),zz=t*z.len;cono(b,[sin(a)*r*.8,cos(a)*r*1.05,zz],[sin(a),cos(a),.45],.015+.014*((i*.41)%1),.0062,z.k0+min(t*(NL-1),NL-1.001),zz)}}
/* chela: braccio corto, palmo gonfio, due dita che si toccano */
function chela(b,c,l){const g=c.g,LC=.30*g,nt=l?12:30,ns=l?6:11,I=[],ra=t=>(t<.10?.018:t<.38?.023:t<.50?.024:t<.94?.021+.017*sin(PI*(t-.47)/.50):.020)*(1-.32*exp(-(((t-.10)/.014)**2))-.34*exp(-(((t-.38)/.014)**2))-.30*exp(-(((t-.51)/.012)**2)))*g*(t>.985?.75:1);b.gr++;for(let i=0;i<=nt;i++){const t=i/nt,r=ra(t),row=[],kk=c.k0+min(t*(NL-1),NL-1.001),zz=t*LC;for(let j=0;j<=ns;j++){const a=j/ns*TAU,q=uv(R_.p,t*.80,j/ns);row.push(vt(b,sin(a)*r*.86,cos(a)*r*1.15,zz,q[0],q[1],kk,0,zz))}I.push(row)}for(let i=0;i<nt;i++)for(let j=0;j<ns;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],1);
 for(const u of[1,-1]){b.gr++;const J=[],nf=l?4:10,nn=l?5:8;for(let i=0;i<=nf;i++){const f=i/nf,r=.0165*g*pow(1-f*.93,.8),row=[],y=u*(.019-.012*f+.013*sin(f*PI))*g,zz=LC+(f*.085-.006)*g;for(let j=0;j<=nn;j++){const a=j/nn*TAU,q=uv(R_.p,.80+.19*f,j/nn);row.push(vt(b,sin(a)*r*.8,y+cos(a)*r,zz,q[0],q[1],c.k0+NL-1.001,0,LC,c.k0+NL-1.001))}J.push(row)}for(let i=0;i<nf;i++)for(let j=0;j<nn;j++)quad(b,J[i][j],J[i][j+1],J[i+1][j],J[i+1][j+1],1)}
 if(!l)for(let i=0;i<26;i++){const t=.12+.80*((i*.618034)%1),a=(((i*.7548777)%1)-.5)*4.4,r=ra(t),zz=t*LC;cono(b,[sin(a)*r*.8,cos(a)*r*1.1,zz],[sin(a),cos(a),.4],.016+.013*((i*.41)%1),.0068,c.k0+min(t*(NL-1),NL-1.001),zz)}}
const geo=l=>{const b=nuova(),nz=l?10:30,nx=l?10:28,zs=lin(-.152,.146,nz);for(const giu of[0,1]){b.gr++;const I=[];for(const z of zs){const row=[],a=larga(z)[0];for(let j=0;j<=nx;j++){const f=sin((j/nx-.5)*PI);let p;if(giu)p=[f*a,-(.012+.034*ss(-.155,-.10,z)*ss(.148,.08,z))*pow(max(0,1-pow(abs(f),3)),.7),z];else p=sopra(z,f);if(z===zs[0]||z===zs[nz])p[1]=0;const c=uv(giu?R_.v:R_.c,.5+p[0]/.345,.5-z/.31);row.push(vt(b,...p,c[0],c[1],kb(z),0,(kb(z)-.5)*.20))}I.push(row)}for(let i=0;i<nz;i++)for(let j=0;j<nx;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],!giu)}
 if(!l){for(let i=0;i<150;i++){const z=-.145+.285*((i*.618034)%1),f=(((i*.7548777)%1)-.5)*1.94,p=sopra(z,f),e=abs(f);cono(b,p,[f*1.2,1.1-e*.7,z*2.2],.011+.020*e*e+.007*((i*.37)%1),.0056,kb(z),(kb(z)-.5)*.20)}
  /* rostro */cono(b,[0,.020,.140],[0,.25,1],.046,.011,1,.10,6);for(const s of[1,-1])cono(b,[s*.013,.026,.132],[s*.4,.6,1],.018,.0045,1,.10,5)}
 for(const s of[1,-1]){b.gr++;const I=[],n1=l?3:6,n2=l?6:10;for(let i=0;i<=n1;i++){const h=i/n1*PI,row=[];for(let j=0;j<=n2;j++){const a=j/n2*TAU,c=uv(R_.n,.5,.5);row.push(vt(b,s*.024+sin(h)*cos(a)*.0068,.020+cos(h)*.0068,.140+sin(h)*sin(a)*.0068,c[0],c[1],1,0,.10))}I.push(row)}for(let i=0;i<n1;i++)for(let j=0;j<n2;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],0)}
 for(const z of Z)zampa(b,z,l);for(const c of K)chela(b,c,l);return finita(b)};
const A=V(),B_=V(),P_=V(),Q_=V();
registra('granchio',{L:1,n:NN,geo,foglio:'granchio',raggio:.62,grana:[22,22,.20],ira:[.95,.86,.82],orlo:.06,rilievo:1.15,ruv:1,lampo:.05,cer:[0,0],
 cap:[{k0:0,n:2,rx:[.13,.13],ry:[.055,.055],yo:[.008,.008]},...Z.map(z=>({k0:z.k0,n:NL,rx:[.022,.023,.022,.020,.016,.006],ry:[.024,.025,.024,.021,.017,.006],yo:[0,0,0,0,0,0]})),...K.map(c=>({k0:c.k0,n:NL,rx:[.020,.024,.024,.030,.036,.030].map(v=>v*c.g),ry:[.022,.026,.026,.034,.042,.036].map(v=>v*c.g),yo:[0,0,0,0,0,0]}))],
 boc:[1,0,-.012,.03],deb:[{n:'Occhi',k:2.6,r:.040,at:[1,0,.020,.040]},{n:'Ventre',k:2.0,r:.070,at:[.5,0,-.045,0]},{n:'Dorso',k:1.2,r:.055,at:[.4,0,.060,0]}],
 nasce(b){b.alt=AL*b.s;b._c=0},
 anima(b,dt,st){const s=b.s,R=b.rig,mo=b.mo,vL=min(1.6,abs(b.v)/s);b.ph+=dt*(1-mo)*(1.2+vL*9)*(vL>.03?1:.0);const ph=b.ph,am=ss(.02,.25,vL)*(1-mo),re=sin(b.t*1.3)*.004*(1-mo),ec=cos(PI*mo),es=sin(PI*mo),dif=max(b.ir,cl(b.bo))*(1-mo);
  /* il corpo, che da morto si rovescia */const giro=(x,y,z,o)=>o.set((x*ec-y*es)*s,(x*es+y*ec)*s,z*s),su=dif*.10;
  giro(0,re-.4*su*.1,-.10,R.p[0]);giro(0,re+su*.34,.10,R.p[1]);for(const i of[0,1])R.u[i].set(-es,ec,0);R.telaio(0,2);
  for(const z of Z){const f=ph+z.f,li=max(0,sin(f))*am,av=-cos(f)*.075*am,az=z.az,ri=mx(z.rf,z.rf*.60,mo),ox=ri*cos(az),oz=ri*sin(az)+av+(z.z*.2),oy=mx(-AL+li*.055,.09+.05*sin(b.t*.7+z.f)*(1-mo*.8),mo),bx=z.x,by=re-.004,bz=z.z;
   const pt=(x,y,zz,i,u)=>giro(z.s*x,y,zz,R.p[z.k0+i]);const gin=mx(.115,.13,mo)+li*.03;
   pt(bx,by,bz,0);pt(mx(bx,ox,.30),by+gin*.62,mx(bz,oz,.30),1);pt(mx(bx,ox,.56),by+gin*.92,mx(bz,oz,.56),2);pt(mx(bx,ox,.76),mx(by+gin*.62,oy,.10),mx(bz,oz,.76),3);pt(mx(bx,ox,.92),mx(by+gin*.62,oy,.55),mx(bz,oz,.92),4);pt(ox,oy,oz,5);for(let i=0;i<NL;i++)R.u[z.k0+i].set(-es,ec,0);R.telaio(z.k0,NL)}
  for(const c of K){const g=c.g,on=.5+.5*sin(b.t*.9+c.s),al=dif*.13+.012*on*(1-mo),st_=dif*(.35+.65*cl(b.bo)),pt=(x,y,zz,i)=>giro(c.s*x,y,zz,R.p[c.k0+i]);
   /* piegate davanti al muso; quando si arrabbia le alza e le apre */const x1=.112+.02*dif,z1=.165,x2=mx(.100,.150,dif),z2=mx(.235,.225,dif),x3=mx(.040,.128,dif),z3=mx(.272,.300+.05*st_,dif);
   pt(c.x,re,c.z,0);pt(mx(c.x,x1,.7),re+.022+al*.3,mx(c.z,z1,.7),1);pt(mx(x1,x2,.45),re+.020+al*.75,mx(z1,z2,.45),2);pt(x2,re+.004+al,z2,3);pt(mx(x2,x3,.52),re-.004+al*1.1,mx(z2,z3,.52),4);pt(x3,re-.010+al*1.15,z3,5);for(let i=0;i<NL;i++)R.u[c.k0+i].set(-es,ec,0);R.telaio(c.k0,NL)}}});}
/* regaleco: nastro d'argento, cresta rossa che ondula per conto suo, raggi lunghi sulla testa e due remi sul ventre */
{const{ss,mx,cl,ru,tab,lin,nuova,tubo,occhi,finita,spina,capDa,sul,registra,uv,FO,vt,quad,V,battePinna}=MOS,{sin,cos,PI,exp,pow,max,min}=Math;
const NC=46,o={L:8,zh:4,n:26,um:.0125,df:.012,gola:.5,S:tab([[0,.001,-.004,.0010,.5,1],[.0015,.0050,-.0072,.0026,.5,1],[.006,.0105,-.0115,.0042,.5,1],[.013,.0162,-.0158,.0055,.5,1],[.022,.0196,-.0192,.0064,.5,1],[.036,.0212,-.0215,.0066,.5,1],[.045,.0216,-.0222,.0072,.5,1],[.12,.0222,-.0226,.0072,.5,1],[.35,.0200,-.0200,.0062,.5,1],[.62,.0150,-.0150,.0046,.5,1],[.85,.0085,-.0085,.0027,.5,1],[1,.0010,-.0010,.0005,.5,1]]),lab:tab([[0,-.0015],[.006,-.0042],[.0125,-.0085],[1,-.0085]])};
const K1=o.n,K2=K1+NC,NF=7,fil=[0,1,2,3].map(i=>({k0:K2+i*NF,n:NF}));
const geo=l=>{const b=nuova();o.uu=[...lin(0,o.um,l?4:9,1.2),...lin(o.um,.05,l?3:9).slice(1),...lin(.05,1,l?18:56).slice(1)];tubo(b,{...o,na:l?3:7,nb:l?3:7});occhi(b,o,{u:.0185,th:1.30,r:.0050,sp:.40,dir:[1,.05,.05],ns:l?8:16,nr:l?3:5,pal:0});
 /* cresta: catena propria, cosi' l'onda corre lungo la pinna */
 b.gr++;const I=[],nu=l?40:130;for(let i=0;i<=nu;i++){const f=i/nu,h=(.0105+.010*ss(.10,.0,f))*o.L*(1-ss(.9,1,f)*.8)*(.96+.05*sin(f*520)),row=[];for(let j=0;j<=2;j++){const q=j/2,t=uv(FO.p,f,1-q*.98);row.push(vt(b,0,h*q-.004*o.L*(1-q),-h*.35*q,t[0],t[1],K1+min((1-f)*(NC-1),NC-1.001),0,0))}I.push(row)}for(let i=0;i<nu;i++)for(let j=0;j<2;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],1);
 /* filamenti: due ciuffi di raggi in testa, due remi pelvici con la paletta */
 fil.forEach((c,i)=>{const re=i>1,q=re?1:(l?3:6);for(let h=0;h<q;h++){b.gr++;const L=re?1.15:.95*(1-.09*h),J=[],nt=l?6:14;for(let e=0;e<=nt;e++){const f=e/nt,wi=(re?.010+.060*ss(.80,.90,f)*(1-ss(.95,1,f)):.0075*(1-f*.5)+.016*ss(.88,.95,f)*(1-ss(.97,1,f)))*(l?1.6:1),off=re?0:(h-q/2)*.05*(.25+f*1.5),t=[0,1].map(z=>uv(FO.p,.3+.1*h+.02*z,.2+.5*f));J.push([-1,1].map((z,n)=>vt(b,(i%2?-1:1)*.004*h,off+z*wi,f*L,t[n][0],t[n][1],c.k0+min(f*L/1.15*(NF-1),NF-1.001),0,f*L)))}for(let e=0;e<nt;e++)quad(b,J[e][0],J[e][1],J[e+1][0],J[e+1][1],0)}});return finita(b)};
const U1=V(),D1=V(),U2=V(),off=V(),q2_c=new T.Quaternion();
registra('regaleco',{L:8,n:K2+4*NF,geo,raggio:5,grana:[60,6,.10],ira:[1.1,.9,.9],orlo:.18,cer:[-.0085*o.L,o.zh-o.um*o.L],apre:.7,ruv:.9,lampo:.22,cap:[capDa(o,o.n)],boc:sul(o,.002,0,-.003),deb:[{n:'Occhio',k:2.6,r:.07,at:sul(o,.0185,0,.003)},{n:'Branchie',k:2.1,r:.13,at:sul(o,.040,0,-.003)},{n:'Ventre',k:1.4,r:.17,at:sul(o,.13,0,-.008)},{n:'Coda',k:1.2,r:.10,at:sul(o,.80,0,0)}],
 nasce(b){for(const m of b.mat){m.metalness=.62;m.envMapIntensity*=1.35}},
 anima(b,dt,st){spina(b,dt,st,b._a??={n:o.n,A0:.05,A1:.42,nw:1.6,f0:.10,fv:1.3,p:.7,q0:.55,vp:.7,rig:.05,piega:1.1,piegaV:.6,rollio:.2,extra:(u,i)=>{const e=b._ex??=[0,0];e[1]=(.20*sin(b.t*.42-u*4.5)+.10*sin(b.t*.71-u*8))*(1-b.mo)*ss(0,.25,u);e[0]=0}});
  const R=b.rig,s=b.s,am=(1-b.mo*.85);b._pc=(b._pc||0)+dt*(3.4+b.v*2.2+b.ir*4)*am;for(let i=0;i<NC;i++){const f=i/(NC-1),u=1-f,k=max(0,f*(o.n-1)*.985)+(1-.985)*0,p=R.p[K1+i],y=o.S(u)[0]*o.L*s;R.pos(min(k,o.n-1.001),off.set(0,y,0),p,q2_c);U1.set(0,1,0).applyQuaternion(q2_c);D1.set(1,0,0).applyQuaternion(q2_c);const w=.36*am*sin(b._pc-u*46)+.10*sin(b.t*2-u*9);R.u[K1+i].copy(U1).multiplyScalar(cos(w)).addScaledVector(D1,sin(w))}R.telaio(K1,NC);
  fil.forEach((c,i)=>{const re=i>1,si=i%2?-1:1;battePinna(b,c,(1-(re?.052:.010))*(o.n-1),off.set(si*.004*o.L,(re?-.021:.0135)*o.L,0),D1.set(si*.12,re?-.9:.85,re?-.35:-.42).normalize(),U2.set(0,re?-.35:.42,re?.9:.85).normalize(),1.15,f=>(re?-1:-1)*(.5+.18*sin(b.t*1.3+i))*f*(1+min(1,b.v*.5))+.35*f*sin(b.t*2.1+i*1.3-f*3.2)*am,0)})}});}
/* pesce luna (mola) */
{const{ss,mx,cl,tab,lin,nuova,tubo,occhi,finita,spina,capDa,sul,registra,uv,FO,V,ala,battePinna}=MOS,{sin,cos,PI,exp,pow,max,min}=Math;
const o={L:2,zh:1,n:8,um:.030,df:.03,gola:.6,S:tab([[0,.008,-.034,.014,.5,1],[.006,.034,-.058,.030,.5,1],[.03,.088,-.106,.050,.5,1],[.08,.160,-.172,.072,.5,1],[.16,.238,-.248,.094,.5,1],[.28,.306,-.314,.110,.5,1],[.45,.350,-.356,.110,.5,1],[.62,.358,-.364,.092,.5,1],[.78,.342,-.348,.062,.5,1],[.87,.312,-.318,.036,.5,1],[.92,.278,-.284,.022,.5,1],[.96,.228,-.234,.012,.5,1],[.985,.165,-.171,.007,.5,1],[.997,.090,-.096,.004,.5,1],[1,.030,-.036,.002,.5,1]]),lab:tab([[0,-.012],[.03,-.020],[1,-.020]])};
o.gonf=(r,u,th,s)=>{if(u>.86)r[2]-=.022*o.L*ss(.86,1,u)*cos(cos(th)*22)*Math.abs(sin(th))**0};
const P={dv:[{k0:8,n:6},{k0:14,n:6}],pe:[{k0:20,n:3},{k0:23,n:3}]};
const geo=l=>{const b=nuova();o.uu=[...lin(0,.03,l?3:6,1.3),...lin(.03,.3,l?4:12).slice(1),...lin(.3,.86,l?4:10).slice(1),...lin(.86,.96,l?1:5).slice(1),...(l?[.985,1]:[.972,.985,.993,.997,1])];tubo(b,{...o,na:l?6:16,nb:l?6:16});occhi(b,o,{u:.115,th:1.40,r:.0245,sp:.34,dir:[1,.03,.12],ns:l?8:18,nr:l?3:6,pal:l?0:.55,kv:1.1,largo:.25});
 for(const i of[0,1])ala(b,{k0:P.dv[i].k0,n:6,len:.92,av:f=>.22-.12*f-.14*pow(f,4),ind:f=>-.22-.01*f+.16*pow(f,3),sp:f=>.034*(1-f*.85),ns:l?5:12,nc:l?2:5,sg:1,R:FO.a});
 for(const i of[0,1])ala(b,{k0:P.pe[i].k0,n:3,len:.27,av:f=>.105*Math.sqrt(1-f*f*.98),ind:f=>-.105*Math.sqrt(1-f*f*.98),sp:f=>.008*(1-f*.7),ns:l?3:7,nc:l?2:4,sg:i?1:-1,R:FO.p});return finita(b)};
const D=V(),U=V(),q=V();
registra('luna',{L:2,n:26,geo,raggio:1.6,grana:[9,7,.55],ira:[.9,.9,.9],orlo:.1,rilievo:1.2,cer:[-.02*o.L,o.zh-.03*o.L],apre:.5,lampo:.09,cap:[capDa(o,8)],boc:sul(o,.005,0,-.012),deb:[],
 anima(b,dt,st){spina(b,dt,st,b._a??={n:8,A0:.01,A1:.10,nw:.3,f0:.18,fv:.4,p:1.5,rig:.4,piega:.4,piegaV:.3,rollio:.5});const am=(1-b.mo)*mx(.5,1,ss(0,1,b.v));b._f=(b._f||0)+dt*(1.5+b.v*2.2);
  for(const i of[0,1]){const s=i?-1:1;battePinna(b,P.dv[i],(1-.74)*7,q.set(0,s*.30*o.L,0),D.set(0,s,-.16).normalize(),U.set(s,0,0),.92,f=>am*(.55*sin(b._f-f*1.3)*(.35+.65*f))+b.mo*.5*f,f=>am*.45*cos(b._f-f)*f);
   battePinna(b,P.pe[i],(1-.30)*7,q.set(s*.098*o.L,-.01*o.L,0),D.set(s*.34,.50,-.75).normalize(),U.set(s,0,.3).normalize(),.27,f=>.15+am*.55*sin(b.t*4.4+i)*f,0)}}});}
/* ── razze: due ali che si uniscono in mezzo al corpo, coda sulla spina ── */
const RZ={su:[0,0,.498,.70],giu:[.502,0,1,.70]};
const mosRazza=(nome,c)=>{const{ss,mx,cl,ru,lin,nuova,tubo,occhi,finita,spina,capDa,registra,uv,FO,ala,battePinna}=MOS,{sin,cos,PI,exp,pow,max,min}=Math,o=c.o,NW=c.nw,K1=o.n,K2=K1+2*NW,co=c.corna,uz=o.zh/o.L,kz=(1-uz)*(o.n-1);
 const geo=l=>{const b=nuova();o.uu=l?lin(c.cu,1,7):lin(c.cu,1,18);tubo(b,{...o,na:l?3:6,nb:l?3:6,R:FO.p});for(const i of[0,1])ala(b,{k0:K1+i*NW,n:NW,len:c.ap,av:c.av,ind:c.ind,sp:c.sp,ns:l?9:26,nc:l?4:11,sg:i?1:-1,es:c.es||1,sotto:c.sotto,uv:(f,q,la)=>uv(la>0?RZ.su:RZ.giu,f,q)});c.poi?.(b,o,l,{K2,kz});return finita(b)};
 const D=new T.Vector3(),U=new T.Vector3(),q=new T.Vector3(),N=NW,cw=[0,1].map(i=>{const sg=i?1:-1,r={k0:K1+i*NW,n:NW,rx:[],ry:[],xo:[]};for(let j=0;j<NW;j++){const f=j/(NW-1);r.rx.push(Math.max(.01,(c.av(f)-c.ind(f))*.5));r.ry.push(c.sp(f)*.36+.004);r.xo.push((c.av(f)+c.ind(f))*.5*sg)}return r});
 registra(nome,{L:o.L,n:K2+(co?2*co.n:0),geo,foglio:nome,raggio:o.L*.8,grana:c.grana,ira:c.ira||[.8,.8,.8],orlo:.08,rilievo:c.ril||1,ruv:c.ruv,lampo:c.lampo,cap:[...cw,capDa(o,o.n)],boc:[kz,0,c.bo[1],c.bo[2]],deb:c.deb(kz),
  nasce(b){if(c.scossa)b.scossa=()=>{b._sc=1}},
  anima(b,dt,st){spina(b,dt,st,b._a??={n:o.n,...c.moto});const mo=b.mo,am=(1-mo)*mx(c.ali[0],c.ali[1],ss(0,2,b.v))+b.ar*.5;b._f=(b._f||0)+dt*(c.fr[0]+b.v*c.fr[1]+b.ar*7)*(1-mo*.8);const x=b._f,R=b.rig,p0=R.p[Math.round(kz)];
   for(const i of[0,1]){const s=i?-1:1;battePinna(b,{k0:K1+i*N,n:N},kz,q.set(0,0,0),D.set(s,0,0),U.set(0,1,0),c.ap,f=>{const g=pow(f,.8);return(am*c.amp*sin(x-f*c.rit)*g+c.died*f-b.gi*s*.35*f*(1-mo)-mo*.55*f*f+b.con*.7*f*(s===b.lato?1:.4))},f=>am*c.tor*cos(x-f*c.rit)*f)}
   if(co)for(const i of[0,1]){const s=i?-1:1;battePinna(b,{k0:K2+i*co.n,n:co.n},kz,q.set(co.P[0]*s,co.P[1],co.P[2]),D.set(co.D[0]*s,co.D[1],co.D[2]).normalize(),U.set(s*.9,.42,0).normalize(),co.len,f=>-.30*f+.10*sin(b.t*1.1+i),0)}
   if(b._sc){b._sc=Math.max(0,b._sc-dt*1.5);const f=(.5+.5*sin(b.t*90))*(.4+.6*Math.random())*b._sc;if(b._sc>.02){b.lampo=f*1.2;b.U.mC.value.set(0,.02*b.s,.05*b.s,f);b.U.mR.value.y=.30*b.s}}}})};
{const{tab,mx,ss,occhi,ala,uv,FO,vt,quad}=MOS,{sin,cos,PI,pow,max,min,sqrt}=Math;
/* torpedine nera: disco carnoso, coda corta con due dorsali e pala; b.scossa() la accende */
const av=tab([[0,.280],[.15,.283],[.35,.278],[.6,.238],[.8,.165],[.93,.075],[1,-.03]]),ind=tab([[0,-.330],[.15,-.330],[.35,-.300],[.6,-.232],[.8,-.170],[.93,-.110],[1,-.045]]),sp=tab([[0,.155],[.12,.150],[.35,.140],[.6,.125],[.85,.085],[.96,.050],[1,.018]]);
const o={L:1,zh:.29,n:12,S:tab([[0,.02,-.02,.05,.5,1],[.45,.030,-.028,.090,.5,1],[.58,.034,-.030,.072,.5,1],[.70,.028,-.024,.044,.5,1],[.85,.018,-.017,.021,.5,1],[.95,.012,-.012,.010,.5,1],[1,.004,-.004,.003,.5,1]])};
mosRazza('torpedine',{o,cu:.45,nw:5,ap:.335,av:f=>av(f)[0],ind:f=>ind(f)[0],sp:f=>sp(f)[0],es:.72,sotto:.62,grana:[10,10,.4],ruv:.95,lampo:.06,scossa:1,bo:[0,-.02,.25],ali:[.35,1],fr:[1.6,2.2],amp:.16,rit:1.6,tor:.10,died:-.10,
 deb:k=>[{n:'Cervello',k:3,r:.040,at:[k,0,.035,.17]},{n:'Organo elettrico',k:2,r:.075,at:[k,.17,.02,.06]},{n:'Organo elettrico',k:2,r:.075,at:[k,-.17,.02,.06]},{n:'Coda',k:1.2,r:.05,at:[1.5,0,0,0]}],
 moto:{A0:0,A1:.95,nw:.8,f0:.25,fv:.9,p:1.3,q0:.35,vp:1,rig:.52,piega:1.2,piegaV:.4,rollio:.3},
 poi(b,o,l,{kz}){occhi(b,o,{P:[.052,.052,.165],k:kz,dir:[.45,1,.35],r:.0088,sp:.55,ns:l?6:12,nr:l?2:4,pal:l?0:.8,largo:.4,tp:[.09,.17]});const f=(u0,h,la,c0,c1)=>MOF.dorsale(b,o,{lato:la,h,giu:.012,av:f=>u0+c0*.5*f+.012*f*f,ind:f=>u0+c0-(c0*.25)*f*f*f+c1*f,sp:f=>.014*(1-f*.7),ns:l?3:7,nc:l?2:3,R:FO.a});f(.655,.062,1,.075,.02);f(.785,.050,1,.065,.02);f(.905,.055,1,.095,.012);f(.905,.045,-1,.095,.012)}});
/* mobula (manta del Mediterraneo): ali a falce, due corna davanti alla bocca, coda a frusta */
const a2=tab([[0,.600],[.10,.600],[.155,.575],[.21,.500],[.35,.440],[.55,.300],[.75,.060],[.90,-.190],[1,-.400]]),i2=tab([[0,-.640],[.10,-.650],[.18,-.600],[.32,-.440],[.5,-.290],[.7,-.225],[.86,-.290],[1,-.420]]),s2=tab([[0,.330],[.10,.310],[.18,.235],[.30,.150],[.5,.085],[.75,.040],[1,.008]]);
const m={L:3.1,zh:.62,n:14,S:tab([[0,.01,-.01,.03,.5,1],[.35,.012,-.012,.022,.5,1],[.42,.010,-.010,.014,.5,1],[.6,.0045,-.0045,.005,.5,1],[.85,.0022,-.0022,.0024,.5,1],[1,.0008,-.0008,.0008,.5,1]])},H={n:4,len:.27,P:[.205,-.02,.50],D:[-.12,-.10,1]};
mosRazza('manta',{o:m,cu:.36,nw:9,ap:1.52,av:f=>a2(f)[0],ind:f=>i2(f)[0],sp:f=>s2(f)[0],sotto:.75,grana:[14,14,.22],ruv:.8,lampo:.15,bo:[0,-.02,.57],ali:[.55,1],fr:[1.2,.95],amp:.72,rit:1.15,tor:.24,died:.05,corna:H,deb:()=>[],
 moto:{A0:0,A1:.10,nw:.5,f0:.12,fv:.25,p:1.6,rig:.42,piega:.7,piegaV:.5,rollio:.75},
 poi(b,o,l,{K2,kz}){occhi(b,o,{P:[.318,.004,.512],k:kz,dir:[.86,.06,.52],r:.0125,sp:.80,ns:l?7:14,nr:l?2:5,pal:l?0:.55,largo:.25,tp:[.12,.30]});for(const i of[0,1])ala(b,{k0:K2+i*H.n,n:H.n,len:H.len,av:f=>.062*sqrt(1-f*f*.93),ind:f=>-.062*sqrt(1-f*f*.93),sp:f=>.030*(1-f*.55),ns:l?3:7,nc:l?2:4,sg:i?1:-1,uv:(f,q,la)=>uv(la>0?RZ.su:RZ.giu,.04+.10*q,.10+.12*f)});
  MOF.dorsale(b,o,{lato:1,h:.030,giu:.004,av:f=>.355+.018*f,ind:f=>.400+.006*f,sp:f=>.006*(1-f*.7),ns:l?2:5,nc:l?2:3,R:FO.a})}});}
/* ── tartaruga comune ── */
{const{ss,mx,cl,ru,tab,lin,nuova,tubo,occhi,finita,registra,uv,FO,ala,battePinna,capDa,sul}=MOS,{sin,cos,PI,exp,pow,max,min}=Math;
const o={L:.80,zh:.42,n:4,S:tab([[0,.055,-.050,.10,.4,1],[.012,.075,-.070,.16,.4,.95],[.06,.115,-.092,.245,.38,.9],[.18,.170,-.105,.345,.36,.9],[.36,.212,-.108,.415,.34,.9],[.52,.215,-.105,.405,.34,.9],[.70,.172,-.092,.325,.34,.9],[.85,.110,-.070,.205,.36,.92],[.95,.052,-.040,.090,.4,1],[1,.012,-.010,.020,.4,1]])};
o.gonf=(r,u,th,s)=>{r[1]+=.010*o.L*exp(-((th/.10)**2))*ss(.05,.2,u)*ss(1,.8,u);const m=exp(-(((th-1.36)/.16)**2));r[0]+=s*m*.018*o.L*(1+.35*sin(u*75)*ss(.4,.7,u));r[1]+=m*.006*o.L};
const T1={L:.36,zh:.36,k0:4,n:4,R:FO.a,S:tab([[0,.010,-.075,.010,.6,1],[.015,.055,-.110,.040,.6,1],[.06,.105,-.135,.080,.55,.95],[.16,.175,-.170,.150,.48,.95],[.32,.235,-.205,.225,.46,.92],[.48,.225,-.205,.240,.46,.92],[.62,.180,-.175,.190,.5,1],[.78,.155,-.150,.165,.5,1],[1,.160,-.150,.175,.5,1]])};
const A=[{k0:8,n:6},{k0:14,n:6}],P=[{k0:20,n:3},{k0:23,n:3}];
const geo=l=>{const b=nuova();o.uu=l?lin(0,1,9):[0,.006,.02,.045,.08,...lin(.12,.88,16),.92,.96,.985,1];tubo(b,{...o,na:l?5:14,nb:l?3:8});T1.uu=l?lin(0,1,6):[0,.01,.03,.06,.10,.15,.21,.28,.36,.44,.52,.6,.7,.85,1];tubo(b,{...T1,na:l?3:8,nb:l?3:7});
 occhi(b,T1,{u:.215,th:1.18,r:.040,sp:.38,dir:[1,.28,.35],ns:l?7:14,nr:l?2:5,pal:l?0:.7,ovale:.12,kv:1,largo:.3});
 for(const i of[0,1]){ala(b,{k0:A[i].k0,n:6,len:.52,av:f=>.062+.030*sin(min(1,f*2.2)*PI*.5)-.115*pow(f,2.6),ind:f=>-.066-.004*f+.012*pow(f,4)-.03*sin(f*PI)*(1-f*.3)+.028*pow(f,8),sp:f=>.044*(1-f*.8),ns:l?5:14,nc:l?2:5,sg:i?1:-1,R:FO.p});ala(b,{k0:P[i].k0,n:3,len:.25,av:f=>.055+.02*sin(f*PI)-.05*pow(f,4),ind:f=>-.055-.045*f+.10*pow(f,5),sp:f=>.028*(1-f*.75),ns:l?3:7,nc:l?2:4,sg:i?1:-1,R:FO.p})}return finita(b)};
const D=new T.Vector3(),U=new T.Vector3(),q=new T.Vector3(),c_=new T.Vector3(),e_=new T.Vector3(),Q=new T.Quaternion(),Q2=new T.Quaternion(),AX=new T.Vector3(1,0,0),AZ=new T.Vector3(0,0,1);
registra('tartaruga',{L:1.1,n:26,geo,raggio:.9,grana:[16,10,.3],ira:[.9,.9,.9],orlo:.05,rilievo:1.2,lampo:.05,cap:[capDa(o,4),capDa(T1,4,4)],boc:[6.8,0,-.02,0],deb:[],
 anima(b,dt,st){const R=b.rig,s=b.s,mo=b.mo;b.ph+=dt*(1.5+b.v*2.4)*(1-mo*.9);const x=b.ph,am=(1-mo)*mx(.4,1,ss(0,.7,b.v)),pw=sin(x);
  Q.setFromAxisAngle(AZ,mo*2.9-b.gi*.35*(1-mo));Q2.setFromAxisAngle(AX,-b.su*.3+.05*sin(x-.8)*am);Q.multiply(Q2);for(let i=0;i<4;i++){R.p[i].set(0,.012*s*sin(x-1.2)*am,(o.zh-o.L+o.L*i/3)*s).applyQuaternion(Q);R.u[i].set(0,1,0).applyQuaternion(Q);c_.set(0,0,0)}R.telaio(0,4);
  c_.set(0,.02*s,.36*s).applyQuaternion(Q);for(let i=0;i<4;i++){const f=i/3,ya=-b.gi*.5*f+ru(b.t*.5,3)*.18*f,pi=.10*f+b.su*.2*f-mo*.5*f+.05*sin(x)*f;D.set(sin(ya),sin(pi),cos(ya)).normalize().applyQuaternion(Q);if(i)c_.addScaledVector(D,T1.L*s/3);R.p[4+i].copy(c_);R.u[4+i].set(0,1,0).applyQuaternion(Q)}R.telaio(4,4);
  for(const i of[0,1]){const k=i?-1:1;battePinna(b,A[i],2.55,q.set(k*.235,-.005,.03),D.set(k*.92,-.12,-.18-.30*cos(x)*am).normalize(),U.set(k*.12,1,0).normalize(),.52,f=>am*(.85*sin(x-f*.9)*(.45+.55*f)+.12)-mo*.6*f+(1-am)*.1+b.con*.5,f=>am*.55*cos(x-f*.6)*(.4+.6*f));
   battePinna(b,P[i],.55,q.set(k*.13,-.02,0),D.set(k*.62,-.10,-1).normalize(),U.set(0,1,0),.25,f=>am*.25*sin(x*.5+i*3.1)*f-mo*.4*f,0)}}});}
/* ── medusa luminosa (Pelagia): vetro rosato, campana che pulsa, tentacoli e braccia arricciate. Sta con la cupola verso +y ── */
{const{ss,mx,cl,ru,tab,lin,nuova,finita,registra,uv,vt,quad}=MOS,{sin,cos,PI,exp,pow,max,min}=Math,NB=6,NT=9,NO=8,rb=.085,hb=.10,LT=.95,LO=.42,K1=NB,K2=K1+8*NT,M={c:[0,.005,1,.495],b:[0,.51,.62,.99],t:[.64,.51,.99,.99]};
const geo=l=>{const b=nuova(),na=l?10:28,pr=[];/* profilo: dalla cupola all'orlo, poi il sotto */for(let i=0;i<=9;i++){const a=i/9*PI*.56;pr.push([sin(a)*rb,hb*.30+cos(a)*hb*.70,i/9*.70,0])}for(let i=1;i<=6;i++){const a=(1-i/6)*PI*.54;pr.push([sin(a)*rb*.86,hb*.27+cos(a)*hb*.46,.70+i/6*.29,1])}
 b.gr++;const I=pr.map(([r,y,t],i)=>{const row=[];for(let j=0;j<=na;j++){const a=j/na*2*PI,lo=(t>.62&&t<.76)?1+.05*cos(a*16):1,q=uv(M.c,j/na,t),z=cl(y,0,hb*.999);row.push(vt(b,cos(a)*r*lo,sin(a)*r*lo,z,q[0],q[1],min(z/hb*(NB-1),NB-1.001),0,z))}return row});for(let i=0;i<I.length-1;i++)for(let j=0;j<na;j++)quad(b,I[i][j],I[i][j+1],I[i+1][j],I[i+1][j+1],0);
 for(let c=0;c<8;c++){b.gr++;const nt=l?10:22,J=[];for(let i=0;i<=nt;i++){const t=i/nt,r=.0021*(1-.75*t)+.0003,z=t*LT,row=[];for(let j=0;j<=4;j++){const a=j/4*2*PI,q=uv(M.t,j/4,t);row.push(vt(b,cos(a)*r,sin(a)*r,z,q[0],q[1],K1+c*NT+min(t*(NT-1),NT-1.001),0,z))}J.push(row)}for(let i=0;i<nt;i++)for(let j=0;j<4;j++)quad(b,J[i][j],J[i][j+1],J[i+1][j],J[i+1][j+1],0)}
 for(let c=0;c<4;c++)for(const k of[0,1]){b.gr++;const nt=l?10:34,J=[];for(let i=0;i<=nt;i++){const t=i/nt,w=.020*(1-.55*t)*(.65+.35*sin(t*8+c))*ss(-.05,.08,t)*ss(1.02,.85,t),z=t*LO,row=[];for(let j=0;j<=4;j++){const x=j/4*2-1,ar=.55*x*x*sin(t*70+c+x*2+k)*w,q=uv(M.b,t,j/4);row.push(vt(b,k?ar:x*w,k?x*w:ar,z,q[0],q[1],K2+c*NO+min(t*(NO-1),NO-1.001),0,z))}J.push(row)}for(let i=0;i<nt;i++)for(let j=0;j<4;j++)quad(b,J[i][j],J[i][j+1],J[i+1][j],J[i+1][j+1],0)}
 return finita(b)};
registra('medusa',{L:.55,n:K2+4*NO,geo,raggio:1.1,vetro:1,grana:[12,8,.25],ira:[1.35,1.0,1.5],orlo:.5,rilievo:1,ruv:.8,lampo:.04,cap:[{k0:0,n:NB,rx:[.085,.085,.08,.072,.055,.02],ry:[.085,.085,.08,.072,.055,.02]}],boc:[0,0,0,0],deb:[],
 anima(b,dt,st){const R=b.rig,s=b.s,mo=b.mo;b.ph+=dt*(.62+b.v*.5)*(1-mo);const f=b.ph%1,pu=ss(0,.22,f)*(1-ss(.26,.9,f)),Yv=b._y??=new T.Vector3(),X=b._x??=new T.Vector3(),Zv=b._z??=new T.Vector3(),p=b._p??=new T.Vector3(),d=b._d??=new T.Vector3();
  Yv.set(ru(b.t*.35,1)*.22-b.gi*.3,1,ru(b.t*.31,4)*.22+min(1,b.v)*.5).normalize();X.set(1,0,0).addScaledVector(Yv,-Yv.x).normalize();Zv.crossVectors(X,Yv);
  for(let i=0;i<NB;i++){const q=i/(NB-1);R.p[i].copy(Yv).multiplyScalar((hb*(q-.35)*(1+.16*pu)+pu*.012)*s);R.u[i].copy(X);R.w[i]=1+(-.34*pu+.06*(1-pu))*pow(1-q,1.3)+mo*.1}R.telaio(0,NB);
  const catena=(k0,n,len,r,az,on,st_,su)=>{const sg=len*s/(n-1),c=cos(az),q=sin(az);p.copy(Yv).multiplyScalar(hb*(su-.35)*(1+.16*pu)*s).addScaledVector(X,c*r*s).addScaledVector(Zv,q*r*s);for(let i=0;i<n;i++){const t=i/(n-1),h=R.p[k0+i],a=on*t*sin(b.t*1.1+az*2.3-t*4.5),e=on*t*cos(b.t*.83+az*1.7-t*3.7);if(i){d.copy(Yv).multiplyScalar(-1).addScaledVector(X,a+c*(st_*(1-pu*.9)*(1-t))-b._vx*t).addScaledVector(Zv,e+q*(st_*(1-pu*.9)*(1-t))-(b._vz)*t).normalize();p.addScaledVector(d,sg*(.92+.1*pu))}h.copy(p);R.u[k0+i].set(c,0,q).applyAxisAngle(Yv,t*1.5*sin(az*3+b.t*.3))}R.telaio(k0,n)};
  b._vx=-b.gi*.5;b._vz=min(1.2,b.v*1.4);for(let c=0;c<8;c++)catena(K1+c*NT,NT,LT*(.75+.25*sin(c*5.1)),rb*R.w[0]*.93,c/8*2*PI,.55,.55,.20);for(let c=0;c<4;c++)catena(K2+c*NO,NO,LO,.018,(c+.5)/4*2*PI,.35,.25,.62);
  b.U.mI&&(b.ir=max(b.ir,.25+.25*sin(b.t*1.3)**2))}});}
/* sciame di meduse a istanze: una chiamata sola. punge(p,r) -> indice della medusa toccata o -1 */
const mosMeduse=(n,opz={})=>{const{ss}=MOS,g=new T.Group(),q=new T.InstancedBufferGeometry(),P=[],U=[],K=[],I=[],{sin,cos,PI}=Math,R=opz.raggio||7,cen=new T.Vector3(),NA=12;
 for(let i=0;i<=8;i++){const a=(i<=5?i/5*.56:(1-(i-5)/3*.8)*.54)*PI,r=i<=5?1:.84;for(let j=0;j<=NA;j++){const w=j/NA*2*PI;P.push(cos(w)*sin(a)*r,.35+cos(a)*(i<=5?.85:.52),sin(w)*sin(a)*r);U.push(j/NA,.005+.49*(i<=5?i/5*.7:.7+(i-5)/3*.29));K.push(0,0)}}for(let i=0;i<8;i++)for(let j=0;j<NA;j++){const a=i*(NA+1)+j;I.push(a,a+1,a+NA+1,a+1,a+NA+2,a+NA+1)}
 for(let c=0;c<12;c++){const te=c<8,nt=te?9:9,w0=te?.022:.17,az=te?c/8*2*PI:(c-7.5)/4*2*PI,r=te?.93:.12,L=te?8:4,b0=P.length/3;for(let i=0;i<=nt;i++){const t=i/nt;for(const s of[-1,1]){const w=s*w0*(1-t*.6)*(te?1:.7+.3*sin(t*22+c));P.push(cos(az)*r-sin(az)*w,.30-t*L,sin(az)*r+cos(az)*w);U.push(te?.8:.62*t,te?.51+.48*t:.75+s*.23);K.push(t,az+(te?0:2))}}for(let i=0;i<nt;i++){const a=b0+i*2;I.push(a,a+1,a+2,a+1,a+3,a+2)}}
 q.setAttribute('position',new T.Float32BufferAttribute(P,3));q.setAttribute('uv',new T.Float32BufferAttribute(U,2));q.setAttribute('mk',new T.Float32BufferAttribute(K,2));q.setIndex(I);q.computeVertexNormals();
 const A=new Float32Array(n*4),F=new Float32Array(n*2),S=[];for(let i=0;i<n;i++){const u=Math.random()*2*PI,r=R*Math.sqrt(Math.random()),y=(Math.random()-.5)*R*.9;S.push({x:cos(u)*r,y,z:sin(u)*r,f:Math.random()});F[i*2]=S[i].f;F[i*2+1]=.8+Math.random()*.45;A[i*4+3]=(.045+Math.random()*.05)*(opz.s||1)}
 const iA=new T.InstancedBufferAttribute(A,4);iA.setUsage(T.DynamicDrawUsage);q.setAttribute('mi',iA);q.setAttribute('mf',new T.InstancedBufferAttribute(F,2));q.instanceCount=n;
 const u={mt:{value:0}},m=new T.MeshStandardMaterial({color:0xffffff,roughness:.35,transparent:true,depthWrite:false,side:T.DoubleSide});MOS.fogli('medusa').then(t=>{m.map=t.c;m.needsUpdate=true});m.customProgramCacheKey=()=>'mosmed';
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader='uniform float mt;attribute vec2 mk,mf;attribute vec4 mi;\n'+s.vertexShader.replace('#include <begin_vertex>',`vec3 transformed=position;{float f=fract(mt*mf.y*.62+mf.x),p=smoothstep(0.,.22,f)*(1.-smoothstep(.26,.9,f)),t=mk.x;transformed.xz*=1.+(mk.y==0.&&t==0.?-.34*p*(1.-clamp(position.y/1.2,0.,1.)):-.3*p*(1.-t));transformed.y+=p*.14*(1.-t);float a=mt*1.1+mk.y*2.3+mf.x*20.;transformed.xz+=t*vec2(sin(a-t*4.5),cos(a*.8-t*3.7))*1.1;vec2 q=vec2(sin(mt*.3+mf.x*40.),cos(mt*.27+mf.x*31.))*.22;transformed.xz+=q*transformed.y;transformed=transformed*mi.w+mi.xyz;}`);
  s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','{float f=1.-abs(dot(normal,normalize(vViewPosition)));diffuseColor.a=clamp(mix(diffuseColor.a-.3,1.,f*f*.8),.10,.95);outgoingLight+=diffuseColor.rgb*vec3(.20,.12,.24)*(.4+f);}\n#include <opaque_fragment>')};
 const M=opz.sotto!==false&&typeof sottoM==='function'?sottoM(m)||m:m,me=new T.Mesh(q,M);me.frustumCulled=false;me.renderOrder=6;g.add(me);let t=Math.random()*50;const w=new T.Vector3();
 const o={g,n,mat:M,raggio:R,centro:cen,pos:(i,out)=>out.set(A[i*4],A[i*4+1],A[i*4+2]).add(g.position),punge(p,r=.25){for(let i=0;i<n;i++){o.pos(i,w);const e=A[i*4+3],dy=p.y-w.y;if(Math.hypot(p.x-w.x,p.z-w.z)<r+e*1.6&&dy<r+e*1.3&&dy>-r-e*6)return i}return-1},passo(dt){t+=dt;u.mt.value=t;for(let i=0;i<n;i++){const s=S[i];A[i*4]=cen.x+s.x+sin(t*.11+i)*.6;A[i*4+1]=cen.y+s.y+sin(t*.17+i*2.1)*.5+.06*sin((t*F[i*2+1]*.62+F[i*2])*2*PI);A[i*4+2]=cen.z+s.z+cos(t*.09+i*1.3)*.6}iA.needsUpdate=true},via(){q.dispose();m.dispose();g.removeFromParent()}};o.passo(0);return o};
/* squalo da superficie: serve solo alle pinne viste da bordo (gli squali veri stanno in bestie.js) */
{const{tab,lin,sul}=MOS,{sin,PI,pow}=Math,o={L:4.4,zh:2.2,n:16,S:tab([[0,.001,-.006,.004,.5,1],[.02,.014,-.016,.022,.5,1],[.08,.036,-.034,.044,.5,1],[.2,.064,-.060,.062,.5,1],[.36,.078,-.074,.068,.5,1],[.55,.060,-.062,.050,.5,1],[.75,.032,-.034,.026,.5,1],[.9,.016,-.016,.014,.5,1],[1,.010,-.010,.005,.5,1]])};
const{nuova,tubo,occhi,finita,spina,capDa,registra,FO,mx,ss}=MOS,pe={k0:16,n:4,u:.27,x:.052,y:-.036,len:.17,av:f=>.045-.125*f,ind:f=>-.045-.085*f+.030*pow(f,2),sp:f=>.012*(1-f*.8),D:[.88,-.32,-.25],U:[.3,.95,0]};
registra('squalo_',{L:4.4,n:24,foglio:'squalo',raggio:3,grana:[20,10,.3],orlo:.05,cap:[capDa(o,16)],boc:sul(o,.05,0,-.03),deb:[],ruv:.9,lampo:.1,geo(l){const b=nuova();o.uu=[...lin(0,.12,7,1.3),...lin(.12,1,18).slice(1)];tubo(b,{...o,na:7,nb:5});
 MOF.dorsale(b,o,{lato:1,h:.105,av:f=>.355+.085*pow(f,1.1),ind:f=>.470-.030*f+.012*f*f-.012*sin(f*PI),sp:f=>.013*(1-f*.8),ns:10,nc:4,R:FO.p});MOF.dorsale(b,o,{lato:1,h:.022,av:f=>.775+.02*f,ind:f=>.805+.012*f,sp:f=>.005,ns:3,nc:2,R:FO.p});MOF.dorsale(b,o,{lato:1,h:.150,av:f=>.935+.115*f,ind:f=>1.0+.080*f-.012*sin(f*PI),sp:f=>.010*(1-f*.8),ns:9,nc:3,R:FO.p});MOF.dorsale(b,o,{lato:-1,h:.095,av:f=>.935+.060*f,ind:f=>1.0+.02*f-.02*sin(f*PI),sp:f=>.009*(1-f*.8),ns:6,nc:3,R:FO.p});MOF.coppia(b,o,{R:FO.a,ns:7,nc:4,...pe},0);return finita(b)},
 anima(b,dt,st){spina(b,dt,st,b._a??={n:16,A0:.02,A1:.60,nw:.85,f0:.35,fv:.85,p:1.5,q0:.55,vp:.8,rig:.12,piega:.8,rollio:.5});MOF.batti(b,o,pe,f=>-.08*f+.04*sin(b.t*1.3),0)}});MOS.squalo=BESTIE.squalo_;delete BESTIE.squalo_;}
/* ── pinne viste da bordo: un animale vero a fior d'acqua (il mare copre quel che sta sotto), con scia di schiuma e spruzzi.
   mosPinna(tipo,{acqua:(x,z)=>quota,s}) tipo: squalo orca delfino capodoglio albino coda (il capodoglio che s'immerge alzando la coda).
   passo(dt,x,z,rotta,k,y): y quota dell'acqua (se non c'e' acqua()), k 0..1 quanto sta fuori ── */
const mosPinna=(()=>{const{ss,mx,cl}=MOS,{sin,cos,PI,min,max,random}=Math;const T_={squalo:{m:'squalo_',s:1,fu:.62,v:1.6,la:.55},orca:{m:'orca',s:1,fu:.52,v:3.2,la:.9,giro:7.5},delfino:{m:'delfino',s:1,fu:.55,v:3.6,la:.4,giro:3.4},capodoglio:{m:'capodoglio',s:1,fu:.42,v:1.4,la:1.7,giro:15},albino:{m:'capodoglio',tin:'albino',s:1.14,fu:.42,v:1.4,la:1.9,giro:15},coda:{m:'capodoglio',s:1,fu:.42,v:1.2,la:2,coda:1}},alt={squalo_:.36,orca:.66,delfino:.24,capodoglio:1.0};
let sch=null;const schiuma=()=>sch??=(()=>{const t=cv(128,256,(g,w,h)=>{g.clearRect(0,0,w,h);for(let i=0;i<520;i++){const y=random()*h,b=.5+.5*Math.abs(random()*2-1),x=w*.5+(random()<.5?-1:1)*b*w*.42*random()**.35,r=1+random()*5;g.fillStyle=`rgba(255,255,255,${.05+random()*.22})`;g.beginPath();g.arc(x,y,r,0,7);g.fill()}},1);t.wrapS=T.ClampToEdgeWrapping;t.wrapT=T.RepeatWrapping;return t})();
return(tipo='squalo',opz={})=>{const c=T_[tipo]||T_.squalo,g=new T.Group(),s=c.s*(opz.s||1),p={g,tipo,b:null,su:0,soffia:0},N=22,P=new Float32Array(N*6),UV=new Float32Array(N*4),CO=new Float32Array(N*8),I=[];for(let i=0;i<N-1;i++){const a=i*2;I.push(a,a+2,a+1,a+1,a+2,a+3)}for(let i=0;i<N;i++){UV[i*4+2]=1;UV[i*4+1]=UV[i*4+3]=i*.35}
 const q=new T.BufferGeometry();q.setAttribute('position',new T.BufferAttribute(P,3));q.setAttribute('uv',new T.BufferAttribute(UV,2));q.setAttribute('color',new T.BufferAttribute(CO,4));q.setAttribute('normal',new T.BufferAttribute(new Float32Array(N*6).map((_,i)=>i%3===1?1:0),3));q.setIndex(I);const mS=new T.MeshStandardMaterial({map:schiuma(),transparent:true,depthWrite:false,vertexColors:true,roughness:1,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4}),sc=new T.Mesh(q,mS);sc.frustumCulled=false;sc.renderOrder=3;g.add(sc);
 const Bs=c.m==='squalo_'?MOS.squalo:BESTIE[c.m];p.carica=()=>Bs.carica().then(()=>{if(p.morta)return;p.b=Bs.crea({s,tin:c.tin,lod:mobile||lv>=4?1:0});g.add(p.b.g);p.b.g.visible=false});p.pronta=p.carica().catch(()=>{});
 const H=[],w=new T.Vector3(),W=opz.acqua;let t=random()*9,acc=0,fase=opz.fase??random();
 p.mat=[mS];p.passo=(dt,x,z,rotta,k=1,y=0)=>{dt=min(dt,.1);t+=dt;const A=(a,b)=>W?W(a,b):y,y0=A(x,z),b=p.b,fx=sin(rotta),fz=cos(rotta);let fuori=0;
  if(b){b.g.visible=k>.01;const h=alt[c.m]*s,L=b.L;let dy,be=0;
   if(c.coda){/* s'inarca, poi la coda si alza dritta e scivola giu' */fase=min(1,fase>1?0:fase+dt*.085*(k>.05?1:0));if(k<.02)fase=0;const f=fase,a=ss(.08,.62,f)*1.28;be=a;dy=-h*.55-ss(.62,1,f)*L*.42-L*.02+sin(a)*L*.155;b.g.rotation.set(a,rotta,0,'YXZ');fuori=ss(.1,.4,f)*(1-ss(.85,1,f))}
   else if(c.giro){/* emerge, respira, inarca il dorso e torna sotto */fase=(fase+dt/c.giro)%1;const f=fase,e=ss(0,.16,f)*(1-ss(.42,.64,f));be=(f<.64?(ss(.10,.5,f)*.34-.17):0)*(c.m==='capodoglio'?.35:1);dy=mx(-h*2.3-L*.02,-h*.42,e*k)+.03*sin(t);b.g.rotation.set(be,rotta,0,'YXZ');fuori=e*k;if(f>.13&&f<.20&&!p._so){p._so=1;p.soffia=.9}if(f>.6)p._so=0}
   else{dy=mx(-h*2.6,-h*1.0+.045*sin(t*1.7),k);b.g.rotation.set(.03*sin(t*.9),rotta+.05*sin(t*1.1),0,'YXZ');fuori=k}
   b.g.position.set(x,y0+dy,z);b.passo(dt,{v:c.v*(c.coda?.5:1),su:0,gira:0});p.su=fuori;
   /* soffio: alto e dritto per orca e delfino, basso, storto in avanti e a sinistra per il capodoglio */
   if(p.soffia>0){p.soffia-=dt;if(b.soffio&&typeof emit==='function'&&!opz.asciutto){b.soffio(w);const ca=c.m==='capodoglio',n=ca?16:c.m==='orca'?11:4,vy=(ca?6.2:c.m==='orca'?6.5:2.6)*(.5+p.soffia*.6);for(let i=0;i<n;i++){const r=ca?1.5:.6,li=ca?2.6:0;emit(w.x+(random()-.5)*.3,w.y+random()*.4,w.z+(random()-.5)*.3,fx*(ca?3.4:.4)+fz*li+(random()-.5)*r,vy*(.55+random()*.6),fz*(ca?3.4:.4)-fx*li+(random()-.5)*r,1.5+random()*.6,0)}}}
   /* spruzzi dove la pelle taglia l'acqua */
   if(fuori>.15&&typeof emit==='function'&&!opz.asciutto){acc+=dt*fuori*(c.la*26)*(lv>=5?.35:1);while(acc>1){acc--;const u=(random()-.35)*L*.18,l=(random()<.5?-1:1)*c.la*.35*random(),px=x+fx*u+fz*l,pz=z+fz*u-fx*l;emit(px,A(px,pz)+.05,pz,fz*l*2.2+fx*c.v*.25,.7+random()*1.5*c.la,-fx*l*2.2+fz*c.v*.25,.55+random()*.4,random()<.35)}}}
  /* scia: il percorso degli ultimi secondi, sempre piu' larga e rada */
  const h0=H[0];if(!h0||Math.hypot(h0.x-x,h0.z-z)>.35+c.la*.35){const o=H.length>=N?H.pop():{};o.x=x;o.z=z;o.f=fuori;o.t=t;o.dx=fz;o.dz=-fx;H.unshift(o)}
  for(let i=0;i<N;i++){const o=H[min(i,H.length-1)],e=t-o.t,l=c.la*(.35+.22*e),a=i>=H.length-1?0:cl(o.f*1.1)*Math.exp(-e*.42)*.75*(i===0?.5:1);for(const k2 of[0,1]){const j=i*2+k2,m=k2?1:-1,px=o.x+o.dx*l*m,pz=o.z+o.dz*l*m;P[j*3]=px;P[j*3+1]=A(px,pz)+.05;P[j*3+2]=pz;CO[j*4]=CO[j*4+1]=CO[j*4+2]=.85;CO[j*4+3]=a}}q.attributes.position.needsUpdate=q.attributes.color.needsUpdate=true};
 p.riparti=()=>{fase=0;H.length=0};p.via=()=>{p.morta=1;p.b?.via();q.dispose();mS.dispose();g.removeFromParent()};return p}})();
G.dev={...G.dev,BESTIE,MOS,mosTentacoli,mosTentCarica,mosMeduse,mosPinna,hdr:()=>hdr,posa};
