/* ───────── Mezzi di soccorso: quello che elicottero, motovedetta e aereo hanno in comune ─────────
   await MEZ.carica('elicottero')  scompatta elicottero.json (fatto da pipeline/elicottero3d.py)
   MEZ.mat(D,{tinte})              il materiale unico del modello; MEZ.vetro({...}) i vetri con gocce e rivoli
   MEZ.pz(D,'fus',mat,padre)       un pezzo con i suoi due livelli; MEZ.lod(elenco,0|1) li cambia
   MEZ.scritte(D,mat..)            il foglio con nome, stemma e numeri (pezzo «dec») ───────── */
const LIVREA={bianco:'#dfe2dd',arancio:'#dd3d0c',petrolio:'#0b3c48'};      // i colori inventati del Soccorso del Corvo
const TMEZ={bianco:[LIVREA.bianco,.24,0,'vernice'],arancio:[LIVREA.arancio,.25,0,'vernice'],petrolio:[LIVREA.petrolio,.25,0,'vernice'],giunto:['#30353a',.55,0,0],gomma:['#131516',.62,0,'gomma'],nero:['#14171a',.50,0,'polimero'],acciaio:['#c4c8ca',.26,1,'metallo'],allu:['#a9b0b4',.36,1,'anodizzato'],grigio:['#363c40',.52,0,'polimero'],
 interno:['#a4abac',.72,0,'polimero'],tessuto:['#39474d',.82,0,'cordura'],cuscino:['#26353c',.84,0,'cordura'],schermo:['#081014',.07,0,0],tasto:['#ffd9a0',.45,0,0,0,.55],cinghia:['#22262a',.76,0,'fettuccia'],pala:['#24282b',.44,0,'polimero'],palag:['#e8b90c',.40,0,'vernice'],rosso:['#c81a0e',.20,0,0],verde:['#0a9a48',.20,0,0],lente:['#cfd8dc',.06,.35,0],scarico:['#5d5148',.55,.85,'metallo'],antis:['#2c3134',.88,0,'zigrino',2.6],luce:['#e9f2ff',.3,0,0,0,1.1],giallo:['#e7b20a',.42,0,'polimero'],telo:['#e0560f',.70,0,'cordura'],rete:['#23282b',.6,.4,'metallo'],plastica:['#191c1f',.45,0,'polimero'],ottone:['#b98a3c',.30,1,'metallo'],vetro:['#0a1418',.03,0,0],dec:['#ffffff',.3,0,0],
 scafo:[LIVREA.petrolio,.22,0,'vernice'],fondo:['#5e1a12',.62,0,'gomma'],coperta:['#8d979a',.86,0,'zigrino',2.6],cima:['#e6dfca',.82,0,'filo',1.6],legno:['#7c4a26',.42,0,'legno'],parab:['#1a1d20',.62,0,'gomma'],cruna:['#ef7a12',.55,0,'polimero'],alluv:['#d9dedd',.30,.2,'vernice'],crema:['#e9e4d6',.26,0,'vernice'],blu:['#173f7c',.24,0,'vernice'],pelle_s:['#6a4a34',.6,0,'pelle']};
