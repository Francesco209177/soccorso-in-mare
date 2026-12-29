/* ───────── Il porto vive: folla a istanze, barche in moto, cime, tele al vento, animali, fumo, luci. Figure e movimenti in vita.json (src/folla.py), punti del porto in vita_punti.json (src/porto_vita.py) ───────── */
const VITA=G.vita=(()=>{
const Vt=V3(),Vu=V3(),Qt=new T.Quaternion(),Qu=new T.Quaternion(),UP=V3(0,1,0),PI2=Math.PI*2;
/* ── colori: tre byte in un numero solo, radice del valore lineare */
const colo=h=>{const c=new T.Color(h),q=x=>Math.round(Math.sqrt(clamp(x,0,1))*255);return q(c.r)*65536+q(c.g)*256+q(c.b)};
/* ── posa nello shader: due righe della tabella delle ossa mescolate, poi giro, scala e posto dell'esemplare.
   i0 posto e scala, i1 giro, i2 riga A, riga B, miscela, pezzi visibili, i3 pelle capelli cappello giacca, i4 maglia calzoni scarpe altro, i5 motivo, seme, riga a riposo, oggetto, i6 luce dei lampioni e quota del suolo */
const POSA=`in vec4 col,bi,bw,i0,i1,i2,i3,i4,i5,i6;uniform highp sampler2D tB;
vec3 gira(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
vec3 tinta(float f){vec3 c=vec3(floor(f/65536.),mod(floor(f/256.),256.),mod(f,256.))/255.;return c*c;}
bool posa(out vec3 p,out vec3 n,out int k){k=int(col.a*255.+.5);int m=int(i2.w+.5),bx=int(bi.x+.5)*3;p=vec3(0);n=vec3(0,1,0);vec4 v=vec4(position,1.);
 if(k>=12){if(int(bi.y+.5)!=int(i5.w+.5))return false;v.xyz+=texelFetch(tB,ivec2(bx,int(i5.z+.5)),0).xyz;}else if(((k>=2&&k<=5)||k>=10)&&((m>>k)&1)==0)return false;
 if(bi.w>199.5&&k<12&&((m>>4)&3)!=0)v.xyz-=normal*(bi.w>200.5?.010:.019);
 int A=int(i2.x+.5),B=int(i2.y+.5);vec4 a=vec4(0),b=a,c=a;
 for(int j=0;j<4;j++){float w=k>=12?(j==0?1.:0.):bw[j];if(w<.004)continue;int x=int(bi[j]+.5)*3;a+=w*mix(texelFetch(tB,ivec2(x,A),0),texelFetch(tB,ivec2(x,B),0),i2.z);b+=w*mix(texelFetch(tB,ivec2(x+1,A),0),texelFetch(tB,ivec2(x+1,B),0),i2.z);c+=w*mix(texelFetch(tB,ivec2(x+2,A),0),texelFetch(tB,ivec2(x+2,B),0),i2.z);}
 p=vec3(dot(a,v),dot(b,v),dot(c,v))*i0.w;n=normalize(vec3(dot(a.xyz,normal),dot(b.xyz,normal),dot(c.xyz,normal)));p=gira(i1,p)+i0.xyz;n=gira(i1,n);return true;}
`;
const FIGV=POSA+`uniform float clipY,mirH;out vec3 P,W,N,R,A;flat out vec3 C,D,E,LU;flat out vec4 Q;
void main(){vec3 p,n;int k;P=W=N=R=A=C=D=E=LU=vec3(0);Q=vec4(0);if(!posa(p,n,k)){gl_Position=vec4(2.,2.,2.,1.);return;}
 vec3 s=col.rgb*col.rgb*1.6;R=position;A=s;float f=k==0?i3.x:k==2||k==3?i3.y:k==4||k==5?i3.z:k==6?i4.x:k==7?i3.w:k==8?i4.y:k==9?i4.z:i4.w;C=k==1||k==12||k==14?vec3(1):tinta(f);

#if MONDO==1
 if(k==0){if(position.y<.72)C=tinta(i4.y);else if(abs(position.x)>.17&&position.y>.89&&position.y<1.40)C=tinta(i4.x);} // braccia e gambe nude: maniche lunghe e calze di lana
#endif
 D=tinta(k==7?i4.x:i3.w);E=tinta(i4.y);LU=mat3(modelMatrix)*i6.xyz;if(clipY>-50.)LU.y=-LU.y;Q=vec4(float(k),i5.x,i5.y,0.);
 vec4 w=modelMatrix*vec4(p,1.);P=W=w.xyz;N=mat3(modelMatrix)*n;if(clipY>-50.){W.y=2.*mirH-W.y;N.y=-N.y;}gl_Position=projectionMatrix*viewMatrix*w;}`;
const FIGF=SKY+LIGHTS+LUCE+`in vec3 P,W,N,R,A;flat in vec3 C,D,E,LU;flat in vec4 Q;out vec4 o;uniform sampler2D wT;uniform vec3 cam;uniform float fogK;uniform vec2 hs;
float banda(float x,float w,float a,float b){return smoothstep(a-w,a+w,x)*(1.-smoothstep(b-w,b+w,x));}
vec3 stoffa(vec3 a,vec3 b,float m,float s,float w){
 if(m<.5)return a;
 if(m<1.5){float q=abs(fract(s/.052)-.5)*2.,e=w/.026;return mix(a,b,mix(smoothstep(.55-e,.55+e,q),.45,smoothstep(.7,1.8,e)));}
 if(m<2.5){float g=.085,e=smoothstep(.5,1.5,w/g*3.);vec2 q=abs(fract(vec2(atan(R.x,R.z+.02)*.17,s)/g)-.5)*2.;float f=mix(step(.52,q.x)*.5+step(.52,q.y)*.5,.48,e);return mix(a,b,f*.85);}
 if(m<3.5){vec2 q=vec2(atan(R.x,R.z+.02)*.19,s)/.062,c=floor(q);float h=fract(sin(dot(c,vec2(12.9,78.2)))*43758.5);q=fract(q)-.5-(vec2(h,fract(h*7.3))-.5)*.45;float e=w/.062;return mix(a,b,mix(smoothstep(.27+e,.27-e,length(q)),.18,smoothstep(.4,1.2,e))*step(.15,h));}
 if(m<4.5)return mix(a,b,banda(s,w,1.16,1.27));
 {float e=w/.018;return mix(a,b,mix(step(.6,fract(atan(R.x,R.z+.02)*.17/.018)),.4,smoothstep(.4,1.,e)));}}
void main(){if(W.y<clipY)discard;bool gi=clipY>-50.;vec3 V=cam-P;if(gi)V.y=-V.y;float d=length(V);V/=d;vec3 n=normalize(N);if(dot(n,V)<0.)n=-n;
 float k=Q.x,ao=1.,w=max(fwidth(R.y),.6*fwidth(R.x)),mot=mod(Q.y,8.),mod2=floor(Q.y/8.),ax=abs(R.x),bra=A.y*2.,ru=.9,sk=0.;vec3 al=C;vec4 mc=texture(wT,R.xy*vec2(1.7,1.3)+Q.z*7.);
 if(k<5.5||k==12.||k==13.){al*=A;sk=k==0.?1.:0.;}
 else if(k==14.){float r=fract(R.y*38.),c=step(.1,fract(R.x*6.6));al=A*mix(1.,mix(.55,1.,step(.45,r)),c*(1.-smoothstep(.006,.02,w)));}
 else{ao=A.x;al*=ao;float s=bra>.02?1.42-bra*.27:R.y;
  if(k==6.){al=stoffa(C,D,mot,s,w)*ao;
   if(mod2==1.){float q=R.z>-.02?banda(R.y,w,.9,1.30)*(1.-smoothstep(.125-w,.125+w,ax)):banda(R.y,w,.9,1.13)*(1.-smoothstep(.13-w,.13+w,ax)),st=banda(R.y,w,1.12,1.60)*(1.-smoothstep(.021-w,.021+w,abs(ax-.088+(R.z<0.?max(R.y-1.13,0.)*-.20:0.))))*step(bra,.02);q=max(q*step(bra,.02),st);al=mix(al,E*ao*mix(1.,.72,banda(R.y,w,1.262,1.274)),q);}
   if(mod2==2.)al*=1.-.45*(1.-smoothstep(.004,.004+w*1.5,abs(R.x-.004)))*step(0.,R.z)*step(.95,R.y)*step(bra,.02);}
  else if(k==7.&&bra<.02&&R.z>0.){float ap=mod2==3.?0.:mix(.012,.078,smoothstep(1.0,1.40,R.y)),q=1.-smoothstep(ap-w,ap+w,ax),b=banda(ax,w,ap,ap+.012);al=mix(al,stoffa(D,D*.35,mot,R.y,w)*ao*.8,q*step(.001,ap));al*=1.-.4*b;al*=1.-.35*banda(R.y,w*.6,1.075,1.085)*banda(ax,w,.075,.165);if(mod2==3.)al*=1.-.4*(1.-smoothstep(.004,.004+w*1.5,ax));}
  else if(k==8.){if(mod2!=1.&&R.y>.985&&R.y<1.03)al*=.35;al*=.92+.2*smoothstep(.2,.8,mc.g);}
  else if(k==9.)ru=.5;
  else if(k==10.)al*=1.-.12*banda(R.y,w*.6,.83,.84);
  al*=.80+.40*mc.r;}
 float wet=rain*.75;al*=1.-.34*wet*(1.-sk);
 vec3 up=sky(vec3(0,1,0),7.),ir=(up*(.52+.48*n.y)+fogC(normalize(vec3(n.x,0.,n.z)+1e-4))*.30*(1.-.5*abs(n.y))+cFl*flash.w*.10)*(.35+.65*smoothstep(0.,.9,ao));
 float ss=sole(W,n,.9),nl=dot(n,sunDir);nl=mix(max(nl,0.),max((nl+.28)/1.28,0.),sk*.6+.25);vec3 su=cSun*(1.1-.88*storm)*.33;ir+=su*.10*(1.-abs(n.y))*max(sunDir.y*3.,.25)*ss;
 float el=length(LU),gl=el*max(dot(n,LU)/max(el,1e-4)*.72+.28,0.);gl=gl*gl/(gl+.25);gl=1.7*gl/(gl+1.2);
 vec3 c=al*(ir+su*nl*ss*mix(1.,ao,.4)+cLam*gl*town*.85+cFl*flash.w*max(dot(n,normalize(flash.xyz+vec3(0,.3,0))),0.)*.30);c+=C*sk*vec3(.10,.025,.012)*su*max(nl,0.)*ss;
 vec3 fd=vec3(0);if(d<130.)for(int i=0;i<3;i++){vec3 l;vec3 q=lampAt(i,W,l);fd+=q*max(dot(n,l),0.);}c+=al*fd*.32;
 float F=pow(1.-max(dot(n,V),0.),4.);c+=up*F*(.05+.25*wet*step(k,9.))*(1.-ru*.5)*ao;
 o=vec4(mix(c,fogC(-V),1.-exp(-pow(d*fogK,1.15))),1.);}`;
/* ── ombra portata: la figura schiacciata sul piano dove poggia; la profondita' e' calcolata dal piano, uguale per tutti i pezzi, cosi' non si scurisce due volte */
const OMBV=POSA+`uniform vec3 sl;out vec3 W,L;flat out vec4 F;void main(){vec3 p,n;int k;W=L=vec3(0);F=vec4(0);if(!posa(p,n,k)){gl_Position=vec4(2.,2.,2.,1.);return;}
 float g=i6.w+.015,h=max(p.y-g,0.);vec3 q=p-sl*(h/max(sl.y,.10));q.y=g;L=q;F=vec4(i0.x,i0.z,g,i5.x>99.?1.:0.);vec4 w=modelMatrix*vec4(q,1.);W=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`;
const OMBF=SKY+LUCE+`in vec3 W,L;flat in vec4 F;out vec4 o;uniform mat4 pm,vm;uniform vec2 res;uniform vec3 cam;uniform float fogK;uniform vec4 lim;
void main(){float r=length(L.xz-F.xy);bool ba=F.z<1.7;if(ba&&L.z>-46.05)discard;float a=1.-smoothstep(ba?5.:1.2,ba?9.:2.3,r);vec2 n=gl_FragCoord.xy/res*2.-1.;vec3 v=vec3((n.x+pm[2][0])/pm[0][0],(n.y+pm[2][1])/pm[1][1],-1.);float dy=dot(v,vec3(vm[1][0],vm[1][1],vm[1][2])),t=(F.z-cam.y)/dy;gl_FragDepth=clamp((pm[3][2]/t-pm[2][2])*.5+.5,0.,1.);
 vec3 su=cSun*(1.1-.88*storm)*.33*max(sunDir.y,0.),ir=sky(vec3(0,1,0),7.)+su*.05;const vec3 l=vec3(.3,.55,.15);float ss=sole(W,vec3(0,1,0),.95);a*=dot(su,l)*ss/max(dot(ir+su,l),1e-4);float d=distance(cam,W);a*=exp(-pow(d*fogK,1.15));if(a<.004)discard;o=vec4(0.,0.,0.,min(a*.96,.9));}`;
/* ── gente vera, per chi sta vicino: corpi, facce e stoffe da MakeHuman (src/umani_folla.py, src/folla_vera.py) sulle stesse ossa. Nel foglio la pelle e' a colori, tutto il resto e' grigio (0.5 = uno) e prende la tinta dell'esemplare */
const VERV=POSA+`in vec2 tu;uniform float clipY,mirH;out vec3 P,W,N,R;out vec4 U;flat out vec3 C,D,LU;flat out vec4 Q;
void main(){vec3 p,n;int k;P=W=N=R=C=D=LU=vec3(0);Q=U=vec4(0);if(!posa(p,n,k)){gl_Position=vec4(2.,2.,2.,1.);return;}
 int m=int(i2.w+.5);R=position;U=vec4(tu,col.r,col.g*float((m>>3)&1));float f=k==0?i3.x:k==2||k==3?i3.y:k==4||k==5?i3.z:k==6?i4.x:k==7?i3.w:k==8?i4.y:k==9?i4.z:i4.w;C=k==1?vec3(1):tinta(f);D=tinta(k==0?i3.y:k==7?i4.x:i3.w);
 LU=mat3(modelMatrix)*i6.xyz;Q=vec4(float(k),i5.x,i5.y,((m>>5)&1)!=0?2.:((m>>4)&1)!=0?1.:0.);vec4 w=modelMatrix*vec4(p,1.);P=W=w.xyz;N=mat3(modelMatrix)*n;gl_Position=projectionMatrix*viewMatrix*w;}`;
const VERF=FIGF.slice(0,FIGF.indexOf('void main()')).replace('in vec3 P,W,N,R,A;flat in vec3 C,D,E,LU;','in vec3 P,W,N,R;in vec4 U;flat in vec3 C,D,LU;uniform sampler2D fo;uniform float hl,hf;uniform vec3 skb;')+`void main(){vec3 V=cam-P;float d=length(V);V/=d;vec4 t=texture(fo,U.xy);float k=Q.x;if(k==2.||k==3.){if(t.a<.33)discard;if(k==2.&&Q.w>.5&&R.y>(Q.w>1.5?hf:hl))discard;}
 vec3 n=normalize(N);if(dot(n,V)<0.)n=-n;float sk=k==0.?1.:0.,ao=U.z,w=max(fwidth(R.y),.6*fwidth(R.x)),mot=mod(Q.y,8.),vi=smoothstep(11.,2.5,d);vec3 al;
 if(vi>.01){float h=(k==0.?t.g*.0022:k==2.||k==3.?t.r*.006:t.r*.0085)*vi;vec3 sx=dFdx(P),sy=dFdy(P),r1=cross(sy,n),r2=cross(n,sx);float de=dot(sx,r1);vec3 q=abs(de)*n-sign(de)*(dFdx(h)*r1+dFdy(h)*r2);float l=length(q);if(l>1e-12)n=q/l;}
 if(k==0.){al=t.rgb*mix(vec3(1.),clamp(C/skb,.45,1.45),.62);al=mix(al,al*.30+D*.55,U.w*.62);}else if(k==1.)al=t.rgb;else{float ax=abs(R.x),s=ax>.23&&R.y>.70?1.42-(1.36-R.y)*.9:R.y;vec3 c=k==6.?stoffa(C,D,mot,s,w):C;al=c*t.r*2.;}
 ao=k==0.?ao:mix(.38,1.,ao);al*=mix(k==0.?.62:.50,1.,ao);float wet=rain*.75;al*=1.-.34*wet*(1.-sk);
 vec3 up=sky(vec3(0,1,0),7.),ir=(up*(.52+.48*n.y)+fogC(normalize(vec3(n.x,0.,n.z)+1e-4))*.30*(1.-.5*abs(n.y))+cFl*flash.w*.10)*(.30+.70*smoothstep(0.,.95,ao));
 float ss=sole(W,n,.9),nl0=dot(n,sunDir),nl=mix(max(nl0,0.),max((nl0+.30)/1.30,0.),sk*.55+.18);vec3 su=cSun*(1.1-.88*storm)*.33;ir+=su*.10*(1.-abs(n.y))*max(sunDir.y*3.,.25)*ss;
 float el=length(LU),gl=el*max(dot(n,LU)/max(el,1e-4)*.72+.28,0.);gl=gl*gl/(gl+.25);gl=1.7*gl/(gl+1.2);
 vec3 c=al*(ir+su*nl*ss*mix(1.,ao,.4)+cLam*gl*town*.85+cFl*flash.w*max(dot(n,normalize(flash.xyz+vec3(0,.3,0))),0.)*.30);
 c+=al*sk*vec3(.30,.07,.03)*su*smoothstep(-.35,.15,nl0)*(1.-smoothstep(.15,.55,nl0))*ss; // la pelle si accende al confine dell'ombra
 vec3 fd=vec3(0);if(d<130.)for(int i=0;i<3;i++){vec3 l;vec3 q=lampAt(i,W,l);fd+=q*max(dot(n,l),0.);}c+=al*fd*.32;
 vec3 H=normalize(sunDir+V);float nh=max(dot(n,H),0.);float sp=k==0.?.05*pow(nh,24.):k==1.?.9*pow(nh,180.):k==2.||k==3.?.16*pow(nh,14.):k==9.?.06*pow(nh,40.):.012*pow(nh,8.);c+=su*ss*max(nl0,0.)*sp*(k==2.||k==3.?C*3.+.1:vec3(1));if(k==1.)c+=up*.05;
 float F=pow(1.-max(dot(n,V),0.),4.);c+=up*F*(.05+.25*wet*step(k,9.))*.6*ao;
 o=vec4(mix(c,fogC(-V),1.-exp(-pow(d*fogK,1.15))),1.);}`;
/* ── macchia scura sotto i piedi */
const MACV=`in vec4 m0;uniform vec3 cam;uniform float fogK;out vec2 u;flat out float k;void main(){u=position.xy;vec3 p=vec3(m0.x+position.x*m0.w,m0.y,m0.z+position.y*m0.w);vec4 w=modelMatrix*vec4(p,1.);k=exp(-pow(distance(cam,w.xyz)*fogK,1.15));gl_Position=projectionMatrix*viewMatrix*w;}`;
const MACF=`in vec2 u;flat in float k;out vec4 o;void main(){float r=dot(u,u);if(r>1.)discard;float a=1.-r;o=vec4(0.,0.,0.,a*a*.52*k);}`;
const uTB={value:null},uSl={value:V3(0,1,0)},uPm={value:new T.Matrix4()},uVm={value:new T.Matrix4()},uRes={value:new T.Vector2(1,1)},uPxa={value:.001};
const figM=new T.ShaderMaterial({glslVersion:T.GLSL3,side:T.DoubleSide,uniforms:{...uLu,tB:uTB},vertexShader:FIGV,fragmentShader:FIGF});
const scura={transparent:true,blending:T.CustomBlending,blendSrc:T.ZeroFactor,blendDst:T.OneMinusSrcAlphaFactor,blendSrcAlpha:T.ZeroFactor,blendDstAlpha:T.OneFactor,glslVersion:T.GLSL3};
const ombM=new T.ShaderMaterial({...scura,side:T.DoubleSide,depthWrite:true,depthFunc:T.LessDepth,uniforms:{...uLu,tB:uTB,sl:uSl,pm:uPm,vm:uVm,res:uRes},vertexShader:OMBV,fragmentShader:OMBF});
const macM=new T.ShaderMaterial({...scura,depthWrite:false,side:T.DoubleSide,uniforms:{cam:uCam,fogK:uFog},vertexShader:MACV,fragmentShader:MACF});
/* ── dati */
let J=null,carP=null,pronta=0;const TIPI={},CL={M:{},F:{}},RIP={},SPE=new T.Group();SPE.visible=false;land.add(SPE);
const NI=28,NOMI=['i0','i1','i2','i3','i4','i5','i6'];
function schiera(b,mat,cap){const g=new T.InstancedBufferGeometry();for(const k in b.at)g.setAttribute(k,b.at[k]);g.setIndex(b.ix);const B=new T.InstancedInterleavedBuffer(new Float32Array(cap*NI),NI);B.setUsage(T.DynamicDrawUsage);NOMI.forEach((n,i)=>g.setAttribute(n,new T.InterleavedBufferAttribute(B,4,i*4)));g.instanceCount=0;const m=new T.Mesh(g,mat);m.frustumCulled=false;m.visible=false;return{m,g,B,a:B.array,n:0,cap}}
const chiudi=s=>{s.g.instanceCount=s.n;s.m.visible=s.n>0;if(s.n){s.B.clearUpdateRanges();s.B.addUpdateRange(0,s.n*NI);s.B.needsUpdate=true}};
async function forma(o,ogg){const[P,Q,C,b,w,I]=await Promise.all([unpack(o.p,1/65535),unpack(o.q),unpack(o.c),unpack(o.b),ogg?null:unpack(o.w),unpack(o.i)]);const n=o.n,q4=new Int8Array(n*4),b4=new Uint8Array(n*4),w4=new Uint8Array(n*4);
 for(let i=0;i<n;i++){for(let k=0;k<3;k++){P[i*3+k]=o.lo[k]+(o.hi[k]-o.lo[k])*P[i*3+k];q4[i*4+k]=Q[i*3+k]|0}for(let k=0;k<4;k++){b4[i*4+k]=ogg?(k<2?b[i*2+k]:0):b[i*4+k];w4[i*4+k]=ogg?(k?0:255):w[i*4+k]}}
 // sotto il cappello i capelli rientrano, cosi' non lo bucano: segno 200 (capelli) o 201 (pelle) nel quarto osso, che li' non pesa
 if(!ogg){let y0=9;for(let i=0;i<n;i++)if(C[i*4+3]===4||C[i*4+3]===5)y0=Math.min(y0,P[i*3+1]);for(let i=0;i<n;i++){const k=C[i*4+3],y=P[i*3+1];if(!w4[i*4+3]&&(k===2&&y>y0+.004||k===0&&y>y0+.035))b4[i*4+3]=k?200:201}}
 return{at:{position:new T.BufferAttribute(P,3),normal:new T.BufferAttribute(q4,4,true),col:new T.BufferAttribute(new Uint8Array(C),4,true),bi:new T.BufferAttribute(b4,4),bw:new T.BufferAttribute(w4,4,true)},ix:new T.BufferAttribute(new Uint16Array(I),1)}}
/* quaternioni locali -> matrici delle ossa, una riga per fotogramma e una coi giunti a riposo */
async function ossa(){const nb=24,w=nb*3,H=J.moti.M.n+J.moti.F.n+2+(J.piu?.n||0),D=new Float32Array(w*H*4),pa=J.padri,n=pa.length,R=new Float32Array(n*9),X=new Float32Array(n*3);let r0=0;
 for(const s of J.piu?['M','F','+']:['M','F']){const d=s==='+'?{...J.piu,j:J.moti.M.j}:J.moti[s],[q,bc]=await Promise.all([unpack(d.q,1/4095),unpack(d.b,1/4000)]),K=d.j;
  for(let r=0;r<d.n;r++){for(let i=0;i<n;i++){const a=r*n*3+i*3,x=q[a],y=q[a+1],z=q[a+2],W=Math.sqrt(Math.max(0,1-x*x-y*y-z*z)),m0=1-2*(y*y+z*z),m1=2*(x*y-z*W),m2=2*(x*z+y*W),m3=2*(x*y+z*W),m4=1-2*(x*x+z*z),m5=2*(y*z-x*W),m6=2*(x*z-y*W),m7=2*(y*z+x*W),m8=1-2*(x*x+y*y),j=K[i],o=i*9,p=pa[i];
    if(p<0){R.set([m0,m1,m2,m3,m4,m5,m6,m7,m8],o);for(let k=0;k<3;k++)X[i*3+k]=j[k]+bc[r*3+k]}
    else{const u=p*9,g=K[p],e0=j[0]-g[0],e1=j[1]-g[1],e2=j[2]-g[2];for(let k=0;k<3;k++){const a0=R[u+k*3],a1=R[u+k*3+1],a2=R[u+k*3+2];R[o+k*3]=a0*m0+a1*m3+a2*m6;R[o+k*3+1]=a0*m1+a1*m4+a2*m7;R[o+k*3+2]=a0*m2+a1*m5+a2*m8;X[i*3+k]=X[p*3+k]+a0*e0+a1*e1+a2*e2}}
    for(let k=0;k<3;k++){const t=((r0+r)*w+i*3+k)*4,a0=R[o+k*3],a1=R[o+k*3+1],a2=R[o+k*3+2];D[t]=a0;D[t+1]=a1;D[t+2]=a2;D[t+3]=X[i*3+k]-(a0*j[0]+a1*j[1]+a2*j[2])}}
   for(let k=0;k<3;k++)D[((r0+r)*w+69+k)*4+k]=1}
  if(s==='+')break;K.forEach((j,i)=>D.set(j,((r0+d.n)*w+i*3)*4));RIP[s]=r0+d.n;for(const c in J.clip[s]){const[a,m,f,v,u]=J.clip[s][c];CL[s][c]={r:r0+a,n:m,f,d:m/f,v,u}}r0+=d.n+1}
 if(J.piu)for(const c in J.piu.clip){const[a,m,f,v,u]=J.piu.clip[c];CL.M[c]={r:r0+a,n:m,f,d:m/f,v,u}}
 const t=uTB.value=new T.DataTexture(D,w,H,T.RGBAFormat,T.FloatType);t.minFilter=t.magFilter=T.NearestFilter;t.generateMipmaps=false;t.needsUpdate=true}
/* tipi di figura: maglia vicina, maglia lontana, scheletro */
const LONT={pesca:'uomo_l',uomo:'uomo_l',estate:'uomo_l',donna:'uomo_l',abito:'abito_l',nonna:'abito_l',bimbo:'bimbo_l',bimba:'abito_l'};
async function carica(){const r=await fetch('vita.json');if(!r.ok)throw Error('vita.json '+r.status);J=await r.json();
 // movimenti dei pescatori (pescatori.json): righe in piu' nella stessa tabella; se manca restano i vecchi
 try{const q=await fetch('pescatori.json');if(q.ok){const e=await q.json();J.piu=e;J.presa=e.presa;const c=e.canne;J.canne={};for(const n in c){const t=await unpack(c[n],1);J.canne[n]=Float32Array.from(t,v=>v|0)}}}catch(e){console.warn('pescatori',e.message)}
 await ossa();const FO={};for(const n in J.fig)FO[n]=await forma(J.fig[n]);const og=await forma(J.ogg,1);PEZ.og=og;
 for(const n in LONT)TIPI[n]={n,s:J.fig[n].s,v:schiera(FO[n],figM,mobile?8:14),l:LONT[n]};const LO={};for(const n of new Set(Object.values(LONT)))LO[n]={v:schiera(FO[n],figM,64),m:schiera(FO[n],figM,40),o:schiera(FO[n],ombM,48)};
 const OG={v:schiera(og,figM,24),m:schiera(og,figM,16),o:schiera(og,ombM,24)};for(const n in TIPI){land.add(TIPI[n].v.m)}for(const n in LO){land.add(LO[n].v.m,LO[n].o.m);SPE.add(LO[n].m.m);LO[n].o.m.renderOrder=2}land.add(OG.v.m,OG.o.m);SPE.add(OG.m.m);OG.o.m.renderOrder=2;
 const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);const ma=new T.InstancedBufferAttribute(new Float32Array(64*4),4).setUsage(T.DynamicDrawUsage);g.setAttribute('m0',ma);g.instanceCount=0;const mc=new T.Mesh(g,macM);mc.frustumCulled=false;mc.renderOrder=1;land.add(mc);
 for(const s of[...Object.values(LO).map(q=>q.o),OG.o])s.m.onBeforeRender=(R_,sc,c)=>{const t=R.getRenderTarget();uRes.value.set(t?t.width:W,t?t.height:H);uPm.value.copy(c.projectionMatrix);uVm.value.copy(c.matrixWorldInverse)};
 Object.assign(PEZ,{LO,OG,mc,ma});if(mobile)await compila(land);pronta=1;if(!mobile&&!cfg.senzaVeri)caricaVeri()}
const PEZ={};
const VERI=MO===2?['te1','te2','te3','td1','ta1','ta2','tb1','tg1']:MO===1?['pe1','pe2','uo1','uo2','uo3','do1','do2','no1','bo1']:['pe1','pe2','uo1','uo2','uo3','es1','es2','do1','do2','ab1','ab2','no1','bo1','ba1'],VE=[];
async function caricaVeri(){for(const n of VERI){try{const[r,q]=await Promise.all([fetch(`gente/${n}.json`),fetch(`gente/${n}.webp`)]);if(!r.ok||!q.ok)continue;const o=await r.json(),im=await createImageBitmap(await q.blob(),{imageOrientation:'flipY',premultiplyAlpha:'none',colorSpaceConversion:'none'}),[P,Q,U,C,b,w,I]=await Promise.all([unpack(o.p,1/16383),unpack(o.q),unpack(o.t,65535/4095),unpack(o.c),unpack(o.b),unpack(o.w),unpack(o.i)]),N=o.n,q4=new Int8Array(N*4),c4=new Uint8Array(N*4);
  for(let i=0;i<N;i++){for(let k=0;k<3;k++){P[i*3+k]=o.lo[k]+(o.hi[k]-o.lo[k])*P[i*3+k];q4[i*4+k]=Q[i*3+k]|0}c4[i*4]=C[i*3];c4[i*4+1]=C[i*3+2];c4[i*4+3]=C[i*3+1]}
  const t=new T.Texture(im);t.flipY=false;t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.needsUpdate=true;
  const B={at:{position:new T.BufferAttribute(P,3),normal:new T.BufferAttribute(q4,4,true),col:new T.BufferAttribute(c4,4,true),tu:new T.BufferAttribute(Uint16Array.from(U,v=>Math.round(v)),2,true),bi:new T.BufferAttribute(new Uint8Array(b),4),bw:new T.BufferAttribute(new Uint8Array(w),4,true)},ix:new T.BufferAttribute(N>65535?new Uint32Array(I):new Uint16Array(I),1)};
  const m=new T.ShaderMaterial({glslVersion:T.GLSL3,side:T.DoubleSide,uniforms:{...uLu,tB:uTB,fo:{value:t},hl:{value:o.hl},hf:{value:o.hf??9},skb:{value:MO===2?V3(.195,.077,.033):V3(.53,.25,.14)}},vertexShader:VERV,fragmentShader:VERF}),v=schiera(B,m,10);land.add(v.m);R.initTexture?.(t);VE.push({...o,p:0,q:0,t:0,c:0,b:0,w:0,i:0,n,v});for(const f of F)f.vv=undefined}catch(e){console.warn('gente',n,e.message)}await new Promise(r=>setTimeout(r,30))}}
/* quale corpo vero tocca a questa figura: stesso tipo, i vecchi ai vecchi, chi lavora col grembiule a chi lavora */
function corpoVero(f){const L=VE.filter(q=>q.tipo===f.t.n);if(!L.length)return null;const gr=(f.m>>10)&1;let l=L.filter(q=>!!q.vecchio===!!f.vec);if(!l.length)l=L;const g=l.filter(q=>q.grembiule);if(gr&&g.length)l=g;const q=l[Math.floor(f.se*7919)%l.length];let m=f.m|1<<2;if(q.barba&&(q.n==='pe1'||q.n==='uo2'||q.n==='te2'))m|=8;if(f.t.n==='uomo'&&MO!==1&&(m>>4)&1)m=m&~16|32;if((m>>5)&1)m&=~16;f.mv=m;return q}
/* posto di un giunto nella posa di adesso, nel riferimento della figura (serve ai remi); v: punto portato da quell'osso, a partire dal giunto */
function giunto(f,i,out,v){const t=uTB.value.image.data,w=72,c=CL[f.s][f.clip],q=c.u?Math.min(f.ti*c.f,c.n-1):((f.ti*c.f)%c.n+c.n)%c.n,a=Math.floor(q),k=q-a,g0=J.moti[f.s].j[i]||[0,0,0],j=v?g0.map((x,k)=>x+v[k]):g0,e=[0,0,0];const mi=f.mi<1?f.mi*f.mi*(3-2*f.mi):1;for(const[r,g]of mi<1?[[f.pc,1-mi],[c.r+a,mi]]:[[c.r+a,1-k],[c.r+(c.u?Math.min(a+1,c.n-1):(a+1)%c.n),k]])for(let l=0;l<3;l++){const o=(r*w+i*3+l)*4;e[l]+=g*(t[o]*j[0]+t[o+1]*j[1]+t[o+2]*j[2]+t[o+3])}return out.set(e[0],e[1],e[2]).multiplyScalar(f.k)}
/* ── figure */
const F=[];
const MASK=(...l)=>l.reduce((a,n)=>a|1<<J.mat[n],0);
/* ai tropici si va leggeri: niente giacche, stivali e berretti di lana */
const TROP=MO===2?{pesca:'estate',uomo:'estate',nonna:'abito'}:{};
function figura(tipo,o={}){tipo=NORD[tipo]||TROP[tipo]||tipo;const t=TIPI[tipo],f={t,s:t.s,x:0,y:1.6,z:-50,h:0,k:tipo[0]==='b'?.68:1,gy:1.6,q:null,su:null,clip:'fermo',ti:rnd(9),pc:-1,mi:1,ps:.25,ve:1,ogg:0,m:0,c:[0,0,0,0,0,0,0,0],mo:0,se:Math.random(),lx:0,ly:0,lz:0,lp:1e9,via:0,ro:0,...o};f.r0=rigaDi(f);F.push(f);return f}
const rigaDi=f=>{const c=CL[f.s][f.clip],i=c.u?Math.min(c.n-1,Math.floor(f.ti*c.f)):Math.floor(f.ti*c.f)%c.n;return c.r+i};
/* guardaroba: colori e pezzi per tipo, scelti con un seme cosi' ogni figura resta sempre uguale */
let sv=77;const cz=l=>l[(sv=(sv*16807)%2147483647)%l.length],pz=p=>(sv=(sv*16807)%2147483647)/2147483647<p;
const PELLI=['#c08a68','#b27752','#d0a07c','#9c6642','#dcb392','#c79673'],CHIOME=['#2a1c12','#3d2817','#57402b','#1a1512','#6e5137','#4a2f1c'],BIANCHI=['#8c8781','#cfcac2','#b9b4ab'];
/* Nord: niente abiti estivi. Maglioni, cerate, giacconi chiusi e berretti di lana; NORD dice chi prende il posto di chi */
const NORD=MO===1?{estate:'uomo',abito:'donna',bimba:'bimbo'}:{},NCLIP=MO===1?{camminaD:'cammina',correD:'corre'}:{};
function freddo(t,c,m,mo){const LANA=['#8c2318','#1f3557','#2f4b3b','#d8d2c2','#5a4a3a','#b98a2c','#3c4650','#7a2a3a'],GIA=['#1c2f4c','#7a2018','#2e4636','#c2861f','#3a3f45','#4a3a2c','#1f5a5f','#a8431f'];c[2]=cz(LANA);c[6]=cz(['#1a1816','#3a2a1c','#26302a','#2b2b2d']);
 if(t==='pesca'){c[4]=cz(['#1f2c44','#7d2a22','#3b4a3a','#cfc6b0','#3a4450']);c[5]=cz(['#d9901a','#c8501a','#24476a','#2f5a40','#d9901a','#c23a1e']);m|=MASK('berretto');mo=8+cz([0,1,0,2])}
 else if(t==='uomo'){c[3]=cz(GIA);c[4]=cz(LANA);c[5]=cz(['#23272e','#3b342c','#2c3644','#4a443a']);c[7]='#3a3a38';m|=MASK('berretto');mo=24}
 else if(t==='donna'){c[4]=cz(GIA);c[3]=cz(LANA);c[5]=cz(['#23272e','#2c3644','#3a2f38','#4a443a']);m|=MASK('berretto');mo=cz([0,2,3])}
 else if(t==='nonna'){c[3]=cz(['#5b2f3f','#33405a','#3f4a3c','#6a4a2c']);c[4]=cz(LANA);m|=MASK('berretto')}
 else{c[4]=cz(['#c9352b','#2f7fb5','#e0a021','#3f8a5a','#a8436a']);c[3]=cz(['#1f3a5c','#f2ecdf','#7a2018']);c[5]=cz(['#30405c','#26303a','#5a2a3a']);m|=MASK('berretto');mo=cz([0,3,0])}
 return[m,mo]}
function veste(t,o={}){if(MO===2)return vesteT(t,o);t=NORD[t]||t;const c=[cz(PELLI),cz(CHIOME),'#4a4640','#888','#888','#444','#221a14','#777'];let m=MASK('capelli'),mo=0;
 if(t==='pesca'){c[4]=cz(['#1f2c44','#7d2a22','#3b4a3a','#cfc6b0','#2d5168']);c[3]=cz(['#d9d4c6','#c9c2b0']);c[5]=cz(['#d99a1c','#cf5a1a','#2c5a7a','#3c5b45','#d99a1c']);c[6]=cz(['#1c2a22','#2b2b2d','#8a7a22']);c[2]=cz(['#8c2318','#22304a','#2f4b3b','#5a5148']);mo=8+cz([0,1,0]);if(pz(.75))m|=MASK('berretto');if(pz(.5)){m|=MASK('barba');if(pz(.5))c[1]=cz(BIANCHI)}}
 if(t==='uomo'){c[3]=cz(['#2f3a45','#5a4632','#3d4a38','#6b6a66','#1f2a3c','#7a6a50']);c[4]=cz(['#d8d5cc','#8aa3b8','#b0563c','#e5e1d6','#5a6f86']);c[5]=cz(['#3b4356','#4a4238','#2b2f36','#6f6655']);c[2]=cz(['#4a4640','#2c3444','#6a5a44']);mo=cz([0,0,5,2]);if(o.vecchio){c[1]=cz(BIANCHI);m|=MASK('berretto');if(pz(.4))m|=MASK('barba')}else{if(pz(.25))m|=MASK('berretto');if(pz(.35))m|=MASK('barba')}}
 if(t==='estate'){c[4]=cz(['#e8e6df','#3f6f94','#b8442f','#d7b24a','#5c7f5a','#2c3a4c','#e8e6df']);c[3]=cz(['#24406a','#e9e4d8','#8c2f28']);c[5]=cz(['#8a7d66','#3a4a66','#b7ab90','#4c4a46']);c[2]='#d6bb82';c[7]='#e9e6de';mo=cz([0,0,1,4,2]);if(pz(.25))m|=MASK('paglia');if(o.lavoro){m|=MASK('grembiule');mo=0;c[4]='#e8e6df';c[7]=o.lavoro===2?'#1d1d20':cz(['#e9e6de','#2c4a6b','#35543f']);c[5]='#2b2d33'}}
 if(t==='donna'){c[4]=cz(['#efe9dd','#b9485a','#3f7f86','#d98a3a','#7c5a8c','#e8e6df']);c[3]=cz(['#24406a','#f2ecdf','#7a2c34']);c[5]=cz(['#39507a','#d9d3c4','#2a2c33','#8d7a5c','#39507a']);c[6]=cz(['#7a4a2a','#d8d2c4','#26221e']);c[7]=cz(['#7a4a2a','#2f2620','#b98a4a']);mo=cz([0,1,0,3,5]);if(pz(.6))m|=MASK('borsa')}
 if(t==='abito'){c[4]=cz(['#c8432f','#2f6f9f','#ead9bd','#3f7a5a','#d99a2c','#8a3f6a']);c[3]=cz(['#f4ead6','#c23b4a','#f0d9a0']);c[2]='#dcc592';c[6]=cz(['#b08a5a','#e6dfd0','#3a2a20']);mo=cz([3,0,3,1]);if(pz(.45))m|=MASK('paglia')}
 if(t==='nonna'){c[1]=cz(BIANCHI);c[3]=cz(['#5b2f3f','#33405a','#4e5a48','#6a5a6a']);c[4]='#ddd6c8';c[5]=cz(['#26272c','#3a3440','#2c3a34']);c[7]=cz(['#2a2220','#6a3a2a']);mo=24;if(pz(.7))m|=MASK('borsa')}
 if(t==='bimbo'){c[4]=cz(['#e0a021','#c9352b','#2f7fb5','#57a05a','#e8e6df']);c[3]=cz(['#f2ecdf','#1f3a5c','#f0c030']);c[5]=cz(['#30405c','#6f6a55','#8a3a30']);c[2]=cz(['#b8322c','#2a5a9a','#e0b030']);c[6]=cz(['#e0ddd4','#b8322c']);mo=cz([4,1,0,4]);if(pz(.45))m|=MASK('berretto')}
 if(t==='bimba'){c[4]=cz(['#e36a86','#f1c23f','#7fb3d9','#e8e2d6','#a86ab0']);c[3]=cz(['#fbf3e0','#c23b4a','#3f7f86']);c[6]=cz(['#d8d2c4','#b0485a']);mo=cz([3,0,1])}
 if(MO===1)[m,mo]=freddo(t,c,m,mo);
 return{c:c.map(colo),m,mo,vec:o.vecchio||t==='nonna'?1:0}}
/* Baia Coralina: camicie a fiori e a righe, calzoncini di lino, vestiti accesi, cappelli di paglia */
const PELLI_T=['#7a4e33','#5e3a26','#8f6040','#6b4430','#a87350','#4a2e20','#b98560'],CHIOME_T=['#17110d','#1d1512','#2a1c12','#3a2a1c'];
function vesteT(t,o){const o0=t;t=TROP[t]||t;const v=o.vecchio||o0==='nonna',c=[cz(pz(.80)?PELLI_T:PELLI),v?cz(BIANCHI):cz(CHIOME_T),'#d8bd84','#f0ead8','#e8e6df','#8a7d66','#6a4a30','#e9e2cf'];let m=MASK('capelli'),mo=0;
 if(t==='estate'){c[4]=cz(['#e2553a','#1f8fa3','#f2c230','#3f9a5a','#f6efdc','#f07a3c','#2f6fa8','#f6efdc','#d94f8a']);c[3]=cz(['#f6efdc','#f2c230','#1f5f7a','#f6efdc','#e2553a']);c[5]=cz(['#cbb994','#e4d9bd','#6f8a96','#b9a27a','#3f5f7a','#d9cfb8']);c[6]=cz(['#7a5230','#5a3a24','#a87a4a']);mo=cz([3,3,1,0,3,2]);if(o0==='pesca'){c[4]=cz(['#e9e2cf','#6f9fb0','#d9c79a','#8fae9a','#c9684a']);mo=cz([0,1,0]);if(pz(.80))m|=MASK('paglia')}else if(pz(v?.8:.42))m|=MASK('paglia');if(o.lavoro){m|=MASK('grembiule');mo=0;c[4]='#f6efdc';c[7]=o.lavoro===2?'#1f6f6a':cz(['#e9e6de','#1f8fa3','#e2553a'])}}
 if(t==='donna'){c[4]=cz(['#f6efdc','#e2553a','#f2c230','#1f8fa3','#d94f8a','#7ac0a0']);c[3]=cz(['#f6efdc','#1f5f7a','#e2553a']);c[5]=cz(['#e4d9bd','#5f8fa8','#f0e8d2','#c98a5a']);c[6]=cz(['#8a5a34','#d8c8a4']);c[7]=cz(['#c9a062','#8a5a34']);mo=cz([3,1,0,3]);if(pz(.45))m|=MASK('borsa')}
 if(t==='abito'){c[4]=cz(['#e2553a','#1f8fa3','#f2c230','#d94f8a','#f6efdc','#3f9a5a','#f07a3c']);c[3]=cz(['#f6efdc','#f2c230','#e2553a','#f6efdc']);c[2]='#e0c58a';c[6]=cz(['#a87a4a','#e6dfd0']);mo=cz([3,3,0,1]);if(pz(.62))m|=MASK('paglia')}
 if(t==='bimbo'){c[4]=cz(['#f2c230','#e2553a','#1f8fa3','#7ac0a0','#f6efdc']);c[3]=cz(['#f6efdc','#1f5f7a','#e2553a']);c[5]=cz(['#3f6f9a','#c9482f','#e4d9bd']);c[6]=cz(['#8a5a34','#6a4a30']);mo=cz([4,1,0,4])}
 if(t==='bimba'){c[4]=cz(['#d94f8a','#f2c230','#7fd0c0','#f6efdc','#f07a3c']);c[3]=cz(['#f6efdc','#e2553a','#1f8fa3']);c[6]=cz(['#d8c8a4','#a87a4a']);mo=cz([3,0,3])}
 return{c:c.map(colo),m,mo,vec:o.vecchio||t==='nonna'?1:0}}
/* cambia movimento con un passaggio morbido */
function fa(f,clip,ps=.28,t0){if(!CL[f.s][clip])clip=NCLIP[clip]||'fermo';if(f.clip===clip)return;f.pc=rigaDi(f);f.clip=clip;f.mi=0;f.ps=ps;f.ti=t0??(CL[f.s][clip].u?0:rnd(CL[f.s][clip].d))}
/* luce dei lampioni nel posto dove si trova la figura */
let LAMP=[];
function lume(f,x,y,z){let a=0,b=0,c=0,e=0;for(const l of LAMP){const X=l[0]-x,Z=l[2]-z,h=X*X+Z*Z;if(h>420)continue;const Y=l[1]-y-1.1,d2=h+Y*Y,w=l[3]*11/(d2+3)/Math.sqrt(d2);a+=X*w;b+=Y*w;c+=Z*w}f.lx=a;f.ly=b;f.lz=c}
function scrivi(s,f,ra,rb,mi,x,y,z,Q,M=f.m){if(s.n>=s.cap)return;const a=s.a,o=s.n++*NI,c=f.c;a[o]=x;a[o+1]=y;a[o+2]=z;a[o+3]=f.k;a[o+4]=Q.x;a[o+5]=Q.y;a[o+6]=Q.z;a[o+7]=Q.w;a[o+8]=ra;a[o+9]=rb;a[o+10]=mi;a[o+11]=M;for(let i=0;i<8;i++)a[o+12+i]=c[i];a[o+20]=f.mo;a[o+21]=f.se;a[o+22]=RIP[f.s];a[o+23]=f.ogg;a[o+24]=f.lx;a[o+25]=f.ly;a[o+26]=f.lz;a[o+27]=f.gy}
const cL=V3(),fL=V3();let giro=0;
function disponi(dt){const{LO,OG,mc,ma}=PEZ;cL.copy(camera.position);land.worldToLocal(cL);fL.set(0,0,-1).applyQuaternion(camera.quaternion);{const c=Math.cos(-land.rotation.y),s=Math.sin(-land.rotation.y),x=fL.x*c+fL.z*s;fL.z=-fL.x*s+fL.z*c;fL.x=x}
 uSl.value.copy(sunDir).applyAxisAngle(UP,-land.rotation.y);const bas=mobile||lv>=5,dv=bas?20:lv>=3?32:46,dv2=dv*dv,dr=VE.length&&!bas?lv<=1?34:lv<=3?24:14:0,dr2=dr*dr,so=sunDir.y>.03&&S.storm<.6&&!bas;
 for(const n in TIPI)TIPI[n].v.n=0;for(const q of VE)q.v.n=0;for(const n in LO)LO[n].v.n=LO[n].m.n=LO[n].o.n=0;OG.v.n=OG.m.n=OG.o.n=0;let nm=0;giro++;
 for(let i=0;i<F.length;i++){const f=F[i];if(f.via)continue;const c=CL[f.s][f.clip];f.ti+=dt*f.ve;let ra,rb,mi;
  if(f.mi<1){f.mi=Math.min(1,f.mi+dt/f.ps);ra=f.pc;rb=rigaDi(f);mi=f.mi*f.mi*(3-2*f.mi)}
  else{let q=f.ti*c.f;if(c.u){q=Math.min(q,c.n-1);const a=Math.floor(q);ra=c.r+a;rb=c.r+Math.min(a+1,c.n-1);mi=q-a}else{const a=Math.floor(q);ra=c.r+a%c.n;rb=c.r+(a+1)%c.n;mi=q-a}}
  let x=f.x,y=f.y,z=f.z,Q=Qt;if(f.su){const m=f.su;Vt.set(f.x,f.y,f.z).applyMatrix4(m.matrix);x=Vt.x;y=Vt.y;z=Vt.z;Qu.setFromAxisAngle(UP,f.h);Q.copy(m.quaternion).multiply(Qu)}else Q.setFromAxisAngle(UP,f.h);
  if((x-f.px)**2+(z-f.pz)**2>.2||f.px===undefined){f.px=x;f.pz=z;lume(f,x,y,z)}
  const X=x-cL.x,Y=y+.9-cL.y,Z=z-cL.z,d2=X*X+Y*Y+Z*Z,l=LO[f.t.l];f.d2=d2;
  if(X*fL.x+Y*fL.y+Z*fL.z>-2.5){if(d2<dr2&&f.vv===undefined)f.vv=corpoVero(f);if(d2<dr2&&f.vv&&f.vv.v.n<f.vv.v.cap)scrivi(f.vv.v,f,ra,rb,mi,x,y,z,Q,f.mv);else if(d2<dv2)scrivi(f.t.v,f,ra,rb,mi,x,y,z,Q);else scrivi(l.v,f,ra,rb,mi,x,y,z,Q);if(f.ogg)scrivi(OG.v,f,ra,rb,mi,x,y,z,Q);
   if(d2<5200&&!f.su){if(so&&!f.no){scrivi(l.o,f,ra,rb,mi,x,y,z,Q);if(f.ogg)scrivi(OG.o,f,ra,rb,mi,x,y,z,Q)}if(nm<64){ma.setXYZW(nm++,x,f.gy+.012,z,f.k*(f.larga||.42))}}}
  if(G.mir&&(z>-52||f.su)&&d2<9000){scrivi(l.m,f,ra,rb,mi,x,y,z,Q);if(f.ogg)scrivi(OG.m,f,ra,rb,mi,x,y,z,Q)}}
 for(const n in TIPI)chiudi(TIPI[n].v);for(const q of VE)chiudi(q.v);for(const n in LO){chiudi(LO[n].v);chiudi(LO[n].m);chiudi(LO[n].o)}chiudi(OG.v);chiudi(OG.m);chiudi(OG.o);mc.geometry.instanceCount=nm;mc.visible=nm>0;ma.needsUpdate=true}
/* nel riflesso: solo le figure leggere */
{const m0=G.mirFx;G.mirFx=v=>{m0(v);if(!v&&minuti.length){const c=camera.position,k=Math.hypot(c.x,c.z)<(mobile?190:330);for(const m of minuti)m.visible=k}SPE.visible=!!v;if(!pronta)return;for(const n in TIPI)TIPI[n].v.m.visible=!v&&TIPI[n].v.n>0;for(const q of VE)q.v.m.visible=!v&&q.v.n>0;for(const n in PEZ.LO){PEZ.LO[n].v.m.visible=!v&&PEZ.LO[n].v.n>0;PEZ.LO[n].o.m.visible=!v&&PEZ.LO[n].o.n>0}PEZ.OG.v.m.visible=!v&&PEZ.OG.v.n>0;PEZ.OG.o.m.visible=!v&&PEZ.OG.o.n>0;PEZ.mc.visible=!v}}
/* ── avvio e passo */
const avvia=()=>carP??=carica().catch(e=>{console.warn('vita',e.message)});
G.ogni.push(dt=>{if(!portP||!PORT?.ready)return;if(!carP)avvia();if(!pronta||!land.visible)return;if(!LAMP.length)LAMP=PORT.lamps.filter(l=>l[2]>-90&&Math.abs(l[0])<120);VITA.muovi?.(dt);disponi(dt)});
/* il vertice dell'oggetto n piu' lontano dal suo osso */
function punta(n){const P=PEZ.og.at.position.array,b=PEZ.og.at.bi.array;let m=-1,r=null;for(let i=0;i<P.length/3;i++)if(b[i*4+1]===n){const d=P[i*3]**2+P[i*3+1]**2+P[i*3+2]**2;if(d>m){m=d;r={o:b[i*4],v:[P[i*3],P[i*3+1],P[i*3+2]]}}}return r}
return{punta,uPxa,get presa(){return J?.presa},F,figura,fa,veste,avvia,colo,MASK,CL,PEZ,TIPI,VE,giunto,get J(){return J},get pronta(){return pronta}}})();

