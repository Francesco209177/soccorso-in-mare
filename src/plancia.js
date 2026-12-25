/* ───────── Plancia: chi timona, la visuale dai suoi occhi, strumenti accesi, vita della cabina ───────── */
/* th angolo della ruota (orario per chi timona), leW mano destra sulla manetta 0..1, be ga inclinazione del corpo contro rollio e beccheggio, gi ginocchia, bra si aggrappa, col colpo appena preso, lamp 0 plafoniera 1 rossa di guardia 2 spenta */
const PL={th:0,thv:0,thr:.45,leT:0,leW:0,fi:0,be:0,bv:0,ga:0,gv:0,gi:.03,bra:0,col:0,gy:0,gp:0,ty:0,tp:0,tt:3,lamp:0,ik:1.5,fp:0,tim:null,lon:null,io:null,riposo:9,app:0,sch:0,ora:630,hpa:1015,ros:0,rov:0,giri:.2,tem:.45,ago:[0,0,0,0,0],eT:0,dis:0},
 PLW={c:V3(0,4.20,2.24),n:V3(0,-.2571,.9664)},PAS=Math.PI/4;
const plM=new T.Matrix4(),plR=new T.Matrix4(),plA=V3(),plB=V3(),plC=V3(),plU=V3(),plQ=new T.Quaternion(),plQ2=new T.Quaternion(),plQ3=new T.Quaternion();
/* gira un pezzo di a radianti attorno al suo perno, con uno spostamento lungo z */
function plGira(n,a,dz=0){const t=PZ.dato(n);if(!t?.p||!PZ.id(n))return;const p=t.p,x=t.a||AVA_;plA.set(x[0],x[1],x[2]);plM.makeRotationAxis(plA,a);const e=plM.elements;plA.set(p[0],p[1],p[2]).applyMatrix4(plM);e[12]=p[0]-plA.x;e[13]=p[1]-plA.y;e[14]=p[2]-plA.z+dz;PZ.m(n,plM)}
const AVA_=[0,0,1];
/* le due mani: h angolo comodo, lo hi fin dove il polso segue la caviglia, pre quale caviglia, mod 1 = sulla manetta, p f n presa (centro, dita, nocche) in coordinate della barca */
const plMa=(s,k,h,lo,hi)=>({s,k,h,lo,hi,pre:Math.round(h/PAS),mod:0,t:1,d:.3,c:1.45,p:V3(k*.22,4.42,2.3),f:V3(0,0,1),n:V3(0,1,0),p0:V3(),f0:V3(),n0:V3(),l:V3(),pal:V3()}),plS=plMa('S',1,-.85,-1.75,.30),plD=plMa('D',-1,.85,-.30,1.75);
const plOc=V3(),plVe=V3(),plP1=V3(),plF1=V3(),plN1=V3();
function plMano(h,al,dt){const a=PL.th+h.pre*PAS,vu=h===plD&&PL.leT>0?1:0;
 if(h.t>=1){let v=vu!==h.mod;if(!v&&!h.mod&&(a<h.lo||a>h.hi)&&(al.t>=.7||a<h.lo-.6||a>h.hi+.6))v=true;
  if(v){const cam=vu!==h.mod;h.mod=vu;if(!vu){let k=Math.round((h.h-Math.sign(PL.thv)*Math.min(1,Math.abs(PL.thv))*.42-PL.th)/PAS);if(!al.mod){if(h===plS&&k>=al.pre)k=al.pre-1;if(h===plD&&k<=al.pre)k=al.pre+1}h.pre=k}h.p0.copy(h.p);h.f0.copy(h.f);h.n0.copy(h.n);h.t=0;h.d=cam?.46:clamp(.36-Math.abs(PL.thv)*.035,.21,.36)}}
 h.t=Math.min(1,h.t+dt/h.d);
 if(h.mod){const c=Math.cos(PL.fi),s=Math.sin(PL.fi);plP1.set(-.47,4.29+.228*c,2.60+.228*s);plF1.set(.10,-.30,1).normalize();plN1.set(1,.12,-.06).normalize()}
 else{const b=PL.th+h.pre*PAS;plN1.set(-Math.sin(b),Math.cos(b)*.9664,Math.cos(b)*.2571);plP1.copy(PLW.c).addScaledVector(plN1,.306);plF1.copy(PLW.n);plF1.x-=h.k*.18;plF1.y+=.10;plF1.addScaledVector(plN1,-plF1.dot(plN1)).normalize()}
 if(h.t<1){const e=h.t*h.t*(3-2*h.t),r=Math.sin(h.t*Math.PI);h.p.lerpVectors(h.p0,plP1,e).addScaledVector(PLW.n,-.085*r);h.p.y+=.02*r;h.f.lerpVectors(h.f0,plF1,e).normalize();h.n.lerpVectors(h.n0,plN1,e).normalize();h.c=lerp(h.mod?1.0:1.45,.55,Math.min(1,r*1.5))}
 else{h.p.copy(plP1);h.f.copy(plF1);h.n.copy(plN1);h.c=(h.mod?1.0:1.45)+.08*PL.bra}}
/* materiale delle persone in cabina: luce dalle finestre davanti, plafoniera, schermi, sole solo dove entra */
const uPlZ={value:V3(0,0,1)},uPlY={value:V3(0,1,0)};
function plVeste(P){const m=P.mat,ob=m.onBeforeCompile;m.customProgramCacheKey=()=>'genteC';m.onBeforeCompile=s=>{ob(s);Object.assign(s.uniforms,{laC:uLaC,laV:uLaV,inK:uInK,bZ:uPlZ,bY:uPlY,scC:uScC});
  s.fragmentShader='uniform vec3 laC,laV,bZ,bY,scC;uniform float inK;\n'+s.fragmentShader.replace('#include <lights_fragment_begin>',LFD).replace('#include <aomap_fragment>',`{vec3 zf=(viewMatrix*vec4(bZ,0.)).xyz,yf=(viewMatrix*vec4(bY,0.)).xyz;float fz=dot(normal,zf),fy=dot(normal,yf);
   vec3 amb=vec3(.07+.30*smoothstep(-.55,1.,fz)+.05*(1.-abs(fy)))*1.5*inK;reflectedLight.indirectDiffuse*=amb;reflectedLight.indirectSpecular*=amb*.7;
   vec3 lv=laV+vViewPosition;float d2=dot(lv,lv);lv/=sqrt(d2);reflectedLight.indirectDiffuse+=(laC*(max(dot(normal,lv)*.8+.2,0.)*.50/(d2+.35)+.05)+scC*max(dot(normal,normalize(zf-yf*.6)),0.)*.30)*material.diffuseColor;}`)}}
