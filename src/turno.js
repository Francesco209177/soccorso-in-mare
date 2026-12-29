/* ───────── TURNO DI GUARDIA: si aspetta in sala pronti con il tempo della chiamata fuori dalle finestre; suona l'allarme, la sala operativa chiama dall'altoparlante, si corre al mezzo.
   Il tempo dall'allarme alla partenza finisce nel rapporto di fine uscita. TURNO.vai() dal menu; TURNO.st: '' niente, 'attesa', 'allarme'.
   La strada: una macchia che si allarga dal mezzo su tutte le celle dove si puo' stare (le regole di chi gioca a piedi). Serve al collega che corre e alla freccia che guida chi gioca ───────── */
const TURNO=(()=>{const s={st:'',t:0,tA:0,mis:'',mare:1,mez:'',giri:0},C=.1,OX=-36,OZ=-45,NX=570,NZ=666,el={};let YY=null,PA=null,DI=null,run=null,prox=null,fr=0;
const AN={uomo:'Uomo a mare a sud ovest: un marinaio caduto da un peschereccio.',aereo:'Aereo da turismo ammarato, tre persone a bordo.',kayak:'Kayak rovesciato poco fuori dal porto, un ragazzo in acqua.',fuoco:'Barca a vela in fiamme al largo, due persone in acqua.',affonda:'Peschereccio che affonda, tre persone hanno lasciato la barca.'},
 EQ={eli:'Equipaggio dell’Albatro alla piazzola.',ved:'Equipaggio della Procella al pontile.',gom:'Equipaggio della Sterna al pontile, al gommone.',moto:'Il Guizzo in acqua: alla moto, in fondo al pontile.'},
 VAI={eli:'Corri all’elicottero',ved:'Corri alla motovedetta',gom:'Corri al gommone',moto:'Corri alla moto d’acqua'},NOME={eli:'Elicottero',ved:'Motovedetta',gom:'Gommone',moto:'Moto d’acqua'};
/* quello che si sente davvero: l'altoparlante dice poche parole, il resto si legge */
const VA={uomo:'Allarme, allarme. Uomo a mare.',aereo:'Allarme, allarme. Aereo in mare.',kayak:'Allarme, allarme. Kayak rovesciato.',fuoco:'Allarme, allarme. Barca in fiamme.',affonda:'Allarme, allarme. Peschereccio che affonda.'},SOL='Ogni minuto in acqua conta. Al mezzo, subito.',PRO='Io sono pronto. Sali, che si parte.';
/* ── la strada ── */
const cel=(u,v)=>{const i=Math.floor((u-OX)/C),j=Math.floor((v-OZ)/C);return i<0||j<0||i>=NX||j>=NZ?-1:i*NZ+j},cu=k=>OX+(Math.floor(k/NZ)+.5)*C,cv=k=>OZ+(k%NZ+.5)*C,D8=[[1,0,10],[-1,0,10],[0,1,10],[0,-1,10],[1,1,14],[1,-1,14],[-1,1,14],[-1,-1,14]];
const vicina=(u,v,n=12)=>{let m=-1,e=1e9;for(let a=-n;a<=n;a++)for(let b=-n;b<=n;b++){const k=cel(u+a*C,v+b*C);if(k>=0&&PA[k]>=0){const d=a*a+b*b;if(d<e){e=d;m=k}}}return m};
/* dove si sale sul mezzo: accanto all'elicottero dal lato della sede, sul pontile accanto alle barche */
function meta(m){const J=PIAZ.J;if(m==='eli'){const[u,v]=PIAZ.loc(ELI.p.x,ELI.p.z),a=-9-u,b=-24-v,l=Math.hypot(a,b)||1;return[u+a/l*3.3,v+b/l*3.3,J.y]}const p=m==='ved'?[-32.7,2.3]:m==='gom'?[-32.7,13.3]:[-31.9,14.9];return[p[0],p[1],J.pon[1]+PIAZ.pon.position.y]}
/* la macchia: dal mezzo a tutte le celle dove si puo' stare, con la distanza vera (10 un passo dritto, 14 uno in diagonale) e la cella da cui si arriva */
function macchia(u0,v0,y0){const N=NX*NZ,INF=0x3fffffff;YY=new Float32Array(N);PA=new Int32Array(N).fill(-1);DI=new Int32Array(N).fill(INF);let k0=-1,e=1e9,n=0;
 for(let i=-10;i<=10;i++)for(let j=-10;j<=10;j++){const k=cel(u0+i*C,v0+j*C);if(k<0)continue;const q=PIEDI.suolo(cu(k),cv(k),y0);if(q!==null&&i*i+j*j<e){e=i*i+j*j;k0=k;YY[k]=q}}if(k0<0){PA=DI=YY=null;return 0}
 const B=[[k0]];PA[k0]=k0;DI[k0]=0;for(let c=0;c<B.length;c++){const b=B[c];if(!b)continue;for(let m=0;m<b.length;m++){const k=b[m];if(DI[k]!==c)continue;n++;const i=Math.floor(k/NZ),j=k%NZ,y=YY[k];
   for(const[di,dj,w]of D8){const i2=i+di,j2=j+dj;if(i2<0||j2<0||i2>=NX||j2>=NZ)continue;const k2=i2*NZ+j2,d=c+w;if(d>=DI[k2])continue;const u=OX+(i2+.5)*C,v=OZ+(j2+.5)*C,q=PIEDI.suolo(u,v,y);if(q===null)continue;
    /* in diagonale non si tagliano gli spigoli */if(di&&dj&&(PIEDI.suolo(u,OZ+(j+.5)*C,y)===null||PIEDI.suolo(OX+(i+.5)*C,v,y)===null))continue;YY[k2]=q;PA[k2]=k;DI[k2]=d;(B[d]||(B[d]=[])).push(k2)}}B[c]=null}return n}
const libero=(a,b,y)=>{const d=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.ceil(d/.12);for(let i=1;i<=n;i++){const q=PIEDI.suolo(lerp(a[0],b[0],i/n),lerp(a[1],b[1],i/n),y);if(q===null)return 0;y=q}return 1};
/* dalle celle alla strada di chi corre: si tende il filo, si arrotondano gli spigoli, ci si ferma di fianco all'arrivo */
function strada(u,v,a,y){const su=Math.sin(a),sv=Math.cos(a);let f=null;for(let e=.3;e<1.6&&!f;e+=.05)if(PIEDI.suolo(u+su*e,v+sv*e,y)!==null&&PIEDI.suolo(u+su*(e+.1),v+sv*(e+.1),y)!==null)f=[u+su*(e+.1),v+sv*(e+.1)];
 let k=f?cel(f[0],f[1]):-1;if(k<0||PA[k]<0)k=vicina(f?f[0]:u,f?f[1]:v);if(k<0)return null;const L=f?[f]:[];for(let n=0;n<4000;n++){L.push([cu(k),cv(k)]);if(PA[k]===k)break;k=PA[k]}if(L.length<12)return null;
 const yD=p=>{const q=cel(p[0],p[1]);return q>=0&&PA[q]>=0?YY[q]:PIAZ.J.y},R=[L[0]];let i=0;while(i<L.length-1){let j=Math.min(L.length-1,i+170);while(j>i+1&&!libero(L[i],L[j],yD(L[i])))j--;R.push(L[j]);i=j}
 {/* l'ultimo tratto: un passo di lato, per non fermarsi dove deve passare chi gioca */const n=R.length,a=R[n-2],b=R[n-1],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,dx=(b[0]-a[0])/l,dz=(b[1]-a[1])/l,ba=[b[0]-dx*Math.min(1.5,l*.6),b[1]-dz*Math.min(1.5,l*.6)];let fi=ba;for(const sg of[1,-1]){const c=[ba[0]+dz*sg*1.05+dx*.5,ba[1]-dx*sg*1.05+dz*.5];if(libero(ba,c,yD(b))){fi=c;break}}R[n-1]=ba;if(fi!==ba)R.push(fi)}
 const Q=[[u,v],...R],O=[Q[0]];for(let i=1;i<Q.length-1;i++){const a=Q[i-1],b=Q[i],c=Q[i+1],la=Math.hypot(a[0]-b[0],a[1]-b[1])||1,lc=Math.hypot(c[0]-b[0],c[1]-b[1])||1,yb=yD(b);let r=Math.min(.9,la*.45,lc*.45),C_=null;
  /* l'arco taglia verso l'interno della curva, dove di solito c'e' l'ostacolo: si stringe finche' resta calpestabile */for(let t_=0;t_<4&&!C_;t_++,r*=.5){const p=[b[0]+(a[0]-b[0])/la*r,b[1]+(a[1]-b[1])/la*r],q=[b[0]+(c[0]-b[0])/lc*r,b[1]+(c[1]-b[1])/lc*r],K=[];let ok=1;for(let n=0;n<=12;n++){const t=n/12,w0=(1-t)*(1-t),w1=2*t*(1-t),w2=t*t,x=p[0]*w0+b[0]*w1+q[0]*w2,z=p[1]*w0+b[1]*w1+q[1]*w2;if(i>1&&PIEDI.suolo(x,z,yb)===null){ok=0;break}K.push([x,z])}if(ok)C_=K}
  if(C_)O.push(...C_);else O.push(b)}O.push(Q[Q.length-1]);
 const S_=[0];for(let i=1;i<O.length;i++)S_.push(S_[i-1]+Math.hypot(O[i][0]-O[i-1][0],O[i][1]-O[i-1][1]));return{O,S:S_,tot:S_[S_.length-1],i:0}}
const pt=[0,0],pt2=[0,0];function punto(r,d,o){const{O,S:S_}=r;d=clamp(d,0,r.tot);let i=r.i;while(i<S_.length-2&&S_[i+1]<d)i++;while(i>0&&S_[i]>d)i--;r.i=i;const k=clamp((d-S_[i])/((S_[i+1]-S_[i])||1),0,1);o[0]=lerp(O[i][0],O[i+1][0],k);o[1]=lerp(O[i][1],O[i+1][1],k);return o}
const pa_=[0,0],pb_=[0,0],pm_=[0,0];
/* la strada lisciata: media a triangolo su 60 cm (si stringe a zero alla partenza e all'arrivo, dove il punto deve essere esatto) */
function liscio(r,d,o){d=clamp(d,0,r.tot);const w=Math.min(.3,d*.5,(r.tot-d)*.5);if(w<.02)return punto(r,d,o);let x=0,z=0;for(let i=-2;i<=2;i++){punto(r,d+i*w*.5,pm_);const k=3-Math.abs(i);x+=pm_[0]*k;z+=pm_[1]*k}o[0]=x/9;o[1]=z/9;return o}
/* spostati di o a fianco della strada: c'e' posto tra e0 ed e1 metri piu' avanti? */
function largo(r,o,e0,e1){const i0=r.i;let ok=1,y=r.y;for(let e=0;e<=e1;e+=.3){punto(r,r.d+e,pa_);punto(r,r.d+e+.25,pb_);let au=pb_[0]-pa_[0],av=pb_[1]-pa_[1];if(Math.hypot(au,av)<.02){punto(r,r.d+e-.25,pb_);au=pa_[0]-pb_[0];av=pa_[1]-pb_[1]}const al=Math.hypot(au,av)||1,qc=PIEDI.suolo(pa_[0],pa_[1],y);if(qc!==null)y=qc;if(e>=e0&&PIEDI.suolo(pa_[0]+av/al*o,pa_[1]-au/al*o,y)===null){ok=0;break}}r.i=i0;return ok}
/* ── il collega che corre: si alza dal divano, esce dalla porta, corre fino al mezzo e fa segno di sbrigarsi ── */
function parte(){const P=PIAZ.gente.find(p=>p.ruo==='divano');if(!P||!PA)return 1;const g=P.g,r=prox||(prox=strada(g.position.x,g.position.z,g.rotation.y,g.position.y));if(!r)return 1;
 if(PIEDI.on&&!PIEDI.liv){for(let e=.2;e<1.5;e+=.2){punto(r,e,pt);if(Math.hypot(PIEDI.u-pt[0],PIEDI.v-pt[1])<.8)return 0}}prox=null;run=Object.assign(r,{P,t:0,f:0,d:0,v:0,la:0,lv:0,lato:0,rie:0,blk:0,c:{u:g.position.x,v:g.position.z,y:g.position.y,r:.56},y:g.position.y,a:g.rotation.y,p0:g.position.clone(),a0:g.rotation.y,fa:.1,pe:0,ac:0,on:0,detto:0});P.sfuma(.8);P.corsa=corri;P.luK=1;PIEDI.corpi=corpi;return 1}
const CO=[],corpi=()=>{CO.length=0;if(run&&run.d>.5)CO.push(run.c);return CO};
function corri(dt,P){const r=run;if(!r||r.P!==P){P.corsa=null;return}const g=P.g,h=Math.min(dt,.05);r.t+=dt;
 if(r.f<2){/* frena prima delle curve strette e prima dell'arrivo; il primo istante e' per alzarsi */const i0=r.i;punto(r,r.d+1.3,pt);punto(r,r.d+.55,pt2);const l1=Math.hypot(pt[0]-pt2[0],pt[1]-pt2[1]),a1_=Math.atan2(pt[0]-pt2[0],pt[1]-pt2[1]);punto(r,r.d-.1,pt);const l0=Math.hypot(pt2[0]-pt[0],pt2[1]-pt[1]),a0=l0>.05?r.aT=Math.atan2(pt2[0]-pt[0],pt2[1]-pt[1]):r.aT??r.a,a1=l1>.05?a1_:a0;r.i=i0;
  const cur=Math.abs(wrapA(a1-a0)),tu=Math.sin(a0),tv=Math.cos(a0);let lim=r.d<.42?1.05:9,laT=0;
  /* chi gioca e' sulla strada, piu' avanti: gli si passa di fianco dove c'e' posto, altrimenti gli si resta dietro */
  if(PIEDI.on&&!PIEDI.liv&&Math.abs(PIEDI.y-r.y)<1.6&&(PIEDI.u-g.position.x)*tu+(PIEDI.v-g.position.z)*tv>.45){const i1=r.i;let sB=0,dB=1,lB=0;for(let e=.6;e<=4.8;e+=.3){punto(r,r.d+e,pa_);punto(r,r.d+e+.25,pb_);const au=pb_[0]-pa_[0],av=pb_[1]-pa_[1],al=Math.hypot(au,av);if(al<.02)break;const du=PIEDI.u-pa_[0],dv=PIEDI.v-pa_[1],dd=du*du+dv*dv;if(dd<dB){dB=dd;sB=e;lB=(du*av-dv*au)/al}}r.i=i1;
   if(sB){const s0=r.lato||(lB>=0?-1:1);laT=r.la;for(const sg of[s0,-s0]){const o=lB+sg*1.15;if(Math.abs(o)<2.2&&largo(r,o,sB-1,sB+1)){laT=o;r.lato=sg;break}}{const sep=Math.abs(r.la-lB);if(sep<.55)lim=Math.min(lim,clamp((sB-1)*2.4,0,4.25));else if(sep<.85)lim=Math.min(lim,2.6)}}else r.lato=0}else r.lato=0;
  /* in curva stretta si resta in mezzeria; di lato solo quanto c'e' posto nel prossimo metro */laT*=1-.85*sstep(.3,1,cur);if(r.rie>0){r.rie-=h;laT=0}if(laT){const sg=Math.sign(laT);let m=Math.abs(laT);while(m>.05&&!largo(r,sg*m,0,2.4))m-=.15;laT=m>.05?sg*m:0}
  const vt=Math.min(lerp(4.25,2.3,sstep(.35,1.4,cur)),Math.sqrt(2*2.4*Math.max(0,r.tot-r.d))+.2,lim),v0=r.v;r.v=Math.max(0,r.v+clamp(vt-r.v,-6*h,3.3*h));r.ac+=((r.v-v0)/h-r.ac)*(1-Math.exp(-h*6));
  /* di lato con una molla (niente scatti); il passo lungo la strada si accorcia quanto serve perche' la velocita' vera resti quella voluta anche fuori dalla mezzeria in curva */
  r.lv+=clamp((laT-r.la)*16-r.lv*8,-11,11)*h;let la=r.la+r.lv*h,dd=r.v*h,X=0,Z=0;for(let it=0;it<2;it++){liscio(r,r.d+dd,pt);X=pt[0]+tv*la;Z=pt[1]-tu*la;if(!it&&r.v>.3&&r.d>.5){const mv=Math.hypot(X-g.position.x,Z-g.position.z);if(mv>dd*1.04)dd*=clamp(dd/mv,.25,1);else break}}r.d+=dd;
  let q=PIEDI.suolo(X,Z,r.y);if(q===null){if(la)r.rie=.6;q=PIEDI.suolo(pt[0],pt[1],r.y)}r.la=la;
  const y0=r.y;if(q!==null)r.y+=clamp(q-r.y,-3*h,3*h);r.pe+=(clamp(r.v>.5?(r.y-y0)/(r.v*h):0,-.3,.3)-r.pe)*(1-Math.exp(-h*5));
  const mx=X-g.position.x,mz=Z-g.position.z,aH=Math.hypot(mx,mz)>h*.3?Math.atan2(mx,mz):a0;g.position.set(X,r.y,Z);r.a+=wrapA(aH-r.a)*(1-Math.exp(-h*(r.t<.9?4:9)));g.rotation.y=r.a;
  if(r.v<.07)r.fa+=((Math.round(r.fa*2-.2)/2+.1)-r.fa)*(1-Math.exp(-h*5));else r.fa+=r.v*h/ANDA.falcata(r.v);P.zero();ANDA.posa(P,r.fa,Math.max(r.v,.02),{su_:Math.atan(r.pe),acc:r.ac});
  r.blk=lim<.3&&r.v<.1?r.blk+h:0;if(r.d>=r.tot-.03&&r.v<.25||r.blk>.5&&r.tot-r.d<4.5){r.f=2;r.t=0;P.sfuma(.55)}}
 else{/* arrivato: si gira verso chi arriva e fa segno col braccio; quando gli si e' vicini smette */const du=PIEDI.u-g.position.x,dv=PIEDI.v-g.position.z,D=Math.hypot(du,dv);r.a+=wrapA(Math.atan2(du,dv)-r.a)*(1-Math.exp(-h*3.5));g.rotation.y=r.a;{const q=PIEDI.suolo(g.position.x,g.position.z,r.y);if(q!==null){r.y=q;g.position.y=q}}
  r.on+=((D>4.5&&PIEDI.on?1:0)-r.on)*(1-Math.exp(-h*3));const e=r.on,t=time,k=Math.sin(t*.43);PIAZ.inPiedi(P,k,0);PIAZ.braccio(P,'S',.25,.86+.01*k,.06,.9,-.2,-.6,[.04,-1,.12],[0,.12,1]);
  PIAZ.braccio(P,'D',lerp(.25,.42+.16*Math.sin(t*5.2),e),lerp(.86,1.86,e),lerp(.06,.16,e)+.20*Math.sin(e*Math.PI),.9,-.4,-.5,[lerp(.04,.25*Math.sin(t*5.2),e),lerp(-1,1,e),.12+.9*Math.sin(e*Math.PI)],[lerp(0,-1,e),.12*(1-e),1-e]);P.dita('S',.4,.5,.3);P.dita('D',lerp(.4,.05,e),lerp(.5,.05,e),.15);
  if(D<4.2&&!r.detto&&PIEDI.on){r.detto=1;PIEDI.dire('Soccorritore',PRO,4);VOCI.parla(PRO,'Soccorritore','base')}}
 r.c.u=g.position.x;r.c.v=g.position.z;r.c.y=g.position.y;PIAZ.apri=Math.hypot(g.position.x+12.9,g.position.z+25.14)<3.4?1:0;P.luK=sstep(-24.3,-25.8,g.position.z);P.fine()}
function zero(){prox=null;PIEDI.corpi=null;if(run){const P=run.P;P.corsa=null;P.luK=1;P.g.position.copy(run.p0);P.g.rotation.y=run.a0;run=null}if(PIAZ.pronta)PIAZ.apri=0}
/* ── la freccia: segue la strada vera (porte, rampa, passerella), non la linea d'aria ── */
function guida(dt){if(!PA){el.G.hidden=true;return}if(PIEDI.liv){tx(el.D,'scendi dalla torre');fr+=wrapA(Math.PI-fr)*(1-Math.exp(-dt*6));el.F.style.transform=`rotate(${fr.toFixed(3)}rad)`;return}
 let k=cel(PIEDI.u,PIEDI.v);if(k<0||PA[k]<0)k=vicina(PIEDI.u,PIEDI.v,8);if(k<0)return;const di=DI[k]*C*.1;for(let n=0;n<16&&PA[k]!==k;n++)k=PA[k];const gu=cu(k),gv=cv(k);
 const a=PIAZ.mondo(PIEDI.u,0,PIEDI.v),b=PIAZ.mondo(gu,0,gv),rel=di<1.6?0:wrapA(Math.atan2(b.x-a.x,b.z-a.z)-PIEDI.ya);fr+=wrapA(rel-fr)*(1-Math.exp(-dt*8));el.F.style.transform=`rotate(${(-fr).toFixed(3)}rad)`;tx(el.D,NOME[s.mez]+(di<2.5?', ci sei':' a '+Math.round(di)+' m'))}
/* ── al chiuso non piove: la scatola asciutta e' l'edificio dove si e' entrati per ultimi ── */
const SCA={1:[[-11.8,3.3,-33.1],[5.8,3.3,8.1]],2:[[6.5,4.1,-30.75],[9.5,4.1,10.25]],3:[[-9.2,9.98,-28.2],[3.25,1.42,3.25]]};
let zs=1;function asciutto(z){if(z)zs=z;const[c,h]=SCA[zs];MEZ.cabina(PIAZ.g,[c[0],PIAZ.J.y+c[1],c[2]],h)}
/* ── scritte ── */
const ora=t=>`${Math.floor(t/60)}:${String(Math.floor(t%60)).padStart(2,'0')}`;
function mostra(){for(const k of['T','F','D','G','L'])el[k]=$('tur'+(k==='T'?'':k));el.T.hidden=false;document.body.classList.add('turno');el.T.classList.remove('all');tx('turA','Turno di guardia');tx('turN','In attesa di chiamata');tx('turM','Puoi girare per la base');tx('turT','');el.G.hidden=true;el.L.classList.remove('on')}
function chiudi(){document.body.classList.remove('turno');if(el.T){el.T.hidden=true;el.G.hidden=true;el.L.classList.remove('on')}s.st='';G.allarme=0;PIEDI.prima=PIEDI.esce=PIEDI.fretta=null}
/* ── il turno ── */
async function vai(o={}){if(s.st||occupato||modo!=='porto'||!PIAZ.pronta||PIEDI.on)return;occupato=1;await buio(1,'Comincia il turno di guardia…');
 CHIAMATE.nuove();const K=Object.keys(MIS).filter(k=>!MIS[k].eser),K2=K.filter(k=>k!==PG.ultT),mis=o.mis||K2[Math.floor(Math.random()*K2.length)]||K[0];/* mezzo scelto da fuori (prove): la chiamata si ricompone finche' quel mezzo basta per tutti */for(let i=0;o.mez&&i<25&&mezzoNo(o.mez,mis,PG.mare);i++)CHIAMATE.nuove();const M=MIS[mis],mare=PG.mare,Cz=['eli','ved','gom','moto'].filter(k=>!mezzoNo(k,mis,mare)),pesi={eli:5,ved:4,gom:1.6,moto:1};
 let mez=o.mez;if(!mez){let t=Cz.reduce((a,k)=>a+pesi[k],0)*Math.random();for(const k of Cz){t-=pesi[k];if(t<=0){mez=k;break}}mez||=Cz[0]||'ved'}
 Object.assign(s,{st:'attesa',t:o.t??rnd(19,10),tA:0,sn:0,mis,mare,mez,partito:0,sol:0,giri:0});const m=M.mare||MARI_[mare]||MARI_[1];S.storm=m.t*.82;S.rain=m.t*.8;S.tod=M.tod;G.neb=(M.neb||0)*.6;prevSky=null;
 PIEDI.prima=prima;PIEDI.esce=esce;{const a=PIAZ.mondo(-8.2,0,-26.3),b=PIAZ.mondo(-8.5,0,-28.6);PIEDI.vai({u:-8.2,v:-26.3,ya:Math.atan2(b.x-a.x,b.z-a.z)});PIEDI.pi=-.13}asciutto(1);
 try{macchia(...meta(mez))}catch(e){console.warn(e);PA=null}scatto(26);await quadri(3);mostra();await buio(0);occupato=0;
 PIEDI.dire('Turno di guardia','Sei in sala pronti con la squadra. Quando suona l’allarme, la sala operativa dice dove correre.',7)}
function suona(){s.st='allarme';s.tA=0;s.sn=0;G.allarme=1;PG.ultT=s.mis;el.T.classList.add('all');tx('turA','Allarme');tx('turN',MIS[s.mis].n);tx('turM',VAI[s.mez]);tx('turT','0:00');el.L.classList.add('on');el.G.hidden=false;fr=0;
 PIEDI.dire('Sala operativa',(MIS[s.mis].breve||AN[s.mis])+' '+EQ[s.mez],9.5);s.vo=[[VA[s.mis],2.0],[EQ[s.mez],5.6]];PIEDI.fretta=s.mez;if(s.mez==='eli')ELI.ac=1}
/* salire su un mezzo durante il turno: prima dell'allarme non si esce; dopo, la chiamata e' quella dell'allarme */
function prima(m){if(s.st==='attesa'){PIEDI.dire('Turno di guardia','Senza chiamata non si esce. Quando suona l’allarme si corre.');return 0}const no=mezzoNo(m,s.mis,s.mare);if(no){PIEDI.dire(MEZZI[m].n,no);return 0}
 PG.mis=s.mis;PG.mare=s.mare;G.turno={t:s.tA,mez:s.mez,scelto:m,giri:ELI.giri};if(m!=='eli')ELI.ac=0;chiudi();return 1}
async function esce(){if(occupato)return;occupato=1;await buio(1,'');ELI.ac=0;ELI.giri=0;chiudi();zero();CAB_.cbH.value.w=0;S.storm=.09;S.rain=0;G.neb=0;S.tod=MND.ora||'sunset';prevSky=null;PIEDI.esci();scatto(26);await quadri(3);await buio(0);occupato=0}
G.su('entra',()=>{zero();if(s.st)chiudi()});G.su('prepara',u=>{if(G.turno){u.all=G.turno;G.turno=null;if(MZ.t==='eli'&&u.all.giri>.22)ELI.giri=Math.min(.85,u.all.giri)}});
G.ogni.push(dt=>{G.chiuso=PIEDI.on&&PIAZ.zona?1:0;if(!s.st||!PIEDI.on||!el.T)return;asciutto(PIAZ.zona||0);if(s.st==='attesa'){if((s.t-=dt)<=0)suona();return}s.tA+=dt;
 /* la sirena a due note: una nota alla volta, cosi' tace appena si sale a bordo */if(s.tA<9.6&&s.tA>=s.sn){const i=Math.round(s.sn/.62),f=i%2?392:523;nota(f,.60,.026,0,'sawtooth',f*.985);nota(f*1.006,.60,.015,0,'square',f*.99);s.sn+=.62}
 if(!s.partito&&s.tA>.4){try{s.partito=parte()}catch(e){s.partito=1;console.warn(e)}}tx('turT',ora(s.tA));guida(dt);
 if(s.vo?.length&&s.tA>=s.vo[0][1]){const[t]=s.vo.shift();VOCI.parla(t,'Sala operativa','base')}
 if(s.tA>55&&!s.sol){s.sol=1;PIEDI.dire('Sala operativa',SOL,5);VOCI.parla(SOL,'Sala operativa','base')}});
Object.assign(s,{frasi:()=>[...Object.values(VA),...Object.values(EQ),SOL].map(t=>[t,'Sala operativa']).concat([[PRO,'Soccorritore']]),vai,suona,zero,strada,macchia,meta,run:()=>run,campo:()=>({PA,YY,DI,cel,cu,cv,vicina})});return s})();
$('aTur').onclick=()=>TURNO.vai();
G.dev={...G.dev,TURNO};
