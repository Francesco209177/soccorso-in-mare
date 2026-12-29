/* ───────── Porto e costa: geometria e luce cotte in porto.json (src/porto_crea.py), materiali fotografici in mat_c/mat_n.webp (src/porto_tex.py), alberi in alb_c/alb_n.webp (src/verde.py) ───────── */
// direzione verso il largo: il vento soffia da terra, quindi rientrando si ha il mare di prua
const seaA=.15,seaD=new T.Vector2(Math.cos(seaA),Math.sin(seaA)),HB=(X,Z,y=0)=>V3(X*seaD.y+Z*seaD.x,y,-X*seaD.x+Z*seaD.y),toH=(x,z)=>[x*seaD.y-z*seaD.x,x*seaD.x+z*seaD.y];
const land=G.land=new T.Group();land.visible=false;land.rotation.y=Math.atan2(seaD.x,seaD.y);scene.add(land);
let sd=11;const rs=(a=1,b=0)=>{sd=(sd*16807)%2147483647;return b+(a-b)*sd/2147483647};
/* Ombra del sole su case, moli e alberi: una sola mappa, rifatta quando il sole si sposta */
const SH=mobile?1024:2048,shSole=new T.WebGLRenderTarget(SH,SH,{format:T.RedFormat,type:T.UnsignedByteType,minFilter:T.NearestFilter,magFilter:T.NearestFilter,generateMipmaps:false});
{const d=shSole.depthTexture=new T.DepthTexture(SH,SH,T.UnsignedIntType);d.compareFunction=T.LessEqualCompare;d.minFilter=d.magFilter=T.LinearFilter}
const uTM={value:null},uTC={value:null},uTN={value:null},uSS={value:null},uSM={value:new T.Matrix4()},uSO={value:0};
// la mappa d'ombra esiste (vuota) fin dall'inizio: con un campionatore d'ombra scollegato la scheda grafica salta il disegno di tutto il porto
R.setRenderTarget(shSole);R.clear();R.setRenderTarget(null);uSS.value=shSole.depthTexture;
const LUCE=`uniform highp sampler2DShadow sS;uniform mat4 sM;uniform float sO,clipY,mirH,town;
float sole(vec3 p,vec3 n,float ao){float b0=smoothstep(.05,.7,ao+.12);if(sO<.5)return b0;vec3 c=(sM*vec4(p+n*.14,1.)).xyz;vec2 e=abs(c.xy-.5);float b=smoothstep(.5,.47,max(e.x,e.y))*step(c.z,1.);if(b<=0.)return b0;
 float r=0.,a=6.2832*fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
#if LEG>0
r=4.*textureLod(sS,c,0.);
#else
for(int i=0;i<4;i++){a+=1.5708;r+=textureLod(sS,vec3(c.xy+vec2(cos(a),sin(a))*${(.95/SH).toFixed(6)},c.z),0.);}
#endif

 return mix(b0,r*.25*smoothstep(0.,.22,ao+.08),b);}
const vec3 cLam=vec3(1.,.70,.40);
`;
const VELO=`
/* nuvole basse impigliate ai monti: quanto copre un punto w (mondo). Alla Costa del Corvo scendono sui crinali col maltempo, a Skarvoy stanno a mezza parete */
float velo(vec3 w){
#if MONDO==0
 float y=w.y+90.*(texture(fT,w.xz*.0013+time*.0007).g-.5)+40.*(texture(fT,w.xz*.0047-time*.0011).g-.5);return smoothstep(108.,205.,y)*(.06+.86*smoothstep(.12,.85,storm));
#elif MONDO==1
 float a=texture(fT,w.xz*.00062+time*.0006).g,b=texture(fT,w.xz*.0024-time*.0009).g,y=w.y+90.*(b-.5);return smoothstep(170.,250.,y)*smoothstep(470.,330.,y)*smoothstep(.40,.66,a*.65+b*.35)*(.62+.30*storm);
#else
 return 0.;
#endif
}
`;
/* K: strato del materiale; 240 vetro con stanza dietro, 241 luce, 242 terreno, 243 monti lontani, 244 vernice liscia, 245 fasciame verniciato, 246 lucido, 247 vetro di bordo */
const LANDF=`precision mediump sampler2DArray;in vec3 P,W,L;centroid in vec3 N,LN,C,A;in vec2 U;flat in float K;out vec4 o;uniform sampler2DArray tC,tN;uniform sampler2D wT,fT;uniform vec3 cam;uniform float fogK,em,vic;uniform vec2 hs;uniform vec4 kN;
#if MONDO==1
uniform sampler2D tM; // carta dei monti: sopra forma e orizzonte verso il sole, sotto neve, cavita', tinta
/* neve posata: s quanta (0-1), con il bordo mangiato dal rilievo della foto; cambia colore, forma e ruvidita' */
float nevica(float s,vec4 mac,float hg){return smoothstep(.40,.62,s+(mac.r-.5)*.42+(mac.g-.5)*.22+(hg-.5)*.24);}
#endif
const vec3 PAL[16]=vec3[16](vec3(.896,.823,.672),vec3(.880,.863,.807),vec3(.624,.565,.456),vec3(.485,.509,.479),vec3(.839,.584,.456),vec3(.863,.694,.352),vec3(.694,.397,.102),vec3(.456,.098,.050),vec3(.270,.044,.030),vec3(.397,.474,.296),vec3(.153,.254,.150),vec3(.159,.195,.202),vec3(.397,.141,.045),vec3(.485,.597,.631),vec3(.254,.171,.098),vec3(.091,.087,.076));
`+LUCE+VELO+campoGL+`
#if LEG>0
in vec4 vFg;uniform sampler2D cieT;
#define SU texelFetch(cieT,ivec2(1,0),0).rgb
#define OR(v) (cFog*.97+cSun*.025)
#else
#define SU sky(vec3(0,1,0),7.)
#define OR(v) fogC(normalize(v))
#endif
vec3 rilievo(vec3 n,vec2 u,vec3 t){vec3 a=cross(dFdy(W),n),b=cross(n,dFdx(W));vec2 p=dFdx(u),q=dFdy(u);vec3 X=a*p.x+b*q.x,Y=a*p.y+b*q.y;float k=inversesqrt(max(max(dot(X,X),dot(Y,Y)),1e-20));return normalize((X*t.x+Y*t.y)*k*(clipY>-50.?-1.:1.)+n*t.z);}
float h1(float x){return fract(sin(x*127.1)*43758.5453);}
void main(){if(L.y<clipY)discard;bool gi=clipY>-50.;vec3 ln=normalize(LN),n=normalize(N),V=cam-P;if(gi)V.y=-V.y;float d=length(V);V/=d;float ao=max(A.x,0.),gl=max(A.y,0.);gl*=gl/(gl+.25);float X=A.z,wet=rain*.75,ru=.8;gl=1.7*gl/(gl+1.2);if(dot(n,V)<0.&&K!=242.){n=-n;ln=-ln;}
 
#if LEG>0
vec3 al=C,e=vec3(0),fg=vFg.rgb;float fk=vFg.a,spk=1.;
#else
vec3 al=C,e=vec3(0),fg=fogC(-V);float fk=1.-exp(-pow(d*fogK,1.15)),spk=1.;
#endif

 if(K==241.){float tr=h1(floor(L.x*.8)+floor(L.y*2.));o=vec4(mix(C*town*em*(tr>.90?9.-3.5*step(.80,h1(floor(time*13.)+tr*50.)):9.)+C*.05,fg,1.-exp(-pow(d*fogK*.7,1.15))),1.);return;}
 float ver=1.-smoothstep(.4,.8,abs(ln.y)),lat=abs(ln.x)>abs(ln.z)?L.z:L.x;vec4 mac=texture(wT,abs(ln.y)>.7?L.xz*.047:vec2(lat*.047,L.y*.06));
 if(K==240.){ // finestra: telaio, tende, stanza scavata dietro il vetro, riflesso del cielo
  float ty=floor(U.x*.5+.02),id=floor(X*255.+.5);vec2 u=clamp(vec2(U.x-ty*2.,U.y),0.,1.);vec3 lx=dFdx(L),ly=dFdy(L);vec2 ux=dFdx(U),uy=dFdy(U);float D=ux.x*uy.y-ux.y*uy.x;D=abs(D)<1e-9?1e-9:D;vec3 du=(lx*uy.y-ly*ux.y)/D,dv=(ly*ux.x-lx*uy.x)/D;vec2 sz=clamp(vec2(length(du),length(dv)),vec2(.3),vec2(6.));
  float h=h1(id+1.3),h2=h1(id*1.7+4.1),h3=h1(id*2.3+9.7),px=max(fwidth(U.x)*sz.x,fwidth(U.y)*sz.y),on=ty<.5?step(h1(id*3.1+floor(time*.0062+h2*9.)),.46):ty<1.5?step(h,.8):1.;
  vec3 Vl=vec3(V.x*hs.y-V.z*hs.x,V.y,V.x*hs.x+V.z*hs.y);if(vic>.5)Vl=ln;vec3 tx=normalize(cross(vec3(0,1,0),ln)),r=vec3(-dot(Vl,tx),-Vl.y,max(dot(Vl,ln),.06));
  vec2 q=u*sz;float wd=ty<.5?.055:.045,fr=min(min(q.x,sz.x-q.x),min(q.y,sz.y-q.y))-wd;if(ty<.5){fr=min(fr,abs(q.x-sz.x*.5)-wd*.8);if(sz.y>1.05)fr=min(fr,abs(q.y-sz.y*(h3<.5?.68:.64))-wd*.45);if(h3>=.5&&sz.y>1.05)fr=min(fr,abs(q.y-sz.y*.33)-wd*.45);}else fr=min(fr,abs(fract(u.x*3.)-.5)*sz.x/3.-.02);
  float te=1.-smoothstep(-px*.5,px*.5+.002,fr);te=mix(te,ty<.5?.30:.16,smoothstep(.05,.22,px));
  float dep=ty<.5?3.4:4.6,sp=ty<.5?1.1:1.6,su=ty<.5?.75:.35,gi2=ty<.5?.95:.4;vec3 lo=vec3(-sp,-gi2,0.),hi=vec3(sz.x+sp,sz.y+su,dep),p0=vec3(q,0.);
  vec3 rc=vec3(.3),st=vec3(0),k=vec3(0),lc=mix(vec3(1.,.70,.38),mix(vec3(1.,.80,.55),vec3(.90,.92,1.),step(.86,h3)),step(.55,h3));float tn=0.;
  if(LEG<1||LEG<2&&px<.10){
  vec3 tt=(mix(lo,hi,step(0.,r))-p0)/(r+vec3(1e-5)*(step(0.,r)*2.-1.));float t=min(tt.x,min(tt.y,tt.z));k=p0+r*t;vec3 pa=mix(vec3(.62,.52,.40),mix(vec3(.60,.42,.30),vec3(.42,.52,.52),step(.6,h2)),step(.35,h2));
  vec3 lam=vec3(sz.x*.5+(h3-.5)*sp,hi.y-.45,dep*(.45+.3*h2));float dl=length(k-lam);rc=pa;
  if(t==tt.y)rc=r.y>0.?vec3(.72,.68,.6):vec3(.26,.16,.09)*(.7+.5*step(.5,fract(k.x*3.1)));
  else if(t==tt.z){vec2 b=vec2(k.x,k.y-lo.y);if(ty<.5){float qx=abs(b.x-sz.x*(.2+.6*h3)),qy=abs(b.y-1.75);rc=mix(rc,vec3(.16,.10,.06),step(qx,.38)*step(qy,.29));rc=mix(rc,vec3(.35,.42,.40)*(.6+h2),step(qx,.32)*step(qy,.23));rc=mix(rc,vec3(.12,.07,.045),step(b.y,1.)*step(abs(b.x-sz.x*(1.-h3)-.3),.75));}
   else{float sh=mix(.30,.56,h3),cw=mix(.13,.36,h2),s=floor(b.y/sh),c=floor(b.x/cw+s*3.3);rc=mix(vec3(.18,.11,.07),mix(vec3(.50,.38,.26),.12+.75*vec3(h1(c+s*7.+id),h1(c*1.7+s*3.+id),h1(c*2.9+s+id))*vec3(1.,.8,.6),.42)*(.55+.6*h1(c*3.1+s*2.+id)),step(.09,fract(b.y/sh))*step(.12,fract(b.x/cw+s*3.3))*step(b.y,2.3));}}
  float vl=1./(1.+.42*dl*dl)+.16;st=rc*lc*vl*(ty<.5?1.:1.35);st+=lc*smoothstep(.16,.10,length((k-lam).xz))*0.;
  {vec3 qv=lam-p0;float s=max(dot(qv,normalize(r)),0.);float g=length(qv-normalize(r)*s);st+=lc*(1.6*smoothstep(.17,.13,g)+.10/(1.+22.*g*g))*step(s,t*length(r));}
  if(ty<.5){float c=.12+.26*h2,f=.5+.5*sin(q.x*46.+3.*sin(q.y*2.+id));tn=smoothstep(c+.03,c,min(u.x,1.-u.x));if(h3>.72)tn=max(tn,smoothstep(.02,.0,.55-u.y)*.0+step(.62-.4*h2,u.y)*.9);st=mix(st,lc*vec3(.62,.54,.42)*(.42+.4*f)*(.7+.5*u.y),tn*.88);}
  if(ty>1.5){vec2 g=u*vec2(5.,9.);vec3 v=vec3(h1(floor(g.x)+floor(g.y)*9.),h1(floor(g.x)*3.+floor(g.y)*5.),h1(floor(g.y)*7.+floor(g.x)));st=(v*v*vec3(1.6,.9,.8)+.05)*step(.06,fract(g.x))*step(.05,fract(g.y));}
  }
  vec3 mst=lc*(ty<.5?vec3(.20,.17,.13):vec3(.34,.29,.23));st=mix(st,mst,LEG>1?1.:LEG>0?smoothstep(.05,.10,px):smoothstep(.12,.45,px));
  e=st*vec3(1.42,1.08,.72)*on*town*(ty<.5?.55+1.65*h1(id*5.3+2.):1.3);vec3 cu=SU;al=mix(rc*.10*(.3+.7*exp(-k.z*.8)),vec3(.52,.47,.40)*.5,tn*.8);al=mix(al,vec3(.05),LEG>1?1.:LEG>0?smoothstep(.05,.10,px):smoothstep(.12,.45,px));
  vec3 gn=normalize(n+(vec3(h2,h3,h)-.5)*.045),Rf=reflect(-V,gn);float F=.045+.80*pow(1.-max(dot(gn,V),0.),4.);float ss=sole(W,n,ao);vec3 rf=Rf.y>0.?sky(normalize(Rf),2.):mix(fogC(Rf),cWat*cAmb*1.2+cFog*.1,smoothstep(0.,-.2,Rf.y));rf+=cSun*(1.-storm)*(1.-.9*rain)*pow(max(dot(Rf,sunDir),0.),240.)*6.*ss;
  vec3 col=al*(cu*(.5+.4*n.y)*ao+cSun*max(dot(n,sunDir),0.)*.33*(1.1-.88*storm)*ss*.6)+e+rf*F*mix(1.,ao,.5);
  vec3 fa=C*(.75+.35*mac.r);vec3 fc=fa*(cu*(.52+.48*n.y)*ao+OR(vec3(n.x,0.,n.z)+1e-4)*.28*ao+cSun*max(dot(n,sunDir),0.)*.33*(1.1-.88*storm)*ss+cLam*gl*town*.85);
  o=vec4(mix(mix(col,fc,te),fg,fk),1.);return;}

#if MONDO==1
 float omb=1.;
 if(K==242.||K==243.){ // montagne del Nord: forma e neve dalla carta (2 m per punto), granito fotografato a tre scale, neve sulle cenge
  vec2 q=U*8.,mu=clamp((q-vec2(-2048.,-1748.))/vec2(4096.,2048.),vec2(.0005,.0008),vec2(.9995,.9992));vec4 f=texture(tM,vec2(mu.x,mu.y*.5)),g=texture(tM,vec2(mu.x,mu.y*.5+.5));float vi=smoothstep(520.,40.,d),lo=K==243.?1.:0.;
  vec3 h=vec3(f.r*2.-1.,0.,f.g*2.-1.);h.y=sqrt(max(1.-dot(h.xz,h.xz),.04));float rip=1.-h.y;
  float vx=smoothstep(-.12,.12,abs(h.x)-abs(h.z));vec2 ua=vec2(q.x,L.y*1.15),ub=vec2(q.y,L.y*1.15),uc=q;float pw=smoothstep(.70,.86,h.y);
  #define TRI(t,s,k) mix(mix(texture(t,vec3(ua*s,k)),texture(t,vec3(ub*s+.37,k)),vx),texture(t,vec3(uc*s+.71,k)),pw)
  vec4 c1=TRI(tC,.0105,13.),n1=TRI(tN,.0105,13.),c2=TRI(tC,.047,12.),n2=TRI(tN,.047,12.);vec4 z=texture(fT,q*.0032),y=texture(fT,q*.021);
  vec2 dn=((n1.xy*2.-1.)*1.25+(n2.xy*2.-1.)*.85*smoothstep(1500.,240.,d))*(1.-.35*lo);
  vec3 c3=vec3(.5);
#if LEG<1
  if(d<260.){vec4 n3=TRI(tN,.29,12.);c3=TRI(tC,.29,12.).rgb;float k3=smoothstep(260.,60.,d);dn+=(n3.xy*2.-1.)*k3;c3=mix(vec3(.5),c3,k3);}
#endif
  // il rilievo della foto si piega sulla parete: x lungo la parete, y in alto
  vec3 ta=normalize(mix(vec3(1.,0.,0.),vec3(0.,0.,1.),step(.5,vx))),na=normalize(h+(ta*dn.x+mix(vec3(0,1,0),vec3(0.,0.,-1.),pw)*dn.y)*mix(.85,.40,pw));
  float gra=dot(c1.rgb,vec3(.8))*dot(c2.rgb,vec3(1.1))*dot(c3,vec3(.66)),col_=texture(wT,vec2((vx>.5?q.y:q.x)*.012,L.y*.0035)).a;
  vec3 ro=vec3(.128,.124,.122)*(.35+1.05*gra)*mix(vec3(.86,.90,1.02),vec3(1.12,1.02,.90),g.b)*(1.-.42*smoothstep(.45,.85,col_)*rip*1.6);
  // neve: quella della carta, piu' la spolverata sulle cenge; sulla roccia bassa ed esposta se ne va
  float bas=smoothstep(95.,5.,L.y),gr=g.r*1.6,ce=na.y-.30*(1.-rip)-.36+n1.b*.42*(1.-pw);float s=gr*.95+ce*1.15+(z.g-.5)*.55+(y.g-.5)*.34+(y.r-.5)*.16-bas*.10-smoothstep(3.6,1.2,L.y)*2.*(1.-smoothstep(.10,.45,gr));
  float sn=smoothstep(.40,.66,s),ve=smoothstep(.80,.93,h.y)*smoothstep(.30,.60,z.r*.5+y.g*.5+.12*(1.-gr))*smoothstep(150.,20.,L.y)*(1.-lo);
  vec3 er=mix(texture(tC,vec3(q*.21,15.)).rgb*vec3(.42,.34,.20),texture(tC,vec3(q*.33,16.)).rgb*vec3(.26,.17,.13),smoothstep(.42,.62,y.b));ro=mix(ro,er*(.6+.8*y.r),ve*(1.-smoothstep(.1,.35,rip))*step(1.5,L.y));
  vec3 nc=vec3(.80,.825,.86);vec3 nn=normalize(mix(h,na,.16));
#if LEG<1
  if(d<150.&&sn>.01){float kn=smoothstep(150.,30.,d);nc*=mix(vec3(1.),texture(tC,vec3(q*.21,27.)).rgb*1.25,kn);vec2 nm=texture(tN,vec3(q*.21,27.)).xy*2.-1.,no=texture(tN,vec3(mat2(.37,.93,-.93,.37)*q*.083,27.)).yx*2.-1.;float ve2=texture(fT,q*.052+.3).g;nn=normalize(nn+vec3(nm.x+no.x*1.3,0.,-nm.y-no.y*1.3)*mix(.10,.34,smoothstep(.35,.65,ve2))*kn);}
#endif
  al=mix(ro,nc,sn);vec3 nl_=normalize(mix(na,nn,smoothstep(.2,.9,sn)));n=vec3(nl_.x*hs.y+nl_.z*hs.x,nl_.y,-nl_.x*hs.x+nl_.z*hs.y);ln=vec3(h.x*hs.y+h.z*hs.x,h.y,-h.x*hs.x+h.z*hs.y);
  float el=asin(clamp(sunDir.y,0.,1.)),hz=f.b*1.5708;omb=smoothstep(-.018,.030,el-hz);ao=mix(ao,1.,lo)*mix(.35,1.,smoothstep(.10,.85,g.g));ru=mix(.80,.93,sn);wet*=.25;spk=.35+.25*sn;
  // l'aria sottile: in alto la foschia e' piu' rada
  fk*=1.-.45*smoothstep(40.,520.,L.y);if(L.y<1.7&&K==242.){float wl=smoothstep(1.7,.2,L.y+(y.r-.5)*.8)*(1.-sn);al*=1.-.55*wl;ru=mix(ru,.32,wl);}
 }else
#endif
#if MONDO==2
 float fo=0.;
 if(K==242.){ // isola: C dice dove va la sabbia (r), la terra battuta (g), la giungla (b)
  vec2 q=L.xz+vec2(.31,.22)*L.y,qr=vec2(lat,L.y),q1=mat2(.80,.60,-.60,.80)*q,q2=mat2(.37,.93,-.93,.37)*q;vec4 z=texture(fT,q1*.0032),y=texture(fT,q2*.0105),v=texture(fT,q1*.043);float m=z.g*.6+y.g*.4,vi=smoothstep(420.,40.,d),lo=smoothstep(200.,900.,d);
  float sa=smoothstep(.34,.66,C.r+(v.g-.5)*.62+(y.g-.5)*.30),te=smoothstep(.36,.70,C.g+(v.g-.5)*.70)*(1.-sa),gi=smoothstep(.2,.8,C.b+(y.g-.5)*.6),rk=smoothstep(.80,.60,ln.y+(y.g-.5)*.30+(v.g-.5)*.12+gi*.20)*(1.-sa*step(L.y,3.));
  float pn=smoothstep(.60,.80,ln.y);vec3 gr=mix(texture(tC,vec3(qr*.17,15.)).rgb,texture(tC,vec3(q1*.17,15.)).rgb,pn),s=mix(texture(tC,vec3(qr*.31,16.)).rgb,texture(tC,vec3(q2*.31,16.)).rgb,pn),t=texture(tC,vec3(mix(qr,q,step(.5,pn))*.23,14.)).rgb,sb=texture(tC,vec3(q1*.33,42.)).rgb,s2=texture(tC,vec3(q2*.071,42.)).rgb,co=texture(tC,vec3(q*.22,11.)).rgb;
  al=mix(gr*vec3(.15,.35,.10),gr*vec3(.34,.42,.15),smoothstep(.46,.66,m+(v.g-.5)*.34)*(1.-gi*.8)*pn);al=mix(al,s*mix(vec3(.085,.165,.055),vec3(.150,.225,.075),smoothstep(.40,.62,texture(fT,q2*.0137).g)),gi*.90);al=mix(al,t*vec3(.62,.42,.30),smoothstep(.62,.78,y.g+(v.b-.5)*.42+(v.r-.5)*.2)*(1.-gi*.85)*(.18+.34*pn));
  al*=.60+.80*mix(v.r*.6+y.b*.4,.5,lo*.4);al=mix(al,vec3(.018,.036,.012),smoothstep(.50,.72,v.r*.55+y.r*.45)*.62*smoothstep(50.,300.,d)*gi);
  al=mix(al,mix(co*vec3(.88,.76,.58),t*vec3(.98,.80,.62),smoothstep(.35,.65,y.g))*(.80+.4*v.g),te*.92);
  float bg=smoothstep(.62,.10,L.y+(y.g-.5)*.35);vec3 san=mix(sb*sb*1.9,s2,.38)*vec3(1.20,1.09,.88)*(.80+.24*v.g+.18*y.r);san*=1.-.16*smoothstep(.62,.80,texture(fT,q1*.21).r)*vi;san=mix(san,san*vec3(.60,.53,.44),bg*.80);float al_=smoothstep(.16,.02,abs(L.y-.66-.32*(z.g-.5)-.10*(v.g-.5)))*smoothstep(.45,.70,v.r+.25*(y.r-.5));san=mix(san,vec3(.115,.085,.045),al_*.72*step(.5,C.r));
  al=mix(al,san,sa);
  {float fa=campo(L.xz)*(1.-rk)*(1.-sa);if(fa>.01){float a=q.x*.42+.25*sin(q.y*.05),w=clamp(fwidth(a)*1.4,.01,1.),so=mix(smoothstep(.5,.5-w-.18,abs(fract(a)-.5)*2.-.12),.62,smoothstep(.4,.9,w)),st_=step(.985,fract(q.y*.0135+.2))+step(.99,fract(q.x*.0088));
   vec3 ca=s*mix(vec3(.25,.50,.10),vec3(.40,.56,.14),smoothstep(.38,.62,y.g))*(.75+.6*v.g),so_=t*vec3(.46,.33,.22);al=mix(al,mix(mix(mix(so_,ca,.55),ca,so),so_*1.25,clamp(st_,0.,1.)*.85),fa);gi*=1.-fa;}}
  vec3 rc=texture(tC,vec3(qr*.13+vec2(y.g*.2),12.)).rgb*mix(vec3(.50,.46,.38),vec3(.84,.78,.65),texture(fT,vec2(qr.x*.009,qr.y*.05)).g)*(.6+.8*texture(fT,qr*.031).r);rc=mix(rc,rc*vec3(.30,.30,.22)+vec3(.020,.040,.010)*(.6+v.r),max(gi*.80,smoothstep(90.,230.,L.y)*.9));al=mix(al,rc,rk);

#if LEG<1
  vec3 tr=texture(tN,vec3(qr*.13+vec2(y.g*.2),12.)).xyz,tg=texture(tN,vec3(q1*.17,15.)).xyz,ts=texture(tN,vec3(q1*.33,42.)).xyz;vec3 T1=mix(mix(vec3((tg.xy*2.-1.)*.8,1.),vec3((ts.xy*2.-1.)*.55,1.),max(sa,te)),vec3((tr.xy*2.-1.)*1.3,1.),rk);n=mix(n,rilievo(n,q,normalize(T1)),vi);
  float ef=max(.6,d*.0035),fd=smoothstep(1700.,160.,d)*(1.-.88*max(sa,te));vec2 gq=(vec2(texture(fT,(q1+vec2(ef,0.))*.043).g,texture(fT,(q1+vec2(0.,ef))*.043).g)-v.g)*2.6/ef*fd+(vec2(texture(fT,(q2+vec2(ef,0.))*.0137).g,texture(fT,(q2+vec2(0.,ef))*.0137).g)-texture(fT,q2*.0137).g)*5./ef*fd*gi+(vec2(texture(fT,(q1+vec2(ef*3.,0.))*.0032).g,texture(fT,(q1+vec2(0.,ef*3.))*.0032).g)-z.g)*7./ef*(1.-sa);gq=clamp(transpose(mat2(.80,.60,-.60,.80))*gq,-.9,.9)*(1.-rk*.5);
  n=normalize(n-vec3(gq.x*hs.y+gq.y*hs.x,0.,-gq.x*hs.x+gq.y*hs.y)*.66);
#endif
  ru=mix(.95,.30,bg*sa*.8);wet*=.4;spk=mix(.3,1.,bg*sa);
  float nb=smoothstep(315.,470.,L.y+170.*(texture(fT,L.xz*.0011+time*.0006).g-.5)+90.*(texture(fT,L.xz*.0037-time*.0009).g-.5));vec3 nc=SU*.56+cSun*(1.-.86*storm)*.12;fg=mix(fg,nc,nb/(nb+fk+1e-3));fk=1.-(1.-fk)*(1.-nb*.58);}
 else
#endif
 if(K==242.){ // terreno: erba, sottobosco, terra e roccia scelti da pendio, altezza e macchia
  vec2 q=U*8.,q1=mat2(.80,.60,-.60,.80)*q,q2=mat2(.37,.93,-.93,.37)*q;vec4 z=texture(fT,q1*.0032),y=texture(fT,q2*.0105),v=texture(fT,q1*.043);float m=z.g*.6+y.g*.4,bu=v.r*.6+y.b*.4,vi=smoothstep(520.,60.,d);
  float rk=smoothstep(.83,.62,ln.y+(y.g-.5)*.34+(v.g-.5)*.12);rk=max(rk,smoothstep(3.4,1.4,L.y+(y.g-.5)*3.));float ve=clamp(X*1.25+(m-.5)*.8,0.,1.),se=smoothstep(.44,.64,m+(v.g-.5)*.34)*(1.-ve*.7);
  vec3 g=texture(tC,vec3(q1*.17,15.)).rgb,s=texture(tC,vec3(q2*.31,16.)).rgb,t=texture(tC,vec3(q*.23,14.)).rgb;
  al=mix(g*vec3(.140,.245,.150),g*vec3(.36,.36,.33),se);al=mix(al,s*vec3(.120,.165,.120),smoothstep(.25,.75,ve+(v.r-.5)*.5));al=mix(al,t*vec3(.42,.36,.30),smoothstep(.60,.74,y.g+(v.b-.5)*.3)*(1.-ve)*.65);
  al*=.62+.76*mix(bu,.5,smoothstep(120.,900.,d)*.4);al=mix(al,vec3(.020,.030,.013),smoothstep(.50,.72,v.r*.55+y.r*.45)*.55*smoothstep(50.,260.,d)*(1.-.6*se));
  vec2 ru2=q;vec3 rc=texture(tC,vec3(ru2*.13+vec2(y.g*.2),12.)).rgb*mix(vec3(.235,.28,.305),vec3(.41,.46,.49),texture(fT,vec2(ru2.x*.009,ru2.y*.05)).g)*(.6+.8*texture(fT,ru2*.031).r);al=mix(al,rc,rk);

#if LEG<1
  vec3 tr=texture(tN,vec3(ru2*.13+vec2(y.g*.2),12.)).xyz,te=texture(tN,vec3(q1*.17,15.)).xyz;vec3 T1=mix(vec3((te.xy*2.-1.)*.8,1.),vec3((tr.xy*2.-1.)*1.3,1.),rk);n=mix(n,rilievo(n,q,normalize(T1)),vi);
  float ef=max(.6,d*.0035),fd=smoothstep(1100.,120.,d);vec2 gq=(vec2(texture(fT,(q1+vec2(ef,0.))*.043).r,texture(fT,(q1+vec2(0.,ef))*.043).r)-v.r)*1.7/ef*fd+(vec2(texture(fT,(q1+vec2(ef*3.,0.))*.0032).g,texture(fT,(q1+vec2(0.,ef*3.))*.0032).g)-z.g)*7./ef;gq=clamp(transpose(mat2(.80,.60,-.60,.80))*gq,-.8,.8)*(1.-rk*.5);
  n=normalize(n-vec3(gq.x*hs.y+gq.y*hs.x,0.,-gq.x*hs.x+gq.y*hs.y)*.62);
#endif
{float fa=campo(L.xz)*(1.-rk);if(fa>.01){float yq=L.y/2.5+.30*(z.r-.5)+.10*(v.b-.5),k=fract(yq),w=clamp(fwidth(yq)*1.3,.01,1.),mu=mix(smoothstep(.36+w*.5,.36-w*.5,k)*smoothstep(-w*.5,w*.5,k),.36,smoothstep(.35,.8,w)),fi=smoothstep(.42,.05,abs(fract(q.x*.62+.8*v.r)-.5))*smoothstep(.30,.12,abs(k-.70)),lo=smoothstep(.35,.8,w);
  vec3 pie=texture(tC,vec3(vec2(q.x,L.y)*.31,12.)).rgb*vec3(.60,.57,.50)*(.55+.9*v.g),ter=mix(g*vec3(.36,.37,.20),t*vec3(.52,.40,.29),smoothstep(.45,.62,y.g+(v.g-.5)*.5)),vit=s*vec3(.17,.30,.11);
  al=mix(al,mix(mix(ter,vit,mix(fi,.32,lo)),pie,mu),fa);vec3 gi_=normalize(vec3(ln.x,0.,ln.z)+1e-4);n=normalize(mix(n,normalize(mix(vec3(0.,1.,0.)*1.2+gi_*.2,gi_+vec3(0.,.25,0.),mu)),fa*.85*(1.-lo*.6)));ao*=1.-fa*(1.-lo)*.45*smoothstep(.10,.0,abs(k-.42))*smoothstep(.36,.46,k);}}
ru=.95;wet*=.4;spk=.3;}
 else if(K==243.){vec4 z=texture(fT,L.xy*.0011+L.z*.0007),y=texture(fT,L.xy*.0047+L.z*.002);al*=(.45+.8*z.g)*(.6+.7*y.r);n=normalize(n+vec3(z.g-.5,0.,y.g-.5)*.7);ao=1.;ru=1.;spk=0.;}
 else if(K==244.){al*=.78+.4*mac.r;ru=.45;}
 else if(K==245.){float w=fwidth(U.x)*1.3+1e-4,q=fract(U.x),s=min(q,1.-q),g=smoothstep(.035+w,.01,s)*smoothstep(.45,.12,w);al*=(.84+.30*mac.r)*(1.-.34*g)*(.94+.12*h1(floor(U.x)*7.3));n=normalize(n+vec3(0.,(q<.5?-1.:1.)*.22*g,0.));ru=.36;} // fasciame verniciato con i comenti
 else if(K==246.){al*=.92+.16*mac.r;ru=.20;}
 else if(K==247.){al=vec3(.012,.016,.018);ru=.05;e=vec3(1.,.70,.40)*X*town*town*em*(.75+.5*h1(floor(L.x*1.7)+floor(L.z*1.3)*3.));} // vetri di bordo
 else{ // materiale fotografico con rilievo
  float k=K;vec2 uu=U;vec3 tu=vec3(U.x,-U.y,K);vec4 c=texture(tC,tu),m=texture(tN,tu);ru=m.b;al=C*c.rgb*2.;
#if MONDO==1
  if(K==17.&&LEG<2){float pl=floor(U.x*5.);vec2 px=dFdx(U)*vec2(1.,-1.),py=dFdy(U)*vec2(1.,-1.);tu.y-=h1(pl*.37)*.97;c=textureGrad(tC,tu,px,py);m=textureGrad(tN,tu,px,py);al=C*c.rgb*2.*(.80+.40*h1(pl*.73+2.1));} // ogni tavola del ponte e' un'altra tavola
#endif
#if MONDO==2
  if(K==40.||K==41.||K==51.){if(m.b<mix(.42,.16,smoothstep(14.,90.,d)))discard;ru=.60;fo=1.;}else if(K==38.){float q_=smoothstep(.87,.93,m.b);al=mix(al,c.rgb*vec3(1.30,1.14,.96),q_*.86);}else if(K==4.||K==5.)ru=min(ru,.55);
  if(K>36.&&K<39.)al*=(.84+.30*mac.r)*(1.-ver*.20*smoothstep(.45,.95,texture(wT,vec2(lat*.065,L.y*.021)).a)*smoothstep(.4,.7,mac.r));
#endif
  if(K==22.||K==kN.z){if(m.b<mix(.5,.2,smoothstep(25.,110.,d)))discard;ru=.5;if(K>22.){m.xy=vec2(.5);ru=.85;}} // ringhiere e ritagli
  else if(K==kN.x||K==kN.y){int i=int(X*15.94);X=fract(X*15.94);k=1.;uu=vec2(lat,L.y)*.3125;tu=vec3(uu.x,-uu.y,1.);al=mix(C,PAL[i],m.g)*c.rgb*texture(tC,tu).rgb*4.;m=texture(tN,tu);ru=m.b;} // pittura a finto rilievo sopra l'intonaco del muro
  else if(K==kN.w)k=11.;
  else if(K==19.&&X>.5){float g=smoothstep(.30,.10,c.r)*step(abs(fract(U.x)-.5),.36);e=vec3(1.,.64,.32)*mix(g,.16,smoothstep(12.,45.,d))*town*em*(X-.5)*2.6;X=0.;} // persiana chiusa con la luce dietro
  vec3 t=vec3(m.xy*2.-1.,0.);t.z=sqrt(max(1.-dot(t.xy,t.xy),.05));t.xy*=smoothstep(190.,60.,d)*1.15;if(LEG<1||LEG<2&&d<120.)n=rilievo(n,uu,normalize(t));
  
#if MONDO==1
  {float hg=dot(c.rgb,vec3(.6)),su_=smoothstep(.42,.80,ln.y),s=0.;if(K==28.||K>33.&&K<37.){al=mix(vec3(dot(al,vec3(.35,.5,.15))),al,.28)*vec3(.80,.84,.90);s=smoothstep(.36,.86,n.y*.75+ln.y*.25)*1.02*smoothstep(1.1,2.3,L.y+(mac.g-.5)*1.4);if(vic>.5)s=0.;}else if(vic>.5)s=K==17.||K==25.?smoothstep(.72,.95,ln.y)*(.22+.62*texture(fT,L.xz*.23).g):0.;else if(K!=27.&&K<37.&&K!=22.)s=X;if(K!=41.&&K!=39.)X=0.;if(K<26.&&K!=10.&&K!=18.)spk=.25; // col sole radente la vernice lucida sbiancherebbe tutto
   if(s>.02){float sn=nevica(s,mac,hg);vec2 q=L.xz*.42;vec3 nb=texture(tC,vec3(q,27.)).rgb;vec2 nm=texture(tN,vec3(q,27.)).xy*2.-1.;al=mix(al,vec3(.80,.825,.86)*mix(vec3(1.),nb*1.25,su_),sn);n=normalize(mix(n,normalize(ln+vec3(nm.x*hs.y-nm.y*hs.x,0.,-nm.x*hs.x-nm.y*hs.y)*.45*su_),sn*.85));ru=mix(ru,.92,sn);}}
  if(K>33.&&K<37.){}else
#endif
  if(LEG<2&&K>33.&&K<37.&&(LEG<1||d<90.)){vec2 q=abs(ln.x)>abs(ln.z)?L.zy:L.xy;float w=smoothstep(170.,40.,d);vec3 dc=texture(tC,vec3(q*.19,12.)).rgb;al*=mix(1.,.30+dot(dc,vec3(.62)),w);vec3 dn=texture(tN,vec3(q*.19,12.)).xyz*2.-1.;n=normalize(n+(dn.x*normalize(cross(vec3(0,1,0),n)+1e-4)+dn.y*vec3(0,1,0))*.55*w);al=mix(al,al*vec3(.62,.80,.40),smoothstep(.55,.85,ln.y)*.6);}
  if(k<3.){al=mix(vec3(dot(al,vec3(.30,.55,.15))),al,.80);}if(k<14.)al*=.80+.42*texture(wT,vec2(lat*.011,L.y*.017+lat*.002)).r;if(K==28.)al*=.82;
  if(k<26.)al*=.80+.40*mac.r;float st=texture(wT,vec2(lat*.065,L.y*.021)).a;if(k<10.)al*=1.-ver*.16*smoothstep(.45,.95,st)*smoothstep(.45,.7,mac.r);if(k<25.)al=mix(al,al*vec3(.44,.41,.36)+.004,clamp(X*(.5+.75*mix(mac.g,st,ver*.3)),0.,.85));}
 // bagnato e alghe a filo d'acqua
 float wa=0.;if(vic<.5&&K<230.){float yy=L.y+(mac.r-.5)*.7;if(yy<1.9){float wl=smoothstep(1.7,.3,yy);al=mix(al,vec3(.022,.028,.013)*(.5+mac.g),smoothstep(1.05,.1,yy)*.85);al*=1.-.42*wl;ru=mix(ru,.34,wl*.8);wa=wl;}}
 al*=1.-.36*wet;ru=mix(ru,.2,wet*(.30+.65*max(ln.y,0.)));
 vec3 up=SU,ir=(up*(.52+.48*n.y)+OR(vec3(n.x,0.,n.z)+1e-4)*.30*(1.-.5*abs(n.y))+cFl*flash.w*.10)*ao;float ss=sole(W,n,ao),nl=max(dot(n,sunDir),0.);
#if MONDO==1
 if(K==242.||K==243.){ss=min(ss,omb);if(K==243.)ss=omb;}
#endif
#if MONDO==2
 if(fo>.5){nl=max(nl*.85,.10)+.55*max(dot(-n,sunDir),0.)+.35*pow(max(dot(-V,sunDir),0.),3.);ir*=1.12;ss=mix(ss,1.,.16);}
#endif
 vec3 su=cSun*(1.1-.88*storm)*.33;ir+=su*.10*ao*(1.-abs(n.y))*max(sunDir.y*3.,.25);

#if MONDO==2
 ir+=su*ao*max(sunDir.y,0.)*(.13*(1.-abs(n.y))+.12*max(-n.y,0.))*vec3(1.,.95,.84); // sabbia e mare rimandano la luce nelle ombre
#endif
 vec3 col=al*(ir+su*nl*ss+cLam*gl*town*.85+cFl*flash.w*max(dot(n,normalize(flash.xyz+vec3(0,.3,0))),0.)*.30);
 vec3 fd=vec3(0);if(d<(LEG>0?70.:130.)&&(LEG<1||lc[0].r+lc[1].r+lc[2].r>.001))for(int i=0;i<3;i++){vec3 l;vec3 q=lampAt(i,W,l);fd+=q*max(dot(n,l),0.);}col+=al*fd*.32;
 n=normalize(mix(n,ln,wa*.45)); // la pietra bagnata ha un velo d'acqua: riflesso morbido, non strisce bianche
 float F=.03+mix(.97,.11,sqrt(wa))*pow(1.-max(dot(n,V),0.),5.);vec3 Rf=reflect(-V,n);Rf.y=abs(Rf.y);if(LEG<2&&ru<.62)col+=sky(normalize(Rf),2.+ru*6.)*F*(1.-ru)*(1.-ru)*ao*.9*spk*smoothstep(.62,.54,ru);vec3 Hv=normalize(V+sunDir);col+=su*ss*pow(max(dot(n,Hv),0.),mix(160.,8.,ru))*(1.-ru)*.8*spk;
 if(wet>.05||ru<.3)col+=cLam*gl*town*.10*(1.-ru)*F*6.;

#if MONDO!=2
 {float nb=velo(W)*smoothstep(60.,420.,d);if(nb>.002){vec3 nc=SU*.58+cSun*(1.-.86*storm)*.10;fg=mix(fg,nc,nb/(nb+fk+1e-3));fk=1.-(1.-fk)*(1.-nb);}}
#endif
 o=vec4(mix(col+e,fg,fk),1.);}`;