/* le stesse luci della cabina sui materiali del capitano realistico (umano.js) */
function plVesteU(mt,k){const ob=mt.onBeforeCompile,key=mt.customProgramCacheKey();mt.customProgramCacheKey=()=>key+'_plancia';mt.onBeforeCompile=s=>{ob(s);Object.assign(s.uniforms,{laC:uLaC,laV:uLaV,inK:uInK,bZ:uPlZ,bY:uPlY,scC:uScC});
  s.fragmentShader='uniform vec3 laC,laV,bZ,bY,scC;uniform float inK;\n'+s.fragmentShader.replace('#include <lights_fragment_begin>',LFD).replace('vec3 totalDiffuse',`{vec3 zf=(viewMatrix*vec4(bZ,0.)).xyz,yf=(viewMatrix*vec4(bY,0.)).xyz;float fz=dot(normal,zf),fy=dot(normal,yf);
   vec3 amb=vec3(.07+.30*smoothstep(-.55,1.,fz)+.05*(1.-abs(fy)))*1.5*inK;reflectedLight.indirectDiffuse*=amb;reflectedLight.indirectSpecular*=amb*.7;
   vec3 lv=laV+vViewPosition;float d2=dot(lv,lv);lv/=sqrt(d2);reflectedLight.indirectDiffuse+=(laC*(max(dot(normal,lv)*.8+.2,0.)*.50/(d2+.35)+.05)+scC*max(dot(normal,normalize(zf-yf*.6)),0.)*.30)*material.diffuseColor*mix(.45,1.,vAo);}
  vec3 totalDiffuse`)}}
/* appena e' arrivato, al timone sale il capitano vero al posto della figura semplice */
function plVero(){if(mobile||PL.um||!PL.tim)return;if(!umOk('capitano')){if(!PL.ud){PL.ud=1;umDati('capitano').catch(()=>{})}return}PL.um=1;const P=umFai('capitano'),v=PL.tim;for(const m of P.parti)if(m.material.userData.u)plVesteU(m.material);P.tinte?.({},0);P.sc=1;P.g.position.copy(v.g.position);P.g.visible=false;cabina.add(P.g);
 (R.compileAsync?R.compileAsync(P.g,camera,scene):Promise.resolve()).catch(()=>{}).then(()=>{v.g.visible=false;cabina.remove(v.g);PL.tim=P})}
/* maglione di lana greggia, pantaloni blu, berretto scuro, barba grigia: diverso dall'uomo in coperta */
const PLCOL={maglia:'#c9bda2',calzoni:'#232f3d',stivali:'#2b2119',berretto:'#6b2a22',barba:'#a8a298',capelli:'#8c867b',pelle:'#c08a68'};
/* per gli occhi di chi timona servono braccia piu' lunghe, con la stessa grossezza: allungo i vertici lungo braccio e avambraccio nella posa di riposo */
const plDi=['man','dit','fal','pol','pol0','pol1','pol2',...['ind','med','anu','mig'].flatMap(d=>[1,2,3].map(n=>d+n))];
function plLunghe(k,ka=k){const g=GENTE.uomo,B_=GENTE.B,at={...g.at},P=g.at.position.array.slice(),gi={};for(const n in g.gi)gi[n]=g.gi[n].clone();const I=g.at.skinIndex.array,W=g.at.skinWeight.array,sp=(q,b,p,o)=>{const a=g.gi['bra'+q],e=g.gi['ava'+q],m=g.gi['man'+q];if(b==='bra'){plB.subVectors(e,a);const l=plB.length();plB.divideScalar(l);return o.copy(plB).multiplyScalar(clamp(plA.subVectors(p,a).dot(plB),0,l)*(k-1))}plB.subVectors(m,e);const l=plB.length();plB.divideScalar(l);const t=b==='ava'?clamp(plA.subVectors(p,e).dot(plB),0,l):l;return o.copy(plB).multiplyScalar(t*(ka-1)).addScaledVector(plA.subVectors(e,a),k-1)},
  chi={};for(const q of['S','D']){for(const b of['bra','ava',...plDi])chi[B_[b+q]]=[q,b]}const v=V3(),o=V3(),s=V3();for(let i=0;i<P.length/3;i++){v.set(P[i*3],P[i*3+1],P[i*3+2]);s.set(0,0,0);for(let j=0;j<4;j++){const w=W[i*4+j],c=chi[I[i*4+j]];if(w&&c)s.addScaledVector(sp(c[0],c[1],v,o),w/255)}P[i*3]+=s.x;P[i*3+1]+=s.y;P[i*3+2]+=s.z}
 for(const q of['S','D'])for(const b of['ava',...plDi]){const n=b+q;gi[n].add(sp(q,b==='ava'?'ava':'man',g.gi[n],o))}gi.punta.add(sp('S','man',g.gi.punta,o));at.position=new T.BufferAttribute(P,3);return{...g,at,gi}}
function plCrea(){if(PL.tim||!GENTE)return;const f=(o,s,x,y,z)=>{const P=new Persona({col:PLCOL,via:['giubbotto','strisce','cinghie','capelli',...(o.via||[])],lod:o.lod||0,s,vicino:o.vicino||0,iri:'#5f7f95',ru:1.15});plVeste(P);P.sc=s;P.g.position.set(x,y,z);P.g.visible=false;P.m.castShadow=!o.via;cabina.add(P.g);return P};
 PL.tim=f({},1.05,0,3.425,1.80);PL.lon=f({lod:1},1.05,0,3.425,1.80);{const u=GENTE.uomo;GENTE.uomo=plLunghe(1.52);PL.io=f({vicino:1,via:['pelle','occhio','capelli','barba','berretto']},1.08,0,3.32,1.42);GENTE.uomo=u}}
