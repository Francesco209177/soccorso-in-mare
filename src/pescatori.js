/* ───────── Pescatori con la canna: aspettano guardando il galleggiante, recuperano, rilanciano, ogni tanto ferrano e tirano su un pesce.
   Corpo da pescatori.json (pescatori_giro.py); la canna, che si flette, la lenza, il galleggiante e il pesce sono qui ───────── */
const PESCATORI=(()=>{
const LC=3.35,MAX=8,PR_=120,P=[],vv=(x=0,y=0,z=0)=>V3(x,y,z),E1=vv(),E2=vv(),E3=vv(),E4=vv(),Mf=new T.Matrix4(),Mr=new T.Matrix4(),Qf=new T.Quaternion(),Uy=vv(0,1,0),Un=vv(1,1,1),Zr=vv();let tdt=.016,CAN=null,GAL=null,PES=null,avv=0;
/* la canna: asse lungo z (0 = impugnatura), mulinello sotto; par: x quanto si flette (0..1 lungo la canna), y raggio, z 1 = manovella */
function modelloCanna(){const p=[],n=[],c=[],q=[],I=[],K=h=>{const k=new T.Color(h);return[k.r,k.g,k.b]};
 const tubo=(L,m,col,cap,fl=0)=>{let b=p.length/3;L.forEach(([x,y,z,r],i)=>{for(let j=0;j<m;j++){const a=j/m*6.28319,co=Math.cos(a),si=Math.sin(a),A=L[Math.max(0,i-1)],B=L[Math.min(L.length-1,i+1)],d=vv(B[0]-A[0],B[1]-A[1],B[2]-A[2]).normalize(),s=(Math.abs(d.y)>.9?vv(1,0,0):vv(0,1,0)).cross(d).normalize(),t=d.clone().cross(s);p.push(x,y,z);n.push(s.x*co+t.x*si,s.y*co+t.y*si,s.z*co+t.z*si);c.push(...(typeof col==='function'?col(i):col));q.push(Math.max(0,z)/LC,r,fl)}});for(let i=0;i<L.length-1;i++)for(let j=0;j<m;j++){const a=b+i*m+j,e=b+i*m+(j+1)%m;I.push(a,e,a+m,e,e+m,a+m)}if(cap)for(const i of[0,L.length-1])for(let j=1;j<m-1;j++)I.push(b+i*m,b+i*m+j,b+i*m+j+1)};
 const nero=K('#17191c'),sug=K('#b08a5e'),gr=K('#8b9095'),bl=K('#27466b'),ro_=K('#b23a2a');
 // manico in sughero e gomma, fusto sottile che si assottiglia
 tubo([[0,0,-.36,.013],[0,0,-.345,.0165],[0,0,-.30,.0165],[0,0,-.298,.0135],[0,0,-.09,.0135],[0,0,-.085,.0115],[0,0,.07,.0115],[0,0,.075,.0135],[0,0,.20,.0125],[0,0,.24,.0085]],8,i=>i<3?nero:i<5?sug:i<7?nero:i<9?sug:nero,1);
 {const L=[];for(let i=0;i<=22;i++){const z=.23+(LC-.23)*(i/22);L.push([0,0,z,.0078*Math.pow(1-(z-.2)/LC,1.15)+.0012])}tubo(L,5,i=>i>20?ro_:i%22<2?bl:nero)}
 // anelli e lenza che corre sotto la canna
 const an=[.62,1.05,1.45,1.82,2.15,2.45,2.72,2.96,3.16,LC];an.forEach((z,i)=>{const R_=.016-.0125*i/9,L=[];for(let k=0;k<=8;k++){const a=k/8*6.28319;L.push([Math.sin(a)*R_,-R_-.007+Math.cos(a)*R_,z,.0012])}tubo(L,3,gr)});
 tubo([[.004,-.075,.10,.0004],...an.map((z,i)=>[0,-(.016-.0125*i/9)-.007,z,.0004])],3,K('#b9c4c8'));
 // mulinello: piede, corpo, bobina, archetto
 tubo([[0,-.008,.0,.006],[0,-.045,.005,.006]],5,nero);tubo([[0,-.078,-.035,.014],[0,-.080,-.02,.024],[0,-.080,.02,.025],[0,-.080,.045,.018]],9,gr,1);tubo([[0,-.080,.045,.010],[0,-.080,.055,.026],[0,-.080,.062,.021],[0,-.080,.10,.021],[0,-.080,.105,.026],[0,-.080,.115,.012]],10,i=>i>1&&i<4?K('#c9d2d6'):nero,1);
 {const L=[];for(let k=0;k<=7;k++){const a=k/7*Math.PI;L.push([Math.cos(a)*.032,-.080+Math.sin(a)*.006,.085+Math.sin(a)*.036,.0014])}tubo(L,3,gr)}
 // manovella: gira attorno a (0,-.085,.015)
 tubo([[.02,0,0,.0055],[.055,0,0,.0055]],5,gr,0,1);tubo([[.055,0,0,.005],[.062,0,.05,.004]],4,nero,0,1);tubo([[.062,0,.05,.004],[.070,0,.05,.010],[.098,0,.05,.010],[.102,0,.05,.005]],7,nero,1,1);
 const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setAttribute('col',new T.Float32BufferAttribute(c,3));g.setAttribute('par',new T.Float32BufferAttribute(q,3));g.setIndex(I);return g}
function crea(){if(avv)return;avv=1;const g=modelloCanna(),at=['ia','ib','ic','id'].map(k=>{const q=new T.InstancedBufferAttribute(new Float32Array(MAX*4),4).setUsage(T.DynamicDrawUsage);g.setAttribute(k,q);return q});g.instanceCount=0;
 // ia: impugnatura e angolo della manovella; ib: asse della canna; ic: spostamento della cima; id: dorso
 const m=new T.Mesh(g,new T.ShaderMaterial({glslVersion:T.GLSL3,side:T.DoubleSide,alphaToCoverage:true,uniforms:{...uLu,pxa:VITA.uPxa},vertexShader:`in vec3 col,par;in vec4 ia,ib,ic,id;uniform float pxa;uniform vec3 cam;uniform float clipY,mirH;out vec3 Pw,N,C;out float al,lu;void main(){vec3 d=ib.xyz,u=id.xyz,s=cross(u,d),p=position,n=normal;
 if(par.z>.5){float a=ia.w,c=cos(a),e=sin(a);p=vec3(p.x,p.y*c+p.z*e,-p.y*e+p.z*c);p.yz+=vec2(-.085,.015);n=vec3(n.x,n.y*c+n.z*e,-n.y*e+n.z*c);}
 float t=par.x,k=pow(t,2.3),o2=dot(ic.xyz,ic.xyz);vec3 q=ia.xyz+s*p.x+u*p.y+d*p.z+ic.xyz*k-d*(o2/${LC.toFixed(2)}*.62)*k*t;vec3 nn=s*n.x+u*n.y+d*n.z;vec4 w=modelMatrix*vec4(q,1.);mat3 M=mat3(modelMatrix);float r=par.y,h=max(r,distance(cam,w.xyz)*pxa*.60);al=min(1.,r/h*1.6);w.xyz+=M*nn*h;Pw=w.xyz;N=M*nn;C=col;lu=t>.07?1.:0.;if(clipY>-50.)N.y=N.y;gl_Position=projectionMatrix*viewMatrix*w;}`,
 fragmentShader:SKY+LIGHTS+LUCE+`in vec3 Pw,N,C;in float al,lu;out vec4 o;uniform float ms;uniform vec3 cam;uniform float fogK;void main(){if(Pw.y<clipY)discard;bool sfu=ms<1.||clipY>-50.;if(sfu&&al<fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))))discard;vec3 V=normalize(cam-Pw),n=normalize(N);if(dot(n,V)<0.)n=-n;float ss=sole(Pw,n,1.);vec3 su=cSun*(1.1-.88*storm)*.33,c=C*(sky(vec3(0,1,0),7.)*(.55+.45*n.y)+su*max(dot(n,sunDir),0.)*ss+cLam*town*.12+cFl*flash.w*.1);vec3 h=normalize(V+sunDir);float F=.04+.5*pow(1.-max(dot(n,V),0.),5.);c+=min(su*ss*pow(max(dot(n,h),0.),40.)*(.4+lu*.6),vec3(.22))+sky(reflect(-V,n)*vec3(1.,.9,1.)+vec3(0.,.1,0.),6.)*F*(.35+.4*lu);o=vec4(mix(c,fogC(-V),1.-exp(-pow(distance(cam,Pw)*fogK,1.15))),sfu?1.:al);}`}));
 m.frustumCulled=false;land.add(m);CAN={m,g,at};
 const inst=(L,n)=>{const q=new T.InstancedMesh(mb(L),barcaM,n);q.instanceMatrix.setUsage(T.DynamicDrawUsage);q.frustumCulled=false;q.count=0;land.add(q);return q},lat=(L,n=9)=>new T.LatheGeometry(L.map(a=>new T.Vector2(a[0],a[1])),n);
 GAL=inst([[lat([[0,-.055],[.012,-.045],[.030,-.012],[.030,0]]),{c:'#f3efe4',ao:()=>1}],[lat([[.030,0],[.028,.014],[.013,.040],[.006,.050],[0,.052]]),{c:'#d8291c',ao:()=>1}],[cyg(.0035,.0035,.10,5),{p:[0,.10,0],c:'#f0852a',ao:()=>1}],[cyg(.003,.003,.10,4),{p:[0,-.10,0],c:'#3a3a3a',ao:()=>1}]],MAX);
 // un sarago o uno sgombro da due etti: muso in z=0, coda in basso
 const corpo=new T.SphereGeometry(1,10,12),A=corpo.attributes.position;for(let i=0;i<A.count;i++){const y=A.getY(i),t=(1-y)/2,w=Math.sqrt(Math.max(0,1-y*y));const r=.040*Math.pow(Math.sin(Math.PI*Math.min(1,.06+t*.90)),.8);const a=Math.atan2(A.getZ(i),A.getX(i));A.setXYZ(i,Math.cos(a)*r*.42*(w>0?1:0),-t*.225,Math.sin(a)*r*(w>0?1:0))}corpo.computeVertexNormals();
 const pinna=(a,b,c,d)=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([...a,...b,...c,...d],3));g.setAttribute('uv',new T.Float32BufferAttribute([0,0,1,0,1,1,0,1],2));g.setIndex([0,1,2,0,2,3]);g.computeVertexNormals();return g};
 PES=inst([[corpo,{c:'#aeb9bf',ao:(x,y,z)=>1}],[pinna([0,-.212,0],[0,-.27,.040],[0,-.250,.004],[0,-.27,-.040]),{c:'#7d8a90',ao:()=>1}],[pinna([0,-.07,.036],[0,-.10,.056],[0,-.15,.046],[0,-.16,.022]),{c:'#5b6d78',ao:()=>1}],[pinna([0,-.12,-.034],[0,-.14,-.048],[0,-.17,-.034],[0,-.165,-.018]),{c:'#7d8a90',ao:()=>1}],...[1,-1].map(e=>[new T.SphereGeometry(.0052,6,5),{p:[e*.0085,-.030,.006],c:'#101214',ao:()=>1}])],MAX);
 const p0=G.probes;G.probes=()=>{p0?.();P.forEach((a,i)=>{if(i<8){const w=HB(a.fl.x,a.fl.z),k=(PR_+i)*4;probeD[k]=w.x;probeD[k+1]=w.z}})};
 // chi pesca
 for(const p of BORGO.A)if(p.lenza&&p.f.clip.startsWith('p_'))nuovo(p.f,'',p);for(const b of BORGO.BA)if(b.can&&b.can.clip.startsWith('p_'))nuovo(b.can,'_s',null);
 // il secchio accanto al piede sinistro
 const se=(x,y,z,h)=>[[new T.CylinderGeometry(.155,.115,.27,14,1,true),{p:[x,y+.135,z],c:'#2f6f9a',ao:(X,Y)=>.55+.45*(Y>0?1:.4)}],[new T.CircleGeometry(.12,14),{p:[x,y+.02,z],r:[-Math.PI/2,0,0],c:'#1d3a4c'}],[new T.CircleGeometry(.147,14),{p:[x,y+.19,z],r:[-Math.PI/2,0,0],c:'#24465a',k:244}],[new T.TorusGeometry(.156,.008,5,16),{p:[x,y+.27,z],r:[Math.PI/2,0,0],c:'#25597d'}],[new T.TorusGeometry(.15,.004,4,12,2.7),{p:[x,y+.27,z],r:[-1.1,h,0],c:'#a9afb2'}]];
 const fermi=[];for(const a of P){a.sec=a.sf?vv(.30,.03,.47):vv(.47,0,.26);if(!a.f.su){ // in barca c'e' gia' quello di bordo
const c=Math.cos(a.f.h),s=Math.sin(a.f.h),x=a.f.x+a.sec.x*c+a.sec.z*s,z=a.f.z-a.sec.x*s+a.sec.z*c;fermi.push(...se(x,a.f.y+.01,z,a.f.h),[bxg(.40,.20,.22),{p:[a.f.x-.62*c-.30*s,a.f.y+.11,a.f.z+.62*s-.30*c],r:[0,a.f.h+.2,0],c:'#3d5a4a'}],[bxg(.41,.03,.23),{p:[a.f.x-.62*c-.30*s,a.f.y+.215,a.f.z+.62*s-.30*c],r:[0,a.f.h+.2,0],c:'#2b3f35'}],[bxg(.12,.02,.02),{p:[a.f.x-.62*c-.30*s,a.f.y+.24,a.f.z+.62*s-.30*c],r:[0,a.f.h+.2,0],c:'#1c211f',k:244}])}}
 if(fermi.length)land.add(new T.Mesh(mb(fermi),barcaM));rammendo()}
