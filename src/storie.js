/* ───────── STORIE: i relitti delle chiamate nuove ─────────
   kayak   lo scafo arancione capovolto: il vento lo porta via piu' in fretta di chi lo pagaiava, quindi sta sottovento a lui;
   fuoco   una barca a vela che brucia nella notte, con fiamme, faville, fumo e il chiarore sull'acqua: si vede da lontano, ma chi si e' buttato e' rimasto sopravvento;
   affonda il peschereccio che imbarca acqua da poppa e dopo qualche minuto va sotto.
   Una chiamata sceglie il suo relitto con MIS.xxx.rel. Qui lo si mette in mare al 'prepara' (dopo che gioco.js ha deciso dove sta davvero chi si cerca) e lo si muove a ogni fotogramma.
   Il relitto e' anche un indizio: quando lo si vede finisce sulla carta e stringe la zona da battere, come il salvagente o i rottami. ───────── */
const STORIE=(()=>{const RAD_=['Lo scafo del kayak, capovolto e vuoto. Il vento lo porta via più in fretta di una persona: chi cerchiamo è rimasto sopravvento.',
 'La barca che brucia, a vista. A bordo non c\'è più nessuno. Il rogo scarroccia più di loro: sono sopravvento, cercate le lucette dei giubbotti.',
 'Il peschereccio, appoppato e senza nessuno a bordo. Si sono buttati da poco: sono in acqua qui vicino, sottovento. Avanti piano.'];const s={c:null,k:'',q:null,t:0,rv:60,rad:'',f:0},a1=V3(),NF=112,NS=104;
let kay=null,F=null;
/* ── kayak: una sezione a goccia che si assottiglia verso le punte, che si alzano appena. a0..a1: l'arco della sezione (sotto la carena, sopra la coperta) ── */
function kayakParte(a0,a1_,n){const P=[],I=[],N=30,L=2.12;for(let i=0;i<=N;i++){const t=i/N*2-1,e=Math.pow(Math.max(0,1-Math.pow(Math.abs(t),2.3)),.72),w=.012+.288*e,d=.02+.185*Math.pow(Math.max(0,1-Math.pow(Math.abs(t),3)),.62),al=.012+.115*e,ro=.10*t*t*t*t;
  for(let j=0;j<=n;j++){const a=a0+(a1_-a0)*j/n,ca=Math.cos(a),sa=Math.sin(a);P.push(w*ca,ro+(sa<0?-d*Math.pow(-sa,.8):al*Math.pow(sa,.75)),t*L)}}
 for(let i=0;i<N;i++)for(let j=0;j<n;j++){const a=i*(n+1)+j,b=a+n+1;I.push(a,a+1,b,a+1,b+1,b)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g}
function kayakFai(){if(kay)return kay;const g=new T.Group(),PI=Math.PI,m=new T.Mesh(nauPz([[kayakParte(PI,2*PI,14),{c:'#ee5f14'}],[kayakParte(0,PI,12),{c:'#f39a1e'}],
  [bxg(.028,.018,3.25),{p:[0,-.205,0],c:'#23272a'}],                                                       /* la chiglia */
  [new T.TorusGeometry(.20,.022,8,24),{r:[1.5708,0,0],s:[1,1.7,1],p:[0,.122,-.12],c:'#1c1f22'}],           /* il pozzetto */
  [new T.TorusGeometry(.036,.008,6,14),{p:[0,.118,1.93],c:'#1c1f22'}],[new T.TorusGeometry(.036,.008,6,14),{p:[0,.118,-1.93],c:'#1c1f22'}],   /* le maniglie di punta */
  [bxg(.40,.006,.014),{p:[0,.112,.72],c:'#1c1f22'}],[bxg(.34,.006,.014),{p:[0,.104,1.0],c:'#1c1f22'}],[bxg(.014,.006,.30),{p:[.15,.108,.86],r:[0,.10,0],c:'#1c1f22'}],[bxg(.014,.006,.30),{p:[-.15,.108,.86],r:[0,-.10,0],c:'#1c1f22'}],   /* gli elastici di coperta */
  [bxg(.30,.004,.10),{p:[0,-.118,1.25],r:[.045,0,0],c:'#f3efe2'}]]),nauCol({roughness:.42}));                     /* la targhetta chiara sotto la prua */
 m.castShadow=true;m.layers.enable(1);m.rotation.set(.05,0,Math.PI+.10);m.position.y=.035;g.add(m);return kay={g,m}}
/* ── fuoco: fiamme e faville sono riquadri che guardano la ripresa stando dritti, sommati alla scena; il fumo usa lo stesso disegno del fumo dei razzi ── */
function fuocoFai(){if(F)return F;const fp=new Float32Array(NF*4).fill(9),fv=new Float32Array(NF*4),sp=new Float32Array(NS*4).fill(9),sv=new Float32Array(NS*4),sc=new Float32Array(NS*4);
 const fm=new T.ShaderMaterial({...PRE,uniforms:{cam:uCam,fogK:uFog,foamT:{value:foamT.texture},esp:{value:1}},
  vertexShader:`in vec4 ip,iv;uniform vec3 cam;uniform float fogK;out vec2 u;out float a,s,br;
void main(){a=ip.w;u=position.xy;if(a>=1.){gl_Position=vec4(2,2,2,1);return;}vec3 V=cam-ip.xyz;float dd=length(V);V/=dd;vec3 R=normalize(cross(vec3(0,1,0),V)+1e-4);
 vec3 p=ip.xyz+R*(u.x*iv.x)+vec3(0,1,0)*(u.y*iv.y);s=iv.w*9.;br=iv.z*exp(-dd*fogK*.45);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
  fragmentShader:PUFF+`in vec2 u;in float a,s,br;uniform float esp;out vec4 o;
void main(){float h=u.y*.5+.5,m=puff(vec2(u.x*(1.+.9*h),u.y*.92+.06),s)*smoothstep(0.,.10,a)*(1.-a)*(1.-a*.35);if(m<.004)discard;
 float t=clamp(a*1.05+h*.42,0.,1.);vec3 c=mix(vec3(1.,.84,.50),vec3(1.,.40,.06),smoothstep(.05,.5,t));c=mix(c,vec3(.62,.07,.012),smoothstep(.5,1.,t));o=vec4(c*(m*br*esp),m*.10);}`});
 const fg=new T.Mesh(quad(NF,[['ip',fp,4],['iv',fv,4]]),fm),smM=fuM(),lu='(.05+ic.rgb*.28)/(dot(T0,T0)+.8)';if(!smM.vertexShader.includes(lu))console.warn('storie: fumo');smM.vertexShader=smM.vertexShader.replace(lu,'(.02+ic.rgb*.2)/(dot(T0,T0)+3.)');const sg=new T.Mesh(quad(NS,[['ip',sp,4],['iv',sv,4],['ic',sc,4]]),smM);
 for(const[g,l]of[[fg,['ip','iv']],[sg,['ip','iv','ic']]]){for(const k of l)g.geometry.attributes[k].setUsage(T.DynamicDrawUsage);g.frustumCulled=false;g.visible=false;gear.add(g)}fg.renderOrder=5;sg.renderOrder=4;
 F={fp,fv,sp,sv,sc,fg,sg,fm,fs:Array.from({length:NF},()=>({v:V3(),t:9,l:1,w:1,h:1,b:1,fav:0})),ss:Array.from({length:NS},()=>({v:V3(),t:9,l:1,s0:1,g:1,r:0})),fi:0,si:0,af:0,as:0,av:0,ch:MEZ.bagliore(0xff7a22,6,scene),k:0,fl:1,p:V3()};F.ch.visible=false;F.ch.renderOrder=6;return F}
/* dove brucia, in misure della barca a vela: pozzetto e tambuccio, tuga, boccaporto di prua, la randa serrata sul boma */
const BRACI=[[0,1.45,-2.0,1.1,1],[0,1.75,-.5,1.0,1.25],[0,1.70,1.2,.8,1],[0,1.50,2.7,.7,.8],[0,2.55,-1.4,.5,.7],[.9,1.25,-.2,.5,.6],[-.9,1.25,.6,.5,.6]];
function fuocoPasso(dt,c){const f=F,w=uWind.value,k=f.k,wl=Math.hypot(w.x,w.z)||1;f.fg.visible=f.sg.visible=true;
 f.fl+=((.80+.14*Math.sin(time*23)+.10*Math.sin(time*37+1)+rnd(.10,-.10))-f.fl)*(1-Math.exp(-dt*18));
 /* fiamme: nascono dove brucia e salgono piegate dal vento; piu' sono vecchie piu' sono strette e rosse */
 f.af+=dt*62*k;while(f.af>1){f.af--;const b=BRACI[Math.floor(Math.pow(Math.random(),1.3)*BRACI.length)],o=f.fs[f.fi],j=f.fi*4;f.fi=(f.fi+1)%NF;a1.set(b[0]+rnd(.45,-.45)*b[3],b[1]+rnd(.15,-.05),b[2]+rnd(.6,-.6)*b[3]);c.mondo(a1);
   const co=Math.random()<.34;o.t=0;o.l=(co?rnd(.8,.5):rnd(1.05,.55))*lerp(.75,1,k);o.w=(co?rnd(1.25,.85):rnd(.84,.36))*b[4]*lerp(.7,1,k);o.h=o.w*(co?rnd(.95,.75):rnd(1.9,1.3));o.b=co?rnd(.8,.6):rnd(1,.7);o.fav=0;o.v.set(c.v.x+w.x*rnd(.16,.07),(co?rnd(1.5,.8):rnd(4.3,2.3))*lerp(.7,1,k),c.v.z+w.z*rnd(.16,.07));if(co)a1.y+=.25;f.fp.set([a1.x,a1.y,a1.z,0],j);f.fv[j+3]=Math.random()}
 /* faville: poche, piccole, vanno via lontano col vento */
 f.av+=dt*12*k;while(f.av>1){f.av--;const b=BRACI[Math.floor(Math.random()*4)],o=f.fs[f.fi],j=f.fi*4;f.fi=(f.fi+1)%NF;a1.set(b[0]+rnd(.5,-.5),b[1]+rnd(1.4,.4),b[2]+rnd(.7,-.7));c.mondo(a1);
   o.t=0;o.l=rnd(2.6,1.3);o.w=o.h=rnd(.046,.024);o.b=rnd(2.4,1.5);o.fav=1;o.v.set(c.v.x+w.x*rnd(.42,.22)+rnd(1.2,-1.2),rnd(4.6,2.2),c.v.z+w.z*rnd(.42,.22)+rnd(1.2,-1.2));f.fp.set([a1.x,a1.y,a1.z,0],j);f.fv[j+3]=Math.random()}
 for(let i=0;i<NF;i++){const o=f.fs[i],j=i*4;if(o.t>=o.l){f.fp[j+3]=1;continue}o.t+=dt;const a=Math.min(1,o.t/o.l);if(o.fav){o.v.y-=1.6*dt;o.v.x+=(w.x*.55-o.v.x)*dt*.9;o.v.z+=(w.z*.55-o.v.z)*dt*.9}else{o.v.x+=(w.x*.30-o.v.x)*dt*1.6;o.v.z+=(w.z*.30-o.v.z)*dt*1.6}
  f.fp[j]+=o.v.x*dt;f.fp[j+1]+=o.v.y*dt;f.fp[j+2]+=o.v.z*dt;f.fp[j+3]=a;f.fv[j]=o.w*(o.fav?1:1-.5*a);f.fv[j+1]=o.h*(o.fav?1:.65+.8*a);f.fv[j+2]=o.b}
 /* fumo: nero e caldo sopra le fiamme, poi il vento lo stende sull'acqua */
 f.as+=dt*(3+10*k);while(f.as>1){f.as--;const b=BRACI[Math.floor(Math.random()*4)],o=f.ss[f.si],j=f.si*4;f.si=(f.si+1)%NS;a1.set(b[0]+rnd(.6,-.6),b[1]+rnd(2.4,1.1),b[2]+rnd(.9,-.9));c.mondo(a1);if(a1.y<(c.mh||0)+.5)a1.y=(c.mh||0)+rnd(.9,.3);
   const g_=k>.25?rnd(.075,.045):rnd(.62,.48);o.t=0;o.l=rnd(7.5,5);o.s0=rnd(1.3,.8);o.g=rnd(1.9,1.2);o.r=rnd(1,-1);o.v.set(c.v.x+w.x*.2,rnd(3.4,2.2),c.v.z+w.z*.2);f.sp.set([a1.x,a1.y,a1.z,0],j);f.sv.set([o.s0,rnd(6),k>.25?.48:.34,Math.random()],j);f.sc.set([g_,g_*.95,g_*.92,k>.25?.005:0],j)}
 for(let i=0;i<NS;i++){const o=f.ss[i],j=i*4;if(o.t>=o.l){f.sp[j+3]=1;continue}o.t+=dt;const q=1-Math.exp(-dt*1.3);o.v.x+=(w.x*.62-o.v.x)*q;o.v.z+=(w.z*.62-o.v.z)*q;o.v.y+=((.9-o.t*.09)-o.v.y)*q;
  f.sp[j]+=o.v.x*dt;f.sp[j+1]+=o.v.y*dt;f.sp[j+2]+=o.v.z*dt;f.sp[j+3]=Math.min(1,o.t/o.l);f.sv[j]=o.s0+o.g*Math.pow(o.t,.75);f.sv[j+1]+=o.r*dt*.6}
 for(const[g,l]of[[f.fg,['ip','iv']],[f.sg,['ip','iv','ic']]])for(const n of l)g.geometry.attributes[n].needsUpdate=true;
 /* il chiarore: una luce che trema sull'acqua, sullo scafo e sul fumo, e un alone che si vede da lontano */
 f.p.set(0,3.5,-.3);c.mondo(f.p);const D=camera.position.distanceTo(f.p),L=LGT.tor.value,q=k*f.fl;f.fm.uniforms.esp.value=lerp(1.25,2.4,sstep(.075,.9,nkS));
 if(q>.02&&!REC.lampada&&D<280){L.set(f.p.x,f.p.y,f.p.z,q*nkS*60);LGT.torC.value.setRGB(1,.47,.14)}
 f.ch.visible=q>.02;f.ch.position.copy(f.p);f.ch.position.y+=.6;f.ch.material.opacity=Math.min(1,.2+nkS*4)*q*.85*Math.exp(-D*uFog.value*.35);f.ch.scale.setScalar(7+D*.10)}
function fuocoVia(){if(!F)return;F.fg.visible=F.sg.visible=F.ch.visible=false;F.fp.fill(9);F.sp.fill(9);for(const o of F.fs)o.t=9;for(const o of F.ss)o.t=9;F.k=0}
/* ── il relitto della chiamata, sottovento (o sopravvento, se e' pesante e sta andando giu') a chi si cerca ── */
function prepara(u){zero();const k=u.m_.rel;if(!k)return;const w=uWind.value,wl=Math.hypot(w.x,w.z)||1,wx=w.x/wl,wz=w.z/wl,la=rnd(9,-9);let c=null,d=0,n='';
 if(k==='kayak'){if(!NAU)return;kayakFai();d=rnd(34,22);c=CORPI.nuovo({g:kay.g,L:2.95,B:.62,dr:.10,bordo:.14,punti:[[0,1.55,1],[0,-1.55,1],[0,0,1.2]],segue:.9,deriva:.028,traverso:.25,ip:1.3,ir:.12});kay.g.visible=true;n='Kayak rovesciato';s.rv=70;
   s.rad=RAD_[0]}
 else if(k==='fuoco'){if(!FLOTTA.pronta)return;fuocoFai();d=rnd(80,56);c=CORPI.barca('sloop',{t:'bianco',n:1,gr:['chiuse','cose'],deriva:.025});n='Barca in fiamme';s.rv=300;
   s.rad=RAD_[1]}
 else if(k==='affonda'){if(!FLOTTA.pronta)return;d=-rnd(50,40);c=CORPI.barca('pesca',{t:'blu',n:0,gr:['cose','rete'],luci:1,acqua:.42,deriva:.016});n='Peschereccio che affonda';s.rv=170;
   s.rad=RAD_[2]}
 if(!c)return;c.metti(u.vx+wx*d-wz*la,u.vz+wz*d+wx*la,Math.atan2(wx,wz)+1.2+rnd(.5,-.5));c.storia=k;s.c=RELITTO=c;s.k=k;s.t=0;s.f=0;s.q={k:'relitto',n,p:c.p,tr:0,t:{}};u.zona.ind.push(s.q);if(k==='fuoco'){F.k=1;F.fg.visible=F.sg.visible=true}}
function passo(dt){const u=U,c=s.c;if(!u||!c||dt<=0)return;s.t+=dt;if(!c.giu){c.p.x+=u.cor.x*dt*.8;c.p.z+=u.cor.z*dt*.8}const m=MZ.pos(),D=Math.hypot(m.x-c.p.x,m.z-c.p.z),q=s.q,fuori=u.fine||!DIS.inAcqua().length;
 if(s.k==='fuoco'){/* brucia per cinque minuti, poi imbarca acqua, sbanda e va sotto: il rogo si spegne in una nuvola di vapore */
  c.acqua=.12+1.26*sstep(250,340,u.t);c.sb=.05+.13*sstep(230,335,u.t);c.ap=.02+.10*sstep(250,335,u.t);if(c.giu)c.acqua=1.3;else if(c.mh!==undefined&&c.p.y<c.mh-c.dm-1.2)c.acqua=Math.max(c.acqua,1.06);const k=c.giu?0:1-sstep(.7,1.2,c.acqua);F.k+=(k-F.k)*(1-Math.exp(-dt*(k<F.k?.8:.4)));
  if(F.k>.004||s.f<2)fuocoPasso(dt,c);if(c.giu&&!s.f){s.f=1;s.tf=u.t;radioDi(fuori?'La barca è andata sotto e il rogo si è spento. Li avevate già tirati fuori.':'La barca è andata sotto: il rogo si è spento, adesso c\'è solo il buio. Occhi sulle lucette dei giubbotti.')}
  if(s.f===1&&u.t>s.tf+9){s.f=2;fuocoVia()}}
 else if(s.k==='affonda'){/* per quasi tre minuti si siede piano di poppa (poco appoppata: con la poppa sommersa la spinta finisce e si impennerebbe); poi l'acqua vince e va giu' di poppa */
  const k=Math.min(1,u.t/170),e=sstep(170,212,u.t);c.acqua=c.giu?1.3:.42+.20*k+.50*e;c.ap=.045+.03*k+.075*e;c.sb=.03+.03*k+.04*e;if(!c.giu&&c.mh!==undefined&&c.p.y<c.mh-c.dm-1.2)c.acqua=1.06;
  if(c.giu&&!s.f){s.f=1;radioDi(fuori?'Il peschereccio è andato sotto. Li avete tirati fuori in tempo.':'Il peschereccio è andato sotto. Restano i giubbotti e le lucette: occhi sull\'acqua.')}}
 if(q&&!q.tr&&!u.fine&&!c.giu&&D<s.rv){let ok=D<s.rv*.32;if(!ok){a1.copy(c.p);a1.y+=1.2;a1.project(camera);ok=a1.z<1&&Math.abs(a1.x)<.9&&Math.abs(a1.y)<.9}
  if(ok){q.tr=1;say(q.n+' a vista','bene',3.4);nota(880,.09,.05);nota(1175,.12,.05,.11);radioDi(s.rad,MZ.t==='eli'?'Verricellista':'Vedetta');if(!u.visti)stringi(.6,.6);G.di('indizio',q)}}}
function zero(){fuocoVia();s.c=null;s.k='';s.q=null;s.f=0}
G.su('entra',zero);G.su('prepara',u=>{try{prepara(u)}catch(e){console.warn('storie',e)}});(G.prima??=[]).push(()=>{const r=MIS[PG.mis]?.rel;return r&&r!=='kayak'?FLOTTA.carica():0});G.ogni.push(dt=>{try{passo(dt)}catch(e){if(!s.err){s.err=1;console.warn('storie',e)}}});
return Object.assign(s,{frasi:()=>RAD_.map(t=>[t,'Vedetta']),zero,prepara,fuoco:()=>F,kayak:()=>kay})})();
G.dev={...G.dev,STORIE};