/* corpo: piedi fermi sul carabottino, bacino che segue la verticale, busto che si allunga quanto basta perche' le mani arrivino, testa verso lo sguardo */
function plPosa(P,io){const s=P.sc,o=P.g.position,be=PL.be*(io?.55:1),ga=PL.ga*(io?.5:1),lw=PL.leW,inc=(io?.16:.12)+ga*.7+PL.bra*(io?.06:.17)+lw*(io?0:.16),yw=lw*(io?.42:.34)-PL.th*.06+PL.gy*.10,re=.011*Math.sin(time*1.55);
 P.zero();P.rad.y-=(io?.10:.02)+PL.gi;P.rad.x+=.80*Math.sin(be);P.rad.z+=.50*ga+.02-PL.bra*.04+lw*(io?0:.05);
 P.e('bacino',inc*.25,yw*.2,-be*.45).e('vita',inc*.42,yw*.3,-be*.35).e('torace',inc*.33+re,yw*.5,-be*.12);
 const hy=clamp(PL.gy-yw,-1.35,1.35),hp=PL.gp-inc*.95-ga*.3;P.e('collo',hp*.38,hy*.38,be*.25).e('testa',hp*.62,hy*.62,be*.25);P.fk(0,7).fk(12,14);
 let de=0;for(const h of[plS,plD]){h.pal.crossVectors(h.f,h.n).multiplyScalar(h.k);h.l.copy(h.p).sub(o).divideScalar(s).addScaledVector(h.f,-.094).addScaledVector(h.pal,-.029);const R=P.R['bra'+h.s],L=(R.la+R.lb)*.982,b=P.mp[P.i('bra'+h.s)],x=h.l.x-b.x,y=h.l.y-b.y,z=h.l.z-b.z,q=L*L-x*x-y*y;if(z*z>q)de=Math.max(de,z-Math.sqrt(Math.max(q,0)))}
 P.rad.z+=io?Math.min(de,.02+.07*lw):de;P.fk(0,6).fk(12,13);
 for(const h of[plS,plD]){vW2.set(h.k*.165,P.gi.pieS.y,h.k*.035-.04);P.piede(h.s,vW2,AVANTI,h.k*.20);tP.set(h.k*.62,-.9,-.35);P.mano(h.s,h.l,h.f,h.n,tP);const o_=(h.mod?.42:.80)*Math.min(1,h.c/1.4);if(P.R['dit'+h.s])P.stringi(h.s,plA.copy(h.p).sub(o).divideScalar(s),h.n,(h.mod?.017:.0165)/s,clamp((h.c-.55)/(h.mod?.45:.85),0,1),.45);else P.dita(h.s,h.c,h.c*1.10,o_);if(!P.R['dit'+h.s])P.lq[P.i('pol'+h.s)].setFromAxisAngle(plA.set(.53,-.85*h.k,0),(h.mod?.55:1.12)*Math.min(1,h.c/1.4))}
 P.fk(5).fine()}
/* dove guarda: la prua, e ogni tanto bussola, schermi, quadranti, finestrini */
const PLSG=[[0,.60,.9],[.42,.26,1.3],[-.42,.26,1.3],[-.72,.30,1.1],[1.05,.02,1.5],[-1.05,.02,1.5],[.55,-.02,1.6],[0,-.45,.8]];
function plSguardo(dt){const R=U?.onda;if((PL.tt-=dt)<0){if(PL.gl){PL.gl=0;PL.tt=rnd(7,3);PL.ty=0;PL.tp=.05}else{const g=PLSG[Math.random()*PLSG.length|0];PL.gl=1;PL.tt=g[2]*rnd(1.3,.8);PL.ty=g[0];PL.tp=g[1]}}
 let y=PL.ty+.05*Math.sin(time*.37),p=PL.tp+.02*Math.sin(time*.53+1);if(!PL.gl)y-=S.rud*.35;if(R?.on&&!R.hit){y=clamp(wrapA(Math.atan2(-R.dx,-R.dz)-(B.hd||0)),-1.25,1.25);p=0}
 const k=1-Math.exp(-dt*6);PL.gy+=(y-PL.gy)*k;PL.gp+=(p-PL.gp)*k}
G.su('onda',()=>{PL.bra1=1});G.su('colpo',(R,c)=>{PL.col=1;PL.bra1=0;PL.sch=Math.max(PL.sch,.6+.4*c);plU.set(R.dx,0,R.dz).applyQuaternion(plQ.copy(B.q).invert());PL.bv+=plU.x*1.5;PL.gv+=plU.z*.9;PLT.v.addScaledVector(plU,.9)});
G.su('porto',()=>{PL.bra1=0});G.su('salpa',()=>{PL.bra1=0;PL.scia.length=0});PL.scia=[];
/* ── Occhi di chi timona ── */
const PLT={o:V3(),v:V3(),a:V3(),vp:V3(),ti:new T.Quaternion(),k:0};
function plCam(dt){const y=clamp(O.yaw-G.y0,-2.8,2.8);O.yaw=G.y0+y;const po=camera.aspect<1,p=clamp((po?-.24:-.245)-(O.pit-G.p0)*1.7,-1.15,.85),t=PLT;PL.guY=y;PL.guP=p;
 // la testa ha il suo peso: resta indietro quando la barca scatta, il collo raddrizza meta' del rollio
 if(t.k){plA.copy(B.v).sub(t.vp).divideScalar(Math.max(dt,.004)).clampLength(0,14);t.a.lerp(plA.applyQuaternion(plQ.copy(B.q).invert()),1-Math.exp(-dt*7))}t.vp.copy(B.v);
 for(let i=0,n=Math.ceil(dt/.012),h=dt/n;i<n;i++){t.v.addScaledVector(t.a,-.55*h).addScaledVector(t.o,-70*h).multiplyScalar(Math.exp(-11*h));t.o.addScaledVector(t.v,h)}t.o.clampLength(0,.075);
 plQ.setFromAxisAngle(SU_,B.hd||0);plQ2.copy(plQ).invert().multiply(B.q);if(!t.k){t.ti.copy(plQ2);t.k=1}else t.ti.slerp(plQ2,1-Math.exp(-dt*10));plQ2.copy(t.ti).slerp(plQ3.identity(),.45);plQ.multiply(plQ2);
 const cp=Math.cos(p),gi=sstep(.42,1.0,-p)*sstep(1.7,1.1,Math.abs(y));plOc.set(-Math.sin(y)*.07+PL.be*.30,4.985-PL.gi*.5+.004*Math.sin(time*1.55)-.03*gi,1.50+.07*Math.cos(y)+PL.ga*.18+.30*gi).add(t.o);
 plOc.x=clamp(plOc.x,-1.2,1.2);plOc.add(PLO);plOc.applyQuaternion(B.q).add(B.p);plVe.set(-Math.sin(y)*cp,Math.sin(p),Math.cos(y)*cp).applyQuaternion(plQ);camP.copy(plOc);camT.copy(plOc).addScaledVector(plVe,30);camera.up.set(0,1,0).applyQuaternion(plQ);
 fovT=clamp((po?84:66)*clamp(O.dist/G.d0,.4,1.3),26,92);if(PL.era!==1){PL.era=1;camera.fov=fovT}camInit=0}