/* ───────── Chi vive in porto: dove si cammina, chi fa cosa, quando ci si ripara ───────── */
const BORGO=G.borgo=(()=>{
const{F,figura,fa,veste,CL}=VITA,A=[],BA=[],MZ=[],ro=land.rotation.y;let V=null,pr=0,vista=0,mal=0,notte=0,meta=0,tpo=0,SEDH=.44;
const PI2=Math.PI*2,scelto=l=>l[Math.random()*l.length|0],dd=(a,b,c,d)=>Math.hypot(a-c,b-d);
/* ── griglia della banchina: 1 = libero e raggiungibile */
let x0,z0,gp,nx,nz,LIB,LAR,LIBM;
function griglia(g){({x0,z0,p:gp,nx,nz}=g);const b=Uint8Array.from(atob(g.b),c=>c.charCodeAt(0)),N=nx*nz,L=new Uint8Array(N),K=new Int32Array(N);for(let i=0;i<N;i++)L[i]=(b[i>>3]>>(7-(i&7)))&1?0:1;let bm=0,bn=0,n=0;const q=[];
 for(let s=0;s<N;s++)if(L[s]&&!K[s]){n++;let c=0;q.length=0;q.push(s);K[s]=n;while(q.length){const a=q.pop(),x=a%nx;c++;for(const o of[x?a-1:-1,x<nx-1?a+1:-1,a-nx,a+nx])if(o>=0&&o<N&&L[o]&&!K[o]){K[o]=n;q.push(o)}}if(c>bn){bn=c;bm=n}}
 LIB=new Uint8Array(N);LAR=new Uint8Array(N);for(let i=0;i<N;i++)LIB[i]=K[i]===bm?1:0;largo()}
/* distanza dagli ingombri in celle (fino a 4) e corsia per i mezzi, larga almeno 75 cm per parte */
function largo(){const N=nx*nz;for(let i=0;i<N;i++)LAR[i]=LIB[i]?9:0;for(let k=1;k<5;k++)for(let i=0;i<N;i++)if(LAR[i]===9){const x=i%nx;if(!x||x===nx-1||i<nx||i>=N-nx||LAR[i-1]===k-1||LAR[i+1]===k-1||LAR[i-nx]===k-1||LAR[i+nx]===k-1||k>1&&(LAR[i-nx-1]===k-1||LAR[i-nx+1]===k-1||LAR[i+nx-1]===k-1||LAR[i+nx+1]===k-1))LAR[i]=k}for(let i=0;i<N;i++)if(LAR[i]===9)LAR[i]=5;LIBM=new Uint8Array(N);for(let i=0;i<N;i++)LIBM[i]=LAR[i]>1?1:0;{const K=new Uint8Array(N),q=[];let bn=0,bs=0;const riemp=(s,v)=>{let c=0;q.push(s);K[s]=v;while(q.length){const a=q.pop(),x=a%nx;c++;for(const o of[x?a-1:-1,x<nx-1?a+1:-1,a-nx,a+nx])if(o>=0&&o<N&&LIBM[o]&&K[o]!==v){K[o]=v;q.push(o)}}return c};for(let s=0;s<N;s++)if(LIBM[s]&&!K[s]){const c=riemp(s,1);if(c>bn){bn=c;bs=s}}riemp(bs,2);for(let i=0;i<N;i++)LIBM[i]=K[i]===2?1:0}}
const cel=(x,z)=>{const i=Math.floor((x-x0)/gp),j=Math.floor((z-z0)/gp);return i<0||j<0||i>=nx||j>=nz?-1:j*nx+i},cx=i=>x0+(i%nx+.5)*gp,cz=i=>z0+(Math.floor(i/nx)+.5)*gp;
function vicina(x,z,M=LIB,r=14){let b=-1,bd=1e9;const i0=Math.floor((x-x0)/gp),j0=Math.floor((z-z0)/gp);for(let j=Math.max(0,j0-r);j<=Math.min(nz-1,j0+r);j++)for(let i=Math.max(0,i0-r);i<=Math.min(nx-1,i0+r);i++){const k=j*nx+i;if(M[k]){const d=(i-i0)**2+(j-j0)**2;if(d<bd){bd=d;b=k}}}return b}
const vede=(x,z,X,Z,M)=>{const d=dd(x,z,X,Z),n=Math.ceil(d/.22);for(let i=1;i<n;i++){const k=cel(x+(X-x)*i/n,z+(Z-z)*i/n);if(k<0||!M[k]||M===LIB&&LAR[k]<2)return false}return true};
/* strada piu' corta che sta larga dagli ostacoli, poi tesa come un filo */
let gS,gT,gP,gF,giroA=0,MUC=[];
function rotta(x,z,X,Z,M=LIB){const a=vicina(x,z,M),b=vicina(X,Z,M);if(a<0||b<0)return null;const N=nx*nz;gS??=new Float32Array(N);gT??=new Int32Array(N);gP??=new Int32Array(N);gF??=new Float32Array(N);giroA++;MUC.length=0;const bx=b%nx,bz=b/nx|0,h=i=>{const u=Math.abs(i%nx-bx),v=Math.abs((i/nx|0)-bz);return Math.max(u,v)+.414*Math.min(u,v)};
 const su=i=>{let k=MUC.length;MUC.push(i);while(k){const p=(k-1)>>1;if(gF[MUC[p]]<=gF[i])break;MUC[k]=MUC[p];k=p}MUC[k]=i},giu=()=>{const r=MUC[0],l=MUC.pop();if(MUC.length){let k=0;for(;;){let c=k*2+1;if(c>=MUC.length)break;if(c+1<MUC.length&&gF[MUC[c+1]]<gF[MUC[c]])c++;if(gF[MUC[c]]>=gF[l])break;MUC[k]=MUC[c];k=c}MUC[k]=l}return r};
 gS[a]=0;gT[a]=giroA;gP[a]=-1;gF[a]=h(a);su(a);let ok=0;while(MUC.length){const i=giu();if(i===b){ok=1;break}const u=i%nx,v=i/nx|0;for(let e=-1;e<2;e++)for(let f=-1;f<2;f++){if(!e&&!f)continue;const U=u+e,W=v+f;if(U<0||W<0||U>=nx||W>=nz)continue;const j=W*nx+U;if(!M[j]||e&&f&&(!M[v*nx+U]||!M[W*nx+u]))continue;const g=gS[i]+(e&&f?1.414:1)*(1+(LAR[j]<2?1.6:LAR[j]<3?(M===LIB?.35:.9):0));if(gT[j]!==giroA||g<gS[j]-1e-4){gT[j]=giroA;gS[j]=g;gP[j]=i;gF[j]=g+h(j);su(j)}}}
 if(!ok)return null;const P=[];for(let i=b;i>=0;i=gP[i])P.push([cx(i),cz(i)]);P.reverse();const Q=[];let i=0;while(i<P.length-1){let j=Math.min(P.length-1,i+40);while(j>i+1&&!vede(P[i][0],P[i][1],P[j][0],P[j][1],M))j--;Q.push(P[j]);i=j}if(!Q.length)Q.push(P[0]);return Q}
/* ── posti dove andare: panchine, tavoli, clienti dei banchi, porte, ciglio della banchina */
const PO={panca:[],tavolo:[],cliente:[],porta:[],ciglio:[],spiazzo:[]};
const prendi=(l,p)=>{const q=l.filter(o=>!o.o);if(!q.length)return null;const o=scelto(q);o.o=p;p.pos=o;return o},lascia=p=>{if(p.pos){p.pos.o=null;p.pos=null}};
/* ── attori */
const UOM={pesca:1,uomo:1,estate:1,bimbo:1};
function attore(t,o={}){const f=figura(t,{...veste(t,o.v||{}),...o.f});if(o.m)f.m|=o.m;const p={f,st:'sta',via:null,k:0,t:rnd(9,1),h:null,sc:0,vv:0,sol:0,rt:0,cam:o.v?.vecchio?'bastone':t==='nonna'?'calmo':UOM[t]?(Math.random()<.6?'cammina':'calmo'):(Math.random()<.7?'camminaD':'calmo'),ve:t==='nonna'||o.v?.vecchio?rnd(.92,.8):rnd(1.3,1.08),...o};if(o.v?.vecchio)f.ogg=3;if(o.k)f.k*=o.k;else f.k*=rnd(1.05,.95);A.push(p);return p}
const orl=(p,x,z,h,y=1.6)=>{const f=p.f;f.x=x;f.z=z;f.y=f.gy=y;if(h!==undefined)f.h=h;f.px=undefined};
function vai(p,x,z,poi,cl,M){const v=rotta(p.f.x,p.f.z,x,z,M);p.poi=poi;if(!v){p.st='sta';p.t=3;return 0}return segue(p,v,cl)}
function segue(p,v,cl){p.via=v;p.k=0;p.st='va';p.h=null;p.cl=cl||p.cam;p.vv=0;return 1}
const oggA=p=>{const f=p.f;f.ogg=p.st==='va'?(p.cl==='ombrello'?9:p.cl==='porta'?2:p.cl==='spinge'?13:p.cl==='vassoio'?12:p.cl==='bastone'?3:p.cl==='messaggia'?5:p.cl===p.cam&&p.sporta?14:0):f.clip==='bastone'?3:f.clip==='ombrello'?9:(p.og&&f.clip===p.og[0]?p.og[1]:p.sporta&&f.clip==='fermo'?14:0)};
function passo(p,dt){const f=p.f,q=p.via[p.k],ul=p.k===p.via.length-1,dx=q[0]-f.x,dz=q[1]-f.z,d=Math.hypot(dx,dz);
 if(d<(ul?.10:.42)||ul&&d<.5&&Math.sin(f.h)*dx+Math.cos(f.h)*dz<0){if(!ul){p.k++;return}p.st='sta';p.via=null;p.sol=0;f.ve=1;const g=p.poi;p.poi=null;g?.(p);return}
 let cl=p.cl;if(piove>.22&&cl===p.cam&&cl!=='bastone')cl='ombrello';if(f.clip!==cl)fa(f,cl,.32);if(cl!==p.cl)f.ogg=9;const c=CL[f.s][f.clip],e=wrapA(Math.atan2(dx,dz)+p.sc-f.h),va=clamp(1.2-Math.abs(e)*.95,.10,1)*(ul?clamp(d*1.8+.25,.25,1):1);p.vv+=(va-p.vv)*(1-Math.exp(-dt*5));
 f.h+=clamp(e*5,-3.3,3.3)*dt;const ve=(c.v>3?p.vc||.72:p.ve)*Math.max(.12,p.vv);f.ve=ve;const s=Math.min(d,c.v*f.k*ve*dt);f.x+=Math.sin(f.h)*s;f.z+=Math.cos(f.h)*s;const Y=q[2]??1.6;f.y+=(Y-f.y)*Math.min(1,s/Math.max(d,.05)*1.6);f.gy=f.y;
 // ci si scansa: chi e' vicino e davanti fa piegare un poco
 if((p.n=(p.n||0)+1)%9===0){p.sc*=.6;for(const o of F){if(o===f||o.via||o.su)continue;const X=o.x-f.x,Z=o.z-f.z,r=X*X+Z*Z;if(r<1.5&&r>.0001&&o!==p.duo?.f&&o!==p.capo?.f){const a=Math.sin(f.h)*X+Math.cos(f.h)*Z,l=Math.cos(f.h)*X-Math.sin(f.h)*Z;if(a>0){const k=cel(f.x-Math.cos(f.h)*Math.sign(l)*.6,f.z+Math.sin(f.h)*Math.sign(l)*.6);p.sc=p.m||k>=0&&LIB[k]?-Math.sign(l||1)*.75:0}}}}}
const ferma=(p,cl,t,h)=>{p.st='sta';p.t=t;if(h!==undefined)p.h=h;fa(p.f,cl,.4);p.f.ve=rnd(1.06,.92)};
/* sedersi: si arriva davanti, ci si gira, si scende sul sedile */
function siedi(p,s,cl,t){const f=p.f;p.st='siede';p.se=s;p.fase=0;p.scl=cl;p.st0=t}
function sedendo(p,dt){const f=p.f,s=p.se;if(p.fase===0){const e=wrapA(s.h-f.h);f.h+=clamp(e*6,-3,3)*dt;fa(f,'fermo',.3);if(Math.abs(e)<.08){p.fase=1;p.u=0;p.a=[f.x,f.z];fa(f,'siedi',.2,0)}}
 else if(p.fase===1){p.u=Math.min(1,p.u+dt/1.15);const k=p.u*p.u*(3-2*p.u);f.x=lerp(p.a[0],s.x,k);f.z=lerp(p.a[1],s.z,k);f.y=lerp(1.6,s.y+s.a-SEDH,k);if(p.u>=1){p.fase=2;fa(f,p.scl,.4);p.t=p.st0}}
 else if(p.fase===2){if((p.t-=dt)<0){p.fase=3;p.u=0;p.a=[f.x,f.z,f.y];fa(f,'alzati',.25,0)}}
 else{p.u=Math.min(1,p.u+dt/1.1);const k=p.u*p.u*(3-2*p.u),X=s.x+Math.sin(s.h)*.62,Z=s.z+Math.cos(s.h)*.62;f.x=lerp(p.a[0],X,k);f.z=lerp(p.a[1],Z,k);f.y=lerp(p.a[2],s.yy??1.6,k);if(p.u>=1){f.y=s.yy??1.6;lascia(p);p.st='sta';p.t=0;fa(f,'fermo',.3)}}}
function entra(p,d,t){const f=p.f;p.h=null;p.st='dentro';f.via=1;p.t=t;p.por=d;lascia(p)}
function esci(p){const l=PO.porta.filter(d=>d!==p.por);const d=scelto(l.length?l:PO.porta);orl(p,d.x,d.z,d.h);p.f.via=0;p.st='sta';p.t=.1;fa(p.f,'fermo',.1);p.f.ve=1}
/* chi passeggia sceglie sempre qualcosa di nuovo da fare */
function passeggia(p){lascia(p);const r=Math.random();let o;
 if(r<.20&&(o=prendi(PO.panca,p)))return vai(p,o.x+Math.sin(o.h)*.62,o.z+Math.cos(o.h)*.62,p=>siedi(p,o,scelto(['siede','siede','legge','siedep']),rnd(55,22)));
 if(r<.40&&!notte&&(o=prendi(PO.cliente,p)))return vai(p,o.x,o.z,p=>ferma(p,scelto(['fermo','conserte','cenno','parla']),rnd(16,7),o.h));
 if(r<.56){o=scelto(PO.porta);return vai(p,o.x,o.z,p=>entra(p,o,rnd(30,8)))}
 if(r<.76&&(o=prendi(PO.ciglio,p)))return vai(p,o.x,o.z,p=>ferma(p,scelto(['fermo','conserte','telefono','dietro','saluta']),rnd(24,9),o.h));
 o=scelto(PO.spiazzo);const X=clamp(o.x,p.f.x-48,p.f.x+48);return vai(p,X,o.z,p=>Math.random()<.5?passeggia(p):ferma(p,scelto(['fermo','telefono','ascolta']),rnd(9,3)))}
/* il compagno sta di fianco al capo e quando ci si ferma si guardano */
function accanto(p,dt){const c=p.capo,f=p.f,g=c.f;if(g.via){if(!f.via&&dd(f.x,f.z,g.x,g.z)<4){f.via=1}return}if(f.via){f.via=0;orl(p,g.x+Math.cos(g.h)*.6*p.lato,g.z-Math.sin(g.h)*.6*p.lato,g.h,g.y)}
 if(c.st==='va'){let X=g.x+Math.cos(g.h)*.62*p.lato,Z=g.z-Math.sin(g.h)*.62*p.lato;if(!p.m&&!LIB[Math.max(0,cel(X,Z))]){X=g.x-Math.sin(g.h)*.85;Z=g.z-Math.cos(g.h)*.85}const v=CL[g.s][c.cl].v*g.k*g.ve;const dx=X-f.x+Math.sin(g.h)*.9,dz=Z-f.z+Math.cos(g.h)*.9,al=(X-f.x)*Math.sin(g.h)+(Z-f.z)*Math.cos(g.h),e=wrapA(Math.atan2(dx,dz)-f.h),cl=piove>.22&&p.cam!=='bastone'?'ombrello':p.cam;if(f.clip!==cl)fa(f,cl,.35);f.ogg=cl==='ombrello'?9:cl==='bastone'?3:0;f.h+=clamp(e*4,-3,3)*dt;const s=clamp(v*(1+al*1.1),0,1.9);f.ve=s/(CL[f.s][f.clip].v*f.k);f.x+=Math.sin(f.h)*s*dt;f.z+=Math.cos(f.h)*s*dt;f.y+=(g.y-f.y)*Math.min(1,dt*4);f.gy=f.y;p.pq=0}
 else if(c.st==='sta'){const h=Math.atan2(g.x-f.x,g.z-f.z);if(!p.pq){p.pq=1;p.t=0;f.ve=1}const e=wrapA(h+.35*p.lato-f.h);if(Math.abs(e)>.06)f.h+=clamp(e*3,-2.4,2.4)*dt;if((p.t-=dt)<0){p.t=rnd(8,4);p.tu=!p.tu;f.ogg=0;fa(f,p.tu?'parla':'ascolta',.45);if(g.clip!=='bastone'&&!c.og)fa(g,p.tu?'ascolta':'parla',.45);c.f.ogg=0;c.h=Math.atan2(f.x-g.x,f.z-g.z)-.35*p.lato}}
 else if(f.clip!=='fermo'){fa(f,'fermo',.4);f.ve=1;f.ogg=0}}
/* ── ripararsi: chi e' fuori corre alla porta piu' vicina, poi quando schiarisce torna al suo posto */
function fuga(p){const f=p.f;p.fu=1;p.sal=null;lascia(p);if(p.fisso==='balcone'||f.su){f.via=1;p.st='dentro';p.t=1e9;return}let da=[f.x,f.z],v=[];if(p.m){const M=p.m,i=vicM(M,f.x,f.z);for(let k=i;k>=0;k--)v.push([M[k][0],M[k][1],M[k][2]]);da=[M[0][0],M[0][1]]}else if(p.posto){const k=vicina(f.x,f.z);v.push([cx(k),cz(k)]);da=v[0]}
 let b=null,bd=1e9;for(const d of PO.porta){const e=dd(da[0],da[1],d.x,d.z);if(e<bd){bd=e;b=d}}const r=rotta(da[0],da[1],b.x,b.z);if(r)v.push(...r);if(f.y>1.6&&!p.m||f.y<1.55)f.y=1.6;p.vc=rnd(.86,.66);segue(p,v,v.length?(CL[f.s].ripara&&Math.random()<.6?'ripara':UOM[f.t.n]?'corre':'correD'):0);if(f.t.n==='nonna'||p.v?.vecchio)p.cl=p.cam,p.ve=1.45;f.ogg=0;p.poi=p=>{entra(p,b,1e9);p.fu=2}}
const vicM=(M,x,z)=>{let b=0,e=1e9;M.forEach((q,i)=>{const d=dd(q[0],q[1],x,z);if(d<e){e=d;b=i}});return b};
/* rimette ciascuno al proprio posto senza attese (quando il porto appare) */
function posa(p){const f=p.f;p.fu=0;p.sal=null;lascia(p);p.via=null;p.poi=null;f.ve=1;if(p.off){f.via=1;return}if(p.sg&&notte||mal&&p.fisso!=='dentro'){f.via=1;p.st='dentro';p.t=1e9;p.fu=2;return}f.via=0;f.ogg=0;p.inizio?.(p)}
function torna(p){p.fu=0;const f=p.f;f.ogg=0;if(p.fisso==='balcone'||f.su){f.via=0;p.inizio(p);return}esci(p);if(p.posto){const q=p.posto;vai(p,q[0]+Math.sin(q[2])*(q[4]?.6:0),q[1]+Math.cos(q[2])*(q[4]?.6:0),p=>p.inizio(p))}else if(p.m)p.inizio(p);else p.t=.2}
/* ── un posto fisso: clip che si alternano, ognuna col suo oggetto */
function stab(t,x,z,h,cl,o={}){const p=attore(t,o);p.posto=[x,z,h,o.y??1.6,0];p.cl0=cl;p.inizio=p=>{orl(p,x,z,h,o.y??1.6);if(o.gy!==undefined)p.f.gy=o.gy;p.st='posto';p.t=0};p.inizio(p);return p}
const cambia=p=>{const c=scelto(p.cl0),f=p.f;let q=c,g=0;if(Array.isArray(c))[q,g]=c;if(f.clip!==q)fa(f,q,.5);f.ogg=g;f.ve=rnd(1.08,.92);p.t=CL[f.s][q]?.u?CL[f.s][q].d:rnd(14,6)};
let piove=0,lonta=0;
function muovi(dt){saC+=dt;if(!V)return;const on=land.visible;if(!on){vista=0;return}dt=Math.min(dt,.1);piove=MO===1?0:SKU.rain.value;const m2=cur>.40||S.storm>.42?1:cur<.30?0:mal,n2=S.tod==='night'?1:0;
 // da lontano si muovono solo le barche; tornando vicino ognuno riprende direttamente il posto giusto per l'ora e il tempo che fa
 if(Math.hypot(camera.position.x,camera.position.z)>620){lonta=1;mal=m2;notte=n2;barche(dt);ambiente(dt);return}if(lonta){lonta=0;vista=0}
 if(!vista){vista=1;mal=S.storm>.42?1:0;notte=n2;const mt=mobile||lv>=5;A.forEach((p,i)=>{p.off=mt&&i%2===1&&!p.sempre;posa(p)});for(const b of BA)b.riparte?.();for(const m of MZ)m.riparte?.()}mal=m2;notte=n2;
 for(let i=0;i<A.length;i++){const p=A[i],f=p.f;if(p.off)continue;
  if((mal||p.sg&&notte)&&!p.fu){p.rt=(p.rt||rnd(mal?5:20,.2))-dt;if(p.rt<=0){p.rt=0;if(p.st==='dentro'){p.fu=2;p.t=1e9}else if(!(p.capo&&p.capo.fu))fuga(p);else fuga(p)}}
  else if(!mal&&!(p.sg&&notte)&&p.fu===2){p.rt=(p.rt||rnd(24,2))-dt;if(p.rt<=0){p.rt=0;torna(p)}}
  if(p.sal){saluta(p,dt);continue}
  if(p.capo&&!p.fu){accanto(p,dt);continue}
  if(p.st==='va'){passo(p,dt);oggA(p);continue}if(p.st==='siede'){sedendo(p,dt);if(p.fase===2)f.ogg=p.scl==='legge'?6:0;else f.ogg=0;continue}
  if(p.st==='dentro'){if((p.t-=dt)<0&&!p.fu)esci(p);continue}
  if(p.st==='posto'){p.agg?.(p,dt);if((p.t-=dt)<0)cambia(p);continue}
  if(p.h!==null){const e=wrapA(p.h-f.h);if(Math.abs(e)>.04)f.h+=clamp(e*4,-2.6,2.6)*dt}oggA(p);if((p.t-=dt)<0&&!p.fu)(p.poi2||passeggia)(p)}
 chiSaluta(dt);animali(dt);mezzi(dt);barche(dt);ambiente(dt)}
/* ── chi vede passare il capitano si gira e lo saluta: a piedi sul molo, davanti alla lobby, dalla banchina quando la barca esce. L'evento 'saluto' lo sente chi mette le voci */
let saT=3;const saV=V3(),SALU=['fermo','conserte','dietro','telefono','parla','ascolta','cenno','ringhiera','aggiusta'];
function dovE(){saV.copy(camera.position);land.worldToLocal(saV);if(document.body.classList.contains('lobby'))return[saV.x,saV.z,13,.35];if(!document.body.classList.contains('gioco'))return null;saV.copy(B.p);land.worldToLocal(saV);return[saV.x,saV.z,34,.6]}
function chiSaluta(dt){if((saT-=dt)>0||mal)return;saT=.5;const q=dovE();if(!q)return;let b=null,bd=q[2];for(const p of A){const f=p.f;if(p.off||f.via||f.su||p.sal||p.m&&f.ogg||p.capo||p.st!=='sta'&&p.st!=='posto'||!SALU.includes(f.clip)||f.k<.6&&q[2]>9||(p.salP||0)>saC)continue;const d=dd(f.x,f.z,q[0],q[1]);if(d>1&&d<bd){bd=d;b=p}}if(!b)return;if(Math.random()>q[3])return;
 const f=b.f;b.salP=saC+45;b.sal={t:0,d:rnd(3.4,2.6),h0:f.h,cl:f.clip,og:f.ogg,vo:Math.atan2(q[0]-f.x,q[1]-f.z),gi:b.fisso!=='balcone'};f.ogg=0;fa(f,q[2]<9&&Math.random()<.4?'cenno':'saluta',.35);f.ve=1;saT=q[2]<9?2.2:q[2]<20?rnd(13,7):rnd(4,2);G.di('saluto',f,bd)}
let saC=0;function saluta(p,dt){const q=p.sal,f=p.f;q.t+=dt;const h=q.t<q.d?q.vo:q.h0,e=wrapA(h-f.h);if(q.gi)f.h+=clamp(e*5,-3.4,3.4)*dt;if(q.t>=q.d&&!q.fi){q.fi=1;f.ogg=q.og;fa(f,q.cl,.45)}if(q.fi&&(Math.abs(e)<.06||!q.gi||q.t>q.d+2)){if(q.gi)f.h=q.h0;p.sal=null}}
/* ── popolazione */
function popola(){const SP=V.sedili,Yq=1.6,sed=(a,y=Yq)=>y+a-SEDH,occ=[];
 for(const[x,,z,h]of V.porte){const k=vicina(x+Math.sin(h)*.5,z+Math.cos(h)*.5);if(k>=0&&dd(cx(k),cz(k),x,z)<1.6)PO.porta.push({x:cx(k),z:cz(k),h})}
 for(const[n,x,,z,h]of V.lavoro)if(n==='cliente')for(const e of[0,.95]){const k=vicina(x+e*Math.cos(h),z-e*Math.sin(h));if(k>=0)PO.cliente.push({x:x+e*Math.cos(h),z:z-e*Math.sin(h),h})}
 for(const s of SP)if(s[5]==='p')PO.panca.push({x:s[0],y:s[1],z:s[2],h:s[3],a:s[4]});
 for(let x=-46;x<76;x+=3.7){const k=cel(x,-47.2);if(k>=0&&LIB[k])PO.ciglio.push({x,z:-47.2,h:rnd(.5,-.5)})}
 for(let i=0;i<nx*nz;i+=17)if(LAR[i]>=3)PO.spiazzo.push({x:cx(i),z:cz(i)});
 // lavori di banchina
 const pes=(x,z,h,cl,o)=>stab('pesca',x,z,h,cl,{sg:1,...o});
 for(const s of SP)if(s[5]==='rete')pes(s[0],s[2],s[3],['rete'],{y:sed(s[4]),gy:1.6});
 for(const[n,x,,z,h]of V.lavoro){occ.push([x,z]);if(n==='dipinge')stab('estate',x,z,h,[['dipinge',10]],{sg:1});if(n==='aggiusta')pes(x,z,h,['aggiusta']);if(n==='pesa')pes(x,z,h,['fermo','cenno','aggiusta','fermo']);if(n==='banco')stab('estate',x,z,h,['fermo','cenno','parla','conserte','cenno'],{sg:1,v:{lavoro:1},sempre:1});if(MND.id==='nord'){/* qui dentro MO sono i moli */if(n==='spazza')stab('uomo',x,z,h,[['scopa',8],['scopa',8],'fermo'],{sempre:1});if(n==='appende')pes(x,z,h,['tira','cenno','aggiusta','tira'])}if(n==='edicola')stab('uomo',x,z,h,['conserte','fermo','parla'],{v:{vecchio:1},cam:'cammina'})}
 // tavoli del bar: quasi tutti occupati, a coppie
 const TV=SP.filter(s=>s[5]==='t');let nt=0;for(let i=0;i+1<TV.length;i+=2){if(i%8===6)continue;const c=[['uomo','donna'],['estate','abito'],['uomo','uomo'],['nonna','donna']][nt%4];for(const j of[0,1]){const s=TV[i+j],cl=nt===2&&j===0?[['chitarra',11]]:nt===4&&j===1?[['legge',6]]:['siedep','siede',['beve',7],'siedep'];stab(c[j],s[0],s[2],s[3],cl,{y:sed(s[4]),gy:1.6,sempre:nt<3?1:0,cam:UOM[c[j]]?'cammina':'calmo'})}nt++}
 // panchine dei moli
 const MO=V.moli.map(m=>m.map(q=>[q[0],q[1],1.96])),mb=SP.filter(s=>s[5][0]==='m');
 mb.slice(0,8).forEach((s,i)=>{if(i%8>1&&i%8<6)return;const j=+s[5][1];const p=stab(['uomo','donna'][i%2],s[0],s[2],s[3],['siedep','siede'],{y:sed(s[4],1.96),gy:1.96,cam:'calmo'});p.m=MO[j];p.posto=null});
 // canne da pesca in testa ai moli, con la lenza in acqua
 MO.forEach((M,j)=>{for(const[i,o]of[[M.length-1,CL.M.p_attesa?1.55:1.2],[M.length-6-j*3,CL.M.p_attesa?1.52:1.35]]){const a=M[i-1],b=M[i],l=dd(a[0],a[1],b[0],b[1]),tx=(b[0]-a[0])/l,tz=(b[1]-a[1])/l;let X=-tz,Z=tx;if(X*b[0]+Z*b[1]>0){X=-X;Z=-Z}const te=CL.M.p_attesa&&i===M.length-1;if(te){X=j?.10:-.10;Z=-.995}const p=stab(j&&te?'uomo':'pesca',te?(j?26:-26)+X*4.62:b[0]+X*o,te?57+Z*4.62:b[1]+Z*o,Math.atan2(X,Z),CL.M.p_attesa?['p_attesa']:[['canna',1]],{y:CL.M.p_attesa?1.925:1.96,v:j?{vecchio:1}:{},cam:'cammina'});p.m=M;p.posto=null;p.lenza=1}});
 // passeggiate sui moli: soli e a coppie
 const suMolo=(t,M,j,o={})=>{const p=attore(t,{...o});p.m=M;p.inizio=p=>{p.im=1+(Math.random()*(M.length-4)|0);orl(p,M[p.im][0],M[p.im][1],0,1.96);p.st='sta';p.t=rnd(4,.1);fa(p.f,'fermo',.1)};p.poi2=p=>{const a=vicM(M,p.f.x,p.f.z),b=a>M.length/2?rnd(6,1)|0:M.length-1-(rnd(5)|0),v=[],o=j*.38,d=b>a?1:-1;for(let k=a+d;k!==b;k+=d){const n=M[Math.min(M.length-1,k+1)],q=M[k-1]||M[0],l=dd(n[0],n[1],q[0],q[1])||1;v.push([M[k][0]-(n[1]-q[1])/l*o,M[k][1]+(n[0]-q[0])/l*o,1.96])}if(!v.length){p.t=2;return}p.poi=p=>ferma(p,scelto(['fermo','dietro','telefono','conserte']),rnd(20,8),p.f.h+rnd(2,1)*(Math.random()<.5?1:-1));segue(p,v)};return p};
 const coppia=(c,t,o={})=>{const p=attore(t,{capo:c,lato:Math.random()<.5?1:-1,...o});p.m=c.m;p.sg=c.sg;p.inizio=p=>{const g=c.f;orl(p,g.x+.6,g.z,0,g.y);p.st='sta'};c.duo=p;c.ve=Math.min(c.ve,1.12);return p};
 suMolo('uomo',MO[0],1);coppia(suMolo('uomo',MO[0],-1),'abito');coppia(suMolo('estate',MO[1],1),'donna');suMolo('donna',MO[1],-1,{sg:1});
 // lungomare
 const giro=(t,o={})=>{const p=attore(t,o);p.inizio=p=>{const q=scelto(PO.spiazzo);orl(p,q.x,q.z,rnd(6.28));p.st='sta';p.t=rnd(2.5,.05);p.h=null;fa(p.f,'fermo',.1)};return p};
 for(const[t,o]of[['uomo',{}],['donna',{sporta:1,sg:1}],['nonna',{}],['estate',{}],['abito',{sg:1}],['uomo',{sg:1}],['donna',{}],['pesca',{}],['nonna',{sporta:1,sg:1}]])giro(t,o);
 coppia(giro('uomo'),'donna');coppia(giro('estate'),'abito',{});coppia(giro('nonna',{sg:1}),'bimba',{cam:'camminaD'});
 cane.capo=giro('uomo',{v:{vecchio:1}});
 // bambini che si rincorrono
 const PZ=PO.spiazzo.filter(q=>q.x>-32&&q.x<16&&q.z<-48);let meta0=scelto(PZ);
 const bi=(t,j)=>{const p=giro(t,{sg:1,cam:t==='bimba'?'correD':'corre',vc:rnd(.80,.68),k:rnd(.72,.62)});p.inizio=(o=>p=>{o(p);const q=scelto(PZ);orl(p,q.x,q.z)})(p.inizio);p.poi2=p=>{if(j===0||Math.random()<.2)meta0=scelto(PZ);vai(p,meta0.x+rnd(1.2,-1.2),meta0.z+rnd(.9,-.9),p=>ferma(p,scelto(['fermo','saluta','fermo']),rnd(j?1.6:2.6,.3)))};return p};bi('bimbo',0);bi('bimba',1);bi('bimbo',2);
 // gruppetti che chiacchierano
 {const l=PO.spiazzo.filter(q=>LAR[cel(q.x,q.z)]>=5&&q.z>-58),us=[];const n=[3,2,3,2];for(const k of n){const q=l.filter(q=>us.every(u=>dd(u.x,u.z,q.x,q.z)>15));if(!q.length)break;const c=scelto(q);us.push(c);const T=k>2?['uomo','uomo','pesca']:['donna','nonna'];for(let i=0;i<k;i++){const a=i/k*6.28+c.x,x=c.x+Math.sin(a)*.72,z=c.z+Math.cos(a)*.72;occ.push([x,z]);stab(T[i],x,z,a+Math.PI+rnd(.2,-.2),['parla','ascolta','conserte','ascolta','parla','dietro'],{v:i===1&&k>2?{vecchio:1}:{},cam:'cammina',sg:us.length>2?1:0}).f.ogg=0}}}
 // scaricatore: dalla lampara al banco e ritorno
 {const k0=vicina(-31.5,-47.4),b=V.lavoro.find(l=>l[0]==='cliente'),kb=vicina(b?b[1]+1.3:-40,b?b[3]:-54.5);const sc=(t,ca,dx)=>{const p=attore(t,{sg:1,ve:1.25});p.inizio=p=>{orl(p,cx(k0)+dx,cz(k0),0);p.st='sta';p.t=rnd(6);p.fz=0;fa(p.f,'fermo',.1)};p.poi2=p=>{const f=p.f;if(p.fz===0){p.fz=1;p.h=0;fa(f,'raccogli',.25,0);f.ve=1;p.t=CL.M.raccogli.d*.92}else if(p.fz===1){p.fz=2;vai(p,cx(kb)+dx*.6,cz(kb),p=>{p.fz=3;p.t=.1;p.h=Math.PI},ca)}else if(p.fz===3){p.fz=4;fa(f,'raccogli',.25,0);f.ve=1;p.t=CL.M.raccogli.d*.92}else{p.fz=0;vai(p,cx(k0)+dx,cz(k0),p=>{p.h=0;p.t=rnd(5,1)},'cammina')}};return p};sc('pesca','porta',0);sc('pesca','spinge',1.6)}
 // cameriere
 if(V.tavoli.length&&PO.porta.length){const T=V.tavoli,d=PO.porta.reduce((a,b)=>dd(a.x,a.z,T[0][0],T[0][2])<dd(b.x,b.z,T[0][0],T[0][2])?a:b),p=attore('estate',{v:{lavoro:2},casa:d,sempre:1,ve:1.3});p.inizio=p=>{orl(p,d.x,d.z,d.h);p.st='sta';p.t=.5;p.fz=0};p.poi2=p=>{if(!p.fz){p.fz=1;const t=scelto(T.filter(q=>Math.abs(q[0]-d.x)<22)),k=vicina(t[0]+rnd(.8,-.8),t[2]+1);vai(p,cx(k),cz(k),p=>{ferma(p,'cenno',rnd(4.5,3),Math.atan2(t[0]-p.f.x,t[2]-p.f.z))},'vassoio')}else{p.fz=0;vai(p,d.x,d.z,p=>entra(p,d,rnd(9,3)),'cammina')}}}
 // spiaggia, cala e palafitte: ognuno al suo posto, seduti sui lettini, in piedi a riva
 if(MND.id==='tropici')for(const[t,cl,x,y,z,h,s,og]of V.spiaggia||[]){const c=cl==='siede'||cl==='siedep'?['siede','siedep','siede']:cl==='legge'?[['legge',6]]:cl==='beve'?[['beve',7],'siedep']:cl==='saluta'?['fermo','saluta','cenno']:cl==='rete'?['rete']:cl==='raccogli'?['raccogli','fermo']:[cl,'fermo',cl==='parla'?'ascolta':'fermo'];const p=stab(t,x,z,h,c.map(q=>typeof q==='string'&&!CL[VITA.TIPI[t].s][q]?'fermo':q),{y:s?sed(s,y):y,gy:y,fisso:'balcone',sg:1});p.f.larga=.5}
 // affacciati ai balconi
 {const l=V.balconi.filter(b=>b[2]>-68&&b[1]<12),T=['nonna','donna','uomo','estate','abito','uomo'];for(let i=0;i<6&&l.length;i++){const b=l.splice(Math.random()*l.length|0,1)[0],h=b[3],e=rnd(b[4]*.5,-b[4]*.5);stab(T[i],b[0]-Math.sin(h)*.36+Math.cos(h)*e,b[2]-Math.cos(h)*.36-Math.sin(h)*e,h+rnd(.25,-.25),['ringhiera','ringhiera','saluta','telefono'],{y:b[1],gy:b[1],fisso:'balcone',sg:i%2})}}
 for(const p of A)if(p.posto&&p.fisso!=='balcone')occ.push([p.posto[0],p.posto[1]]);for(const[x,z]of occ){const k=cel(x,z);if(k>=0)LIB[k]=0}largo()}
/* ───────── Animali: una forma sola a pezzi (corpo, zampe, coda, testa) mossa nello shader ───────── */
const cane={},gatti=[],picc=[];
function bestia(d){const P=[],N=[],U=[],C=[],X=[],Z=[],I=[],pz=(l,k,p)=>{const g=mb(l),b=P.length/3,n=g.attributes.position.count,a=g.attributes;P.push(...a.position.array);N.push(...a.normal.array);U.push(...a.uv.array);C.push(...a.col.array);X.push(...a.aux.array);for(let i=0;i<n;i++)Z.push(k,...p);for(const i of g.index.array)I.push(b+i)},c='#d8d8d8',s='#a8a8a8';
 const[hz,sp,yb]=[d.l*.5,d.r,d.h];
 pz([[spg(1,12,8),{p:[0,yb,0],s:[sp,sp*1.05,hz*1.18],c}],[spg(1,10,7),{p:[0,yb+.01,hz*.62],s:[sp*1.05,sp*1.22,hz*.55],c}],[spg(1,10,7),{p:[0,yb,-hz*.68],s:[sp*.98,sp*1.08,hz*.46],c}],[cyg(sp*.55,sp*.8,d.co,8),{p:[0,yb+d.co*.42,hz*1.12],r:[.62,0,0],c}]],0,[0,yb*.55,-hz*.7]);
 const ty=yb+d.co*.86,tz=hz*1.12+d.co*.42,q=d.t;pz([[spg(1,10,8),{p:[0,ty,tz],s:[q,q*.95,q*1.15],c}],[spg(1,8,6),{p:[0,ty-q*.28,tz+q*(d.g?.85:1.25)],s:[q*.46,q*.42,q*(d.g?.45:.85)],c:d.g?'#f0ece4':s}],[spg(q*.16,6,5),{p:[0,ty-q*.14,tz+q*(d.g?1.28:2.05)],c:'#141414'}],...[-1,1].flatMap(e=>[[new T.ConeGeometry(q*.36,q*(d.g?.75:.95),5),{p:[e*q*.60,ty+q*(d.g?.98:.55),tz-q*.15],r:d.g?[-.1,0,-e*.18]:[.2,0,-e*2.5],c:s}],[spg(q*.13,6,5),{p:[e*q*.42,ty+q*.18,tz+q*.92],c:'#0c0c0c'}]])],6,[0,yb+d.co*.2,hz]);
 [[1,1],[-1,1],[-1,-1],[1,-1]].forEach(([e,f],i)=>{const x=e*sp*.62,z=f*hz*.86;pz([[cyg(d.z*1.45,d.z*.95,yb*.55,7),{p:[x,yb*.70,z],c}],[cyg(d.z*.95,d.z*.8,yb*.46,7),{p:[x,yb*.23,z],c}],[spg(1,7,5),{p:[x,d.z*.55,z+d.z*.6],s:[d.z*1.15,d.z*.7,d.z*1.7],c:s}]],1+i,[x,yb*.92,z])});
 pz([[new T.TubeGeometry(new T.CatmullRomCurve3((d.g?[[0,0,0],[0,.06,-.12],[0,.17,-.20],[0,.30,-.20]]:[[0,0,0],[0,.07,-.09],[0,.17,-.13],[0,.25,-.09]]).map(v=>V3(v[0],v[1]+yb*1.05,v[2]-hz*1.05))),8,d.z*.62,6),{c}]],5,[0,yb*1.05,-hz*1.05]);
 const g=new T.InstancedBufferGeometry();for(const[k,a,n]of[['position',P,3],['normal',N,3],['uv',U,2],['col',C,3],['aux',X,4],['pz',Z,4]])g.setAttribute(k,new T.Float32BufferAttribute(a,n));g.setIndex(I);return g}
const bestM=new T.ShaderMaterial({glslVersion:T.GLSL3,uniforms:{...uLu,em:{value:1},vic:{value:1}},vertexShader:LANDV.replace('void main(){',`in vec4 pz,iA,iB,iC;
vec3 rx(vec3 v,float a){float c=cos(a),s=sin(a);return vec3(v.x,v.y*c-v.z*s,v.y*s+v.z*c);}vec3 ry(vec3 v,float a){float c=cos(a),s=sin(a);return vec3(v.x*c+v.z*s,v.y,-v.x*s+v.z*c);}
void anima(inout vec3 p,inout vec3 n){float k=pz.x,f=iB.y,am=iB.z,se=iB.w;vec3 o=pz.yzw;
 if(k>.5&&k<4.5){float a=sin(f+(k==1.||k==3.?0.:3.1416)+(k>2.5?.5:0.))*am*.62;if(k>2.5)a-=se*1.25;p=rx(p-o,a)+o;n=rx(n,a);}
 if(k==5.){float a=sin(f*1.7+time*iC.w)*.55;p=ry(p-o,a)+o;n=ry(n,a);}if(k==6.){float a=.10*sin(f*2.)*am+se*.55+.10*sin(time*.7+iB.x*9.);p=rx(p-o,a)+o;n=rx(n,a);float b=.5*sin(time*.31+iB.x*5.)*(1.-am);p=ry(p-o,b)+o;n=ry(n,b);}
 if(k<.5||k==5.||k==6.){vec3 h=vec3(0.,pz.x<.5?pz.z:0.,pz.x<.5?pz.w:0.);h=vec3(0.,uH.x,uH.y);p=rx(p-h,-.62*se)+h;n=rx(n,-.62*se);}
 float dr=se*uH.x*1.13;if(k==1.||k==2.){vec3 h=vec3(0.,uH),q=rx(vec3(0.,o.y,o.z)-h,-.62*se)+h;p.y*=(q.y-dr)/o.y;p.z+=q.z-o.z;}else p.y-=dr;p.y=max(p.y,.004);p.y+=abs(sin(f))*.02*am;p=ry(p*iA.w,iB.x)+iA.xyz;n=ry(n,iB.x);}
void main(){`).replace('uniform float clipY,mirH;','uniform float clipY,mirH;\n#if LEG<1\nuniform float time;\n#endif\nuniform vec2 uH;').replace('vec3 p=position,n=normal;','vec3 p=position,n=normal;anima(p,n);').replace('A=vec3(','C*=iC.rgb;A=vec3('),fragmentShader:SKY+LIGHTS+LANDF});
function branco(d,n){const g=bestia(d),a=['iA','iB','iC'].map(k=>{const q=new T.InstancedBufferAttribute(new Float32Array(n*4),4).setUsage(T.DynamicDrawUsage);g.setAttribute(k,q);return q});g.instanceCount=n;const U_=bestM.uniforms;bestM.uniforms={};const M=bestM.clone();bestM.uniforms=U_;for(const k in U_)M.uniforms[k]=U_[k];/* le uniformi restano le stesse dell'originale: copiarle e poi ributtarle faceva solo gridare three per le immagini di servizio */M.uniforms.uH={value:new T.Vector2(d.h*.55,-d.l*.35)};const m=new T.Mesh(g,M);m.frustumCulled=false;land.add(m);return{m,a}}
let BC,BG;const metti4=(b,i,o,am,se,co,w)=>{b.a[0].setXYZW(i,o.x,o.y??1.6,o.z,o.via?0:o.s||1);b.a[1].setXYZW(i,o.h,o.f,am,se);b.a[2].setXYZW(i,...co,w)};
function animaliInit(){BC=branco({l:.62,r:.115,h:.40,co:.20,t:.082,z:.030},1);BG=branco({l:.36,r:.068,h:.205,co:.08,t:.056,z:.017,g:1},4);Object.assign(cane,{x:0,z:-50,h:0,f:0,am:0,se:0,t:9});
 const l=PO.spiazzo.filter(q=>LAR[cel(q.x,q.z)]<4);const pp=V.lavoro.filter(l=>l[0]==='cliente');for(let i=0;i<4;i++){const b=pp[i%Math.max(1,pp.length)],o=i<2&&b?{x:b[1]+1.6+i,z:b[3]+.6}:scelto(l);const k=vicina(o.x,o.z);gatti.push({x:cx(k),z:cz(k),h:rnd(6.28),f:0,am:0,se:1,t:rnd(30,5),co:[[.34,.30,.27],[.62,.36,.16],[.05,.05,.055],[.75,.72,.68]][i]})}
 // piccioni: la forma dei gabbiani, piu' piccola e grigia
 const n=mobile?8:14,g=gullG.clone(),c=g.attributes.col.array.slice();for(let i=0;i<c.length;i+=3){const v=(c[i]+c[i+1]+c[i+2])/3;const z=g.attributes.position.array[i+2],w=Math.abs(g.attributes.position.array[i])>.09;const k=v<.06?.05:.13+.10*v;c[i]=k*(z>.2&&!w?.75:1);c[i+1]=k*(z>.2&&!w?1.05:1.04);c[i+2]=k*1.16}g.setAttribute('col',new T.BufferAttribute(c,3));const at=[4,4,2].map((k,i)=>{const q=new T.InstancedBufferAttribute(new Float32Array(n*k),k).setUsage(T.DynamicDrawUsage);g.setAttribute(['ga','gb','gc'][i],q);return q});g.instanceCount=n;const m=new T.Mesh(g,gulls.material);m.frustumCulled=false;scene.add(m);picc.m=m;picc.at=at;const s=scelto(PO.spiazzo.filter(q=>Math.abs(q.x+2)<18&&LAR[cel(q.x,q.z)]>=4));picc.c={x:s.x,z:s.z};picc.t=20;for(let i=0;i<n;i++)picc.push({x:s.x+rnd(1.6,-1.6),y:1.6,z:s.z+rnd(1.6,-1.6),h:rnd(6.28),s:0,f:rnd(6),t:rnd(2),v:0,be:0})}
function animali(dt){const nk=mal||notte;
 // cane: segue il padrone annusando in giro
 {const c=cane,g=c.capo?.f;c.via=!g||g.via||c.capo.off;if(!c.via){const a=time*.35,X=g.x+Math.cos(g.h)*(1.0+.4*Math.sin(a))+Math.sin(g.h)*(.7+.9*Math.sin(a*1.7)),Z=g.z-Math.sin(g.h)*(1.0+.4*Math.sin(a))+Math.cos(g.h)*(.7+.9*Math.sin(a*1.7)),d=dd(X,Z,c.x,c.z);if(d>6){c.x=X;c.z=Z}const v=d>.5?clamp(d*.95,0,2.4):0;c.am+=(clamp(v*.8,0,1)-c.am)*Math.min(1,dt*5);if(v){c.h+=clamp(wrapA(Math.atan2(X-c.x,Z-c.z)-c.h)*5,-4,4)*dt;c.x+=Math.sin(c.h)*v*dt;c.z+=Math.cos(c.h)*v*dt}c.f+=v*dt*9;const fermo=c.capo.st!=='va'&&!v;c.se+=((fermo?1:0)-c.se)*Math.min(1,dt*2);if((c.t-=dt)<0){c.t=rnd(90,40);G.di('cane',HB(c.x,c.z,2))}}metti4(BC,0,c,c.am,c.se,[.50,.33,.18],7)}
 gatti.forEach((c,i)=>{c.via=mal||c.off;if((c.t-=dt)<0){if(c.v){c.v=0;c.t=rnd(50,16)}else{const k=vicina(c.x+rnd(4,-4),c.z+rnd(4,-4));c.g=[cx(k),cz(k)];c.v=.55;c.t=14;if(Math.random()<.3)G.di('gatto',HB(c.x,c.z,2))}}if(c.v){const d=dd(c.g[0],c.g[1],c.x,c.z);if(d<.15||!vede(c.x,c.z,c.g[0],c.g[1],LIB)&&d>.6){c.v=0;c.t=rnd(50,16)}else{c.h+=clamp(wrapA(Math.atan2(c.g[0]-c.x,c.g[1]-c.z)-c.h)*4,-3,3)*dt;c.x+=Math.sin(c.h)*c.v*dt;c.z+=Math.cos(c.h)*c.v*dt;c.f+=c.v*dt*15}}c.am+=((c.v?.8:0)-c.am)*Math.min(1,dt*5);c.se+=((c.v?0:1)-c.se)*Math.min(1,dt*2.5);metti4(BG,i,c,c.am,c.se,c.co,1.3)});
 for(const b of[BC,BG])for(const a of b.a)a.needsUpdate=true;
 // piccioni: beccano, si scansano, ogni tanto si alzano tutti e vanno a posarsi altrove
 picc.m.visible=!nk;if(nk)return;let su=0;picc.t-=dt;if(picc.vo)picc.vo-=dt;else{for(const p of A)if(!p.off&&!p.f.via&&p.st==='va'&&(p.f.x-picc.c.x)**2+(p.f.z-picc.c.z)**2<(CL[p.f.s][p.f.clip].v>3?14:3.2)){su=1;break}for(const m of MZ)if(m.in&&dd(m.x,m.z,picc.c.x,picc.c.z)<5)su=1;if(picc.t<0)su=1;
  if(su){picc.t=rnd(70,30);picc.vo=6;const l=PO.spiazzo.filter(q=>LAR[cel(q.x,q.z)]>=4&&dd(q.x,q.z,picc.c.x,picc.c.z)<34&&dd(q.x,q.z,picc.c.x,picc.c.z)>9);const s=l.length?scelto(l):picc.c;G.di('piccioni',HB(picc.c.x,picc.c.z,2));picc.c={x:s.x,z:s.z};for(const p of picc){p.s=1;p.t=rnd(.5);p.u=0;p.a=[p.x,p.z];p.b=[s.x+rnd(1.7,-1.7),s.z+rnd(1.7,-1.7)];p.du=rnd(5.2,3.8);p.q=rnd(6.5,3.8);p.la=rnd(5,-5)}}}
 picc.forEach((p,i)=>{let am=0,pi=0,ch=1;if(p.s){if((p.t-=dt)<0){p.u=Math.min(1,p.u+dt/p.du);const u=p.u,k=u*u*(3-2*u),L=dd(...p.a,...p.b)||1,nX=-(p.b[1]-p.a[1])/L,nZ=(p.b[0]-p.a[0])/L,o=Math.sin(u*Math.PI)*p.la,x=lerp(p.a[0],p.b[0],k)+nX*o,z=lerp(p.a[1],p.b[1],k)+nZ*o;if(dt>0&&Math.hypot(x-p.x,z-p.z)>.001)p.h=Math.atan2(x-p.x,z-p.z);p.x=x;p.z=z;p.y=1.6+Math.sin(Math.pow(u,.8)*Math.PI)*p.q;am=u<.6?1:.75;ch=0;pi=u<.2?.5:u>.85?.35:0;p.f+=dt*(u<.35?38:28);if(u>=1){p.s=0;p.y=1.6;p.t=rnd(1.5,.2)}}}
  else{if((p.t-=dt)<0){p.t=rnd(1.6,.35);const r=Math.random();p.v=r<.45?rnd(.38,.2):0;p.be=r>.45&&r<.85?1:0;if(p.v){p.h=dd(p.x,p.z,picc.c.x,picc.c.z)>1.8?Math.atan2(picc.c.x-p.x,picc.c.z-p.z)+rnd(.5,-.5):p.h+rnd(1.2,-1.2)}}if(p.v){p.x+=Math.sin(p.h)*p.v*dt;p.z+=Math.cos(p.h)*p.v*dt}pi=p.be?-.55*Math.abs(Math.sin(p.t*7)):p.v?.05*Math.sin(time*18+i):.06}
  const c=Math.cos(ro),s=Math.sin(ro);picc.at[0].setXYZW(i,p.x*c+p.z*s,p.y+(p.s?0:.055),-p.x*s+p.z*c,.40);picc.at[1].setXYZW(i,p.h+ro,pi,0,p.f);picc.at[2].setXY(i,am,ch)});for(const a of picc.at)a.needsUpdate=true}
/* ───────── Mezzi: muletto e motorino sulla banchina, auto sulla costiera ───────── */
function mezzo(n,o){const m=new T.Mesh(PORT.GE[n],barcaM);land.add(m);const z={m,x:0,z:0,h:0,v:0,via:null,k:0,t:rnd(o.a?.[1]??20,o.a?.[0]??4),in:0,...o};MZ.push(z);return z}
/* punti sparsi sulle corsie larghe, ognuno il piu' lontano possibile dagli altri (dove la banchina ha un'altra forma) */
function corsie(n,s=0){const l=[];for(let k=0;k<LIBM.length;k+=5)if(LIBM[k])l.push({x:cx(k),z:cz(k)});if(!l.length)return[];const o=[l[(l.length*(.2+.17*s))|0]];while(o.length<n){let b=null,d=0;for(const p of l){const m=Math.min(...o.map(q=>Math.hypot(q.x-p.x,q.z-p.z)));if(m>d){d=m;b=p}}if(!b||d<8)break;o.push(b)}return o}
function mezziInit(){const E=(x,z)=>{const k=vicina(x,z,LIBM,30);return k<0?null:{x:cx(k),z:cz(k)}};
 if(PORT.GE.vita_muletto){const o=(MO===2?[E(-52,-53.6),E(-14,-53),E(13,-52.4),E(30,-49.4)]:MO===1?corsie(4):[E(-34,-49),E(-22,-49),E(-28,-54),E(-12,-49.5)]).filter(Boolean),z=mezzo('vita_muletto',{vm:1.7,ta:o,a:[3,12],ev:'muletto',lu:[[0,2.13,-.55,1.4,1.,.45,.08]]});const g=figura('pesca',{...veste('pesca'),su:z.m,clip:'guida',x:0,y:1.045-SEDH,z:-.36});z.g=g}
 if(PORT.GE.vita_motorino){const o=(MO===1?corsie(4,3):[E(76,-59),E(30,-49),E(2,-49),E(-20,-50)]).filter(Boolean),z=mezzo('vita_motorino',{vm:4.2,ta:o,a:[10,28],ev:'motorino',lu:[[0,1.05,.62,1.6,1.,.86,.6]]});z.g=figura('uomo',{...veste('uomo'),su:z.m,clip:'guida',x:0,y:.82-SEDH,z:-.15})}
 for(const z of MZ){z.riparte=()=>{const o=z.ta[0];if(!o){z.no=1;z.m.visible=false;z.g.via=1;return}z.x=o.x;z.z=o.z;z.via=null;z.t=rnd(...[...z.a].reverse());z.v=0;z.h=Math.PI/2;z.in=0};z.riparte()}
 if(PORT.GE.vita_auto)V.strade.slice(0,3).forEach((s,i)=>{if(s.length<3)return;const m=new T.Mesh(PORT.GE.vita_auto,barcaM);m.visible=false;land.add(m);const L=[0];for(let k=1;k<s.length;k++)L.push(L[k-1]+Math.hypot(s[k][0]-s[k-1][0],s[k][2]-s[k-1][2]));AU.push({m,s,L,u:0,d:1,t:rnd(14,2)+i*5,on:0})})}
const AU=[];
function mezzi(dt){for(const z of MZ){if(z.no)continue;const f=z.g;z.m.visible=f.via=0||!(mal&&!z.via);f.via=z.m.visible?0:1;
  if(!z.via){z.v*=Math.exp(-dt*3);if(!mal&&(z.t-=dt)<0){const l=z.ta.filter(o=>dd(o.x,o.z,z.x,z.z)>6),o=l.length&&scelto(l),v=o&&rotta(z.x,z.z,o.x,o.z,LIBM);if(v){z.via=v;z.k=0;G.di(z.ev,HB(z.x,z.z,2),1)}z.t=rnd(...[...z.a].reverse())}}
  else{const q=z.via[z.k],dx=q[0]-z.x,dz=q[1]-z.z,d=Math.hypot(dx,dz),ul=z.k===z.via.length-1;if(d<(ul?.35:1.1)){if(ul){z.via=null;G.di(z.ev,HB(z.x,z.z,2),0)}else z.k++}else{const e=wrapA(Math.atan2(dx,dz)-z.h);let vo=z.vm*clamp(1.15-Math.abs(e)*.8,.22,1)*(ul?clamp(d*.5,.15,1):1);
   const s=Math.sin(z.h),c=Math.cos(z.h);for(const p of A){if(p.off||p.f.via)continue;const X=p.f.x-z.x,Z=p.f.z-z.z,a=s*X+c*Z,l=c*X-s*Z;if(a>0&&a<1.6+z.v*1.1&&Math.abs(l)<.85&&p.st!=='posto'){vo=0;break}}
   z.v+=(vo-z.v)*(1-Math.exp(-dt*(vo<z.v?5:1.4)));z.h+=clamp(e*3.4,-2,2)*dt*clamp(z.v*1.1+.25,0,1);z.x+=Math.sin(z.h)*z.v*dt;z.z+=Math.cos(z.h)*z.v*dt;z.ro=(z.ro||0)+((z.ev==='motorino'?clamp(-e*z.v*.10,-.3,.3):0)-(z.ro||0))*Math.min(1,dt*4)}}
  z.in=z.via?1:0;z.m.position.set(z.x,1.6+(z.via?.004*Math.sin(time*38):0),z.z);z.m.rotation.set(0,z.h,z.ro||0);z.m.updateMatrix()}
 for(const a of AU){if(!a.on){if((a.t-=dt)<0&&!(S.storm>.8)){a.on=1;a.d=Math.random()<.5?1:-1;a.u=a.d>0?0:a.L[a.L.length-1];a.v=rnd(9.5,7)}else{a.m.visible=false;continue}}
  a.u+=a.d*a.v*dt;const E=a.L[a.L.length-1];if(a.u<0||a.u>E){a.on=0;a.t=rnd(30,8);a.m.visible=false;continue}let k=1;while(k<a.L.length-1&&a.L[k]<a.u)k++;const p=a.s[k-1],q=a.s[k],w=(a.u-a.L[k-1])/(a.L[k]-a.L[k-1]),tx=(q[0]-p[0]),tz=(q[2]-p[2]),l=Math.hypot(tx,tz),h=Math.atan2(tx*a.d,tz*a.d);a.h=a.m.visible?a.h+wrapA(h-a.h)*Math.min(1,dt*3):h;
  a.m.visible=true;a.m.scale.setScalar(Math.max(.01,Math.min(1,a.u/3,(E-a.u)/3)));a.m.position.set(lerp(p[0],q[0],w)-tz/l*1.2*a.d,lerp(p[1],q[1],w)+.03,lerp(p[2],q[2],w)+tx/l*1.2*a.d);a.m.rotation.set(-Math.atan2(q[1]-p[1],l)*a.d,a.h,0,'YXZ')}}
/* ───────── Barche in moto: ognuna ha il suo giro; danno sempre strada al giocatore ───────── */
const REM=[],q1=new T.Quaternion(),v1=V3(),v2=V3(),v3=V3(),ZP=V3(0,0,1);
function giroB(P){const c=new T.CatmullRomCurve3(P.map(p=>V3(p[0],0,p[1])),true,'centripetal');c.arcLengthDivisions=600;const L=c.getLength(),n=Math.max(80,Math.round(L/1.5)),t=new Float32Array((n+1)*2);for(let i=0;i<=n;i++){const q=c.getPointAt(Math.min(1,i/n));t[i*2]=q.x;t[i*2+1]=q.z}return{L,n,t}}
const inGiro=(r,s)=>{s=((s%r.L)+r.L)%r.L;const u=s/r.L*r.n,i=Math.min(r.n-1,u|0),k=u-i,t=r.t;v1.set(lerp(t[i*2],t[i*2+2],k),0,lerp(t[i*2+1],t[i*2+3],k));return v1};
function barca(ge,P,o){const m=ge.isMesh||ge.isGroup?ge:new T.Mesh(PORT.GE[ge],barcaM);land.add(m);const b={m,r:giroB(P),s:0,v:0,q:rnd(9),g:[],...o};b.s=b.s0||0;const p=inGiro(b.r,b.s);b.x=p.x;b.z=p.z;b.riparte=()=>{b.v=mal?0:b.vm*.6;if(mal&&b.po!==undefined)b.s=b.po};BA.push(b);return b}
const abordo=(b,t,x,y,z,h,clip,o={})=>{const f=figura(t,{...veste(t,o.v||{}),su:b.m||b,x,y,z,h,clip,ogg:o.ogg||0});b.g?.push(f);return f};
function barcheInit(){const Y=.385-SEDH-.005;
 // il gozzo a motore: esce, gira fuori dal molo di ponente e rientra
 const g=barca('gozzo2',[[-24.5,-29.5],[-17.5,-25],[-14,-13],[-13.5,8],[-13.5,40],[-13.5,58],[-19,78],[-42,112],[-84,136],[-122,122],[-122,100],[-94,86],[-60,82],[-36,78],[-20.5,69],[-15.5,57],[-17,42],[-20,26],[-21,4],[-27,-13],[-30.5,-23]],{vm:3.0,mo:1,po:0,s0:46,len:2.7,lu:[[0,1.1,2.6,1.3,1.,.95,.8]]});abordo(g,'pesca',.42,Y,-1.38,0,'timone');abordo(g,'donna',0,Y,.98,Math.PI,'siedep');
 // la lampara che rientra dalla parte di levante
 const l=barca('lampara0',[[24,-26],[17,-21],[14,-8],[14,16],[13.5,40],[14,60],[24,82],[62,122],[120,144],[150,136],[146,110],[98,88],[50,80],[28,74],[16,62],[16,46],[20.5,30],[23,10],[27.5,-7],[29.5,-19]],{vm:2.7,mo:1,po:0,s0:330,len:4.7,lu:[[0,5.7,.4,1.7,1.,.93,.75],[1.0,3.0,.9,.9,.1,1.,.3],[-1.0,3.0,.9,.9,1.,.12,.08]]});abordo(l,'pesca',.5,.74,-2.2,2.4,'tira');abordo(l,'pesca',-.55,.74,-3.1,-.8,'fermo');
 // chi voga piano nel bacino di ponente
 const r=barca('gozzo4',[[-47,-13],[-36,-9],[-29,2],[-33,18],[-45,22],[-55,12],[-54,-3]],{vm:1.05,re:1,po:0,s0:12,len:2.7});r.vo=abordo(r,'estate',0,.07,-.0,Math.PI,'rema');abordo(r,'abito',0,Y,-1.42,0,'siede');abordo(r,'bimbo',.05,.10,1.18,Math.PI,'siede');
 const og=mb([[cyg(.022,.026,3.2,7),{p:[0,0,1.45],r:[Math.PI/2,0,0],c:'#c9a56b'}],[bxg(.13,.02,.72),{p:[0,0,3.25],c:'#e8e2d2'}],[bxg(.132,.022,.10),{p:[0,0,3.56],c:'#b8452f'}]]);for(const e of[1,-1]){const m=new T.Mesh(og,barcaM);r.m.add(m);REM.push({m,e,b:r})}
 // pescatore alla fonda fuori dal molo
 const a=barca('gozzo0',[[-74,99],[-73,100],[-74,101],[-75,100]],{vm:.05,len:2.7,fo:1});abordo(a,'uomo',0,.09,.6,1.75,'canna',{ogg:1,v:{vecchio:1}});a.can=a.g[0];
 // al largo: una vela e il traghetto
 {const G0=new T.Group(),h=new T.Mesh(PORT.GE.vela1,barcaM);G0.add(h);const vg=(A,B,C,pa)=>grid(8,10,(u,v)=>{const a=V3(...A).lerp(V3(...C),v),b=V3(...B).lerp(V3(...C),v),p=a.lerp(b,u);p.x+=pa*Math.sin(u*Math.PI)*Math.sin(Math.min(1,v*1.15+.12)*Math.PI);return p.toArray()}),K=(PORT.strati.nomi.tessuto??25)+200;
  const t=new T.Mesh(mb([[vg([0,2.45,.98],[.75,2.25,-2.95],[0,12.1,1.05],.62),{c:'#f1ece0',k:K,t:4,ao:()=>1}],[vg([0,1.45,4.3],[1.15,1.75,.2],[0,11.6,1.35],.75),{c:'#f4f1e8',k:K,t:4,ao:()=>1}]]),landMat(1,{side:T.DoubleSide},1));G0.add(t);
  const b=barca(G0,[[-420,330],[-150,262],[120,268],[420,340],[470,430],[150,470],[-180,460],[-470,430]],{vm:3.6,ve:1,s0:560,len:4.4,la:1});b.la=90;abordo(b,'uomo',.5,.95,-2.7,0,'siede')}
 {const W='#e9ebe8',N='#22313f',L=[[bxg(17,7,96),{p:[0,2.6,-4],c:W}],[new T.CylinderGeometry(8.5,8.5,7,3),{p:[0,2.6,48.2],r:[0,0,0],s:[1,1,1.9],c:W}],[bxg(17.2,1.6,96),{p:[0,1.2,-4],c:N}],[bxg(16,5.2,78),{p:[0,8.6,-8],c:W}],[bxg(14.4,4.6,60),{p:[0,13.4,-10],c:W}],[bxg(16.8,2.8,9),{p:[0,17,18],c:W}],[bxg(15.6,1.0,7.6),{p:[0,17.3,19.2],c:'#10181e'}],[cyg(2.4,3.0,8,12),{p:[0,19.4,-22],s:[1,1,1.7],c:'#b8322c'}],[cyg(2.45,2.5,1.6,12),{p:[0,23.2,-22],s:[1,1,1.7],c:'#15181a'}],[cyg(.25,.35,9,6),{p:[0,21.5,16],c:W}]];for(const y of[7.6,10.0,12.6,14.8])L.push([bxg(16.2+(y>12?-1.6:0),.95,(y>12?56:74)),{p:[0,y,y>12?-10:-8],c:'#33424c'}]);for(let i=0;i<7;i++)for(const e of[-1,1])L.push([bxg(1.6,1.6,6.4),{p:[e*7.9,12.6,-38+i*8.4],c:'#e07a2a'}]);
  const lu=[];for(let i=0;i<9;i++)lu.push([0,8+(i%3)*2.6,-42+i*9,5.5,1.,.82,.5]);lu.push([0,26,16,6,1.,1.,.95]);const b=barca(new T.Mesh(mb(L),barcaM),[[-2300,1250],[-800,1080],[800,1100],[2300,1300],[2700,1700],[0,1900],[-2700,1700]],{vm:9.5,s0:1100,len:50,la:1,y:-1.2,lu});b.la=420}}
let pX=0,pZ=0;
/* ── La flotta nuova (flotta.js): stessi giri, ma ogni barca sente il mare, vira con dolcezza, cede il passo prevedendo gli incontri e si ferma a pescare ── */
const nave=(tipo,op,P,o)=>{const m=FLOTTA.fai(tipo,op),I=m.userData.info;m.rotation.order='YXZ';const b=barca(m,P,{len:I.L*.42,I,o:FLOTTA.nuovo(I,rnd(60,5)),lat:0,vl:0,at:0,...o});m.userData.o=b.o;b.riparte=()=>{b.v=mal?0:b.vm*.6;b.hv=undefined;b.lat=b.vl=0;if(mal&&b.po!==undefined)b.s=b.po};return b};
/* seduto su una panca alta y: i piedi arrivano al fondo della barca */
const sied=(y,h=.44)=>y-SEDH-.005;
function navigli(){let b,f;
 // gozzo a motore: esce, gira fuori dal molo di ponente e rientra; al timone un pescatore seduto sulla panca di poppa
 b=nave('gozzo',{t:MO===1?'rosso':'mare',n:4,gr:['cose',MO===1?'tuga':'tenda']},[[-24.5,-29.5],[-17.5,-25],[-14,-13],[-13.5,8],[-13.5,40],[-13.5,58],[-19,78],[-42,112],[-84,136],[-122,122],[-122,100],[-94,86],[-60,82],[-36,78],[-20.5,69],[-15.5,57],[-17,42],[-20,26],[-21,4],[-27,-13],[-30.5,-23]],{vm:3.0,mo:1,po:0,s0:46,lu:[[0,1.25,2.6,1.0,1.,.95,.8]]});
 b.tim=abordo(b,'pesca',CL.M.p_timone?.50:.62,sied(.378),CL.M.p_timone?-1.80:-1.30,-Math.PI/2+.60,CL.M.p_timone?'p_timone':'timone');abordo(b,'donna',-.30,sied(.378),.62,Math.PI,'siedep');
 // lampara: esce da levante, si ferma al largo a salpare la rete, rientra
 b=nave('lampara',{t:'latte',n:2,gr:['cose','rete'],luci:1,vetri:.7},[[24,-26],[17,-21],[14,-8],[14,16],[13.5,40],[14,60],[24,82],[62,122],[120,144],[150,136],[146,110],[98,88],[50,80],[28,74],[16,62],[16,46],[20.5,30],[23,10],[27.5,-7],[29.5,-19]],{vm:2.7,mo:1,po:0,s0:262,so:[300,75]});b.lu=[...b.I.luci.map(l=>[l[0],l[1]-.03,l[2],.7,1.,.9,.68]),[...b.I.albero,1.,1.,.95,.85]];
 b.ciu=[];const B=b.I.bordo,yF=b.I.fondo;for(const[i,x,z]of[[0,B[0][0]-.62,1.30],[2,B[2][0]-.60,2.48]]){f=abordo(b,'pesca',x,yF,z,Math.PI/2+(i?.12:-.10),'fermo');b.ciu.push(f)}b.net=FLOTTA.rete(B,yF,'#2f7a63');b.m.add(b.net.m);
 // chi voga piano nel bacino di ponente, con la moglie a poppa e il bambino a prua
 b=nave('gozzetto',{t:'cielo',n:2,gr:['cose']},[[-44,-11],[-35,-8],[-29,2],[-31,17],[-41,20],[-48.5,11],[-49,-2]],{vm:1.0,re:1,po:0,s0:12});const sc=b.I.scalmi[0];b.o.im=.05;b.vo=abordo(b,'estate',0,sied(.333),.12,Math.PI,CL.M.p_rema?'p_rema':'rema');abordo(b,'abito',0,sied(.333),-.98,0,'siede');abordo(b,'bimbo',.04,.05,1.10,Math.PI,'siede');
 for(const e of[1,-1]){const m=FLOTTA.fai('remo',{t:'legno'});b.m.add(m);REM.push({m,e,b,sc:V3(e*sc[0],sc[1]+(CL.M.p_rema?.035:.075),sc[2]),pa:V3()})}
 // pescatore alla fonda fuori dal molo, seduto sulla panca con la canna fuori bordo
 b=nave('gozzo',{t:'corallo',n:5,gr:['cose']},[[-74,99],[-73,100],[-74,101],[-75,100]],{vm:.05,fo:1});b.can=abordo(b,'uomo',.12,sied(.378),.62,1.45,CL.M.p_attesa_s?'p_attesa_s':'siede',{v:{vecchio:1}});b.can.sed=1;
 // a vela, al largo: uno sloop col timoniere in piedi alla ruota e una latina che bordeggia piu' vicino
 b=nave('sloop',{t:'bianco',n:3,gr:['vele','cose'],doppia:'vele'},[[-420,330],[-150,262],[120,268],[420,340],[470,430],[150,470],[-180,460],[-470,430]],{vm:3.6,ve:1,s0:560,la:90});abordo(b,'uomo',0,.52,-4.10,0,CL.M.p_ruota?'p_ruota':'guida');abordo(b,'donna',.56,sied(.95),-2.7,-1.2,'siedep');
 if(MO!==1){b=nave('latina',{t:'bosco',n:2,gr:['vele','cose'],doppia:'vele'},MO===2?[[-250,176],[-110,164],[70,170],[195,162],[226,174],[120,190],[-70,180],[-226,190]]:[[-250,196],[-110,158],[70,176],[210,160],[262,206],[120,238],[-80,228],[-230,246]],{vm:2.1,ve:1,s0:120,la:60});if(CL.M.p_barra)abordo(b,'uomo',.36,.04,-1.80,-1.10,'p_barra',{v:{vecchio:1}});else abordo(b,'uomo',.62,sied(.48),-2.02,-.95,'timone',{v:{vecchio:1}});}
 // il battello passeggeri che fa la costa
 b=nave('traghetto',{t:'blu',n:0,vetri:.9},[[-1150,640],[-420,560],[380,560],[1100,650],[1450,1000],[0,1260],[-1450,1000]],{vm:7.2,s0:560,la:150,batt:1});b.lu=[[...b.I.albero,3,1.,1.,.95],[0,5.4,10.5,2.2,1.,.86,.6],[0,5.4,-4,2.6,1.,.86,.6],[0,5.4,-11,2.2,1.,.86,.6]];
 {const T_=['donna','uomo','abito','estate','bimba','nonna'],q=b.I.panche;for(let i=0;i<(mobile?6:12);i++){const p=q[(i*5+2)%q.length],t=T_[i%T_.length];abordo(b,t,[-2.2,-1.1,.9,2.0][(i*7)%4]+.1*(i%3),sied(p[1]),p[0]+.02,0,i%3?'siede':'siedep')}}
 for(const m of BA)FLOTTA.mossi.push(m.m)}
/* incontro previsto: entro 12 secondi la barca del giocatore passera' a meno di r metri? */
function incrocio(b,vx,vz,r){const X=pX-b.x,Z=pZ-b.z,c=Math.cos(ro),s=Math.sin(ro),ux=B.v.x*c-B.v.z*s-vx,uz=B.v.x*s+B.v.z*c-vz,q=ux*ux+uz*uz,t=q<.02?0:clamp(-(X*ux+Z*uz)/q,0,12);return Math.hypot(X+ux*t,Z+uz*t)<r}
function naviga(dt){[pX,pZ]=toH(B.p.x,B.p.z);const fuori=!!U||modo==='libero';const[kX,kZ]=toH(camera.position.x,camera.position.z),w=uVe.value;
 for(const b of BA){const I=b.I,lun=b.r.L,l=((b.s%lun)+lun)%lun,h0=b.hv??b.h??0,sn=Math.sin(h0),cs=Math.cos(h0);let vo=b.vm*(b.mo&&b.z<54?.62:1);
  if(mal&&b.po!==undefined){const d=(b.po-l+lun)%lun;vo=d<2||d>lun-1?0:Math.min(b.vm*1.5,.3+d*.2)}
  // sosta di pesca: rallenta, si ferma, riparte
  else if(b.so){const d=(b.so[0]-l+lun)%lun;if(b.fa>0){vo=0;if((b.fa-=dt)<=0)b.fa=-1}else if(b.fa<0){if(d>30&&d<lun-30)b.fa=0}else if(d<1.2)b.fa=b.so[1];else if(d<26)vo=Math.min(vo,.18+d*.10)}
  const X=pX-b.x,Z=pZ-b.z,d=Math.hypot(X,Z),av=X*sn+Z*cs,la=X*cs-Z*sn;
  // precedenza al giocatore: si scosta di lato se c'e' acqua, altrimenti si ferma
  let lt=0;if(fuori&&!b.fo){const lar=I.B*.5+(b.la?b.la:11),v2=b.v;if(b.la){if(av>-lar&&av<lar*2.6&&Math.abs(la+b.lat)<lar)lt=-(Math.sign(la+b.lat)||1)*(lar-Math.abs(la+b.lat))}else{const qui=Math.abs(la)<9&&av>-I.L*.5&&av<34;if(d<15||qui||d<60&&incrocio(b,sn*v2,cs*v2,13)){const e=-(Math.sign(la)||1)*13;if(d>15&&shoreD(b.x+cs*e,b.z-sn*e)>9&&shoreD(b.x+cs*e+sn*24,b.z-sn*e+cs*24)>9)lt=e;vo*=d<17||qui&&!lt?0:.45}}}
  if(!b.fo)for(const o of BA)if(o!==b&&!o.la&&!b.la){const x=o.x-b.x,z=o.z-b.z,r=Math.hypot(x,z);if(r<17&&sn*x+cs*z>0&&(BA.indexOf(o)<BA.indexOf(b)||o.fo))vo=Math.min(vo,r<11?0:.35)}
  let sp=0;if(b.re){const f=b.vo,c=CL[f.s][f.clip],u=((f.ti*c.f/c.n)%1+1)%1;b.fu=u;sp=palata(u);if(/rema/.test(f.clip))f.ve+=((vo<.2?0:vo<.6?.5:1)-f.ve)*Math.min(1,dt*2);vo*=.72+.62*sp}
  b.v+=(vo-b.v)*(1-Math.exp(-dt*(b.re?1.1:vo<b.v?.5:.28)));b.s+=b.v*dt;
  b.vl+=(clamp((lt-b.lat)*.25,-.45*b.v,.45*b.v)-b.vl)*Math.min(1,dt*.8);b.lat+=b.vl*dt;
  // rotta: la corda del giro un poco piu' avanti, poi il timone la insegue con dolcezza
  const a=Math.min(b.len,lun*.2);let p=inGiro(b.r,b.s+a*1.5);const ax=p.x,az=p.z;p=inGiro(b.r,b.s-a*.5);const dx=ax-p.x,dz=az-p.z,h=b.fo?.6+.16*Math.sin(time*.07)+.05*Math.sin(time*.023+1.):Math.atan2(dx,dz)+Math.atan2(b.vl,Math.max(b.v,.6));
  if(b.hv===undefined||dt>.3)b.hv=h;const g=wrapA(h-b.hv)*(1-Math.exp(-dt*(b.la?.5:1.2)));b.hv+=g;b.tn=(b.tn||0)+(clamp(g/Math.max(dt,1e-3),-.5,.5)-(b.tn||0))*Math.min(1,dt*2);b.h=b.hv;
  p=inGiro(b.r,b.s);b.x=p.x+Math.cos(b.h)*b.lat;b.z=p.z-Math.sin(b.h)*b.lat;
  const o=b.o;o.pi=b.mo||b.batt?-.009*b.v*(b.batt?.2:1):0;o.ri=b.tn*b.v*(b.batt?.02:.10)+(b.re?.012*sp:0);
  if(b.ve){const x=w.x*Math.cos(b.h)-w.y*Math.sin(b.h),k=clamp(x*2.2,-1,1);if(!b.lato)b.lato=1;if(b.lato*x<-.12&&(d=>d>70||Math.abs(b.tn)>.03)(Math.hypot(b.x-kX,b.z-kZ))){b.lato=-b.lato;FLOTTA.mura(b.m,b.lato)}o.ri+=-(b.lato*k>0?k:0)*(.13+.05*Math.min(1.4,w.z)+.02*Math.sin(time*.6+b.q))}
  FLOTTA.onda(o,b.x,b.z,b.h,dt,clamp((b.z-40)/120,0,1));b.m.position.set(b.x,o.y,b.z);b.m.rotation.set(o.p,b.h,o.r);b.m.updateMatrix();
  // eventi per i suoni: 'gozzo' quando una barca a motore passa vicino a chi guarda, 'remi' a ogni palata
  const r=Math.hypot(b.x-kX,b.z-kZ);if(b.mo){if(!b.ev&&r<34&&b.v>.6){b.ev=1;G.di('gozzo',HB(b.x,b.z,.6),b.len>4?1:0)}else if(b.ev&&r>55)b.ev=0}else if(b.re){if(sp>.5&&!b.ev&&b.v>.3){b.ev=1;if(r<45)G.di('remi',HB(b.x,b.z,.2))}else if(sp===0)b.ev=0}
  const via=mal||(b.la?r>230:r>420)?1:0;for(const f of b.g)f.via=via;b.vis=!(mal&&b.la&&b.ve);b.m.visible=b.vis;
  if(b.ciu){const la_=b.fa>4&&b.fa<b.so[1]-3;for(const f of b.ciu){const q=la_?(CL.M.p_salpa_rete?'p_salpa_rete':'tira'):'fermo';if(f.clip!==q){fa(f,q,.7,q==='fermo'?undefined:0);f.ve=1}}const e=b.ret=clamp((b.ret||0)+(la_?dt*.5:-dt*.4),0,1),N=b.net.m;N.visible=e>0&&b.vis&&r<160&&!mal;if(N.visible){N.position.y=-(1-e)*1.1;N.scale.set(1,1,1);if(r<90)b.net.muovi(dt,la_?.33:0)}}}
 for(const r of REM)remo(r)}
/* il remo: impugnatura nella mano, fermo nello scalmo; in acqua la pala sta di taglio */
const palata=u=>Math.max(0,Math.sin(u*PI2)),Zp=V3(0,0,1);
function remo(r){const f=r.b.vo;r.m.visible=!f.via&&r.b.m.visible;if(!r.m.visible)return;const D=VITA.presa;VITA.giunto(f,r.e<0?8:13,v1,D?(r.e<0?D.S:D.D):undefined);v1.set(-v1.x,v1.y+f.y,-v1.z+f.z);v3.copy(r.sc).sub(v1).normalize();r.m.position.copy(v1).addScaledVector(v3,-.075);r.m.quaternion.setFromUnitVectors(Zp,v3);const u=r.b.fu||0;q1.setFromAxisAngle(Zp,r.e*(.15+1.35*Math.min(1,Math.max(0,Math.sin(u*PI2)+.25)*2.2)));r.m.quaternion.multiply(q1);r.m.updateMatrix();r.pa.copy(v1).addScaledVector(v3,2.85).applyMatrix4(r.b.m.matrix);const L=r.b.m.userData.lv;if(r.m.userData.lv!==L){r.m.userData.lv=L;r.m.geometry=r.m.userData.g[L]}}
function barche(dt){if(FLOTTA.pronta)return naviga(dt);[pX,pZ]=toH(B.p.x,B.p.z);const fuori=!!U||modo==='libero',pv=Math.abs(B.spd);const[kX,kZ]=toH(camera.position.x,camera.position.z);
 for(const b of BA){const l=((b.s%b.r.L)+b.r.L)%b.r.L;let vo=b.vm*(b.mo&&b.z<54?.62:1);if(mal&&b.po!==undefined){const d=(b.po-l+b.r.L)%b.r.L;vo=d<2||d>b.r.L-1?0:Math.min(b.vm*1.5,.3+d*.2)}
  const X=pX-b.x,Z=pZ-b.z,d=Math.hypot(X,Z);
  if(b.la){const k=d<b.la*1.6&&fuori?b.la:0;b.sc=(b.sc||0)+clamp(k-(b.sc||0),-9*dt,9*dt)}else if(fuori&&!b.fo){if(d<17||d<36&&pv>.5)vo=0;else if(d<60&&pv>.5)vo*=.55}
  if(!b.fo)for(const o of BA)if(o!==b&&!o.la){const x=o.x-b.x,z=o.z-b.z,r=Math.hypot(x,z);if(r<14&&Math.sin(b.h||0)*x+Math.cos(b.h||0)*z>0&&(BA.indexOf(o)<BA.indexOf(b)||o.fo))vo=Math.min(vo,.15)}
  let sp=0;if(b.re){const f=b.vo,c=CL[f.s].rema,u=(f.ti*c.f/c.n)%1;sp=Math.max(0,Math.sin(u*PI2));if(f.clip==='rema')f.ve=vo<.2?.25:1;vo*=.62+.85*sp}
  b.v+=(vo-b.v)*(1-Math.exp(-dt*(b.re?1.3:vo<b.v?.55:.3)));b.s+=b.v*dt;const a=Math.min(b.len,b.r.L*.2);let p=inGiro(b.r,b.s+a);const ax=p.x,az=p.z;p=inGiro(b.r,b.s-a);const dx=ax-p.x,dz=az-p.z,h=b.fo?.6+.16*Math.sin(time*.07):Math.atan2(dx,dz);p=inGiro(b.r,b.s);const tn=b.hp===undefined?0:wrapA(h-b.hp)/Math.max(dt,.001);b.hp=h;b.h=h;b.x=p.x;b.z=p.z;if(b.sc){const e=Math.max(d,1);b.x-=X/e*b.sc;b.z-=Z/e*b.sc}
  const o=clamp((b.z-40)/120,0,1),am=(1+o*2.2+cur*2.4)*(b.len>9?.15:1),t=time+b.q;b.tn=(b.tn||0)+(clamp(tn,-.6,.6)-(b.tn||0))*Math.min(1,dt*2);
  b.m.position.set(b.x,(b.y??.04)+.05*am*Math.sin(t*1.3)+.02*b.v*(b.mo?1:0),b.z);b.m.rotation.set(-.018*b.v*(b.mo?1:0)+.022*am*Math.sin(t*1.05),h,(b.ve?-.20-.05*Math.sin(t*.6):0)+b.tn*(b.mo?-.35:0)*b.v*.4+.035*am*Math.sin(t*1.45+1.)+(b.re?.02*sp:0),'YXZ');b.m.updateMatrix();
  // eventi per chi fa i suoni: 'gozzo' quando una barca a motore passa vicino a chi guarda, 'remi' a ogni palata
  if(b.mo){const r=Math.hypot(b.x-kX,b.z-kZ);if(!b.ev&&r<34&&b.v>.6){b.ev=1;G.di('gozzo',HB(b.x,b.z,.6),b.len>4?1:0)}else if(b.ev&&r>55)b.ev=0}else if(b.re){if(sp>.5&&!b.ev&&b.v>.3){b.ev=1;if(Math.hypot(b.x-kX,b.z-kZ)<45)G.di('remi',HB(b.x,b.z,.2))}else if(sp===0)b.ev=0}
  for(const f of b.g)f.via=mal||b.la&&d>260?1:0;b.m.visible=!(mal&&b.la&&b.ve)}
 for(const r of REM){const f=r.b.vo;r.m.visible=!f.via;VITA.giunto(f,r.e>0?8:13,v1);v1.set(-v1.x,v1.y+f.y,-v1.z+f.z);v2.set(-r.e*.95,.80,-.30);v3.copy(v2).sub(v1).normalize();r.m.position.copy(v1).addScaledVector(v3,.05);r.m.quaternion.setFromUnitVectors(ZP,v3);r.pa=v3.clone?r.pa||V3():0;r.pa.copy(v1).addScaledVector(v3,3.3).applyMatrix4(r.b.m.matrix)}}
/* ───────── Stoffe al vento: panni, tende, ombrelloni, reti stese, bandierine in una maglia sola ───────── */
const uVe={value:V3(.2,.98,.25)},uChi={value:0};let TELE=null;
const ANIMA=`in vec4 ta,tb;in vec3 td;
void anima(inout vec3 p,inout vec3 n){float k=ta.x,u=ta.y,v=ta.z,c=cos(tb.w),s=sin(tb.w),F=vw.z,sd=ta.w*41.,ph=time*(2.0+4.2*F)+sd;vec2 w=vec2(vw.x*c-vw.y*s,vw.x*s+vw.y*c)*F;
 if(k<.5||k>4.5){float b=k>4.5?1.8:1.;float a=atan(w.y*1.7*b+.30*F*b*sin(ph*.7+p.x*2.)+.05*sin(time*1.3+sd)),d=-p.y,x=p.x*(k>4.5?9.:6.5)+ph*1.5+v*4.,r=(.02+.075*F)*v;p.z+=sin(a)*d+r*sin(x);p.y=-cos(a)*d;p.x+=w.x*d*.55;n=normalize(vec3(-r*6.5*cos(x),sin(a),cos(a)));}
 else if(k<1.5){float o=max(v-1.,0.),m=min(v,1.);p.y+=sin(m*3.1416)*(-.05+.09*F*sin(ph+u*1.4+m*2.));if(o>0.){float a=w.y*.9+(.10+.7*F)*sin(ph*1.5+u*5.);p.z+=sin(a)*o*.27;p.y+=(1.-cos(a))*o*.27;n=normalize(vec3(-.5*F*cos(ph*1.5+u*5.),sin(a),cos(a)));}else n=normalize(n+vec3(0.,0.,cos(m*3.1416)*.12*F*sin(ph+u*1.4)));}
 else if(k<2.5){float m=min(v,1.),o=max(v-1.,0.),R=length(p.xz)+1e-4;float a=.05*F*sin(ph*.8)+.02*F*sin(ph*2.1);p.y+=F*.035*m*sin(ph*1.7+u*3.)+a*p.x*.5;p.xz+=normalize(p.xz+1e-5)*o*(.05+.35*F*sin(ph*1.6+u*4.))*step(1e-3,o);
  vec3 q=vec3(p.xz/R*(.055+.05*m*(1.-m)*2.+.012*sin(u*8.)),0.).xzy;q.y=-m*td.x*1.04-o*.6;q.x+=F*.03*m*sin(ph*1.3);p=mix(p,q,chiu);n=normalize(mix(n,vec3(cos(u),.1,sin(u)),chiu));}
 else if(k>3.5){float a=w.y*.35+.10*F*sin(ph*.8+u*4.);p.z+=sin(a)*v*td.y*sin(clamp(u+.5,0.,1.)*3.1416)*.9+.03*sin(u*9.+v*5.+sd);n=normalize(vec3(-.25*cos(u*9.+v*5.+sd),sin(a),1.));}
 p=vec3(p.x*c+p.z*s,p.y,-p.x*s+p.z*c)+tb.xyz;n=vec3(n.x*c+n.z*s,n.y,-n.x*s+n.z*c);}
`;
function teleInit(){const P=[],N=[],U=[],C=[],X=[],A_=[],B_=[],D_=[],I=[],S_=PORT.strati.nomi,Kt=(S_.tessuto??25)/255,Kr=(S_.rete??24)/255,rad=h=>{const c=new T.Color(h);return[c.r,c.g,c.b].map(x=>Math.sqrt(Math.min(1,x/1.4)))};
 const pt=(p,n,u,c,k,ta,tb,td,ao=.9)=>{P.push(...p);N.push(...n);U.push(...u);C.push(...c);X.push(ao,k,tb[1]<7?.16:.05,0);A_.push(...ta);B_.push(...tb);D_.push(...td);return P.length/3-1},qd=(a,b,c,d)=>I.push(a,b,c,a,c,d);
 for(const[t,x,y,z,ry,w,h,q,c1,c2,se]of V.tele){const b=[x,y,z,ry],d=[w,h,q],sm=se/256,k1=rad(c1),k2=rad(c2);
  if('lmc'.includes(t)){const n=w>.9?6:4,m=5,g=[];for(let i=0;i<=n;i++)for(let j=0;j<=m;j++){const u=i/n-.5,v=j/m,r=t==='m'?(v<.32?1:.74):t==='c'?1:1,mz=t==='c'&&v>.35?.12*(1-Math.abs(Math.abs(u)*4-1)):0;g.push(pt([u*w*r,-v*h+(t==='m'&&Math.abs(u)>.4&&v<.33?-.05:0),0],[0,0,1],[u*w/2,v*h/2],t==='l'&&(v>.86&&v<.93)?k2:t==='m'&&j===1?k2:k1,Kt,[0,u,v,sm],b,d))}
   for(let i=0;i<n;i++)for(let j=0;j<m;j++){if(t==='c'&&j>1&&(i===n/2||i===n/2-1)&&n===4&&0)continue;const a=i*(m+1)+j;qd(g[a],g[a+1],g[a+m+2],g[a+m+1])}}
  else if(t==='t'){const n=Math.max(4,Math.round(w/.24)),L=Math.hypot(h,q),nn=[0,q/L,h/L];for(let i=0;i<n;i++){const c=i%2?k2:k1,g=[];for(const e of[0,1])for(let j=0;j<=6;j++){const u=(i+e)/n-.5,v=j<5?j/4:1+(j-4)/2,o=Math.max(0,v-1);g.push(pt(j<5?[u*w,-h*v,q*v]:[u*w,-h-o*(.24+.05*Math.sin((i+e*.5)*3.14)),q+.01],j<5?nn:[0,0,1],[u*w/2,v*L/2],c,Kt,[1,u*w,v,sm],b,d))}for(let j=0;j<6;j++)qd(g[j],g[j+1],g[j+8],g[j+7])}}
  else if(t==='o'){const n=8;for(let i=0;i<n;i++){const c=i%2?k2:k1,g=[];for(const e of[0,.5,1])for(let j=0;j<=5;j++){const a=(i+e)/n*PI2,v=j<4?j/3:1,r=w*v*(1-.045*Math.sin(e*Math.PI)*v),o=j<4?0:(j-3)/2*.20,l=Math.hypot(w,h);g.push(pt([Math.cos(a)*r,-h*v*v*.55-h*.45*v-o+.03*Math.sin(e*Math.PI)*v,Math.sin(a)*r],j<4?[Math.cos(a)*h/l,w/l,Math.sin(a)*h/l]:[Math.cos(a),0,Math.sin(a)],[e*w*.3,v*w/2],c,Kt,[2,a,v+o,sm],b,d))}for(let k=0;k<2;k++)for(let j=0;j<5;j++)qd(g[k*6+j],g[k*6+j+1],g[k*6+j+7],g[k*6+j+6])}}
  else if(t==='n'){const n=8,g=[];for(const e of[-1,1])for(let i=0;i<=n;i++){const a=i/n*Math.PI;g.push(pt([Math.cos(a)*w,Math.sin(a)*h,e*q],[Math.cos(a),Math.sin(a),0],[a*.35,e*q*1.0],k1,Kr,[3,0,0,sm],b,d))}for(let i=0;i<n;i++)qd(g[i],g[i+1],g[i+n+2],g[i+n+1]);
   for(const e of[-1,1]){const c=pt([0,h*.45,e*q*.55],[0,0,e],[0,0],k1,Kr,[3,0,0,sm],b,d),r=[];for(let i=0;i<=n;i++){const a=i/n*Math.PI;r.push(pt([Math.cos(a)*w,Math.sin(a)*h,e*q],[0,0,e],[Math.cos(a)*w,Math.sin(a)*h],k1,Kr,[3,0,0,sm],b,d))}for(let i=0;i<n;i++)I.push(c,r[i],r[i+1])}}
  else if(t==='r'){const n=12,m=6,g=[];for(let i=0;i<=n;i++)for(let j=0;j<=m;j++){const u=i/n-.5,v=j/m;g.push(pt([u*w,-v*h-.22*Math.sin((u+.5)*Math.PI)*(1-v*.4),0],[0,0,1],[u*w/1.4,v*h/1.4],k1,Kr,[4,u,v,sm],b,d))}for(let i=0;i<n;i++)for(let j=0;j<m;j++){const a=i*(m+1)+j;qd(g[a],g[a+1],g[a+m+2],g[a+m+1])}}
  else{const g=[];for(let j=0;j<=4;j++)for(const e of[-1,1]){const v=j/4,l=e*w*.5*(1-v);g.push(pt([l,-v*h+Math.tan(q)*l,0],[0,0,1],[l,v*h],k1,Kt,[5,l,v,sm],b,d))}for(let j=0;j<4;j++)qd(g[j*2],g[j*2+2],g[j*2+3],g[j*2+1])}}
 const g=new T.BufferGeometry();for(const[k,a,n]of[['position',P,3],['normal',N,3],['uv',U,2],['col',C,3],['aux',X,4],['ta',A_,4],['tb',B_,4],['td',D_,3]])g.setAttribute(k,new T.Float32BufferAttribute(a,n));g.setIndex(I);
 const mat=new T.ShaderMaterial({glslVersion:T.GLSL3,side:T.DoubleSide,uniforms:{...uLu,em:{value:1},vic:{value:1},vw:uVe,chiu:uChi},vertexShader:LANDV.replace('uniform float clipY,mirH;','uniform float clipY,mirH,chiu;\n#if LEG<1\nuniform float time;\n#endif\nuniform vec3 vw;').replace('void main(){',ANIMA+'void main(){').replace('vec3 p=position,n=normal;','vec3 p=position,n=normal;anima(p,n);'),
  fragmentShader:SKY+LIGHTS+LANDF.replace('if(L.y<clipY)discard;',`if(L.y<clipY)discard;if(K==${(S_.rete??24).toFixed(1)}){vec2 g=U*24.,f=fwidth(g);vec2 a=abs(fract(g)-.5);float w=.10,l=max(smoothstep(.5-w-f.x,.5-w+f.x*.5,a.x),smoothstep(.5-w-f.y,.5-w+f.y*.5,a.y)),t=mix(l,.46,smoothstep(.35,.9,max(f.x,f.y)));if(t<fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*.9+.05)discard;}`)});
 TELE=new T.Mesh(g,mat);TELE.frustumCulled=false;land.add(TELE);
 // ombra vera di tende, ombrelloni e panni nella mappa del sole (che e' ferma: si rifa' solo quando gli ombrelloni si aprono o si chiudono)
 const so=new T.Mesh(g,new T.ShaderMaterial({glslVersion:T.GLSL3,side:T.DoubleSide,uniforms:{time:uT,vw:uVe,chiu:uChi},vertexShader:'uniform float time,chiu;uniform vec3 vw;'+ANIMA+'void main(){if(ta.x>2.5&&ta.x<4.5){gl_Position=vec4(2.,2.,2.,1.);return;}vec3 p=position,n=normal;anima(p,n);gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}',fragmentShader:'out vec4 o;void main(){o=vec4(1);}'}));so.frustumCulled=false;shScena.children[0].add(so);shSun.set(0,0,0)}
let chP=0;
/* ───────── Cime: catenarie sottili sempre rivolte a chi guarda; la freccia dipende da quanto la barca si allontana ───────── */
let COR=null;const NC=120,cime=[];
function cimeInit(){const n=9,P=[],I=[];for(let i=0;i<=n;i++)for(const e of[-1,1])P.push(i/n,e,0);for(let i=0;i<n;i++){const a=i*2;I.push(a,a+1,a+3,a,a+3,a+2)}const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);const at=['ca','cb','cc'].map(k=>{const q=new T.InstancedBufferAttribute(new Float32Array(NC*4),4).setUsage(T.DynamicDrawUsage);g.setAttribute(k,q);return q});g.instanceCount=0;
 const m=new T.Mesh(g,new T.ShaderMaterial({glslVersion:T.GLSL3,side:T.DoubleSide,alphaToCoverage:true,uniforms:{...uLu,pxa:VITA.uPxa},vertexShader:`in vec4 ca,cb,cc;uniform float pxa;uniform vec3 cam;uniform float clipY,mirH;out vec3 P,N;out vec3 C;out float al,ly;void main(){float t=position.x;vec3 p=mix(ca.xyz,cb.xyz,t);p.y-=4.*ca.w*t*(1.-t);vec3 d=normalize(cb.xyz-ca.xyz+vec3(0.,-4.*ca.w*(1.-2.*t),0.));vec4 w=modelMatrix*vec4(p,1.);vec3 D=mat3(modelMatrix)*d,V=cam-w.xyz;float r=length(V);vec3 s=normalize(cross(D,V)+1e-5);float h=max(cb.w,r*pxa*.62);al=min(1.,cb.w/h*1.5);w.xyz+=s*position.y*h;ly=p.y;P=w.xyz;N=normalize(normalize(V)+s*position.y*.8);C=cc.rgb;gl_Position=projectionMatrix*viewMatrix*w;}`,
  fragmentShader:SKY+LIGHTS+LUCE+`in vec3 P,N,C;in float al,ly;out vec4 o;uniform float ms;uniform vec3 cam;uniform float fogK;void main(){if(ly<max(clipY,-.25))discard;bool sfu=ms<1.||clipY>-50.;if(sfu&&al<fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))))discard;float d=distance(cam,P);vec3 n=normalize(N);vec3 c=C*(sky(vec3(0,1,0),7.)*(.55+.45*n.y)+cSun*(1.1-.88*storm)*.33*max(dot(n,sunDir),0.)*sole(P,n,1.)+cLam*town*.10+cFl*flash.w*.1);if(ly<.35)c*=.55;o=vec4(mix(c,fogC(normalize(P-cam)),1.-exp(-pow(d*fogK,1.15))),sfu?1.:al);}`}));
 m.frustumCulled=false;land.add(m);COR={m,g,at};
 // barche ferme: a poppa due cime incrociate alla banchina, a prua una che scende in acqua; se stanno di fianco, una per estremita'
 if(FLOTTA.pronta)cime.push(...FLOTTA.ormeggi());else for(const b of gozzi){const u=b.userData,L=b.geometry.boundingBox||(b.geometry.computeBoundingBox(),b.geometry.boundingBox),z1=L.max.z*.93,gr=L.max.x,y=Math.min(1.15,gr>1.3?1.35:.80);if(b.geometry===PORT.GE.gozzo0||1){b.updateMatrix();for(const e of[-1,1]){v1.set(0,y,e*z1).applyMatrix4(b.matrix);const X=v1.x,Z=v1.z,dx=X-b.position.x,dz=Z-b.position.z,l=Math.hypot(dx,dz);if(Z<-36.4&&Math.abs(X)<72){for(const f of Math.abs(dx)>Math.abs(dz)?[Math.sign(dx)]:[-1,1])cime.push({b,l:[f*(Math.abs(dx)>Math.abs(dz)?0:gr*.45),y,e*z1*.93],a:[X+f*1.5,1.665,-46.42],c:[.52,.45,.33],w:.016})}else cime.push({b,l:[0,y,e*z1],a:[X+dx/l*4.6,-.9,Z+dz/l*4.6],c:[.42,.40,.34],w:.014})}}}
 for(const c of cime){v1.set(...c.l).applyMatrix4(c.b.matrix);c.L=Math.hypot(v1.x-c.a[0],v1.y-c.a[1],v1.z-c.a[2])*1.035+.02}
 const an=cime.filter(c=>c.a[1]>1);if(an.length)land.add(new T.Mesh(mb(an.flatMap(c=>[[new T.TorusGeometry(.075,.015,6,14),{p:[c.a[0],1.63,c.a[2]-.03],r:[Math.PI/2-.22,0,0],c:'#4a4038',k:200+(PORT.strati.nomi.ruggine??18)}],[bxg(.10,.03,.05),{p:[c.a[0],1.612,c.a[2]-.09],c:'#3c342e',k:200+(PORT.strati.nomi.ruggine??18)}]])),barcaM));
 for(const p of A)if(p.lenza)LEN.push(p.f);const a=BA.find(b=>b.can);if(a)LEN.push(a.can);PT=VITA.punta(1)}
const LEN=[],BOA=V3();let PT=null;
const FILI=[];
function cimeStep(){let n=0;const[ca,cb,cc]=COR.at,put=(a,b,s,w,c)=>{if(n>=NC)return;ca.setXYZW(n,a.x,a.y,a.z,s);cb.setXYZW(n,b.x,b.y,b.z,w);cc.setXYZW(n++,c[0],c[1],c[2],0)};
 for(const c of cime){v1.set(...c.l).applyMatrix4(c.b.matrix);v2.set(...c.a);const d=v1.distanceTo(v2);put(v1,v2,Math.sqrt(Math.max(0,.375*d*(c.L-d))),c.w,c.c)}
 for(const l of FILI)if(l.on)put(l.a,l.b,l.s,l.w,l.c);
 if(PT)for(const f of LEN){if(f.via||f.clip!=='canna')continue;VITA.giunto(f,PT.o,v1,PT.v);const s=Math.sin(f.h),c=Math.cos(f.h);v2.set(v1.x*c+v1.z*s+f.x,v1.y+f.y,-v1.x*s+v1.z*c+f.z);if(f.su)v2.applyMatrix4(f.su.matrix);const h=f.su?f.h+f.su.rotation.y:f.h;v3.set(v2.x+Math.sin(h)*1.7+.12*Math.sin(time*.6+f.se*9.),-.05,v2.z+Math.cos(h)*1.7);put(v2,v3,.10+.12*uVe.value.z,.0035,[.75,.78,.80])}
 if(!U&&modo==='porto'){const[bx]=toH(B.p.x,B.p.z);for(const[x,y,z]of ORM){let h=null;for(const e of[1,-1]){v2.set(x*e,y,z).applyMatrix4(boat.matrixWorld);const q=toH(v2.x,v2.z);if(!h||q[1]<h[1]){h=q;v1.set(q[0],v2.y,q[1])}}if(v1.z>-28)continue;const X=Math.round(v1.x/9)*9,k=Math.sign(v1.x-bx)||1;for(const o of[0,1]){v2.set(X+9*o*k,2.02,-46.85);const d=v1.distanceTo(v2);if(d<24)put(v1,v2,.045*d+.03*Math.sin(time*.8+z+o),.03,[.55,.49,.37])}}}
 COR.g.instanceCount=n;for(const a of COR.at)a.needsUpdate=true}
/* gallocce del Maestrale a poppa e a prua: le cime vanno alle bitte, che stanno ogni nove metri */
const ORM=[[2.73,2.12,-9.9],[2.0,3.22,7.8]];
/* ───────── Fumo dei comignoli e acqua della fontana: quadretti mossi nello shader ───────── */
let FUM=null;
function fumoInit(){const l=V.fumo.slice().sort((a,b)=>Math.abs(a[0]+4)-Math.abs(b[0]+4)).reduce((a,q)=>{if(q[2]>-100&&a.every(o=>Math.hypot(o[0]-q[0],o[2]-q[2])>9))a.push(q);return a},[]).slice(0,mobile?5:MO===1?26:14),ia=[],ib=[],np=mobile?12:MO===1?34:26;l.forEach((q,j)=>{for(let i=0;i<np;i++){ia.push(q[0],q[1],q[2],((j*37)%17)/17);ib.push(i/np,0,.75+.5*((j*13)%7)/7,0)}});const f=V.fontane?.[0];if(f)for(let i=0;i<70;i++){ia.push(f[0],f[1],f[2],Math.random());ib.push(i/70,1,f[3],f[4])}if(!ia.length)return;
 const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);g.setAttribute('ia',new T.InstancedBufferAttribute(new Float32Array(ia),4));g.setAttribute('ib',new T.InstancedBufferAttribute(new Float32Array(ib),4));g.instanceCount=ia.length/4;
 FUM=new T.Mesh(g,new T.ShaderMaterial({glslVersion:T.GLSL3,transparent:true,depthWrite:false,uniforms:{...uLu,vw:uVe},vertexShader:`in vec4 ia,ib;uniform vec3 vw;uniform float time;out vec2 u;out vec3 P;out float a,k,sd,hy;void main(){u=position.xy;k=ib.y;sd=fract(ia.w*7.3+ib.x*5.7);vec3 p=ia.xyz;float s;
 if(k<.5){float g=fract(time*.075+ib.x+ia.w),T=g*13.3;float F=vw.z;vec2 d=vw.xy*F*7.5*T*(.30+.70*g);p+=vec3(d.x,(1.55*T*(1.-.38*g))/(1.+F*1.7),d.y)+vec3(sin(T*1.1+sd*6.),0.,cos(T*.9+sd*6.))*.34*g*T*.25;s=(.26+2.7*pow(g,.85))*ib.z;a=.92*pow(1.-g,1.35)*smoothstep(0.,.03,g)*ib.z;}
 else{float g=fract(time*1.15+ib.x*7.+ia.w),h=6.2832*sd;p+=vec3(cos(h)*g*ib.w*.55,ib.z+.95*g-2.2*g*g*max(ib.z*.6,.5),sin(h)*g*ib.w*.55);s=.035+.03*g;a=.55*(1.-g*.5);}
 vec4 w=modelMatrix*vec4(p,1.);P=w.xyz;vec4 v=viewMatrix*w;float c=cos(sd*6.28+ib.x*3.),q=sin(sd*6.28+ib.x*3.);vec2 g2=mat2(c,q,-q,c)*position.xy;hy=g2.y;v.xy+=g2*s;gl_Position=projectionMatrix*v;}`,
 fragmentShader:SKY+`in vec2 u;in vec3 P;in float a,k,sd,hy;out vec4 o;uniform sampler2D fT;uniform vec3 cam;uniform float fogK;void main(){float r=dot(u,u);if(r>1.)discard;float t=k>.5?1.:mix(.55,1.15,texture(fT,u*.10+vec2(sd*3.1,sd)).r);float al=a*(1.-r)*(1.-r*.4)*clamp(t,0.,1.3);vec3 V=normalize(P-cam);vec3 c=k>.5?vec3(.75,.82,.88)*(sky(vec3(0,1,0),7.)*.95+cSun*(1.1-.88*storm)*(.10+.30*pow(max(dot(V,sunDir),0.),6.))):mix(vec3(${MO===1?'.44,.47,.54':'.40,.42,.46'}),vec3(${MO===1?'.98,.97,.95':'.80,.79,.77'}),smoothstep(-.55,.75,hy))*(sky(vec3(0,1,0),7.)*.92+cSun*(1.1-.88*storm)*(.20*smoothstep(-.4,.8,hy)+.30*pow(max(dot(V,sunDir),0.),6.)));float d=distance(cam,P);c=mix(c,fogC(V),1.-exp(-pow(d*fogK,1.15)));o=vec4(c,al);}`}));
 FUM.frustumCulled=false;FUM.renderOrder=4;land.add(FUM)}
