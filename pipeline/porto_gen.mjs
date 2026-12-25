/* Genera la geometria del porto (assi locali: X lungo la banchina, Z verso il largo, Y in alto, acqua a 0).
   Uso: node porto_gen.mjs <three.module.min.js> <cartella di uscita>. Poi porto_luce.py calcola ombre e lampioni e scrive porto.json */
import fs from 'fs';
const T=await import(process.argv[2]),OUT=process.argv[3];
let seed=20261;const rnd=(a=1,b=0)=>{seed=(seed*48271)%2147483647;return b+(a-b)*(seed/2147483647)};
const lerp=(a,b,t)=>a+(b-a)*t,clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)};
const hsh=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s)};
const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j,a=u*u*(3-2*u),b=v*v*(3-2*v);return lerp(lerp(hsh(i,j),hsh(i+1,j),a),lerp(hsh(i,j+1),hsh(i+1,j+1),a),b)};
const fbm=(x,y,o=4)=>{let s=0,a=.5,n=0;for(let i=0;i<o;i++){s+=a*vn(x,y);n+=a;x=x*2.03+7.1;y=y*2.03+3.7;a*=.5}return s/n};
const P=[],N=[],U=[],C=[],K=[],I=[],LAMPS=[];
const lin=h=>{const c=new T.Color(h);return[c.r,c.g,c.b]};
/* tipi: 0 intonaco e cemento, 1 roccia, 2 macchia mediterranea, 3 facciata, 4 legno e metallo verniciati, 5 lampada, 6 tegole */
function put(g,{p=[0,0,0],r=[0,0,0],s=[1,1,1],c='#808080',k=0,uv}={}){
 const m=new T.Matrix4().compose(new T.Vector3(...p),new T.Quaternion().setFromEuler(new T.Euler(...r)),new T.Vector3(...s)),nm=new T.Matrix3().getNormalMatrix(m),a=g.attributes,b=P.length/3,v=new T.Vector3(),n=new T.Vector3(),col=typeof c==='string'?lin(c):c;
 for(let i=0;i<a.position.count;i++){v.fromBufferAttribute(a.position,i);n.fromBufferAttribute(a.normal,i);const q=uv?uv(v.clone(),n.clone(),i,a.uv?[a.uv.getX(i),a.uv.getY(i)]:[0,0]):[0,0];v.applyMatrix4(m);n.applyMatrix3(nm);n.lengthSq()<1e-8?n.set(0,1,0):n.normalize();
  P.push(v.x,v.y,v.z);N.push(n.x,n.y,n.z);U.push(...q);C.push(...(typeof col==='function'?col(v,n):col));K.push(k)}
 if(g.index)for(const i of g.index.array)I.push(b+i);else for(let i=0;i<a.position.count;i++)I.push(b+i)}
const seg=(x,q=2.4)=>clamp(Math.ceil(x/q),1,60);
const box=(w,h,d,p,o={},q)=>put(new T.BoxGeometry(w,h,d,seg(w,q),seg(h,q),seg(d,q)),{p,...o});
const cyl=(a,b,h,p,o={},n=14)=>put(new T.CylinderGeometry(a,b,h,n,seg(h,2)),{p,...o});
const rod=(a,b,r,o={},n=6)=>{const A=new T.Vector3(...a),B=new T.Vector3(...b),d=B.clone().sub(A),L=d.length(),g=new T.CylinderGeometry(r,r,L,n,1);g.applyQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0,1,0),d.normalize()));put(g,{p:A.add(B).multiplyScalar(.5).toArray(),...o})};
function surf(nu,nv,f,o={}){const pos=[],ix=[],uv=[];for(let i=0;i<=nu;i++)for(let j=0;j<=nv;j++){pos.push(...f(i/nu,j/nv));uv.push(i/nu,j/nv)}for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const a=i*(nv+1)+j,b=a+nv+1;o.flip?ix.push(a,a+1,b,b,a+1,b+1):ix.push(a,b,a+1,b,b+1,a+1)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();if(o.flat){const q=g.toNonIndexed();q.computeVertexNormals();put(q,o)}else put(g,o)}