/* ── Luce della cabina: plafoniera, rossa di guardia o buio (tasto I, o un tocco sulla lampada); l'occhio si abitua; i lampi entrano dalle finestre ── */
const plRossa=new T.Mesh(new T.SphereGeometry(.045,18,8,0,7,Math.PI/2,Math.PI/2),new T.MeshBasicMaterial({color:0}));plRossa.position.set(0,5.682,2.45);cabina.add(plRossa);
function plLuci(k){const g=uLit.value,m=k?PL.lamp:0,c=uLaC.value;if(m===1)c.set(1,.085,.035).multiplyScalar(g*1.5);else if(m===2)c.set(0,0,0);else c.set(1,.77,.50).multiplyScalar(g*(k?1.7:2.4));
 uLaV.value.set(0,5.62,m===1?2.45:.95).add(PLO).applyMatrix4(boat.matrixWorld).applyMatrix4(camera.matrixWorldInverse);const on=m?0:1;plaf.material.color.setRGB(c.x*2.2*on+.03,c.y*2.2*on+.03,c.z*2.2*on+.03);plRossa.material.color.setRGB(m===1?g*9+.05:.05,m===1?g*.5:.008,.006);
 PL.ik+=((k?({day:2.5,dusk:3.4,night:3.4,sunset:4.6})[S.tod]:1.5)-PL.ik)*.06;const f=SKU.flash.value.w;uInK.value=PL.ik*(1+Math.min(16,f*.8/Math.max(.03,pal.amb.g)))}