const MEZ=(()=>{
const A={},V=[];
const carica=n=>A[n]??=(async()=>{const r=await fetch(n+'.json');if(!r.ok)throw Error(n+'.json '+r.status);const J=await r.json(),[p,[tn,tm]]=await Promise.all([SBQ.dec(J.pezzi),SBQ.trame()]);return{J,p,tn,tm,M:SBQ.indice(J.mat)}})().catch(e=>{delete A[n];throw e});
const mat=(D,t={},usu=.10,o={})=>{const m=SBQ.mate({D,aria:1,base:{...TMEZ,...t},...o});m.userData.u.usu.value=usu;return m};
const pz=(D,n,m,g,o={})=>{const l=[0,1].map(k=>SBQ.geoI(D.p,Array.isArray(n)?n:[n],k)),q=new T.Mesh(l[0],m);q.userData.l=l;q.castShadow=o.ombra!==0;q.receiveShadow=o.ombra!==0;q.layers.enable(1);q.frustumCulled=false;g.add(q);return q};
const lod=(L,k)=>{for(const q of L)if(q.userData.l)q.geometry=q.userData.l[k]};
const gr=(p,g)=>{const q=new T.Group();if(p)q.position.set(...p);g.add(q);return q};
/* vetro: riflesso del cielo, gocce ferme, rivoli che scendono o, con la velocita', scappano indietro. aria: velocita' lungo il vetro (0 fermo .. 1 veloce); den: quanto e' scuro da fuori; ter: tergicristallo che passa */
function vetro(o={}){const m=new T.MeshPhysicalMaterial({color:0x07090a,roughness:.03,metalness:0,transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor});m.forceSinglePass=true;const u=m.userData.u={aria:{value:0},den:{value:o.den??.30},cab:{value:new T.Color(0,0,0)},ter:{value:new T.Vector4(0,0,0,0)},tpp:{value:[V3(99,0,0),V3(99,0,0)]},tint:{value:new T.Color(o.tinta||'#0a1216')}};V.push(m);m.customProgramCacheKey=()=>'vetroM';
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,u,{wT:{value:wearT.texture},time:uT,rain:SKU.rain,cOut:{value:pal.fog},cAm:{value:pal.amb}});
  s.vertexShader='varying vec3 vLP,vLN;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvLP=position;vLN=normal;');
  let f=`varying vec3 vLP,vLN;uniform sampler2D wT;uniform float time,rain,aria,den;uniform vec3 cOut,cAm,cab,tint,tpp[2];uniform vec4 ter;
float vh(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec3 goc(vec2 p,float s,float dens,float eta){vec2 g=p*s,id=floor(g);float h=vh(id),k=vh(id+7.7),nas=h*5.+.1;if(k>dens||eta<nas)return vec3(0.);vec2 c=vec2(vh(id+3.1),vh(id+5.3))*.5+.25,d=fract(g)-c;d.y*=.86+.2*h;float R=(.10+.20*k*k/max(dens*dens,.01))*smoothstep(nas,nas+.8,eta)*(1.-.45*aria),r=length(d),m=smoothstep(R,R*.72,r);return vec3(d/max(R,.01)*m,m);}
/* rivo: scia sottile con la goccia in testa; v segno e velocita' */
vec3 rivo(vec2 p,float dens,float v,float w){float c=floor(p.x/w),h=vh(vec2(c,2.));if(h>dens*.9)return vec3(0.);float k=v*(.6+.8*vh(vec2(c,9.))),y=p.y+time*k+h*7.,L=.7+h*.8,fy=fract(y/L)*L;if(v<0.)fy=L-fy;float x=(p.x/w-c-.5)*w+.008*sin(p.y*17.+h*30.)+.004*sin(p.y*43.+h*11.),te=smoothstep(.011,.006,length(vec2(x,(fy-.03)*.62))),co=smoothstep(.0050,.001,abs(x))*smoothstep(.02,.05,fy)*smoothstep(.42,.08,fy);return vec3(vec2(x/.011,(fy-.03)*50.)*te+vec2(x/.005,0.)*co*.6,max(te,co*.55));}
/* filo: in velocita' l'acqua corre via in fili sottili e tremolanti, spezzati, senza goccia in testa */
vec3 filo(vec2 p,float dens,float v,float w){float c=floor(p.x/w),h=vh(vec2(c,4.));if(h>dens*.55)return vec3(0.);float y=p.y-time*v*(.7+.6*vh(vec2(c,8.)))+h*5.,L=.35+h*.6,fy=fract(y/L),x=(p.x/w-c-.5)*w+.005*sin(p.y*23.+h*40.+time*6.)+.0025*sin(p.y*61.-time*9.),k=smoothstep(.0026,.0006,abs(x))*smoothstep(0.,.12,fy)*smoothstep(1.,.35,fy)*(.55+.45*sin(p.y*90.+h*20.-time*40.));return vec3(x/.0026*k*.6,0.,k*.55);}
`+s.fragmentShader;const R=(a,b)=>{f=f.replace(a,b)};
  R('#include <color_fragment>',`vec3 gN=normalize(vLN);vec2 gp=vec2(abs(gN.x)>.62?vLP.z:vLP.x,abs(gN.x)>.62?vLP.y:vLP.y*.6-vLP.z*.8);float D=length(vViewPosition),vic=smoothstep(14.,2.5,D),eta=99.;
   if(ter.y>.5&&abs(gN.x)<.62)for(int i=0;i<2;i++){vec2 d=vec2(vLP.x,vLP.y*.6-vLP.z*.8)-vec2(tpp[i].x,tpp[i].y*.6-tpp[i].z*.8);float r=length(d);if(r<.72&&r>.16){float a=atan(d.x,d.y)*sign(tpp[i].x);a=(a+.10)/1.25;if(abs(a)<1.){float t1=asin(a),ph=mod(ter.x,6.28318);eta=min(eta,min(mod(ph-t1,6.28318),mod(ph-3.14159+t1,6.28318))/ter.z);}}}
   vec3 go=vec3(0.);if(rain>.02&&vic>.01){float rn=min(1.,rain*1.15);go=goc(gp,29.,(.12+.34*rn)*(1.-.5*aria),eta);vec3 g2=goc(gp+3.7,63.,.14+.34*rn,eta);go=go.z>.02?go:g2;if(eta>1.){float ve=smoothstep(.22,.55,aria);if(ve<.98){vec3 r3=rivo(gp,rn*(1.-ve),.16,.055);go=r3.z>go.z?r3:go;}if(ve>.02){vec3 r4=filo(gp,rn*ve,1.7,.030);r4=max(r4,filo(gp*1.3+.37,rn*ve*.8,2.6,.026));go=r4.z>go.z?r4:go;}}go.z*=vic;}
   float sal=texture2D(wT,gp*.6).r*texture2D(wT,gp*2.3).g;sal=smoothstep(.30,.70,sal)*(eta>50.?1.:.25);`);
  R('#include <normal_fragment_maps>','if(go.z>.01){vec3 tx=normalize(dFdx(vViewPosition)),ty=normalize(cross(normal,tx));normal=normalize(normal+(tx*go.x+ty*go.y)*.55*go.z);}');
  R('#include <opaque_fragment>',`float cs=min(abs(dot(normalize(vViewPosition),normal)),1.),fr=.04+.96*pow(1.-cs,5.);bool ins=!gl_FrontFacing;vec3 cl=outgoingLight*(ins?.12:1.);float al=ins?.025+.08*fr:den+(.86-den)*fr;if(!ins)cl+=tint*cOut*.5*den+cab*.05*(1.-fr);
   cl+=cOut*sal*(ins?.03:.02);al+=sal*.04;
   {float up=clamp(.5-go.y*.55,0.,1.);vec3 gc=mix(cOut*.26,cOut*1.25+cAm*.4,up*up)*(.75+.25*cs)+cab*.04;float k=go.z*(ins?.72:.5);cl=mix(cl,gc,k*.9);al=mix(al,.80,k);}
   gl_FragColor=vec4(cl,clamp(al,0.,1.));`);
  R('#include <fog_fragment>','#ifdef USE_FOG\n{float ff=1.-exp(-fogDensity*fogDensity*vFogDepth*vFogDepth);gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor*gl_FragColor.a,ff);}\n#endif');
  s.fragmentShader=f};return m}