/* ── Costa e colline ── */
export const coast=x=>{const a=Math.abs(x),t=ss(72,112,a);return-46+t*(14*Math.sin(x*.021+1.3)+9*Math.sin(x*.047+.4)+5*Math.sin(x*.11))+64*Math.exp(-(((x+130)/30)**2))+38*Math.exp(-(((x-185)/46)**2))-120*ss(200,900,a)};
function H(x,z){const d=coast(x)-z,town=Math.exp(-((x/100)**2)),pr=Math.exp(-(((x+130)/40)**2))*ss(-90,-30,z);if(d<0)return-5*ss(0,-5,d)+.5*ss(-5,0,d);
 const dd=Math.max(0,d-lerp(0,27,town))*(1-.86*pr),cl=lerp(5,17,fbm(x*.012+3,1.7,2)),k=1-ss(.45,.9,town);
 return 1.35*ss(0,2.5,d)+k*cl*ss(-1,13,d+3*(fbm(x*.09,z*.09,2)-.5))+142*(1-Math.exp(-dd/250))*(.62+.76*fbm(x*.0042+9,z*.0042,3))+(14*(fbm(x*.021,z*.021,4)-.5)+4*(fbm(x*.09,z*.09,3)-.5))*ss(0,70,dd)}
{const nu=132,nv=52,X=u=>{const q=u*2-1;return Math.sign(q)*(Math.abs(q)*170+Math.pow(Math.abs(q),3)*1050)},D=v=>v<.08?lerp(-7,0,v/.08):Math.pow((v-.08)/.92,2.1)*640;
 surf(nu,nv,(u,v)=>{const x=X(u),d=D(v),z=coast(x)-d;return[x,H(x,z),z]},{flip:0,k:2,c:()=>[.5,.5,.5]})}
const homes=[],trees=[];
/* ── Banchina ── */
const QZ=-46,QY=1.6;
surf(64,7,(u,v)=>[lerp(-79,79,u),QY,lerp(QZ,-61,v)],{c:'#8d877b'});
surf(64,3,(u,v)=>[lerp(-79,79,u),lerp(-3,QY,v),QZ],{flip:1,c:'#7d786d'});
for(let i=0;i<72;i++)box(2.1,.34,.62,[-76.7+i*2.16,QY+.02,QZ-.22],{c:['#b1aca0','#a8a296','#b8b2a5'][i%3]});
for(let x=-72;x<=72;x+=9){cyl(.2,.26,.52,[x,QY+.42,QZ-.75],{k:4,c:'#23282a'});cyl(.33,.3,.14,[x,QY+.74,QZ-.75],{k:4,c:'#2b3032'})}
for(let x=-67.5;x<=68;x+=9){const g=new T.TorusGeometry(.42,.15,8,18);put(g,{p:[x,.75,QZ+.16],k:4,c:'#191b1c'});rod([x,1.12,QZ+.16],[x,1.7,QZ-.1],.025,{k:4,c:'#6b5f49'},4)}
for(const x of[-40.5,13.5,49.5])for(const s of[-1,1]){rod([x+s*.24,-1.2,QZ+.1],[x+s*.24,2.5,QZ+.1],.03,{k:4,c:'#8f5a2a'},5);if(s>0)for(let y=-1;y<2.4;y+=.34)rod([x-.24,y,QZ+.1],[x+.24,y,QZ+.1],.022,{k:4,c:'#8f5a2a'},4)}
const lampPost=(x,z,y,h,o=1)=>{cyl(.06,.11,h,[x,y+h/2,z],{k:4,c:'#24302e'},8);cyl(.17,.2,.4,[x,y+.2,z],{k:4,c:'#24302e'},10);cyl(.34,.10,.12,[x,y+h+.44,z],{k:4,c:'#24302e'},10);cyl(.16,.12,.38,[x,y+h+.19,z],{k:5,c:[1,.66,.34]},8);LAMPS.push([x,y+h+.05,z,o])};
for(let x=-63;x<=63;x+=18)lampPost(x,QZ-2.6,QY,4.1,1);