/* chi rammenda ha la rete in grembo: scende dalle ginocchia a terra e si alza fino alla mano che la tiene; il filo corre alla mano con l'ago */
const AGO=[];function rammendo(){const L=VITA.F.filter(f=>f.clip==='rete'&&!f.su);if(!L.length)return;const V_=[[-.10,.60],[.10,.615],[.24,.585],[.34,.44],[.41,.22],[.47,.10],[.60,.085],[.80,.08],[1.02,.075]],K=200+(PORT.strati.nomi.rete??24),nu=26,nv=16,lu=[0];for(let i=1;i<V_.length;i++)lu.push(lu[i-1]+Math.hypot(V_[i][0]-V_[i-1][0],V_[i][1]-V_[i-1][1]));const LT=lu[lu.length-1];
 const pezzi=L.map((f,q)=>{const g=new T.PlaneGeometry(1,1,nv,nu),A=g.attributes.position,U=g.attributes.uv;for(let j=0;j<=nu;j++)for(let i=0;i<=nv;i++){const l=j/nu*LT;let k=1;while(k<V_.length-1&&lu[k]<l)k++;const t=(l-lu[k-1])/(lu[k]-lu[k-1]),z0=lerp(V_[k-1][0],V_[k][0],t),y0=lerp(V_[k-1][1],V_[k][1],t),w=i/nv*2-1,giu=T.MathUtils.smoothstep(z0,.24,.8),x=w*(.225+.26*giu)+.03*giu*Math.sin(l*7+q),cr=Math.sin(w*9+l*5+q*2)*.5+Math.sin(w*17-l*8+q)*.3,te=Math.exp(-Math.pow((x-.07)/.13,2)-Math.pow((z0-.27)/.13,2));
   A.setXYZ(j*(nv+1)+i,x*(1-.25*te),y0+.022*cr*(1-te)*(z0<.24?.35:1)+(.735-y0)*te*.96-(z0<.24?.05*w*w*w*w:0),z0+.05*te+(z0>.24&&z0<.47?.035*cr:0));U.setXY(j*(nv+1)+i,x/.8+q*.3,l/.8)}g.computeVertexNormals();AGO.push({f,filo:{on:0,a:vv(),b:vv(),s:.02,w:.0014,c:[.80,.84,.78]}});BORGO.FILI.push(AGO[q].filo);return[g,{p:[f.x,f.y,f.z],r:[0,f.h,0],s:[f.k,f.k,f.k],c:q===1?'#3a6f9c':'#2f7a63',k:K,ao:()=>.88}]});
 const m=new T.Mesh(mb(pezzi),barcaM);land.add(m);AGO.m=m}