const LANDV=`
#if LEG>0
${SKY}
uniform vec3 cam;uniform float fogK;out vec4 vFg;
#endif
in vec3 col;in vec4 aux;out vec3 P,W,L;centroid out vec3 N,LN,C,A;out vec2 U;flat out float K;uniform float clipY,mirH;void main(){vec3 p=position,n=normal;C=col*col*1.4;A=vec3(aux.x,aux.z*aux.z*4.,aux.w);K=floor(aux.y*255.+.5);
#ifdef USE_INSTANCING
 p=(instanceMatrix*vec4(p,1.)).xyz;n=normalize(mat3(instanceMatrix)*n);
#endif
#ifdef USE_INSTANCING_COLOR
 C*=instanceColor.r;A.y+=instanceColor.g;
#endif
 L=p;LN=n;vec4 w=modelMatrix*vec4(p,1.);P=W=w.xyz;N=mat3(modelMatrix)*n;if(clipY>-50.){W.y=2.*mirH-W.y;N.y=-N.y;}U=uv;gl_Position=projectionMatrix*viewMatrix*w;
#if LEG>0
 vec3 V=cam-w.xyz;if(clipY>-50.)V.y=-V.y;float di=length(V);vFg=vec4(fogC(-V/di),1.-exp(-pow(di*fogK,1.15)));
#endif
}`;
const uLu={cieT:uCie,ms:uMS,...SKU,...LGT,wT:{value:wearT.texture},fT:{value:foamT.texture},hs:SEA.hs,tM:uTM,tC:uTC,tN:uTN,sS:uSS,sM:uSM,sO:uSO,cam:uCam,fogK:uFog,clipY:uClip,mirH:uMirH,town:uTown,kN:{value:new T.Vector4(-1,-1,-1,-1)}};
const landMat=(em=1,o={},vic=0)=>new T.ShaderMaterial({glslVersion:T.GLSL3,uniforms:{...uLu,em:{value:em},vic:{value:vic}},vertexShader:LANDV,fragmentShader:SKY+LIGHTS+LANDF,...o});
const landM=landMat(),landD=landMat(1,{side:T.DoubleSide}),barcaM=landMat(1,{side:T.DoubleSide},1);
/* Alberi: otto viste cotte per specie, scelte secondo da dove si guarda; colore, rilievo e ombra propria */
const uAC={value:null},uAN={value:null},uAl={value:Array.from({length:10},()=>new T.Vector2(1,1))};
const treeM=(om=0)=>new T.ShaderMaterial({glslVersion:T.GLSL3,side:T.DoubleSide,alphaToCoverage:!om,uniforms:{...uLu,aC:uAC,aN:uAN,al:uAl,sm:{value:0},...(om?{om:{value:sunDir}}:{})},
 vertexShader:`in vec4 ia;in vec3 ib;uniform vec2 al[10];uniform vec3 cam;uniform float time,storm,clipY,mirH;${om?'uniform vec3 om;':''}out vec2 u;out vec3 W,P,rt,up,fw;out float lu,rn;flat out vec4 fr;
void main(){vec4 b=modelMatrix*vec4(ia.xyz,1.);bool gi=clipY>-50.;if(gi)b.y=2.*mirH-b.y;vec3 c=cam;if(gi)c.y=2.*mirH-c.y;int k=int(ib.x+.5);vec2 sz=al[k]*ia.w;
#if MONDO==2
 {float g=k<3?.35:1.;sz*=vec2(1.+g*(.52*fract(ib.z*5.71)-.24),1.+g*(.62*fract(ib.z*9.13)*fract(ib.z*3.37)-.12));}
#endif
 vec3 ce=b.xyz+vec3(0,sz.y*.5,0);${om?'vec3 v=om;':'vec3 v=normalize(c-ce);'}
 vec2 d=normalize(v.xz+1e-5);float t=atan(d.x,d.y)/6.2831853+ib.z,q=fract(t)*8.;fr=vec4(floor(q),mod(floor(q)+1.,8.),smoothstep(.3,.7,fract(q)),ib.x);rt=vec3(d.y,0.,-d.x);fw=vec3(d.x,0.,d.y);up=normalize(vec3(0,1,0)-v*clamp(v.y,-.5,.9)*.55);
 float h=position.y;W=b.xyz+rt*position.x*sz.x+up*h*sz.y;W+=vec3(.8,0.,.5)*sin(time*(1.1+ib.z)+b.x*.21+b.z*.17)*h*h*(.05+.22*storm)*min(1.,sz.y*.14);u=vec2(position.x+.5,h);lu=ib.y*ib.y*4.;rn=ib.z;P=W;if(gi)P.y=2.*mirH-W.y;gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}`,
 fragmentShader:SKY+LIGHTS+'uniform sampler2D fT;\n'+LUCE+VELO+`uniform sampler2D cieT;uniform float ms;uniform sampler2D aC,aN;uniform vec3 cam;uniform float fogK;in vec2 u;in vec3 W,P,rt,up,fw;in float lu,rn;flat in vec4 fr;out vec4 o;
void main(){float l=clamp(log2(max(length(dFdx(u)),length(dFdy(u)))*256.)-.35,0.,4.6);vec2 a=(vec2(fr.x+u.x,fr.w+1.-u.y))*vec2(.125,.1),b=(vec2(fr.y+u.x,fr.w+1.-u.y))*vec2(.125,.1);
#if LEG>0
if(fr.z>.5)a=b;vec4 m=textureLod(aN,a,l);
#else
vec4 m=mix(textureLod(aN,a,l),textureLod(aN,b,l),fr.z);
#endif
float k=m.b*(1.+l*.16);
${om?' if(k<.45)discard;o=vec4(1);}':` bool gi=clipY>-50.;k=clamp((k-.45)/max(fwidth(k),.12)+.5,0.,1.);if(k<(gi||ms<1.?.5:.06))discard;

float mz=texture(fT,W.xz*.0026).g*.62+texture(fT,W.xz*.0093+.37).g*.38; // chiazze di bosco piu' chiare e piu' scure
#if LEG>0
 vec3 c=textureLod(aC,a,l).rgb*
#else
 vec3 c=mix(textureLod(aC,a,l),textureLod(aC,b,l),fr.z).rgb*
#endif

#if MONDO==1
mix(vec3(.80,.84,.90),vec3(1.05,1.04,1.02),rn)*(fr.w>2.5&&fr.w<5.5||fr.w>8.5?vec3(.70,.86,.88):vec3(1.));
#elif MONDO==2
mix(mix(vec3(.40,.66,.42),vec3(1.12,1.10,.62),smoothstep(.36,.66,mz)),vec3(.78,.90,.60),.35*fract(rn*7.3))*(.62+.46*fract(rn*3.1));
#else
mix(mix(vec3(.62,.86,.62),vec3(1.16,1.08,.80),smoothstep(.36,.66,mz)),vec3(.92),.35*rn)*(.84+.32*fract(rn*3.1))*(fr.w>5.5&&fr.w<8.5?vec3(.34,.44,.30):fr.w>3.5&&fr.w<5.5?vec3(.56,.70,.48):fr.w==2.?vec3(.62,.60,.50):vec3(.74,.80,.66));
#endif
vec2 q=m.xy*2.-1.;vec3 n=normalize(rt*q.x+up*q.y+fw*sqrt(max(1.-dot(q,q),.04)));vec3 V=cam-P;float d=length(V);V/=d;if(gi)V.y=-V.y;
 float ss=sole(W+sunDir*1.6,n,.9);vec3 su=cSun*(1.1-.88*storm)*.33,cu=LEG>0?texelFetch(cieT,ivec2(1,0),0).rgb:sky(vec3(0,1,0),7.),fV=fogC(-V);float nl=dot(n,sunDir);
 vec3 r=c*(cu*(.56+.44*n.y)*(.34+.66*u.y)+fV*.24*(.4+.6*u.y)+cFl*flash.w*(.10+.2*max(n.y,0.))+su*ss*(.62+.46*u.y)*(max(nl,0.)*.85+.22*smoothstep(-.6,.6,nl)*.6+.55*pow(max(dot(-V,sunDir),0.),3.))+cLam*lu*town*.9*(.65+.35*max(-n.y,0.)));
 vec3 fd=vec3(0);if(d<90.&&(LEG<1||lc[0].r+lc[1].r+lc[2].r>.001))for(int i=0;i<3;i++){vec3 h;vec3 z=lampAt(i,W,h);fd+=z*max(dot(n,h),0.);}r+=c*fd*.3;
 float fk=1.-exp(-pow(d*fogK,1.15));
#if MONDO!=2
 {float nb=velo(W)*smoothstep(60.,420.,d);fV=mix(fV,cu*.58+cSun*(1.-.86*storm)*.10,nb/(nb+fk+1e-3));fk=1.-(1.-fk)*(1.-nb);}
#endif
 o=vec4(mix(r,fV,fk),gi||ms<1.?1.:k);}`}`});