/* ── Case ── */
const TINT=['#d7a45c','#c67d62','#e2c88e','#b65a45','#d5b689','#cd9883','#e4d9bd','#c78d4d'];
const roof=(x,y,z,w,d,h,o,ry=0)=>{ // padiglione: quattro falde
 const a=.55,W=w/2+a,D=d/2+a,r=Math.max(.2,W-D*.8),q=[[-W,0,D],[W,0,D],[W,0,-D],[-W,0,-D]],t=[[-r,h,0],[r,h,0]],f=(A,B,E,F)=>surf(4,3,(u,v)=>{const l=A.map((c,i)=>lerp(c,B[i],u)),m=E.map((c,i)=>lerp(c,F[i],u));return l.map((c,i)=>lerp(c,m[i],v))},{p:[x,y,z],r:[0,ry,0],flip:0,k:6,...o});
 f(q[0],q[1],t[0],t[1]);f(q[1],q[2],t[1],t[1]);f(q[2],q[3],t[1],t[0]);f(q[3],q[0],t[0],t[0]);
 box(w+a*2,.16,d+a*2,[x,y-.05,z],{r:[0,ry,0],c:'#cfc4ae'},4)};
const FT=(t,fl)=>(v,n,i,[u,w])=>{const c=t%4,r=t>>2;return[(c+lerp(.004,.996,u))/4,(r*480+w*fl*96+(w<=0?.8:0))/1024]};
function house(x,z,y,w,d,fl,t,ry=0,front=1){const h=fl*3.05+.5,m=[Math.cos(ry),Math.sin(ry)],L=(a,b)=>[x+a*m[0]+b*m[1],z-a*m[1]+b*m[0]],c=TINT[t];
 put(new T.PlaneGeometry(w,h,seg(w),seg(h)),{p:[L(0,d/2)[0],y+h/2,L(0,d/2)[1]],r:[0,ry,0],k:3,c:[1,1,1],uv:FT(t,fl)});
 for(const s of[-1,1])put(new T.PlaneGeometry(d,h,seg(d),seg(h)),{p:[L(s*w/2,0)[0],y+h/2,L(s*w/2,0)[1]],r:[0,ry+s*Math.PI/2,0],k:front?0:3,c:front?c:[.93,.93,.93],uv:front?undefined:FT(t,fl)});
 put(new T.PlaneGeometry(w,h,2,2),{p:[L(0,-d/2)[0],y+h/2,L(0,-d/2)[1]],r:[0,ry+Math.PI,0],c});
 box(w+.02,3.4,d+.02,[x,y-1.72,z],{r:[0,ry,0],c:'#8a8172'},4);
 roof(x,y+h,z,w,d,rnd(2.5,1.7),{c:rnd()<.62?['#8f4f36','#9c5b3e','#7f4631'][i3++%3]:'#565b5c'},ry);
 const q=L(rnd(w*.3,-w*.3),-d*.18);box(.6,1.6,.6,[q[0],y+h+1.7,q[1]],{r:[0,ry,0],c:'#a58d78'});box(.78,.12,.78,[q[0],y+h+2.52,q[1]],{r:[0,ry,0],c:'#5b5651'});
 if(rnd()<.6){const a=L(rnd(w*.3,-w*.3),0);rod([a[0],y+h+1,a[1]],[a[0],y+h+4,a[1]],.025,{k:4,c:'#5a5f60'},4);for(let j=0;j<4;j++)rod([a[0]-.45+j*.03,y+h+3.2+j*.2,a[1]],[a[0]+.45-j*.03,y+h+3.2+j*.2,a[1]],.012,{k:4,c:'#5a5f60'},3)}
 return{L,h,c}}