/* ───────── Fuochi di via, fari, lampade di bordo ───────── */
let LUM=null;const NL=64;
function lumiInit(){const g=new T.BufferGeometry(),p=new T.BufferAttribute(new Float32Array(NL*4),4).setUsage(T.DynamicDrawUsage),c=new T.BufferAttribute(new Float32Array(NL*3),3).setUsage(T.DynamicDrawUsage);g.setAttribute('lp4',p);g.setAttribute('lc3',c);g.setAttribute('position',new T.BufferAttribute(new Float32Array(NL*3),3));LUM=new T.Points(g,new T.ShaderMaterial({glslVersion:T.GLSL3,transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{map:{value:glow},H:{value:720},k:{value:1}},vertexShader:`in vec4 lp4;in vec3 lc3;uniform float H;out vec3 c;void main(){vec4 v=modelViewMatrix*vec4(lp4.xyz,1.);gl_Position=projectionMatrix*v;gl_PointSize=min(160.,max(3.5,lp4.w*H*projectionMatrix[1][1]*.5/max(.1,-v.z)));c=lc3;}`,fragmentShader:`in vec3 c;uniform sampler2D map;uniform float k;out vec4 o;void main(){o=vec4(c*texture(map,gl_PointCoord).a*k*1.6,0.);}`}));LUM.frustumCulled=false;LUM.renderOrder=5;land.add(LUM);LUM.userData={p,c};
 if(FLOTTA.pronta)LAMB.push(...FLOTTA.lumi());else for(const m of gozzi)if([PORT.GE.lampara0,PORT.GE.lampara1].includes(m.userData.g?.[0]??m.geometry))LAMB.push([m,[0,5.7,.4,1.3,1.,.93,.75]]);LUM.onBeforeRender=()=>{const t=R.getRenderTarget();LUM.material.uniforms.H.value=t?t.height:H}}
