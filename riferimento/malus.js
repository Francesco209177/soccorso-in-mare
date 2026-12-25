/* ───────── Il mare cattivo: regia dei guai, fronti di burrasca, fulmini, trombe marine, relitti e mine alla deriva, avarie, gorgo, nebbia, nave fantasma, bestie ─────────
   Un regista per uscita decide con u.r() che cosa succede e quando; ogni guaio ha un preavviso, una cosa da fare, una conseguenza.
   Fuori resta solo MALUS: lista, attivi, via(id) lo provoca, avaria(id) apre un'avaria. Stato della partita in u.ma, diario in u.guai */
const MALUS=(()=>{
const su=(n,f,...a)=>{try{SU[n]?SU[n](...a):f?.()}catch(e){}};
const v1=V3(),v2=V3(),v3=V3(),q1=new T.Quaternion(),e1=new T.Euler(),TAU=6.2831853,mk2=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e};
const lvN=(...a)=>a[Math.min(a.length-1,lv>>1)];          // un numero per ogni coppia di livelli di qualita'
const bordo=(x,y,z,o=v1)=>o.set(x,y,z).applyMatrix4(boat.matrixWorld);
const toHd=(x,z)=>{const[a,b]=toH(x,z);return[Math.hypot(a,b),b]},largo=(x,z)=>{const[d,Z]=toHd(x,z);return d>235&&Z>150};
const distB=(x,z)=>Math.hypot(x-B.p.x,z-B.p.z);
const lato=(x,z)=>{const h=B.hd||0,a=x-B.p.x,b=z-B.p.z,f=a*Math.sin(h)+b*Math.cos(h),s=a*Math.cos(h)-b*Math.sin(h);return Math.abs(f)>Math.abs(s)*1.7?(f>0?'di prua':'di poppa'):s>0?'a sinistra':'a dritta'};
const spingi=(x,z,k)=>{B.v.x+=x*k;B.v.z+=z*k};
/* danno lento, senza lampo rosso a ogni fotogramma */
const logora=x=>{const u=U;if(!u||u.fine>1||!(x>0))return;x*=(1-.2*liv('sca'))*doti().dan*mol('danno');u.hull=Math.max(0,u.hull-x);u.ferite+=x;if(u.hull<=0)rimorchio()};
/* contatto col nostro scafo: distanza dal bordo (negativa dentro) e coordinate della barca in v3 */
const scafo=(x,z)=>{q1.copy(B.q).invert();v3.set(x-B.p.x,0,z-B.p.z).applyQuaternion(q1);const zp=zBow(.4),zz=clamp(v3.z,-11.2,zp),w=halfW(tAt(zz,.4),.4),dx=Math.abs(v3.x)-w,dz=Math.max(v3.z-zp,-11.2-v3.z);return dz>0?Math.hypot(Math.max(dx,0),dz):dx};

/* ── Difficolta' ── */
const DIF=[{n:'Bonaccia',t:'Guai rari, danni leggeri. Il pesce vale il 20% in meno.',malus:.45,fronti:.6,onda:.72,danno:.62,perdi:.7,paga:.8},{n:'Mare vero',t:'Fronti di burrasca, avarie e trombe marine: il gioco come va giocato.',malus:1,fronti:1,onda:1.05,danno:1.18,perdi:1,paga:1},{n:'Mare cattivo',t:'Quasi senza tregua. Il pesce vale il 45% in più.',malus:1.6,fronti:1.45,onda:1.35,danno:1.5,perdi:1.25,paga:1.45}];
const dif=()=>U?.sf?1:clamp(PG.dif??1,0,2)|0;
const ma=()=>modo==='uscita'&&U&&U.ma||null;
G.mol.push(n=>{const D=DIF[dif()],m=ma();switch(n){case'malus':case'fronti':case'danno':case'perdi':case'paga':return D[n];case'onda':return D.onda*(m?1+.9*m.cel:1);case'spinta':return m?m.sp:1;case'timone':return m?m.tim:1;case'vista':return m?1-.75*m.neb:1}});
{const b=mk2('div','');b.id='mDif';b.setAttribute('role','group');b.setAttribute('aria-label','Difficoltà');const q=mk2('div','malDif'),t=mk2('p','nota');const pinta=()=>{[...q.children].forEach((c,i)=>c.setAttribute('aria-pressed',i===dif()));t.textContent=DIF[dif()].t};
 DIF.forEach((d,i)=>{const c=mk2('button','',d.n);c.type='button';c.onclick=()=>{PG.dif=i;salva();pinta()};q.append(c)});b.append(mk2('h3','tit','Difficoltà'),q,t);$('zone').after(b);G.su('porto',pinta);pinta()}

/* ───────── Materiali e forme ───────── */
const uFl={value:0};
const semi=n=>{const a=new Float32Array(n*4);for(let i=0;i<a.length;i++)a[i]=Math.random();return a};
/* Fronte di burrasca: cilindro di cielo marciante; dentro una mensola di nube bassa e la pioggia a strisce, con i lampi in pancia */
const TETTO=250,NCEL=mobile?2:3;
const celM=()=>new T.ShaderMaterial({...PRE,side:T.FrontSide,uniforms:{...SKU,cam:uCam,fogK:uFog,wd:{value:windD},n3:{value:noise3.texture},ce:{value:new T.Vector4(0,0,100,0)},la:{value:new T.Vector4(0,60,0,0)},se:{value:0},np:{value:10}},
vertexShader:`out vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
fragmentShader:`precision highp sampler3D;in vec3 w;out vec4 o;uniform vec3 cam;uniform float fogK,se,np;uniform vec2 wd;uniform vec4 ce,la;uniform sampler3D n3;
`+HASH+SKY+`void main(){vec3 d=normalize(w-cam);vec2 oc=cam.xz-ce.xy;float R=ce.z,a=dot(d.xz,d.xz)+1e-6,b=dot(oc,d.xz),c=dot(oc,oc)-R*R,h=b*b-a*c;if(h<0.)discard;h=sqrt(h);
 float t0=max((-b-h)/a,0.),t1=(h-b)/a;if(d.y<-1e-4)t1=min(t1,-cam.y/d.y);else if(d.y>1e-4)t1=min(t1,(${TETTO}.-cam.y)/d.y);if(t1<=t0||ce.w<.01)discard;
 float ds=(t1-t0)/np,j=h12(gl_FragCoord.xy+fract(time*3.)*61.),Tr=1.,La=0.,Lb=0.,Lf=0.;int N=int(np);
 for(int i=0;i<N;i++){vec3 p=cam+d*(t0+ds*(float(i)+j));vec2 e=p.xz-ce.xy;float r=length(e)/R,y=p.y/${TETTO}.;vec2 g=e-wd*time*3.;
  float n=texture(n3,vec3(g.x,p.y*1.5-time*2.,g.y)/310.+se).r,m=texture(n3,vec3(g.x,p.y*1.3,g.y)/92.+se).g;
  float base=.30+.16*r+(n-.5)*.75+(m-.5)*.16;
  float nu=smoothstep(base,base+.10,y)*smoothstep(1.02,.80,r+(n-.5)*.5);
  vec2 s=e+wd*p.y*.42;float st=texture(n3,vec3(s/54.,p.y/760.+time*.10)+se).r,s2=texture(n3,vec3(s/19.,p.y/420.+time*.17)).r;
  float ra=smoothstep(.96,.55,r+(st-.5)*.75)*(.25+1.5*smoothstep(.36,.72,st)*(.45+.9*s2))*smoothstep(base+.08,base-.05,y);
  float D=(nu*.050+ra*.034)*ce.w,A=1.-exp(-D*ds);vec3 f=p-vec3(ce.x+la.x,la.y,ce.y+la.z);float fl=exp(-dot(f,f)/3200.)+.16*exp(-dot(f,f)/26000.);
  La+=Tr*A*(nu>.02?mix(.20,.62,smoothstep(.2,1.,y))*(.55+.9*m):.80);Lb+=Tr*A*(1.-step(.02,nu));Lf+=Tr*A*fl;Tr*=1.-A;if(Tr<.015)break;}
 float K=1.-Tr;vec3 fg=fogC(d);vec3 col=cAmb*La*.20+fg*(Lb*.20+K*.03)+cFl*Lf*la.w*(4.6*(cAmb.g*.6+.05));
 float fa=1.-exp(-pow(t0*fogK*1.1,1.15));col=mix(col,fg*K,fa*.24);o=vec4(col,K);}`});
/* Tromba marina: tubo cavo che ondeggia, con le strisce a spirale; attorno al piede la nebbia d'acqua, in alto la nube che ruota */
const TRH=235,ASSE=`uniform vec4 ba,pie;uniform float k,time_;vec2 asse(float t){return ba.zw*46.*pow(t,1.5)+vec2(sin(t*5.2+time_*.8),cos(t*4.3+time_*.63))*(1.5+9.*t)*t*(1.15-t);}\n`;
const troU=()=>({...SKU,...LGT,cam:uCam,fogK:uFog,foamT:{value:foamT.texture},ba:{value:new T.Vector4()},pie:{value:new T.Vector4(0,0,0,0)},k:{value:0},time_:uT});
const troG=(()=>{const P=[],I=[],A=mobile?18:28,H=mobile?40:64;for(let j=0;j<=H;j++)for(let i=0;i<=A;i++)P.push(i/A,Math.pow(j/H,1.25),0);for(let j=0;j<H;j++)for(let i=0;i<A;i++){const a=j*(A+1)+i,b=a+A+1;I.push(a,b,a+1,b,b+1,a+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);return g})();
const troM=u=>new T.ShaderMaterial({...PRE,side:T.DoubleSide,forceSinglePass:true,uniforms:u,vertexShader:ASSE+`uniform vec3 cam;out vec2 u;out vec3 N,P;out float al;
void main(){float t=position.y,a=position.x*6.2831853,s=smoothstep(1.02-k*1.10,1.30-k*1.10,t+.02);float r=(2.5+4.6*exp(-t*18.)+7.0*t+48.*pow(t,4.2))*(1.+.14*sin(a*2.-t*30.+time_*7.)*smoothstep(0.,.1,t)*(1.-t)*(1.-t))*mix(.15,1.,s);vec2 c=asse(t)-asse(0.);
 P=vec3(ba.x+c.x+cos(a)*r,pie.x-2.+t*${TRH}.,ba.y+c.y+sin(a)*r);N=normalize(vec3(cos(a),-.35*pow(t,3.)*3.,sin(a)));u=vec2(position.x,t);al=s*smoothstep(1.,.80,t);gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}`,
fragmentShader:`in vec2 u;in vec3 N,P;in float al;out vec4 o;uniform sampler2D foamT;uniform vec3 cam;uniform float fogK;
`+SKY+`void main(){vec3 V=cam-P;float d=length(V);V/=d;float f=1.-abs(dot(normalize(N),V)),t=u.y;
 float a1=texture(foamT,vec2(u.x*2.+t*3.4-time*.75,t*2.3+time*.10)).g,a2=texture(foamT,vec2(u.x*3.+t*7.-time*1.25,t*5.-time*.35)).r,a3=texture(foamT,vec2(u.x*5.+t*13.-time*2.,t*11.)).g;
 float s=a1*.55+a2*.30+a3*.25;float a=mix(.52+.40*t,1.,pow(f,1.3))*smoothstep(.18,.62,s+.16*f)*al;a=clamp(a*(1.-.45*smoothstep(.96,1.,f)),0.,.97);
 float lu=max(dot(normalize(N),normalize(vec3(sunDir.x,.35,sunDir.z))),0.);vec3 c=(sky(vec3(0,1,0),7.)*.15+fogC(-V)*.10)*(.35+1.15*s)*mix(1.25,.55,pow(f,1.2))+cSun*lu*.12*(1.-storm*.6)+cFl*flash.w*.12;c*=mix(1.,.58,t);
 float fa=1.-exp(-pow(d*fogK,1.15));c=mix(c,fogC(-V),fa*.4);o=vec4(c*a,a);}`});
const NPU=mobile?110:240;
const troP=u=>new T.ShaderMaterial({...PRE,uniforms:u,vertexShader:ASSE+SKY+LIGHTS+`in vec4 sd;uniform vec3 cam;uniform float fogK;out vec2 u;out vec3 c;out float al,s;
void main(){bool nu=sd.w>.74;vec3 p;float sz,a;s=sd.x*9.+sd.y*3.;if(nu){float r=8.+74.*sqrt(sd.x),t=sd.y*6.2832-time*(.42/(.6+r*.03));vec2 q=asse(1.)-asse(0.);p=vec3(ba.x+q.x+cos(t)*r,${TRH}.*(.80+.16*sd.z)-r*.10,ba.y+q.y+sin(t)*r);sz=26.+30.*sd.z;a=.62*smoothstep(0.,.35,k);}
 else{float g=fract(time*(.22+.25*sd.z)+sd.x*7.),r=(3.5+10.*sd.z)*(.75+.7*g),t=sd.y*6.2832-time*(3.4/(.5+r*.13))-g*3.;p=vec3(ba.x+cos(t)*r,pie.x-.8+pow(g,.75)*(5.+24.*sd.w*sd.w*1.8)*(1.2-r*.03),ba.y+sin(t)*r);sz=(1.8+4.2*g)*(.7+.6*sd.w);a=.55*smoothstep(0.,.12,g)*(1.-g)*smoothstep(.55,.95,k);s+=floor(time*(.22+.25*sd.z)+sd.x*7.);}
 vec3 V=normalize(cam-p),R=normalize(cross(vec3(0,1,0),V)),Up=cross(V,R);p+=(R*position.x+Up*position.y)*sz;u=position.xy;float dd=distance(cam,p);al=a*smoothstep(2.,12.,dd)*exp(-dd*fogK*.8);vec3 L;
 c=nu?(sky(vec3(0,1,0),7.)*.20+fogC(-V)*.24)+cFl*flash.w*.25:sky(vec3(0,1,0),7.)*.86+fogC(-V)*.42+cSun*.05+cFl*flash.w*.2+(lampAt(0,p,L)+lampAt(1,p,L))*.12;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,fragmentShader:PUFF+`in vec2 u;in vec3 c;in float al,s;out vec4 o;void main(){float a=al*puff(u,s);if(a<.004)discard;o=vec4(c*a,a);}`});
/* Fuoco: lingue di fiamma sovrapposte, rumore che sale; attaccato alla barca */
const NFU=9,fuoM=new T.ShaderMaterial({...PRE,uniforms:{cam:uCam,foamT:{value:foamT.texture},time:uT,k:{value:0},ex:{value:1}},vertexShader:`in vec4 sd;uniform vec3 cam;uniform float time,k;out vec2 u;out float s,q;
void main(){vec3 c=(modelMatrix*vec4((sd.y-.5)*1.5*(.4+.6*k),0.,(sd.z-.5)*1.2*(.4+.6*k),1.)).xyz;float h=(1.2+1.7*sd.w)*(.35+.75*k),l=h*.42;vec3 V=normalize(cam-c),R=normalize(cross(vec3(0,1,0),V));float y=position.y*.5+.5;
 c+=R*(position.x*l+sin(time*3.1+sd.x*9.)*.16*y*h)+vec3(0.,1.,0.)*(y*h-.08)+vec3(.5,0.,.32)*y*y*h*.35;u=vec2(position.x,y);s=sd.x*7.+sd.y;q=sd.w;gl_Position=projectionMatrix*viewMatrix*vec4(c,1.);}`,
fragmentShader:`in vec2 u;in float s,q;out vec4 o;uniform sampler2D foamT;uniform float time,k,ex;void main(){float y=u.y;vec2 p=vec2(u.x*.20+s,y*.34-time*(.52+.2*q)+s*1.7);float w=(texture(foamT,p*.8+vec2(0.,time*.1)).g-.5);p.x+=w*.10;
 float n=texture(foamT,p).g*.62+texture(foamT,p*2.3).g*.34+texture(foamT,p*4.7).r*.14;float x=abs(u.x+w*1.3*y);float sh=(1.-smoothstep(.10,.86-.62*pow(y,.8),x))*smoothstep(0.,.10,y);float h=clamp((n*1.45-.42+(1.-y)*.52-y*.42)*1.9,0.,1.)*sh;
 float t=smoothstep(.05,.95,h*(1.15-.5*y));vec3 c=mix(vec3(.55,.035,.003),vec3(1.,.27,.02),smoothstep(0.,.45,t));c=mix(c,vec3(1.,.72,.26),smoothstep(.42,.95,t));float a=smoothstep(.04,.35,h);o=vec4(c*a*(.5+2.2*t)*2.1/ex,a*.30);}`});
/* Scintille: pallini che schizzano e ricadono, tutto sulla scheda */
const NSC=mobile?90:200,sc0=new Float32Array(NSC*4),sc1=new Float32Array(NSC*4);sc0.fill(-99);let scI=0,scT=0;
const scG=quad(NSC,[['p0',sc0,4],['v0',sc1,4]]);
const scM=new T.ShaderMaterial({...PRE,uniforms:{cam:uCam,time:uT,ex:{value:1}},vertexShader:`in vec4 p0,v0;uniform vec3 cam;uniform float time;out vec2 u;out vec4 c;void main(){float t=time-p0.w,l=abs(v0.w),a=t/l;u=position.xy;if(a<0.||a>=1.){gl_Position=vec4(2,2,2,1);return;}
 float e=(1.-exp(-t*1.3))/1.3;vec3 v=v0.xyz*exp(-t*1.3)-vec3(0,7.*t,0),p=p0.xyz+v0.xyz*e-vec3(0,3.5*t*t,0);vec3 V=normalize(cam-p),d=normalize(v+1e-4),R=normalize(cross(d,V)+1e-5);float D=distance(cam,p),w=max(.014,D*.0011);p+=d*position.y*(w+length(v)*.022)+R*position.x*w;
 c=vec4(v0.w>0.?mix(vec3(1.,.55,.16),vec3(1.,.13,.02),a):mix(vec3(.85,.92,1.),vec3(1.,.52,.18),a*a),(1.-a*a));gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,fragmentShader:`in vec2 u;in vec4 c;out vec4 o;uniform float ex;void main(){float r=dot(u,u);o=vec4(c.rgb*c.a*smoothstep(1.,.0,r)*7./ex,0.);}`});
function scintille(p,n,f,blu=0,su_=1){for(let i=0;i<n*(mobile?.5:1);i++){const a=rnd(TAU),e=rnd(1,-.25),j=scI*4;scI=(scI+1)%NSC;const v=f*rnd(1,.25);sc0.set([p.x+rnd(.15,-.15),p.y+rnd(.15,-.15),p.z+rnd(.15,-.15),time+rnd(.08)],j);sc1.set([Math.cos(a)*v*Math.sqrt(1-e*e)+B.v.x,(e*.8+.35*su_)*v,Math.sin(a)*v*Math.sqrt(1-e*e)+B.v.z,rnd(1.5,.5)*(blu?-1:1)],j)}scG.attributes.p0.needsUpdate=scG.attributes.v0.needsUpdate=true;scT=time+1.8}
/* Fuoco di Sant'Elmo: pennacchi viola in cima agli alberi */
const elP=new Float32Array(6*4),elM=new T.ShaderMaterial({...PRE,uniforms:{cam:uCam,time:uT,k:{value:0},ex:{value:1}},vertexShader:`in vec4 ip;uniform vec3 cam;uniform float k;out vec2 u;out float s;void main(){vec3 c=(modelMatrix*vec4(ip.xyz,1.)).xyz,V=normalize(cam-c),R=normalize(cross(vec3(0,1,0),V)),U_=cross(V,R);float z=ip.w*(.7+.5*k);u=position.xy;s=ip.x*7.+ip.y*3.;c+=(R*position.x+U_*(position.y+.35))*z;gl_Position=projectionMatrix*viewMatrix*vec4(c,1.);}`,
fragmentShader:HASH+`in vec2 u;in float s;out vec4 o;uniform float time,k,ex;void main(){vec2 p=u+vec2(0.,.35);float r=length(p),a=atan(p.x,p.y);float t=floor(time*22.)+s;float f=0.;for(int i=0;i<3;i++){float q=a*(3.+float(i)*2.)+h11(t+float(i)*7.)*6.283;f+=pow(abs(cos(q+sin(r*9.+t)*.5)),24.)*(.6+.4*h11(t*1.3+float(i)));}
 float up=smoothstep(2.1,.2,abs(a));float b=f*exp(-r*3.4)*up*1.5+exp(-r*r*26.)*2.2+exp(-r*2.6)*.20;b*=smoothstep(1.,.55,length(u))*(.65+.35*h11(t+3.));o=vec4(mix(vec3(.42,.30,1.),vec3(.80,.86,1.),clamp(b*.55,0.,1.))*b*k*3.2/ex,0.);}`});
/* Velo di nebbia sul cielo */
const nebM=new T.ShaderMaterial({...PRE,side:T.BackSide,uniforms:{...SKU,k:{value:0}},vertexShader:'out vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.);gl_Position=p.xyww;}',fragmentShader:SKY+`in vec3 d;out vec4 o;uniform float k;void main(){vec3 v=normalize(d);float a=k*mix(1.,.80,smoothstep(.15,.95,v.y));o=vec4((fogC(v)*(1.+.25*max(v.y,0.)))*a,a);}`});
/* Vele a brandelli della nave fantasma */
const velM=new T.ShaderMaterial({glslVersion:T.GLSL3,side:T.DoubleSide,uniforms:{...SKU,...LGT,cam:uCam,fogK:uFog,foamT:{value:foamT.texture},op:{value:1}},vertexShader:`in vec3 aw;out vec2 u,m;out vec3 P,N;uniform float time;void main(){vec3 p=position;float s=aw.x,b=sin(uv.x*3.1416)*sin(min(uv.y*1.25,1.)*3.1416);p+=normal*(b*aw.y*(1.+.12*sin(time*1.3+s))+(1.-uv.y)*.30*sin(time*2.6+uv.x*9.+s)*(1.-uv.y));u=uv;m=vec2(s,aw.z);vec4 w=modelMatrix*vec4(p,1.);P=w.xyz;N=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*viewMatrix*w;}`,
fragmentShader:HASH+SKY+LIGHTS+`in vec2 u,m;in vec3 P,N;out vec4 o;uniform vec3 cam;uniform float fogK,op;uniform sampler2D foamT;void main(){vec2 q=u*vec2(.55,.42)+m.x*.37;float n=texture(foamT,q).g*.6+texture(foamT,q*2.7).g*.4,f=texture(foamT,vec2(u.x*2.6+m.x,u.y*.16)).r;
 float e=.10+.42*(n-.35)+.30*(f-.4)*smoothstep(.8,0.,u.y);if(u.y<e||n<.30+.09*m.y||u.x<.05*n||u.x>1.-.05*n||h12(gl_FragCoord.xy)>op)discard;
 vec3 V=cam-P;float d=length(V);V/=d;vec3 g=normalize(N);float st=smoothstep(.02,.0,abs(fract(u.x*5.)-.5)-.485);vec3 al=vec3(.40,.42,.36)*(.45+.75*n)*(1.-.25*st)*mix(.62,1.,f);float nl=abs(dot(g,sunDir));vec3 L,fd=vec3(0);for(int i=0;i<3;i++)fd+=lampAt(i,P,L)*abs(dot(g,L));
 vec3 c=al*(sky(vec3(0,1,0),7.)*.7+fogC(-V)*.4+cSun*nl*.25*(1.-storm*.6)+cFl*flash.w*.4+fd*.3)+vec3(.10,.62,.34)*(.035+.05*n)*(cAmb.g+.03)*2.;c=mix(c,fogC(-V),1.-exp(-pow(d*fogK,1.15)));o=vec4(c,1.);}`});
const hs2=(i,j)=>{const s=Math.sin(i*127.1+j*311.7)*43758.5453;return s-Math.floor(s)},rum=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),a=x-i,b=y-j,u=a*a*(3-2*a),v=b*b*(3-2*b);return lerp(lerp(hs2(i,j),hs2(i+1,j),u),lerp(hs2(i,j+1),hs2(i+1,j+1),u),v)},fbm=(x,y)=>rum(x,y)*.55+rum(x*2.1+7,y*2.1)*.28+rum(x*4.3,y*4.3+3)*.17;
const mesc=(a,b,k)=>new T.Color(a).lerp(new T.Color(b),clamp(k,0,1));
function palo(a,b,r0,r1=r0,n=8,o={}){const A=V3(...a),D=V3(...b),L=A.distanceTo(D),g=new T.CylinderGeometry(r1,r0,L,n,1);g.applyQuaternion(new T.Quaternion().setFromUnitVectors(V3(0,1,0),D.clone().sub(A).normalize()));g.translate((A.x+D.x)/2,(A.y+D.y)/2,(A.z+D.z)/2);return[g,{t:Math.max(1,L*.35),...o}]}
/* superficie da una funzione f(u,v) -> [x,y,z], con normali calcolate */
function telo(nu,nv,f,o={},uv){const P=[],U=[],I=[];for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const p=f(i/nu,j/nv);P.push(...p);U.push(...(uv?uv(i/nu,j/nv,p):[i/nu,j/nv]))}for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=j*(nu+1)+i,b=a+nu+1;I.push(a,b,a+1,b,b+1,a+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return[g,o]}
const FORME={
 container(){const L=[],W=2.44,H=2.59,D=6.06,tin='#2b4d61',ru='#4b2412',al='#1c2415',pit=v=>{const y=v.y,n=fbm(v.z*1.3+v.x,y*1.6+v.x*2),c=fbm(v.z*5+v.x*3,y*.7);return mesc(mesc(tin,ru,(n-.50)*5+(c-.55)*2+sstep(1.0,1.35,Math.abs(y))*.35),al,sstep(.15,-.30,y+n*.3)*.9)};
  const on=q=>{const t=((q*7.2)%1+1)%1;return t<.35?0:t<.5?(t-.35)/.15:t<.85?1:(1-t)/.15};
  for(const s of[1,-1])L.push(telo(110,10,(u,v)=>{const z=(u-.5)*(D-.2)*s;return[s*(W/2-.02-.045*on(z)),(v-.5)*(H-.2),-z]},{c:pit,ao:(v,n)=>.72+.28*Math.abs(n.x)}));
  L.push(telo(60,10,(u,v)=>{const z=(u-.5)*(D-.2),x=(v-.5)*(W-.1),am=Math.exp(-((z-1.2)**2+(x+.2)**2)*1.1)*.16;return[x,H/2-.03-.025*on(z)-am,z]},{c:pit,ao:()=>1}));
  L.push(telo(14,10,(u,v)=>[(u-.5)*(W-.1),(v-.5)*(H-.1),-D/2+.05+.045*on(u*.9)],{c:pit,ao:()=>.85}));
  for(const s of[1,-1])L.push(telo(8,10,(u,v)=>[s*(.02+(1-u)*(W/2-.1)),(v-.5)*(H-.16),D/2-.03+.018*Math.sin(u*9)],{c:pit,ao:()=>.85}));L.push([bxg(W-.1,H-.1,.02),{p:[0,0,D/2-.09],c:'#0b1114'}]);
  for(const x of[1,-1])for(const z of[1,-1])L.push([bxg(.17,H,.17),{p:[x*(W/2-.085),0,z*(D/2-.085)],c:pit}]);for(const y of[1,-1]){for(const x of[1,-1])L.push([bxg(.13,.14,D),{p:[x*(W/2-.065),y*(H/2-.07),0],c:pit}]);for(const z of[1,-1])L.push([bxg(W,.14,.13),{p:[0,y*(H/2-.07),z*(D/2-.065)],c:pit}]);for(const x of[1,-1])for(const z of[1,-1])L.push([bxg(.20,.16,.22),{p:[x*(W/2-.09),y*(H/2-.07),z*(D/2-.10)],c:'#3a2a22',k:218}])}
  for(const x of[-.86,-.34,.34,.86]){L.push(palo([x,-H/2+.12,D/2+.045],[x,H/2-.12,D/2+.045],.022,.022,8,{c:'#8f9190'}));for(const y of[-.9,-.1,.9])L.push([bxg(.12,.07,.06),{p:[x,y,D/2+.03],c:'#4a3a30'}]);L.push(palo([x,-.32,D/2+.07],[x+(x>0?-.32:.32),-.36,D/2+.08],.014,.014,6,{c:'#a5a7a5'}))}
  for(let i=0;i<34;i++){const a=rnd(D*.48,-D*.48),s=Math.random()<.5?1:-1;L.push([spg(rnd(.05,.02),6,4),{p:[s*W/2,rnd(-.2,-.75),a],c:'#8b8c80'}])}return mb(L)},
 mina(){const L=[],R0=.62,col=v=>mesc(mesc('#4a3d35','#7a3d1c',(fbm(v.x*5+3,v.y*5+v.z*4)-.42)*4),'#232a1c',sstep(-.05,-.35,v.y));const g=new T.SphereGeometry(R0,40,28),P=g.attributes.position;for(let i=0;i<P.count;i++){const n=1+(fbm(P.getX(i)*9+4,P.getY(i)*9+P.getZ(i)*7)-.5)*.022;P.setXYZ(i,P.getX(i)*n,P.getY(i)*n,P.getZ(i)*n)}g.computeVertexNormals();L.push([g,{c:col,k:218,t:3,ao:(v,n)=>.6+.4*Math.max(0,n.y)}]);L.push([tog(R0*1.004,.016,6,48),{r:[Math.PI/2,0,0],c:'#4a2d1c',k:218}]);L.push([tog(R0*.72,.014,6,40),{p:[0,R0*.70,0],r:[Math.PI/2,0,0],c:'#4a2d1c',k:218}]);
  const c=(la,lo)=>{const d=V3(Math.cos(la)*Math.cos(lo),Math.sin(la),Math.cos(la)*Math.sin(lo)),a=d.clone().multiplyScalar(R0*.97),b=d.clone().multiplyScalar(R0+.05),e=d.clone().multiplyScalar(R0+.21);L.push(palo(a.toArray(),b.toArray(),.085,.075,14,{c:'#3a2a20',k:218}),palo(b.toArray(),e.toArray(),.040,.034,12,{c:'#66503a'}),[spg(.036,10,8),{p:e.toArray(),c:'#7d6242'}])};for(let i=0;i<5;i++)c(.62,i*TAU/5+.2);for(let i=0;i<6;i++)c(-.12,i*TAU/6);c(1.40,.3);
  L.push([cyg(.13,.15,.05,18),{p:[.20,R0*.93,-.12],r:[-.2,0,-.35],c:'#3b2c22',k:218}]);for(let i=0;i<8;i++){const a=i/8*TAU;L.push([cyg(.012,.012,.03,6),{p:[.20+Math.cos(a)*.115,R0*.93+.035-Math.cos(a)*.045,-.12+Math.sin(a)*.115],c:'#5d4a3a'}])}for(const s of[1,-1])L.push([tog(.07,.017,6,16),{p:[s*.02-.26,R0*.90,s*.24],r:[0,s,.3],c:'#5a3a24',k:218}]);
  for(let i=0;i<46;i++){const a=rnd(TAU),y=rnd(-.02,-.45),r=Math.sqrt(R0*R0-y*y);L.push([spg(rnd(.030,.012),6,4),{p:[Math.cos(a)*r,y,Math.sin(a)*r],c:'#9a998a'}])}
  for(let i=0;i<9;i++)L.push([tog(.055,.016,5,10),{p:[.05*Math.sin(i),-R0-.07*i,0],r:[i%2?1.57:0,i%2?0:1.57,0],c:'#3d2618',k:218}]);return mb(L)},
 tronco(){const L=[],T1=(l,r,x,y,z,ry,rz,s)=>{const q=new T.Matrix4().compose(V3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(0,ry,rz)),V3(1,1,1)),g=telo(26,46,(u,v)=>{const a=u*TAU,z0=(v-.5)*l,k=r*(1-.30*v)*(1+.16*(fbm(Math.cos(a)*2.4+s,Math.sin(a)*2.4+z0*1.7)-.5)+.07*Math.sin(a*7+z0*2+s)*fbm(z0*2,s))*(1+.45*Math.exp(-v*16));return[Math.cos(a)*k+.12*Math.sin(z0*.9+s),Math.sin(a)*k,-z0]},{},(u,v)=>[u*2,v*l*.55]);g[0].applyMatrix4(q);g[1]={c:w=>mesc('#937653','#40392a',sstep(.10,-.20,w.y)+fbm(w.z*3,w.x*3)*.5),k:217,ao:(w,n)=>.58+.42*Math.max(0,n.y)};L.push(g);
   for(const e of[1,-1]){const c=new T.CircleGeometry(r*(e>0?1.32:.69),20);if(e<0)c.rotateY(Math.PI);c.translate(.12*Math.sin(-e*l/2*-.9+s)*0,0,e*l/2-.02*e);c.applyMatrix4(q);L.push([c,{c:'#a9865a',k:217}])}
   for(let i=0;i<4;i++){const z0=rnd(l*.42,-l*.4),a=rnd(3,.1),b=rnd(.55,.12),p=V3(Math.cos(a)*r*.7,Math.sin(a)*r*.7,z0).applyMatrix4(q),d=V3(Math.cos(a)*(r+b),Math.sin(a)*(r+b)+.1,z0+rnd(.5,-.2)).applyMatrix4(q);L.push(palo(p.toArray(),d.toArray(),.075,.05,8,{c:'#7d6547',k:217}))}};
  T1(8.2,.42,0,-.10,0,0,0,1.3);T1(5.6,.27,1.05,-.12,.6,.28,.4,4.1);T1(4.3,.20,-.85,-.08,-1.1,-.42,-.2,8.7);for(let i=0;i<10;i++)L.push(palo([rnd(1.6,-1.4),.02,rnd(3,-3)],[rnd(1.8,-1.8),.10,rnd(3.4,-3.4)],.03,.012,6,{c:'#5b4a34',k:217}));return mb(L)},
 barile(){const p=[[0,-.45],[.285,-.45],[.30,-.44],[.30,-.42],[.288,-.41],[.288,-.17],[.303,-.155],[.303,-.135],[.288,-.12],[.288,.12],[.303,.135],[.303,.155],[.288,.17],[.288,.41],[.30,.42],[.30,.44],[.285,.45],[.270,.45],[.265,.425],[0,.425]].map(q=>new T.Vector2(...q)),L=[];for(const[i,x]of[[0,0],[1,.66]]){const g=new T.LatheGeometry(p,30);g.rotateZ(Math.PI/2*(i?.93:1));g.rotateY(i*.35);g.translate(.05*i,.05,x);L.push([g,{c:v=>mesc(i?'#c8871b':'#c23a16','#3f2415',(fbm(v.x*6+i*9,v.z*7+v.y*5)-.52)*4),ao:(v,n)=>.6+.4*Math.max(0,n.y)}])}
  L.push([cyg(.03,.03,.02,10),{p:[.44,.16,0],r:[0,0,1.57],c:'#1d1d1c'}]);for(const x of[-.2,.2])L.push([tog(.62,.018,6,30),{p:[x,.05,.33],r:[0,1.57,0],s:[.62,.56,1],c:'#8b7a55',k:225}]);return mb(L)},
 rete(){const L=[],b=(u,v)=>{const a=u*TAU,q=Math.sqrt(v),r=1+.45*(fbm(Math.cos(a)*1.6+4,Math.sin(a)*1.6)-.5)+.18*Math.sin(a*3+1);return[Math.cos(a)*q*r*4.6,-.10+.42*Math.pow(1-v,.6)*fbm(Math.cos(a)*q*4+3,Math.sin(a)*q*4)*1.6+.05*Math.sin(a*9+q*14),Math.sin(a)*q*r*2.9]};
  L.push(telo(60,22,b,{c:v=>mesc('#3f8f7c','#4a4a2c',fbm(v.x*1.3,v.z*1.3)*1.5-.35),k:224,ao:(v,n)=>.55+.45*Math.max(0,n.y)},(u,v,p)=>[p[0]*.55,p[2]*.55]));for(let i=0;i<15;i++){const p=b(rnd(1),rnd(1,.35));L.push([spg(.12,12,8),{p:[p[0],p[1]+.09,p[2]],s:[1,.86,1.3],r:[0,rnd(3),0],c:i%4?'#d8561c':'#d9d3bf'}])}
  for(let k=0;k<5;k++){const P=[];for(let i=0;i<9;i++){const p=b((k*.2+i*.055)%1,.45+.5*Math.abs(Math.sin(i*.8+k)));P.push(V3(p[0],p[1]+.07,p[2]))}L.push([new T.TubeGeometry(new T.CatmullRomCurve3(P),40,.022,5),{c:k%2?'#c9a13a':'#4a7fa8',k:225,t:8}])}return mb(L)},
 pinna(){const L=[],col=v=>mesc('#39444c','#5d6a72',fbm(v.x*4+v.z*3,v.y*4)),f=(h,c,sw,s)=>{for(const l of[1,-1])L.push(telo(14,16,(u,v)=>{const q=l>0?u:1-u,y=v*h,a=sw*Math.pow(v,1.25),w=c*(1-Math.pow(v,1.7))*(1-.12*Math.sin(v*3.14))+.02,z=a+q*w,th=.075*c*Math.pow(Math.sin(Math.PI*Math.pow(q,.62)),.8)*(1-v*.75);return[l*th,y+(s||0),-z]},{c:col,ao:()=>.95}))};f(.62,.74,.42);
  L.push(telo(20,22,(u,v)=>{const a=u*TAU,z=(v-.5)*3.0,r=.36*Math.pow(Math.max(.001,Math.sin(Math.PI*clamp(v*.94+.03,0,1))),.6);return[Math.cos(a)*r*.86,-.33+Math.sin(a)*r,-z-.3]},{c:v=>mesc(col(v),'#c7cbc7',sstep(-.38,-.55,v.y)),ao:()=>.9}));{const n=L.length;f(.42,.30,.36,-.30);for(let i=n;i<L.length;i++)L[i][0].translate(0,0,-1.75)}return mb(L)},
 balena(){const L=[],l=15.5,pr=v=>{const z=v;return z<.10?.80*Math.pow(z/.10,.42):z<.34?.80+.20*sstep(.10,.34,z):z<.55?1:Math.pow(1-(z-.55)/.47,.85)*.97+.05},col=v=>mesc(mesc('#e3e5dc','#a9b0a8',(fbm(v.z*.8+v.x,v.y*1.5+v.x*.9)-.45)*3),'#7e8a86',(1-Math.min(1,Math.abs(Math.sin(v.z*3.1+v.y*2+fbm(v.z,v.y*3)*9))*18))*.8);
  L.push(telo(34,80,(u,v)=>{const a=u*TAU,k=pr(v),ru=.018*Math.sin(v*150)*sstep(.32,.6,v)*(1-sstep(.8,1,v)),go=.16*Math.exp(-(((v-.66)/.035)**2))*Math.max(0,Math.sin(a))**6+[.72,.78,.83,.88].reduce((s,c,i)=>s+(.09-.012*i)*Math.exp(-(((v-c)/.012)**2)),0)*Math.max(0,Math.sin(a))**8;return[Math.cos(a)*1.32*k*(1+ru),Math.sin(a)*1.72*k*(1+ru)+go*2.4-(v>.55?.25*(v-.55):0),(.5-v)*l]},{c:col,ao:(v,n)=>.62+.38*Math.max(0,n.y)}));
  for(const s of[1,-1])L.push(telo(16,16,(u,v)=>{const x=v*2.5,c=(1.35-.95*Math.pow(v,1.4)),z=-l/2+.35-.95*Math.pow(v,1.1)+(.5-u)*c-(v<.12?.25:0);return[s*x,.10*Math.sin(Math.PI*u)*(1-v)-.12,z]},{c:col,ao:()=>.9}),telo(16,16,(u,v)=>{const x=v*2.5,c=(1.35-.95*Math.pow(v,1.4)),z=-l/2+.35-.95*Math.pow(v,1.1)-(.5-u)*c-(v<.12?.25:0);return[s*x,-.10*Math.sin(Math.PI*u)*(1-v)-.12,z]},{c:col,ao:()=>.7}));
  L.push([tog(.17,.05,8,18),{p:[-.35,1.42,l*.462],r:[1.2,.3,0],s:[.6,1.5,1],c:'#5d6663'}],[spg(.09,10,8),{p:[1.18,-.55,l*.17],c:'#0a0c0d'}],[spg(.09,10,8),{p:[-1.18,-.55,l*.17],c:'#0a0c0d'}]);return mb(L)}};
/* Nave fantasma: brigantino di trenta metri, fasciame, castello di poppa con le finestre accese, alberi, pennoni, sartie con le griselle, vele a brandelli */
function naveF(){const g=new T.Group(),L=[],V=[],LU=15,BA=4.1,leg='#4c4236',scu='#2a251f',ch='#6b5c47';
 const fia=z=>{const s=(z+LU)/(2*LU);return Math.pow(Math.max(0,1-Math.pow(Math.max(0,(s-.58)/.42),2.6)),.62)*(.74+.26*sstep(0,.32,s))},bo=z=>3.0+1.9*Math.pow(Math.max(0,z)/LU,2)+1.1*Math.pow(Math.max(0,-z)/LU,2),cas=z=>z<-8.2?2.3:z>10.2?.9:0;
 for(const s of[1,-1]){L.push(telo(90,18,(u,v)=>{const z=-LU+u*2*LU,y0=-2,H=bo(z)+cas(z)*sstep(.86,1,v)*0,y=y0+v*(H-y0),b=BA*fia(z)*(.60+.46*Math.pow(v,.5)-.16*Math.pow(v,3.2)),w=.07*(Math.exp(-(((v-.62)/.016)**2))+Math.exp(-(((v-.80)/.014)**2)));return[s*(b+w),y,z+(z>9?(v-.4)*1.8*((z-9)/6):z<-13?-(v)*.8:0)]},{c:v=>mesc(leg,'#1c1d15',sstep(1.2,-.2,v.y)+fbm(v.z*.7,v.y*2)*.55),k:217,ao:(v,n)=>.55+.35*Math.max(0,n.y)},(u,v,p)=>s>0?[p[1]*.32,p[2]*.32]:[-p[1]*.32,p[2]*.32]));
  L.push(telo(26,5,(u,v)=>{const z=-LU-.4+u*6.9,b=BA*fia(z<-LU?-LU:z)*.92;return[s*b,bo(z)-.05+v*(2.3-.15*u),z-(1-u)*.5]},{c:scu,k:217,ao:()=>.6},(u,v)=>[v*.8,u*2.6]));
  for(let i=0;i<6;i++){const z=-6.6+i*2.7,b=BA*fia(z)*1.0;L.push([bxg(.10,.62,.74),{p:[s*(b+.02),1.95+.05*i*i*.2,z],c:'#0a0a08'}],[bxg(.05,.66,.78),{p:[s*(b+.32),2.45,z],r:[0,0,s*1.05],c:'#5a4a38',k:217}]);if(i%2)L.push(palo([s*(b-.5),1.95,z],[s*(b+.55),1.98,z],.15,.12,12,{c:'#23211d',k:218}))}
  for(let i=0;i<=30;i++){const z=-7.6+i*.60;if(z>10||hs2(i,s)<.22)continue;const b=BA*fia(z)*.92,h=.85*(hs2(i,s+3)<.2?.5:1);L.push([bxg(.07,h,.09),{p:[s*b,bo(z)+h/2-.05,z],r:[0,0,s*rnd(.08,-.08)],c:ch,k:217}])}
  for(const[a,b]of[[-7.6,-1.6],[.6,5.2],[6.1,10.1]])L.push(telo(10,1,(u,v)=>{const z=lerp(a,b,u);return[s*BA*fia(z)*.92+(v-.5)*.16*s,bo(z)+.80,z]},{c:ch,k:217},(u,v)=>[v*.2,u*2]))}
 L.push(telo(30,8,(u,v)=>{const z=-LU+u*(2*LU-1.2);return[(v-.5)*2*BA*fia(z)*.90,bo(z)-.12+.10*Math.sin(v*3.14),z]},{c:'#5f5341',k:217,ao:()=>.7},(u,v)=>[v*2.4,u*9]));L.push(telo(8,4,(u,v)=>[(v-.5)*2*BA*.86,bo(-8.4)+2.12,-LU-.7+u*7],{c:'#5f5341',k:217,ao:()=>.8},(u,v)=>[v*2.4,u*2]));
 L.push(telo(20,14,(u,v)=>{const y=-2+v*(bo(-LU)+2.3+2),b=BA*.74*(.60+.46*Math.pow(Math.min(1,v*1.35),.5)-.10*Math.pow(v,3));return[-(u-.5)*2*b,y,-LU-.75*v-.35*(1-(2*u-1)**2)]},{c:leg,k:217,ao:()=>.55},(u,v)=>[v*2,u*2]));
 const fin=[];for(let r=0;r<2;r++)for(let i=-2;i<=2;i++){const x=i*1.05,y=3.0+r*1.75,z=-LU-1.02-.12*r-.0*i;fin.push([bxg(.62,.88,.06),{p:[x,y,z+.03*Math.abs(i)],c:'#7dffb8',k:5}]);for(const q of[-.17,.17])L.push([bxg(.035,.9,.05),{p:[x+q,y,z-.06],c:scu}]);for(const q of[-.25,.08])L.push([bxg(.64,.035,.05),{p:[x,y+q,z-.06],c:scu}]);L.push([bxg(.80,.10,.16),{p:[x,y+.52,z-.06],c:ch,k:217}],[bxg(.80,.10,.16),{p:[x,y-.52,z-.06],c:ch,k:217}])}L.push(palo([-2.7,bo(-LU)+2.4,-LU-1.1],[2.7,bo(-LU)+2.4,-LU-1.1],.09,.09,8,{c:ch,k:217}));
 L.push(palo([0,4.7,12.6],[0,9.0,22.4],.26,.11,12,{c:leg,k:217}));
 const cv2=(a,b,r=.022)=>L.push(palo(a,b,r,r,4,{c:'#1c1915'}));const vela=(y0,y1,w0,w1,z,s,ro=0)=>V.push([y0,y1,w0,w1,z,s,ro]);
 for(const[z,h,q]of[[7.2,20.5,0],[-1.2,23.5,1],[-9.6,16.5,2]]){const y0=bo(z)-1;L.push(palo([0,y0,z],[0,h*.62,z-.25],.30,.22,12,{c:leg,k:217}),palo([0,h*.60,z-.05],[0,h,z-.45],.17,.07,10,{c:leg,k:217}));L.push([cyg(.75,.55,.14,14),{p:[0,h*.60,z-.2],c:scu,k:217}]);
  const Y=q===2?[[.44,3.4],[.72,2.6]]:[[.34,5.2],[.60,4.2],[.82,3.0]];Y.forEach(([k,w],i)=>{const y=h*k,ro=(hs2(i,q)-.5)*.16;L.push(palo([-w,y-w*Math.sin(ro),z+.42],[0,y,z+.42],.05,.12,8,{c:scu,k:217}),palo([0,y,z+.42],[w,y+w*Math.sin(ro),z+.42],.12,.05,8,{c:scu,k:217}));const y2=i?h*Y[i-1][0]+.35:y0+3.6;vela(y2,y-.12,(i?Y[i-1][1]:w)*.90,w*.92,z+.50,i+q*3+1,ro);for(const s of[1,-1])cv2([s*w*.96,y,z+.4],[0,y+h*.13,z-.1],.016)});
  for(const s of[1,-1]){const n=5,P=[];for(let i=0;i<n;i++){const zz=z-1.5+i*.55,a=[s*(BA*fia(zz)+.18),bo(zz)+.1,zz],b=[s*.22,h*.585,z-.2];P.push([a,b]);cv2(a,b,.026)}for(let j=1;j<15;j++){const k=j/16;if(hs2(j,s*3+q)<.18)continue;const e=i=>P[i][0].map((c,m)=>lerp(c,P[i][1][m],k));cv2(e(0),e(n-1),.012)}cv2([s*.5,h*.60,z-.2],[0,h*.95,z-.4],.016)}}
 cv2([0,20.2,6.8],[0,8.9,22.2]);cv2([0,12.4,7.0],[0,6.9,17.6]);cv2([0,23.2,-1.6],[0,12.6,7.0]);cv2([0,14.2,-1.4],[0,4.9,6.4]);cv2([0,16.2,-10],[0,14.2,-1.4]);cv2([0,16.2,-10],[0,bo(-15)+2.4,-15.9]);cv2([0,20.2,6.8],[0,23.2,-1.6]);
 for(let i=0;i<14;i++){const z=rnd(12,-9),s=Math.random()<.5?1:-1,y=rnd(19,9);cv2([s*rnd(3,.3),y,z],[s*rnd(3.4,.4),y-rnd(6,2),z+rnd(.8,-.8)],.013)}
 const M1=new T.Mesh(mb(L),landD),M2=new T.Mesh(mb(fin),new T.MeshBasicMaterial({color:new T.Color(.10,.85,.42),fog:true}));
 const P=[],N=[],Uv=[],A=[],I=[];const addV=(f,s,b,m,nu=18,nv=16)=>{const o=P.length/3;for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const[p,n]=f(i/nu,j/nv);P.push(...p);N.push(...n);Uv.push(i/nu,j/nv);A.push(s,b,m)}for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=o+j*(nu+1)+i,c=a+nu+1;I.push(a,a+1,c,c,a+1,c+1)}};
 for(const[y0,y1,w0,w1,z,s,ro]of V)addV((u,v)=>[[(u-.5)*2*lerp(w0,w1,v),lerp(y0,y1,v)+(u-.5)*2*w1*Math.sin(ro),z],[0,0,1]],s,1.15,s%3);
 for(const[a,b,c,s]of[[[0,18.6,7.4],[0,8.6,21.6],[0,6.2,9.2],11],[[0,12.0,7.6],[0,6.8,17.0],[0,4.9,8.6],12]])addV((u,v)=>{const q=(1-v);return[[0,1,2].map(i=>a[i]*v+(1-v)*lerp(c[i],b[i],u)),[1,0,0]]},s,.8,1);
 addV((u,v)=>[[0,lerp(lerp(5.2,6.2,u),lerp(13.2,8.6,u),v),lerp(-10,-15.6,u)],[1,0,0]],14,.6,2);
 const G1=new T.BufferGeometry();for(const[k,a,n]of[['position',P,3],['normal',N,3],['uv',Uv,2],['aw',A,3]])G1.setAttribute(k,new T.Float32BufferAttribute(a,n));G1.setIndex(I);const M3=new T.Mesh(G1,velM);
 g.add(M1,M2,M3);for(const[x,y,z,s]of[[0,8.1,-16.4,3.4],[-2.4,7.2,-16.2,2.4],[2.4,7.2,-16.2,2.4],[0,7.4,18.6,2.2],[0,13.4,-1.0,1.8]]){const l=glowS([.22,1.6,.8],s*1.7,1);l.position.set(x,y,z);l.userData.s=s*1.7;g.add(l);const n=glowS([.8,2.2,1.4],s*.22,1);n.position.copy(l.position);n.userData.s=s*.22;g.add(n)}
 g.traverse(o=>{o.frustumCulled=false});return g}
/* le maglie nascono al primo uso */
const GEO={},maglia=n=>GEO[n]??=FORME[n]();

/* ───────── Scena: i pezzi grafici nascono alla prima partenza e restano spenti ───────── */
let GR=null,NAVE=null,TPREP=0;
function scena(){if(GR)return GR;const add=(g,m,ro=0,p=scene)=>{const x=new T.Mesh(g,m);x.frustumCulled=false;x.visible=false;x.renderOrder=ro;p.add(x);return x};
 const cg=new T.CylinderGeometry(1,1,1,40,1);cg.translate(0,.5,0);const pu=quad(NPU,[['sd',semi(NPU),4]]),fg=quad(NFU,[['sd',semi(NFU),4]]),eg=quad(6,[['ip',elP,4]]);
 GR={cel:[],tro:[]};for(let i=0;i<NCEL;i++)GR.cel.push(add(cg,celM(),1));for(let i=0;i<2;i++){const u=troU();GR.tro.push({u,t:add(troG,troM(u),2),p:add(pu,troP(u),3)})}
 GR.fuo=add(fg,fuoM,4,NVG);GR.elm=add(eg,elM,5,NVG);GR.sci=add(scG,scM,5);GR.neb=add(new T.SphereGeometry(7000,32,16),nebM,-4);GR.eg=eg;return GR}
const gfx=()=>[...GR.cel,...GR.tro.flatMap(q=>[q.t,q.p]),GR.fuo,GR.elm,GR.sci,GR.neb];
G.su('scalda',v=>{if(!v){for(const x of gfx())x.visible=false;if(NAVE)NAVE.visible=false;return}const t=performance.now();scena();for(const n in FORME)maglia(n);NAVE??=naveF();NAVE.visible=true;scene.add(NAVE);for(const x of gfx())x.visible=true;TPREP=performance.now()-t});
/* cose nel mare: maglia, posto, sonda. Le sonde libere vanno da 56 a 71 (48-55 sono della canna) */
const sonde=new Uint8Array(16),prendi=()=>{const i=sonde.indexOf(0);if(i<0)return-1;sonde[i]=1;return i},molla_=i=>{if(i>=0)sonde[i]=0};
const pronte=[];                                       // maglie gia' fatte da riusare, per tipo
function corpo(n,mat=landD){let k=pronte.findIndex(q=>q.n===n);if(k>=0){const q=pronte.splice(k,1)[0];q.o.visible=true;return q.o}const o=new T.Mesh(maglia(n),mat);o.frustumCulled=false;scene.add(o);return o}
const riponi=(n,o)=>{o.visible=false;pronte.push({n,o})};
const acquaIn=(i,x,z)=>{if(i<0)return waterAt(1);probeD[(56+i)*4]=x;probeD[(56+i)*4+1]=z;return waterAt(56+i)};

/* ───────── Stato della partita ───────── */
const PESI={ // [zona 0, zona 1, zona 2], grave
 tronco:[3,1.6,1.1],container:[1.2,2,1.7],barile:[1.6,1.1,1.1],mina:[0,1.7,2,1],reteF:[.9,1.5,1.2],fulmine:[.4,2,2.3,1],tromba:[0,1.9,2.1,1],nebbia:[.6,1.1,1.1],gorgo:[0,.5,1.5,1],squali:[.5,2.4,2.4],gabbiani:[1.5,1.1,.7],balena:[0,.15,1.3,1],timone:[.5,.8,.8],guasto:[.8,1,1.1]};
const REAZ=/tromba|gorgo|balena|squali|gabbiani|fulmine|timone|reteF|mina|guasto/;       // guai a cui bisogna rispondere: mai piu' di uno passivo di fila
const RITMO=[29,18,12],NFRO=[2.4,3.8,5];
/* con la barchetta solo i guai che stanno sul mare: quelli che toccano il ponte del peschereccio no */
function prepara(u){const r=dado(Math.floor(u.r()*4294967295)|0),nov=!u.sf&&PG.n<2;scena();pulisci();
 u.guai=[];u.ma={r,nov,t:0,pro:nov?46:lerp(RITMO[u.k]*.5,RITMO[u.k],r()),ult:'',resp:0,celle:[],nC:Math.max(1,Math.round(NFRO[u.k]*mol('fronti')*(nov?.5:1)+r()*.5-.25)),cT:nov?70:10+r()*16,cel:0,raf:3,rafT:0,sp:1,spV:1,tim:1,neb:0,nebV:0,mt:.2,moff:0,falla:null,fuoco:null,elica:0,timT:0,buio:0,elmo:0,turbo:0,botta:0,att:0,viv:[],ogg:[],rel:null,nave:0,un:{},poi:[]};
 if(u.k===2&&typeof BESTIE!=='undefined')try{BESTIE.capodoglio?.carica?.().then(()=>{u.ma.capo=1}).catch(()=>{})}catch(e){}}
G.su('prepara',prepara);
const zitto=()=>{for(const[n,v]of[['tromba',999],['gorgo',999],['falla',0],['fuoco',0],['tensione',0]])SU[n]?.(v)};
function pulisci(){zitto();for(const o of [...oggi_])togli(o);for(const v of [...vivi])v.via?.();vivi.length=0;sonde.fill(0);SEA.vo.value.z=0;if(GR)for(const x of gfx())x.visible=false;document.body.classList.remove('malbuio');mTrovato=0;pannello(0)}
const oggi_=[],vivi=[];let mTrovato=0;
const diario=(id,x)=>{U?.guai?.push([Math.round(U.t),id,x??''])};
const vivo=id=>vivi.some(v=>v.id===id),grave=()=>vivi.some(v=>v.gr);
const una=(k,t,...a)=>{const m=ma();if(m&&!m.un[k]){m.un[k]=1;say(t,...a);return true}return false};
/* un guaio attivo: {id, gr grave, passo(dt)->falso quando e' finito, via()} */
function nasce(v){vivi.push(v);diario(v.id);G.di('malus',v.id,'via');return v}
function muore(v){const i=vivi.indexOf(v);if(i<0)return;vivi.splice(i,1);v.via?.();if(v.gr&&U?.ma)U.ma.resp=Math.max(U.ma.resp,9);G.di('malus',v.id,'fine')}

/* ───────── Fronti di burrasca ───────── */
function nuovaCella(u,m,o={}){const r=m.r,[px,pz]=toW(0,60),torna=u.hold>CAP()*.72||u.t>u.z.T*.75;let tx_,tz_;if(torna){const k=lerp(.35,.75,r());tx_=lerp(px,B.p.x,k);tz_=lerp(pz,B.p.z,k)}else{const k=lerp(.45,1.05,r());tx_=lerp(B.p.x,u.cx,k);tz_=lerp(B.p.z,u.cz,k)}
 const R=lerp(82,128,r())*(u.k?1:.85);let x,z,a,g=0;do{a=windA+(r()-.5)*2.1;const d=lerp(230,330,r())+g*12;x=tx_-Math.cos(a)*d;z=tz_-Math.sin(a)*d}while(g++<9&&distB(x,z)<R+130);if(o.x!==undefined){x=o.x;z=o.z;a=o.a??a}
 const v=lerp(3.4,5.6,r()),c={x,z,vx:Math.cos(a)*v,vz:Math.sin(a)*v,R:o.R||R,k:o.k||0,t:0,se:r(),fl:0,tf:2,av:0,la:V3(0,60,0)};m.celle.push(c);diario('fronte');G.di('malus','fronte','via');return c}
function celleStep(u,m,dt,apre){m.cT-=dt;if(m.nC>0&&m.cT<0&&apre&&m.celle.length<NCEL&&!(U.sos.s===1)){m.nC--;m.cT=lerp(48,24,u.k/2)*(.8+.5*m.r())/mol('fronti');nuovaCella(u,m)}
 let ex=0;for(let i=m.celle.length-1;i>=0;i--){const c=m.celle[i];if(!G.att||G.att==='pompa'){c.t+=dt;c.x+=c.vx*dt;c.z+=c.vz*dt}const d=distB(c.x,c.z);if(c.t>150||d>680&&c.t>30||u.rie>.5)c.via=1;c.k=clamp(c.k+(c.via?-dt*.2:dt*.28),0,1);
  if(c.via&&c.k<=0){m.celle.splice(i,1);continue}
  if(!c.av&&c.k>.6&&d<c.R+250&&apre){c.av=1;say(`Fronte di burrasca ${lato(c.x,c.z)}: giragli intorno`,'male',3.6);su('allarme2',()=>nota(520,.3,.05,0,'triangle',390))}
  c.fl=Math.max(0,c.fl-dt*(c.fl>.5?9:3.2));if((c.tf-=dt)<0){c.tf=rnd(6,1.6);if(S.bolt){c.fl=calm?.35:rnd(1.1,.6);const a=rnd(TAU),q=Math.sqrt(Math.random())*c.R*.7;c.la.set(Math.cos(a)*q,rnd(130,70),Math.sin(a)*q);if(d<520)thunder(Math.max(260,d*1.6))}}
  ex=Math.max(ex,sstep(c.R*1.10,c.R*.55,d)*c.k)}
 m.cel+=(ex-m.cel)*(1-Math.exp(-dt*1.4));const e=m.cel*(1-sstep(.15,.6,u.rie||0));
 if(e>.004){S.storm=Math.min(.98,S.storm+e*(.26+.05*u.k)*(1-S.storm*.5));S.rain=Math.max(S.rain,Math.min(1,e*1.15));if(S.tod==='day'&&e>.6)S.tod='dusk';
  if(!m.dentro&&e>.45){m.dentro=1;if(!u.fine)say('Dentro il fronte: prua al mare e tieni duro','male',3);m.raf=1.5}else if(e<.15&&m.dentro){m.dentro=0;if(!u.fine&&u.hull>0)say('Fuori dal fronte','bene',2)}
  if(u.fine<1){u.onda.t-=dt*e*.55;if((m.raf-=dt)<0){m.raf=rnd(7,3.4);m.rafT=1.7;m.rafS=Math.random()<.5?1:-1;const w=windD;for(let i=0;i<(mobile?30:90);i++){const q=rnd(16,-16),l=rnd(26,4);emit(B.p.x-w.x*l-w.y*q,B.p.y+rnd(3.4,.2),B.p.z-w.y*l+w.x*q,w.x*rnd(24,14),rnd(1.6,-.2),w.y*rnd(24,14),rnd(1.5,.7),0)}su('raffica',()=>AC&&burst(A.wh,AC.currentTime,'bandpass',700,320,1.4,.35))}}
  if(m.rafT>0){m.rafT-=dt;spingi(windD.x,windD.y,2.3*e*dt);B.w.y+=m.rafS*.10*e*dt;t1.set(0,0,1).applyQuaternion(B.q);const l=t1.x*windD.y-t1.z*windD.x;B.w.addScaledVector(t1,-l*.16*e*dt)}}}

/* ───────── Fulmine sulla barca ───────── */
const cima=()=>{let t=null;for(const n of['ant0','ant1','ant2','dom0']){const d=PZ.dato(n);if(d&&PZ.id(n)&&(!t||d.c[1]+d.b[1]>t[1]))t=[d.c[0],d.c[1]+d.b[1],d.c[2]]}return t||[0,8,-1]};
function punteElmo(){const P=[cima()];for(const n of['ant0','ant1','ant2','dom0','scat'])if(PZ.id(n)){const d=PZ.dato(n);P.push([d.c[0],d.c[1]+d.b[1],d.c[2]])}P.push([2.05,5.6,-9.5],[-2.05,5.6,-9.5]);for(let i=0;i<6;i++){const p=P[i]||P[0];elP.set([p[0],p[1],p[2],i?.55:.95],i*4)}GR.eg.attributes.ip.needsUpdate=true}
function saetta(p){const P=[],Uv=[],Br=[],n=v2,vi=v3.subVectors(p,camera.position).normalize().clone();const seg=(a,b,w,br)=>{n.subVectors(b,a).cross(vi).normalize().multiplyScalar(w);for(const[q,s]of[[a,-1],[a,1],[b,1],[a,-1],[b,1],[b,-1]]){P.push(q.x+n.x*s,q.y+n.y*s,q.z+n.z*s);Uv.push(s,0);Br.push(br)}};
 const cam=(a,b,j,w,br,dep)=>{let L=[a,b];for(let q=j;q>.5;q*=.54){const M=[];for(let i=0;i<L.length-1;i++){const c=L[i].clone().add(L[i+1]).multiplyScalar(.5);c.x+=rnd(q,-q);c.y+=rnd(q,-q)*.35;c.z+=rnd(q,-q);M.push(L[i],c)}M.push(L[L.length-1]);L=M;if(L.length>150)break}for(let i=0;i<L.length-1;i++){seg(L[i],L[i+1],w*(dep?1-.8*i/L.length:1),br*(dep?1-i/L.length:1));if(dep<2&&Math.random()<.05&&(dep||L[i+1].y>p.y+45)){const d=L[i+1].clone().add(V3(rnd(60,-60),-rnd(80,25),rnd(60,-60)).multiplyScalar(dep?.4:1));cam(L[i+1],d,j*.22,w*.42,br*.3,dep+1)}}};
 const D=camera.position.distanceTo(p);cam(p.clone().add(V3(rnd(120,-120),560,rnd(120,-120))),p.clone(),60,Math.max(.25,D*.010),1,0);
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv2',new T.Float32BufferAttribute(Uv,2));g.setAttribute('br',new T.Float32BufferAttribute(Br,1));boltMesh.geometry.dispose();boltMesh.geometry=g;bolt={t:0,pw:S.bolt?calm?.5:1.05:.10,vis:true,b2:.17};SKU.flash.value.set(vi.x,.45,vi.z,0);nextBolt=rnd(9,5)}
function fulmine(o={}){const m=ma();punteElmo();m.elmo=.01;m.stac=0;let t=o.t??2.6,bz=0;su('corto');say('Fuoco di Sant\'Elmo sull\'albero: stacca la corrente!','male',2.6);
 return nasce({id:'fulmine',gr:1,passo(dt){t-=dt;m.elmo=clamp(1-t/2.2,.15,1);if((bz-=dt)<0){bz=.16;su('ronzio',()=>nota(rnd(150,100),.17,.018+.03*m.elmo,0,'sawtooth'))}return t>0},via(){m.elmo=0;if(t<=0&&ma()===m)colpito(m)}})}
function colpito(m){const p=bordo(...cima(),V3());saetta(p);thunder(60);su('fulmine',null,p);scintille(p,110,13,1);scintille(bordo(0,3.6,-2,V3()),40,7);G.shake=Math.max(G.shake,.7);vib([30,30,200]);const u=U;diario('colpo di fulmine',m.stac?'corrente staccata':'');
 if(m.stac){say('Fulmine a segno, ma gli strumenti sono salvi','bene',3);danno(2);return}
 danno(6);if(m.r()<.5||m.fuoco||m.falla)oscura(rnd(20,13));else incendio()}
function oscura(s){const m=ma();if(!m)return;if(m.buio<=0)diario('strumenti spenti',Math.round(s));m.buio=Math.max(m.buio,s);su('corto',()=>[0,.08,.2].forEach(w=>nota(90,.09,.12,w,'square',40)));say('Strumenti bruciati: niente radar per un po\'','male',3)}

/* ───────── Tromba marina ───────── */
function tromba(o={}){const m=ma(),u=U,r=m.r,gi=GR.tro.findIndex(q=>!q.on);if(gi<0)return null;const g=GR.tro[gi];g.on=1;const a=(B.hd||0)+(r()<.5?-1:1)*lerp(.25,.9,r()),d=o.d||lerp(170,215,r());let x=o.x??B.p.x+Math.sin(a)*d,z=o.z??B.p.z+Math.cos(a)*d,h=Math.atan2(B.p.z-z,B.p.x-x)+(r()-.5)*1.2,k=o.k||0,t=0,T_=lerp(46,62,r()),pr=0,tot=0,sn=0,sl=prendi(),fa=r()*9;const L=V3(rnd(.6,-.6),0,rnd(.6,-.6));g.u.ba.value.z=L.x;g.u.ba.value.w=L.z;
 say(`Tromba marina ${lato(x,z)}: scappa di traverso`,'male',4);SU.allarme();
 return nasce({id:'tromba',gr:1,get x(){return x},get z(){return z},get k(){return k},passo(dt){t+=dt;const fi=t>T_||u.rie>.4;k=clamp(k+(fi?-dt*.16:dt*.17),0,1);const D=distB(x,z),w=Math.atan2(B.p.z-z,B.p.x-x)-h,e=Math.atan2(Math.sin(w),Math.cos(w));h+=(clamp(e,-1,1)*(D>45?.13:.02)+.22*Math.sin(t*.35+fa))*dt;const v=lerp(4.6,5.8,u.k/2)*(k>.7?1:.3);x+=Math.cos(h)*v*dt;z+=Math.sin(h)*v*dt;if(!largo(x,z))t=Math.max(t,T_);
   const y=acquaIn(sl,x,z);g.u.ba.value.x=x;g.u.ba.value.y=z;g.u.pie.value.x+=(y-g.u.pie.value.x)*Math.min(1,dt*3);g.u.k.value=k;g.t.visible=g.p.visible=k>.01;if((sn-=dt)<0){sn=.25;su('tromba',null,k>.05?D:999)}
   if(k>.75&&D<135&&!G.att.replace('pompa','')){const nx=(x-B.p.x)/(D||1),nz=(z-B.p.z)/(D||1),f=Math.pow(1-D/135,1.25);spingi(nx,nz,(1.25*f)*dt);spingi(-nz,nx,.95*f*dt);if(D<34){B.w.y+=(1-D/34)*.55*dt;G.shake=Math.max(G.shake,.5*(1-D/34))}
    if(D<24&&!pr){pr=1;diario('tromba presa');G.di('colpo',{dx:-nz,dz:nx,a:3,on:0,hit:1},0,.75,.8);const q=perdi(u.hold*lerp(.08,.14,r()),-nz,nx);say(q>4?`La tromba ti strappa ${Math.round(q)} kg di casse`:'La tromba marina ti prende: motore avanti tutta','male',3)}
    if(D<15&&tot<24){const q=6.5*dt;tot+=q;logora(q);rosso=Math.max(rosso,.55);if(Math.random()<dt*5)vib(60);for(let i=0;i<4;i++){const a=rnd(TAU);emit(B.p.x+Math.cos(a)*7,B.p.y+rnd(4),B.p.z+Math.sin(a)*7,Math.sin(a)*13,rnd(9,3),-Math.cos(a)*13,1.4,i&1)}}
    if(tot>=24)t=Math.max(t,T_)}
   return k>0||t<1},via(){g.on=0;g.t.visible=g.p.visible=false;molla_(sl);su('tromba',null,999)}})}

/* ───────── Gorgo ───────── */
function gorgo(o={}){const m=ma(),u=U,r=m.r,a=(B.hd||0)+(r()-.5)*.7,d=o.d||lerp(105,135,r()),x=o.x??B.p.x+Math.sin(a)*d,z=o.z??B.p.z+Math.cos(a)*d,RG=66,V=SEA.vo.value;let t=0,k=0,tot=0,ce=0,sn=0,pre=0;V.set(x,z,.01,RG);say(`Gorgo ${lato(x,z)}: tieniti largo`,'male',4);SU.allarme();
 return nasce({id:'gorgo',gr:1,x,z,R:RG,passo(dt){t+=dt;k=clamp(k+(t>o.T||t>42||u.rie>.4?-dt*.22:dt*.20),0,1);V.z=Math.max(.001,7.4*sstep(0,1,k));const D=distB(x,z);if((sn-=dt)<0){sn=.25;su('gorgo',null,D)}
   if(D<RG*1.25&&k>.3&&!G.att.replace('pompa','')){const nx=(x-B.p.x)/(D||1),nz=(z-B.p.z)/(D||1),f=k*Math.pow(clamp(1-D/(RG*1.25),0,1),.7);spingi(nx,nz,1.55*f*dt);spingi(-nz,nx,1.7*f*(D>7?1:.3)*dt);B.w.y+=.30*f*dt;
    if(D<RG*.7&&!pre){pre=1;say('Il gorgo ti tira dentro: avanti tutta, verso il bordo','male',3.5)}
    if(D<13){const q=4.2*dt;tot+=q;ce+=dt;logora(q);rosso=Math.max(rosso,.55);G.shake=Math.max(G.shake,.45);if(ce>4.5){spingi(-nx,-nz,13);B.w.y+=.8;t=99;say('Il gorgo ti ha sputato fuori','',3);diario('gorgo preso')}}}
   for(let i=0;i<(k>.4?3:0);i++){const a2=rnd(TAU),q=rnd(16,4),c=Math.cos(a2),s=Math.sin(a2);if(distB(x,z)<150)emit(x+c*q,waterAt(1)-V.z*(1/(1+q*q/290))+.2,z+s*q,s*6,rnd(3.5,.8),-c*6,rnd(1.2,.5),i&1)}
   return k>0||t<1},via(){V.z=0;su('gorgo',null,999)}})}

/* ───────── Oggetti alla deriva ───────── */
const OGG={container:{n:'Container',r:1.7,y:-.50,te:.10,ro:.16},tronco:{n:'Tronchi',r:.9,y:.02,te:.06,ro:.05},mina:{n:'Mina',r:.85,y:-.04,te:.22,ro:0},rete:{n:'Rete fantasma',r:3.2,y:.02,te:.05,ro:0},barile:{n:'Barili di nafta',r:3.4,y:.10,te:.18,ro:.1},scoglio:{n:'Scoglio',r:4.2,y:0,te:0,ro:0}};
function metti_(tipo,x,z,o={}){if(!largo(x,z))return null;const q=OGG[tipo];let m;if(tipo==='scoglio'){const ge=PORT?.GE?.['masso'+[1,2,3,5][(o.f||0)%4]+'v'];if(!ge)return null;ge.computeBoundingSphere();m=pronte.findIndex(p=>p.n==='scoglio');m=m>=0?pronte.splice(m,1)[0].o:new T.Mesh(ge,landM);m.geometry=ge;m.visible=true;m.frustumCulled=false;if(!m.parent)scene.add(m);m.scale.setScalar(5.4*(o.s||1)/ge.boundingSphere.radius)}else m=corpo(tipo);
 const g={tipo,q,m,x,z,vx:windD.x*(tipo==='scoglio'?0:.18)+rnd(.1,-.1),vz:windD.y*(tipo==='scoglio'?0:.18)+rnd(.1,-.1),a:rnd(TAU),va:rnd(.03,-.03),s:prendi(),f:rnd(9),t:0,cd:0,y:0,o};oggi_.push(g);return g}
function togli(g){const i=oggi_.indexOf(g);if(i>=0)oggi_.splice(i,1);molla_(g.s);riponi(g.tipo,g.m)}
function boato(g){const x=g.x,z=g.z,y=g.y,D=distB(x,z);diario('mina esplosa',Math.round(D));su('mina',()=>{SU.urto(1.6);AC&&thunder(120)});if(S.bolt&&!calm){bolt={t:0,pw:.55,vis:false,b2:.12};SKU.flash.value.set(x-camera.position.x,20,z-camera.position.z,0)}
 const n=mobile?230:620;for(let i=0;i<n;i++){const a=rnd(TAU),q=Math.pow(Math.random(),.7),c=Math.cos(a),s=Math.sin(a),k=i%3,h=rnd(31,8)*(1-q*.55);emit(x+c*q*2.4,y+rnd(1.5),z+s*q*2.4,c*q*rnd(8,2),h,s*q*rnd(8,2),rnd(3.1,1.2),k?0:1)}for(let i=0;i<n*.35;i++){const a=rnd(TAU),c=Math.cos(a),s=Math.sin(a);emit(x+c*3,y+.4,z+s*3,c*rnd(19,9),rnd(4,.5),s*rnd(19,9),rnd(1.7,.7),0)}for(let i=0;i<(mobile?20:50);i++)emit(x+rnd(2,-2),y+rnd(4,1),z+rnd(2,-2),rnd(3,-3),rnd(9,3),rnd(3,-3),rnd(3.2,1.8),.42);
 scintille(V3(x,y+1,z),90,20);G.schiuma?.(x,z,11,1);G.shake=Math.max(G.shake,1.3*sstep(60,6,D)+.15);vib([60,30,260]);const f=sstep(20,5,D);if(f>.03){const nx=(B.p.x-x)/(D||1),nz=(B.p.z-z)/(D||1);spingi(nx,nz,6*f);B.v.y+=2.2*f;t1.set(0,0,1).applyQuaternion(B.q);B.w.addScaledVector(t1,-(t1.x*nz-t1.z*nx)*.55*f);wet=1.1;G.di('colpo',{dx:nx,dz:nz,a:4,on:0,hit:1},0,.9*f,.9);danno(27*f);const q=perdi(U.hold*.16*f,nx,nz);say('Mina! Scafo squarciato'+(q>4?`, ${Math.round(q)} kg in mare`:''),'male',3.4);if(f>.45)falla(1)}togli(g)}
function urtato(g,D){const m=ma(),n=g.tipo,rv=Math.hypot(B.v.x-g.vx,B.v.z-g.vz),nx=(B.p.x-g.x),nz=(B.p.z-g.z),l=Math.hypot(nx,nz)||1;
 if(n==='mina')return boato(g);
 if(n==='barile'){m.turbo=26;m.mt=Math.min(m.mt,.3);diario('barile raccolto');say('Nafta buona a bordo: motore al massimo per 25 secondi','bene',3.4);SU.ok();for(let i=0;i<20;i++)emit(g.x+rnd(.6,-.6),g.y+.2,g.z+rnd(.6,-.6),rnd(2,-2),rnd(4,1),rnd(2,-2),.9,1);return togli(g)}
 if(n==='rete'){if(m.elica||g.cd>0)return;g.cd=99;m.elica=1;m.lp=0;diario('elica bloccata');su('avaria',()=>{SU.urto(.4)},1);say('Rete fantasma nell\'elica: tieni premuto per tagliarla','male',3.6);return togli(g)}
 const c=n==='container',s=n==='scoglio';B.v.x+=nx/l*Math.max(.6,rv*.55);B.v.z+=nz/l*Math.max(.6,rv*.55);B.w.y+=clamp((nx*B.v.z-nz*B.v.x)*.004,-.3,.3);if(!s){g.vx-=nx/l*rv*.22;g.vz-=nz/l*rv*.22;g.va+=rnd(.25,-.25)}
 if(g.cd>0)return;g.cd=2.4;const d=(c?6:s?8:2.4)+rv*(c?1.75:s?2.0:.8);G.shake=Math.max(G.shake,.5);SU.urto(.4+rv*.12);vib([140,40,90]);schizzi(g.x,g.z,nx/l,nz/l,40,.5);diario('urto '+n,Math.round(d));danno(d);say(c?'Urto con il container':s?'Hai toccato lo scoglio':'Tronco contro lo scafo','male',2.6);
 if(m.r()<(c||s?.7:.16)+rv*.03)falla();else if(!c&&!s&&m.r()<.28)duro()}
function oggStep(u,m,dt){let sc=0;for(let i=oggi_.length-1;i>=0;i--){const g=oggi_[i],q=g.q;g.t+=dt;g.cd=Math.max(0,g.cd-dt);g.x+=g.vx*dt;g.z+=g.vz*dt;g.a+=g.va*dt;g.vx+=(windD.x*.18-g.vx)*dt*.3*(g.tipo==='scoglio'?0:1);g.vz+=(windD.y*.18-g.vz)*dt*.3*(g.tipo==='scoglio'?0:1);const D=distB(g.x,g.z);g.D=D;
  const w=acquaIn(g.s,g.x,g.z),v=g.s>=0?pV[48+g.s]:0;if(g.t<.3)g.y=w;g.y+=(w-g.y)*Math.min(1,dt*7);g.w=w;
  if(g.tipo==='scoglio'){g.m.position.set(g.x,-1.15+(g.o.y||0),g.z);g.m.rotation.set(0,g.a,0);g.sw=(g.sw||0)-dt;if(D<170&&w>-.3&&v>.5&&g.sw<0){g.sw=rnd(1.3,.5);const n=lvN(26,18,10,5);for(let k=0;k<n;k++){const a=rnd(TAU),r=rnd(4.6,2.6);emit(g.x+Math.cos(a)*r,w+.2,g.z+Math.sin(a)*r,-Math.cos(a)*rnd(1,-3),rnd(3+v*2.4,1.4),-Math.sin(a)*rnd(1,-3),rnd(1.7,.8),k%3?0:1)}}if(D<60)G.schiuma?.(g.x,g.z,6.4,.8)}
  else{const e=q.te*(1+cur*1.2);g.m.position.set(g.x,g.y+q.y,g.z);e1.set(Math.sin(time*1.05+g.f)*e+clamp(v,-2,2)*.05,g.a,Math.sin(time*.83+g.f*2)*e+(g.tipo==='container'?.17:0),'YXZ');g.m.quaternion.setFromEuler(e1);if(D<45&&sc<5){sc++;G.schiuma?.(g.x,g.z,q.r*1.25,.22+.10*Math.abs(v))}}
  if(g.t>20&&(D>420||D>170&&g.t>90)||u.rie>.7){togli(g);continue}
  if(D<34&&u.fine<1&&!(G.att&&G.att!=='pompa')){const d=scafo(g.x,g.z)-q.r;if(d<0)urtato(g,D)}}}
/* sulla rotta: davanti alla barca, un po' a caso di lato; meta' delle volte proprio in mezzo */
function posto(m,d0=125,d1=170,l=30){for(let i=0;i<8;i++){const a=B.hd||0,d=lerp(d0,d1,m.r()),s=m.r()<.55?(m.r()-.5)*8:(m.r()-.5)*2*l,x=B.p.x+Math.sin(a)*d+Math.cos(a)*s,z=B.p.z+Math.cos(a)*d-Math.sin(a)*s;if(largo(x,z))return[x,z]}return null}
function getta_(tipo,n=1,sp=0,o){const m=ma(),p=posto(m,...(o?.d||[]));if(!p)return null;let g=null;for(let i=0;i<n;i++)g=metti_(tipo,p[0]+(i?(m.r()-.5)*2*sp:0),p[1]+(i?(m.r()-.5)*2*sp:0),{f:i,s:lerp(.75,1.15,m.r()),y:-.9*m.r(),...o})||g;if(g){diario(tipo,n);G.di('malus',tipo,'via')}return g}

/* ───────── Avarie: falla, motore, incendio, elica, timone ───────── */
function falla(f=0){const m=ma();if(!m)return;if(m.falla){m.falla.k=Math.min(1,m.falla.k+.3);return}if(m.nov&&!f)return;if(m.fuoco&&!f)return;m.falla={k:.75,w:.04,l:Math.random()<.5?1:-1,z:rnd(2.5,-4.5)};m.lp=0;diario('falla');G.di('malus','falla','via');say('Falla nello scafo: vai alle pompe!','male',3.4);SU.allarme()}
function incendio(){const m=ma();if(!m||m.fuoco)return;const P=[[-1.75,1.05,-6.1],[1.5,1.05,-5.0],[.2,1.35,-5.3],[1.7,1.05,-7.4]][m.r()*4|0];m.fuoco={k:.22,p:P};diario('incendio');G.di('malus','incendio','via');say('Incendio in coperta: prendi l\'estintore!','male',3.4);SU.allarme();GR.fuo.position.set(...P)}
function guasto(){const m=ma();if(!m)return;if(m.r()<.45&&S.rain<.75&&!m.nov)return incendio();m.mt=Math.max(m.mt,.90);m.sfo=9;diario('motore sforzato');G.di('malus','guasto','via');say('Cala la pressione dell\'olio: togli gas!','male',3.4);su('avaria',()=>{nota(700,.14,.05,0,'square');nota(700,.14,.05,.25,'square')},.5)}
function duro(){const m=ma();if(!m||m.timT>0)return;m.timT=22;diario('timone duro');G.di('malus','timone','via');su('avaria',()=>SU.urto(.3),.6);say('Timone duro: rallenta sotto i 5 nodi per sbloccarlo','male',3.6)}
/* il lavoro d'emergenza: una cosa per volta, la piu' urgente */
const LAV={fuoco:{n:'Spegni il fuoco',s:'tieni premuto',t:'tieni'},elica:{n:'Libera l\'elica',s:'tieni premuto',t:'tieni'},falla:{n:'Pompa',s:'a tempo',t:'ritmo'},motore:{n:'Riavvia',s:'tieni premuto',t:'tieni'},corrente:{n:'Stacca corrente',s:'subito',t:'colpo'}};
const lavoro=()=>{const m=ma();if(!m||U.fine>1)return'';return m.elmo&&!m.stac&&vivo('fulmine')?'corrente':m.fuoco?'fuoco':m.elica?'elica':m.falla?'falla':m.moff?'motore':''};
let tenuto=0,colpoT=9,corni=0,pigio=-1e9;                          // corni: quante volte hai suonato, spaventa le bestie
const RIT=1.05,fase=()=>time/RIT%1,buono=()=>Math.abs(fase()-.5)<.17;
function batti(){const m=ma(),l=lavoro();if(!l||G.pause)return;colpoT=0;if(l==='corrente'){m.stac=1;m.buio=Math.max(m.buio,3.5);lightK=0;nota(60,.12,.08,0,'square',30);say('Corrente staccata','bene',1.8);return}
 if(l==='falla'){const f=m.falla,b=buono();f.k=Math.max(0,f.k-(b?.125:.035)*mol('pompa'));f.w=Math.max(0,f.w-(b?.115:.04)*mol('pompa'));f.ge=.7;f.b=b;vib(b?35:12);su('pompa',()=>{nota(b?95:70,.22,.10,0,'triangle',45)});AZE?.b.classList.remove('si','no');void AZE?.b.offsetWidth;AZE?.b.classList.add(b?'si':'no');if(f.k<=0&&f.w<.06){m.falla=null;su('falla',null,0);diario('falla chiusa');G.di('malus','falla','fine');say('Falla tappata, sentina asciutta','bene',2.6);SU.ok()}}}
const AZE=azione('emergenza',{testo:()=>LAV[lavoro()]?.n||'',sotto:()=>{const m=ma(),l=lavoro();return l==='motore'&&m.mt>.72?'si raffredda':LAV[l]?.s||''},tasto:'KeyX',lettera:'X',rosso:1,sempre:1,quando:()=>!!lavoro()&&(!G.att||G.att==='pompa'),fai:()=>{const l=lavoro();if((l==='falla'||l==='corrente')&&performance.now()-pigio>700)batti()}});
AZE.b.append(mk2('i',''));
{const b=AZE.b,giu=e=>{tenuto=1;const l=lavoro();if(AZE.on&&(l==='falla'||l==='corrente')){pigio=performance.now();batti()}try{b.setPointerCapture(e.pointerId)}catch(x){}},via=()=>{tenuto=0};b.addEventListener('pointerdown',giu);for(const e of['pointerup','pointercancel','lostpointercapture'])b.addEventListener(e,via);b.addEventListener('contextmenu',e=>e.preventDefault())}
G.tasti.push(e=>{if(e.code==='KeyH'&&!e.repeat&&!COR.on)corni++;if(e.code==='KeyX'&&modo==='uscita'&&lavoro()&&!G.pause)tenuto=1;return false});addEventListener('keyup',e=>{if(e.code==='KeyX')tenuto=0});addEventListener('blur',()=>{tenuto=0});
function avarie(u,m,dt){colpoT+=dt;const l=lavoro(),T_=LAV[l]?.t==='tieni'&&tenuto&&!G.pause&&(!G.att||G.att==='pompa');
 if((T_||colpoT<1.1&&l==='falla')&&!G.att)G.att='pompa';else if(G.att==='pompa'&&!T_&&!(colpoT<1.1&&l==='falla'))G.att='';
 const occ=G.att&&G.att!=='pompa';                       // in immersione o con la canna i danni aspettano
 // falla: l'acqua sale, la barca s'appesantisce e si piega
 if(m.falla){const f=m.falla;if(!occ){f.w=clamp(f.w+dt*.021*f.k,0,1);logora(dt*(.16+.75*f.w))}f.ge=Math.max(0,(f.ge||0)-dt);G.ld+=f.w*1.5;
  t1.set(0,0,1).applyQuaternion(B.q);B.w.addScaledVector(t1,f.l*f.w*.62*dt);
  const n=lvN(7,6,4,2);for(let i=0;i<n;i++)if(Math.random()<.3+f.k*.7){bordo(rnd(.5,-.5)+.0,1.25,-5.25+rnd(.5,-.5));emit(v1.x,v1.y,v1.z,B.v.x+rnd(1.3,-1.3),B.v.y+rnd(6.4,3)*(.4+.6*f.k),B.v.z+rnd(1.3,-1.3),rnd(1.1,.6),i%3?0:1)}
  if(f.ge>0)for(let i=0;i<lvN(9,7,5,3);i++){const y=.95,z=-1.4,s=-f.l;bordo(s*(halfW(tAt(z,y),y)+.15),y,z);v2.set(s*(5.6+rnd(.6,-.6)),1.6+rnd(.3,-.3),rnd(.3,-.3)).applyQuaternion(B.q);emit(v1.x,v1.y,v1.z,B.v.x+v2.x,B.v.y+v2.y,B.v.z+v2.z,rnd(1.2,.8),i%4?1:0)}
  if((m.sF=(m.sF||0)-dt)<0){m.sF=.25;su('falla',null,f.k)}}
 // incendio
 {const f=m.fuoco,M_=GR.fuo;if(f){const T1=T_&&l==='fuoco';if(!occ)f.k=clamp(f.k+dt*(T1?-.215*mol('pompa'):.032*(1.1-S.rain*.55)),0,1);if(!occ)logora(dt*1.05*f.k);M_.visible=f.k>.02;fuoM.uniforms.k.value=f.k;fuoM.uniforms.ex.value=.55+.45*pal.exp;
   const p=bordo(f.p[0],f.p[1],f.p[2],v2);if(Math.random()<.35+f.k*lvN(1,.8,.6,.4))emit(p.x+rnd(.5,-.5),p.y+1+1.2*f.k,p.z+rnd(.5,-.5),B.v.x*.6+rnd(.6,-.6),rnd(4.6,2.6),B.v.z*.6+rnd(.6,-.6),rnd(3.6,2),rnd(.48,.44));if(Math.random()<dt*9*f.k)scintille(v3.copy(p).setY(p.y+.9),2,3.4,0,2.2);
   {const sp=spots[2],q=(.7+.3*Math.sin(time*17)*Math.sin(time*7.3)+rnd(.15))*f.k;sp.position.set(f.p[0]*.9,3.6,f.p[2]+.2);sp.target.position.set(f.p[0],.6,f.p[2]);sp.color.setRGB(1,.42,.12);sp.intensity=(46*nkS+5)*q;sp.getWorldPosition(LGT.lp.value[2]);LGT.lc.value[2].set(1,.40,.12).multiplyScalar((30*nkS+2)*q);m.lu=1}
   if(T1){for(let i=0;i<lvN(14,10,7,4);i++){const a=bordo(f.p[0]*.3+rnd(.1,-.1),2.1,Math.min(-3.7,f.p[2]+2.4));v3.subVectors(p,a).normalize().multiplyScalar(rnd(9,6));emit(a.x,a.y,a.z,B.v.x+v3.x+rnd(1.1,-1.1),B.v.y+v3.y+rnd(1.4,-.4),B.v.z+v3.z+rnd(1.1,-1.1),rnd(1,.5),0)}if((m.sE=(m.sE||0)-dt)<0){m.sE=.4;su('estintore',()=>AC&&burst(A.wh,AC.currentTime,'highpass',2600,1800,.45,.22))}}
   if((m.sI=(m.sI||0)-dt)<0){m.sI=.25;su('fuoco',null,f.k)}
   if(f.k<=0){m.fuoco=null;M_.visible=false;su('fuoco',null,0);diario('fuoco spento');G.di('malus','incendio','fine');say('Fuoco spento','bene',2.4);SU.ok()}}
  else{M_.visible=false;if(m.lu){m.lu=0;const sp=spots[2];sp.position.copy(sp.userData.p0||sp.position);sp.target.position.copy(sp.userData.t0||sp.target.position);sp.color.copy(sp.userData.c0||sp.color)}}}
 // elica
 if(m.elica){if(T_&&l==='elica'){m.lp+=dt/3.4*mol('pompa');vib(8);if(Math.random()<dt*20){bordo(rnd(1,-1),0,-11.6);emit(v1.x,waterAt(1)+.1,v1.z,rnd(2,-2),rnd(3,1),rnd(2,-2),.8,1)}if(m.lp>=1){m.elica=0;m.lp=0;diario('elica libera');say('Elica libera: si riparte','bene',2.4);SU.ok()}}else m.lp=Math.max(0,(m.lp||0)-dt*.12)}
 // motore: a manetta con la stiva piena scalda
 {const th=Math.abs(S.thr),ca=th*th*(.70+.40*Math.min(1.1,carico())+.35*(m.falla?.w||0)+(m.elica?.5:0)+(G.drag>.05?.12:0))*(1-.05*liv('mot')),mx=m.nov?.95:u.k?9:1.12;let to=m.moff?.08:.15+ca*1.05;to=Math.min(to,mx);if(m.sfo>0){m.sfo-=dt;to=th>.5?1.6:.6}m.mt+=(to-m.mt)*dt*(to>m.mt?.034:m.moff?.115:.075);
  if(m.mt>.85&&!m.moff){if(!m.cald){m.cald=1;say('Motore caldo: togli un po\' di gas','male',2.8);su('avaria',()=>{nota(700,.14,.05,0,'square');nota(700,.14,.05,.25,'square')},.4)}}else if(m.mt<.74)m.cald=0;
  if(m.mt>=1&&!m.moff){m.moff=1;m.lp=0;diario('motore spento');G.di('malus','motore','via');su('avaria',null,1);say('Motore in blocco: lascialo raffreddare e riavvia','male',3.6);SU.allarme();const p=bordo(0,5.9,-1.9);for(let i=0;i<40;i++)emit(p.x+rnd(.4,-.4),p.y,p.z+rnd(.4,-.4),B.v.x+rnd(1,-1),rnd(5,2),B.v.z+rnd(1,-1),rnd(3,1.6),.46)}
  if(m.moff){if(T_&&l==='motore'&&m.mt<=.72){m.lp+=dt/2.6*mol('pompa');if((m.sM=(m.sM||0)-dt)<0){m.sM=.32;su('avviamento',()=>nota(62,.2,.12,0,'sawtooth',50))}if(m.lp>=1){m.moff=0;m.lp=0;m.mt=.55;diario('motore riavviato');G.di('malus','motore','fine');say('Motore ripartito','bene',2.2);SU.ok()}}else m.lp=Math.max(0,(m.lp||0)-dt*.2)}
  if(m.mt>.8){const q=(m.mt-.8)*5;G.fuN=(G.fuN||1)+2.5*q;G.fuK=Math.min(.46,(G.fuK||.25)+.2*q);if(Math.random()<dt*12*q){const p=bordo(rnd(.5,-.5),5.4,-1.7);emit(p.x,p.y,p.z,B.v.x+rnd(.6,-.6),B.v.y+rnd(3,1.5),B.v.z+rnd(.6,-.6),1.6,0)}}}
 // timone
 if(m.timT>0){m.timT-=dt*(Math.abs(B.spd)<2.6?6:1);if(m.timT<=0){diario('timone libero');say('Il timone si è sbloccato','bene',2)}}
 m.tim=m.timT>0?.34:1;m.turbo=Math.max(0,m.turbo-dt);if(u.fine<2)G.tim*=mol('timone');
 const vo=(m.moff?.04:1)*(m.elica?.13:1)*(1-.42*(m.falla?.w||0))*(m.turbo>0?1.28:1);m.sp+=(vo-m.sp)*(1-Math.exp(-dt*2));
 // strumenti spenti
 if(m.buio>0){m.buio-=dt;if((m.bT=(m.bT||0)-dt)<0){m.bT=rnd(.22,.03);m.bV=m.buio>1&&Math.random()<.72?rnd(.12):rnd(1,.4)}lightK*=S.bolt||m.bV<.2?m.bV:.3;if(m.buio<=0&&!vivo('fulmine')&&!m.stac)say('Strumenti di nuovo accesi','bene',2)}
 document.body.classList.toggle('malbuio',m.buio>0);
 GR.elm.visible=m.elmo>.02;elM.uniforms.k.value=m.elmo;for(const x of[elM,scM])x.uniforms.ex.value=.5+.5*pal.exp;GR.sci.visible=time<scT}
{const sp=spots[2];sp.userData.p0=sp.position.clone();sp.userData.t0=sp.target.position.clone();sp.userData.c0=sp.color.clone()}

/* ───────── Nebbia, scogli e nave fantasma ───────── */
function nebbia(o={}){const m=ma(),u=U,r=m.r;let t=0;const T_=o.T||lerp(48,68,r());m.nebT=T_;say('Banco di nebbia in arrivo: occhio agli scogli','male',3.6);if(!m.nov)m.poi.push([4.2,()=>getta_('scoglio',u.k?3:2,17,{d:[125,165]})]);
 return nasce({id:'nebbia',passo(dt){t+=dt;const fi=t>T_||u.rie>.4;m.nebV=fi?Math.max(0,m.nebV-dt*.11):Math.min(1,m.nebV+dt*.13);if(!m.nave&&t>9&&!m.nov&&(o.nave||r()<.62)&&!fi){m.nave=1;nave()}else if(t>9)m.nave=m.nave||2;if(m.nave===2&&t>10)m.nave=3;return!fi||m.nebV>0},via(){m.nebV=0;m.nave=0}})}
function nave(o={}){const m=ma(),u=U,r=m.r;NAVE??=naveF();if(!NAVE.parent)scene.add(NAVE);const h0=B.hd||0,s=r()<.5?1:-1,d=o.d||74,x0=B.p.x+Math.sin(h0)*d+Math.cos(h0)*s*58,z0=B.p.z+Math.cos(h0)*d-Math.sin(h0)*s*58;let x=x0,z=z0,h=h0-s*1.12,t=0,op=0,seg=0,ro=0,sl=prendi(),y=0,pas=0;NAVE.visible=true;su('fantasma',()=>{[110,131,165,196].forEach((f,i)=>nota(f,3.2,.03,i*.5,'sine',f*.98))});
 const meta_=o.meta||(()=>{for(let i=0;i<20;i++){const a=r()*TAU,q=lerp(150,230,r()),X=x+Math.cos(a)*q,Z=z+Math.sin(a)*q;if(largo(X,Z)&&toHd(X,Z)[0]>300)return[X,Z]}return[u.cx,u.cz]})();
 return nasce({id:'nave',get x(){return x},get z(){return z},passo(dt){t+=dt;const D=distB(x,z);let v=3.3;if(seg>=6){const a=Math.atan2(meta_[0]-x,meta_[1]-z)-h,e=Math.atan2(Math.sin(a),Math.cos(a));h+=clamp(e,-1,1)*dt*.16;v=D>75?1.2:4.6}else if(D<105&&t>4){seg+=dt;if(seg>=6)say('La nave ti aspetta: seguila','sos',4)}
   x+=Math.sin(h)*v*dt;z+=Math.cos(h)*v*dt;const arr=seg>=6&&Math.hypot(meta_[0]-x,meta_[1]-z)<22,fine=t>(seg>=6?120:42)||arr||D>260;op=clamp(op+(fine?-dt*.22:dt*.30),0,1);if(arr&&!m.rel&&D<130){m.rel={x:meta_[0],z:meta_[1]};u.relitto=m.rel;diario('nave seguita');G.di('fantasma',m.rel.x,m.rel.z);say('La nave svanisce: sotto di te c\'è un relitto','sos',5);SU.cassa()}
   y+=(acquaIn(sl,x,z)*.55-y)*Math.min(1,dt*1.2);NAVE.position.set(x,y-.35-(1-op)*2.2,z);e1.set(.022*Math.sin(time*.52),h,.055*Math.sin(time*.61)+.03,'YXZ');NAVE.quaternion.setFromEuler(e1);velM.uniforms.op.value=sstep(0,1,op);
   NAVE.children.forEach(c=>{if(c.isSprite)c.material.opacity=op*(.75+.25*Math.sin(time*2.3+c.position.x))*(c.userData.s<1?1:.85)});NAVE.children[1].material.color.setRGB(.10*op,.85*op*(.8+.2*Math.sin(time*3.1)),.42*op);
   if(D<13&&!pas){pas=1;m.buio=Math.max(m.buio,9);G.shake=.5;say('Le sei passato attraverso: gelo e buio','sos',4);diario('nave attraversata')}
   return!(fine&&op<=0)},via(){NAVE.visible=false;molla_(sl)}})}

/* ───────── Bestie: squali alla rete, gabbiani ladri, balena bianca ───────── */
const corno=()=>{corni++;horn();const m=ma();if(m)m.corT=time};
function squali(){const u=U,n=u.net,orche=u.k===2&&ma().r()<.35,P=[0,1,2].map(i=>{const p={m:corpo('pinna'),s:prendi(),a:i*TAU/3,r:26+i*4,y:0};if(typeof mosPinna==='function')try{p.pin=mosPinna(orche?'orca':'squalo');scene.add(p.pin.g)}catch(e){p.pin=null}return p});let t=0,via_=0,mor=0,c0=corni;const T_=11;say(`${orche?'Orche':'Squali'} attorno alla rete: suona il corno o tirala su!`,'male',3.8);SU.allarme();
 return nasce({id:'squali',passo(dt){t+=dt;if(!via_&&(corni>c0||n.s!==2)){via_=1;if(corni>c0)say('Gli squali se ne vanno','bene',2.2);diario('squali scacciati')}const cx=rtN.on?rtN.x:B.p.x-Math.sin(B.hd||0)*24,cz=rtN.on?rtN.z:B.p.z-Math.cos(B.hd||0)*24,k=sstep(0,3,t),r0=via_?70:lerp(17,5.5,sstep(2,T_,t));
   for(const p of P){const w=(via_?.35:.55+.55*sstep(3,T_,t));p.a+=w*dt*(1+.15*Math.sin(t*1.3+p.a));p.r+=(r0+2.5*Math.sin(t*.9+p.a*2)-p.r)*dt*(via_?.5:.8);const x=cx+Math.cos(p.a)*p.r,z=cz+Math.sin(p.a)*p.r,y=acquaIn(p.s,x,z);p.y+=(y-p.y)*Math.min(1,dt*9);p.m.position.set(x,p.y-.30-(1-k)*.9-(via_?Math.min(1,(t-(p.tv??=t))*.4):0),z);p.m.rotation.set(0,-p.a+Math.PI,.10*Math.sin(t*3+p.a),'YXZ');p.m.scale.setScalar(1.25);if(p.pin){p.pin.passo(dt,x,z,-p.a,k*(via_?Math.max(0,1-(t-p.tv)*.4):1),p.y);if(p.pin.b)p.m.visible=false}G.schiuma?.(x,z,.9,.35);if(distB(x,z)<70&&Math.random()<dt*22)emit(x+rnd(.2,-.2),p.y+.05,z+rnd(.2,-.2),rnd(1,-1),rnd(1.6,.5),rnd(1,-1),.6,1)}
   if(!via_&&t>T_&&!mor){mor=1;via_=1;const q=n.kg*.6;meno(q);u.persi+=q;n.giu=16;u.spese+=60;for(let i=0;i<60;i++)emit(cx+rnd(2,-2),waterAt(25)+.1,cz+rnd(2,-2),rnd(5,-5),rnd(7,2),rnd(5,-5),rnd(1.3,.6),i&1);say(`Rete strappata dagli squali: persi ${Math.round(q)} kg`,'male',3.6);diario('rete strappata',Math.round(q));vib([120,50,200]);su('strappo',()=>SU.urto(.5));tira()}
   return!(via_&&P.every(p=>p.tv&&t-p.tv>4))&&t<30},via(){for(const p of P){riponi('pinna',p.m);molla_(p.s);if(p.pin){p.pin.g.removeFromParent();p.pin.via?.()}}}})}
const ruba=kg=>{const u=U;kg=Math.min(kg,u.hold);if(kg<=0)return 0;for(const s in u.pe)u.pe[s]*=1-kg/u.hold;u.hold-=kg;u.vis=Math.min(u.vis,u.hold);u.persi+=kg;return kg};
function gabbiani(){let t=0,c0=corni,tot=0,via_=0;say('Gabbiani ladri sulle casse: suona il corno!','male',3.4);
 return nasce({id:'gabbiani',passo(dt){t+=dt;if(corni>c0&&!via_){via_=t;say(`Gabbiani scacciati, rubati ${Math.max(1,Math.round(tot))} kg`,'bene',2.4)}const a=!via_&&t<20;if(a&&t<5){GAB.t=Math.min(GAB.t,.12);for(const g of GU)if(g.st===2&&!g.mal&&g.p.distanceTo(B.p)>110){g.mal=1;const h=(B.hd||0)+Math.PI+rnd(.9,-.9),d=rnd(75,45);g.p.set(B.p.x+Math.sin(h)*d,B.p.y+rnd(20,9),B.p.z+Math.cos(h)*d);g.h=h+Math.PI;g.sp=13}}GAB.n=a?Math.round(mobile?9:16):Math.min(GAB.n,4);if(a){bordo(-1.6,1.5,-5.2);GAB.p.copy(v1);GAB.y=v1.y-.2;GAB.tuffi=1;GAB.r=5.5;if(t>4.5)tot+=ruba(dt*2.8);if((this.s=(this.s||0)-dt)<0){this.s=rnd(1.1,.3);SU.gabbiano()}}else GAB.r=13;if(t>=20&&!via_){via_=t;say(`I gabbiani hanno rubato ${Math.round(tot)} kg`,'',2.6)}return t<(via_||20)+2},via(){GAB.r=13;for(const g of GU)g.mal=0;diario('gabbiani',Math.round(tot))}})}
function balena(o={}){const m=ma(),r=m.r,h0=B.hd||0,s=r()<.5?1:-1,sl=prendi(),sl2=prendi();let be=null,M_=null;if(m.capo)try{be=BESTIE.capodoglio.crea({s:1.14,tin:'albino',lod:mobile?1:0});scene.add(be.g)}catch(e){be=null}if(!be)M_=corpo('balena');const g=be?be.g:M_;let x=B.p.x+Math.cos(h0)*s*21+Math.sin(h0)*44,z=B.p.z-Math.sin(h0)*s*21+Math.cos(h0)*44,h=h0,t=0,f=0,ft=0,y=-6,v=4,so=2.2,c0=corni,pi=0;say(`Balena bianca ${s>0?'a sinistra':'a dritta'}: non ti vuole qui, suona il corno`,'sos',4.6);su('ringhio',()=>{nota(58,2.4,.16,0,'sine',38);nota(116,2,.05,.3,'sine',74)},140);
 return nasce({id:'balena',gr:1,get x(){return x},get z(){return z},get f(){return f},passo(dt){t+=dt;ft+=dt;const D=distB(x,z),aB=Math.atan2(B.p.x-x,B.p.z-z),dA=(a)=>Math.atan2(Math.sin(a-h),Math.cos(a-h));let ty=-.62,tv=Math.max(2,B.spd*.85);
   if(f===0){h+=clamp(dA(h0),-1,1)*dt*.2;if(ft>5.5){f=1;ft=0}}else if(f===1){h+=clamp(dA(aB),-1,1)*dt*.55;tv=2.2;if(D<30)tv=.5;if(ft>4.2){f=2;ft=0;say('Carica! Corno, o vira di bordo','male',2.6);SU.allarme()}}else if(f===2){h+=clamp(dA(aB),-1,1)*dt*.38;tv=9.6;ty=-.75;if(ft>8){f=ft=0;f=3}}else{tv=5;ty=-9;h+=dt*.12*s}
   if(f<3&&corni-c0>=2){f=3;ft=0;diario('balena scacciata');say('La balena bianca si immerge e se ne va','bene',3)}
   v+=(tv-v)*Math.min(1,dt*.9);x+=Math.sin(h)*v*dt;z+=Math.cos(h)*v*dt;const w=acquaIn(sl,x,z),w2=acquaIn(sl2,x+Math.sin(h)*6,z+Math.cos(h)*6);y+=(w*.75+ty+(f<3?.28*Math.sin(t*.9):0)-y)*Math.min(1,dt*(f===3?.5:1.1));pi+=(clamp((w2-w)*.05,-.15,.15)+(f===3?.35:0)+.03*Math.sin(t*1.1)-pi)*Math.min(1,dt);
   g.position.set(x,y,z);e1.set(pi,h,.05*Math.sin(t*.7),'YXZ');g.quaternion.setFromEuler(e1);be?.passo?.(dt,{v,gira:0,su:0,bocca:f===2?.4:0,ira:f===2?1:.3,ferito:0,morto:0,aria:0});
   if(f<3&&t>2){G.schiuma?.(x+Math.sin(h)*5,z+Math.cos(h)*5,3.4,.5+.05*v);G.schiuma?.(x-Math.sin(h)*3,z-Math.cos(h)*3,3,.4);if(f===2)for(let i=0;i<lvN(8,6,4,2);i++)emit(x+Math.sin(h)*7.4+rnd(1.6,-1.6),w+.3,z+Math.cos(h)*7.4+rnd(1.6,-1.6),Math.sin(h)*v+rnd(3,-3),rnd(4.5,1.2),Math.cos(h)*v+rnd(3,-3),rnd(1.3,.5),i&1);
    if((so-=dt)<0){so=rnd(7,4.5);const bx=x+Math.sin(h)*7,bz=z+Math.cos(h)*7;for(let i=0;i<lvN(110,80,50,24);i++)emit(bx+rnd(.2,-.2),y+1.6+rnd(.4),bz+rnd(.2,-.2),Math.sin(h)*rnd(5,2)+rnd(.9,-.9),rnd(9.5,4),Math.cos(h)*rnd(5,2)+rnd(.9,-.9),rnd(2.6,1.1),i%6?0:1);su('soffio',()=>AC&&burst(A.wh,AC.currentTime,'bandpass',900,300,1.1,.5*sstep(120,20,D)))}}
   if(f===2&&D<17){const q=scafo(x+Math.sin(h)*7,z+Math.cos(h)*7);if(q<1.2){f=3;ft=0;const nx=Math.sin(h),nz=Math.cos(h);spingi(nx,nz,4.6);t1.set(0,0,1).applyQuaternion(B.q);B.w.addScaledVector(t1,-(t1.x*nz-t1.z*nx)*.42);G.shake=1;vib([200,60,200]);SU.urto(1.5);G.di('colpo',{dx:nx,dz:nz,a:3,on:0,hit:1},0,.6,.7);G.di('attacco','balena',1);diario('balena sperona');danno(15);const k=perdi(U.hold*.08,nx,nz);say('Speronati dalla balena bianca!','male',3);if(m.r()<.6)falla(1)}}
   return!(f===3&&ft>7)},via(){if(be){scene.remove(be.g);try{be.via()}catch(e){}}else riponi('balena',M_);molla_(sl);molla_(sl2)}})}
const COR=azione('corno',{testo:'Corno',sotto:'li spaventa',tasto:'KeyH',lettera:'H',sempre:0,quando:()=>vivo('squali')||vivo('gabbiani')||vivo('balena'),fai:corno});

/* ───────── Getta casse ───────── */
const pericolo=()=>{const m=ma();return!!m&&(m.falla||m.moff||m.elica||m.cel>.3||grave()||U.onda.on||U.hull<45||cur>.55)};
azione('getta',{testo:'Getta casse',sotto:()=>'−'+Math.round(U.hold*.25)+' kg',tasto:'KeyG',lettera:'G',quando:()=>U.hold>CAP()*.33&&pericolo(),fai(){const m=ma(),a=(B.hd||0)+Math.PI/2*(Math.random()<.5?1:-1),q=U.hold*.25/Math.max(.1,mol('perdi')),k=perdi(q,Math.sin(a),Math.cos(a));m.turbo=Math.max(m.turbo,6);diario('casse gettate',Math.round(k));SU.passo?.(1,.4);vib(40);say(`${Math.round(k)} kg a mare: barca più leggera`,'',2.4)}});

/* ───────── Regia ───────── */
const LISTA={tronco:{n:'Tronchi alla deriva',f:()=>getta_('tronco',2,16)},container:{n:'Container semisommerso',f:()=>getta_('container')},barile:{n:'Barili di nafta',f:()=>getta_('barile',1)},mina:{n:'Mine di guerra',f:()=>{const g=getta_('mina',U.k>1?4:3,40);if(g)say('Mine alla deriva: passa largo','male',3.4);return g}},reteF:{n:'Rete fantasma',f:()=>getta_('rete')},
 fulmine:{n:'Fulmine sulla barca',f:fulmine,ok:m=>cur>.32&&!m.buio&&!m.fuoco},tromba:{n:'Tromba marina',f:tromba},nebbia:{n:'Banco di nebbia',f:nebbia,ok:m=>!vivo('nebbia')&&m.cel<.2&&!grave()},nave:{n:'Nave fantasma',f:nave},gorgo:{n:'Gorgo',f:gorgo,ok:()=>!U.net.s},squali:{n:'Squali alla rete',f:squali,ok:()=>U.net.s===2&&U.net.kg>45&&!vivo('squali')},gabbiani:{n:'Gabbiani ladri',f:gabbiani,ok:m=>U.hold>70&&!U.net.s&&cur<.6&&!vivo('gabbiani')},balena:{n:'Balena bianca',f:balena},timone:{n:'Timone duro',f:()=>(duro(),1),ok:m=>m.timT<=0},guasto:{n:'Guasto a bordo',f:()=>(guasto(),1),ok:m=>!m.fuoco&&!m.moff&&!m.falla&&!m.elica},
 fronte:{n:'Fronte di burrasca',f:o=>nuovaCella(U,ma(),o)},falla:{n:'Falla',f:()=>(falla(1),1)},incendio:{n:'Incendio a bordo',f:()=>(incendio(),1)},motore:{n:'Motore in blocco',f:()=>{ma().mt=1.01;return 1}},elica:{n:'Elica bloccata',f:()=>{ma().elica=1;ma().lp=0;return 1}},strumenti:{n:'Strumenti spenti',f:()=>(oscura(14),1)},scoglio:{n:'Scogli affioranti',f:()=>getta_('scoglio',3,17)}};
function regia(u,m,dt){if(m.resp>0)m.resp-=dt;m.pro-=dt*mol('malus');if(m.pro>0||m.resp>0)return;const g=grave()||vivi.length>1,av=m.falla||m.fuoco||m.moff||m.elica;
 // una scelta pesata fra quello che puo' succedere adesso, mai due volte di fila la stessa cosa
 const L=[];let s=0;for(const k in PESI){let p=PESI[k][u.k];if(!p||k===m.ult||u.pic&&!/tronco|barile|nebbia|timone/.test(k))continue;const d=LISTA[k];if(PESI[k][3]&&(g||av||u.onda.on||m.nov||u.t<34))continue;if(m.nov&&!/tronco|barile|gabbiani|timone/.test(k))continue;if(d.ok&&!d.ok(m))continue;if(k==='squali')p*=2.2;if(k==='barile'&&m.turbo>0)continue;if(m.calma>0&&!REAZ.test(k))p*=.18;s+=p;L.push([k,p])}
 let q=m.r()*s,k=null;for(const[a,p]of L)if((q-=p)<=0){k=a;break}
 m.pro=RITMO[u.k]*lerp(.72,1.3,m.r())*(m.nov?1.8:1);if(!k)return;m.ult=k;m.calma=REAZ.test(k)?0:1;if(!LISTA[k].f())m.pro=Math.min(m.pro,5);else if(PESI[k][3])m.resp=6}

/* ───────── Pannello, radar, obiettivo, cartelli ───────── */
const PAN=mk2('div','hud gio');PAN.id='mal';$('azi').before(PAN);const RIGHE=[0,1,2,3].map(()=>{const r=mk2('div','malr'),n=mk2('span'),b=mk2('i'),u=mk2('u');b.append(u);r.append(n,b);r.hidden=true;PAN.append(r);return{r,n,u}});
const TER=mk2('s','malT');TER.append(mk2('u'));$('thr').append(TER);
function pannello(v){if(!v){for(const q of RIGHE)q.r.hidden=true;TER.classList.remove('on','caldo');return}}
let hT_=0;function mostra(u,m,dt){const l=lavoro(),b=AZE.b;if(AZE.on){const t=LAV[l]?.t,p=l==='fuoco'?1-(m.fuoco?.k||0):l==='falla'?1-Math.max(m.falla.k/.75*.7,m.falla.w):l==='corrente'?0:m.lp||0;b.style.setProperty('--p',clamp(p,0,1).toFixed(3));b.classList.toggle('ritmo',t==='ritmo');if(t==='ritmo'){const f=fase();b.style.setProperty('--f',(1.62-1.24*f).toFixed(3));b.classList.toggle('ora',buono())}}
 if((hT_-=dt)<0){hT_=.12;{const k=clamp(.55*m.cel+(grave()?.55:0)+(m.falla||m.fuoco?.35:0)+(u.onda.on?.4:0)+(u.hull<35?.25:0),0,1);if((k>.05||m.ten)&&(!G.att||G.att==='pompa')){SU.tensione?.(k);m.ten=k>.05}}const R=[],A=(n,k,c)=>R.push([n,k,c]);if(m.fuoco)A('Incendio',m.fuoco.k,2);if(m.falla)A('Acqua in sentina',m.falla.w,m.falla.w>.4?2:1);if(m.elica)A('Elica bloccata',1-(m.lp||0),1);if(m.moff)A('Motore in blocco',m.mt,2);if(m.timT>0)A('Timone duro',m.timT/22,1);if(m.buio>0)A('Strumenti spenti',Math.min(1,m.buio/20),1);if(m.turbo>8)A('Nafta buona',m.turbo/26,0);
 RIGHE.forEach((q,i)=>{const r=R[i];q.r.hidden=!r;if(r){tx(q.n,r[0]);q.u.style.transform=`scaleX(${clamp(r[1],0,1).toFixed(3)})`;q.r.className='malr'+(r[2]===2?' male':r[2]===0?' bene':'')}});
 TER.classList.toggle('on',m.mt>.5);TER.classList.toggle('caldo',m.mt>.82);TER.firstChild.style.setProperty('--t',(clamp(m.mt,0,1)*100).toFixed(1)+'%');}
 // cartelli sul mare: il pericolo piu' vicino, il bottino, la nave o il relitto
 let p=null,g=null;const buio=m.buio>0,vis=lerp(170,75,m.neb);for(const o of oggi_){if(o.tipo==='barile'){if(o.D<210&&(!g||o.D<g.D))g=o}else if(o.D<(o.tipo==='mina'?Math.min(vis,125):vis)&&(!p||o.D<p.D))p=o}
 const gr=vivi.find(v=>v.gr&&v.x!==undefined&&!(v.id==='balena'&&v.f>2));if(gr&&gr.id!=='fulmine'){const D=distB(gr.x,gr.z);segnaX('mkMalR','#ff8a70',gr.x,gr.id==='tromba'?14:4,gr.z,buio?'':({tromba:'Tromba marina ',gorgo:'Gorgo ',balena:'Balena bianca '})[gr.id]+met(D))}else segnaX('mkMalR','#ff8a70',p?.x||0,(p?.y||0)+2.6,p?.z||0,p&&!buio?`${p.q.n} ${met(p.D)}`:'');
 segnaX('mkMalG','#ffd76a',g?.x||0,(g?.y||0)+2.2,g?.z||0,g&&!buio?`${g.q.n} ${met(g.D)}`:'');
 const n=vivi.find(v=>v.id==='nave');{const R_=m.rel&&!u.siti?m.rel:null;segnaX('mkMalV','#8dffc4',R_?R_.x:n?n.x:0,R_?4:16,R_?R_.z:n?n.z:0,buio?'':R_&&distB(m.rel.x,m.rel.z)<420?'Relitto '+met(distB(m.rel.x,m.rel.z)):n&&distB(n.x,n.z)<150?'Nave senza nome':'')}}
const spegniCartelli=()=>{for(const k of['mkMalR','mkMalG','mkMalV'])segnaX(k,'#fff',0,0,0,'')};
G.radar.push((punto,g,pr,k,c,r)=>{const m=ma();if(!m)return;
 for(const q of m.celle){const[a,b]=pr(q.x,q.z),R=q.R*k,d=Math.hypot(a-c,b-c);if(d<r+R){const G_=g.createRadialGradient(a,b,0,a,b,R*1.08);const o=.85*q.k*(.82+.18*Math.sin(time*3+q.se*9));G_.addColorStop(0,`rgba(235,60,40,${o})`);G_.addColorStop(.38,`rgba(240,150,40,${o*.9})`);G_.addColorStop(.68,`rgba(225,215,70,${o*.65})`);G_.addColorStop(.9,`rgba(90,190,90,${o*.4})`);G_.addColorStop(1,'rgba(90,190,90,0)');g.fillStyle=G_;g.beginPath();g.arc(a,b,R*1.08,0,6.3);g.fill();g.strokeStyle=`rgba(255,255,255,${.5*q.k})`;g.lineWidth=2;const v=Math.hypot(q.vx,q.vz)||1,[e,f]=pr(q.x+q.vx/v*q.R*.8,q.z+q.vz/v*q.R*.8);g.beginPath();g.moveTo(a,b);g.lineTo(e,f);g.stroke()}else punto(q.x,q.z,`rgba(240,150,40,${q.k})`,()=>{})}
 for(const o of oggi_){if(o.tipo==='mina'&&liv('rad')<2&&o.D>70)continue;const[a,b]=pr(o.x,o.z);if(Math.hypot(a-c,b-c)<r-4){g.fillStyle=o.tipo==='barile'?'#ffd76a':o.tipo==='mina'?'#ff5a3c':'#cfe6de';g.beginPath();o.tipo==='mina'?(g.moveTo(a,b-7),g.lineTo(a+6,b+5),g.lineTo(a-6,b+5)):g.arc(a,b,o.tipo==='container'||o.tipo==='scoglio'?5:3.5,0,6.3);g.fill()}}
 for(const v of vivi){if(v.x===undefined||v.id==='nave')continue;const[a,b]=pr(v.x,v.z);if(Math.hypot(a-c,b-c)<r-6){g.strokeStyle='#ff5a3c';g.lineWidth=3.5;g.beginPath();if(v.id==='balena')g.arc(a,b,7,0,6.3);else for(let i=0;i<26;i++){const q=i*.42+time*3*(v.id==='gorgo'?1:1.6),R=1.5+i*.42;i?g.lineTo(a+Math.cos(q)*R,b+Math.sin(q)*R):g.moveTo(a,b)}g.stroke()}else punto(v.x,v.z,'#ff5a3c',()=>{})}});
/* carta nautica: macchia del fronte col verso in cui va, spirale per tromba e gorgo, croce per la nave o il relitto */
(G.segni??=[]).push(c=>{const m=c.u?.ma;if(!m||c.u.fine>1)return;const{g,pW,k,pal,N}=c,ro=pal.rosso,spi=(x,y,R,v,n=2.6)=>{const f=l=>{g.beginPath();for(let i=0;i<=90;i++){const a=i/90*n*TAU+time*v,q=R*i/90;i?g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q):g.moveTo(x,y)}g.stroke()};c.ink(pal.carta,5,.8);f();c.ink(ro,2.4);f();g.globalAlpha=1};
 if(m.buio<=0)for(const q of m.celle){const[x,y]=pW(q.x,q.z),R=Math.max(12,q.R*k);if(!c.vis(x,y,R+30))continue;const e=q.k;g.save();for(const[f,a,col]of[[1,.16,N?'#ffb070':'#5f7f3a'],[.74,.22,N?'#ff8a50':'#c98a00'],[.44,.34,ro]]){g.fillStyle=col;g.globalAlpha=a*e;c.cer(x,y,R*f);g.fill()}
  c.ink(ro,1.5,.9*e,[5,4]);c.cer(x,y,R);g.stroke();g.setLineDash([]);c.cer(x,y,R*.96);g.clip();c.ink(ro,1.3,.42*e);g.beginPath();for(let i=-R*1.5;i<R*1.5;i+=9){g.moveTo(x+i,y-R);g.lineTo(x+i-R*.7,y+R)}g.stroke();g.restore();
  const v=Math.hypot(q.vx,q.vz)||1,[a,b]=pW(q.x+q.vx/v*40,q.z+q.vz/v*40),l=Math.hypot(a-x,b-y)||1,dx=(a-x)/l,dy=(b-y)/l,L=R+Math.max(16,v*30*k),h=9;c.linea([[x+dx*R*.55,y+dy*R*.55],[x+dx*L,y+dy*L]],ro,2.6,.95);g.fillStyle=ro;g.beginPath();g.moveTo(x+dx*(L+h),y+dy*(L+h));g.lineTo(x+dx*L-dy*h*.6,y+dy*L+dx*h*.6);g.lineTo(x+dx*L+dy*h*.6,y+dy*L-dx*h*.6);g.fill();c.sim(x,y,Math.min(R*.5,20));c.et('Burrasca',x,y,R*.55+4,{s:14,b:1,c:ro})}
 for(const v of vivi)if(v.x!==undefined&&(v.id==='tromba'||v.id==='gorgo'||v.id==='balena'&&v.f<3)){const[x,y]=pW(v.x,v.z),t=v.id==='tromba',R=t?14:v.id==='gorgo'?Math.max(14,62*k):8;if(!c.vis(x,y,R))continue;if(v.id==='balena'){g.fillStyle=pal.carta;c.cer(x,y,R);g.fill();c.ink(ro,2.4);c.cer(x,y,R);g.stroke()}else spi(x,y,R,t?-4:-1.2,t?2.4:3.2);c.sim(x,y,R);c.et(t?'Tromba marina':v.id==='gorgo'?'Gorgo':'Balena bianca',x,y,R+4,{s:14,b:1,c:ro})}
 if(m.rel){const[x,y]=pW(m.rel.x,m.rel.z);if(c.vis(x,y,10)&&!c.u.siti?.some(q=>Math.hypot(q.x-m.rel.x,q.z-m.rel.z)<30)){const e=N?'#8fe6ea':'#0d5a78';c.ink(e,2);g.beginPath();g.moveTo(x-9,y);g.lineTo(x+9,y);for(const d of[-4,0,4]){g.moveTo(x+d,y-5);g.lineTo(x+d,y+5)}g.stroke();c.sim(x,y,11);c.et('Relitto',x,y,13,{s:13.5,b:1,c:e})}}});
G.mete.push(u=>{const m=u.ma;if(!m||u.fine)return'';const l=lavoro(),x=mobile?'':' (X)';if(l==='corrente')return'Stacca la corrente prima del fulmine'+x;if(l==='fuoco')return'Spegni l\'incendio: tieni premuto'+x;if(l==='elica')return'Taglia la rete dall\'elica: tieni premuto'+x;if(l==='falla')return'Pompa a tempo finché la falla è chiusa'+x;if(l==='motore')return m.mt>.72?'Motore troppo caldo: aspetta che si raffreddi':'Riavvia il motore: tieni premuto'+x;
 if(m.timT>0)return'Timone duro: rallenta sotto i 5 nodi';if(vivo('tromba')){const v=vivi.find(q=>q.id==='tromba');if(distB(v.x,v.z)<150)return'Allontanati dalla tromba marina, di traverso'}if(vivo('gorgo')){const v=vivi.find(q=>q.id==='gorgo');if(distB(v.x,v.z)<95)return'Avanti tutta verso il bordo del gorgo'}if(vivo('squali'))return'Suona il corno o tira su la rete';if(vivo('balena'))return'Suona due volte il corno, la balena bianca se ne va';if(m.cald)return'Togli un po\' di gas, il motore scotta';if(m.dentro)return'Prua al mare: esci dal fronte';if(m.nebV>.5&&!u.net.s)return'Nebbia: piano, e occhio agli scogli';return''});

/* ───────── Un fotogramma ───────── */
function passo(dt){const u=U,m=ma();if(!m){if(vivi.length||oggi_.length||mTrovato){pulisci();spegniCartelli()}return}if(dt<=0)return;dt=Math.min(dt,.06);mTrovato=1;
 if(u.fine>1){if(m.chiuso)return;m.chiuso=1;const mi=m;for(const v of [...vivi])muore(v);for(const g of [...oggi_])togli(g);m.celle.length=0;m.falla=m.fuoco=null;m.moff=m.elica=0;m.buio=m.elmo=m.nebV=m.neb=m.cel=0;if(G.att==='pompa')G.att='';avarie(u,m,dt);pannello(0);zitto();spegniCartelli();for(const x of gfx())x.visible=false;return}
 const libero=!G.att||G.att==='pompa',apre=libero&&!u.fine&&u.dP>235&&!(u.rie>.30)&&!G.pause;m.t+=dt;if(libero)for(let i=m.poi.length-1;i>=0;i--)if((m.poi[i][0]-=dt)<0)m.poi.splice(i,1)[0][1]();
 celleStep(u,m,dt,apre);if(apre)regia(u,m,dt);else m.pro=Math.max(m.pro,2.5);
 for(const v of [...vivi])if(!libero&&(v.gr||v.id==='gabbiani'||v.id==='squali')||!v.passo(dt))muore(v);
 if(grave())u.onda.t=Math.max(u.onda.t,3.5);
 oggStep(u,m,dt);avarie(u,m,dt);
 // nebbia: accorcia la vista ovunque
 m.neb+=(m.nebV-m.neb)*Math.min(1,dt*2);const f=Math.max(m.neb,m.cel*.30*(1-(u.rie||0)));if(f>.002){uFog.value=lerp(uFog.value,.0135,f*f*(1.6-.6*f));scene.fog.density=uFog.value}GR.neb.visible=m.neb>.01;nebM.uniforms.k.value=sstep(0,.9,m.neb)*.97;
 // fronti: volumi
 const np=[16,14,12,10,8,6,5,5,4][lv]||8;GR.cel.forEach((q,i)=>{const c=m.celle[i];if(!c){q.visible=false;return}const D=Math.hypot(c.x-camera.position.x,c.z-camera.position.z),k=c.k*sstep(c.R*.98,c.R*1.42,D)*(1-m.neb*.8);q.visible=k>.01;if(!q.visible)return;q.position.set(c.x,0,c.z);q.scale.set(c.R,TETTO,c.R);const U_=q.material.uniforms;U_.ce.value.set(c.x,c.z,c.R,k);U_.la.value.set(c.la.x,c.la.y,c.la.z,c.fl);U_.se.value=c.se;U_.np.value=np});
 mostra(u,m,dt)}
G.ogni.push(passo);
G.su('danno',x=>{const m=ma();if(!m||U.fine)return;m.botta=x;if(x>=9&&!m.falla&&!m.fuoco&&m.r()<(x-6)*.040*(1-.15*liv('sca')))m.poi.push([.6,()=>!U.fine&&falla()])});
for(const e of['libero','porto'])G.su(e,()=>{pulisci();if(GR)spegniCartelli()});
const via=(id,o)=>{const d=LISTA[id];if(!d||!ma())return null;return d.f(o)};
const M_={lista:LISTA,DIF,get attivi(){const m=ma();return m?[...vivi.map(v=>v.id),...['falla','fuoco','elica'].filter(k=>m[k]),...(m.moff?['motore']:[]),...(m.celle.length?['fronte']:[])]:[]},via,avaria:via,corno,lavoro,buono,batti,tieni:v=>{tenuto=v?1:0},impegno:()=>grave()||!!lavoro()||vivo('squali'),ma,kit:{palo,telo,fbm,mesc,prendi,molla:molla_,acquaIn,largo,scafo},oggetti:oggi_,vivi,boato,falla,incendio,duro,scintille,saetta,metti:metti_,dif};
G.dev={...G.dev,MALUS:M_,malGR:()=>GR,malT:()=>TPREP,malNave:()=>NAVE??=naveF()};
return M_})();