let i3=0;
{let x=-72,i=0;const W=[8.6,9.8,7.6];while(x<69){
  if(i===3){ // mercato del pesce: capannone basso con insegna
   const w=21,h=5.4,cx=x+w/2;put(new T.PlaneGeometry(w,h,10,3),{p:[cx,QY+h/2,-60],c:'#ddd3bd'});box(w,h,11,[cx,QY+h/2,-65.52],{c:'#d5cab2'});roof(cx,QY+h,-65.5,w,11,2.1,{c:'#8f4f36'});
   for(let j=0;j<4;j++){box(3.6,3.1,.16,[cx-7.6+j*5.06,QY+1.55,-59.96],{k:4,c:j===1?'#1d2224':'#3f6d73'});for(let q=0;q<9;q++)if(j!==1)box(3.6,.05,.05,[cx-7.6+j*5.06,QY+.3+q*.34,-59.86],{k:4,c:'#2f555a'},9)}
   put(new T.PlaneGeometry(9.6,1.2,6,1),{p:[cx,QY+4.3,-59.9],k:3,c:[1,1,1],uv:(v,n,i,[a,b])=>[a*.5,(961+b*62)/1024]});
   box(w-1,.12,2.6,[cx,QY+3.65,-58.7],{r:[.13,0,0],k:4,c:'#6b7a78'},3);for(const s of[-1,1])rod([cx+s*9.6,QY,-57.6],[cx+s*9.6,QY+3.5,-57.6],.06,{k:4,c:'#4a5654'});
   for(const s of[-6,0,6])LAMPS.push([cx+s,QY+3.2,-58.6,.75]);x+=w+.05;i++;continue}
  const w=W[i%3]+rnd(1.2),fl=[4,5,3,4,5,4,3,5,4,4,5,3][i%12],t=[2,0,3,6,1,5,7,4,0,2,1,3][i%12],cx=x+w/2,o=house(cx,-65+rnd(.5,-.3),QY,w,10,fl,t);
  if(i%2){for(let f=1;f<Math.min(fl,4);f++)if(rnd()<.62){const y=QY+f*3.05+.1;box(2.5,.13,.9,[cx,y,-59.6],{c:'#c9c0ad'});for(let j=0;j<=8;j++)rod([cx-1.2+j*.3,y,-59.2],[cx-1.2+j*.3,y+.95,-59.2],.018,{k:4,c:'#22282a'},4);rod([cx-1.24,y+.95,-59.2],[cx+1.24,y+.95,-59.2],.03,{k:4,c:'#22282a'},4)}}
  if(i%3!==1){const c=['#a8402e','#2f6a62','#c9a24a','#d9d3c2'][i%4];surf(5,2,(u,v)=>[lerp(-w*.42,w*.42,u),lerp(3.05,2.45,v),lerp(.1,1.75,v)],{p:[cx,QY,-60],k:4,c});surf(5,1,(u,v)=>[lerp(-w*.42,w*.42,u),lerp(2.45,2.2,v),1.75],{p:[cx,QY,-60],k:4,c});LAMPS.push([cx,QY+2.3,-58.9,.55])}
  x+=w+(i===6||i===1?1.7:.04);i++}}
// case sulla collina
{const pts=[];let n=0,t=0;while(n<40&&t++<900){const x=rnd(172,-104),d=rnd(175,36),z=coast(clamp(x,-70,70))-d;if(Math.abs(x)>110&&d<60)continue;if(x>14&&x<48&&d<66)continue;if(pts.some(q=>Math.hypot(q[0]-x,q[1]-z)<15.5))continue;pts.push([x,z]);const y=H(x,z);homes.push([x,z]);house(x,z,y+.6,rnd(11,7.4),rnd(10,7.5),2+(rnd(2.4)|0),n%8,rnd(.28,-.28)-x*.0016,0);if(n%5===0)LAMPS.push([x,y+3.6,z+6.5,.7]);n++}
 // muretti delle fasce
 for(let i=0;i<14;i++){const x0=rnd(120,-150),d=rnd(210,70),L=rnd(46,22);surf(10,1,(u,v)=>{const x=x0+u*L,z=coast(clamp(x,-70,70))-d+2*Math.sin(u*3+i),y=H(x,z);return[x,y+lerp(-1,1.5,v),z]},{flip:1,k:0,c:'#7d7564'})}}

