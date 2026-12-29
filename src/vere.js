/* ───────── VERE: le persone vere (vp_*.json e .webp, da pipeline/vere) ─────────
   Un corpo per l'uomo e uno per la donna, dodici facce con la pelle fotografica, tagli di capelli e abiti che si combinano fra loro. Lo scheletro e' quello di Persona: pose, prese e cinematica sono le stesse.
   VERE.serve([...]) carica quello che manca; VERE.fai({v:'u1',cap:'mossi',ccap:'#2b1c13',barba:.3,ab:'tuta',tin:[...]}) mette insieme una persona. P.viso: ride, bocca, pena, sforzo da 0 a 1; palpebre e sguardo vivono da soli ───────── */
const VERE=(()=>{const D={t:{},c:{},a:{}},PR={},s={pronta:0,D};
/* un foglio: colore o numeri; fine 0 = a meta' misura, per chi si vede da qualche metro */
const foglio=async(f,srgb,mis)=>{const r=await fetch(f);if(!r.ok)throw Error(f+' '+r.status);const im=await createImageBitmap(await r.blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none',...(mis?{resizeWidth:mis[0],resizeHeight:mis[1],resizeQuality:'high'}:{})}),t=new T.Texture(im);t.flipY=false;t.premultiplyAlpha=false;t.colorSpace=srgb?T.SRGBColorSpace:T.NoColorSpace;t.anisotropy=8;t.minFilter=T.LinearMipmapLinearFilter;t.needsUpdate=true;R.initTexture(t);return t};
const legge=async f=>{const r=await fetch(f);if(!r.ok)throw Error(f+' '+r.status);return r.json()};
const spazio=async(d)=>{const[P,N]=await Promise.all([unpack(d.p,1/65535),unpack(d.q,1)]),n=P.length/3,q=new Int8Array(n*4);for(let i=0;i<n;i++)for(let j=0;j<3;j++){P[i*3+j]=d.lo[j]+(d.hi[j]-d.lo[j])*P[i*3+j];q[i*4+j]=N[i*3+j]}return[new T.BufferAttribute(P,3),new T.BufferAttribute(q,4,true)]};
const pesi=async d=>{const[B,W]=await Promise.all([unpack(d.b),unpack(d.w)]);return[new T.BufferAttribute(new Uint8Array(B),4),new T.BufferAttribute(new Uint8Array(W),4,true)]};
const MORFI=['ride','palpebre','bocca','pena','sforzo'];
const morfi=async(m,n)=>{const o=[];for(const k of MORFI){const a=new Float32Array(n*3);if(m[k]){const[j,x]=await Promise.all([unpack(m[k].j),unpack(m[k].d,1/20000)]);for(let i=0;i<j.length;i++)for(let l=0;l<3;l++)a[j[i]*3+l]=x[i*3+l]}o.push(new T.BufferAttribute(a,3))}return o};
const indici=(I,n)=>new T.BufferAttribute(n>65535?new Uint32Array(I):new Uint16Array(I),1);
/* geometrie a tre livelli: stessi vertici, elenchi di triangoli sempre piu' corti; le smorfie solo da vicino */
const livelli=(at,L,mor)=>L.map((I,i)=>{const G=new T.BufferGeometry();for(const a in at)G.setAttribute(a,at[a]);G.setIndex(I);if(mor&&!i){G.morphAttributes.position=mor;G.morphTargetsRelative=true}return G});
/* maglia qualunque scritta da geometria(): vertici, uv, pesi, un numero per vertice, livelli */
const maglia=async d=>{const[[p,q],[b,w],U,A,I,...L]=await Promise.all([spazio(d),pesi(d),unpack(d.u),d.a?unpack(d.a):null,unpack(d.i),...d.l.map(x=>unpack(x))]),n=p.count,at={position:p,normal:q,uv:new T.BufferAttribute(new Uint16Array(U),2,true),skinIndex:b,skinWeight:w};if(A)at.aoV=new T.BufferAttribute(new Uint8Array(A),A.length/n,true);const l=[I,...L].map(x=>indici(x,n));return{at,I:l.length<3?[l[0],l[1]||l[0],l[2]||l[1]||l[0]]:l,mor:d.m?await morfi(d.m,n):null}};
const una=(k,f)=>PR[k]??=f().catch(e=>{delete PR[k];throw e});
const base=()=>una('base',async()=>{const[J,ci]=await Promise.all([legge('vp_base.json'),foglio('vp_ciglia.webp'),loadGente()]),o={ci,ossa:J.ossa};for(const k in J.corpi){const d=J.corpi[k],[[b,w],U,A,M,I,...L]=await Promise.all([pesi(d),unpack(d.u),unpack(d.a),unpack(d.mani),unpack(d.i),...d.l.map(x=>unpack(x))]);const a=new Uint8Array(d.n*4);for(let i=0;i<d.n;i++){a[i*4]=A[i*3];a[i*4+1]=A[i*3+1];a[i*4+2]=M[i]?64:A[i*3+2]}
  o[k]={at:{uv:new T.BufferAttribute(new Uint16Array(U),2,true),skinIndex:b,skinWeight:w,aoV:new T.BufferAttribute(a,4,true)},I:[I,...L].map(x=>indici(x,d.n)),gi:Object.fromEntries(Object.entries(d.giunti).map(([n,v])=>[n,V3(...v)])),bocca:d.bocca,alt:d.alt,n:d.n}}D.base=o;return o});
const volto=(n,fine)=>una('t'+n+(fine?'f':''),async()=>{const J=await legge('vp_t_'+n+'.json'),[t,tn,[p,q],B,ci]=await Promise.all([foglio('vp_t_'+n+'.webp',1,fine?0:[768,512]),foglio('vp_n_'+n+'.webp',0,fine?0:[512,342]),spazio(J),base(),maglia(J.ciglia)]);
  const o=D.t[n]={J,se:J.se,t,tn,at:{position:p,normal:q,...B[J.se].at},mor:await morfi(J.m,p.count),ci,pel:new T.Color(...J.pel.map(x=>x/255)).convertSRGBToLinear(),fine:fine||0};o.geo=livelli(o.at,B[J.se].I,o.mor);ci.geo=livelli(ci.at,ci.I,ci.mor);return o});
const capelli=n=>una('c'+n,async()=>{const J=await legge('vp_c_'+n+'.json'),[t,g]=await Promise.all([foglio('vp_c_'+n+'.webp',0),maglia(J)]);g.t=t;g.due=J.due;g.geo=livelli(g.at,g.I);return D.c[n]=g});
const abito=n=>una('a'+n,async()=>{const J=await legge('vp_a_'+n+'.json'),[[t,tn],g]=await Promise.all([una('f'+J.foglio,()=>Promise.all([foglio('vp_a_'+J.foglio+'_c.webp',0),foglio('vp_a_'+J.foglio+'_n.webp',0)])),maglia(J)]);Object.assign(g,{t,tn,J});g.geo=livelli(g.at,g.I);return D.a[n]=g});
/* ── materiali ── la luce passa un poco oltre il bordo dell'ombra: rossa nella pelle, chiara nei capelli */
const avvolge=(f,w)=>f.replace('#include <lights_physical_pars_fragment>',T.ShaderChunk.lights_physical_pars_fragment.replace(/float dotNL = saturate\( dot\( geometryNormal, directLight\.direction \) \);\s*vec3 irradiance = dotNL \* directLight\.color;/,`float nl0=dot(geometryNormal,directLight.direction);float dotNL=saturate(nl0);vec3 wr_=${w};vec3 irradiance=clamp((vec3(nl0)+wr_)/((1.+wr_)*(1.+wr_)),0.,1.)*directLight.color;`).replace(/reflectedLight\.directSpecular \+= irradiance \*/g,'reflectedLight.directSpecular += (dotNL*directLight.color) *'));
const STANZA='outgoingLight+=diffuseColor.rgb*lucP*(.62+.38*dot(normal,(viewMatrix*vec4(0.,1.,0.,0.)).xyz));\n#include <opaque_fragment>';
const comuni=()=>({sgu:{value:new T.Vector3()},bagno:{value:0},lucP:{value:new T.Color(0,0,0)},freddo:{value:0},rain:SKU.rain,wT:{value:wearT.texture},guC:{value:new T.Color('#15181a')},gua:{value:new T.Vector4()},capC:{value:new T.Color('#2b1c13')},pel:{value:new T.Vector4(0,1,0,0)},ce:{value:[V3(),V3()]},pelC:{value:new T.Color(.5,.35,.25)},pal:{value:TIN.map(()=>new T.Color())},equ:{value:new T.Vector4()},fil:{value:new T.Color()}});
/* pelle, occhi e denti in una maglia sola. aoV: ombra di contatto, dove cresce la barba, che cos'e' (0 pelle, .25 mani, .5 denti, 1 occhio) */
function pelleM(V,u){const m=new T.MeshStandardMaterial({map:V.t,normalMap:V.tn,roughness:1,metalness:0});m.userData.u=u;m.customProgramCacheKey=()=>'vere_pelle';m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);
 s.vertexShader='attribute vec4 aoV;varying vec3 vAo,vRp;uniform vec3 sgu,ce[2];uniform vec4 gua;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
vAo=aoV.xyz;vRp=position;if(aoV.z>.9){vec3 c=ce[position.x>0.?0:1],d=position-c;float a=sgu.x,b=-sgu.y,ca=cos(a),sa=sin(a),cb=cos(b),sb=sin(b);d=vec3(d.x,d.y*cb-d.z*sb,d.y*sb+d.z*cb);d=vec3(d.x*ca+d.z*sa,d.y,-d.x*sa+d.z*ca);transformed=c+d;}
if(gua.x>.5&&aoV.z>.2&&aoV.z<.3)transformed+=normal*.0016;`);
 let f='varying vec3 vAo,vRp;uniform vec3 lucP,capC,pelC,guC;uniform vec4 gua,pel;uniform float bagno,rain,freddo;uniform sampler2D wT;float bg_;vec4 nn_;int cos_;\n'+s.fragmentShader;
 f=f.replace('#include <map_fragment>',`#include <map_fragment>
 nn_=texture2D(normalMap,vNormalMapUv);cos_=vAo.z>.9?2:vAo.z>.4?3:vAo.z>.15?1:0;bg_=max(bagno,rain*.8);
 {vec3 c=diffuseColor.rgb;float lu=dot(c,vec3(.30,.59,.11)),lp=dot(pelC,vec3(.30,.59,.11));vec4 w3=texture2D(wT,vMapUv*vec2(23.,15.4)),w4=texture2D(wT,vMapUv*vec2(61.,41.)+.37);
  if(cos_==0){ /* cuoio capelluto e barba prendono il colore dei capelli; pel: barba, capelli rasati */
   c=mix(c,capC*clamp(lu/max(lp,.001),.3,1.7),nn_.a*pel.y*.88);float b=vAo.y*pel.x,gr=smoothstep(.80-b*.85,1.12-b*.62,.45*w3.g+.80*w4.g+.10*w4.r);c=mix(c,mix(capC*.55,c*vec3(.55,.57,.62),.30),clamp(gr*.85+b*.30,0.,1.)*step(.004,b));
   /* freddo: via il sangue dalla faccia, labbra e contorno piu' spenti */
   float ro=clamp((c.r-c.g)/max(c.r,.01)*2.4-.75,0.,1.);c=mix(c,vec3(lu)*mix(vec3(.93,.98,1.06),vec3(.80,.86,1.02),ro),freddo*(.30+.45*ro));}
  else if(cos_==1&&gua.x>.5){c=guC*(.80+.40*w3.g);nn_.xy=mix(nn_.xy,vec2(.5),.45);nn_.z=.52;}
  else if(cos_==2){float o=smoothstep(.0,.55,vAo.x);c*=mix(.42,1.,o);c*=vec3(1.04,1.,.985);}
  else if(cos_==3)c*=.72;
  diffuseColor.rgb=c*(cos_<2?mix(1.,.90,bg_):1.);}`)
 .replace('#include <normal_fragment_maps>','if(cos_<2){vec3 mapN=vec3((nn_.xy*2.-1.)*(cos_==0?.80:1.),0.);mapN.y=-mapN.y;mapN.z=sqrt(max(.05,1.-dot(mapN.xy,mapN.xy)));normal=normalize(tbn*mapN);}')
 .replace('#include <roughnessmap_fragment>','float roughnessFactor=cos_==2?.07:cos_==3?.25:clamp(nn_.b+.05,.16,1.)*mix(1.,.62,bg_);')
 .replace('#include <opaque_fragment>',STANZA)
 .replace('#include <aomap_fragment>',`{float a=mix(.32,1.,smoothstep(.06,.85,vAo.x));reflectedLight.indirectDiffuse*=pow(vec3(a),vec3(.75,1.,1.1));reflectedLight.indirectSpecular*=a*a;reflectedLight.directDiffuse*=mix(.55,1.,a);reflectedLight.directSpecular*=a*(cos_<2?.80:1.);}`);
 s.fragmentShader=avvolge(f,'(cos_==2?vec3(.12):vec3(.36,.13,.075))')};return m}
/* capelli, ciglia, sopracciglia: cartoncini col pelo disegnato. aoV: quanto si muovono (capelli) o quale pelo e' (0 sopracciglia, 1 ciglia) */
function peliM(t,u,tipo,due){const ci=tipo==='ciglia',m=new T.MeshStandardMaterial({map:t,roughness:1,metalness:0,side:T.DoubleSide,transparent:ci,depthWrite:!ci});m.alphaTest=ci?.03:.40;const uu=m.userData.u={...u,sopC:{value:new T.Color(.08,.06,.045)},ciK:{value:.6},vento:s.vento};m.customProgramCacheKey=()=>'vere_peli'+tipo+(due?1:0);m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,uu);
 sh.vertexShader='attribute float aoV;varying float vAo;varying vec3 vRp;uniform vec4 vento;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvAo=aoV;vRp=position;'+(tipo==='ciglia'?'':'{float k=aoV*aoV*vento.w;transformed.x+=k*(.010*sin(vento.x+position.y*21.)+.005*sin(vento.x*2.3+position.z*40.));transformed.z+=k*.008*sin(vento.x*1.4+position.x*30.+position.y*13.);}')).replace('#include <shadowmap_vertex>',T.ShaderChunk.shadowmap_vertex.replace(/\.shadowNormalBias/g,'.shadowNormalBias*3.+.030'));
 let f='varying float vAo;varying vec3 vRp;uniform vec3 lucP,capC,sopC;uniform float bagno,rain,ciK;\n'+sh.fragmentShader;
 f=f.replace('#include <map_fragment>',`vec4 sx_=texture2D(map,vMapUv);diffuseColor=vec4(${tipo==='ciglia'?'mix(sopC*.62,vec3(.012,.010,.009),vAo)':'capC*sx_.r*2.*mix(1.,.55,max(bagno,rain*.7))'},sx_.a${ci?'*mix(.92,ciK,vAo)':''});`)
 .replace('#include <alphatest_fragment>',ci?'#include <alphatest_fragment>':'{vec2 tz=vMapUv*vec2(textureSize(map,0));float ml=max(0.,.5*log2(max(dot(dFdx(tz),dFdx(tz)),dot(dFdy(tz),dFdy(tz)))));diffuseColor.a=clamp(diffuseColor.a*(1.+ml*.55),0.,1.);if(diffuseColor.a<alphaTest)discard;diffuseColor.a=1.;}')
 .replace('#include <normal_fragment_begin>',T.ShaderChunk.normal_fragment_begin.replace('gl_FrontFacing ? 1.0 : - 1.0','1.0')).replace('#include <roughnessmap_fragment>',`float roughnessFactor=${tipo==='ciglia'?'.8':'mix(.56,.30,max(bagno,rain*.7))'};`)
 .replace('#include <opaque_fragment>',STANZA).replace('#include <aomap_fragment>',ci?'reflectedLight.indirectSpecular*=.0;reflectedLight.directSpecular*=.0;':'reflectedLight.indirectSpecular*=.55;reflectedLight.directSpecular*=.55*(.4+1.2*texture2D(map,vMapUv).r);');
 sh.fragmentShader=avvolge(f,'vec3(.45)')};return m}
/* stoffe: nel foglio R G B dicono quale tinta (A, B, C; tutte = nastro rifrangente, nessuna = grigio), la trasparenza e' il chiaroscuro. Il nastro rimanda i fari indietro verso chi guarda */
function vesteM(a,u,tin=[]){const m=new T.MeshStandardMaterial({map:a.t,normalMap:a.tn,roughness:1,metalness:0,side:a.J.due?T.DoubleSide:T.FrontSide}),uu=m.userData.u={...u,tin:{value:[0,1,2].map(i=>new T.Color(tin[i]||'#5a6268'))},lustro:{value:0},...LGT};m.customProgramCacheKey=()=>'vere_veste'+(a.J.due?2:1);m.onBeforeCompile=s=>{Object.assign(s.uniforms,uu);
 s.vertexShader='attribute float aoV;varying float vAo;varying vec3 vRp,vWp;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvAo=aoV;vRp=position;').replace('#include <project_vertex>','#include <project_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;');
 let f='varying float vAo;varying vec3 vRp,vWp;uniform vec3 lucP,tin[3];uniform float bagno,rain,lustro;uniform sampler2D wT;float bg_,rf_;vec4 nn_;\n'+LIGHTS+'\n'+s.fragmentShader;
 f=f.replace('#include <map_fragment>',`#include <map_fragment>
 bg_=max(bagno,rain*.8);nn_=texture2D(normalMap,vNormalMapUv);{vec3 z=diffuseColor.rgb;float su=z.r+z.g+z.b,k=pow(diffuseColor.a,2.2),ne=clamp(1.-su,0.,1.);rf_=clamp((su-1.3)/1.3,0.,1.);z/=max(su,1.);vec4 w3=texture2D(wT,vRp.xy*3.1+vRp.z*2.3);
  vec3 c=(tin[0]*z.r+tin[1]*z.g+tin[2]*z.b)*k*4.595+vec3(k)*ne;c=mix(c,vec3(.80,.84,.83)*(.35+k),rf_);c*=.90+.20*w3.r;diffuseColor=vec4(c*mix(1.,.62,bg_*(1.-rf_)),1.);}`)
 .replace('#include <normal_fragment_maps>','{vec3 mapN=vec3(nn_.xy*2.-1.,0.);mapN.z=sqrt(max(.05,1.-dot(mapN.xy,mapN.xy)));normal=normalize(tbn*mapN);}')
 .replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(mix(nn_.b,.36,lustro),.12,1.)*mix(1.,.48,bg_);')
 .replace('#include <opaque_fragment>','if(rf_>.02){vec3 V_=normalize(cameraPosition-vWp),L_;for(int i=0;i<3;i++){vec3 q=lampAt(i,vWp,L_);outgoingLight+=q*rf_*pow(max(dot(L_,V_),0.),10.)*1.6;}}\n'+STANZA)
 .replace('#include <aomap_fragment>','{float a=mix(.26,1.,vAo);reflectedLight.indirectDiffuse*=a;reflectedLight.indirectSpecular*=a*a;reflectedLight.directDiffuse*=mix(.55,1.,a);reflectedLight.directSpecular*=a;}');s.fragmentShader=f};return m}
s.vento={value:new T.Vector4(0,0,0,.25)};
/* la luce del posto dove sta una persona (cabina, coperta, stanza): L figure o persone, c colore, k forza */
s.luce=(L,c,k=1)=>{for(const q of L){const u=(q?.P||q)?.u;if(u)u.lucP.value.copy(c).multiplyScalar(k)}};
/* luci di coperta dei mezzi, accese dall'imbrunire: quanto valgono adesso */
s.coperta=()=>modo==='uscita'||modo==='esito'?lightK*({day:0,dusk:.55,night:1,sunset:.12}[S.tod]||0)*clamp(1.5/pal.exp,.05,1.1):0;
G.ogni.push(dt=>{const v=s.vento.value;v.x+=dt*(2.2+cur*5);v.w=.25+.75*cur});
/* carica quello che manca: volti (u1..d5), tagli di capelli, abiti (tuta_u ...) */
const serve=(L,fine)=>Promise.all([base(),...L.map(n=>/^[ud]\d$/.test(n)?volto(n,fine).then(()=>{const c=D.t[n].J.cap;return c&&fine!==2?capelli(c):0}):/_[ud]$/.test(n)?abito(n):capelli(n))]);
/* ── una persona ── */
const LV=[3.2,16];
function fai(o){const V=D.t[o.v],B=D.base[V.se],u=comuni(),d=V.se==='d',geo={at:V.at,I:[],gr:{pelle:[0,0]},gi:B.gi},P=new Persona({d,geo,mat:pelleM(V,u),vicino:1});P.vera=1;P.o=o;P.parti=[];P.viso={ride:0,palpebre:0,bocca:0,pena:0,sforzo:0};P.u=u;
 const metti=(m,g,nome,om)=>{m.geometry=g[0];m.userData.g=g;m.userData.l=[g[0],g[2]];m.userData.k=m.userData.o=0;m.userData.pe=P;m.name=nome;P.parti.push(m);DUE.push(m);if(om===0)m.castShadow=false;return m};
 const aggiungi=(g,mat,nome,om)=>{const m=new T.SkinnedMesh(g[0],mat);m.bind(P.m.skeleton,P.m.bindMatrix);m.frustumCulled=false;m.castShadow=m.receiveShadow=true;m.layers.enable(1);P.g.add(m);return metti(m,g,nome,om)};
 P.m.geometry.dispose();metti(P.m,V.geo,'pelle');P.vivi=[P.m];const ci=aggiungi(V.ci.geo,peliM(D.base.ci,u,'ciglia'),'ciglia',0);ci.material.userData.u.sopC.value.setRGB(...V.J.csop);ci.material.userData.u.ciK.value=d?.85:.42;ci.renderOrder=2;P.vivi.push(ci);for(const m of P.vivi)m.morphTargetInfluences=[0,0,0,0,0];
 u.ce.value[0].set(...V.J.occhi[0]);u.ce.value[1].set(...V.J.occhi[1]);u.pelC.value.copy(V.pel);u.gua.value.x=o.guanti?1:0;if(o.guC)u.guC.value.set(o.guC);u.pel.value.x=o.barba||0;P.colore=c=>u.capC.value.set(c);P.colore(o.ccap||V.J.ccap);
 P.capo=n=>{P.pc&&(P.pc.removeFromParent(),DUE.splice(DUE.indexOf(P.pc),1),P.parti.splice(P.parti.indexOf(P.pc),1),P.pc=null);const c=n&&D.c[n];if(c)P.pc=aggiungi(c.geo,peliM(c.t,u,'capelli',c.due),'capelli',o.omC)};P.capo(o.cap===undefined?null:o.cap);
 if(o.ab&&D.a[o.ab]){const a=D.a[o.ab];P.pa_=aggiungi(a.geo,vesteM(a,u,o.tin),'vesti')}
 P.quanto=()=>{const e=P.g.matrixWorld.elements,c=camera.position,dd=Math.hypot(e[12]-c.x,e[13]-c.y,e[14]-c.z)*Math.tan(camera.fov*.00873)*2.14,k0=P.lv_??0,k=o.lod??(dd>LV[1]+(k0>1?-1.2:0)?2:dd>LV[0]+(k0>0?-.5:0)?1:0),om=dd>8?1:0,v=k>1||dd>(P.v_?3.5:4.1)?1:0;if(k!==P.lv_){P.lv_=k;for(const q of P.parti){q.userData.l[0]=q.userData.g[k];if(q.name==='ciglia')q.visible=k<2}}if(om!==P.om_){P.om_=om;for(const q of P.parti)q.userData.o=om}if(v!==P.v_||om!==P.ov_){P.v_=v;P.ov_=om;for(const q of P.addosso||[]){q.userData.k=v;q.userData.o=v||om}}};
 /* il viso: battito, sguardo e smorfie scorrono insieme alla posa */
 const occ=P.occhi;P.occhi=function(){if(!P.guidato)occ.call(P);const v=P.viso,b=Math.max(v.palpebre,u.sgu.value.z-.12,0)/.88;for(const m of P.vivi){const i=m.morphTargetInfluences;i[0]=v.ride;i[1]=Math.min(1,b);i[2]=v.bocca;i[3]=v.pena;i[4]=v.sforzo}};
 Object.defineProperty(P,'ombra',{set(v){for(const q of P.parti)if(q.name!=='ciglia')q.castShadow=v}});
 P.butta=()=>{const L=new Set([...P.parti,...(P.addosso||[])]);for(let i=DUE.length;i--;)if(L.has(DUE[i]))DUE.splice(i,1);P.g.removeFromParent();for(const q of P.parti)q.material.dispose();for(const q of P.addosso||[]){for(const g of q.userData.l||[q.geometry]){for(const a in g.attributes)g.deleteAttribute(a);g.dispose()}}P.m.skeleton.dispose()};
 return P}
return Object.assign(s,{base,volto,capelli,abito,fai,serve,vesteM,MORFI,comuni,avvolge,STANZA})})();
G.dev={...G.dev,VERE};