const LAMB=[];
function lumiStep(){const nt=townS*Math.min(1,nkS*6),{p,c}=LUM.userData;LUM.visible=nt>.12;LUM.material.uniforms.k.value=nt;if(!LUM.visible)return;let n=0;const put=(m,l,f=1)=>{if(n>=NL)return;v1.set(l[0],l[1],l[2]).applyMatrix4(m.matrix);p.setXYZW(n,v1.x,v1.y,v1.z,l[3]);c.setXYZ(n++,l[4]*f,l[5]*f,l[6]*f)};
 for(const[m,l]of LAMB)put(m,l);for(const b of BA)if(b.lu&&b.m.visible)for(const l of b.lu)put(b.m,l);for(const z of MZ)if(z.m.visible&&(z.via||z.ev!=='motorino'))for(const l of z.lu)put(z.m,l,z.ev==='muletto'?(z.via&&Math.sin(time*7)>.2?1:0):1);
 for(const a of AU)if(a.m.visible){a.m.updateMatrix();for(const e of[-.48,.48]){put(a.m,[e,.62,1.5,2.4,1.,.92,.72]);put(a.m,[e,.66,-1.55,.8,1.,.08,.05])}}
 LUM.geometry.setDrawRange(0,n);p.needsUpdate=c.needsUpdate=true}