/* ── Chiesa e campanile ── */
{const x=31,z=-92,y=H(31,-84)-.4,c='#e0cda4',w='#efe6d0';box(13,12.5,20,[x,y+6.25,z-4],{c});put(new T.PlaneGeometry(13.6,13.2,6,6),{p:[x,y+6.6,z+6.12],c:w});
 {const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-7.2,0,0,7.2,0,0,0,3.6,0],3));g.computeVertexNormals();put(g,{p:[x,y+13.2,z+6.2],c:w})}box(14.6,.5,1.1,[x,y+13.2,z+6.1],{c:'#cbbd9c'});box(2.6,4.4,.2,[x,y+2.2,z+6.2],{k:4,c:'#4b3322'});cyl(1.15,1.15,.24,[x,y+9.2,z+6.2],{r:[Math.PI/2,0,0],k:4,c:'#22303a'},20);
 for(const s of[-1,1])for(const a of[2.2,5.9])box(.7,12.6,.35,[x+s*a,y+6.3,z+6.25],{c:w});roof(x,y+12.5,z-4,13,20,3.6,{c:'#565b5c'});
 const tx=x+10.4,tz=z+1;box(5,27,5,[tx,y+13.5,tz],{c});for(const h of[9,17.6,21.4,27])box(5.7,.42,5.7,[tx,y+h,tz],{c:w});for(const[a,b,r]of[[0,2.53,0],[0,-2.53,0],[2.53,0,1],[-2.53,0,1]]){box(r?.1:1.8,3.7,r?1.8:.1,[tx+a,y+24.1,tz+b],{k:4,c:'#14181a'});}
 cyl(1.15,1.15,.12,[tx,y+19.5,tz+2.56],{r:[Math.PI/2,0,0],k:0,c:'#f1ead8'},20);rod([tx,y+19.5,tz+2.66],[tx,y+20.4,tz+2.66],.05,{k:4,c:'#14181a'},4);rod([tx,y+19.5,tz+2.66],[tx+.62,y+19.2,tz+2.66],.05,{k:4,c:'#14181a'},4);
 cyl(2.1,2.3,1.5,[tx,y+27.9,tz],{c:w},12);put(new T.SphereGeometry(2.25,16,8,0,7,0,Math.PI/2),{p:[tx,y+28.6,tz],s:[1,1.25,1],k:4,c:'#4f7f72'});cyl(.5,.7,1.2,[tx,y+31.8,tz],{c:w},8);rod([tx,y+32.3,tz],[tx,y+34.8,tz],.06,{k:4,c:'#2a2f30'},5);rod([tx-.5,y+34,tz],[tx+.5,y+34,tz],.05,{k:4,c:'#2a2f30'},5);LAMPS.push([tx,y+22.5,tz+4.4,.9],[x,y+4,z+10,1])}