const plLampada=()=>{PL.lamp=(PL.lamp+1)%3;say(['Plafoniera accesa','Luce rossa di guardia','Luce spenta'][PL.lamp],'',1.4)};
act.i=()=>{if(dentro)plLampada()};
{let x0=0,y0=0,t0=0;canvas.addEventListener('pointerdown',e=>{x0=e.clientX;y0=e.clientY;t0=performance.now()});canvas.addEventListener('pointerup',e=>{if(!PL.fp||performance.now()-t0>350||Math.hypot(e.clientX-x0,e.clientY-y0)>9)return;const r=canvas.getBoundingClientRect();plA.set((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2,.5).unproject(camera).sub(camera.position).normalize();for(const l of[plaf,plRossa]){l.getWorldPosition(plB).sub(camera.position);if(plB.angleTo(plA)<.14){plLampada();break}}})}
/* ── Schermi: una tela sola per tre vetri (radar, ecoscandaglio, carta), ridisegnata nove volte al secondo e solo se si vede; la spazzata la fa la scheda ── */
const PLX=mobile?.64:1,plCv=document.createElement('canvas');plCv.width=1536*PLX;plCv.height=372*PLX;
const plG=plCv.getContext('2d'),plTx=new T.CanvasTexture(plCv);plTx.colorSpace=T.SRGBColorSpace;plTx.generateMipmaps=false;plTx.minFilter=T.LinearFilter;plTx.anisotropy=4;
const plSch=new T.ShaderMaterial({uniforms:{t:{value:plTx},lu:{value:1},sw:{value:0},cOut:{value:pal.fog}},vertexShader:'varying vec2 vU;varying vec3 vN,vP;void main(){vU=uv;vec4 p=modelViewMatrix*vec4(position,1.);vP=p.xyz;vN=normalMatrix*normal;gl_Position=projectionMatrix*p;}',
 fragmentShader:`uniform sampler2D t;uniform float lu,sw;uniform vec3 cOut;varying vec2 vU;varying vec3 vN,vP;void main(){vec3 c=texture2D(t,vU).rgb;vec2 px=vec2(vU.x*1536.,(1.-vU.y)*372.);
 if(px.x<512.){vec2 d=px-vec2(186.,186.);float r=length(d);if(r<172.){float a=mod(sw-atan(d.x,-d.y),6.28318);c=c*(.62+.75*exp(-a*.75))+vec3(.02,.13,.075)*exp(-a*2.6)+vec3(.10,.5,.3)*smoothstep(.02,.0,a);}}
 vec2 q=abs(fract(vec2(vU.x*3.,vU.y))-.5)*2.;c*=1.-.35*pow(max(q.x,q.y),10.);float fr=pow(1.-abs(dot(normalize(vP),normalize(vN))),3.);gl_FragColor=vec4(c*lu*1.25+cOut*(.012+.10*fr),1.);}`});
{const g=new T.BufferGeometry(),P=[],N=[],V=[],I=[];[[-.70,3.10,.16],[.70,3.10,-.16],[1.30,2.98,-.42]].forEach(([x,z,ry],i)=>{const e=new T.Euler(.20,ry,0,'YXZ'),c=V3(x,4.60,z),n=V3(0,0,-1).applyEuler(e);[[1,-1],[-1,-1],[-1,1],[1,1]].forEach(([a,b],j)=>{P.push(...V3(a*.235,b*.17,-.0275).applyEuler(e).add(c).toArray());N.push(...n.toArray());V.push((i+(a<0?1:0))/3,b>0?1:0)});I.push(i*4,i*4+1,i*4+2,i*4,i*4+2,i*4+3)});
 g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('uv',new T.Float32BufferAttribute(V,2));g.setIndex(I);cabina.add(new T.Mesh(g,plSch))}
const plF=(g,s,t,x,y,c,al='left',w=600)=>{g.font=`${w} ${s}px "Barlow Condensed","Arial Narrow",sans-serif`;g.textAlign=al;g.fillStyle=c;g.fillText(t,x,y)},plN=(n,d=0)=>n.toFixed(d).replace('.',',');
const plGr=()=>(360-(B.hd||0)*57.29578+360)%360;
function plRadar(g){const c=186,r=172,u=modo==='uscita'?U:null,rg=400,k=r/rg,h=B.hd||0,sn=Math.sin(h),cs=Math.cos(h),pr=(x,z)=>{const a=x-B.p.x,b=z-B.p.z;return[c+(b*sn-a*cs)*k,c-(a*sn+b*cs)*k]};
 g.fillStyle='#05100f';g.fillRect(0,0,512,372);g.save();g.beginPath();g.arc(c,c,r,0,6.3);g.fillStyle='#04211c';g.fill();g.clip();
 // eco del mare e della pioggia
 {const n=60+cur*170,R0=r*(.10+.34*cur);for(let i=0;i<n;i++){const a=Math.random()*6.283,q=R0*Math.pow(Math.random(),.7);g.fillStyle=`rgba(210,200,70,${.10+.35*Math.random()})`;g.fillRect(c+Math.cos(a)*q,c+Math.sin(a)*q,2.5,2)}for(let i=0;i<S.rain*120;i++){const a=Math.random()*6.283,q=r*Math.sqrt(Math.random());g.fillStyle=`rgba(90,190,120,${.12+.2*Math.random()})`;g.fillRect(c+Math.cos(a)*q,c+Math.sin(a)*q,3,2)}}
 if(u){const w=(X,Z)=>pr(...toW(X,Z));if(u.Z<rg*1.1+130){g.fillStyle='#8c7a1f';g.strokeStyle='#ffd84a';g.lineWidth=5;g.beginPath();for(let i=-16;i<=16;i++){const X=u.X+i*rg/11;g.lineTo(...w(X,coastZ(X)))}g.stroke();g.lineTo(...w(u.X+rg*1.6,-1200));g.lineTo(...w(u.X-rg*1.6,-1200));g.fill();g.strokeStyle='#ffc93a';g.lineCap='round';g.lineWidth=Math.max(4,12*k);for(const s of SEGS){g.beginPath();g.moveTo(...w(s[0],s[1]));g.lineTo(...w(s[2],s[3]));g.stroke()}}
  const R=u.onda;if(R.on&&!R.hit){g.strokeStyle='#ff5030';g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(...pr(R.x-R.dz*80,R.z+R.dx*80));g.lineTo(...pr(R.x+R.dz*80,R.z-R.dx*80));g.stroke()}
  if(u.sos.s===1){const[a,b]=pr(u.sos.x,u.sos.z),d=Math.hypot(a-c,b-c),q=d>r-14?(r-14)/d:1,X=c+(a-c)*q,Y=c+(b-c)*q;g.strokeStyle='#ff9040';g.lineWidth=3;g.strokeRect(X-9,Y-9,18,18);if(time%.8<.5){g.fillStyle='#ff9040';g.fillRect(X-4,Y-4,8,8)}}}
 g.strokeStyle='rgba(90,220,170,.42)';g.lineWidth=1.5;for(const q of[.25,.5,.75]){g.beginPath();g.arc(c,c,r*q,0,6.3);g.stroke()}g.strokeStyle='rgba(150,255,210,.8)';g.beginPath();g.moveTo(c,c);g.lineTo(c,c-r);g.stroke();g.restore();
 g.strokeStyle='#4fae8c';g.lineWidth=2;g.beginPath();g.arc(c,c,r,0,6.3);g.stroke();const hd=plGr();for(let i=0;i<36;i++){const a=(i*10-hd)*.0174533,l=i%3?5:11;g.beginPath();g.moveTo(c+Math.sin(a)*r,c-Math.cos(a)*r);g.lineTo(c+Math.sin(a)*(r-l),c-Math.cos(a)*(r-l));g.stroke()}
 const x=386;plF(g,20,'RADAR',x,30,'#58c79e');plF(g,46,String(rg),x,78,'#e8fff4');plF(g,18,'m fondo scala',x,98,'#58c79e');plF(g,20,'PRUA',x,140,'#58c79e');plF(g,42,String(Math.round(hd)%360).padStart(3,'0')+'°',x,180,'#ffe27a');plF(g,20,'VELOCITÀ',x,222,'#58c79e');plF(g,42,plN(Math.abs(B.spd)*1.944,1),x,262,'#ffe27a');plF(g,18,'nodi',x+70,262,'#58c79e');
 const on=u?.onda.on&&!u.onda.hit;if(on&&time%.6<.36){g.fillStyle='#c62a14';g.fillRect(x-6,290,126,56);plF(g,24,'ONDA',x+57,314,'#fff','center',700);plF(g,20,'PRUA ALL\'ARCO',x+57,337,'#fff','center')}else plF(g,18,u?.sos.s===1?'SOS in zona':'Guardia attiva',x,322,u?.sos.s===1?'#ff9040':'#3f8f72')}
/* fondo e pesci: scorre su una sua tela piccola */
const plE=(()=>{const c=document.createElement('canvas');c.width=372;c.height=300;const g=c.getContext('2d');g.fillStyle='#04172a';g.fillRect(0,0,372,300);return g})(),plAr=[];let plEn=0;
function plEco(g){const e=plE,u=modo==='uscita'?U:null,L=3,h0=u?Math.max(2,G.fondo?.(u.X,u.Z)??u.fondo):64;for(let q=0;q<2;q++){plEn++;const f=216+Math.sin(plEn*.05)*9+Math.sin(plEn*.13+1)*5+Math.sin(plEn*.31)*2.5,d=.10+.10*Math.sin(plEn*.02);PL.fon=h0+(f-216)*.02;e.drawImage(e.canvas,-L,0);const x=372-L;e.fillStyle='#04172a';e.fillRect(x,0,L,300);
  let y=0;while(y<13+cur*22){e.fillStyle=['#d8391f','#f2a02c','#6fd06a','#2c8fbf'][Math.min(3,y/(4+cur*8)|0)];e.fillRect(x,y,L,3);y+=3}for(let i=0;i<5;i++){e.fillStyle=`rgba(70,150,200,${Math.random()*.4})`;e.fillRect(x,Math.random()*f,L,2)}
  for(let i=Math.floor(d*2.4+Math.random());i>0;i--)plAr.push({y:f*(.32+.56*Math.sqrt(Math.random())),l:8+Math.random()*15,i:0,c:d*(.35+.65*Math.random())});
  for(let i=plAr.length-1;i>=0;i--){const a=plAr[i],t=a.i++/a.l*2-1;if(t>1){plAr.splice(i,1);continue}const w=7-Math.abs(t)*4;e.fillStyle='#2f7fc0';e.fillRect(x,a.y+t*t*11-2,L,w+4);e.fillStyle=['#49c08e','#b8dc4e','#ffc93a','#ff7a2e','#e8331f'][Math.min(4,a.c*5.6|0)];e.fillRect(x,a.y+t*t*11,L,w)}
  [['#ffd25a',4],['#ec5a25',9],['#a82d18',12],['#5a1f16',16],['#26121a',99]].reduce((y,[c,h])=>{e.fillStyle=c;e.fillRect(x,y,L,h);return y+h-Math.random()*2},f);}
 g.fillStyle='#04101c';g.fillRect(512,0,512,372);g.drawImage(e.canvas,520,58,372,300);g.fillStyle='rgba(4,16,28,.55)';g.fillRect(512,0,512,54);plF(g,50,plN(PL.fon,1),526,46,'#ffffff');plF(g,24,'m',526+plN(PL.fon,1).length*21+6,46,'#8fc6ea');plF(g,20,'200 kHz',760,28,'#5b9ac4');plF(g,20,'GUADAGNO 7',760,48,'#5b9ac4');
 g.strokeStyle='rgba(140,190,220,.45)';g.lineWidth=1;for(let i=0;i<=4;i++){const y=60+i*72;g.beginPath();g.moveTo(520,y);g.lineTo(892,y);g.stroke();plF(g,20,String(Math.round(i*h0*300/216/4.15)),900,y+7,'#a9cfe6')}
 const X=944;['#e8331f','#ff7a2e','#ffc93a','#b8dc4e','#49c08e','#2f7fc0','#1b4a78'].forEach((c,i)=>{g.fillStyle=c;g.fillRect(X+44,70+i*26,14,26)});plF(g,18,'ACQUA',X-4,296,'#5b9ac4');plF(g,28,plN(S.tod==='night'?14.2:15.6,1)+'°',X-4,322,'#ffffff');plF(g,18,'ECO',X-4,352,'#5b9ac4')}
/* carta: nord in alto, scia, zona delle ricerche, porto; di lato il motore e lo scafo */
function plCarta(g){const x0=1024,W=360,H=372,u=modo==='uscita'?U:null,cx=x0+W/2,cy=H/2,k=u?Math.min(.62,160/Math.max(260,u.dP*.75)):.3;PL.ck=PL.ck?PL.ck+(k-PL.ck)*.1:k;const K=PL.ck,X=x=>cx-(x-B.p.x)*K,Y=z=>cy-(z-B.p.z)*K;
 g.save();g.beginPath();g.rect(x0,0,W,H);g.clip();g.fillStyle='#a9cfe0';g.fillRect(x0,0,W,H);
 g.lineWidth=1;g.strokeStyle='rgba(30,80,110,.25)';const st=100*(K<.3?2:1);for(let x=Math.floor((B.p.x-W/2/K)/st)*st;x<B.p.x+W/2/K+st;x+=st){g.beginPath();g.moveTo(X(x),0);g.lineTo(X(x),H);g.stroke()}for(let z=Math.floor((B.p.z-H/2/K)/st)*st;z<B.p.z+H/2/K+st;z+=st){g.beginPath();g.moveTo(x0,Y(z));g.lineTo(x0+W,Y(z));g.stroke()}
 if(u){const P=(a,b)=>{const q=toW(a,b);return[X(q[0]),Y(q[1])]},ra=W/K*.75,li=(o)=>{g.beginPath();for(let i=-20;i<=20;i++){const a=u.X+i*ra/20;g.lineTo(...P(a,coastZ(a)+o))}};
  for(const[o,c]of[[190,'#9cc6da'],[110,'#8bbbd3'],[48,'#cfe6ea']]){li(o);g.strokeStyle='rgba(40,100,140,.45)';g.lineWidth=1.5;g.lineTo(...P(u.X+ra,-2000));g.lineTo(...P(u.X-ra,-2000));g.fillStyle=c;g.globalAlpha=.55;g.fill();g.globalAlpha=1;g.stroke()}
  li(0);g.lineTo(...P(u.X+ra,-2000));g.lineTo(...P(u.X-ra,-2000));g.fillStyle='#ecdca0';g.fill();g.strokeStyle='#6a5a2c';g.lineWidth=2.5;g.stroke();g.lineCap='round';g.lineWidth=Math.max(3,10*K);for(const s of SEGS){g.beginPath();g.moveTo(...P(s[0],s[1]));g.lineTo(...P(s[2],s[3]));g.stroke()}
  g.setLineDash([9,7]);g.strokeStyle='#b0208a';g.lineWidth=2.5;g.beginPath();g.moveTo(cx,cy);g.lineTo(...(u.fine||u.salvi?P(0,50):[X(u.cx),Y(u.cz)]));g.stroke();g.beginPath();g.arc(X(u.cx),Y(u.cz),u.raggio*K,0,6.3);g.stroke();g.setLineDash([]);plF(g,19,u.nome,X(u.cx),Y(u.cz)-u.raggio*K-6,'#8a1a6c','center');
  const p=P(0,20);g.fillStyle='#8a1a6c';g.beginPath();g.arc(p[0],p[1],6,0,6.3);g.fill();plF(g,19,'Porto',p[0]+11,p[1]+6,'#3a2c10');if(u.sos.s===1&&time%.8<.5){g.fillStyle='#e04a10';g.beginPath();g.arc(X(u.sos.x),Y(u.sos.z),9,0,6.3);g.fill()}}
 g.strokeStyle='#1d3f8c';g.lineWidth=2.5;g.beginPath();for(const q of PL.scia)g.lineTo(X(q[0]),Y(q[1]));g.lineTo(cx,cy);g.stroke();
 g.save();g.translate(cx,cy);g.rotate(-(B.hd||0));g.strokeStyle='#c4200e';g.lineWidth=2;g.beginPath();g.moveTo(0,-12);g.lineTo(0,-52);g.stroke();g.fillStyle='#c4200e';g.beginPath();g.moveTo(0,-15);g.quadraticCurveTo(9,-2,7,12);g.lineTo(-7,12);g.quadraticCurveTo(-9,-2,0,-15);g.fill();g.restore();
 g.fillStyle='rgba(16,36,52,.86)';g.fillRect(x0,H-32,W,32);{const la=44.31+B.p.z/111e3,lo=9.15-B.p.x/79e3;plF(g,21,`N 44° ${plN((la-44)*60,3)}'   E 9° ${plN((lo-9)*60,3)}'`,x0+12,H-9,'#dff0fa')}
 g.fillStyle='rgba(16,36,52,.86)';g.beginPath();g.moveTo(x0+26,14);g.lineTo(x0+36,46);g.lineTo(x0+26,39);g.lineTo(x0+16,46);g.fill();plF(g,18,'N',x0+26,64,'#102434','center',700);g.restore();
 const x=x0+W+12,ma=(u?.hull??PG.hull)<45;g.fillStyle='#0a141c';g.fillRect(x0+W,0,152,H);const ri=(y,n,v,c='#eaf6ff',q)=>{plF(g,17,n,x,y,'#6d9ab4');plF(g,32,v,x,y+31,c);if(q!==undefined){g.fillStyle='#1e3442';g.fillRect(x,y+37,128,6);g.fillStyle=c;g.fillRect(x,y+37,128*clamp(q,0,1),6)}};
 ri(22,'GIRI',String(Math.round(PL.giri*2200/10)*10),'#8fe0a8',PL.giri);ri(92,'ACQUA MOTORE',Math.round(48+PL.tem*70)+'°',PL.tem>.74?'#ff6a4a':'#eaf6ff',PL.tem);ri(162,'GASOLIO',Math.round(PL.gas*100)+'%','#eaf6ff',PL.gas);ri(232,'SCAFO',Math.round(u?.hull??PG.hull)+'%',ma?(time%.7<.4?'#ff4a30':'#7a2014'):'#8fe0a8',(u?.hull??PG.hull)/100);ri(302,'SOCCORSI',String(u?.salvi||0),'#ffd76a')}
/* ── Spie: radio che lampeggia quando arriva un messaggio, allarmi ── */
const plSp=new T.InstancedMesh(new T.SphereGeometry(.0085,10,6),new T.MeshBasicMaterial(),6),PLSP=[[.72,5.645,3.245],[-1.00,5.645,3.245],[-.10,5.655,3.268],[0,5.655,3.268],[.10,5.655,3.268],[.985,4.262,2.86]],plK=new T.Color();
PLSP.forEach((p,i)=>{plSp.setMatrixAt(i,plM.makeTranslation(...p));plSp.setColorAt(i,plK.setScalar(0))});plSp.frustumCulled=false;cabina.add(plSp);
/* ── Vapore dalla tazza e dal termos, pulviscolo nei fasci di sole ── */
const plVa=new T.Mesh((()=>{const g=new T.InstancedBufferGeometry(),q=new T.PlaneGeometry(1,1,1,6);g.index=q.index;g.setAttribute('position',q.attributes.position);g.setAttribute('uv',q.attributes.uv);g.setAttribute('o',new T.InstancedBufferAttribute(new Float32Array([1.584,4.255,.507,.26, 1.70,4.452,.468,.20]),4));g.instanceCount=2;return g})(),
 new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{time:uT,wT:{value:wearT.texture},c:{value:V3()},in_:{value:V3()}},vertexShader:'attribute vec4 o;uniform vec3 in_;uniform float time;varying vec2 vU;varying float vS;void main(){vU=uv;vS=o.x*7.;vec4 b=modelViewMatrix*vec4(o.xyz,1.);vec3 u=(modelViewMatrix*vec4(in_,0.)).xyz,s=normalize(cross(u,b.xyz));float k=uv.y;b.xyz+=u*k*o.w+s*(position.x*o.w*(.22+.45*k)+(.10*k*k*sin(time*.9+vS+k*4.))*o.w);gl_Position=projectionMatrix*b;}',
 fragmentShader:'uniform sampler2D wT;uniform vec3 c;uniform float time;varying vec2 vU;varying float vS;void main(){vec2 p=vec2(vU.x*.30+vS+.03*sin(vU.y*7.+time*.8),vU.y*.42-time*.085);float n=texture2D(wT,p).r*.6+texture2D(wT,p*2.3+.3).g*.4,e=smoothstep(0.,.35,vU.x)*smoothstep(1.,.65,vU.x)*smoothstep(0.,.10,vU.y)*pow(1.-vU.y,1.3);float a=smoothstep(.40,.78,n)*e*.42;if(a<.004)discard;gl_FragColor=vec4(c,a);}'}));plVa.frustumCulled=false;plVa.renderOrder=4;cabina.add(plVa);