/* ───────── Scie: schiuma versata nella stessa mappa della scia del peschereccio, cosi' il mare la disegna e la scioglie da solo ───────── */
let SCI=null;const NS_=48;
function scieInit(){const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);const a=new T.InstancedBufferAttribute(new Float32Array(NS_*4),4).setUsage(T.DynamicDrawUsage);g.setAttribute('iw',a);const m=new T.Mesh(g,new T.ShaderMaterial({glslVersion:T.GLSL3,transparent:true,depthTest:false,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,uniforms:{cen:uWc,fT:{value:foamT.texture},time:uT},vertexShader:`in vec4 iw;uniform vec2 cen;out vec2 u,q;out float k;void main(){u=position.xy;q=iw.xy+u*iw.z;k=iw.w;gl_Position=vec4((q-cen)/${(WW/2).toFixed(1)},0.,1.);}`,fragmentShader:`in vec2 u,q;in float k;uniform sampler2D fT;uniform float time;out vec4 o;void main(){float r=dot(u,u);if(r>1.)discard;float a=(1.-r)*k*(.25+1.5*texture(fT,q*.23+time*.05).r);o=vec4(a,a*.45,0.,0.);}`}));m.frustumCulled=false;const s=new T.Scene();s.add(m);SCI={s,g,a}}
function scieStep(dt){let n=0;const put=(x,z,r,k)=>{if(n>=NS_)return;const w=HB(x,z);if(Math.abs(w.x-wkC.x)>WW*.48||Math.abs(w.z-wkC.y)>WW*.48)return;SCI.a.setXYZW(n++,w.x,w.z,r,k)};
 for(const b of BA){if(b.ret>.6&&b.I){const s=Math.sin(b.h),c=Math.cos(b.h),q=b.I.bordo[1];for(const z of[-.35,.35])put(b.x+s*(q[2]+z)+c*(q[0]+.3),b.z+c*(q[2]+z)-s*(q[0]+.3),.6,dt*.5)}if(b.la||b.fo||b.v<.15)continue;const s=Math.sin(b.h),c=Math.cos(b.h),k=b.v*dt,gr=b.len>4;if(b.I){const L=b.I.L,W=b.I.B,P=(l,a,r_,k_)=>put(b.x+s*l+c*a,b.z+c*l-s*a,r_,k_),f=b.ve?.75:b.re?.45:1;if(b.mo)P(-L*.5-.35,0,gr?1.35:.9,k*1.3);else P(-L*.5-.1,0,.5,k*.4);for(const e of[-1,1]){P(L*.44,e*W*.13,gr?.62:.48,k*1.9*f);P(L*.27,e*(W*.40),gr?.70:.52,k*1.25*f);P(-L*.05,e*(W*.5+.16),gr?.6:.45,k*.45*f)}}else if(b.mo){put(b.x-s*(b.len+.1),b.z-c*(b.len+.1),gr?1.25:.8,k*1.15);for(const e of[-1,1])put(b.x+s*b.len*.55+c*e*(gr?1.7:1.05),b.z+c*b.len*.55-s*e*(gr?1.7:1.05),gr?.75:.5,k*.62)}else put(b.x-s*b.len,b.z-c*b.len,.55,k*.35)}
 for(const r of REM)if(r.pa&&r.m.visible){const g=r.pa.y<(CL.M.p_rema?.02:.12)?1:0;if(g)put(r.pa.x,r.pa.z,.5,dt*1.0);if(g!==r.giu){r.giu=g;const w=HB(r.pa.x,r.pa.z,.03);if(w.distanceToSquared(camera.position)<1600)for(let i=0;i<5;i++)emit(w.x+rnd(.12,-.12),w.y,w.z+rnd(.12,-.12),rnd(.35,-.35),rnd(g?1.1:.6,.3),rnd(.35,-.35),rnd(.4,.2),1)}}
 if(!n)return;SCI.g.instanceCount=n;SCI.a.needsUpdate=true;const a=R.autoClear,t=R.getRenderTarget();R.autoClear=false;R.setRenderTarget(wk[wi]);R.render(SCI.s,fsCam);R.setRenderTarget(t);R.autoClear=a}