/* ── Faro: torre a due corpi come la Lanterna ── */
export const LH=[-131,0,-6];{const[x,,z]=LH,y=H(x,z)-1;LH[1]=y;const a='#e4dcc8',b='#c9bfa8';box(15,3.2,15,[x,y+1.2,z],{c:'#8b8475'});
 const tw=(w0,w1,h,y0)=>{const g=new T.CylinderGeometry(w1*.7071,w0*.7071,h,4,seg(h,1.8));g.rotateY(Math.PI/4);const q=g.toNonIndexed();q.computeVertexNormals();put(q,{p:[x,y0+h/2,z],c:a})};
 const deck=(w,yy)=>{box(w,.55,w,[x,yy,z],{c:b});box(w-.7,.5,w-.7,[x,yy-.5,z],{c:b});for(const s of[-1,1])for(let i=0;i<=8;i++){const t=(i/8-.5)*(w-.3);rod([x+t,yy+.2,z+s*(w/2-.15)],[x+t,yy+1.3,z+s*(w/2-.15)],.035,{k:4,c:'#2a3032'},4);rod([x+s*(w/2-.15),yy+.2,z+t],[x+s*(w/2-.15),yy+1.3,z+t],.035,{k:4,c:'#2a3032'},4)}
  for(const s of[-1,1]){const e=w/2-.15;rod([x-e,yy+1.3,z+s*e],[x+e,yy+1.3,z+s*e],.05,{k:4,c:'#2a3032'},4);rod([x+s*e,yy+1.3,z-e],[x+s*e,yy+1.3,z+e],.05,{k:4,c:'#2a3032'},4)}};
 tw(8.2,7.2,14,y+2.6);deck(9.6,y+16.8);tw(6.1,5.4,12,y+17);deck(7.6,y+29.2);cyl(1.9,2.1,1.6,[x,y+30.2,z],{c:a},16);cyl(1.62,1.62,2.5,[x,y+32.2,z],{k:5,c:[1,.86,.62]},16);for(let i=0;i<8;i++){const t=i*Math.PI/4;rod([x+Math.cos(t)*1.75,y+31,z+Math.sin(t)*1.75],[x+Math.cos(t)*1.75,y+33.5,z+Math.sin(t)*1.75],.07,{k:4,c:'#2f3436'},5)}
 put(new T.SphereGeometry(2,18,8,0,7,0,Math.PI/2),{p:[x,y+33.4,z],s:[1,.85,1],k:4,c:'#4c6d66'});cyl(.22,.3,.7,[x,y+35.3,z],{k:4,c:'#4c6d66'},8);rod([x,y+35.5,z],[x,y+38,z],.04,{k:4,c:'#2a2f30'},4);
 for(const h of[6,11,20.5,25.5])for(const s of[0,1]){const w=h<16?lerp(4.02,3.68,(h-2.6)/14):lerp(2.98,2.74,(h-17)/12);box(s?.12:.85,1.5,s?.85:.12,[x+(s?w:0),y+h,z+(s?0:w)],{k:4,c:'#20282a'})}box(1.3,2.4,.14,[x,y+3.9,z+4.05],{k:4,c:'#3f6d5c'});
 box(8.5,4,6.5,[x-12,y+1.4,z-5],{c:'#d9b98a'});roof(x-12,y+3.4,z-5,8.5,6.5,1.6,{c:'#8f4f36'});LAMPS.push([x,y+4.8,z+7,1.1],[x-8,y+3.6,z+1,.8]);LH.push(y+32.2)}

