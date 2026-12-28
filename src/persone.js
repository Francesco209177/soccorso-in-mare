const eI=new T.Euler();
/* Pezzi e persone con due livelli di dettaglio: nel riflesso sull'acqua si disegna sempre quello leggero, nelle ombre quando si e' lontani, nel quadro secondo la distanza.
   mesh.userData: l [pieno, leggero], k livello nel quadro, o livello nelle ombre. present() chiama G.due(1) per le ombre, (2) per il riflesso, (0) per il quadro */
const DUE=[];G.due=n=>{if(n===1)for(const q of DUE)q.userData.pe?.quanto();for(const q of DUE){const u=q.userData,g=u.l[n===2?1:n?u.o??u.k??0:u.k??0];if(q.geometry!==g)q.geometry=g}};

/* ───────── Persone: corpi veri vestiti da pescatori (persone.json, src/persone.py), scheletro, pose con cinematica inversa ───────── */
let GENTE=null,genteP=null;
const loadGente=()=>genteP??=(async()=>{const r=await fetch('persone.json');if(!r.ok)throw Error('persone.json '+r.status);const J=await r.json(),o={J,B:Object.fromEntries(J.ossa.map((b,i)=>[b,i]))};
 for(const k of['uomo','donna','uomo_l','donna_l']){const d=J[k],[P,Q,C,b,w,I,U,V]=await Promise.all([unpack(d.p,1/65535),unpack(d.q,1),unpack(d.c),unpack(d.b),unpack(d.w),unpack(d.i),unpack(d.u),unpack(d.v)]),n=P.length/3,q=new Int8Array(n*4);for(let i=0;i<n;i++)for(let j=0;j<3;j++){P[i*3+j]=d.lo[j]+(d.hi[j]-d.lo[j])*P[i*3+j];q[i*4+j]=Q[i*3+j]}
  if(k.endsWith('_l'))for(let i=0;i<n;i++)if(C[i*4+3]===4&&!V[i*4+2])V[i*4+3]=100; // la barba dei modelli leggeri era trasparente
  o[k]={at:{position:new T.BufferAttribute(P,3),normal:new T.BufferAttribute(q,4,true),tin:new T.BufferAttribute(new Uint8Array(C),4,true),skinIndex:new T.BufferAttribute(new Uint8Array(b),4),skinWeight:new T.BufferAttribute(new Uint8Array(w),4,true),uvp:new T.BufferAttribute(new Uint16Array(U),2,true),vis:new T.BufferAttribute(new Int8Array(V),4,true)},I,gr:d.gruppi,gi:Object.fromEntries(Object.entries(d.giunti).map(([a,b])=>[a,V3(...b)]))}}
 await loadPelle().catch(e=>console.warn('pelle',e));GENTE=o})();
/* Pelle vera: colore (radice del moltiplicatore/2) e rilievo a quattro fasce grigie (pendenza u, pendenza v, ruvidita', peli o ascissa del dito): src/pelle.py. Tre isole affiancate: mano, volto uomo, volto donna; nel rilievo, sopra, la striscia delle pieghe dei vestiti */
const PELLE={c:{value:null},n:{value:null}};
{const u=(a,w)=>{const t=new T.DataTexture(new Uint8Array(a),1,1);t.needsUpdate=true;return t};PELLE.c.value=u([180,180,180,255]);PELLE.n.value=u([128,128,133,0])}
const loadPelle=async()=>{const im=async f=>{const r=await fetch(f);if(!r.ok)throw Error(f+' '+r.status);return createImageBitmap(await r.blob(),{colorSpaceConversion:'none',premultiplyAlpha:'none'})},[a,b]=await Promise.all([im('pelle_c.webp'),im('pelle_n.webp')]),W=mobile?1536:3072,H=W/3,Hn=W/2;
 const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';g.drawImage(a,0,0,W,H);const A=g.getImageData(0,0,W,H).data,N=new Uint8Array(W*Hn*4),C=new Uint8Array(W*H*4);
 for(let y=0;y<H;y++){const o=(H-1-y)*W*4;C.set(A.subarray(y*W*4,(y+1)*W*4),o)}
 c.height=Hn;g.imageSmoothingQuality='high';for(let k=0;k<4;k++){g.drawImage(b,0,k*b.height/4,b.width,b.height/4,0,0,W,Hn);const D=g.getImageData(0,0,W,Hn).data;for(let y=0;y<Hn;y++){let i=y*W*4,o=(Hn-1-y)*W*4+k;for(let x=0;x<W;x++,i+=4,o+=4)N[o]=D[i]}}
 a.close?.();b.close?.();c.width=c.height=0;for(const[k,d,h]of[['c',C,H],['n',N,Hn]]){const t=new T.DataTexture(d,W,h);t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.anisotropy=mobile?2:4;t.needsUpdate=true;PELLE[k].value=t}};
/* Colori per materiale: pelle mani occhi capelli barba berretto maglia calzoni stivali giubbotto strisce cinghie */
const TIN=['pelle','mano','occhio','capelli','barba','berretto','maglia','calzoni','stivali','giubbotto','strisce','cinghie'],
 TINTE={pelle:'#c08c6c',occhio:'#ffffff',capelli:'#3a2a1e',barba:'#8d877d',berretto:'#1d2b44',maglia:'#22324c',calzoni:'#ad5a10',stivali:'#1d2822',giubbotto:'#c8420a',strisce:'#9ea39f',cinghie:'#17191b'};
const MANOV=`/* la mano negli occhi del capitano: vene, pieghe e nocche piu' marcate, pelle cotta dal sole a chiazze, peli sul dorso, unghie lucide. m in metri sull'isola del foglio */
float gM;void manoVera(vec2 u,inout vec3 sk,vec4 tn){vec2 is=vec2(fract(u.x*3.),u.y),m=is*.31;bool pm=is.x>.46&&is.y<.58,po=is.x<.52&&is.y<.33;float fw=max(length(dFdx(m)),length(dFdy(m)));
 vec3 b=textureLod(tPc,u,6.).rgb;b=b*b*2.;float un=smoothstep(.40,.30,tn.z);sk=max(b+(sk-b)*mix(pm?1.35:2.1,1.2,un),vec3(.04));vec3 a=vec3(texture2D(wT,m*5.3+.13).r,texture2D(wT,m*17.+.41).g,texture2D(wT,m*61.).b);
 float so=pm?0.:1.;sk*=mix(vec3(1.10,.93,.88),vec3(.97,.83,.72),so*(1.-un));sk*=1.+(a.x-.5)*.34+(a.y-.5)*.20;sk=mix(sk,sk*vec3(1.10,.80,.76),smoothstep(.46,.82,a.y)*.26*(1.-un));
 /* polpastrelli e nocche piu' rossi dove preme il sangue */
 sk*=mix(vec3(1.),vec3(1.06,.90,.88),pm?.55:0.);
 sk=mix(vec3(dot(sk,vec3(.30,.52,.18))),sk,.78)*1.06;
 /* macchie di sole */
 {vec2 c=floor(m/.0075),f=fract(m/.0075)-.5;float r=gh1(c+3.),q=length(f-(vec2(gh1(c+7.),gh1(c+9.))-.5)*.6)*.0075;sk*=mix(vec3(1.),vec3(.70,.56,.46),so*(1.-un)*step(.66,r)*smoothstep(.0013,.0004,q)*.55);}
 gS*=mix(pm?1.7:2.2,1.,un);gR=mix(mix(.44,.62,a.z)+(tn.z-.52)*.6,.15,un);sk=mix(sk,vec3(.92,.70,.62)*(.80+.35*smoothstep(.2,.8,a.x)),un*.55);gM=(a.z-.5)*.00030+(a.y-.5)*.00035;
 /* peli del dorso e del polso: corti, inclinati verso il mignolo, radi sulle dita */
 if(so>.5&&un<.2){float h=0.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 g=vec2(.0030,.0046),c=floor(m/g)+vec2(x,y);float r=gh1(c+21.);if(r>(po?.86:.62))continue;vec2 o=(c+vec2(gh1(c+31.),gh1(c+37.)))*g,d=normalize(vec2(.55+.5*(r-.4),-1.));float l=.0034+.0040*gh1(c+43.),t=clamp(dot(m-o,d),0.,l);vec2 p=o+d*t+vec2(1.,.5)*t*t*18.*(r-.3);float w=.00010*(1.-t/l*.7);h=max(h,smoothstep(w+fw*.75,max(w-fw*.75,0.),length(m-p))*min(1.,2.6*w/max(fw,.00004)+.12));}
  sk=mix(sk,sk*vec3(.26,.20,.17),h*.72);}}
`;
/* gu guanto: 0 mano nuda, 1 gomma, 2 mezze dita. ru forza delle rughe, isp barba di due giorni, cop berretto in testa, iri colore dell'iride */
function genteM(col={},env=1,cerata=0,{gu=0,guC='#23272a',ru=1,isp=.45,cop=0,iri='#5d3d22',oc=null,equ=null,fil='#dd4a0d'}={}){const c={...TINTE,...col};c.mano??=c.pelle;const u={pal:{value:TIN.map(k=>new T.Color(c[k]))},wT:{value:wearT.texture},bagno:{value:0},cerata:{value:cerata},rain:SKU.rain,tPc:PELLE.c,tPn:PELLE.n,gua:{value:new T.Vector4(gu,gu===1?.0021:gu===2?.0012:0,.50,0)},guC:{value:new T.Color(guC)},pel:{value:new T.Vector4(ru,isp,cop,0)},oc:{value:(oc||V3(.0329,1.5737,.1218)).clone()},sgu:{value:new T.Vector3(0,0,0)},iri:{value:new T.Color(iri)},equ:{value:new T.Vector4(...(equ||[0,0,0,0]))},fil:{value:new T.Color(fil)}},m=new T.MeshStandardMaterial({roughness:.8,envMapIntensity:env});m.userData.u=u;
 m.customProgramCacheKey=()=>'gente8';u.lucP={value:new T.Color(0,0,0)};/* luce della stanza per chi sta al chiuso */m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);
  s.vertexShader='attribute vec4 tin,vis;attribute vec2 uvp;varying vec3 vTi,vRp;varying vec4 vUh;flat varying float vMt;uniform vec3 oc,sgu;uniform vec4 gua,equ;uniform highp sampler2D tPn;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