/* scie lontane: dove la mappa della schiuma non arriva (e sul telefono sempre) una striscia posata sulle onde con la scia di poppa e i baffi di prua */
let SCL=null;
function lungheInit(){const nu=22,nv=8,P=[],I=[];for(let i=0;i<=nu;i++)for(let j=0;j<=nv;j++)P.push(Math.pow(i/nu,1.5),j/nv*2-1,0);for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const a=i*(nv+1)+j;I.push(a,a+1,a+nv+2,a,a+nv+2,a+nv+1)}
 const g=new T.InstancedBufferGeometry(),at=['ia','ib'].map(k=>{const q=new T.InstancedBufferAttribute(new Float32Array(32),4).setUsage(T.DynamicDrawUsage);g.setAttribute(k,q);return q});g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);g.instanceCount=0;
 // ia: x, z, rotta, forza; ib: lunghezza e larghezza dello scafo, lunghezza della scia, curva
 const m=new T.Mesh(g,new T.ShaderMaterial({glslVersion:T.GLSL3,transparent:true,depthWrite:false,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-60,uniforms:{...uLu,...OCU,foamT:{value:foamT.texture}},vertexShader:LSG+`in vec4 ia,ib;uniform sampler2D d0,d1,d2;uniform vec3 cam;uniform float clipY;out vec3 P;out vec4 w;out vec3 e;void main(){float s=position.x*(ib.x+ib.z),W=ib.y*.5+.5+s*.27,a=position.y*W,z=ib.x*.5+.4-s,t=max(0.,-z);vec2 f=vec2(sin(ia.z),cos(ia.z)),q=ia.xy+f*z+vec2(f.y,-f.x)*(a+ib.w*t*t*.5);float l=2.;vec3 D=(textureLod(d0,q/LS.x,l).xyz+textureLod(d1,q/LS.y,l).xyz)*quiet(q);P=vec3(q.x,0.,q.y)+D;P.y+=.05+.0006*distance(cam,P);w=vec4(s,a,z,ia.w);e=ib.xyz;gl_Position=clipY>-50.?vec4(2.,2.,2.,1.):projectionMatrix*viewMatrix*vec4(P,1.);}`,
 fragmentShader:SKY+LIGHTS+`in vec3 P;in vec4 w;in vec3 e;out vec4 o;uniform vec3 cam;uniform float fogK;uniform sampler2D foamT;void main(){float s=w.x,a=abs(w.y),B=e.y*.5,L=e.x,d=max(0.,-w.z-L*.5);
 float zp=w.z+L*.5,la=mix(.42,.95,smoothstep(.6,-3.5,zp)),po=smoothstep(1.5,-.5,zp+a*a*.5)*smoothstep(B*la+d*.035+.2,B*la*.3,a)*exp(-d/(e.z*.42)),x=a-(min(s*.55,B)+max(0.,s-1.5)*.17),ba=exp(-x*x/(.05+s*.012))*exp(-s/(L*.9+e.z*.10)),m=clamp((po*.80+ba*.8)*w.w,0.,1.)*smoothstep(1.,.86,s/(L+e.z));
 float n=texture(foamT,P.xz*.19).r*.6+texture(foamT,P.xz*.053+.3).r*.4,k=mix(smoothstep(1.0-m*.95,1.5-m*.75,n+.18),m*.55,smoothstep(120.,420.,distance(cam,P)));if(k*m<.004)discard;vec3 V=normalize(cam-P);
 vec3 c=vec3(.74,.80,.83)*(.72+.42*n)*(sky(vec3(0,1,0),7.)*.95+cSun*(1.1-.88*storm)*.30*max(sunDir.y,0.));o=vec4(mix(c,fogC(-V),1.-exp(-pow(distance(cam,P)*fogK,1.15))),min(.80,k*m*1.7));}`}));
 m.frustumCulled=false;m.renderOrder=2;land.add(m);SCL={m,g,at}}