/* Costruttore di oggetti piccoli: elenco di [geometria,{p,r,s,c,k,ao}] in un'unica mesh per landM; k: 4 vernice, 5 luce, 1 roccia, oppure 200+strato del materiale */
const KV={0:0,1:12,4:244,5:241,7:244};
function mb(list){const P=[],N=[],U=[],C=[],A=[],I=[],v=V3(),n=V3();for(const[g,{p=[0,0,0],r=[0,0,0],s=[1,1,1],c='#888',k=4,ao,t=1}={}]of list){const m=new T.Matrix4().compose(V3(...p),new T.Quaternion().setFromEuler(new T.Euler(...r)),V3(...s)),nm=new T.Matrix3().getNormalMatrix(m),a=g.attributes,b=P.length/3,K=k>=200?k-200:KV[k]??244;
  for(let i=0;i<a.position.count;i++){v.fromBufferAttribute(a.position,i);n.fromBufferAttribute(a.normal,i).applyMatrix3(nm).normalize();const cc=new T.Color(typeof c==='function'?c(v,i):c),q=ao?ao(v,n):.62+.38*Math.max(0,n.y);v.applyMatrix4(m);P.push(v.x,v.y,v.z);N.push(n.x,n.y,n.z);U.push(a.uv?a.uv.getX(i)*t:0,a.uv?a.uv.getY(i)*t:0);C.push(...[cc.r,cc.g,cc.b].map(x=>Math.sqrt(Math.min(1,x/1.4))));A.push(q,K/255,0,0)}
  if(g.index)for(const i of g.index.array)I.push(b+i);else for(let i=0;i<a.position.count;i++)I.push(b+i)}
 const g=new T.BufferGeometry();for(const[k,a,s]of[['position',P,3],['normal',N,3],['uv',U,2],['col',C,3],['aux',A,4]])g.setAttribute(k,new T.Float32BufferAttribute(a,s));g.setIndex(I);return g}