/* ── Moli ── */
export const MOLE=[[[-77,-52],[-88,-14],[-82,20],[-60,45],[-26,57]],[[77,-52],[89,-20],[85,12],[63,38],[26,57]]];
const rocks=[];
MOLE.forEach((pts,mi)=>{const s=mi?-1:1,cv=new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(p[0],0,p[1]))),L=cv.getLength(),n=Math.round(L/2.6),at=(u,o,y)=>{const p=cv.getPointAt(clamp(u,0,1)),t=cv.getTangentAt(clamp(u,0,1));return[p.x-t.z*o*s*-1,y,p.z+t.x*o*s*-1]};
 // o>0 verso l'esterno
 const pr=[[-3,-3],[-3,.2],[-3,1.9],[-1,1.93],[.9,1.96],[1.0,3.35],[1.9,3.4],[2.0,2.2]];for(let j=0;j<pr.length-1;j++)surf(n,1,(u,v)=>at(u,lerp(pr[j][0],pr[j+1][0],v),lerp(pr[j][1],pr[j+1][1],v)),{flip:mi?0:1,c:j<3?'#8f897c':'#a29c8e'});
 surf(n,4,(u,v)=>{const p=at(u,lerp(2,10.5,v),lerp(2.0,-2.6,v));p[1]+=.6*(vn(p[0]*.6,p[2]*.6)-.5);return p},{flip:mi?0:1,k:1,c:'#3f3b34'});
 for(let i=0;i<L/1.75;i++){const u=(i+.5)*1.75/L;for(let j=0;j<4;j++){const o=2.6+j*2.0+rnd(.6,-.6),q=at(u+rnd(.4,-.4)/L,o,lerp(2.35,-1.5,(o-2.6)/6.8)+rnd(.35,-.25));rocks.push([...q,rnd(1.45,.85)])}if(i%2){const q=at(u,-3.7-rnd(.6),-.75+rnd(.3));rocks.push([...q,rnd(.95,.55)])}}
 for(let d=14;d<L-10;d+=26){const p=at(d/L,.45,1.95);lampPost(p[0],p[2],1.95,3.1,.7)}
 // testata con il fanale: rosso a sinistra entrando dal largo, verde a dritta
 const e=pts[4],c=mi?'#1f7a45':'#b3261d';cyl(5.2,5.6,5.2,[e[0]-(mi?1:-1)*0,-.7,e[1]],{c:'#a29c8e'},24);cyl(1.0,1.25,1.1,[e[0],2.4,e[1]],{c:'#d6d0c0'},16);cyl(.62,.78,4.6,[e[0],5.2,e[1]],{k:4,c},16);cyl(1.05,.9,.16,[e[0],7.5,e[1]],{k:4,c},16);for(let i=0;i<10;i++){const t=i*Math.PI/5;rod([e[0]+Math.cos(t),7.5,e[1]+Math.sin(t)],[e[0]+Math.cos(t),8.35,e[1]+Math.sin(t)],.025,{k:4,c:'#e6e2d6'},4)}cyl(.3,.34,.75,[e[0],8.0,e[1]],{k:5,c:mi?[.05,1.2,.25]:[1.3,.05,.03]},12);cyl(.42,.42,.1,[e[0],8.42,e[1]],{k:4,c},12);
 for(let i=0;i<34;i++){const t=rnd(Math.PI*2),r=rnd(7.6,5.4);const px=e[0]+Math.cos(t)*r,pz=e[1]+Math.sin(t)*r;rocks.push([px,lerp(.7,-1.4,(r-5.4)/2.2)+rnd(.2,-.2),pz,rnd(1.3,.8)])}});
// scogli sotto costa
for(let i=0;i<190;i++){let x=rnd(330,-330);if(Math.abs(x)<84)x=x<0?x-90:x+90;if(i<64)x=-130+rnd(46,-46);const z=coast(x)+rnd(4.5,-3.5);if(MOLE.some(m=>m.some(p=>Math.hypot(p[0]-x,p[1]-z)<9)))continue;rocks.push([x,rnd(1.1,-1),z,rnd(2.7,.9)])}