function aghi(kx,kz){let v=false;for(const{f,filo}of AGO){const on=!f.via&&f.clip==='rete',vi=on&&Math.hypot(f.x-kx,f.z-kz)<32;v=v||on;filo.on=vi?1:0;if(!vi)continue;Mf.makeRotationY(f.h);Mf.setPosition(f.x,f.y,f.z);VITA.giunto(f,13,filo.b,VITA.presa.D);filo.b.applyMatrix4(Mf);filo.a.set(.05,.735,.33).multiplyScalar(f.k).applyMatrix4(Mf)}if(AGO.m)AGO.m.visible=v}
function nuovo(f,sf,p){const a={f,sf,p,g:vv(),d:vv(0,0,1),u:vv(0,1,0),fi:0,ci:vv(),cp:vv(),cv:vv(),off:vv(),fl:vv(),fv:vv(),q:rnd(9),st:'',t:0,pesce:0,L:.7,ten:0,tv:vv(),filo:{on:0,a:vv(),b:vv(),s:0,w:.0016,c:[.78,.82,.84]},ini:1};
 BORGO.FILI.push(a.filo);if(p)p.agg=()=>{p.t=99};P.push(a);
 // a meta' dell'attesa, ognuno in un momento diverso
 a.fl.copy(bersaglio(a,E1));stato(a,'attesa');a.t=rnd(16,3);return a}