/* lo stemma: un corvo che plana sull'onda, dentro un salvagente. x y centro, r raggio */
function stemma(g,x,y,r,c1='#0b3c48',c2='#dd3d0c',c3='#f2f1ea'){g.save();g.translate(x,y);g.scale(r/100,r/100);g.fillStyle=c3;g.beginPath();g.arc(0,0,100,0,7);g.fill();g.fillStyle=c2;for(let i=0;i<4;i++){g.beginPath();const a=i*Math.PI/2+Math.PI/4;g.arc(0,0,97,a-.42,a+.42);g.arc(0,0,72,a+.42,a-.42,true);g.fill()}g.fillStyle=c1;g.beginPath();g.arc(0,0,68,0,7);g.fill();
 g.save();g.beginPath();g.arc(0,0,68,0,7);g.clip();g.fillStyle='#2f8c98';g.beginPath();g.moveTo(-80,36);g.bezierCurveTo(-52,12,-34,16,-14,32);g.bezierCurveTo(8,50,32,46,80,14);g.lineTo(80,90);g.lineTo(-80,90);g.fill();g.fillStyle='#e9f1ee';g.beginPath();g.moveTo(-80,56);g.bezierCurveTo(-46,34,-30,40,-8,54);g.bezierCurveTo(14,66,38,60,80,34);g.lineTo(80,44);g.bezierCurveTo(38,72,12,76,-12,64);g.bezierCurveTo(-34,52,-50,48,-80,68);g.fill();g.restore();
 // corvo ad ali aperte
 g.fillStyle=c3;g.beginPath();g.moveTo(54,-16);g.quadraticCurveTo(40,-25,29,-20);g.quadraticCurveTo(14,-16,2,-13);g.quadraticCurveTo(-12,-46,-50,-50);g.quadraticCurveTo(-34,-40,-31,-32);g.quadraticCurveTo(-44,-36,-52,-35);g.quadraticCurveTo(-34,-24,-27,-14);g.quadraticCurveTo(-42,-8,-56,2);g.quadraticCurveTo(-36,2,-18,-1);g.quadraticCurveTo(4,8,22,-3);g.quadraticCurveTo(34,-8,41,-12);g.closePath();g.fill();g.fillStyle=c1;g.beginPath();g.arc(36,-17,2.2,0,7);g.fill();g.restore()}