const plPu=new T.Points((()=>{const n=mobile?90:220,a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=rnd(1.75,-1.75);a[i*3+1]=rnd(5.6,3.7);a[i*3+2]=rnd(3.3,-.55)}const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(a,3));return g})(),
 new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{time:uT,su:{value:V3()},c:{value:V3()},h:{value:600}},vertexShader:`uniform float time,h;uniform vec3 su;varying float vA;void main(){vec3 p=position;float a=p.x*17.+p.z*31.;p+=vec3(.10*sin(time*.21+a),.09*sin(time*.17+a*1.7),.10*cos(time*.19+a*.6));
  // il granello brilla solo se il raggio di sole che lo tocca passa da una finestra
  float l=0.;if(su.z>.02){vec3 q=p+su*((3.72-p.z)/su.z);l=max(l,smoothstep(.33,.28,abs(fract(q.x/.73+.5)-.5)*.73)*smoothstep(.52,.44,abs(q.y-4.86))*step(abs(q.x),1.8));}if(su.z<-.02){vec3 q=p+su*((-.63-p.z)/su.z);l=max(l,smoothstep(.44,.38,abs(abs(q.x)-.95))*smoothstep(.38,.30,abs(q.y-4.92)));}
  if(abs(su.x)>.02){vec3 q=p+su*((sign(su.x)*1.82-p.x)/su.x);l=max(l,smoothstep(.43,.36,abs(fract(q.z-.5)-.5))*smoothstep(.49,.40,abs(q.y-4.88))*step(.5,q.z)*step(q.z,3.5));}
  vec4 m=modelViewMatrix*vec4(p,1.);vA=l*(.55+.45*sin(time*1.3+a*5.))*smoothstep(.12,.4,-m.z);gl_Position=projectionMatrix*m;gl_PointSize=clamp(h*.0042/max(-m.z,.1),1.,5.);}`,fragmentShader:'uniform vec3 c;varying float vA;void main(){float r=length(gl_PointCoord-.5);float a=smoothstep(.5,.1,r)*vA;if(a<.01)discard;gl_FragColor=vec4(c*a,a);}'}));plPu.frustumCulled=false;plPu.renderOrder=4;plPu.visible=false;cabina.add(plPu);