const bxg=(w,h,d)=>new T.BoxGeometry(w,h,d),cyg=(a,b,h,n=12,o)=>new T.CylinderGeometry(a,b,h,n,1,o),spg=(r,a=14,b=10)=>new T.SphereGeometry(r,a,b),tog=(r,t,a=10,b=26)=>new T.TorusGeometry(r,t,a,b);
const glowS=(c,s,o=1)=>{const x=new T.Sprite(new T.SpriteMaterial({map:glow,color:new T.Color(...c),transparent:true,opacity:o,blending:T.AdditiveBlending,depthWrite:false,fog:false}));x.scale.setScalar(s);return x};
let PORT=null,portP=null;const beams=[],flashers=[],gozzi=[],minuti=[],massi=[],BARCHE={};let boschi=null;
const shScena=new T.Scene(),shCamS=new T.OrthographicCamera(-1,1,1,-1,1,10),shSun=V3(0,-9,0);
const sfoglia=async(f)=>{const r=await fetch(f);if(!r.ok)throw Error(f+' '+r.status);return createImageBitmap(await r.blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none'})};
/* Un foglio a riquadri diventa una pila di strati sulla scheda grafica */
async function strati(f,co,srgb){const im=await sfoglia(f),k=im.width/co,n=co*Math.round(im.height/k),s=mobile?k/2:k,t=new T.DataArrayTexture(null,s,s,n);t.format=T.RGBAFormat;t.type=T.UnsignedByteType;if(srgb)t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.generateMipmaps=true;t.anisotropy=mobile?2:8;t.source.dataReady=false;t.needsUpdate=true;R.initTexture(t);
 const x=R.properties.get(t).__webglTexture,A=gl.TEXTURE_2D_ARRAY;
 for(let i=0;i<n;i++){const q=await createImageBitmap(im,(i%co)*k,((i/co)|0)*k,k,k,{premultiplyAlpha:'none',colorSpaceConversion:'none',...(s<k?{resizeWidth:s,resizeHeight:s,resizeQuality:'medium'}:{})});R.state.bindTexture(A,x);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.pixelStorei(gl.UNPACK_ALIGNMENT,4);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texSubImage3D(A,0,0,0,i,s,s,1,gl.RGBA,gl.UNSIGNED_BYTE,q);q.close()}
 R.state.bindTexture(A,x);gl.generateMipmap(A);R.state.unbindTexture();im.close();return t}
async function foglio(f,srgb){const im=await sfoglia(f),t=new T.Texture(im);t.flipY=false;t.premultiplyAlpha=false;if(srgb)t.colorSpace=T.SRGBColorSpace;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.wrapS=t.wrapT=T.ClampToEdgeWrapping;t.needsUpdate=true;R.initTexture(t);im.close?.();return t}
/* Carica e monta il porto una volta sola */
/* Telefono: tutta la terraferma in tre disegni. Ogni gruppo di case sceglie da solo quanto dettaglio mostrare (0 pieno, 1 leggero, 2 da lontano; porto_l.json viene da lod_porto.mjs) secondo la distanza, e chi sta fuori dallo sguardo non parte neppure.
   multi: piu' intervalli della stessa maglia in un solo disegno */
const multi=(g,mat,n)=>{g.boundingSphere??=new T.Sphere(V3(),1);const m=new T.Mesh(g,mat);m.isBatchedMesh=true;m._multiDrawStarts=new Int32Array(n);m._multiDrawCounts=new Int32Array(n);m._multiDrawCount=0;m._multiDrawInstances=m._matricesTexture=m._indirectTexture=m._colorsTexture=m.colorTexture=null;m.frustumCulled=false;return m};
const vuota=g=>{for(const k in g.attributes)g.attributes[k].onUpload(function(){this.array=new this.array.constructor(0)});g.index.onUpload(function(){this.array=new this.array.constructor(0)});return g}; // la copia in memoria non serve piu' una volta nella scheda grafica
/* TQ, dal livello di qualita': fin dove arriva il dettaglio pieno e quello leggero, scogli ricchi, fin dove si vedono gli scogli, quota di alberi */
const TQ={a:20,b:90,s:14,sd:260,al:1};
const TE={g:[],m:[],l:null,f:new T.Frustum(),M:new T.Matrix4(),v:new T.Sphere(),k:-1};
function terraLeggera(J,L){const[p,q,u,c,a,ix]=L.d,n=p.length/3,P=new Float32Array(n*3),q4=new Int8Array(n*4),c4=new Uint8Array(n*4);for(let i=0;i<n;i++)for(let k=0;k<3;k++){P[i*3+k]=p[i*3+k]*.01;q4[i*4+k]=q[i*3+k];c4[i*4+k]=c[i*3+k]}
 const g=new T.BufferGeometry();for(const[k,b]of[['position',new T.BufferAttribute(P,3)],['normal',new T.BufferAttribute(q4,4,true)],['uv',new T.BufferAttribute(u,2)],['col',new T.BufferAttribute(c4,4,true)],['aux',new T.BufferAttribute(new Uint8Array(a),4,true)]])g.setAttribute(k,b);g.setIndex(new T.BufferAttribute(ix,1));
 for(const o of J.slice(1)){const G=L.gr[o.m];if(!G)continue;if(/gozzo|vela|lampara/.test(o.m)){L.barche[o.m]=[0,2].map(i=>{const b=new T.BufferGeometry();for(const k in g.attributes)b.setAttribute(k,g.attributes[k]);b.setIndex(g.index);b.setDrawRange(G[0][i],G[0][i+1]);b.boundingSphere=new T.Sphere(V3(0,3,0),9);b.boundingBox=new T.Box3();for(let j=G[0][0];j<G[0][0]+G[0][1];j++)b.boundingBox.expandByPoint(t1.fromArray(P,ix[j]*3));return b});continue}
  const t=o.m==='porto'?0:o.m==='minuto'?1:2;G.forEach((r,i)=>{const e=o.gr?.[i];TE.g.push({t,s:e?new T.Sphere(V3(e[2],e[3],e[4]),e[5]):null,z:t<2?e[0]:-1,n:t<2?e[1]:0,l:r})})}
 vuota(g);const mat=landMat(),N=TE.g.length;TE.m=[0,1].map(t=>{const b=L.pieno[t];if(!b)return null;const m=multi(vuota(b),mat,N);m.onBeforeRender=(r,s,cam)=>terraScegli(m,t,cam);land.add(m);return m});TE.l=multi(g,mat,N);TE.l.onBeforeRender=(r,s,cam)=>terraScegli(TE.l,2,cam);land.add(TE.l);
 const h=multi(g,shScena.userData.m,N);for(const e of TE.g)if(e.t!==1&&e.s){h._multiDrawStarts[h._multiDrawCount]=e.l[0]*4;h._multiDrawCounts[h._multiDrawCount++]=e.l[1]}shScena.children[0].add(h)}
/* chi: 0 case a dettaglio pieno, 1 pezzetti a dettaglio pieno, 2 tutto il resto */
function terraScegli(m,chi,cam){let n=0;const S=m._multiDrawStarts,C=m._multiDrawCounts,sp=G.specchio,lon=t1.copy(cam.position).applyMatrix4(TE.M.copy(m.matrixWorld).invert());TE.f.setFromProjectionMatrix(TE.M.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse).multiply(m.matrixWorld));
 for(const e of TE.g){let d=0;if(e.s){if(!TE.f.intersectsSphere(e.s))continue;d=Math.max(0,e.s.center.distanceTo(lon)-e.s.radius)}
  const pieno=!sp&&e.n&&TE.m[e.t]&&d<(e.t?TQ.a*.7:TQ.a);if(chi<2){if(pieno&&e.t===chi){S[n]=e.z*4;C[n++]=e.n}continue}if(pieno)continue;
  if(e.t===1&&(sp||d>TQ.b*1.6))continue;const k=e.t===2?(sp||TQ.b<90?2:0):sp||d>(e.t?TQ.b*.6:TQ.b)?2:0;if(!e.l[k+1])continue;S[n]=e.l[k]*4;C[n++]=e.l[k+1]}
 m._multiDrawCount=n}
/* crinali lontani: [x,z] del capo verso il paese, [x,z] del capo in mare (gli stessi numeri di capo() in pipeline/porto_crea.py): sono gli ultimi vertici della maglia, 675 per crinale. Verso il paese la cresta si abbassa fino a terra invece di finire tagliata */
const CRINALI=[[-1500,-900,-2350,60],[1550,-900,2650,-120],[-2600,-1700,-4600,-300],[2700,-1900,5200,-700]];
function smussa(P){const n=P.length/3-CRINALI.length*675;if(n<0)return;CRINALI.forEach(([a,b,c,d],k)=>{const u=c-a,v=d-b,q=u*u+v*v;for(let i=(n+k*675)*3,f=i+2025;i<f;i+=3){const t=((P[i]-a)*u+(P[i+2]-b)*v)/q;if(t>-.05&&t<.36)P[i+1]=-14+(P[i+1]+14)*(.02+.98*sstep(-.01,.36,t))}})}
const loadPort=()=>portP??=(async()=>{const flo=FLOTTA.carica();const r=await fetch(MND.file.porto||'porto.json');if(!r.ok)throw Error('porto '+r.status);const F_=MND.file,tx=Promise.all([strati(F_.mc||'mat_c.webp',6,1),strati(F_.mn||'mat_n.webp',6,0),foglio(F_.ac||'alb_c.webp',1),foglio(F_.an||'alb_n.webp',0),...(F_.monti?[foglio(F_.monti,0)]:[])]);const J=await r.json(),GE={},ore=()=>new Promise(r=>setTimeout(r));
 // sul telefono la versione leggera arriva insieme; la piena solo se la scheda grafica se la merita
 const LG=mobile&&(!MO||F_.leg)?await(async()=>{const r=await fetch(F_.leg||'porto_l.json');if(!r.ok)return null;const L=await r.json();L.barche={};L.pieno=[];L.d=await Promise.all([unpack(L.p,1),unpack(L.q),unpack(L.u,1/1024),unpack(L.c),unpack(L.a),unpack(L.i)]);if(await flo)FLOTTA.sgombra(L.d[0],L.d[5],.01);return L})():null;
 for(const o of J.slice(1)){if(LG&&(/colline|lontano|gozzo|vela|lampara/.test(o.m)||TQ.a<0&&/^(porto|minuto)$/.test(o.m)))continue;const[P,Q,U,C,A,I]=await Promise.all([unpack(o.p,1/65535),unpack(o.q),unpack(o.u,1/1024),unpack(o.c),unpack(o.a),unpack(o.i)]);for(let i=0;i<P.length;i++)P[i]=o.lo[i%3]+(o.hi[i%3]-o.lo[i%3])*P[i];if(MO===0&&o.m==='lontano')smussa(P);if(o.gr&&await flo)FLOTTA.sgombra(P,I);
  const n=P.length/3,q4=new Int8Array(n*4),c4=new Uint8Array(n*4);for(let i=0;i<n;i++)for(let k=0;k<3;k++){q4[i*4+k]=Q[i*3+k]|0;c4[i*4+k]=C[i*3+k]}
  const at={position:new T.BufferAttribute(P,3),normal:new T.BufferAttribute(q4,4,true),uv:new T.BufferAttribute(U,2),col:new T.BufferAttribute(c4,4,true),aux:new T.BufferAttribute(new Uint8Array(A),4,true)},ix=new T.BufferAttribute(n>65535?I:new Uint16Array(I),1);
  const mk=(s,c,w)=>{const g=new T.BufferGeometry();for(const k in at)g.setAttribute(k,at[k]);g.setIndex(ix);if(c!==undefined){g.setDrawRange(s,c);g.boundingSphere=w}return g};
  if(LG&&o.gr){LG.pieno[o.m==='porto'?0:1]=mk();await ore();continue}
  if(o.gr)for(const[s,c,x,y,z,ra]of o.gr){const m=new T.Mesh(mk(s,c,new T.Sphere(V3(x,y,z),ra)),landM);land.add(m);if(o.m==='minuto')minuti.push(m);const h=new T.Mesh(m.geometry,shScena.userData.m);h.position.set(0,0,0);if(o.m!=='minuto'||!mobile)shScena.children[0].add(h)}
  else if(o.m==='lontano')land.add(new T.Mesh(mk(),landM));else GE[o.m]=mk();await ore()}
 if(LG){terraLeggera(J,LG);for(const k in LG.barche)GE[k]=LG.barche[k][0];LG.d=null;await ore()}
 PORT=J[0];PORT.GE=GE;uLu.kN.value.fromArray(['dipinti','fasce','ritagli','suoli'].map(k=>PORT.strati.nomi[k]??-1));PORT.alberi.forEach((a,i)=>uAl.value[i].set(a[1],a[2]));
 {const V=await unpack(PORT.rocce,1),v=await unpack(PORT.verde,1),n=v.length/6,st=mobile?2:1,[ia,ib]=bosco(v,st,GE.colline),N=ia.length/4;
  // scogli veri scansionati: da vicino la forma ricca, da lontano quella leggera
  const F=[1,2,3,5],Rk=[];for(let i=0;i<V.length/5;i++)Rk.push({m:new T.Matrix4().compose(V3(V[i*5]/50,V[i*5+1]/50,V[i*5+2]/50),new T.Quaternion().setFromEuler(new T.Euler(rs(.5,-.5),rs(6.3),rs(.5,-.5))),V3().setScalar(V[i*5+3]/50*1.12)),p:V3(V[i*5]/50,V[i*5+1]/50,V[i*5+2]/50),f:i%4,t:rs(1.15,.75),l:(V[i*5+4]/255)**2*4});
  F.forEach((f,j)=>{const l=Rk.filter(q=>q.f===j),im=['v','l'].map(q=>{const k=new T.InstancedMesh(GE['masso'+f+q],landM,q==='v'?Math.min(mobile?24:70,l.length):l.length);k.instanceColor=new T.InstancedBufferAttribute(new Float32Array(k.count*3),3);k.frustumCulled=false;land.add(k);return k});massi.push({l,im})});
  const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-.5,0,0,.5,0,0,.5,1,0,-.5,1,0],3));g.setIndex([0,1,2,0,2,3]);g.setAttribute('ia',new T.InstancedBufferAttribute(ia,4));g.setAttribute('ib',new T.InstancedBufferAttribute(ib,3));g.instanceCount=N;
  boschi=new T.Mesh(g,treeM());boschi.frustumCulled=false;boschi.userData.n=N;land.add(boschi);const g2=g.clone();g2.setAttribute('ia',g.attributes.ia);g2.setAttribute('ib',g.attributes.ib);g2.instanceCount=N;const h=new T.Mesh(g2,treeM(1));h.frustumCulled=false;shScena.children[0].add(h)}
 // lampioni: aloni
 {const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(PORT.lamps.filter(l=>l[3]>.2).flatMap(l=>l.slice(0,3)),3));const mk=(size,color)=>{const m=new T.PointsMaterial({map:glow,size,color,transparent:true,blending:T.AdditiveBlending,depthWrite:false,fog:false}),p=new T.Points(g,m);p.renderOrder=5;land.add(p);return m};PORT.halo=mk(4.6,0xff9a4c);PORT.nuc=mk(1.1,0xffd9a0)}
 // fanali dei moli e faro rotante
 for(const[i,e]of PORT.mole.map(m=>m[4]).entries()){const x=glowS(i?[.08,1.5,.35]:[1.6,.08,.05],9,0);x.position.set(e[0],10.5,e[1]);land.add(x);flashers.push(x)}
 const[lx,,lz,ly]=PORT.lh;PORT.lamp=V3(lx,ly,lz);
 // fascio: nastro rivolto a chi guarda; la luce si calcola dalla distanza vera fra lo sguardo e l'asse, cosi' il bordo e' morbido e guardandolo d'infilata si accende
 const bm=new T.ShaderMaterial({...PRE,uniforms:{...SKU,cam:uCam,fogK:uFog,k:{value:1},a:{value:0}},vertexShader:`uniform vec3 cam;uniform float a;out vec3 P;flat out vec3 O,D;void main(){O=(modelMatrix*vec4(0,0,0,1)).xyz;D=normalize(vec3(cos(a),-.016*sign(O.y),sin(a)));float u=position.x*position.x,l=1.2+u*520.;vec3 c=O+D*l,V=normalize(cam-c),s=normalize(cross(D,V)+1e-5);P=c+s*position.y*(1.5+l*.105);gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}`,
  fragmentShader:SKY+`in vec3 P;flat in vec3 O,D;uniform vec3 cam;uniform float k,fogK;out vec4 o;
float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float n3(vec3 p){vec3 i=floor(p),f=p-i;f=f*f*(3.-2.*f);vec2 e=vec2(0,1);return mix(mix(mix(h3(i),h3(i+e.yxx),f.x),mix(h3(i+e.xyx),h3(i+e.yyx),f.x),f.y),mix(mix(h3(i+e.xxy),h3(i+e.yxy),f.x),mix(h3(i+e.xyy),h3(i+e.yyy),f.x),f.y),f.z);}
void main(){vec3 V=normalize(P-cam),w0=cam-O;float b=dot(V,D),d=dot(V,w0),e=dot(D,w0),q=max(1.-b*b,1e-4),t=max((b*e-d)/q,0.),s=max(e+b*t,0.);vec3 A=cam+V*t,B=O+D*s;
 float w=.95+s*.036,h=distance(A,B)/w,sn=sqrt(q),pol=.055+.20*rain+.13*storm+.34*neb;if(h>3.3)discard;
 float core=.72*exp(-h*h*1.7)+.24*exp(-h*h*.42)*smoothstep(3.3,2.,h),fase=.55+2.6*pow(max(-b,0.),5.)+.35*pow(max(b,0.),3.);
 float neb=.55+.9*n3(vec3(B.xz*.045+time*vec2(.32,.13),B.y*.09+time*.10))*n3(vec3(A*.16+vec3(time*.7,-time*.25*(1.+6.*rain),time*.3)))*1.6;
 float L=core*fase*neb*pol/(w*(.10+sn))*exp(-s*(.0030+fogK*1.3+rain*.0042)-t*fogK*.7)*(1.+1.6*exp(-s*.07))*smoothstep(0.,16.,t);
 o=vec4(mix(vec3(1.,.90,.68),vec3(.92,.94,1.),rain*.4)*.9*(1.-exp(-L*k*1.05)),0.);}`});
 {const g=new T.PlaneGeometry(1,2,40,2);g.translate(.5,0,0);for(const q of[0,Math.PI]){const m=bm.clone();for(const k in SKU)m.uniforms[k]=SKU[k];m.uniforms.cam=uCam;m.uniforms.fogK=uFog;const b=new T.Mesh(g,m);b.frustumCulled=false;b.renderOrder=6;b.position.copy(PORT.lamp);land.add(b);beams.push([b,q])}}
 // lente di Fresnel: otto pannelli ad anelli di vetro che girano col fascio; di giorno riflette il cielo, di notte brilla il pannello rivolto a chi guarda
 {const pr=[[.60,-1.32],[.64,-1.30]],n=5,z=(y0,y1,r0,r1,su)=>{for(let i=0;i<n;i++){const a=i/n,b=(i+1)/n,ya=lerp(y0,y1,a),yb=lerp(y0,y1,b),ra=lerp(r0,r1,a),rb=lerp(r0,r1,b);su?pr.push([ra+.09,ya+.01],[rb-.02,yb-.01]):pr.push([ra-.02,ya+.01],[rb+.09,yb-.01])}};z(-1.28,-.46,.62,.93,0);pr.push([.98,-.44],[1.07,-.26],[1.12,0],[1.07,.26],[.98,.44]);z(.46,1.28,.93,.62,1);pr.push([.64,1.30],[.60,1.32]);
  const g=new T.LatheGeometry(pr.map(p=>new T.Vector2(...p)),8).toNonIndexed();g.computeVertexNormals();
  const m=new T.ShaderMaterial({glslVersion:T.GLSL3,side:T.DoubleSide,uniforms:{...SKU,cam:uCam,a:{value:0},k:{value:0},ro:{value:land.rotation.y+Math.PI/8}},vertexShader:'uniform float a,ro;out vec3 N,P,L;void main(){float c=cos(a+ro),s=sin(a+ro);mat3 R=mat3(c,0,s,0,1,0,-s,0,c);L=position;vec3 p=R*position;P=(modelMatrix*vec4(p,1.)).xyz;N=mat3(modelMatrix)*(R*normal);gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}',
   fragmentShader:SKY+`in vec3 N,P,L;uniform vec3 cam;uniform float k,a;out vec4 o;void main(){vec3 V=normalize(cam-P),n=normalize(N);n*=sign(dot(n,V));float f=.06+.94*pow(1.-abs(dot(n,V)),4.);vec3 R=reflect(-V,n);
 vec3 c=mix(fogC(-V)*vec3(.20,.30,.27)+cAmb*.05,fogC(R)*(.6+.8*max(R.y,0.)),f)+cSun*pow(max(dot(R,sunDir),0.),60.)*3.;float an=atan(L.z,L.x),pan=abs(fract(an*8./6.2831853)-.5)*2.;c*=1.-.75*smoothstep(.90,.97,pan);
 vec2 d=vec2(cos(a),sin(a)),v=normalize(V.xz);float al=abs(dot(d,v)),oc=exp(-L.y*L.y*2.2);c+=vec3(1.,.80,.46)*k*(.55+.45*abs(dot(n,V)))*(.35+1.1*oc+16.*pow(al,60.)*oc);o=vec4(c,1.);}`});for(const k in SKU)m.uniforms[k]=SKU[k];m.uniforms.cam=uCam;
  PORT.lente=new T.Mesh(g,m);PORT.lente.position.copy(PORT.lamp);land.add(PORT.lente)}
 PORT.glare=glowS([1.5,1.35,1.05],30,0);PORT.glare.position.copy(PORT.lamp);land.add(PORT.glare);
 // barche all'ormeggio: gozzi, vele e lampare
 if(!await flo||!FLOTTA.ormeggia())[['gozzo0',-52,-38.6,.2],['gozzo1',-45.6,-39,-.1],['gozzo2',-60,-24,1.2],['gozzo3',52,-39,.1],['gozzo4',60,-38.6,-.15],['gozzo1',66,-22,-1.3],['gozzo3',-61,-6,1.5],['gozzo0',64,-2,-1.4],['gozzo2',-48.8,-38.4,.06],['gozzo4',56,-38.8,-.05],['gozzo3',-40.5,-22,.9],['gozzo1',44,-20,-.7],
  ['vela0',70,-32,-1.32],['vela1',74.5,-13,-1.4],['vela1',-70,-33,1.36],['vela0',66,12,-1.7],['lampara0',-33,-39.4,1.57],['lampara1',37,-39.4,-1.57],['lampara1',-66,14,1.9]].forEach(([n,x,z,r],i)=>{const m=new T.Mesh(GE[n],barcaM);m.position.set(x,.05,z);m.rotation.y=r;m.userData={g:LG?.barche[n],r,q:i*1.7,k:n[0]==='g'?1:n[0]==='v'?.62:.5};land.add(m);gozzi.push(m)});
 [uTC.value,uTN.value,uAC.value,uAN.value,uTM.value]=await tx;if(mobile)await compila(land);PORT.ready=1;return PORT})();
{const g=new T.Group();g.rotation.y=land.rotation.y;shScena.add(g);shScena.userData.m=new T.ShaderMaterial({glslVersion:T.GLSL3,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:1.6,polygonOffsetUnits:3,vertexShader:'void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'out vec4 o;void main(){o=vec4(1);}'})}
/* La mappa copre paese e moli; si rifa' solo quando il sole si e' spostato di un quarto di grado */
function ombreSole(){if(!PORT?.ready||!boschi)return;if(sunDir.dot(shSun)>.99999&&uSO.value)return;shSun.copy(sunDir);const c=shCamS,m=new T.Matrix4(),lo=V3(1e9,1e9,1e9),hi=V3(-1e9,-1e9,-1e9);c.position.set(0,0,0);c.lookAt(t1.copy(sunDir).negate());c.updateMatrixWorld();const inv=c.matrixWorld.clone().invert();
 for(const X of[-165,205])for(const Z of[-178,60])for(const Y of[-1,62])if(!(Z>0&&Y>20)){t2.copy(HB(X,Z,Y)).applyMatrix4(inv);lo.min(t2);hi.max(t2)}
 for(const[X,Z,Y]of[[-92,-172,104],[-66,-184,121],[-14,-182,88]]){t2.copy(HB(X,Z,Y)).applyMatrix4(inv);lo.min(t2);hi.max(t2)} // il castello sta piu' in alto del paese
 c.left=lo.x;c.right=hi.x;c.bottom=lo.y;c.top=hi.y;c.near=-hi.z-260;c.far=-lo.z+40;c.updateProjectionMatrix();const k=R.shadowMap.needsUpdate;R.shadowMap.needsUpdate=false;R.setRenderTarget(shSole);R.clear();R.render(shScena,c);R.setRenderTarget(null);R.shadowMap.needsUpdate=k;
 uSM.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(m.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse));uSS.value=shSole.depthTexture;uSO.value=1}
/* Scogli: vicino alla camera la forma con piu' triangoli */
let msP=V3(1e9,0,0);function massiStep(){t1.copy(camera.position);land.worldToLocal(t1);if(t1.distanceToSquared(msP)<36)return;msP.copy(t1);for(const{l,im:[v,q]}of massi){let a=0,b=0;const N=mobile?Math.min(TQ.s,v.instanceMatrix.count):v.instanceMatrix.count,vd=mobile?1600:4900,md=mobile?TQ.sd*TQ.sd:1e12,put=(m,i,k)=>{m.setMatrixAt(i,k.m);m.instanceColor.setXYZ(i,k.t,k.l,0)};for(const k of l){const d=k.p.distanceToSquared(t1);if(d<vd&&a<N)put(v,a++,k);else if(d<md)put(q,b++,k)}v.count=a;q.count=b;for(const m of[v,q]){m.instanceMatrix.needsUpdate=true;m.instanceColor.needsUpdate=true}}}
/* Moli e costa per le collisioni: distanza con segno in coordinate del porto (negativa = a terra) */
/* coastZ, moli e isole vengono dal mondo (mondi.js) */
const SEGS=[];{const M=MND.moli;M.forEach((m,j)=>{for(let i=0;i<4;i++){const[a,b]=[m[i],m[i+1]],dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz),s=j?1:-1,nx=dz/l*s*2.2*(j?1:-1)*(j?1:-1),nz=-dx/l*s*2.2;SEGS.push([a[0]+nx,a[1]+(i===3?0:nz),b[0]+(i===3?0:nx),b[1]+(i===3?0:nz)])}})}
const ISOLE=MND.isole; // x, z, raggio
const shoreD=(X,Z)=>{let s=Z-coastZ(X);for(const[a,b,r]of ISOLE)s=Math.min(s,Math.hypot(X-a,Z-b)-r);for(const[a,b,c,d]of SEGS){const x=c-a,z=d-b,t=clamp(((X-a)*x+(Z-b)*z)/(x*x+z*z),0,1);s=Math.min(s,Math.hypot(X-a-x*t,Z-b-z*t)-6.4)}return s};
uCp.value.forEach((v,i)=>{const[a,b,c,d]=SEGS[i],p=HB(a,b),q=HB(c,d);v.set(p.x,p.z,q.x,q.z)});

/* ───────── Gabbiani: ognuno vola per conto suo (virate, planate, battute, tuffi), si posa, e segue chi pesca arrivando da terra uno alla volta ───────── */
const NG=mobile?38:62,gA=new Float32Array(NG*4),gB=new Float32Array(NG*4),gC=new Float32Array(NG*2);
const gullG=(()=>{const g=new T.InstancedBufferGeometry(),P=[],C=[],NN=[],put=(q,k,n)=>{P.push(...q);C.push(...k);NN.push(...n)},tri=(a,b,c)=>{put(...a);put(...b);put(...c)},quad=(a,b,c,d)=>{tri(a,b,c);tri(a,c,d)};
 // corpo a fuso, testa, becco giallo, coda a ventaglio
 const Rg=[[-.42,.010,.01],[-.33,.030,.012],[-.22,.052,.008],[-.10,.074,0],[.02,.084,-.004],[.13,.078,0],[.22,.060,.012],[.27,.047,.026],[.31,.046,.036],[.345,.040,.040],[.37,.022,.036],[.40,.014,.031],[.425,.006,.024]],W=[.80,.82,.83],G1=[.20,.235,.275],nA=10,
  pt=(i,a)=>{const[z,r,y]=Rg[i],s=Math.sin(a),c=Math.cos(a),oc=i===9&&Math.abs(Math.abs(a)-Math.PI*.4)<.33;return[[s*r,y+c*r*.95,z],i>9?[.74,.50,.07]:oc?[.02,.02,.02]:c>.45&&z<.08&&z>-.32?G1:W,[s,c,i>8?.5:0]]};
 for(let i=0;i<Rg.length-1;i++)for(let k=0;k<nA;k++){const a=k*2*Math.PI/nA-Math.PI,b=a+2*Math.PI/nA;quad(pt(i,a),pt(i,b),pt(i+1,b),pt(i+1,a))}
 for(let i=0;i<5;i++){const a=(i-2.5)*.17,b=(i-1.5)*.17,q=(a,l)=>[[Math.sin(a)*l,.012,-.30-Math.cos(a)*l+.06],W,[0,1,0]];quad(q(a,.02),q(b,.02),q(b,.23),q(a,.23))}
 // ala: due falde, sopra grigia con bordo bianco e punta nera, sotto chiara
 const LE=x=>x<.40?.10+.085*Math.sin(x/.40*Math.PI*.5)+.02*x:.193-.36*Math.pow((x-.40)/.55,1.55),TE=x=>x<.40?-.115+.035*x/.4:-.080-.105*Math.pow((x-.40)/.55,1.2),nS=11,nC=3;
 for(const s of[-1,1])for(const f of[1,-1])for(let i=0;i<nS;i++)for(let j=0;j<nC;j++){const v=(i,j)=>{const x=.04+.91*i/nS,t=j/nC,z=lerp(LE(x),TE(x),t),cam=.016*Math.sin(Math.PI*Math.min(1,t*1.5))*(1-x*.6),pu=x>.74,w=t>.8||x<.02;return[[s*x,.045+cam+f*.0035,z],pu?(x>.90&&t<.8?[.72,.73,.74]:[.035,.035,.04]):f>0?(w?W:G1):[.70,.73,.75],[-s*.08,f,f>0?.2*(.5-t):.1]]},a=v(i,j),b=v(i+1,j),c=v(i+1,j+1),d=v(i,j+1);quad(a,b,c,d)}
 for(const[n,a]of[['nor',NN],['position',P],['col',C]])g.setAttribute(n,new T.Float32BufferAttribute(a,3));for(const[n,a,k]of[['ga',gA,4],['gb',gB,4],['gc',gC,2]])g.setAttribute(n,new T.InstancedBufferAttribute(a,k).setUsage(T.DynamicDrawUsage));g.instanceCount=NG;return g})();
const gulls=new T.Mesh(gullG,new T.ShaderMaterial({glslVersion:T.GLSL3,side:T.DoubleSide,uniforms:{...SKU,...LGT,cam:uCam,fogK:uFog},vertexShader:`in vec3 col,nor;in vec4 ga,gb;in vec2 gc;uniform vec3 cam;out vec3 C,P,N;out float wi;void main(){if(ga.w<=0.){gl_Position=vec4(2,2,2,1);return;}
 float h=gb.x,pi=gb.y,ro=gb.z,ph=gb.w;vec3 f=vec3(sin(h)*cos(pi),sin(pi),cos(h)*cos(pi)),r0=vec3(cos(h),0.,-sin(h)),u0=cross(f,r0),r=r0*cos(ro)-u0*sin(ro),u=cross(f,r);
 vec3 q=position,m=nor;float ax=abs(q.x),s=sign(q.x);wi=step(.085,ax);
 if(wi>.5){float a=mix(.13+.05*gc.x,.10+.60*sin(ph),gc.x),b=mix(-.07,-.10+.72*sin(ph-1.05),gc.x),i=min(ax,.40)-.04,e=max(ax-.40,0.);float tw=gc.x*.35*cos(ph)*ax;q.y+=tw*q.z;vec3 w=vec3(s*(.04+i*cos(a)+e*cos(b)),q.y+i*sin(a)+e*sin(b),q.z-e*.10*gc.x*max(0.,-sin(ph)));
  vec3 z=vec3(s*(.055+.035*smoothstep(0.,.5,ax)),.035+.05*(1.-ax)-.02*step(0.,-q.z),-.02+q.z*.55-ax*.42);float k=ax>.40?b:a;m=mix(vec3(nor.x-s*sin(k)*sign(nor.y),nor.y,nor.z),vec3(s*.8*sign(nor.y),.5*sign(nor.y),0.),gc.y);q=mix(w,z,gc.y);}
 P=ga.xyz+(r*q.x+u*q.y+f*q.z)*ga.w;m=normalize(m);N=r*m.x+u*m.y+f*m.z;C=col;gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}`,
 fragmentShader:SKY+LIGHTS+`in vec3 C,P,N;in float wi;uniform vec3 cam;uniform float fogK;out vec4 o;void main(){vec3 V=cam-P;float d=length(V);V/=d;vec3 n=normalize(N);if(dot(n,V)<0.)n=-n;float s=max(dot(n,sunDir),0.),b=max(dot(-n,sunDir),0.)*wi;
 vec3 c=C*(sky(vec3(0,1,0),7.)*(.60+.40*n.y)+fogC(-V)*.30+cSun*(s*.34+b*.17+pow(max(dot(-V,sunDir),0.),4.)*.08)*(1.1-storm)+cFl*flash.w*.2);vec3 fd=vec3(0);if(d<90.)for(int i=0;i<3;i++){vec3 l;vec3 q=lampAt(i,P,l);fd+=q*(.25+.75*max(dot(n,l),0.));}c+=C*fd*.3;o=vec4(mix(c,fogC(-V),1.-exp(-pow(d*fogK,1.15))),1.);}`}));
gulls.frustumCulled=false;gulls.visible=false;scene.add(gulls);
/* stati: 0 assente, 1 gira attorno a un centro, 2 segue la barca, 3 tuffo, 4 posato, 5 se ne va, 6 va a posarsi */
const GU=Array.from({length:NG},(_,i)=>({i,p:V3(),c:V3(),q:V3(),h:0,tr:0,b:0,vy:0,sp:9,f:rnd(6.28),am:0,ch:0,st:0,t:0,r:12,y:10,d:i%2?1:-1,s:rnd(1.28,1.02),k:null,w:rnd(6.28)}));
const GAB=G.gab={n:0,p:V3(),r:13,tuffi:0,t:2,y:0},posti=[];
{const pun=(a,b,t)=>[lerp(a[0],b[0],t),lerp(a[1],b[1],t)];for(const m of MND.moli.flatMap(m=>[[m[2],m[3]],[m[3],m[4]]]))for(let i=1;i<6;i++){const[x,z]=pun(m[0],m[1],i/6);posti.push([x+rs(.8,-.8),2.02,z+rs(.8,-.8),0])}for(const[x,z]of[[-22,-14],[-28,-9],[31,4],[27,-16],[-38,10],[42,20],[-15,20],[-40,-8]])posti.push([x,.03,z,1])}
const nasce=(g,x,y,z,st)=>{g.p.set(x,y,z);g.st=st;g.h=rnd(6.28);g.tr=g.vy=g.b=g.ch=0;g.am=.5;g.sp=9;g.t=rnd(40,8)};
const stormi={zero(){for(const g of GU){g.st=0;g.k=null}GAB.n=0;GAB.t=3},
 porto(n=15){for(let i=0;i<n;i++){const g=GU[i],q=posti[(i*5)%posti.length],w=HB(q[0],q[2]);if(i%2){nasce(g,w.x,q[1],w.z,4);g.ch=1;g.am=0;g.q.set(w.x,q[1],w.z);g.ma=q[3];g.t=rnd(90,12)}else{const c=HB(rnd(40,-40),rnd(30,-40));g.c.set(c.x,0,c.z);g.r=rnd(34,14);g.y=rnd(24,9);const a=rnd(6.28);nasce(g,c.x+Math.cos(a)*g.r,g.y,c.z+Math.sin(a)*g.r,1)}g.k='porto'}},
 banco(q,i0,n){for(let i=i0;i<i0+n&&i<NG;i++){const g=GU[i],a=rnd(6.28);g.c.set(q.x,0,q.z);g.r=q.r*rnd(1,.35);g.y=rnd(20,7);nasce(g,q.x+Math.cos(a)*g.r,g.y,q.z+Math.sin(a)*g.r,1);g.k=q}},
 via(k){for(const g of GU)if(g.k===k&&g.st===1){g.st=5;g.k=null}}};
const wrapA=a=>Math.atan2(Math.sin(a),Math.cos(a));
function gabbianiStep(dt){if(!gulls.visible)return;dt=Math.min(dt,.05);const F=GAB.p,cam=camera.position;let n=0;for(const g of GU)if(g.st===2||g.st===3)n++;
 // chi pesca attira i gabbiani: ne arriva uno ogni pochi secondi, da terra o dal banco vicino
 if((GAB.t-=dt)<0){GAB.t=rnd(4.6,1.5)*(n<3?1.3:1);
  if(n<GAB.n){let g=GU.find(q=>q.st===1&&q.k&&q.k!=='porto'&&q.p.distanceTo(F)<170);if(g&&Math.random()<.6){g.st=2;g.k=null}else if(g=GU.find(q=>q.st===0)){const a=Math.atan2(-F.x,-F.z)+rnd(1,-1),d=rnd(380,260);nasce(g,F.x+Math.sin(a)*d,rnd(38,14),F.z+Math.cos(a)*d,2);g.h=a+Math.PI;g.sp=12}if(g&&g.st===2){g.r=GAB.r*rnd(1.5,.55);g.y=rnd(13,5);g.d=Math.random()<.5?1:-1}}
  else if(n>GAB.n+2){const g=GU.find(q=>q.st===2);if(g)g.st=5}
  if(GAB.tuffi>0&&Math.random()<GAB.tuffi){const l=GU.filter(q=>q.st===2&&q.p.distanceTo(F)<GAB.r*2.2&&q.p.y>4);if(l.length){const g=l[Math.random()*l.length|0];g.st=3;g.t=6;g.q.set(F.x+rnd(3.5,-3.5),GAB.y,F.z+rnd(3.5,-3.5))}}}
 for(const g of GU){const p=g.p,i=g.i;if(!g.st){gA[i*4+3]=0;continue}g.t-=dt;const T0=time+g.w*7;
  if(g.st===4){if(g.ma)p.y=.02+.05*Math.sin(time*1.25+g.w);g.am+=(0-g.am)*dt*5;g.ch=Math.min(1,g.ch+dt*2.2);g.b*=1-dt*5;g.vy=0;g.sp=0;if(g.t<=0||p.distanceToSquared(B.p)<190){g.st=1;g.t=rnd(55,18);g.vy=2.4;g.sp=4.5;const c=HB(rnd(40,-40),rnd(30,-40));g.c.set(c.x,0,c.z);g.r=rnd(34,14);g.y=rnd(24,9)}}
  else{let tx,ty,tz,vt=9.2,mx=1.15;
   if(g.st===3){tx=g.q.x;tz=g.q.z;ty=g.q.y;vt=14;mx=2.8;const e=Math.hypot(tx-p.x,tz-p.z);if(e>9)ty=Math.max(ty,p.y-.6*dt);if(p.y<GAB.y+.35||g.t<0){if(g.t>0&&!mobile||Math.random()<.5)for(let k=0;k<9;k++)emit(p.x+rnd(.3,-.3),GAB.y+.1,p.z+rnd(.3,-.3),rnd(1.4,-1.4),rnd(3.4,1),rnd(1.4,-1.4),rnd(.9,.4),1);g.st=2;g.vy=3.2;g.sp=6;g.t=rnd(20,8)}}
   else if(g.st===5){const a=Math.atan2(-p.x,-p.z);tx=p.x+Math.sin(a)*60;tz=p.z+Math.cos(a)*60;ty=26;vt=11.5;if(p.distanceTo(cam)>330&&Math.hypot(p.x,p.z)>220){g.st=0;continue}if(Math.hypot(p.x,p.z)<60){g.st=1;g.k='porto';g.c.set(0,0,0);g.r=28;g.y=14}}
   else if(g.st===6){tx=g.q.x;tz=g.q.z;const e=Math.hypot(tx-p.x,tz-p.z);ty=g.q.y+Math.min(9,e*.28);vt=lerp(3.2,9,clamp(e/26,0,1));mx=2.2;if(e<.9&&p.y<g.q.y+.8){g.st=4;p.copy(g.q);g.t=rnd(80,22);continue}if(g.t<0){g.st=1;g.t=30}}
   else{const c=g.st===2?F:g.c,ax=p.x-c.x,az=p.z-c.z,e=Math.hypot(ax,az),R0=g.r*(1+.35*Math.sin(T0*.23)),a=Math.atan2(ax,az)+g.d*(e>R0*2.2?0:.75);tx=c.x+Math.sin(a)*R0*(e>R0*2.2?.6:1);tz=c.z+Math.cos(a)*R0*(e>R0*2.2?.6:1);ty=(g.st===2?B.p.y+1:0)+g.y*(1+.35*Math.sin(T0*.31+1));if(g.st===2){vt=clamp(8.6+(e-R0)*.05+Math.abs(B.spd)*.35,8.4,15);const q=Math.hypot(p.x-B.p.x,p.z-B.p.z);if(q<6)ty=Math.max(ty,B.p.y+13.5)}
    if(g.st===1&&g.k==='porto'&&g.t<0){const l=posti.filter(q=>{const w=HB(q[0],q[2]);return!GU.some(o=>o!==g&&(o.st===4||o.st===6)&&Math.hypot(o.q.x-w.x,o.q.z-w.z)<1.6)&&Math.hypot(w.x-B.p.x,w.z-B.p.z)>17});if(l.length){const q=l[Math.random()*l.length|0],w=HB(q[0],q[2]);g.q.set(w.x,q[1],w.z);g.ma=q[3];g.st=6;g.t=26}else g.t=12}}
   for(const o of GU)if(o.i<i&&o.st&&o.st!==4&&Math.abs(o.p.x-p.x)<2.2&&Math.abs(o.p.z-p.z)<2.2&&Math.abs(o.p.y-p.y)<1.6)ty+=o.p.y<p.y?2:-1.5;
   const gu=cur*cur,e=wrapA(Math.atan2(tx-p.x,tz-p.z)-g.h);g.tr+=(clamp(e*1.5,-mx,mx)+gu*.5*Math.sin(T0*2.3)-g.tr)*(1-Math.exp(-dt*2.6));g.h+=g.tr*dt;g.sp+=(vt-g.sp)*(1-Math.exp(-dt*.9));
   const vy=clamp((ty-p.y)*.5,g.st===3?-11:-3.2,2.8)+gu*1.4*Math.sin(T0*1.9);g.vy+=(vy-g.vy)*(1-Math.exp(-dt*(g.st===3?4:1.5)));p.x+=Math.sin(g.h)*g.sp*dt;p.z+=Math.cos(g.h)*g.sp*dt;p.y=Math.max(p.y+g.vy*dt,g.st===3?GAB.y+.2:g.st===6?g.q.y+.02:Math.hypot(p.x-B.p.x,p.z-B.p.z)<60&&g.st===2?B.p.y+1.6:.6);
   const need=g.st===3?0:g.vy>.35||g.sp<vt-1.2||g.st===6&&g.sp<6?1:Math.sin(T0*.55)>.55?.8:0;g.am+=(need-g.am)*(1-Math.exp(-dt*3));g.ch+=((g.st===3?.55:0)-g.ch)*(1-Math.exp(-dt*5));g.b+=(clamp(-g.tr*g.sp*.085,-1.05,1.05)-g.b)*(1-Math.exp(-dt*3.5));g.f+=dt*(g.st===6?17:12.2)*(.35+.65*g.am)}
  gA[i*4]=p.x;gA[i*4+1]=p.y+(g.st===4?.05:0);gA[i*4+2]=p.z;gA[i*4+3]=g.s;gB[i*4]=g.h;gB[i*4+1]=g.st===4?.12:clamp(Math.atan2(g.vy,Math.max(4,g.sp))*.8+(g.st===6?.35:0),-1.2,.7);gB[i*4+2]=g.b;gB[i*4+3]=g.f;gC[i*2]=g.am;gC[i*2+1]=g.ch}
 for(const k of['ga','gb','gc'])gullG.attributes[k].needsUpdate=true}

/* ───────── Boa della zona, zattera, rete, casse ───────── */
const gear=new T.Group();gear.visible=false;scene.add(gear);
const buoyM=new T.Mesh(mb([[cyg(.95,.95,.7,20),{c:'#d9a514'}],[cyg(.98,.98,.16,20),{p:[0,-.02,0],c:'#15181a'}],[cyg(.5,.9,.5,20),{p:[0,.6,0],c:'#d9a514'}],...[0,1,2].map(i=>[cyg(.035,.05,2.5,6),{p:[Math.cos(i*2.094)*.24,1.9,Math.sin(i*2.094)*.24],r:[Math.sin(i*2.094)*-.12,0,Math.cos(i*2.094)*.12],c:'#c89a16'}]),[bxg(.7,.5,.03),{p:[0,2.5,0],r:[0,.8,0],c:'#9aa2a4'}],[bxg(.03,.5,.7),{p:[0,2.5,0],r:[0,.8,0],c:'#9aa2a4'}],[cyg(.26,.26,.12,12),{p:[0,3.15,0],c:'#15181a'}],[spg(.17,10,8),{p:[0,3.32,0],c:[1,.8,.3],k:5}]]),landMat(3));buoyM.scale.setScalar(1.5);gear.add(buoyM);
const buoyL=glowS([1.6,1.1,.35],8,0);buoyL.position.y=5;buoyM.add(buoyL);buoyL.position.y=3.3;buoyL.scale.setScalar(6);
/* Naufrago di ripiego, se naufraghi.json non arriva: busto con giubbotto a cuscinetti, testa con cappuccio, braccia alzate; b = gomiti */
const person=(x,z,ry,c,b=1)=>{const R=(px,pz)=>[x+px*Math.cos(ry)+pz*Math.sin(ry),z-px*Math.sin(ry)+pz*Math.cos(ry)],at=(px,y,pz)=>{const[a,q]=R(px,pz);return[a,y,q]},J='#c9430f';
 return[[cyg(.15,.19,.60,12),{p:at(0,.93,0),c}],[bxg(.34,.38,.12),{p:at(0,1.03,.13),r:[0,ry,0],c:J}],[bxg(.35,.05,.13),{p:at(0,1.02,.135),r:[0,ry,0],c:'#f4f6f0'}],[bxg(.30,.36,.10),{p:at(0,1.03,-.13),r:[0,ry,0],c:J}],[tog(.13,.055,8,16),{p:at(0,1.25,0),r:[Math.PI/2,0,0],c:J}],
 [spg(.115,14,10),{p:at(0,1.42,.02),s:[.92,1.12,1],c:'#b98768'}],[spg(.135,14,10),{p:at(0,1.46,-.02),s:[1,1.02,1],c}],
 ...[-1,1].flatMap(q=>b>0?[[cyg(.045,.055,.34,9),{p:at(q*.27,1.32,.05),r:[0,ry,-q*.75],c}],[cyg(.038,.045,.34,9),{p:at(q*.42,1.58,.07),r:[0,ry,-q*.12],c}],[spg(.05,9,7),{p:at(q*.44,1.77,.08),c:'#b98768'}]]:[[cyg(.045,.055,.36,9),{p:at(q*.23,1.06,.10),r:[-.5,ry,q*.25],c}],[spg(.05,9,7),{p:at(q*.20,.92,.24),c:'#b98768'}]])]};
/* Zattera: qui solo il gruppo, forma e persone le fa naufraghi.js alla prima uscita con un SOS */
const raft=new T.Group();raft.visible=false;gear.add(raft);
/* Accende o spegne il porto e lo anima */
function portOn(v){land.visible=!!v;gear.visible=gulls.visible=!!v;SEA.hb.value.set(0,0,62,v?480:0);SEA.hs.value.copy(seaD);if(!v){G.mir=0;uHm.value=0;SEA.rw.value.z=0}}
/* Trenino a tre casse sul viadotto: passa ogni tanto e sparisce nelle gallerie; G.di('treno',posizione,secondi) avvisa quando sbuca */
const treno={g:null,t:14,s:0,on:0,v:11};
function trenoFai(){const c=(testa)=>{const l=[[bxg(2.7,1.15,9.7),{p:[0,1.28,0],c:'#5a3a2c'}],[bxg(2.72,.10,9.72),{p:[0,1.88,0],c:'#c9b27c'}],[bxg(2.7,1.25,9.7),{p:[0,2.50,0],c:'#d3c096'}],[bxg(2.5,.24,9.6),{p:[0,3.22,0],c:'#8b9092'}],[bxg(1.9,.16,9.4),{p:[0,3.40,0],c:'#777d80'}],[bxg(2.2,.5,8.6),{p:[0,.56,0],c:'#1d2124'}],[bxg(.7,.3,2.2),{p:[0,3.55,-1.5],c:'#6b7072'}]];
 for(const z of[-3.3,3.3]){l.push([bxg(1.9,.42,2.5),{p:[0,.42,z],c:'#17191b'}]);for(const q of[-.85,.85])l.push([cyg(.42,.42,1.62,12),{p:[0,.42,z+q],r:[0,0,Math.PI/2],c:'#3a3d3f'}])}
 for(let i=0;i<7;i++)if(!testa||i<6)l.push([bxg(2.76,.78,.92),{p:[0,2.46,-3.95+i*1.24],c:'#8a6c42',k:5}]);for(const z of(testa?[3.55,-4.45]:[-4.45,4.45]))l.push([bxg(2.77,1.95,.62),{p:[0,1.98,z],c:'#43291f'}]);
 if(testa){l.push([bxg(2.2,.86,.06),{p:[0,2.52,4.86],c:'#0c1114'}],[bxg(2.72,.22,.10),{p:[0,1.62,4.86],c:'#b3271d'}],[bxg(2.3,.34,.4),{p:[0,.62,4.9],c:'#23282a'}]);for(const x of[-.92,.92])l.push([cyg(.15,.15,.1,12),{p:[x,1.36,4.88],r:[Math.PI/2,0,0],c:'#ffe9c4',k:5}]);l.push([cyg(.12,.12,.1,10),{p:[0,3.12,4.84],r:[Math.PI/2,0,0],c:'#ffe9c4',k:5}])}
 else for(const s of[-1,1])l.push([bxg(.05,.05,1.5),{p:[0,3.98,s*.52],r:[s*.62,0,0],c:'#a03a2c'}],[bxg(.05,.05,1.5),{p:[0,4.72,s*.48],r:[-s*.68,0,0],c:'#a03a2c'}],[bxg(1.5,.05,.12),{p:[0,5.02,s*.10],c:'#2a2c2e'}]);const g=mb(l),N=g.attributes.normal,P=g.attributes.position,v=V3();for(let i=0;i<N.count;i++){v.fromBufferAttribute(N,i);if(Math.abs(v.x)>.9){v.y+=(P.getY(i)-1.9)*.16;v.z+=P.getZ(i)*.035;v.normalize();N.setXYZ(i,v.x,v.y,v.z)}}return g},t=c(1),m=c(0),g=treno.g=new T.Group();
 [t,m,t].forEach((x,i)=>{const q=new T.Mesh(x,barcaM);q.userData.d=(1-i)*10.1;q.userData.r=i===2?Math.PI:0;g.add(q)});treno.luce=glowS([1.5,1.3,.95],5,0);g.add(treno.luce);land.add(g);g.visible=false}
function trenoStep(dt,nt){const q=PORT.treno;if(!q||q.length<11)return;if(!treno.on){if((treno.t-=dt)>0)return;if(!treno.g)trenoFai();treno.on=treno.on2=treno.on2===1?-1:1;treno.s=treno.on>0?q[9]-26:q[10]+26;treno.g.visible=true;G.di('treno',HB((q[0]+q[3])/2,(q[2]+q[4])/2,q[1]),(q[10]-q[9]+30)/treno.v)}
 const d=treno.on;treno.s+=d*dt*treno.v;if(d>0?treno.s>q[10]+30:treno.s<q[9]-30){treno.on=0;treno.t=rs(105,55);treno.g.visible=false;return}
 for(const m of treno.g.children){const u=m.userData;if(u.d===undefined)continue;const s=treno.s+u.d*d,a=q[8]-s/q[7];m.visible=s>q[9]-11&&s<q[10]+11;m.position.set(q[5]+Math.cos(a)*q[7],q[1],q[6]+Math.sin(a)*q[7]);m.rotation.y=Math.atan2(Math.sin(a),-Math.cos(a))+(d<0?Math.PI:0)+u.r;if(u.r===0&&u.d>0){treno.luce.position.set(m.position.x+Math.sin(m.rotation.y)*5.3,q[1]+1.5,m.position.z+Math.cos(m.rotation.y)*5.3);treno.luce.material.opacity=m.visible?Math.min(1,nt*.9):0}}}
let beamA=0;const FASCIO=4.4;
function portStep(dt){if(!land.visible||!PORT)return;const c=camera.position,dC=Math.hypot(c.x,c.z);G.mir=dC<250?1:0;beamA+=dt*1.05;const nt=townS*Math.min(1,nkS*6);
 const fg=Math.exp(-c.distanceTo(t1.copy(PORT.lamp).applyMatrix4(land.matrixWorld))*uFog.value*.55);
 for(const[b,q]of beams){b.material.uniforms.a.value=beamA+q;b.material.uniforms.k.value=nt*FASCIO;b.visible=nt>.03&&townS>.3}{const u=PORT.lente.material.uniforms;u.a.value=beamA;u.k.value=nt*1.6;PORT.lente.visible=c.distanceToSquared(t1)<4e5}
 {const az=Math.atan2(c.z-t1.z,c.x-t1.x);let k=0;for(const q of[0,Math.PI]){let e=az-beamA-q;e=Math.atan2(Math.sin(e),Math.cos(e));k=Math.max(k,.72*Math.exp(-e*e*420)+.28*Math.exp(-e*e*30))}const d=c.distanceTo(t1);PORT.glare.material.opacity=Math.min(1,(.10+1.4*k)*nt*fg);PORT.glare.scale.setScalar((9+34*k)*(1+d*.0022))}
 flashers.forEach((x,i)=>{const p=(time*.42+i*.5)%1,k=p<.16||(p>.28&&p<.44)?1:.06;x.material.opacity=Math.min(1,k*nt*1.3);const w=x.getWorldPosition(t2),d=c.distanceTo(w);x.scale.setScalar(4+d*.028)});
 {const e=Math.min(1,nkS*3.2+.10)*townS;PORT.halo.opacity=e*.40;PORT.halo.size=4.6;PORT.nuc.opacity=Math.min(1,e*1.5)}trenoStep(dt,nt);ombreSole();massiStep();gabbianiStep(dt);const mn=dC<(mobile?190:330);for(const m of minuti)m.visible=mn;
 if(FLOTTA.pronta)FLOTTA.passo(dt);else for(const g of gozzi){const u=g.userData,k=u.k;if(u.g){const d=c.distanceToSquared(g.getWorldPosition(t2));g.visible=d<14e4;if(!g.visible)continue;g.geometry=u.g[d>TQ.b*TQ.b*.25?1:0]}g.position.y=.04+.05*Math.sin(time*1.3+u.q)*k;g.rotation.set(.025*Math.sin(time*1.1*k+u.q)*k,u.r+.03*Math.sin(time*.4+u.q)*k,.05*Math.sin(time*1.5*k+u.q*2)*k)}}
/* Al largo gli alberi si diradano poco a poco: nella foschia non si nota e la scheda grafica respira */
G.bosco=d=>{const k=clamp(1.5-d/330,.4,1)*(mobile?TQ.al:1);if(boschi)boschi.geometry.instanceCount=Math.round(boschi.userData.n*k)};
G.mirFx=v=>{for(const x of flashers)x.scale.multiplyScalar(v?.42:1/.42);PORT.glare.visible=!v;PORT.halo.size=v?2.7:4.6;if(boschi)boschi.geometry.instanceCount=Math.round(boschi.userData.n*(v?.35:1)*(mobile?TQ.al:1));if(v)for(const m of minuti)m.visible=false};
G.dev={loadPort,HB,toH,land,SEA,raft,buoyM,stormi,GU,GAB,gulls,shoreD,portOn,portStep,gear,uTown,treno,PORT:()=>PORT};