function lungheStep(){if(!FLOTTA.pronta)return;if(!SCL)lungheInit();let n=0;const sola=mobile&&lv>=5;for(const b of BA){if(b.fo||!b.vis||b.v<.3||n>=8)continue;const w=HB(b.x,b.z),D=Math.max(Math.abs(w.x-wkC.x),Math.abs(w.z-wkC.y)),k=(sola?1:clamp((D-WW*.36)/(WW*.10),0,1))*Math.min(1,b.v/(b.batt?6:2.4))*(b.re?.35:b.ve?.85:1);if(k<.02)continue;SCL.at[0].setXYZW(n,w.x,w.z,b.h+ro,k);SCL.at[1].setXYZW(n,b.I.L,b.I.B,b.batt?70:b.re?5:b.mo?20:12,clamp((b.tn||0)/Math.max(b.v,.5),-.05,.05));n++}SCL.g.instanceCount=n;SCL.m.visible=n>0;if(n)for(const q of SCL.at)q.needsUpdate=true}
/* ───────── Passo d'insieme ───────── */
let vF=.25;
function ambiente(dt){const w=uWind.value,c=Math.cos(ro),s=Math.sin(ro),l=Math.hypot(w.x,w.z)||1;vF+=(clamp(l/17,.12,1.5)*(1+.28*Math.sin(time*.63)+.17*Math.sin(time*1.71+1.))-vF)*Math.min(1,dt*2);uVe.value.set((w.x*c-w.z*s)/l,(w.x*s+w.z*c)/l,vF);uChi.value+=((mal||piove>.5?1:0)-uChi.value)*Math.min(1,dt*(vista<3?60:.55));if(vista<3)vista++;{const q=uChi.value>.5?1:0;if(q!==chP){chP=q;shSun.set(0,0,0)}}
 VITA.uPxa.value=2*Math.tan(camera.fov*Math.PI/360)/(hdr?.height||H||600);PESCATORI.passo(dt);cimeStep();lumiStep();if(!mobile||lv<5)scieStep(dt);lungheStep();if(FUM)FUM.visible=S.storm<.75;const z=Math.hypot(camera.position.x,camera.position.z);TELE.visible=z<420;COR.m.visible=z<260}