/* ── A ogni fotogramma ── */
function plStep(dt){if(PL.bra1&&!U?.onda.on)PL.bra1=0;const fp=S.cam===1&&!G.cam&&!cfg.view;if(!fp)PL.era=0,PLT.k=0;PL.fp=fp;if(PL.den!==dentro){PL.den=dentro;G.di('dentro',dentro?1:0)}
 const vis=cabOn,k=d=>1-Math.exp(-dt*d);
 // ruota e manetta
 const th=B.rud*2.2+.030*(.3+cur)*(Math.sin(time*1.7)+.6*Math.sin(time*2.9+1)),o=PL.th;PL.th+=(th-PL.th)*k(11);PL.thv+=((PL.th-o)/Math.max(dt,.004)-PL.thv)*k(14);
 const dv=S.thr-PL.thr;if(Math.abs(dv)>.004)PL.leT=1.1;PL.thr=S.thr;PL.fi+=(-.85+.85*S.thr-PL.fi)*k(9);
 // ogni tanto, col mare calmo, tiene la destra sulla manetta
 if((PL.riposo-=dt)<0){PL.riposo=rnd(22,9);if(cur<.55&&!PL.bra1&&Math.abs(PL.th)<.4)PL.leT=rnd(5,2.5)}if(Math.abs(PL.thv)>1.2&&Math.abs(dv)<.004)PL.leT=0;PL.leT=PL.bra1?0:Math.max(0,PL.leT-dt);PL.leW+=((plD.mod?1:0)-PL.leW)*k(6);
 plMano(plS,plD,dt);plMano(plD,plS,dt);
 // corpo: molla verso la verticale vera
 plU.set(0,1,0).applyQuaternion(plQ.copy(B.q).invert());const tb=clamp(Math.atan2(plU.x,plU.y)*.62,-.30,.30),tg=clamp(Math.atan2(plU.z,plU.y)*.55,-.2,.2),n=Math.ceil(dt/.02),h=dt/n;for(let i=0;i<n;i++){PL.bv+=((tb-PL.be)*42-PL.bv*8.5)*h;PL.be=clamp(PL.be+PL.bv*h,-.38,.38);PL.gv+=((tg-PL.ga)*42-PL.gv*8.5)*h;PL.ga=clamp(PL.ga+PL.gv*h,-.28,.28)}
 PL.col=Math.max(0,PL.col-dt*.8);PL.bra+=((PL.bra1||PL.col>.1?1:0)-PL.bra)*k(5);PL.gi+=(.015+Math.min(.10,B.w.length()*.055+B.slam*.05)+PL.bra*.05+PL.col*.07-PL.gi)*k(8);plSguardo(dt);
 if(vis&&PL.tim){plVero();const d=camera.position.distanceTo(boat.position),v=!fp&&(!inCab()||cfg.view||G.cam);PL.tim.g.visible=!!v&&d<11;PL.lon.g.visible=!!v&&d>=11;const P=d<11?PL.tim:PL.lon;if(v){plPosa(P,0);P.faccia?.(dt);P.sgu?.set(clamp((PL.ty-PL.gy)*.5,-.35,.35)+.05*Math.sin(time*1.3),clamp((PL.tp-PL.gp)*.4,-.2,.2),0)}
  const io=fp&&Math.abs(PL.guY||0)<1.45;PL.io.g.visible=io;if(io)plPosa(PL.io,1);uPlZ.value.set(0,0,1).applyQuaternion(B.q);uPlY.value.set(0,1,0).applyQuaternion(B.q)}
 // schizzi e condensa sui vetri
 if(B.hit>.35)PL.sch=Math.min(1,Math.max(PL.sch,B.hit*.7));PL.sch=Math.max(0,PL.sch-dt*.75);uSc.value.set(PL.sch,PL.app,vis&&dentro?1:0,0);PL.app+=((S.rain>.05?.35+.65*S.rain:0)*(MODB.v?0:1)-PL.app)*k(.4);
 if(!vis)return;plGira('timo',PL.th);plGira('leva',PL.fi,-.10);plStrum(dt)}