/* dove cade il lancio: davanti, un po' a caso */
function bersaglio(a,o,k=1){const f=a.f,h=f.h+(f.su?f.su.rotation.y:0)+rnd(.22,-.22),r=(a.sf?rnd(11,8):rnd(15,10.5))*k;o.set(f.x,0,f.z);if(f.su)o.applyMatrix4(f.su.matrix);o.x+=Math.sin(h)*r;o.z+=Math.cos(h)*r;o.y=0;return o}
const muo=(a,n,ps=.3,t0)=>{const c=n+a.sf;if(CL_[c]&&a.f.clip!==c){const k=a.f.clip;VITA.fa(a.f,c,ps,t0);a.f.ve=1;a.pcl=k;a.pk=a.f.pc-CL_[k].r}},CL_=VITA.CL.M;
function stato(a,s){a.st=s;a.x=0;const f=a.f;
 if(s==='attesa'){muo(a,'p_attesa',.45,rnd(4));a.t=rnd(24,11);a.gu=rnd(a.t*.7,3);a.pesce=0;f.ve=rnd(1.06,.94)}
 else if(s==='abbocca'){muo(a,'p_attesa',.4,0);a.t=rnd(2.3,1.5)}
 else if(s==='ferra'){muo(a,'p_ferra',.20,0);a.t=CL_['p_ferra'+a.sf].d;a.pesce=1;schizzo(a.fl,5)}
 else if(s==='lotta'){muo(a,'p_lotta',.16,0);a.t=rnd(9.5,6);a.fa=rnd(6)}
 else if(s==='salpa'){muo(a,'p_salpa',.30,0);a.t=CL_['p_salpa'+a.sf].d;a.L=a.punta_.distanceTo(a.fl);a.fv.set(0,0,0)}
 else if(s==='recupera'){muo(a,'p_recupera',.35,0);a.t=99}
 else if(s==='lancia'){muo(a,'p_lancia',.28,0);a.t=CL_['p_lancia'+a.sf].d;a.vola=0;if(a.punta_)a.L=Math.max(.75,a.punta_.distanceTo(a.fl));bersaglio(a,a.tv)}}