/* foglio 1024x1024: riga in alto la scritta grande, poi stemma, numero, nome */
const foglio=(o={})=>cv(1024,1024,(g,w,h)=>{g.clearRect(0,0,w,h);const t=(s,x,y,z,c,sp='6px',l=0)=>{g.font=`600 ${z}px "Barlow Condensed",Arial Narrow,sans-serif`;g.textAlign='center';g.textBaseline='middle';g.letterSpacing=sp;g.fillStyle=c;if(l)g.fillText(s,x,y,l);else g.fillText(s,x,y)};
 t(o.grande||'SOCCORSO',512,132,232,o.c1||'#f3f2ec','26px',1000);stemma(g,256,512,236);t(o.numero||'A-04',768,390,170,o.c2||'#0b3c48','4px',500);t(o.nome||'ALBATRO',768,560,120,o.c2||'#0b3c48','10px',500);t(o.sotto||'SOCCORSO DEL CORVO',512,820,104,o.c3||'#0b3c48','14px',1000);t(o.porto||'COSTA DEL CORVO',512,950,86,o.c4||'#f3f2ec','14px',1000);
 g.globalCompositeOperation='destination-out';blot(g,w,h,160,'0,0,0',1,5,.35)},1);
const decM=tx=>{const m=new T.MeshPhysicalMaterial({map:tx,transparent:true,roughness:.30,clearcoat:.4,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3,depthWrite:false});tx.anisotropy=8;return m};
/* maglia dell'uv: nel foglio v va dal basso in alto, come la texture di un canvas */
/* schermi del cruscotto: quattro riquadri disegnati su una tela sola (1024x256), pochi disegni al secondo e solo se qualcuno guarda. dis(g,i,w,h) disegna lo schermo i */
function schermi(c,dis,hx,hy,g){const k=document.createElement('canvas');k.width=1024;k.height=256;const x=k.getContext('2d'),t=new T.CanvasTexture(k);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;const m=new T.MeshBasicMaterial({map:t,fog:false}),P=[],U_=[],I=[],cs=Math.cos(c.inc),sn=Math.sin(c.inc);
 c.s.forEach(([a,b],i)=>{for(const[u,v]of[[0,0],[1,0],[1,1],[0,1]]){const X=a+(1-2*u)*hx,y=b+(2*v-1)*hy,z=.0465;P.push(c.o[0]+X,c.o[1]+y*cs+z*sn,c.o[2]+y*sn-z*cs);U_.push((i+u)/4,v)}const n=i*4;I.push(n,n+1,n+2,n,n+2,n+3)});
 const G_=new T.BufferGeometry();G_.setAttribute('position',new T.Float32BufferAttribute(P,3));G_.setAttribute('uv',new T.Float32BufferAttribute(U_,2));G_.setIndex(I);const q=new T.Mesh(G_,m);q.frustumCulled=false;g.add(q);let T0=0,n=0;
 return{m:q,passo(dt,vis){q.visible=vis;if(!vis)return;m.color.setScalar(clamp(.95/Math.max(pal.exp,.4),.05,1.2)*lerp(.75,1.25,sstep(.1,.6,nkS)));if((T0-=dt)>0)return;T0=.09;for(let q=n?3:0;q<4;q++){const i=n++%4;x.save();x.beginPath();x.rect(i*256,0,256,256);x.clip();x.translate(i*256,0);dis(x,i,256,256);x.restore()}t.needsUpdate=true}}}