G.ogni.push(dt=>{if(nave.visible)return plStep(dt);if(PL.den!==dentro){PL.den=dentro;G.di('dentro',dentro?1:0)}});
function plStrum(dt){const u=modo==='uscita'?U:null,hull=u?.hull??PG.hull,k=d=>1-Math.exp(-dt*d),vic=dentro||camera.position.distanceTo(boat.position)<13;
 // bussola: la rosa resta a nord con un po' di ritardo e ondeggia
 {const v=wrapA(-(B.hd||0)-PL.ros);PL.rov+=(v*26-PL.rov*3.4)*dt;PL.ros=wrapA(PL.ros+PL.rov*dt)}
 const g=u||started?Math.abs(S.thr):.12;PL.giri+=(clamp(.17+.70*g-.10*Math.min(1,G.ld)*g+.02*Math.sin(time*2.1),0,1)-PL.giri)*k(1.6);PL.tem+=(.46+.12*g+(hull<40?.24:0)-PL.tem)*k(.12);PL.gas=u?clamp(.86-.42*u.t/1200,.08,1):.86;
 const notte=S.tod==='night',oB={day:630,dusk:1155,night:95,sunset:1225}[S.tod];if(PL.tod!==S.tod){PL.tod=S.tod;PL.ora=oB}PL.ora=(PL.ora+dt*.35)%1440;PL.hpa+=(lerp(1021,972,sstep(.08,1,S.storm))-PL.hpa)*k(.10);
 if((PL.dis-=dt)>0&&PL.dis<.2||!vic){}else{PL.dis=mobile||lv>3?.14:.11;const a=plG;a.save();a.scale(PLX,PLX);plRadar(a);plEco(a);plCarta(a);a.restore();plTx.needsUpdate=true;const q=PL.scia[PL.scia.length-1];if(!q||Math.hypot(q[0]-B.p.x,q[1]-B.p.z)>7){PL.scia.push([B.p.x,B.p.z]);if(PL.scia.length>180)PL.scia.shift()}}
 const lu=1.25/pal.exp;plSch.uniforms.lu.value=lu*(notte?.62:1);plSch.uniforms.sw.value=time*2.6%6.28318;uScC.value.set(.35,.75,.70).multiplyScalar(lu*(notte?.62:1)*.30);
 if(!vic)return;plM.makeRotationY(PL.ros);{const t=PZ.dato('rosa');if(t?.p){plQ.copy(B.q).invert();plA.set(0,1,0).applyQuaternion(plQ);plA.x=clamp(plA.x,-.14,.14);plA.z=clamp(plA.z,-.14,.14);plQ.setFromUnitVectors(SU_,plA.normalize());plR.makeRotationFromQuaternion(plQ);plM.premultiply(plR).setPosition(0,0,0);plA.set(...t.p).applyMatrix4(plM);plM.setPosition(t.p[0]-plA.x,t.p[1]-plA.y,t.p[2]-plA.z);PZ.m('rosa',plM)}}
 const tr=.006*Math.sin(time*61)*PL.giri,al=hull<40?1:0,V=[PL.giri+tr,.40+.30*PL.giri-(al?.24:0)+tr*.6,PL.tem,PL.gas+.02*PL.be,.60+.05*PL.giri-(notte?.05:0)];for(let i=0;i<5;i++){PL.ago[i]+=(V[i]-PL.ago[i])*k(i?3:7);plGira('ago'+i,-(-135+270*clamp(PL.ago[i],0,1))/57.29578)}
 if(dentro){plGira('lanM',-(PL.ora%60)/60*6.28318);plGira('lanO',-(PL.ora%720)/720*6.28318);plGira('lanB',-clamp((PL.hpa-1010)*2.5,-125,125)/57.29578);plGira('vent',time*13%6.28318)}
 // spie
 const on=(i,r,g_,b,f)=>plSp.setColorAt(i,plK.setRGB(r,g_,b).multiplyScalar((f?2.6:.05)/pal.exp)),lam=time%.5<.27,rad=msgT>0&&lam,R=u?.onda,onda=R?.on&&!R.hit;on(0,1,.32,.05,rad);on(1,.15,1,.25,1);on(5,1,.32,.05,rad);on(2,1,.05,.03,al&&lam);on(3,1,.05,.03,(al||onda)&&!lam);on(4,1,.55,.06,PL.gas<.2||PL.tem>.74);plSp.instanceColor.needsUpdate=true;
 // vapore e pulviscolo
 plVa.visible=dentro&&lv<6;if(plVa.visible){const c=plVa.material.uniforms;c.c.value.set(pal.fog.r,pal.fog.g,pal.fog.b).multiplyScalar(.55*PL.ik/2.5).addScaledVector(uLaC.value,.10);c.in_.value.set(0,1,0).applyQuaternion(plQ.copy(B.q).invert())}
 plPu.visible=dentro&&lv<5&&cur<.5&&S.tod!=='night';if(plPu.visible){const c=plPu.material.uniforms;c.su.value.copy(sunDir).applyQuaternion(plQ.copy(B.q).invert());c.c.value.set(pal.sun.r,pal.sun.g,pal.sun.b).multiplyScalar(.30*(1-cur*1.6));c.h.value=hdr.height}}
/* le persone arrivano a parte: la barca si vede subito, il timoniere un attimo dopo */
if(nave.visible)setTimeout(()=>loadGente().then(plCrea).then(()=>loadBraccia()).catch(()=>{bracP=null}),cfg.manual?0:900);
G.di('plancia');G.dev={...G.dev,PL,plS,plD,plCrea,plCam,PLT};