vTi=tin.rgb*tin.rgb*1.6;vMt=floor(tin.a*255.+.5);vRp=position;vUh=vec4(uvp,vis.zw);
if(vMt<.5&&vis.x!=0.){vec3 oq=vec3(sign(position.x)*oc.x,oc.yz),od=position-oq;float oa=vis.x*1.047*sgu.z,os=sin(oa),ok=cos(oa);transformed=oq+vec3(od.x,od.y*ok-od.z*os,od.y*os+od.z*ok)*(1.+.035*abs(vis.x)*sgu.z);}
if(vMt==7.&&equ.z>0.){float yl=position.y,sb=smoothstep(.13,.185,yl)*smoothstep(.34,.20,yl),gi=smoothstep(.40,.46,yl)*smoothstep(.56,.49,yl);transformed+=normal*equ.z*((.0085+.0030*sin(yl*61.+position.x*18.)*smoothstep(.95,.7,yl))*smoothstep(1.04,.90,yl)+.014*sb+.0040*gi*sin(yl*150.+position.z*20.));}
if(vMt==6.&&equ.z>0.&&abs(position.x)>.2)transformed+=normal*equ.z*(.0055+.0028*sin(position.y*88.+position.z*26.)*smoothstep(.0,.05,abs(position.x)-.24));
/* sotto il giubbotto il corpo rientra di un dito: nelle torsioni non buca piu' la stoffa. Verso l'ascella si ferma prima: la' il busto tocca la manica e i due si accavallerebbero */if((vMt==6.||vMt==7.)&&equ.w>0.){float yg=position.y-oc.y+1.5737,xg=mix(.185,.128,smoothstep(1.13,1.21,yg));transformed-=normal*equ.w*smoothstep(1.00,1.06,yg)*smoothstep(1.335,1.285,yg)*smoothstep(xg,xg-.035,abs(position.x));}
if(vMt==0.&&equ.x>.5)transformed+=normal*.0022*step(1.,length(vec2(position.x/.066,(position.y-oc.y+.034)/.084))+step(position.z,.045)*9.);
if(vMt==1.&&gua.x>.5)transformed+=normal*gua.y*(gua.x>1.5?smoothstep(gua.z+.012,gua.z-.012,textureLod(tPn,uvp*vec2(1.,.66667),1.).a):1.);`);
  s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','outgoingLight+=diffuseColor.rgb*lucP*(.62+.38*dot(normal,(viewMatrix*vec4(0.,1.,0.,0.)).xyz));\n#include <opaque_fragment>');s.fragmentShader='varying vec3 vTi,vRp;varying vec4 vUh;flat varying float vMt;uniform vec3 pal[12],oc,sgu,guC,iri,fil;uniform vec3 lucP;uniform vec4 gua,pel,equ;uniform sampler2D wT,tPc,tPn;uniform float bagno,rain,cerata;float gH,gB=0.;vec2 gS;float gR;\nfloat gh1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}\n'+MANOV+s.fragmentShader.replace('#include <color_fragment>',`int mi=int(vMt),mo=mi;if(mi==7&&equ.y>.5&&vRp.y<.165)discard;
   /* sottocasco: copre tutto fuorche' l'ovale del viso */
   float so_=equ.x>.5&&(mi==0||mi==4)?(vRp.z<.045?9.:length(vec2(vRp.x/.066,(vRp.y-oc.y+.034)/.084))):0.;if(mi==4&&so_>1.02)discard;bool sot=mi==0&&so_>1.;
   vec3 pc=pal[mi];if(mi==6&&cerata>.5)mi=7;float pd=length(vViewPosition),vi=smoothstep(9.,2.,pd);vec4 w1=texture2D(wT,vRp.xy*2.3+vRp.z*1.7),w2=texture2D(wT,vRp.xy*9.+vRp.z*7.);gH=0.;gS=vec2(0.);gR=.55;
   vec2 dU=dFdx(vUh.xy),dV=dFdy(vUh.xy);vec3 dX=dFdx(vRp),dY=dFdy(vRp);const vec2 kP=vec2(1.,.66667),kV=vec2(1.,.33333);
   if((mi==0||mi==3)&&pel.z>.5&&vRp.y>oc.y+.066)discard;
   if(mi==6||mi==7){vec4 tv=textureGrad(tPn,vUh.xy*kV+vec2(0.,.66667),dU*kV,dV*kV);gS=(tv.xy-.5)*2.8;pc*=clamp(.42+1.16*tv.z,.45,1.25);}
   if(mi==6&&abs(vRp.x)>.2){ /* maglia rasata: colonne di punti a V lungo la manica, 88 attorno al braccio */
    vec2 am=vec2(abs(vRp.x)-.2952,vRp.y-1.0802),ad=normalize(vec2(.0784,-.1991));if(am.y>0.)ad=normalize(vec2(.1013,-.2585));float lu=dot(am,ad),an=atan(vRp.z+.0034-max(lu,0.)*.307,dot(am,vec2(-ad.y,ad.x))),cu=an*14.0056,cv=lu/.0034,fc=1.-smoothstep(.35,.95,max(fwidth(cv),length(vec2(dFdx(vRp.z),dFdy(vRp.z)))/.0032)),qx=fract(cu),me=abs(qx*2.-1.),lg=1.-pow(abs(fract(qx*2.)*2.-1.),2.),pu=.5+.5*sin(6.2832*(cv+me*.85));
    float hk=lg*(.45+.55*pu);gH=hk*.00062*fc*vi;
    /* da vicino e' il maglione del capitano: coste larghe con le maglie a V, polsino a coste fitte */
    if(pel.w>.5){float po=smoothstep(.168,.176,lu),n1=fract(an*4.9338),n2=fract(an*9.2312),c1=abs(n1-.5)*2.,c2=abs(n2-.5)*2.,h1=clamp(1.-pow(c1,2.2),0.,1.)*(.76+.24*cos((lu/.0058+c1*.55)*6.2832)),h2=clamp(1.-pow(c2,2.),0.,1.)*(.86+.14*cos((lu/.0040+c2*.5)*6.2832)),fp=1.-smoothstep(.30,.80,fwidth(lu/.0045)),k=mix(mix(clamp(1.-pow(c1,2.2),0.,1.)*.76,h1,fp),mix(clamp(1.-pow(c2,2.),0.,1.)*.86,h2,fp),po);hk=k;gH=(k*mix(.0021,.0012,po)+(w2.r-.5)*.0004)*vi-.0022*smoothstep(.004,.0,abs(lu-.172));pc*=(.50+.62*k)*(1.+(w1.r-.5)*.34)*mix(1.,.90,po);}
    else pc*=mix(.90,.66+.44*hk,fc*vi)+(w1.r-.5)*.26;}
   else if(mi==6){float a=atan(vRp.x,vRp.z+.02)*110.,b=vRp.y*520.,f=vi*(1.-smoothstep(.5,1.5,max(fwidth(a),fwidth(b)))),r=sin(a);gH=(r*.6+r*sin(b)*.4)*.0009*f;pc*=1.-.14*f*(.5-.5*r)+(w1.r-.5)*.30;}
   else if(mi==7||mi==9){gH=(w1.r*.6+w2.g*.12)*.006*vi*mix(.22,1.,smoothstep(.5,1.8,pd));pc*=.86+.28*w1.r;pc=mix(pc,pc*vec3(.52,.47,.42),smoothstep(.58,.85,w1.g)*.5*smoothstep(1.,.2,vRp.y));}
   else if(mi==3||mi==4){ /* peli: colonne lungo il verso del pelo, ogni guscio ne lascia passare meno; da lontano le colonne si allargano e restano ferme */
    vec3 hd=normalize(vRp-vec3(0.,oc.y+.005,.045));bool su=mi==3&&hd.y>.70+.05*sin(vRp.x*330.)+.04*sin(vRp.z*270.);float a=su?vRp.x+vRp.z*.10:mi==3?atan(vRp.x,vRp.z-.045)*.085:atan(vRp.x,vRp.z-.03)*.10+vRp.x*.15,l=su?vRp.z:vRp.y+(mi==3?vRp.z*.6:0.),fp=max(length(dX),length(dY)),k=exp2(max(0.,ceil(log2(fp/.00055))));
    vec2 q=vec2((a+sin(l*70.+a*40.)*.0016)/(.00085*k),0.);float ci=floor(q.x),r1=gh1(vec2(ci,7.)),r2=gh1(vec2(ci,floor(l/(.021*k)+r1*9.)+3.));float dq=abs(fract(q.x)-.5-(r1-.5)*.35)*2.,h=vUh.z,de=vUh.w;
    if(h>.01){if(r2>1.18-h*.72||dq>1.05-h*.55||de<h*.42+r2*.18)discard;if(mi==3&&abs(vRp.x)>.066&&length(vec2((vRp.z-.036)/.018,(vRp.y-oc.y+.008)/.034))<1.)discard;if(pel.z>.5&&mi==3&&(vRp.z>.045||vRp.y>oc.y+.012+clamp((vRp.z-.164)*.32,-.055,0.)))discard;}else if(de<r2*.30)discard;
    pc*=(.62+.62*r2)*mix(.72,1.12,h)*(1.-.35*dq*dq);gH=0.;gS=vec2((fract(q.x)-.5)*.9,0.)*smoothstep(4.,1.,pd);gR=.62;}
   else if(mi==5){float a=atan(vRp.x,vRp.z-.02)*96.,f=vi*(1.-smoothstep(.5,1.5,fwidth(a))),r=sin(a);gH=r*.0013*f;pc*=1.-.22*f*(.5-.5*r)+(w1.r-.5)*.25;}
   else if(mi<2){vec4 tc=textureGrad(tPc,vUh.xy,dU,dV),tn=textureGrad(tPn,vUh.xy*kP,dU*kP,dV*kP);vec3 sk=tc.rgb*tc.rgb*2.;float fz=mi==0?pel.x:1.;gS=(tn.xy-.5)*2.8*fz;gR=tn.z+.05;sk=mix(vec3(dot(sk,vec3(.333))),sk,1.1);
    if(mi==1&&pel.w>.5&&gua.x<.5)manoVera(vUh.xy,sk,tn);
    pc*=sk*(.95+.10*w1.g);gH=(mi==1&&pel.w>.5?gM:w2.g*.00012)*vi;
    if(mi==0){float so=step(oc.y-.018,vRp.y);pc=mix(pc,mix(pal[4]*.55,pal[3]*.62,so),tn.w*mix(pel.y,.93,so));}
    else if(gua.x>.5){float E=tn.w,o=gua.x<1.5?1.:smoothstep(gua.z+.004,gua.z-.004,E);vec2 q=vec2(fract(vUh.x*3.),vUh.y);bool pm=q.x>.46&&q.y<.58;vec4 w3=texture2D(wT,vUh.xy*vec2(13.,4.6));
     if(gua.x<1.5){vec3 gc=pc=pal[1]*(.84+.26*w1.r)*(pm?.80:1.);gc=mix(gc,gc*vec3(.45,.42,.38),smoothstep(.55,.9,w2.g)*.35);pc=gc;gS*=.42;gH=((w3.r-.5)*.0016+(w2.r-.5)*.0006)*vi*(pm?1.6:.8);gR=pm?.66:.42;}
     else if(o>0.){float cu=smoothstep(gua.z-.035,gua.z-.030,E),pu=smoothstep(.0012,.0004,abs(E-gua.z+.045))*step(.35,fract((q.x+q.y)*90.));vec2 tr=q*vec2(420.,420.);float tx_=sin(tr.x+tr.y)*sin(tr.x-tr.y),fv=smoothstep(1.2,.4,fwidth(tr.x));vec3 gc=pm?guC*vec3(1.35,1.18,.98)*(.8+.4*w3.r):guC*(.82+.3*w1.r+.10*tx_*fv);gc*=mix(1.,.62,cu);gc=mix(gc,vec3(.34,.30,.22),pu*.8);pc=mix(pc,gc,o);gS=mix(gS,gS*.38,o);gH=mix(gH,((pm?(w3.r-.5)*.0012:tx_*.00012*fv)+(w2.r-.5)*.0004)*vi,o);gR=mix(gR,pm?.62:.88,o);pc*=1.-.45*smoothstep(gua.z+.03,gua.z+.002,E)*(1.-o);}}}
   else if(mi==2){ /* occhio: iride a raggiera, limbo scuro, vene agli angoli, ombra della palpebra */
    float si=sign(vRp.x);vec3 d=(vRp-vec3(si*oc.x,oc.yz))/.0119,g=normalize(vec3(sgu.xy,1.));float dz=dot(d,g);vec3 e=d-g*dz;float r=length(e)*(dz>0.?1.:9.),an=atan(e.y,e.x);float fi=.5+.5*sin(an*31.+sin(an*7.)*3.),f2=.5+.5*sin(an*83.+r*14.);
    vec3 scl=vec3(.70,.655,.615)*(1.-.30*smoothstep(.55,1.,abs(d.x)));scl=mix(scl,vec3(.62,.22,.17),smoothstep(.45,1.05,abs(d.x))*(.18+.35*smoothstep(.80,.97,sin(d.y*26.+sin(d.x*14.)*2.2))));
    vec3 ir=iri*(.55+.75*fi*f2+.55*smoothstep(.30,.17,r)*fi);ir=mix(ir,iri*vec3(1.6,1.25,.7),smoothstep(.27,.19,r)*.45);ir*=1.-.80*smoothstep(.40,.50,r);float aa=max(fwidth(r),.004);pc=mix(ir,scl,smoothstep(.49-aa,.52+aa,r));pc=mix(vec3(.004),pc,smoothstep(.170-aa,.185+aa,r));
    pc*=mix(.30,1.,smoothstep(.62,.18,d.y+.95*sgu.z))*smoothstep(-1.1,-.4,d.y);}
   else if(mi==8)pc*=.8+.4*w1.r;
   if(sot){pc=vec3(.0135,.0155,.0175)*(.75+.5*w1.r);gS=vec2(0.);gH=((w2.g-.5)*.0006+.0009*smoothstep(.10,.0,abs(so_-1.06)))*vi;gR=.88;pc=mix(pc,vec3(.05,.055,.06),smoothstep(.035,.0,abs(so_-1.10))*vi*.8);}
   /* tuta da lavoro: filetto colorato sul fianco, bande rifrangenti su stinchi, avambracci e braccia, rinforzi scuri a ginocchia e gomiti, polsini di neoprene */
   if(equ.z>0.&&(mo==6||mo==7)){float ax=abs(vRp.x),ban=0.,rin=0.,fia=0.,bo=0.;
    if(mo==7){float y=vRp.y,cx=y>.70?mix(.104,.070,smoothstep(.70,.92,y)):mix(.160,.104,smoothstep(.16,.70,y)),cz=mix(-.040,.015,smoothstep(.25,.75,y)),an=atan(vRp.z-cz,ax-cx),d1=min(abs(y-.262),abs(y-.316));ban=smoothstep(.0135,.0127,d1);bo=smoothstep(.0170,.0162,d1)-ban;fia=smoothstep(.255,.240,abs(an))*step(.16,y)*step(y,.96);
     float k=smoothstep(.0,.008,min(y-.405,.575-y))*smoothstep(.35,.42,an)*smoothstep(2.75,2.68,an);rin=k;pc=mix(pc,pc*vec3(1.9)+.02,(smoothstep(.0,.004,min(y-.405,.575-y))-k)*step(.4,an)*step(an,2.7)*.35*vi);}
    else if(ax>.2){vec2 am=vec2(ax-.2952,vRp.y-1.0802),ad=am.y>0.?vec2(.3649,-.9311):vec2(.3664,-.9305);float lu=dot(am,ad),d1=min(abs(lu-.082),abs(lu+.128));ban=smoothstep(.0135,.0127,d1);bo=smoothstep(.0170,.0162,d1)-ban;rin=max(smoothstep(.168,.172,lu),smoothstep(.052,.044,abs(lu))*smoothstep(.0,-.012,vRp.z+.012));}
    else{float yc=vRp.y-oc.y,yb=yc-.034*smoothstep(.030,.095,ax),co=smoothstep(-.1515,-.1500,yb),cu=smoothstep(.0014,.0,abs(yb+.1512)),av=step(.03,vRp.z),zi=smoothstep(.0098,.0086,ax)*av,dn=smoothstep(.0031,.0022,ax)*av;
     /* collo di neoprene a coste con la cucitura, e la cerniera stagna davanti: due lembi e i dentini */
     pc=mix(pc,vec3(.021,.025,.028)*(.75+.5*w1.r+.22*vi*sin(yc*2500.)),co);pc=mix(pc,vec3(.10,.11,.11),cu*.5*vi);pc=mix(pc,vec3(.017,.020,.022),zi*.94);pc=mix(pc,vec3(.30,.31,.30)*(.5+.5*step(-.2,sin(yc*2100.))),dn*vi*.9);
     gH=mix(gH,.0004*sin(yc*2500.)*vi,co*(1.-zi))+(.0016*zi-.0010*dn+.0008*co*(1.-zi))*vi;}
    float te=.5+.5*sin(vRp.y*2100.)*sin((vRp.x+vRp.z)*2100.);pc=mix(pc,fil*(.8+.4*w1.r),fia*(1.-ban));pc=mix(pc,vec3(.022,.026,.029)*(.7+.6*w1.r+.25*te*vi),rin*(1.-ban)*.975);pc=mix(pc,vec3(.30,.32,.02),bo*.0);pc=mix(pc,vec3(.70,.74,.72)*(.92+.12*te*vi),ban);gB=ban;gH*=1.-ban;}
   diffuseColor.rgb=pc*vTi*(1.-.28*max(bagno,rain*.6)*step(3.,vMt));if(mi<2)diffuseColor.rgb*=mix(vec3(1.10,.97,.94),vec3(1.),smoothstep(.2,.75,vTi.g));`)
  .replace('#include <roughnessmap_fragment>',`float bg=max(bagno,rain*.8),roughnessFactor=mi==2?.08:mi<2?mix(gR,gR*.55,bg):mi==6||mi==5?mix(.95,.62,bg):mi==7||mi==9?mix(.55,.24,bg):mi==8?.34:mi==10?.35:mi<5?mix(gR,.30,bg):.6;roughnessFactor=mix(roughnessFactor,.30,gB);`)
  .replace('#include <normal_fragment_maps>',`{vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition),r1=cross(Y,normal),r2=cross(normal,X);
   if(mi<2||mi==6||mi==7){vec2 sq=mi<2?vec2(3.,1.):vec2(8.,1.1111);vec3 tu=(r1*dU.x+r2*dV.x)*sq.x,tv=(r1*dU.y+r2*dV.y)*sq.y;float dm=max(dot(tu,tu),dot(tv,tv));if(dm>0.){float k=inversesqrt(dm);normal=normalize(normal+(tu*gS.x+tv*gS.y)*k);}r1=cross(Y,normal);r2=cross(normal,X);}
   else if((mi==3||mi==4)&&abs(gS.x)>0.){vec3 ax=normalize(cross(normal,vec3(0.,1.,0.)));normal=normalize(normal+ax*gS.x);}
   float dt=dot(X,r1);vec2 dh=vec2(dFdx(gH),dFdy(gH));vec3 g=sign(dt)*(dh.x*r1+dh.y*r2);normal=normalize(abs(dt)*normal-g);}`)
  .replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
#if NUM_DIR_LIGHTS > 0
   if(mi<2&&!sot&&(mi==0||gua.x!=1.)){float nl=dot(normal,directionalLights[0].direction);reflectedLight.directDiffuse+=BRDF_Lambert(diffuseColor.rgb)*directionalLights[0].color*vec3(.16,.035,.018)*smoothstep(-.40,.10,nl)*(1.-smoothstep(.05,.55,nl));}
#endif`)};return m}
const _q=()=>new T.Quaternion(),qA=_q(),qB=_q(),qC=_q(),mB=new T.Matrix4(),vX=V3(),vY=V3(),vD=V3(),vN=V3(),vE=V3(),vF=V3(),vG=V3(),vH=V3();
/* rotazione che porta l'asse d e la normale n al posto degli assi del mondo */
const prT0=V3(),prF0=V3(),prF1=V3(),prQ0=new T.Quaternion(),prQ1=prQ0.clone(),prQ2=prQ0.clone(),prQ3=prQ0.clone(),prQ4=prQ0.clone(),prA=V3(),prB=V3(),prC=V3(),prE=V3(),prU=V3(),prV=V3(),prW=V3(),prT=V3(),prJ2=V3(),prJ3=V3(),prJ4=V3();
const basi=(o,d,n)=>{vX.copy(d).normalize();vY.crossVectors(vX,n).normalize();vD.crossVectors(vY,vX);mB.makeBasis(vX,vD,vY);return o.setFromRotationMatrix(mB)};
const POLSO={D:[-.05,.24,.10,.44],S:[-.30,.22,-.12,.34]};const DIETRO=V3(0,0,-1),AVANTI=V3(0,0,1),SU_=V3(0,1,0);
class Persona{
 constructor({d=0,col={},via=[],lod=0,s=1,env=1,cerata=0,geo,mat,vicino=0,...asp}={}){const k=(d?'donna':'uomo')+(lod?'_l':''),g=geo||GENTE[k],J=GENTE.J,ix=[],mh=vicino&&g.gr.manoh?.[1]?'mano':'manoh';for(const n in g.gr)if(n!==mh&&!via.includes(n)){const[a,c]=g.gr[n];for(let i=a;i<a+c;i++)ix.push(g.I[i])}
  const G=new T.BufferGeometry();for(const a in g.at)G.setAttribute(a,g.at[a]);G.setIndex(ix);this.gi=g.gi;this.donna=d;this.n=g.gi.ind1S?J.ossa:J.ossa.slice(0,25);this.pa=J.padri;this.r=this.n.map(b=>g.gi[b]);
  this.b=this.n.map((n,i)=>{const b=new T.Bone(),p=this.pa[i];b.position.copy(this.r[i]);if(p>=0)b.position.sub(this.r[p]);return b});this.b.forEach((b,i)=>{if(this.pa[i]>=0)this.b[this.pa[i]].add(b)});
  this.mat=mat||genteM(col,env,cerata,{oc:g.gi.occhio,cop:via.includes('berretto')?0:1,...asp});if(vicino&&!mat&&!mobile)this.mat.userData.u.pel.value.w=1;this.oS=Math.random()*9;this.oB=1+Math.random()*3;const m=this.m=new T.SkinnedMesh(G,this.mat);m.add(this.b[0]);m.updateMatrixWorld(true);m.bind(new T.Skeleton(this.b));m.frustumCulled=false;m.castShadow=m.receiveShadow=true;m.layers.enable(1);if(!geo&&!lod&&!vicino)this.leggera(k,via);this.g=new T.Group();this.g.add(m);this.g.scale.setScalar(s);
  this.mq=this.n.map(_q);this.mp=this.n.map((_,i)=>this.r[i].clone());this.lq=this.n.map(_q);this.rad=this.r[0].clone();
  // riposo: direzioni e normali di partenza degli arti
  this.R={};for(const q of['S','D']){const i=b=>this.r[GENTE.B[b+q]];for(const[a,b,c,v]of[['bra','ava','man',DIETRO],['cos','gam','pie',AVANTI]]){const D=V3().subVectors(i(c),i(a)).normalize(),p=v.clone().addScaledVector(D,-D.dot(v)).normalize(),n=V3().crossVectors(D,p),u=V3().subVectors(i(b),i(a)),l=V3().subVectors(i(c),i(b));this.R[a+q]={n,qa:basi(_q(),u,n).invert(),qb:basi(_q(),l,n).invert(),la:u.length(),lb:l.length()}}
   const k=q==='D'?-1:1,as=g.gi.asse.clone();as.x*=k;const pu=g.gi.punta.clone();pu.x*=k;const f=pu.sub(i('man'));this.R['man'+q]={q:basi(_q(),f,as).invert(),as,k};
   // dita: per ognuna l'asse di piega (fra le nocche, storto quanto il dito) e quello per aprirle
   if(g.gi.ind1S){const b0=GENTE.B['ind1'+q],D=[],pn=V3().crossVectors(i('ind1').clone().sub(i('man')),i('mig1').clone().sub(i('man'))).normalize();for(const[d,m]of[['ind',.15],['med',.35],['anu',.7],['mig',1]]){const u=i(d+'2').clone().sub(i(d+'1')).normalize(),a=as.clone().addScaledVector(u,-u.dot(as)).normalize(),z=V3().crossVectors(pn,u).normalize();if(z.dot(a)<0)z.negate();a.lerp(z,m).normalize();D.push({a,n:V3().crossVectors(a,u).normalize()})}
    const p1=i('pol1').clone().sub(i('pol0')).normalize(),p2=i('pol2').clone().sub(i('pol1')).normalize(),na=V3().crossVectors(as,f).normalize(),fl=V3(.98,0,.198*k);this.R['dit'+q]={b0,D,fl:fl.addScaledVector(p2,-p2.dot(fl)).normalize(),op:V3(.48*k,-.75,.435).normalize(),na}}}}
 i(b){return GENTE.B[b]}
 /* via per sempre: fuori dalla scena e dall'elenco dei pezzi a due livelli. I vertici sono in comune con tutte le altre persone: prima di buttare una geometria si staccano, cosi' se ne va solo il suo elenco di triangoli */
 butta(){const L=new Set([this.m,...(this.addosso||[])]);for(let i=DUE.length;i--;)if(L.has(DUE[i]))DUE.splice(i,1);this.g.removeFromParent();for(const q of L)for(const g of q.userData.l||[q.geometry]){for(const a in g.attributes)g.deleteAttribute(a);g.dispose()}this.mat.dispose();this.m.skeleton.dispose()}
 /* da lontano basta il corpo leggero: stesse ossa, un quinto dei triangoli */
 leggera(k,via){const g=GENTE[k+'_l'],ix=[],G=new T.BufferGeometry();for(const n in g.gr)if(n!=='manoh'&&!via.includes(n)){const[a,c]=g.gr[n];for(let i=a;i<a+c;i++)ix.push(g.I[i])}for(const a in g.at)G.setAttribute(a,g.at[a]);G.setIndex(ix);const u=this.m.userData;u.l=[this.m.geometry,G];u.k=u.o=0;u.pe=this;DUE.push(this.m)}
 quanto(){const u=this.m.userData;if(!u.l)return;const e=this.g.matrixWorld.elements,c=camera.position,d=Math.hypot(e[12]-c.x,e[13]-c.y,e[14]-c.z)*Math.tan(camera.fov*.00873)*2.14,k=d>(u.k?13:15.5)?1:0;u.o=d>8?1:0;const o=d>2.2?1:0,v=k||d>(u.v?5.8:6.6)?1:0;if(k!==u.k||o!==u.oe||v!==u.v){u.k=k;u.oe=o;u.v=v;for(const q of this.addosso||[]){q.userData.k=v;q.userData.o=v||o}}}   // u.v: i vestiti passano al livello leggero prima del corpo
 /* rotazione locale di un osso: x piega in avanti, y gira, z inclina di lato */
 e(b,x,y=0,z=0){this.lq[this.i(b)].setFromEuler(eI.set(x,y,z,'YXZ'));return this}
 fk(a=0,z=this.n.length){for(let i=a;i<z;i++){const p=this.pa[i];if(p<0){this.mq[i].copy(this.lq[i]);this.mp[i].copy(this.rad)}else{this.mq[i].multiplyQuaternions(this.mq[p],this.lq[i]);this.mp[i].copy(this.r[i]).sub(this.r[p]).applyQuaternion(this.mq[p]).add(this.mp[p]);const o=this.sp&&this.sp[i];if(o)this.mp[i].add(o)}}return this}
 mondo(i,q){this.mq[i].copy(q);this.lq[i].copy(this.mq[this.pa[i]]).invert().multiply(q);return this}
 arto(a,b,c,s,t,polo){const A=this.i(a+s),B_=this.i(b+s),C=this.i(c+s),R=this.R[a+s],L=R.la+R.lb,o=this.sp&&a==='bra'?this.sp[A]??=new T.Vector3():null;if(o)o.set(0,0,0);this.fk(A,A+1);vE.copy(t).sub(this.mp[A]);let d=vE.length();
  /* visto dagli occhi: la spalla va incontro alla mano, il braccio non arriva mai tutto disteso */if(o&&d>L*.94){const q=Math.min(d-L*.94,.24);o.copy(vE).multiplyScalar(q/d);this.mp[A].add(o);const m=L*.94,g=L*.05;d=m+g*(1-Math.exp(-(d-q-m)/g))}d=clamp(d,Math.abs(R.la-R.lb)+.02,L*.9995);vE.normalize();vF.copy(polo).addScaledVector(vE,-vE.dot(polo)).normalize();vN.crossVectors(vE,vF);
  const co=(R.la*R.la+d*d-R.lb*R.lb)/(2*R.la*d),se=Math.sqrt(Math.max(0,1-co*co));vG.copy(vE).multiplyScalar(R.la*co).addScaledVector(vF,R.la*se);vH.copy(vE).multiplyScalar(d).sub(vG);
  this.mondo(A,basi(qA,vG,vN).multiply(R.qa));this.fk(B_,B_+1);this.mondo(B_,basi(qA,vH,vN).multiply(R.qb));this.fk(C,C+1);return this}
 /* mano sul punto t: f direzione delle dita, k asse delle nocche (dal mignolo all'indice), polo dove punta il gomito */
 torce(i,j){qB.copy(this.mq[j]).invert().multiply(qA);vE.copy(this.r[i]).sub(this.r[j]).normalize();const w=qB.x*vE.x+qB.y*vE.y+qB.z*vE.z,an=2*Math.atan2(w,qB.w);return Math.atan2(Math.sin(an),Math.cos(an))}
 /* quanto e' scomoda una presa: torsione dell'avambraccio e piega del polso */
 scomoda(s,t,f,k,polo){this.arto('bra','ava','man',s,t,polo);const i=this.i('man'+s),j=this.i('ava'+s);basi(qA,f,k).multiply(this.R['man'+s].q);const an=this.torce(i,j),p=vE.dot(vF.copy(vE).applyQuaternion(qB)),b=Math.acos(clamp(p,-1,1));return an*an+.8*b*b}
 /* visto dagli occhi: il polso resta nei suoi limiti (piega fl verso il palmo, inclinazione dv verso il mignolo); se la presa chiede di piu' si spostano gomito e spalla, che sono fuori campo */
 polso(s,f,k){const a=this.i('bra'+s),j=a+1,i=a+2,R=this.R['bra'+s],o=this.sp[a],W=prA.copy(this.mp[i]),F=prB.copy(f).normalize(),K=prC.copy(k).addScaledVector(F,-F.dot(k)).normalize(),N=s==='S'?prU.crossVectors(F,K):prU.crossVectors(K,F),d=prV.copy(W).sub(this.mp[j]).normalize(),L=this.lpo?.[s]||POLSO[s],
   lim=(v,a,b,m)=>v<a?a-m*(1-Math.exp((v-a)/m)):v>b?b+m*(1-Math.exp((b-v)/m)):v,f0=Math.atan2(d.dot(N),d.dot(F)),d0=Math.asin(clamp(d.dot(K),-1,1)),fl=lim(f0,L[0],L[1],.10),dv=lim(d0,L[2],L[3],.10);(this.po_??={})[s]=[f0,d0,fl,dv];
  d.copy(F).multiplyScalar(Math.cos(fl)).addScaledVector(N,Math.sin(fl)).multiplyScalar(Math.cos(dv)).addScaledVector(K,Math.sin(dv)).normalize();
  const E=prE.copy(W).addScaledVector(d,-R.lb),u=prW.copy(E).sub(this.mp[a]),l=u.length();u.divideScalar(l||1);const S0=prT.copy(E).addScaledVector(u,-R.la);o.add(S0).sub(this.mp[a]);
  const n=prJ2.crossVectors(u,d);if(n.lengthSq()<1e-4)n.copy(K);n.normalize();const h=(this.hz_??={})[s];if(h){if(n.dot(h)<0)n.negate();h.lerp(n,.35).normalize();n.copy(h)}else this.hz_[s]=n.clone();
  this.fk(a,a+1);this.mondo(a,basi(qA,u,n).multiply(R.qa));this.fk(j,j+1);this.mondo(j,basi(qA,d,n).multiply(R.qb));this.fk(i,i+1)}
 mano(s,t,f,k,polo=DIETRO){this.arto('bra','ava','man',s,t,polo);const i=this.i('man'+s),j=this.i('ava'+s),fp=f&&this.sp&&this.lp;if(fp)this.polso(s,f,k);if(f){basi(qA,f,k).multiply(this.R['man'+s].q);
   // il polso ruota insieme all'avambraccio
   let an=this.torce(i,j);{const T_=this.to??={},u=T_[s]??0;if(an-u>Math.PI)an-=2*Math.PI;else if(u-an>Math.PI)an+=2*Math.PI;if(Math.abs(an)>4.2)an-=Math.sign(an)*2*Math.PI;T_[s]=an}/* mai un ribaltone fra un fotogramma e l'altro */let tw=fp?clamp(an,-2.6,2.6):clamp(an*.55,-1.5,1.5);if(this.passo_){const W=this.tw??={},o=W[s]??tw;tw=W[s]=o+clamp(tw-o,-this.passo_,this.passo_)}qB.setFromAxisAngle(vE,tw);qC.copy(this.mq[j]).multiply(qB);this.mondo(j,qC);this.fk(i,i+1);this.mondo(i,qA)}
  this.fk(i+1,i+4);const D=this.R['dit'+s];if(D)this.fk(D.b0,D.b0+15);return this}
 dita(s,a,b=a,p=0){const R=this.R['man'+s],k=R.k;this.lq[this.i('dit'+s)].setFromAxisAngle(R.as,-a*k);this.lq[this.i('fal'+s)].setFromAxisAngle(R.as,-b*k);vE.set(.35*k,.2,1).normalize();this.lq[this.i('pol'+s)].setFromAxisAngle(vE,-p*k);if(this.R['dit'+s]){const c=(q,m)=>[a*m,b*.92*(.5+.5*m),b*.55*m];const w=Math.min(1,a/1.2);this.ditaX(s,c(0,.93),c(1,1),[...c(2,1.05),-.08*w],[...c(3,1.14),-.23*w],[p*1.05,p*.30,p*.62])}return this}
 /* dita una per una: [nocca, falange media, ultima, apertura]; pollice [opposizione, nocca, punta, apertura] */
 ditaX(s,...F){const D=this.R['dit'+s],k=this.R['man'+s].k,L=this.lq;for(let q=0;q<4;q++){const f=F[q],d=D.D[q],o=D.b0+q*3,ch=Math.max(0,1-f[0]*1.1);L[o].setFromAxisAngle(d.a,-f[0]*k).multiply(qC.setFromAxisAngle(d.n,k*((f[3]||0)-(q-1.2)*-.045*(1-ch))));L[o+1].setFromAxisAngle(d.a,-f[1]*k);L[o+2].setFromAxisAngle(d.a,-f[2]*k)}
  const p=F[4],o=D.b0+12;L[o].setFromAxisAngle(D.op,p[0]*k).multiply(qC.setFromAxisAngle(D.na,(p[3]||0)*k));L[o+1].setFromAxisAngle(D.fl,p[1]);L[o+2].setFromAxisAngle(D.fl,p[2]);return this}
 /* dove sta il polso perche' il palmo appoggi su un oggetto di raggio r che passa per G: f dita, k nocche, av quanto e' avanti nella mano */
 palmo(o,s,G,f,k,r,av=.088){prU.crossVectors(f,k).normalize();if(s!=='S')prU.negate();prV.copy(f).normalize();return o.copy(G).addScaledVector(prV,-av).addScaledVector(prU,-(.0165+r))}
 /* presa che si gira da sola attorno all'asse fino a tenere comodo il polso; ritorna {f dita, k nocche} */
 rolla(id,s,G,ax,r,po,dt){const M=(this.ro??={})[id]??={f:V3(),k:V3(),v:0},t=prT0,co=f=>{this.palmo(t,s,G,f,M.k,r);return this.scomoda(s,t,f,M.k,po)},ru=(o,f,a)=>o.crossVectors(ax,f).multiplyScalar(Math.sin(a)).addScaledVector(f,Math.cos(a));
  if(!M.v){let m=1e9,V=1;const f0=prF0.set(.3,.5,.7),b=V3();f0.addScaledVector(ax,-ax.dot(f0)).normalize();for(const v of[1,-1]){M.k.copy(ax).multiplyScalar(v);for(let i=0;i<20;i++){const c=co(ru(prF1,f0,i*Math.PI/10));if(c<m){m=c;V=v;b.copy(prF1)}}}M.v=V;M.f.copy(b)}
  M.k.copy(ax).multiplyScalar(M.v);M.f.addScaledVector(ax,-ax.dot(M.f)).normalize();const h=.12,c0=co(M.f),c1=co(ru(prF1,M.f,h)),c2=co(ru(prF1,M.f,-h)),q=c1+c2-2*c0,e=q>1e-5?clamp((c2-c1)/(2*q)*h,-.6,.6):c1<c2?.3:-.3;prF0.copy(M.f);ru(M.f,prF0,e*Math.min(1,dt*7)).normalize();return M}
 /* chiude la mano su quello che ha gia' nel palmo (rete, cima) */
 prende(s,f,k,r,ch=1,mo=1,op=.35){const i=this.i('man'+s);prU.crossVectors(f,k).normalize();if(s!=='S')prU.negate();prV.copy(f).normalize();prT0.copy(this.mp[i]).addScaledVector(prV,.088).addScaledVector(prU,.0165+r);return this.stringi(s,prT0,prF0.copy(k).normalize(),r,ch,mo,op)}
 /* presa vera: ogni dito si piega falange per falange finche' tocca l'oggetto (cilindro: punto P0, asse ax, raggio r), il pollice chiude dalla parte opposta.
    ch 0 mano aperta, 1 stretta; mo quanto segue in questo fotogramma. Il conto si rifa' solo se la presa cambia. */
 stringi(s,P0,ax,r,ch=1,mo=1,op=.35){const h=this.i('man'+s),D=this.R['dit'+s];if(!D)return this.dita(s,1.3*ch,1.4*ch,.75*ch);const c=(this.pr_??={})[s]??={p:V3(),a:V3(),r:-1,T:null,F:null};
  prQ0.copy(this.mq[h]).invert();prA.copy(P0).sub(this.mp[h]).applyQuaternion(prQ0).add(this.r[h]);prB.copy(ax).applyQuaternion(prQ0).normalize();prA.addScaledVector(prB,prC.copy(this.r[h]).sub(prA).dot(prB));
  if(!c.T||c.r!==r||c.p.distanceToSquared(prA)>2.5e-7||c.a.distanceToSquared(prB)>2e-5){c.p.copy(prA);c.a.copy(prB);c.r=r;c.T=this.chiudi_(s,D,r,c.T)}
  const A=[[.10,.16,.10,-.03],[.14,.18,.10,0],[.20,.22,.12,.02],[.28,.26,.14,.05],[.10,.05,.08,.1]],o=ch<1?op/.35:1;const F=c.F??=c.T.map(x=>x.slice());for(let q=0;q<5;q++)for(let i=0;i<4;i++){const v=ch<1?lerp(A[q][i]*o,c.T[q][i],ch):c.T[q][i];F[q][i]+=(v-F[q][i])*mo}
  return this.ditaX(s,...F)}
 chiudi_(s,D,r,pri){const k=this.R['man'+s].k,R=this.r,T=[],ds=p=>{prE.copy(p).sub(prA);return prE.addScaledVector(prB,-prE.dot(prB)).length()},in_=[];
  for(let q=0;q<4;q++){const o=D.b0+q*3,d=D.D[q],f=[.04,.08,.04,0],fe=[0,0,0],mx=[1.52,1.78,1.15],ri=[1,.9,.6];prU.subVectors(R[o+1],R[o]);prV.subVectors(R[o+2],R[o+1]);prW.copy(prV).normalize().multiplyScalar(q===3?.0125:.0150);
   const pos=()=>{prQ1.setFromAxisAngle(d.a,-f[0]*k);prJ2.copy(prU).applyQuaternion(prQ1).add(R[o]);prQ2.setFromAxisAngle(d.a,-f[1]*k);prQ1.multiply(prQ2);prJ3.copy(prV).applyQuaternion(prQ1).add(prJ2);prQ2.setFromAxisAngle(d.a,-f[2]*k);prQ1.multiply(prQ2);prJ4.copy(prW).applyQuaternion(prQ1).add(prJ3)};
   for(let n=0;n<72&&!(fe[0]&&fe[1]&&fe[2]);n++){for(let j=0;j<3;j++)if(!fe[j]){f[j]+=.036*ri[j]*(j&&fe[j-1]?1.25:1);if(f[j]>=mx[j]){f[j]=mx[j];fe[j]=1}}pos();
    const c3=Math.min(ds(prT.lerpVectors(prJ3,prJ4,.5)),ds(prJ4))<r+.0066,c2=Math.min(ds(prT.lerpVectors(prJ2,prJ3,.5)),ds(prJ3))<r+.0086,c1=Math.min(ds(prT.lerpVectors(R[o],prJ2,.6)),ds(prT.lerpVectors(R[o],prJ2,.85)))<r+.0100;
    if(c3){for(let j=0;j<3;j++)if(!fe[j]){f[j]-=.018*ri[j];fe[j]=1}}else if(c2){for(let j=0;j<2;j++)if(!fe[j]){f[j]-=.018*ri[j];fe[j]=1}}else if(c1&&!fe[0]){f[0]-=.018;fe[0]=1}}
   pos();if(q<2)in_.push(prJ2.clone(),prT.lerpVectors(prJ2,prJ3,.5).clone(),prJ3.clone(),prJ4.clone());T.push(f)}
  {const o=D.b0+12;prU.subVectors(R[o+1],R[o]);prV.subVectors(R[o+2],R[o+1]);prW.copy(prV).normalize().multiplyScalar(.0245);const pe=(p,t)=>{const e=r+t-ds(p);return e>0?e*e*9:0},ur=(p,t)=>{let e=0;for(const i of in_){const g=t-p.distanceTo(i);if(g>0)e+=g*g*3}return e},q2=x=>x*x,
   co=(a0,a1,a2,a3)=>{prQ1.setFromAxisAngle(D.op,a0*k).multiply(prQ2.setFromAxisAngle(D.na,a3*k));prJ2.copy(prU).applyQuaternion(prQ1).add(R[o]);prQ3.copy(prQ1).multiply(prQ2.setFromAxisAngle(D.fl,a1));prJ3.copy(prV).applyQuaternion(prQ3).add(prJ2);prQ4.copy(prQ3).multiply(prQ2.setFromAxisAngle(D.fl,a2));prJ4.copy(prW).applyQuaternion(prQ4).add(prJ3);let c=pe(prJ2,.0105)+pe(prJ3,.0100)+pe(prT.lerpVectors(prJ2,prJ3,.5),.0100)+ur(prJ3,.0185)+.35*q2(ds(prJ3)-r-.0100)+.10*q2(ds(prJ2)-r-.0105);prT.lerpVectors(prJ3,prJ4,.6);const e=ds(prT)-(r+.0092);return c+e*e*(e<0?6:1)+pe(prJ4,.0075)+ur(prT,.0170)+ur(prJ4,.0150)+1.6e-5*(a3*a3*1.5+q2(a1-.35)+q2(a2-.40)*.8+q2(a0-.7)*.2)};
   let m=1e9,B=pri?pri[4].slice():null;if(B)m=co(...B);if(!B||m>6e-5){B??=[0,0,0,0];for(let a3=-.6;a3<.7;a3+=.3)for(let a0=0;a0<1.5;a0+=.2)for(let a1=0;a1<.8;a1+=.25)for(let a2=0;a2<1;a2+=.3){const c=co(a0,a1,a2,a3);if(c<m-1e-7){m=c;B=[a0,a1,a2,a3]}}}
   const lo=[0,0,0,-.75],hi=[1.45,.95,1.1,.75];for(const h of[.10,.05,.025,.012])for(let q=0;q<4;q++)for(const z of[1,-1]){const v=B[q],w=clamp(v+z*h,lo[q],hi[q]);if(w===v)continue;B[q]=w;const c=co(...B);if(c<m){m=c;break}B[q]=v}
   T.push(B)}return T}
 /* pizzico: un pomello piccolo (centro P0, asse ax, raggio r) sta fra il fianco dell'indice piegato, sotto, e il polpastrello del pollice, sopra; le altre dita si chiudono dietro l'indice, sempre un po' di piu'. Si calcola una volta per posa */
 pizzica(s,P0,ax,r,mo=1){const h=this.i('man'+s),D=this.R['dit'+s],M=this.R['man'+s],R=this.r;if(!D)return this.dita(s,1,1.1,.7);const c=(this.pz_??={})[s]??={p:V3(),a:V3(),r:-1,T:null};
  prQ0.copy(this.mq[h]).invert();prA.copy(P0).sub(this.mp[h]).applyQuaternion(prQ0).add(R[h]);prB.copy(ax).applyQuaternion(prQ0).normalize();
  if(!c.T||c.r!==r||c.p.distanceToSquared(prA)>1e-6||c.a.distanceToSquared(prB)>4e-4){c.p.copy(prA);c.a.copy(prB);c.r=r;const k=M.k,su=prE.set(0,1,0).applyQuaternion(prQ1.copy(M.q).invert()).clone();su.addScaledVector(prB,-su.dot(prB)).normalize();
   const ln=(p,o)=>{prT.copy(p).sub(prA).addScaledVector(su,-o);const l=prT.dot(prB);prT.addScaledVector(prB,-l);return prT.lengthSq()+.6*Math.max(0,Math.abs(l)-.009)**2},cer=(co,x,lo,hi)=>{let m=co(x);for(const g of[.2,.1,.05,.025,.012,.006])for(let n=0;n<14;n++){let ok=0;for(let q=0;q<x.length;q++)for(const z of[1,-1]){const v=x[q],w=clamp(v+z*g,lo[q],hi[q]);if(w===v)continue;x[q]=w;const e=co(x);if(e<m-1e-12){m=e;ok=1;break}x[q]=v}if(!ok)break}return x};
   // indice: la falange di mezzo passa sotto il pomello
   {const o=D.b0,d=D.D[0];prU.subVectors(R[o+1],R[o]);prV.subVectors(R[o+2],R[o+1]);const co=x=>{prQ1.setFromAxisAngle(d.a,-x[0]*k);prJ2.copy(prU).applyQuaternion(prQ1).add(R[o]);prQ1.multiply(prQ2.setFromAxisAngle(d.a,-x[1]*k));prJ3.copy(prV).applyQuaternion(prQ1).add(prJ2);return ln(prW.lerpVectors(prJ2,prJ3,.62),-(r+.0082))+2e-6*((x[0]-.75)**2+(x[1]-1.15)**2)};
    const x=cer(co,[.7,1.1],[.15,.5],[1.35,1.6]),f=(a,b,e)=>[Math.min(1.5,x[0]+a),Math.min(1.72,x[1]+b),Math.min(1.1,(x[1]+b)*e),0];c.T=[f(0,0,.50),f(.24,.10,.58),f(.46,.16,.62),f(.62,.18,.64)]}
   // pollice: il polpastrello preme da sopra, l'ultima falange quasi distesa
   {const o=D.b0+12;prU.subVectors(R[o+1],R[o]);prV.subVectors(R[o+2],R[o+1]);const w=prV.clone().normalize().multiplyScalar(.0245);const co=x=>{prQ1.setFromAxisAngle(D.op,x[0]*k).multiply(prQ2.setFromAxisAngle(D.na,x[3]*k));prJ2.copy(prU).applyQuaternion(prQ1).add(R[o]);prQ3.copy(prQ1).multiply(prQ2.setFromAxisAngle(D.fl,x[1]));prJ3.copy(prV).applyQuaternion(prQ3).add(prJ2);prQ4.copy(prQ3).multiply(prQ2.setFromAxisAngle(D.fl,x[2]));prJ4.copy(w).applyQuaternion(prQ4).add(prJ3);const e=ln(prW.lerpVectors(prJ3,prJ4,.55),r+.0088),g=r+.0095-prT.copy(prJ3).sub(prA).dot(su),j=r+.0060-prT.copy(prJ4).sub(prA).dot(su);return e+.5*(g>0?g*g:0)+.5*(j>0?j*j:0)+3e-6*((x[1]-.22)**2+(x[2]-.18)**2+x[3]*x[3]+.3*(x[0]-.5)**2)};
    let m=1e9,B;for(const a of[0,.4,.8,1.2])for(const b of[-.5,0,.5]){const x=cer(co,[a,.2,.2,b],[-.3,-.1,-.25,-.8],[1.5,.95,1.1,.8]),e=co(x);if(e<m){m=e;B=x}}c.T.push(B);c.e=m}}
  const F=((this.pr_??={})[s]??={p:V3(),a:V3(),r:-1,T:null,F:null}),G_=F.F??=c.T.map(x=>x.slice());for(let q=0;q<5;q++)for(let i=0;i<4;i++)G_[q][i]+=(c.T[q][i]-G_[q][i])*mo;return this.ditaX(s,...G_)}
 /* occhi vivi: battito ogni tanto, piccoli scatti dello sguardo */
 occhi(){const u=this.mat.userData.u?.sgu;if(!u)return;const t=time+this.oS*50,g=this.oS;if(t>this.oB+.24||this.oB>t+9)this.oB=t+1.4+4*Math.abs(Math.sin(t*3.7+g));const e=t-this.oB,c=e<0?0:e<.07?e/.07:e<.11?1:Math.max(0,1-(e-.11)/.13),q=Math.floor(t*.9+g),h=Math.sin(q*12.9898+g)*43758.5453,h2=Math.sin(q*78.233+g)*12543.21;this.ox=lerp(this.ox||0,((h-Math.floor(h))-.5)*.34,.35);this.oy=lerp(this.oy||0,((h2-Math.floor(h2))-.5)*.16,.35);u.value.set(this.ox+(this.sx||0),this.oy+(this.sy||0),Math.max(c,this.chiusi||.17+.05*Math.sin(g*7)))}
 piede(s,t,polo=AVANTI,y=0,x=0){this.arto('cos','gam','pie',s,t,polo);qA.setFromEuler(eI.set(x,y,0,'YXZ'));return this.mondo(this.i('pie'+s),qA)}
 /* da chiamare quando si cambia posa di colpo: ricorda le ossa di adesso e per t secondi le fonde con la posa nuova */
 sfuma(t=.6){this.sfD=t;this.sfZ=time;this.sfN=0;(this.sfQ??=this.b.map(_q)).forEach((q,i)=>q.copy(this.b[i].quaternion));(this.sfP??=V3()).copy(this.b[0].position);return this}
 fine(){this.occhi();const sf=this.sfD?sstep(0,1,(time-this.sfZ)/this.sfD):1;if(sf<1){const L=this.sfL??=this.b.map(_q),pr=this.sfN;this.sfN=1;this.b.forEach((b,i)=>{const a=this.sfQ[i],q=this.lq[i],l=L[i];if((pr?q.dot(l):q.dot(a))<0)q.set(-q.x,-q.y,-q.z,-q.w);l.copy(q);const c=clamp(a.dot(q),-1,1),th=Math.acos(c),sn=Math.sin(th);if(sn>1e-4){const wa=Math.sin((1-sf)*th)/sn,wb=Math.sin(sf*th)/sn;b.quaternion.set(a.x*wa+q.x*wb,a.y*wa+q.y*wb,a.z*wa+q.z*wb,a.w*wa+q.w*wb).normalize()}else b.quaternion.copy(sf>.5?q:a)});this.b[0].position.lerpVectors(this.sfP,this.rad,sf)}else{this.sfD=0;this.sfN=0;this.b.forEach((b,i)=>b.quaternion.copy(this.lq[i]));this.b[0].position.copy(this.rad)}
  /* la spalla che si sporge per la mano (sp) sposta anche l'osso vero, se no la mano disegnata resta indietro rispetto a quella calcolata */
  if(this.sp||this.spA){this.spA=0;for(const i of[this.i('braS'),this.i('braD')]){const p=this.pa[i],o=this.sp?.[i],b=this.b[i].position.subVectors(this.r[i],this.r[p]);if(o&&o.lengthSq()>0){b.add(prT.copy(o).applyQuaternion(prQ1.copy(this.mq[p]).invert()));this.spA=1}}}return this}
 zero(){for(const q of this.lq)q.identity();this.rad.copy(this.r[0]);return this}
}
/* In piedi: x0 z0 passo, il peso segue il rollio, y altezza del bacino */
function inPiedi(P,{lar=.15,gi=0,av=0,gir=0,peso=0,in_=0}={}){P.zero();P.rad.y-=.025+gi;P.rad.x+=peso*.05;P.rad.z+=av;P.e('bacino',in_*.35,gir,-peso*.05).e('vita',in_*.35,-gir*.4,peso*.06).e('torace',in_*.3,-gir*.3,peso*.04);P.fk(0,5);
 for(const s of['S','D']){const k=s==='S'?1:-1;vW2.set(k*lar,P.gi.pieS.y,s==='S'?.02:-.02);P.piede(s,vW2,AVANTI,k*.22)}return P}
const vW2=V3(),tM=V3(),tF=V3(),tK=V3(),tP=V3();
G.dev={...G.dev,loadGente,Persona,inPiedi,GENTE:()=>GENTE};