/* ── Attrezzi in banchina ── */
const crate=(x,z,n,c,ry)=>{for(let i=0;i<n;i++){box(.86,.27,.56,[x,QY+.17+i*.3,z],{r:[0,ry+rnd(.08,-.08),0],k:4,c});if(i===n-1)box(.78,.04,.48,[x,QY+.27+i*.3,z],{r:[0,ry,0],k:4,c:'#8f9a9c'})}};
for(let i=0;i<22;i++)crate(-39+rnd(17),-54.8-rnd(3),1+(rnd(5)|0),['#d9d6ca','#3c78a8','#cf6a2b','#d9d6ca'][i%4],rnd(1.4));
for(const[x,z,c]of[[-6,-51,'#1f5a4a'],[24,-50.6,'#8a5a2a'],[47,-51.4,'#1f5a4a'],[8,-51.2,'#274a63'],[-52,-50.5,'#1f5a4a']]){const g=new T.SphereGeometry(1,18,8,0,7,0,Math.PI/2),a=g.attributes.position;for(let j=0;j<a.count;j++){const k=.72+.6*vn(a.getX(j)*3+x,a.getZ(j)*3+a.getY(j)*2);a.setXYZ(j,a.getX(j)*k,a.getY(j)*k,a.getZ(j)*k)}g.computeVertexNormals();put(g,{p:[x,QY,z],s:[2,1.05,1.3],r:[0,rnd(3),0],k:4,c});for(let j=0;j<7;j++)put(new T.SphereGeometry(.17,8,6),{p:[x+rnd(1.6,-1.6),QY+.75+rnd(.3,-.2),z+rnd(.9,-.9)],k:4,c:'#d4682a'})}
for(let i=0;i<9;i++)put(new T.SphereGeometry(.42,14,10),{p:[57+rnd(5),QY+.4,-50.4-rnd(2.4)],k:4,c:i%3?'#d2541d':'#d8b23a'});
{const x=63,z=-50;cyl(.35,.45,4.6,[x,QY+2.3,z],{k:4,c:'#c9a11c'},12);rod([x,QY+4.4,z],[x-1.2,QY+7.4,z+5.2],.17,{k:4,c:'#c9a11c'},8);rod([x,QY+3,z],[x-.7,QY+6,z+2.8],.09,{k:4,c:'#5c6263'},6);rod([x-1.2,QY+7.4,z+5.2],[x-1.2,QY+3.6,z+5.2],.025,{k:4,c:'#2a2f30'},4);box(.3,.4,.3,[x-1.2,QY+3.4,z+5.2],{k:4,c:'#b3261d'})}
for(const x of[-20,33]){box(2.4,.09,.55,[x,QY+.5,-56.4],{k:4,c:'#6d4a2c'});box(2.4,.55,.07,[x,QY+.85,-56.7],{k:4,c:'#6d4a2c'});for(const s of[-.95,.95])box(.1,.5,.5,[x+s,QY+.25,-56.4],{k:4,c:'#24302e'})}

/* ── Alberi: [x,y,z,altezza,tipo] tipo 0 pino marittimo, 1 cipresso, 2 macchia e ulivi ── */
{let t=0;while(trees.length<1050&&t++<16000){const x=rnd(560,-560)*(rnd()<.6?.42:1),d=8+rnd()**1.7*400,z=coast(x)-d;if(Math.abs(x)<84&&z>-80)continue;if(Math.hypot(x-31,z+92)<21||Math.hypot(x-42,z+92)<9)continue;if(Math.hypot(x+131,z+6)<15||Math.hypot(x+143,z+11)<8)continue;if(homes.some(h=>Math.hypot(h[0]-x,h[1]-z)<8.2))continue;const dn=fbm(x*.017+4,z*.017,3);if(rnd()>ss(.36,.60,dn)+.16)continue;
  const y=H(x,z),near=homes.some(h=>Math.hypot(h[0]-x,h[1]-z)<17),k=near&&rnd()<.4?1:rnd()<.42?0:2,h=k===0?rnd(11.5,6.5):k===1?rnd(11,6):rnd(4.6,2);if(trees.some(q=>Math.hypot(q[0]-x,q[2]-z)<(k===2?2.2:3.6)))continue;trees.push([x,y-.25,z,h,k])}}
const n=P.length/3;fs.writeFileSync(OUT+'/pos.f32',new Float32Array(P));fs.writeFileSync(OUT+'/nor.f32',new Float32Array(N));fs.writeFileSync(OUT+'/uv.f32',new Float32Array(U));fs.writeFileSync(OUT+'/col.f32',new Float32Array(C));fs.writeFileSync(OUT+'/kind.f32',new Float32Array(K));fs.writeFileSync(OUT+'/idx.u32',new Uint32Array(I));
fs.writeFileSync(OUT+'/meta.json',JSON.stringify({lamps:LAMPS,rocks:rocks.map(r=>r.map(x=>+x.toFixed(2))),trees:trees.map(r=>r.map(x=>+x.toFixed(1))),lh:LH.map(x=>+x.toFixed(2)),mole:MOLE}));
console.log('vertici',n,'triangoli',I.length/3,'lampade',LAMPS.length,'scogli',rocks.length,'alberi',trees.length,'faro',LH.map(x=>x.toFixed(1)).join(' '),'NaN',P.some(x=>!isFinite(x))||N.some(x=>!isFinite(x)));