/* luce delle spie e dei led: di notte l'occhio e' aperto, quindi serve meno luce */
const led=()=>clamp(1.1/Math.max(pal.exp,.4),.06,1.4);
/* casco o pinne sullo scheletro di una Persona */
let AT=null;const attrezzi=async()=>{if(AT)return AT;const D=await carica('attrezzi');AT={D,m:mat(D),pz:(n,g)=>pz(D,n,AT.m,g)};return AT};
const indossa=(P,osso,n)=>{const q=AT.pz(n,P.b[P.i(osso)]);q.layers.enable(1);(P.addosso??=[]).push(q);return q};
/* posa seduta: s altezza del sedile dal piano dei piedi, z arretramento, piedi avanti pz */
function seduto(P,{s=.5,z=0,pz:pz_=.42,py=.09,sch=-.10,lar=.12,rol=0,bec=0}={}){P.zero();P.rad.set(0,s+.10,z);P.e('bacino',sch,0,-rol*.3).e('vita',.04+bec*.4,0,-rol*.35).e('torace',.03+bec*.4,0,-rol*.35).e('collo',-bec*.4,0,rol*.4).e('testa',.06-bec*.4,0,rol*.4);P.fk(0,5);P.fk(5);for(const q of['S','D']){const k=q==='S'?1:-1;P.piede(q,sP.set(k*lar,py,z+pz_),sQ.set(k*.25,1,.5),k*.12)}return P}
const sP=V3(),sQ=V3();
/* la scatola asciutta attorno alla cabina del mezzo in uso */
const cabM=new T.Matrix4();function cabina_(g,c,h){CAB_.cbM.value.copy(cabM.copy(g.matrixWorld).multiply(cabT.makeTranslation(...c))).invert();CAB_.cbH.value.set(h[0],h[1],h[2],1)}const cabT=new T.Matrix4();
const bagliore=(c,r,g,p)=>{const q=new T.Sprite(new T.SpriteMaterial({map:glow,color:new T.Color(c),transparent:true,opacity:0,blending:T.AdditiveBlending,depthWrite:false,fog:false}));if(p)q.position.set(...p);q.scale.setScalar(r);g.add(q);return q};
return{schermi,led,attrezzi,indossa,seduto,cabina:cabina_,AT:()=>AT,carica,mat,pz,lod,gr,vetro,stemma,foglio,decM,bagliore,vetri:V,A}})();
G.dev={...G.dev,MEZ,SBQ,TMEZ};