function schizzo(p,n){const w=HB(p.x,p.z,p.y+.03);if(w.distanceToSquared(camera.position)>9e3)return;OV.colpo(w.x,w.z,.36,.05+.01*n);for(let i=0;i<n;i++){const h=rnd(6.283),v=rnd(.8,.2);emit(w.x,w.y,w.z,Math.cos(h)*v,rnd(2.1,.8),Math.sin(h)*v,rnd(.55,.25),1)}G.schiuma?.(w.x,w.z,.32+.02*n,.35)}
/* posa della canna: stessi fotogrammi e stesso miscuglio della figura, un passo avanti perche' la figura avanza dopo */
const R5=new Float32Array(6),leggi=(t,q,u,n,o)=>{let a=Math.floor(q),k=q-a,b=u?Math.min(a+1,n-1):(a+1)%n;a=u?Math.min(a,n-1):a%n;for(let i=0;i<6;i++){const x=t[a*6+i],y=t[b*6+i];o[i]=i===5?x+Math.atan2(Math.sin((y-x)/100),Math.cos((y-x)/100))*100*k:x+(y-x)*k}};
function canna(a,dt,sc){const f=a.f,c=CL_[f.clip],t=VITA.J.canne[f.clip];if(!t)return false;let q=(f.ti+dt*f.ve)*c.f;q=c.u?Math.min(q,c.n-1):((q%c.n)+c.n)%c.n;leggi(t,q,c.u,c.n,R5);
 let gx=R5[0]/1e3,gy=R5[1]/1e3,gz=R5[2]/1e3,el=R5[3]/573,az=R5[4]/573;a.fi=R5[5]/100;const u=f.mi<1&&VITA.J.canne[a.pcl];if(u){const m=Math.min(1,f.mi+dt/f.ps),k=m*m*(3-2*m),i=a.pk*6;gx=lerp(u[i]/1e3,gx,k);gy=lerp(u[i+1]/1e3,gy,k);gz=lerp(u[i+2]/1e3,gz,k);el=lerp(u[i+3]/573,el,k);az=lerp(u[i+4]/573,az,k)}
 Mf.makeRotationY(f.h);Mf.setPosition(f.x,f.y,f.z);if(f.su)Mf.premultiply(f.su.matrix);const ce=Math.cos(el),se=Math.sin(el),ca=Math.cos(az),sa=Math.sin(az);a.g.set(gx,gy,gz).applyMatrix4(Mf);a.d.set(ce*sa,se,ce*ca).transformDirection(Mf);a.u.set(-se*sa,ce,-se*ca).transformDirection(Mf);
 // cima dritta, poi la cima vera che la insegue come una molla: cosi' la canna frusta nel lancio e trema col pesce
 a.ci.copy(a.g).addScaledVector(a.d,LC);if(a.ini||sc){a.cp.copy(a.ci);a.cv.set(0,0,0)}
 const n=Math.max(1,Math.ceil(dt/.012)),h=Math.min(dt,.1)/n,w=17,w2=w*w;E1.copy(a.pr||a.ci);E2.copy(a.ci).sub(E1).multiplyScalar(1/Math.max(dt,1e-3)); // velocita' della cima dritta
 for(let i=0;i<n;i++){E3.copy(E1).addScaledVector(E2,h*(i+1));for(const k of['x','y','z']){const F=k==='x'?a.tr_x||0:k==='y'?(a.tr_y||0)-.035:a.tr_z||0;a.cv[k]+=(w2*(E3[k]+F-a.cp[k])-2*.20*w*(a.cv[k]-E2[k]))*h;a.cp[k]+=a.cv[k]*h}}
 (a.pr??=vv()).copy(a.ci);a.off.copy(a.cp).sub(a.ci);a.off.addScaledVector(a.d,-a.off.dot(a.d));const l=a.off.length();if(l>1.25){a.off.multiplyScalar(1.25/l);a.cp.copy(a.ci).add(a.off)}
 // punta come la disegna lo shader
 a.punta_??=vv();a.punta_.copy(a.ci).add(a.off).addScaledVector(a.d,-a.off.lengthSq()/LC*.62).addScaledVector(a.u,-.01);return true}
