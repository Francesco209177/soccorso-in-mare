/* ───────── L'elicottero «Albatro» (elicottero.json da pipeline/elicottero3d.py): modello, volo, cabina, luci, vento delle pale ─────────
   ELI.p posizione (il punto a terra sotto il rotore), q assetto, v velocita', hd prua, h quota sull'acqua, giri 0..1.
   Comandi in ELI.c: av avanti -1..1, la di lato, gi giro, su salita. ELI.aiuto 1: tiene da solo la posizione e la quota; 0: si vola a mano.
   Il verricello e il soccorritore stanno in verricello.js, che legge ELI.gancio(o) (la guida del cavo nel mondo) ───────── */
const ELI=(()=>{
const s={g:new T.Group(),pronta:0,vort:0,te:-99,acq:0,hm:0,p:V3(),q:new T.Quaternion(),v:V3(),hd:0,pi:0,ro:0,yr:0,wp:0,wr:0,h:0,hT:0,hS:0,giri:0,ac:0,terra:1,c:{av:0,la:0,gi:0,su:0},m:{av:0,la:0,gi:0,su:0},aiuto:1,col:.5,carb:1,car:1,por:0,porT:0,tn:null,yT:null,gir:0,gc:0,lift:1,vib:0,urto:0,carico:0,verr:0,giu:0,fin:0,eq:[],ruo:1,raf:V3(),rT:V3(),rt:0,ix:0,iz:0};
s.g.visible=false;scene.add(s.g);
const g0=9.81,a1=V3(),a2=V3(),a3=V3(),a4=V3(),a5=V3(),q1=new T.Quaternion(),q2=new T.Quaternion(),e1=new T.Euler(0,0,0,'YXZ'),cabL=new T.Color(),PS=[44,45,46,47,48];   // sonde: centro, prua, coda, sinistra, destra
let D=null,J=null,prP=null;
/* fari: 0 cercatore sotto il muso, 1 luce di atterraggio, 2 luce del portellone che illumina cavo e acqua sotto */
const LUCI=[{p:[-.62,.50,3.22],t:[0,-8,30],i:30000,a:.16,d:700,lk:[.9700,.9945],c:0xeef4ff},{p:[0,.60,3.8],t:[0,-14,22],i:2600,a:.42,d:180,lk:[.86,.985],c:0xfff2dc},{p:[-1.70,.52,1.45],t:[-1.75,-10,.2],i:900,a:.62,d:70,lk:[.70,.97],c:0xfff0d6}];
const carica=()=>prP??=(async()=>{const[d]=await Promise.all([MEZ.carica('elicottero'),MEZ.attrezzi(),loadGente()]);D=d;J=d.J;s.J=J;s.D=D;costruisci();s.pronta=1})().catch(e=>{prP=null;throw e});
/* pale in moto: ogni pala diventa una velatura larga quanto l'arco che percorre in un fotogramma, piu' densa vicino al mozzo */
function disco(R0,R1,n,asse){const G_=new T.BufferGeometry(),P=[],I=[],A=72;for(let i=0;i<=A;i++)for(const r of[R0,lerp(R0,R1,.35),lerp(R0,R1,.7),R1]){const a=i/A*Math.PI*2;asse?P.push(0,Math.cos(a)*r,Math.sin(a)*r):P.push(Math.cos(a)*r,(r-R0)*.055,-Math.sin(a)*r)}for(let i=0;i<A;i++)for(let j=0;j<3;j++){const a=i*4+j;I.push(a,a+4,a+1,a+1,a+4,a+5)}G_.setAttribute('position',new T.Float32BufferAttribute(P,3));G_.setIndex(I);
 const m=new T.ShaderMaterial({glslVersion:T.GLSL3,transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,uniforms:{...SKU,...LGT,cam:uCam,fogK:uFog,fi:{value:0},la:{value:.5},k:{value:0},R:{value:new T.Vector2(R0,R1)},np:{value:n},con:{value:0}},vertexShader:`uniform float con;uniform vec2 R;out vec3 L,W;void main(){vec3 p=position;L=p;${asse?'':'float r=length(p.xz);p.y+=con*(r-R.x);'}W=(modelMatrix*vec4(p,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(W,1.);}`,
  fragmentShader:SKY+LIGHTS+`in vec3 L,W;uniform vec3 cam;uniform vec2 R;uniform float fi,la,k,np,fogK;out vec4 o;void main(){float r=${asse?'length(L.yz)':'length(L.xz)'},a=${asse?'atan(L.z,L.y)':'atan(-L.z,L.x)'}-fi,u=(r-R.x)/(R.y-R.x),pa=6.2831853/np,d=mod(a,pa)/pa;float co=${asse?'.20':'.40'},st=la/pa,c=co/(r*pa);
   float w=st+c,x=smoothstep(0.,min(c,w*.5)+.004,d)*smoothstep(w,max(w-c,w*.5)-.004,d),al=clamp(c/max(w,.001),0.,1.)*x;al=mix(al,c,smoothstep(.55,1.,st))*k;al=1.-pow(1.-al,1.9);al*=smoothstep(0.,.03,u)*smoothstep(1.,.985,u);
   vec3 V=cam-W;float D=length(V);V/=D;vec3 q;vec3 lu=vec3(0);for(int i=0;i<3;i++)lu+=lampAt(i,W,q);vec3 col=mix(vec3(.030,.034,.038),vec3(.62,.44,.02),smoothstep(${asse?'.80,.81':'.785,.79'},u)*smoothstep(${asse?'.97,.96':'.87,.865'},u))*(sky(vec3(0,1,0),7.)*.9+fogC(-V)*.4+cSun*.10+cFl*flash.w*.3+lu*.1);
   float fa=1.-exp(-pow(D*fogK,1.15));col=mix(col,fogC(-V),fa);o=vec4(col*al,al);}`});const q=new T.Mesh(G_,m);q.frustumCulled=false;q.renderOrder=3;return q}
function costruisci(){const g=s.g,M=MEZ;s.mat=M.mat(D,{},.10);s.mi=M.mat(D,{},.08,{cab:cabL});s.vet=M.vetro({den:.36});const dm=M.decM(M.foglio());
 const P=s.P={};s.pz=[];const pz=(n,p,m=s.mat,o)=>{const q=M.pz(D,n,m,p,o);s.pz.push(q);return P[n]=q},gr=p=>M.gr(p,g);pz('fus',g);pz('int',g,s.mi).castShadow=false;s.porG=gr();pz('por',s.porG);for(const[n,p]of[['vtr',g],['vtp',s.porG]]){const q=pz(n,p,s.vet,{ombra:0});q.renderOrder=2;q.layers.disable(1)}pz('dec',g,dm,{ombra:0}).layers.disable(1);
 s.rot=gr(J.moz);pz('moz',s.rot);s.pale=[];const ge=[0,1].map(k=>SBQ.geoI(D.p,['pal'],k));for(let i=0;i<5;i++){const b=new T.Group(),c=new T.Group(),a=i*2*Math.PI/5;b.rotation.y=a;c.position.x=J.rp;b.add(c);s.rot.add(b);const q=new T.Mesh(ge[0],s.mat);q.userData.l=ge;q.castShadow=true;q.layers.enable(1);q.frustumCulled=false;c.add(q);s.pz.push(q);s.pale.push({c,q})}
 s.dis=disco(J.rp+.1,J.rr,5);s.dis.position.set(...J.moz);g.add(s.dis);s.cod=gr(J.cod);pz('cod',s.cod);s.disC=disco(.15,1.31,4,1);s.disC.position.set(...J.cod);g.add(s.disC);
 for(const n of['caS','caD','caN']){const q=gr();s[n]=q;pz(n,q)}s.farG=gr(J.far);pz('far',s.farG);s.fliG=gr(J.fli);pz('fli',s.fliG);s.tg=J.tg.map((p,i)=>{const q=gr(p);pz('tg'+(i+1),q);return q});s.cic=J.cic.map((p,i)=>{const q=gr(p);const m=M.pz(D,'cic',s.mi,q);s.pz.push(m);return q});s.cll=J.col.map(p=>{const q=gr(p);s.pz.push(M.pz(D,'col',s.mi,q));return q});
 s.sch=M.schermi(J.cru,schermo,.117,.092,g);
 // luci: via, coda, anticollisione, stroboscopio, alone del faro
 const b=(c,r,p)=>M.bagliore(c,r,g,p);s.via_=[b(0xff2412,.8,[J.gondola[0]+.03,J.gondola[1]+.02,J.gondola[2]+.03]),b(0x16ff5a,.8,[-J.gondola[0]-.03,J.gondola[1]+.02,J.gondola[2]+.03]),b(0xfff4e0,.7,[0,2.32,-8.02])];s.anti=[b(0xff2008,3,[0,4.0,-8.12]),b(0xff2008,3,[0,.55,-.25])];s.occ=b(0xeef4ff,1,[...J.far]);s.att=[.34,-.34].map(x=>b(0xfff2dc,1,[x,.60,3.80]));
 // fascio del faro: si vede perche' illumina pioggia e foschia
 {const G_=new T.CylinderGeometry(.10,1,1,28,1,true);G_.translate(0,-.5,0);G_.rotateX(-Math.PI/2);s.fas=new T.Mesh(G_,new T.ShaderMaterial({glslVersion:T.GLSL3,transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{k:{value:0},time:uT,foamT:{value:foamT.texture},cam:uCam},vertexShader:'uniform vec3 cam;out float u,f;out vec3 W;void main(){u=position.z;vec4 w=modelMatrix*vec4(position,1.);W=w.xyz;vec3 n=normalize(mat3(modelMatrix)*normal),v=normalize(cam-W);f=abs(dot(n,v));gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:'in float u,f;in vec3 W;uniform float k,time;uniform sampler2D foamT;out vec4 o;void main(){float n=texture(foamT,W.xz*.03+vec2(W.y*.05-time*.4,time*.3)).g*.7+texture(foamT,W.zy*.09-time*.6).r*.5;float a=k*pow(f,3.)*pow(1.-u,1.8)*smoothstep(0.,.03,u)*(.35+1.1*n);o=vec4(vec3(.86,.93,1.)*a,1.);}'}));s.fas.frustumCulled=false;s.fas.renderOrder=4;scene.add(s.fas);s.fas.visible=false}
 // equipaggio: due piloti, l'operatore al verricello
 const TU={maglia:'#1d3a40',calzoni:'#1d3a40',pelle:'#b98767',stivali:'#15181a',giubbotto:'#d9480f',strisce:'#dfe5e2',cinghie:'#1a1d20'};
 s.pil=[1,-1].map((k,i)=>{const P=new Persona({col:{...TU,barba:i?'#5a4634':'#2a2019',pelle:i?'#b98767':'#a9775a'},gu:1,guC:'#20262a',cerata:0,via:i?['berretto','capelli','barba']:['berretto','capelli']});MEZ.indossa(P,'testa','cascop');P.g.position.set(k*.52,J.pav,2.13);g.add(P.g);P.k=k;return P});
 {const P=new Persona({d:1,col:{...TU,maglia:'#d9480f',calzoni:'#1d3a40',capelli:'#3a2618'},gu:1,guC:'#20262a',via:['berretto','capelli']});MEZ.indossa(P,'testa','cascop');g.add(P.g);s.ope=P;s.op={x:-.42,z:1.05,a:0}}
 s.g.traverse(o=>{if(o.isLight)o.layers.enable(1)})}
/* ── schermi: orizzonte, carta, motori, stazionario visto dall'alto ── */
const F=(...a)=>VED.F(...a);
function schermo(g,i,w,h){g.fillStyle='#04121a';g.fillRect(0,0,w,h);const kn=Math.hypot(s.v.x,s.v.z)*1.944;
 if(i===3||i===0){g.save();g.beginPath();g.rect(38,8,180,196);g.clip();g.translate(128,106);g.rotate(-s.ro);const y=s.pi*57.3*4.2;g.fillStyle='#1f6fae';g.fillRect(-220,-320-y,440,320);g.fillStyle='#6a4a24';g.fillRect(-220,-y,440,320);g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.moveTo(-220,-y);g.lineTo(220,-y);g.stroke();g.lineWidth=2;for(const d of[-20,-10,10,20]){const Y=-y-d*4.2;g.beginPath();g.moveTo(-26,Y);g.lineTo(26,Y);g.stroke()}g.restore();g.strokeStyle='#ffd23c';g.lineWidth=6;g.beginPath();g.moveTo(74,106);g.lineTo(108,106);g.moveTo(148,106);g.lineTo(182,106);g.stroke();
  g.fillStyle='#000';g.fillRect(0,86,58,40);g.fillRect(194,86,62,40);F(g,34,String(Math.round(kn)),52,118,'#fff','right');F(g,34,String(Math.round(s.h)),250,118,s.h<12?'#ff6a4a':'#8fe0a8','right');F(g,17,'nodi',6,80,'#6d9ab4');F(g,17,'quota m',250,80,'#6d9ab4','right');F(g,36,String(Math.round((360-s.hd*57.2958)%360)).padStart(3,'0')+'°',128,244,'#eaf6ff','center')}
 else if(i===1){const ri=(x,n,v,c)=>{g.fillStyle='#12303e';g.fillRect(x,40,30,160);g.fillStyle=c;g.fillRect(x,200-160*clamp(v,0,1),30,160*clamp(v,0,1));F(g,18,n,x+15,226,'#6d9ab4','center')};ri(22,'GIRI',s.giri,'#8fe0a8');ri(74,'COPPIA',s.car*.62,s.car>1.35?'#ff6a4a':'#8fe0a8');ri(126,'TURB',s.giri*.86+.06*s.car,'#8fe0a8');ri(178,'CARB',s.carb,s.carb<.2?'#ff6a4a':'#ffd76a');F(g,22,'MOTORI',10,26,'#8fe0a8')}
 else{const c=128;g.save();g.translate(c,c);g.strokeStyle='rgba(120,200,220,.4)';g.lineWidth=2;for(const r of[38,76,114]){g.beginPath();g.arc(0,0,r,0,7);g.stroke()}for(const p of MZ.segni?.(114)||[]){g.fillStyle=p[2];g.beginPath();g.arc(p[0],p[1],p[3]||6,0,7);g.fill()}const co=Math.cos(s.hd),si=Math.sin(s.hd),vf=s.v.x*si+s.v.z*co,vl=s.v.x*co-s.v.z*si;g.strokeStyle='#ffd23c';g.lineWidth=5;g.beginPath();g.moveTo(0,0);g.lineTo(-vl*14,-vf*14);g.stroke();g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.moveTo(0,-14);g.lineTo(0,14);g.moveTo(-14,0);g.lineTo(14,0);g.stroke();g.restore();F(g,20,MZ.scala+' m',10,24,'#8fd0e0')}}
/* ── volo ─────────
   Il rotore spinge lungo il proprio asse: per andare avanti ci si inclina. Il vento porta via, le raffiche scuotono, vicino all'acqua il cuscino d'aria sostiene,
   scendendo in fretta da fermi si cade nel proprio vento. Con l'aiuto acceso il pilota automatico frena, tiene il punto e la quota, ma con forza limitata ── */
const quota=(o,k)=>waterAt(PS[k]);
const terreno=(x,z)=>{const[X,Z]=toH(x,z);if(PIAZ.pronta&&PIAZ.sopra(x,z))return PIAZ.y;if(!land.visible)return-99;return Z<coastZ(X)?1.2:-99};
/* sul paese e sulla collina si sta alti: quota minima di sicurezza in quel punto */
function ostacoli(x,z){if(!land.visible)return 0;const[X,Z]=toH(x,z),d=Z-coastZ(X);let h=0;if(d<14)h=clamp(20+(14-d)*.95,0,130);for(const[a,b,r]of ISOLE)h=Math.max(h,46*sstep(r+16,r+3,Math.hypot(X-a,Z-b)));for(const c of SEGS){for(const e of[0,2]){if(Math.hypot(c[e]-26*Math.sign(c[e]),c[e+1]-57)<4)h=Math.max(h,21*sstep(14,5,Math.hypot(X-c[e],Z-c[e+1])))}}return h}
/* mano ferma: vicino a chi e' in acqua i colpetti di tasto spostano di poco; tenendo premuto piu' di un secondo si va via come sempre */
function mano(dt,vm){const t=Math.max(Math.abs(s.c.av),Math.abs(s.c.la),Math.abs(s.c.su))>.9;s.tTe=t?(s.tTe||0)+dt:0;if(!s.aiuto||MZ.t!=='eli'||s.hm>34||vm>8||s.tTe>1.1)return 0;const n=DIS.vicino(s.p.x,s.p.z,18);return n&&n.visto?1:0}
function vola(dt){const n=Math.max(1,Math.ceil(dt/.012)),h=dt/n,c=s.c,m=s.m,k=q=>1-Math.exp(-dt*q),w=uWind.value;
 for(const e in m)m[e]+=(c[e]-m[e])*k(e==='gi'?5:e==='su'?6:4.5);
 // raffiche: tre rumori lenti, piu' forti con la tempesta, piu' deboli al riparo del porto
 if((s.rt-=dt)<0){s.rt=rnd(1.6,.35);const f=cur*cur*(s.rip??1);s.rT.set(rnd(1,-1)*8.5*f,rnd(1,-1)*3.4*f,rnd(1,-1)*8.5*f).addScaledVector(a1.set(windD.x,0,windD.y),Math.max(0,rnd(1,-.6))*10*f)}s.raf.lerp(s.rT,k(1.5));
 const gir=s.giri,acq=waterAt(PS[0]),te=terreno(s.p.x,s.p.z),sotto=Math.max(acq,te);s.acq=acq;s.te=te;s.h=s.p.y-sotto;s.hS+=(s.h-s.hS)*k(1.3);const md=te>-50?te:s.med=(s.med??acq)+(acq-(s.med??acq))*k(.35);s.hm=s.p.y-md;
 const co=Math.cos(s.hd),si=Math.sin(s.hd),vm=Math.hypot(s.v.x,s.v.z),fine=s.verr||mano(dt,vm)?1:0,lento=1-sstep(9,20,vm);
 for(let i=0;i<n;i++){const vx=s.v.x-w.x*(s.rip??1)-s.raf.x,vz=s.v.z-w.z*(s.rip??1)-s.raf.z,vr=Math.hypot(vx,vz),dr=.0115+.00052*vr,ax=-dr*vx,az=-dr*vz;   // resistenza nell'aria che si muove
  const vf=s.v.x*si+s.v.z*co,vl=s.v.x*co-s.v.z*si,wf=ax*si+az*co,wl=ax*co-az*si;let pf,pl;const T_=fine?.115:.235;
  // inclinazioni volute: avanti (pf>0 accelera in avanti) e di lato (pl>0 verso sinistra)
  if(s.aiuto){// velocita' voluta: tenendo il tasto si va, lasciandolo ci si ferma e si tiene il punto
   const fermo=Math.abs(c.av)<.05&&Math.abs(c.la)<.05,mx=fine?3.4:s.hm<16?22:66;let tf=m.av*(m.av<0?(fine?3:12):mx),tl=m.la*(fine?3:12);
   if(fermo&&vm<2.2&&!s.tn)s.tn=V3(s.p.x+s.v.x*.6,0,s.p.z+s.v.z*.6);else if(!fermo||vm>5)s.tn=null;if(s.tn){const dx=s.tn.x-s.p.x,dz=s.tn.z-s.p.z;if(Math.hypot(dx,dz)>14)s.tn=null;tf=clamp((dx*si+dz*co)*.38,-1.6,1.6);tl=clamp((dx*co-dz*si)*.38,-1.6,1.6)}
   const ef=tf-vf,el=tl-vl;if(lento>.5){s.ix=clamp(s.ix+ef*h*.045,-.16,.16);s.iz=clamp(s.iz+el*h*.045,-.16,.16)}else{s.ix*=1-h*.4;s.iz*=1-h*.4}
   pf=clamp(ef*(fine?.075:.058)-wf/g0*.55+s.ix,-.30,T_+(fine?.10:.02));pl=clamp(el*.070-wl/g0*.55+s.iz,-.26,.26)}
  else{pf=m.av*T_*1.05;pl=m.la*(fine?.12:.20);s.tn=null;s.ix=s.iz=0}
  // in velocita' si vira inclinandosi
  const yv=(m.gi*lerp(.62,.30,sstep(8,40,vm)));pl+=clamp(yv*Math.max(0,vf)/g0,-.55,.55)*sstep(6,18,vm);
  s.wp+=((-0+pf-s.pi)*13.5-s.wp*6.0)*h;s.wr+=((pl-s.ro)*13.5-s.wr*6.0)*h;s.wp+=s.raf.z*.010*h*lento;s.wr+=s.raf.x*.012*h*lento;s.pi+=s.wp*h;s.ro+=s.wr*h;
  // giro: la banderuola del vento tira la prua, l'aiuto la tiene
  const ban=clamp((vx*co-vz*si)*.012,-.25,.25)*(s.aiuto?.10:1);s.yr+=((yv+ban*sstep(4,14,vr))-s.yr)*(1-Math.exp(-h*3.2));s.hd+=s.yr*h;
  // salita
  const su=m.su,vyV=su>0?su*(fine?3.2:8.5):su*(fine?2.6:7);let ay;if(s.aiuto){if(Math.abs(c.su)<.05){s.yT??=s.hm+s.v.y*.7;const e=s.yT-s.hm;ay=clamp((clamp(e*.55,-2.5,2.5)-s.v.y)*1.9,-4,4)}else{s.yT=null;ay=clamp((vyV-s.v.y)*1.9,-5.5,5)}}else{s.yT=null;s.col+=(su*.55-(s.col-.0)*(Math.abs(su)>.05?0:.25))*h;s.col=clamp(s.col,-1,1);ay=clamp((s.col*8.5-s.v.y)*1.1,-5.5,4.6)-(1-Math.cos(s.pi)*Math.cos(s.ro))*g0*.8}
  // cuscino d'aria: sotto dieci metri il rotore rende di piu'; portanza di traslazione
  const cu=s.h<11?(.10*(1-s.h/11)**2)*g0*(s.aiuto?.35:1):0;let tr=(s.aiuto?0:.35*sstep(4,14,vr));
  // anello di vortici: si scende dentro il proprio vento
  const vo=s.terra?0:sstep(4.6,7,-s.v.y)*(1-sstep(7,13,vr));s.vort=vo;ay-=vo*5.5;s.vib=vo;
  const forza=clamp(1+ay/g0,0,lerp(1.42,1.24,s.carico))*sstep(.55,.97,gir);s.lift=forza+(1-Math.cos(s.pi)*Math.cos(s.ro));
  s.v.x+=(ax+(Math.sin(s.pi)*si+Math.sin(s.ro)*co)*g0*forza)*h;s.v.z+=(az+(Math.sin(s.pi)*co-Math.sin(s.ro)*si)*g0*forza)*h;s.v.y+=(forza*g0-g0+cu+tr+s.raf.y*.16*(s.aiuto?.6:1))*h-s.v.y*.02*h;
  // carico appeso al verricello
  if(s.tiro){s.v.x+=s.tiro.x*h;s.v.z+=s.tiro.z*h}
  s.p.addScaledVector(s.v,h);
  // a terra: ruote sulla piazzola
  const pav=te>-50&&s.p.y<te+.02&&!(s.v.y>0&&s.p.y>=te);if(pav){const vy=s.v.y;if(!s.terra){const du=-vy>3.2||vm>4.5||Math.abs(s.pi)+Math.abs(s.ro)>.42;s.terra=1;if(du)botta(clamp((-vy-2)*.25+vm*.08,.2,1.4),PIAZ.sopra(s.p.x,s.p.z)?'Atterraggio duro':'Hai toccato terra');else if(-vy>.4)SU.tonfo?.(s.p,.3)}s.p.y=te;s.v.y=Math.max(0,vy);const at=Math.exp(-h*(gir<.9?6:3));s.v.x*=at;s.v.z*=at;s.wp+=(-s.pi*30-s.wp*8)*h;s.wr+=(-s.ro*30-s.wr*8)*h;s.yr*=Math.exp(-h*6);s.tn=null}else if(s.p.y>te+.12)s.terra=0}
 // collina, case e fari: l'aiuto tira su da solo, a mano si rischia
 {const os=ostacoli(s.p.x+s.v.x*1.4,s.p.z+s.v.z*1.4),vi=PIAZ.pronta&&PIAZ.dist(s.p.x,s.p.z)<34;if(os>2&&!vi&&s.p.y<os+8){const e=os+8-s.p.y;s.v.y+=clamp(e*.6,0,9)*dt*(s.aiuto?1.6:1);if(s.yT!==null&&s.yT<e+s.hm)s.yT=e+s.hm;if((s.avT=(s.avT||0)-dt)<0){s.avT=4;say('Terra sotto: sali','male',2.5)}if(s.p.y<os*.45){s.p.y=os*.45;s.v.multiplyScalar(.5);s.v.y=2;botta(.8,'Hai sfiorato un ostacolo')}}}
 // acqua: le ruote toccano, poi la pancia
 const pan=s.p.y+.35-Math.max(acq,quota(0,1)-.8,quota(0,2)-1.5);if(te<-50&&pan<0&&!s.giu){const f=clamp(-pan*.55+Math.max(0,-s.v.y)*.10+vm*.012,0,2);s.v.y+=(-pan*9-s.v.y*1.5)*dt;s.v.x*=1-dt*1.6;s.v.z*=1-dt*1.6;if((s.baT=(s.baT||0)-dt)<0){s.baT=1.1;for(let i=0;i<60;i++)emit(s.p.x+rnd(2,-2),acq+.2,s.p.z+rnd(3,-3),rnd(6,-6),rnd(8,2),rnd(6,-6),rnd(1.5,.6),Math.random()<.7);botta(.25+f*.6,'L\'onda ha preso la pancia: sali')}}
 s.hd=wrapA(s.hd);e1.set(s.pi,s.hd,-s.ro,'YXZ');s.q.setFromEuler(e1);
 // consumo e fatica
 if(gir>.5)s.carb=Math.max(0,s.carb-dt/(60*(s.auton||16))*(.75+.35*s.lift));s.car+=(clamp(s.lift*(1.05-.25*sstep(6,24,Math.hypot(s.v.x-w.x,s.v.z-w.z)))+.004*vm,0,1.6)*gir-s.car)*k(4)}
function botta(f,t){s.urto=Math.max(s.urto,f);G.shake=Math.max(G.shake||0,.5*f+.2);vib([120,40,90]);SU.urto(f*1.2);if(typeof danno==='function'&&U)danno(f*26);if(t)say(t,'male',2.6)}
/* ── a ogni fotogramma: comandi, volo, parti che si muovono ── */
function passo(dt){if(!s.pronta||!s.g.visible)return;const k=q=>1-Math.exp(-dt*q),mio=MZ.t==='eli',g=s.g;
 s.giri+=((s.ac?1:0)-s.giri)*(1-Math.exp(-dt*(s.ac?(s.giri<.3?.35:.75):.28)));if(s.ac&&s.giri>.985)s.giri=1;if(!s.ac&&s.giri<.004)s.giri=0;
 if(mio&&!s.giu&&dt>0)vola(dt);g.position.copy(s.p);g.quaternion.copy(s.q);const vb=(s.giri*.0025+s.vort*.05+.004*Math.max(0,s.car-1))*(calm?0:1);g.position.y+=vb*Math.sin(time*63);g.position.x+=vb*.7*Math.sin(time*51);g.updateMatrixWorld(true);
 // sonde sotto l'elicottero
 for(let i=0;i<5;i++){a1.set([0,0,0,1.5,-1.5][i],0,[0,3.4,-7.2,0,0][i]).applyQuaternion(s.q).add(s.p);probeD[PS[i]*4]=a1.x+s.v.x*.016;probeD[PS[i]*4+1]=a1.z+s.v.z*.016}
 const d=camera.position.distanceTo(s.p),l=d>42?1:0;if(l!==s.lod){s.lod=l;MEZ.lod(s.pz,l)}const vic=d<46;s.P.int.visible=d<90;
 // rotori: da fermi si vedono le pale, in moto la velatura
 s.gir+=s.giri*dt*31;s.gc+=s.giri*dt*128;const ve=sstep(.22,.62,s.giri);s.rot.rotation.y=s.gir;const abb=lerp(-.075,.030+.055*(s.lift-.6),sstep(.2,.9,s.giri))*1;for(let i=0;i<5;i++){const b=s.pale[i],a=s.gir+i*1.2566;b.c.rotation.z=abb+s.m.av*.03*Math.sin(a)+.012*Math.sin(time*1.3+i)*(1-s.giri);b.q.visible=ve<.98}s.dis.visible=ve>.02;{const u=s.dis.material.uniforms;u.fi.value=s.gir-s.hd*0;u.la.value=clamp(s.giri*31*.0145,.01,1.2);u.k.value=ve;u.con.value=abb-.055}
 s.cod.rotation.x=s.gc;s.P.cod.visible=ve<.9;s.disC.visible=ve>.02;{const u=s.disC.material.uniforms;u.fi.value=s.gc;u.la.value=clamp(s.giri*1.4,.01,1.5);u.k.value=ve}
 // carrello: su in volo, giu' vicino a terra
 const giu=s.terra||s.h<26&&(PIAZ.pronta&&PIAZ.dist(s.p.x,s.p.z)<260)||!mio?1:0;s.ruo+=clamp(giu-s.ruo,-dt*.45,dt*.45);const ru=1-sstep(0,1,s.ruo);for(const[n,e]of[['caS',1],['caD',-1]]){s[n].position.set(-e*ru*.10,ru*.62,0);s[n].rotation.z=e*ru*.25;s[n].visible=ru<.97}s.caN.position.set(0,ru*.60,0);s.caN.visible=ru<.97;
 // portellone
 s.por+=clamp(s.porT-s.por,-dt*.75,dt*.75);{const e=sstep(0,1,s.por);s.porG.position.set(-.10*sstep(0,.18,e),0,-1.76*sstep(.10,1,e))}
 // comandi in cabina
 for(const q of s.cic)q.rotation.set(s.m.av*.20+s.wp*.05,0,-s.m.la*.20);for(const q of s.cll)q.rotation.x=-.12-.22*clamp(s.lift-.7,0,.8);
 const pi=SKU.rain.value,aria=sstep(4,38,Math.hypot(s.v.x-uWind.value.x,s.v.z-uWind.value.z));s.tf=(s.tf||0)+(pi>.05&&s.ac||Math.cos((s.tf||0))<.995?dt*(5+3*pi):0);const sw=1-Math.cos(s.tf);s.tg.forEach((t,i)=>{const e=i?-1:1;t.rotation.set(0,0,0);t.rotateOnAxis(a1.set(0,.86,.50),e*(.30-.60*sw*1.05)+(i?0:0));t.rotateX(.52)});{const u=s.vet.userData.u;u.aria.value+=(aria-u.aria.value)*k(2);u.ter.value.set(s.tf,pi>.05?1:0,5+3*pi,0);u.tpp.value[0].set(...J.tg[0]);u.tpp.value[1].set(...J.tg[1])}
 // luci
 const led=MEZ.led();s.mat.userData.u.led.value=s.mi.userData.u.led.value=led;const den=mio&&S.cam===1&&ELI.dentro(),nt=Math.pow(clamp(1.4/pal.exp,.05,1),.9);if(den)cabL.setRGB(.30,.85,.75).multiplyScalar(.07*nt);else cabL.setRGB(.70,.85,1).multiplyScalar((s.por>.2?.55:S.cam===3&&mio?.44:.26)*nt*(s.ac?1:.3));s.vet.userData.u.cab.value.copy(cabL);
 const o=Math.min(1,.10+nkS*2.2),lu=s.ac||s.giri>.05?1:0;s.via_.forEach((x,i)=>{x.material.opacity=lu*(S.tod==='day'?.35:1)*.85;x.scale.setScalar(.6+d*.016)});const fl=(time*.95)%1,f2=(time*.95+.5)%1;s.anti.forEach((x,i)=>{const p=i?f2:fl,v=p<.055?1:p<.13?.35:0;x.material.opacity=lu*v*(S.tod==='day'?.5:1);x.scale.setScalar(2.2+d*.05)});
 s.att.forEach(x=>{const u=x.position;a4.copy(camera.position);g.worldToLocal(a4).sub(u).normalize();const c=Math.max(0,a4.z*.86-a4.y*.5);x.material.opacity=lightK*lu*Math.min(1,nkS*6)*(.15+c*c*.8);x.scale.setScalar(.6+3.4*c*c*c)});
 s.sch.passo(dt,den||d<16);gente(dt,vic,den);
 if(mio)MEZ.cabina(g,[0,1.76,1.05],[1.12,.92,3.05]);vento(dt,d)}
G.ogni.push(passo);
/* ── vento delle pale: sull'acqua, nella pioggia, negli spruzzi ── */
function vento(dt,d){const R_=6.7,q=(s.h-3)/R_,f=s.giri*sstep(5.2,1.2,q)*(s.terra?0:1)*clamp(s.lift,.5,1.3);const te=s.te>-50;ROT.eli.value.set(s.p.x,s.p.y+3.8,s.p.z,s.giri*(MZ.t==='eli'?1:.6));const u=ROT.rot.value;
 // il vento della tempesta sposta il cerchio sottovento
 const w=uWind.value,sp=clamp((s.h+3)/24,0,1.4);u.set(s.p.x+(w.x-s.v.x)*sp*.34,s.p.z+(w.z-s.v.z)*sp*.34,R_*(1.0+.05*Math.max(0,s.h)),te?0:f);s.vac=u.w;
 if(te&&s.giri>.4&&s.h<14&&Math.random()<dt*22&&S.rain>.05){const a=rnd(6.28);emit(s.p.x+Math.cos(a)*rnd(7,3),s.te+.1,s.p.z+Math.sin(a)*rnd(7,3),Math.cos(a)*rnd(12,6),rnd(1.2,.2),Math.sin(a)*rnd(12,6),rnd(.7,.3),Math.random()<.5)}
 if(u.w<.03||d>420)return;const n=Math.min(150,dt*(lv>4?380:900)*u.w*u.w*(d>150?.3:1));for(let i=Math.floor(n+Math.random());i>0;i--){const a=rnd(6.2832),r=u.z*(.62+.62*Math.sqrt(Math.random())),cx=Math.cos(a),cz=Math.sin(a),x=u.x+cx*r,z=u.y+cz*r,ta=rnd(5,1),ra=rnd(15,6)*u.w,y=lerp(s.acq,waterAt(PS[1+(Math.random()*4|0)]),.35);emit(x,y+.15,z,cx*ra-cz*ta+w.x*.2,rnd(4.8,.7)*u.w,cz*ra+cx*ta+w.z*.2,rnd(1.5,.5),Math.random()<.42?0:.12+Math.random()*.3>.3?0:1)}
 // nebbia d'acqua che sale lungo il bordo e ricade
 if(lv<6)for(let i=Math.floor(dt*42*u.w*u.w+Math.random());i>0;i--){const a=rnd(6.2832),r=u.z*rnd(1.5,1);emit(u.x+Math.cos(a)*r,s.acq+.6,u.y+Math.sin(a)*r,Math.cos(a)*rnd(7,3),rnd(3.4,1.2),Math.sin(a)*rnd(7,3),rnd(2.3,1.2),.05)}
 if(OV.on&&Math.random()<dt*14){const a=rnd(6.28);OV.colpo(u.x+Math.cos(a)*u.z*.9,u.y+Math.sin(a)*u.z*.9,rnd(1.6,.7),.30*u.w)}
 if(MZ.t==='eli'&&s.h<16&&!ELI.dentro())wet=Math.min(.9,wet+dt*.5*u.w*sstep(26,12,d))}
/* ── gente a bordo ── */
const pA=V3(),pB=V3(),pX=V3();
function gente(dt,vic,den){for(const P of[...s.pil,s.ope])P.g.visible=vic;if(!vic)return;const t=time;
 s.pil.forEach((P,i)=>{const io=i===1&&den&&S.cam===1;P.b[P.i('testa')].scale.setScalar(io?.001:1);MEZ.seduto(P,{s:.36,z:.02,pz:.98,py:.16,lar:.10,rol:s.ro*.35,bec:0,sch:-.16});const gu=Math.sin(t*.31+i*2)*.5+(i?0:.35*Math.sin(t*.83));P.e('collo',.02,gu*.5-s.m.gi*.2,s.ro*.3).e('testa',.10+(s.h<40?.14:0),gu*.6-s.m.gi*.3,s.ro*.3);P.fk(3,5);
  // destra sul ciclico, sinistra sul collettivo (il secondo pilota tiene le mani sulle ginocchia)
  const bx=P.g.position,c=s.cic[i],l=s.cll[i];c.updateMatrix();pA.set(0,.585,-.055).applyMatrix4(c.matrix).sub(bx);pX.set(0,1,-.12).applyQuaternion(c.quaternion);const M=P.rolla('ci','D',pA,pX,.020,pB.set(-.8,-.8,-.4),dt);P.palmo(a5,'D',pA,M.f,M.k,.020);P.mano('D',a5,M.f,M.k,pB);P.stringi('D',pA,pX,.020,1,1);
  if(i){l.updateMatrix();pA.set(0,.21,.45).applyMatrix4(l.matrix).sub(bx);pX.set(0,.37,.93).applyQuaternion(l.quaternion);const N_=P.rolla('co','S',pA,pX,.021,pB.set(.8,-.7,-.5),dt);P.palmo(a5,'S',pA,N_.f,N_.k,.021);P.mano('S',a5,N_.f,N_.k,pB);P.stringi('S',pA,pX,.021,1,1)}else{pA.set(.17,.66,.46);P.mano('S',pA,pB.set(-.1,-.5,1),a4.set(-1,0,0),a5.set(.8,-.4,-.5));P.dita('S',.35,.4,.3)}
  P.fine()});
 // operatore: seduto in fondo, oppure in ginocchio sul bordo a guidare il cavo con la mano
 const P=s.ope,on=s.por>.5?1:0,o=s.op;{const h=Math.min(dt,.05);o.v=(o.v||0)+(((on?1:0)-o.a)*10-(o.v||0)*6.3)*h;o.a=clamp(o.a+o.v*h,0,1)}const e=o.a;if(o.k!==(e<.5)){if(o.k!==undefined)P.sfuma(.8);o.k=e<.5}P.g.position.set(lerp(.22,-.50,e),J.pav,lerp(-1.36,1.12,e));P.g.quaternion.setFromAxisAngle(SU_,lerp(0,-Math.PI/2,e));P.g.visible=!(MZ.t==='eli'&&S.cam===2&&e>.3&&G.cam===cam);if(!P.g.visible)return;
 if(e<.5)MEZ.seduto(P,{s:.36,z:.02,pz:.46,py:.09,lar:.13,rol:s.ro*.4});else{P.zero();P.rad.set(0,.52,.0);const g_=.30+.12*Math.sin(t*.7);P.e('bacino',.28,0,0).e('vita',.18+g_*.3,0,0).e('torace',.20+g_*.3,0,0).e('collo',.10,0,0).e('testa',.30,.1*Math.sin(t*.9),0);P.fk(0,5);P.fk(5);P.piede('S',pA.set(.16,.09,.34),pB.set(.2,1,.6),.1);P.piede('D',pA.set(-.15,.12,-.34),pB.set(-.1,-.2,1),0,1.0)}
 if(e>.5){// sinistra al montante, destra sul cavo (o sul bordo della porta)
  pA.set(.42,1.02,.40);P.mano('S',a5.copy(pA),pB.set(0,.6,.8),a4.set(0,.8,-.6),pX.set(.8,-.5,-.3));P.dita('S',1.0,1.1,.6);const v=s.manoCavo;if(v){pA.copy(v);s.g.worldToLocal(pA).sub(P.g.position).applyQuaternion(q1.copy(P.g.quaternion).invert());const L=pA.length();pA.y=clamp(pA.y,.7,1.45);pA.z=clamp(pA.z,.3,.86);pA.x=clamp(pA.x,-.4,.3)}else pA.set(-.24,.86,.56);pA.copy((o.md??=pA.clone()).lerp(pA,1-Math.exp(-dt*4.5)));P.mano('D',pA,pB.set(.1,-.2,1),a4.set(0,1,.2),pX.set(-.8,-.5,-.3));P.dita('D',.9,1.0,.6)}
 else{for(const[q,k_]of[['S',1],['D',-1]]){pA.set(k_*.15,.62,.30);P.mano(q,pA,pB.set(-k_*.2,-.4,1),a4.set(-1,0,0),a5.set(k_*.8,-.5,-.4));P.dita(q,.4,.5,.3)}}
 P.fine()}
/* ── luce del faro: segue lo sguardo ── */
function punta(p,dt){const l=spots[0];s.g.updateMatrixWorld();a1.copy(p);s.g.worldToLocal(a1).sub(l.position);a1.y=Math.min(a1.y,-.4);s.mira??=a1.clone();s.mira.normalize().lerp(a2.copy(a1).normalize(),1-Math.exp(-dt*4.5)).normalize();l.target.position.copy(l.position).addScaledVector(s.mira,30);{const d=a5.copy(p).sub(s.p).length();l.userData.i+=(clamp(15*d*d,900,30000)*clamp(.165/nkS,.2,1)-l.userData.i)*(1-Math.exp(-dt*3))}const h=Math.atan2(s.mira.x,s.mira.z),v=-Math.atan2(s.mira.y,Math.hypot(s.mira.x,s.mira.z));s.farG.rotation.order=s.fliG.rotation.order='YXZ';s.farG.rotation.set(v,h,0);s.fliG.rotation.set(v,h,0);a4.copy(camera.position);s.g.worldToLocal(a4).sub(s.occ.position).normalize();const c=Math.max(0,a4.dot(s.mira)),on=lightK*Math.min(1,nkS*8);s.occ.position.set(...J.far).addScaledVector(s.mira,.12);s.occ.material.opacity=on*Math.min(1,.15+c*c);s.occ.scale.setScalar(.7+4.6*c*c*c);
 // fascio
 const f=s.fas,nt=S.tod==='day'?0:1;f.visible=on*nt>.02;if(f.visible){a2.copy(s.mira).applyQuaternion(s.q);a3.set(...J.far).applyQuaternion(s.q).add(s.p);const L=Math.min(130,Math.max(12,s.h/Math.max(.08,-a2.y)));f.position.copy(a3);f.quaternion.setFromUnitVectors(a1.set(0,0,1),a2);f.scale.set(L*.115,L*.115,L);const dc=camera.position.distanceTo(s.p);a5.copy(camera.position).sub(a3).normalize();const as=Math.abs(a5.dot(a2));f.material.uniforms.k.value=on*(.0012+.0046*SKU.rain.value+.0025*cur)*sstep(5,30,dc)*sstep(.97,.72,as)*(1+2*nkS)}}
/* ── riprese: 0 da dietro, 1 dal posto di pilotaggio, 2 dal portellone guardando giu', 3 dall'alto ── */
const cT={k:0,q:new T.Quaternion(),t:-9},cE=V3(),cL=V3(),cB=V3();
function cam(dt){const y=O.yaw-G.y0,pt=O.pit-G.p0,z=O.dist/G.d0;if(cT.v!==S.cam){cT.v=S.cam;cT.k=0}const k=q=>cT.k?1-Math.exp(-dt*q):1;
 if(S.cam===1){cT.q.slerp(q1.copy(s.q),k(16));const ab=s.h<45&&s.verr?.06:0;cT.ab=(cT.ab||0)+(ab-(cT.ab||0))*(1-Math.exp(-dt*2));const p=clamp(-.16-pt*2-cT.ab,-1.35,.9),cp=Math.cos(p);cE.set(-.52-Math.sin(y)*.06,2.16+vibr(),2.30+.05*Math.cos(y)).applyQuaternion(s.q).add(s.p);cL.set(-Math.sin(y)*cp,Math.sin(p),Math.cos(y)*cp).applyQuaternion(cT.q);camP.copy(cE);camT.copy(cE).addScaledVector(cL,30);camera.up.set(0,1,0).applyQuaternion(cT.q);fovT=clamp(74*clamp(z,.4,1.25),22,92);cam.scossa=.12}
 else if(S.cam===3){// in cabina, dietro, con chi e' stato salvato
  cT.q.slerp(q1.copy(s.q),k(16));const p=clamp(-.48-pt*2,-1.25,.7),a=y-.66,cp=Math.cos(p);cE.set(-.55,2.17+vibr(),-1.24).applyQuaternion(s.q).add(s.p);cL.set(-Math.sin(a)*cp,Math.sin(p),Math.cos(a)*cp).applyQuaternion(cT.q);camP.copy(cE);camT.copy(cE).addScaledVector(cL,30);camera.up.set(0,1,0).applyQuaternion(cT.q);fovT=clamp(63*clamp(z,.5,1.2),26,80);cam.scossa=.10}
 else if(S.cam===2){// l'operatore si sporge: si guarda il cavo, il soccorritore e l'acqua
  cT.q.slerp(q1.copy(s.q).slerp(q2.setFromAxisAngle(SU_,s.hd),.5),k(9));const b=cT.b??=V3(-1,1,.6),nn=VER.on===1&&VER.st==='giu'&&VER.d&&VER.d.st==='acqua'&&VER.D<17?1:0,lc=VER.on===1?cB.set(...J.ver).applyQuaternion(s.q).add(s.p).distanceTo(VER.p):9;cT.m=(cT.k?cT.m||0:nn)+(nn-(cT.k?cT.m||0:nn))*(1-Math.exp(-dt*1.6));if(nn)cT.dn=(cT.dn||0)+(VER.D-(cT.dn||0))*(cT.k?1-Math.exp(-dt*2):1);const of_=cT.o??=V3();{if(nn)a5.copy(VER.d.c.p).sub(VER.p).multiplyScalar(.42);else a5.set(0,0,0);cT.k?of_.lerp(a5,1-Math.exp(-dt*2.2)):of_.copy(a5)}if(VER.on){const g_=VER.S?.P.g;if(g_&&g_.parent===s.g)b.copy(g_.position);else s.g.worldToLocal(b.copy(VER.p).add(of_))}
  // vicino al bordo la camera sta dietro il gancio, di tre quarti; quando il cavo scende si sposta in fuori, dove la carenatura del carrello non copre
  const zq=VER.on===1?sstep(1.35,3.6,lc):1;cT.z=(cT.k?cT.z??zq:zq);cT.z+=(zq-cT.z)*(1-Math.exp(-dt*2.4));cT.f=VER.on===1?1.4:(cT.f||0)-dt;{const w_=cT.f>0?1:0;cT.w=cT.k?cT.w+(w_-cT.w)*(1-Math.exp(-dt*2.6)):w_}cE.set(lerp(-1.80,-2.60,cT.z),lerp(2.18,2.30,cT.z)+vibr(),lerp(-.52,.50,cT.z)).applyQuaternion(s.q).add(s.p);const p=clamp(-1.02-pt*1.6,-1.5,.2),a=-Math.PI*.50+y,cp=Math.cos(p);cL.set(Math.sin(a)*cp,Math.sin(p),Math.cos(a)*cp).applyQuaternion(cT.q);const pB=s.g.localToWorld(cB.copy(b));{a1.copy(pB).sub(cE).normalize();cL.lerp(a1,.95*cT.w).normalize();a2.set(-Math.sin(y)*.6*0,-pt*1.2,0);cL.y+=a2.y*cT.w;cL.addScaledVector(a3.set(Math.cos(s.hd),0,-Math.sin(s.hd)),-Math.sin(y)*.9*cT.w).normalize()}{const D_=cT.d??=V3(),W_=cT.dv??=V3();if(cT.k){const h=Math.min(dt,.04);W_.addScaledVector(a2.copy(cL).sub(D_),56*h).multiplyScalar(Math.exp(-15*h));D_.addScaledVector(W_,h).normalize();cL.copy(D_)}else{D_.copy(cL);W_.set(0,0,0)}}camP.copy(cE);camT.copy(cE).addScaledVector(cL,20);a4.set(0,0,1).applyQuaternion(q2.setFromAxisAngle(SU_,s.hd)).lerp(SU_,clamp(1+cL.y*1.02,0,1));a4.addScaledVector(cL,-a4.dot(cL));{const u=cT.u??=V3();if(!cT.k)u.copy(a4);u.addScaledVector(cL,-u.dot(cL)).normalize();if(a4.lengthSq()>.04)u.lerp(a4.normalize(),cT.k?1-Math.exp(-dt*5):1).normalize();camera.up.copy(u)}const pr=VER.on===1?cE.distanceTo(pB):s.h+2;fovT=clamp((VER.on===1&&VER.st!=='bordo'?clamp(2*Math.atan((4.4+.42*(cT.dn||0)*cT.m)/Math.max(3,pr))*57.3,24,66):60)*clamp(z,.35,1.3),14,88);cam.scossa=.10}
 else{const al=S.cam===4,hd=s.hd+Math.PI+(al?0:O.yaw-.0)*1+(al?O.yaw-G.y0:-G.y0),ap=VER.on&&VER.L>3?1:0;cT.ap=(cT.ap||0)+(ap-(cT.ap||0))*(1-Math.exp(-dt*.9));const e=clamp((al?.95:.13)+pt+(cT.ap||0)*.03,-.30,1.45),R_=(al?46:24)*z*(camera.aspect<1?1.3:1)*(1+(cT.ap||0)*.18*sstep(8,40,VER.L||0));cT.h=cT.k?cT.h+wrapA(hd-cT.h)*k(al?5:2.6):hd;
  a1.copy(s.p);a1.y+=2.3-(cT.ap||0)*Math.min(9,(VER.L||0)*.30);a2.set(a1.x+Math.sin(cT.h)*Math.cos(e)*R_,a1.y+Math.sin(e)*R_,a1.z+Math.cos(cT.h)*Math.cos(e)*R_);if(!cT.k){camP.copy(a2);camT.copy(a1)}camP.addScaledVector(s.v,dt);camT.addScaledVector(s.v,dt);camP.lerp(a2,k(3.4));camT.lerp(a1,k(6));const fl=Math.max(waterAt(21),waterAt(22),terreno(camP.x,camP.z))+1.4;if(camP.y<fl)camP.y+=(fl-camP.y)*(1-Math.exp(-dt*14));camera.up.set(0,1,0);fovT=50+8*sstep(20,60,Math.hypot(s.v.x,s.v.z));cam.scossa=.55}
 cT.k=1}
cam.scossa=.5;const vibr=()=>calm?0:.0016*Math.sin(time*63)*s.giri+.006*s.vort*Math.sin(time*41);
const dentro=()=>{if(!s.pronta||MZ.t!=='eli')return false;a5.copy(camera.position);s.g.worldToLocal(a5);return Math.abs(a5.x)<1.06&&a5.y>.9&&a5.y<2.62&&a5.z>-1.75&&a5.z<4.1&&(S.cam===1||S.cam===3)};
/* posa l'elicottero in un punto: x z mondo, y quota, a prua, v velocita' in avanti; acceso 1 = rotore gia' in moto */
function metti(x,y,z,a,v=0,acceso=1){s.p.set(x,y,z);s.hd=a;s.v.set(Math.sin(a)*v,0,Math.cos(a)*v);s.pi=s.ro=s.wp=s.wr=s.yr=s.ix=s.iz=0;s.tn=null;s.yT=null;s.col=0;s.ac=acceso;s.giri=acceso?1:0;s.terra=PIAZ.pronta&&PIAZ.sopra(x,z)&&y<PIAZ.y+.3?1:0;s.giu=0;s.urto=0;s.tiro=null;s.por=s.porT=0;s.raf.set(0,0,0);s.rT.set(0,0,0);s.med=undefined;for(const e in s.m)s.m[e]=s.c[e]=0;cT.k=0;e1.set(0,a,0);s.q.setFromEuler(e1);s.g.position.copy(s.p);s.g.quaternion.copy(s.q);s.g.updateMatrixWorld(true);for(let i=0;i<5;i++){probeD[PS[i]*4]=x;probeD[PS[i]*4+1]=z}}
const gancio=o=>o.set(...J.ver).applyQuaternion(s.q).add(s.p);
function spento(){s.g.visible=false;ROT.rot.value.w=0;ROT.eli.value.w=0;if(s.fas)s.fas.visible=false}
Object.assign(s,{carica,passo,LUCI,punta,cam,dentro,metti,gancio,spento,cT,botta,terreno,ostacoli});return s})();
G.dev={...G.dev,ELI,ROT};