let caV=null;const quieto=()=>new Promise(r=>setTimeout(r));
const avvia=()=>caV??=(async()=>{await VITA.avvia();if(!VITA.pronta)return;const r=await fetch(MND.file.punti||'vita_punti.json');if(!r.ok)throw Error('vita_punti.json '+r.status);V=await r.json();const v=V;V=null;/* finche' non e' tutto pronto non si muove niente */{const f=figura('uomo',{clip:'siede'});VITA.giunto(f,0,v1);SEDH=v1.y-.10;F.length=0}
 V=v;griglia(v.griglia);const W_=V;V=null;await quieto();V=W_;popola();V=null;await quieto();V=W_;teleInit();fumoInit();lumiInit();scieInit();animaliInit();mezziInit();if(FLOTTA.pronta)navigli();else barcheInit();cimeInit();pr=1;VITA.muovi=muovi})().catch(e=>{console.warn('porto vivo',e);V=null});
G.ogni.push(()=>{if(portP&&PORT?.ready&&!caV)avvia()});
return{A,BA,MZ,AU,PO,FILI,get LIBM(){return LIBM},get LAR(){return LAR},cane,gatti,picc,avvia,muovi,rotta,daCapo(){vista=0},get V(){return V},get pronto(){return pr},get mal(){return mal},get SEDH(){return SEDH},salta(n=60){for(let i=0;i<n;i++){time+=.1;uT.value=time;muovi(.1);for(const f of F)f.ti+=.1*f.ve}}}})();
G.dev={...G.dev,vita:VITA,borgo:BORGO};