/* trazione della lenza verso il punto b, in metri di flessione */
function tira(a,b,k){E4.copy(b).sub(a.ci).normalize().multiplyScalar(k);const s=1-Math.exp(-tdt*14);a.tr_x=(a.tr_x||0)+(E4.x-(a.tr_x||0))*s;a.tr_y=(a.tr_y||0)+(E4.y-(a.tr_y||0))*s;a.tr_z=(a.tr_z||0)+(E4.z-(a.tr_z||0))*s}
/* piombo o pesce appeso alla cima: pendolo con attrito, corda lunga L */
function appeso(a,dt,L){const n=Math.max(1,Math.ceil(dt/.02)),h=Math.min(dt,.1)/n,c=a.punta_;for(let i=0;i<n;i++){a.fv.y-=9.81*h;a.fv.multiplyScalar(1-1.1*h);a.fl.addScaledVector(a.fv,h);E1.copy(a.fl).sub(c);const l=E1.length();if(l>L){E1.multiplyScalar(1/l);a.fl.copy(c).addScaledVector(E1,L);const v=a.fv.dot(E1);if(v>0)a.fv.addScaledVector(E1,-v)}}}
const manoS=(a,o)=>{const f=a.f,v=VITA.presa.S,t=f.ti;VITA.giunto(f,8,o,v);return o.applyMatrix4(Mf)};
function passo(dt){if(!VITA.J?.piu)return;if(!avv)crea();let n=0,ng=0,np=0;const cx=camera.position;const[kx,kz]=toH(cx.x,cx.z);tdt=dt=Math.min(dt,.12);aghi(kx,kz);
 for(let i=0;i<P.length;i++){const a=P[i],f=a.f,on=!f.via&&f.clip.startsWith('p_')&&(!a.p||a.p.st==='posto'&&!a.p.off&&!a.p.fu);a.filo.on=0;if(!on){a.ini=1;continue}
  E1.set(f.x,f.y,f.z);if(f.su)E1.applyMatrix4(f.su.matrix);const d=Math.hypot(E1.x-kx,E1.z-kz);if(d>260){a.ini=1;continue}
  if(a.ini&&f.clip!=='p_attesa'+a.sf){f.clip='p_attesa'+a.sf;f.mi=1;f.ti=rnd(5)}
  if(a.ini){bersaglio(a,a.fl);stato(a,'attesa');a.t=rnd(16,3);a.tr_x=a.tr_y=a.tr_z=0;a.pr=null;f.mi=1}
  if(!canna(a,dt,a.ini))continue;a.ini=0;a.x+=dt;a.t-=dt;
  const pr=PR_+i,on_=pV[pr]!==0&&isFinite(waterAt(pr))?clamp(waterAt(pr),-1.5,1.5):0,acqua=on_;let filo=a.fl,sag=0,gal=1,rz=.10*Math.sin(time*1.7+a.q),rx=.08*Math.sin(time*1.3+a.q*2.),pe=0;
  const st=a.st;
  if(st==='attesa'||st==='abbocca'){a.fl.y=acqua+.012*Math.sin(time*2.1+a.q);a.fl.x+=.02*dt*Math.sin(time*.3+a.q);sag=.10+.12*uVe_();tira(a,a.fl,.05);
   if(st==='abbocca'){const k=Math.sin(a.x*9.)*Math.sin(a.x*2.6);if(k>.25){a.fl.y-=.10*k;if(!a.gi){a.gi=1;schizzo(a.fl,1)}}else a.gi=0;rz+=.3*k;if(a.t<.25)a.fl.y-=(.25-a.t)*1.2;if(a.t<0){stato(a,'ferra')}}
   else{if(a.gu>0&&(a.gu-=dt)<=0)muo(a,'p_guarda',.4,0);if(f.clip==='p_guarda'+a.sf&&f.ti>CL_[f.clip].d-.1)muo(a,'p_attesa',.4,0);if(a.t<0&&f.clip==='p_attesa'+a.sf)stato(a,a.sempre==='pesce'||a.sempre!=='recupera'&&Math.random()<.42?'abbocca':'recupera')}}
  else if(st==='ferra'){gal=0;a.fl.y+=(acqua-.05-a.fl.y)*Math.min(1,dt*7);tira(a,a.fl,.85*Math.min(1,a.x/.25));if(a.t<=.02)stato(a,'lotta')}
  else if(st==='lotta'){gal=0;E2.set(f.x,0,f.z);if(f.su)E2.applyMatrix4(f.su.matrix);E3.copy(a.fl).sub(E2);E3.y=0;const r=E3.length(),v=r>3.1?Math.min(2.2,(r-2.9)/Math.max(.8,a.t))*(1+.8*Math.sin(a.x*2.42)):0;E3.multiplyScalar(1/Math.max(r,.01));a.fl.addScaledVector(E3,-v*dt);const l=(1.5*Math.sin(a.x*1.9+a.fa)+.8*Math.sin(a.x*4.3))*Math.min(1,r/6)*dt;a.fl.x+=E3.z*l;a.fl.z-=E3.x*l;a.fl.y=acqua-.04;tira(a,a.fl,.72+.16*Math.sin(a.x*11.)*Math.sin(a.x*3.1)+.12*Math.sin(a.x*2.4));
   if((a.sc=(a.sc||0)-dt)<0){a.sc=rnd(.9,.25);schizzo(a.fl,rnd(8,3)|0)}pe=r<4.5&&Math.sin(a.x*3.)>.55?1:0;if(pe)a.fl.y=acqua+.03;if(a.t<0&&r<3.6)stato(a,'salpa');if(a.t<-6)stato(a,'salpa')}
  else if(st==='salpa'){gal=0;pe=1;const L=2.95+(a.sf?.0:0);if(a.x<1.45){a.L=lerp(a.L,Math.max(L-.1,a.punta_.y-(f.su?1.0:3.15)),1-Math.exp(-dt*3.6*Math.min(1,.15+a.x*2.4)));appeso(a,dt,a.L);tira(a,a.fl,.34);if(!a.us&&a.fl.y>acqua+.05){a.us=1;schizzo(a.fl,12)}if(a.x>.75){manoS(a,E2);E2.y+=.10;const q=v=>T.MathUtils.smoothstep(v,.75,1.45),s0=q(a.x-dt);a.fl.lerp(E2,clamp((q(a.x)-s0)/Math.max(1e-3,1-s0),0,1))}}
   else if(a.x<4.45){manoS(a,E2);E2.y+=.095;a.fl.lerp(E2,Math.min(1,dt*16+(a.x>1.75?1:0)));a.fv.set(0,0,0);tira(a,a.fl,.12);sag=.25}
   else{a.us=0;const k=clamp((a.x-4.45)/.32,0,1);E2.copy(a.sec).add(E1.set(0,.16,0)).applyMatrix4(Mf);if(k<1){a.fl.lerp(E2,k*k)}else pe=0;}
   if(a.x>=2.7){filo=a.amo??=vv();if(!a.lib){a.lib=1;a.amo.copy(a.fl);a.av=vv()}E1.copy(a.fl);const F=a.fl,Fv=a.fv;a.fl=a.amo;a.fv=a.av;appeso(a,dt,1.0+1.9*Math.exp(-(a.x-2.7)*1.6));a.fl=F;a.fv=Fv;gal=1;a.gp=a.amo}
   if(a.t<=.02){a.lib=0;a.gp=null;a.fl.copy(a.amo||a.fl);a.fv.set(0,0,0);a.pesce=0;stato(a,'lancia')}}
  else if(st==='recupera'){E2.set(f.x,0,f.z);if(f.su)E2.applyMatrix4(f.su.matrix);E3.copy(a.fl).sub(E2);E3.y=0;const r=E3.length();if(!a.su_){a.fl.addScaledVector(E3,-(1.55+.35*Math.sin(a.x*5.2))*dt/Math.max(r,.01));a.fl.y=acqua+.01;rx+=.35;tira(a,a.fl,.16);sag=.02;if((a.sc=(a.sc||0)-dt)<0){a.sc=.16;const w=HB(a.fl.x,a.fl.z);if(d<60)G.schiuma?.(w.x,w.z,.22,.10)}if(r<3.5){a.su_=1;a.L=a.punta_.distanceTo(a.fl);a.fv.set(0,0,0);schizzo(a.fl,3)}}
   else{a.L=Math.max(.75,a.L-2.6*dt);appeso(a,dt,a.L);tira(a,a.fl,.06);if(a.L<=.76){a.su_=0;stato(a,'lancia')}}}
  else if(st==='lancia'){const RL=VITA.J.piu.rilascio;if(!a.vola){a.L=lerp(a.L,.75,Math.min(1,dt*3));appeso(a,dt,a.L);tira(a,a.fl,.05+.35*Math.max(0,Math.sin((a.x-.9)*8.))*(a.x>.9&&a.x<1.3?1:0));if(a.x>=RL){a.vola=1;const T_=a.sf?1.05:1.25;a.fv.copy(a.tv).sub(a.fl).multiplyScalar(1/T_);a.fv.y=(0-a.fl.y)/T_+.5*9.81*T_}}
   else if(a.vola===1){a.fl.addScaledVector(a.fv,dt);a.fv.y-=9.81*dt;tira(a,a.fl,.02);sag=.35;if(a.fl.y<=acqua){a.fl.y=acqua;a.vola=2;schizzo(a.fl,9)}}
   else{a.fl.y=acqua+.02*Math.sin((a.x)*9.)*Math.exp(-(a.x-2.4));tira(a,a.fl,.04);sag=.30}if(a.t<=.02)stato(a,'attesa')}
  // scrive canna, lenza, galleggiante, pesce
  const o=n*4,[A,B,C,D]=CAN.at;A.setXYZW(n,a.g.x,a.g.y,a.g.z,a.fi);B.setXYZW(n,a.d.x,a.d.y,a.d.z,0);C.setXYZW(n,a.off.x,a.off.y,a.off.z,0);D.setXYZW(n,a.u.x,a.u.y,a.u.z,0);n++;
  const L=a.filo;if(d<130){L.on=1;L.a.copy(a.punta_);L.b.copy(filo);if(gal&&filo===a.fl)L.b.y+=.05;const dl=L.a.distanceTo(L.b);L.s=sag*Math.min(1,dl/8)*(.6+dl*.05);if(st==='salpa'&&a.lib)L.b.copy(a.amo)}
  if(gal&&d<110&&ng<MAX){Qf.setFromEuler(EU.set(rx,0,rz));GAL.setMatrixAt(ng++,Mr.compose(a.gp||a.fl,Qf,E1.setScalar(d>20?1.25:1)))}
  if(pe&&d<110&&np<MAX){const giu=st==='salpa'&&a.x>1.5&&a.x<4.45;Qf.setFromEuler(EU.set(st==='lotta'?1.35:giu?.10:.25*Math.sin(time*17.),a.q+(giu?0:.7*Math.sin(time*5.)),giu?.12*Math.sin(time*14.)*(Math.sin(time*2.3)>.3?1:.2):.30*Math.sin(time*21.)));PES.setMatrixAt(np++,Mr.compose(a.fl,Qf,E1.setScalar(1.05)))}}
 CAN.g.instanceCount=n;CAN.m.visible=n>0;if(n)for(const q of CAN.at)q.needsUpdate=true;GAL.count=ng;GAL.visible=ng>0;PES.count=np;PES.visible=np>0;if(ng)GAL.instanceMatrix.needsUpdate=true;if(np)PES.instanceMatrix.needsUpdate=true}
const EU=new T.Euler(),uVe_=()=>clamp(uWind.value.length()/17,.05,1);
return{P,passo,stato,LC}})();
G.dev={...G.dev,pescatori:PESCATORI};
