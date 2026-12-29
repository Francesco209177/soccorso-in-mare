/* ───────── REC: recupero dal fianco della motovedetta ─────────
   Il varco sta a mezza nave, sui due lati (VED.J.varco: da z, a z, mezza larghezza, quota). Fasi: 0 niente, 1 i marinai sono al varco, 2 cima in volo e scaletta fuori bordo, 3 si tira, 4 sale, 5 in coperta con la coperta termica, 6 verso la panca, 7 in panca.
   Due modi di salire (s.modo): 'scala' chi ha ancora forza si arrampica sulla scaletta (SCA) con mani e piedi sui pioli, e gli ultimi metri lo tirano su per le braccia; 'culla' chi non ne ha piu' viene arrotolato su dai marinai nella scaletta stessa.
   Chi non risponde non afferra la cima: un marinaio si butta legato, lo raggiunge, e li tirano al varco insieme ───────── */
const REC=(()=>{const s={f:0,t:0,d:null,g:1,k:0,u:0,sr:0,lampada:0,pan:[],nuo:0,modo:'',ind:0,indT:0,p:0},a1=V3(),a2=V3(),a3=V3(),a4=V3(),b1=V3(),b2=V3(),b3=V3(),b4=V3(),q1=new T.Quaternion(),q2=new T.Quaternion(),e1=new T.Euler(),ZERO=V3();
const ZV=()=>(VED.J.varco[0]+VED.J.varco[1])/2,XV=()=>VED.J.varco[2],YV=()=>VED.J.varco[3]+.05,ZM=.64,IND=.30,PM=8,Y0=-.50;   // ZM: quanto i marinai stanno a lato del centro del varco. IND: il passo indietro che fanno per lasciargli il posto. PM: pioli da salire. Y0: bacino di chi sta in acqua appeso ai primi pioli
const mz=i=>VED.mozzi[i],lato=n=>n.i?-1:1,zM=n=>ZV()+lato(n)*ZM;
const PORTA=[-.55,-3.45],giro=(g,i)=>[[g*1.25,-3.95],[g*2.05,-3.55],[g*2.02,ZV()+(i?-ZM:ZM)]];
/* ── pose al varco: quelle del marinaio della zattera con la base spostata qui, piu' le sue. Il passo indietro e' un passo vero: prima un piede, poi l'altro ── */
const PO=Object.create(marPose);
PO.base=function(n,g){const a=sstep(0,.55,s.ind),b=sstep(.45,1,s.ind);n.p1=a;n.p2=b;return nauP_.base(n,g*(XV()-.62-IND*(a+b)/2),YV(),zM(n),g*Math.PI/2)};
PO.gambe=function(Q,n,z=0){const m=(n.p1+n.p2)/2;Q.piede('S',.17,n.an+.07*Math.sin(Math.PI*n.p1),.24+z+IND*(m-n.p1),.2,.1,1,.2).piede('D',-.17,n.an+.07*Math.sin(Math.PI*n.p2),-.06+z+IND*(m-n.p2),-.2,.1,1,-.3)};
/* butta fuori la scaletta: si china sul pacco, lo spinge oltre il bordo con tutt'e due le mani, si rialza guardando giu'. k 0..1, il pacco parte a .46 */
PO.butta=function(n,g,k){const Q=this.base(n,g),a=sstep(0,.36,k),b=sstep(.38,.56,k),e=sstep(.68,1,k),c=a*(1-e),v=b*(1-e),L=lato(n)*g;
 Q.bacino(0,.94*.95-.34*c,.02-.16*c+.12*v,.08+.72*c-.18*v,-.42*L*c,0).schiena(.08+.30*c,-.16*L*c,0,.10+.24*c,-.12*L*c,0);n.T[13]=-.18*c;this.gambe(Q,n);
 const y=lerp(lerp(lerp(1.06,.16,a),.58,b),1.02,e),z=lerp(lerp(lerp(.34,.45,a),.96,b),.36,e),f1=lerp(lerp(-.2,-.9,a),.15,b),f2=lerp(lerp(1,.43,a),1,b),n1=lerp(lerp(-1,.43,a),-.5,b),n2_=lerp(lerp(-.2,.9,a),.86,b);
 for(const[m,q]of[['S',1],['D',-1]])Q.mano(m,q*.20+L*.30*c,y,z,0,f1,f2,0,n1,n2_,q,-.4,-.5,lerp(.3,.9,c),lerp(.3,.9,c),.4)};
/* due braccia che lo prendono: una sotto l'ascella vicina, l'altra sul giubbotto alla spalla. M spalla vicina (misure della barca), u 0 chino fuori bordo .. 1 in piedi */
PO.afferra=function(n,g,M,u){const Q=this.base(n,g),L=lato(n),q=1-u,V=L*g>0?'S':'D',C=V==='S'?'D':'S',al=clamp((M.y-YV()-.10)/1.1,0,1);
 Q.bacino(0,.94*(.94-.20*(1-al)),.10-.20*(1-al),.10+.62*(1-al),-.40*L*g,0).schiena(.10+.26*(1-al),-.14*L*g,0,.12+.22*(1-al),-.14*L*g,0);n.T[13]=-.12*(1-al);this.gambe(Q,n);
 const Z=nauP_.base(n,0,0,0,0);Z.mano(V,M.x-g*.05,M.y-.13,M.z+L*.05,g*.45,.25,-L*.85,0,.95,-L*.3,-g*.2,-.8,L*.6,.75,.75,.4).mano(C,M.x-g*.07,M.y+.045,M.z+L*.02,g*.75,-.25,-L*.55,0,-1,0,-g*.5,-.2,L*.9,.7,.7,.4)};
/* finito il lavoro: in piedi, una mano sul fianco, guarda chi ha tirato su */
PO.riposo=function(n,g,t){const Q=this.base(n,g),e=Math.sin(t*.9+n.i),L=lato(n)*g;Q.bacino(.015*e,.94*.965,.04,.03,-.25*L,.02*e).schiena(.04,-.10*L,0,.05,-.08*L,0);n.T[13]=.06;this.gambe(Q,n);Q.mano('S',.30,1.02,.02,-.8,-.5,-.2,-.7,0,-.6,.9,.1,-.5,.7,.7,.4).mano('D',-.29,.80,.12,-.05,-1,.25,1,-.1,.1,-.4,.1,-1,.45,.5,.3)};
/* ritira la scaletta a mani alterne, chino sul bordo */
PO.ritira=function(n,g,t){const Q=this.base(n,g),p=t*5.2,L=lato(n)*g;Q.bacino(0,.94*.86,-.06,.55,-.35*L,0).schiena(.26,.10*Math.sin(p),0,.24,.10*Math.sin(p),0);n.T[13]=-.14;this.gambe(Q,n,.04);
 for(const[m,q,o]of[['S',1,0],['D',-1,Math.PI]]){const c=.5+.5*Math.cos(p+o),l=Math.max(0,-Math.sin(p+o));Q.mano(m,q*.13+L*.26,.40+.34*(1-c)+.10*l,.36+.26*c,-q*.6,-.35,.7,0,-.9,-.4,q,-.4,-.4,1.35,1.35,.8)}};
/* camminare in coperta: segue i punti, il piede sta sul ponte vero */
function va_(n,dt,v,sc=0){const q=n.pas[n.ip];if(!q)return true;const o=n.pos,dx=q[0]-o.x,dz=q[1]-o.z,l=Math.hypot(dx,dz);if(l<.10){n.ip++;return n.ip>=n.pas.length}const st=Math.min(l,v*dt);o.x+=dx/l*st;o.z+=dz/l*st;o.y+=(VED.ponte(o.z)-o.y)*(1-Math.exp(-dt*9));n.w+=wrapA(Math.atan2(dx,dz)-n.w)*(1-Math.exp(-dt*7));n.fa+=st/(.62*n.g.gi.bacino.y/.94)*Math.PI;andatura(n,1,sc);return false}
function chiama(g){for(const i of[0,1]){const n=mz(i);if(n.st==='d'){n.st='c';n.pos.set(PORTA[0],YV(),PORTA[1]);n.w=Math.PI;n.pas=giro(g,i);n.ip=0;n.P.g.visible=true;n.P.g.position.set(0,0,0);n.P.g.quaternion.identity();if(n.P.g.parent!==VED.g)VED.g.add(n.P.g);andatura(n);n.subito();n.rit=i*.8;n.P.g.visible=!i}
 else if(n.st==='m'&&s.g!==g){alPosto(n,s.g);n.st='c';n.pas=[[s.g*2.05,-3.55],[s.g*1.25,-3.95],...giro(g,i)];n.ip=0}}s.g=g}
const alPosto=(n,g)=>{n.pos.set(g*(XV()-.62-IND*s.ind),YV(),zM(n));n.w=g*Math.PI/2};
function rientra(){for(const i of[0,1]){const n=mz(i);if(n.st==='m'){alPosto(n,s.g);n.st='r';n.pas=[[s.g*2.05,-3.55],[s.g*1.25,-3.95],PORTA];n.ip=0}}}
function zero(){s.f=0;s.d=null;s.k=0;s.t=0;s.sr=0;s.nuo=0;s.lampada=0;s.pan.length=0;s.modo='';s.ind=s.indT=0;s.vc_=0;VED.varco=0;if(VED.pronta)for(const i of[0,1]){const n=mz(i);n.st='d';n.portava=0;n.P.g.visible=false;if(n.P.g.parent!==VED.g)VED.g.add(n.P.g);n.P.g.position.set(0,0,0);n.P.g.quaternion.identity()}SCA.zero();if(ZAT){ZAT.cim.visible=ZAT.gal.visible=false}}
/* il comando del giocatore */
const puo=()=>s.f===1&&s.d&&s.d.D_<24&&(s.d.lx*s.g>0||Math.abs(s.d.lx)<XV()+.35)&&Math.abs(B.spd)<2.3&&mz(0).st==='m'&&SCA.st!=='su';
function lancia(){if(!puo())return;const d=s.d;s.inerte=d.mente<.18?1:0;s.f=2;s.t=s.tl=0;s.bu0=s.bu=SCA.st==='giu'&&SCA.g===s.g?1:0;if(s.inerte){s.nuo=1;const n=mz(1);n.st='t';n.t0=0;say('Non risponde: un uomo in acqua, legato','sos',3)}else say('Cima in volo: tieni la barca ferma','sos',2.4)}
const W=(o,x,y,z)=>o.set(x,y,z).applyMatrix4(boat.matrixWorld);
function perde(t){if(s.d&&s.d.st==='acqua')s.d.tirato=null;s.f=1;s.t=0;s.k=0;s.cr=1;if(s.nuo){s.nuo=0;const n=mz(1);n.st='c';VED.g.add(n.P.g);n.P.g.position.set(0,0,0);n.P.g.quaternion.identity();n.pos.set(PORTA[0],YV(),PORTA[1]);n.pas=giro(s.g,1);n.ip=0;andatura(n);n.subito()}if(t)say(t,'male',3)}
/* posa distesa, lungo l'asse della barca, testa a prua */
function disteso(d,br=0){const N=d.n,h=N.g.gi.bacino.y/.94,Q=nauP_.base(N,0,0,0,0),t=time;Q.bacino(0,.02,-.22,1.5708-.06,0,0);N.T[3]=-1.5708+.05;Q.schiena(.06,0,.02*Math.sin(t*1.2),.06,0,0);N.T[13]=-.05;Q.piede('S',.10,.0,.70*h,.1,1,.2,.1,-1.15).piede('D',-.10,.0,.70*h,-.1,1,.2,-.1,-1.15);Q.mano('S',.09,.22,-.44,-.8,.1,.4,0,-1,0,.9,-.2,.1,.5,.5,.3).mano('D',-.10,.23,-.36,.8,.1,.4,0,-1,0,-.9,-.2,.1,.5,.5,.3);N.gu.set(0,3,-.4);N.soc=d.mente<.15?1:.2}
/* in panca, contro la tuga, avvolto nella coperta */
function inPanca(d,i,dt){const N=d.n,h=N.g.gi.bacino.y/.94,[x,y,z]=VED.J.panca,r=clamp(boat.matrixWorld.elements[1],-.3,.3),e=clamp(1.02-h*(N.P.g.scale.x||1),0,.2),/* chi e' piu' minuto siede piu' avanti e un filo piu' su: le ginocchia passano il bordo della panca */Q=nauP_.base(N,x+(i-1)*-.55,y-.46+e*.32,z+.02-e*.42,Math.PI),t=time+i*3,tr=.006*Math.sin(t*23)*sstep(.3,.9,Math.sin(t*.8)*.5+.5);Q.bacino(tr,.57,-.02,.02,0,r*.5).schiena(.14,0,r*.4,.16,.05*Math.sin(t*.4),r*.4);N.T[13]=.18;Q.piede('S',.13,N.an,.42,.1,.9,1,.1).piede('D',-.13,N.an,.38,-.1,.9,1,-.1);Q.mano('S',.05,.86,.24,-.8,.2,.3,0,-.2,-1,.8,-.7,0,.9,.9,.5).mano('D',-.05,.80,.25,.8,.2,.3,0,-.2,-1,-.8,-.7,0,.9,.9,.5);N.gu.set(x+Math.sin(t*.3)*3,y+.5,z-4);N.soc=.15}
/* il marinaio che nuota */
function nuotaM(n,dt){const d=s.d;n.t0+=dt;if(n.t0-dt<=0){W(a1,s.g*(XV()-.1),YV()+1.05,ZV()-.52);s.np=a1.clone();n.wn=Math.atan2(d.c.p.x-a1.x,d.c.p.z-a1.z);s.nv=V3(B.v.x,2.2,B.v.z);a2.copy(d.c.p).sub(a1).setY(0).normalize();s.nv.addScaledVector(a2,3.2);n.cornice(scene,s.np,q1.setFromAxisAngle(SU_,n.wn));s.nk=0;s.nin=0;n.hv_=undefined}const h=d.hv??waterAt(d.c.pt[0].s);
 a2.copy(d.c.p).sub(s.np).setY(0);const D=a2.length();if(s.np.y>h+.12&&!s.nin){s.nv.y-=9.81*dt;s.np.addScaledVector(s.nv,dt*Math.min(1,.15+n.t0*4.5));if(s.np.y<=h+.12){s.nin=1;for(let i=0;i<40;i++)emit(s.np.x,h+.1,s.np.z,rnd(3,-3),rnd(5,1.5),rnd(3,-3),rnd(1,.4),1);if(AC)SNB.via('secchio',.6)}}
 else{// in acqua: tiene lo slancio del tuffo, nuota verso chi non risponde, poi viene tirato con lui fino al varco
  s.nin=1;acquaV(h,a3);if(D>.01)a2.divideScalar(D);let ux=a3.x,uz=a3.z;
  {const v=D>.7?(s.f===3?2.4:1.45):0;ux+=a2.x*v;uz+=a2.z*v;if(s.f===3&&d.tirato){ux+=d.tirato.x;uz+=d.tirato.z}}
  const q=1-Math.exp(-dt*3.2),vh=n.hv_===undefined?0:clamp((h-n.hv_)/dt,-6,6);n.hv_=h;s.nv.x+=(ux-s.nv.x)*q;s.nv.z+=(uz-s.nv.z)*q;s.nv.y+=((h+.02-s.np.y)*34-(s.nv.y-vh)*8)*dt;s.np.addScaledVector(s.nv,dt);
  if(D<1.1){const w=Math.atan2(a2.x,a2.z);a4.set(d.c.p.x-Math.sin(w)*.62,0,d.c.p.z-Math.cos(w)*.62);s.np.x+=(a4.x-s.np.x)*(1-Math.exp(-dt*3));s.np.z+=(a4.z-s.np.z)*(1-Math.exp(-dt*3));s.nk=Math.min(1,s.nk+dt/3.4)}}
 a4.copy(d.c.p);const w=Math.atan2(a4.x-s.np.x,a4.z-s.np.z);n.wn=(n.wn??w)+wrapA(w-(n.wn??w))*(1-Math.exp(-dt*4));n.P.g.position.copy(s.np);n.P.g.quaternion.setFromAxisAngle(SU_,n.wn);
 // stesse posture del soccorritore dell'elicottero, con l'origine al petto
 const Q=nauP_.base(n,0,0,0,0),t=time;if(D<1.2){const k=.05*Math.sin(t*4);Q.bacino(0,-.40,-.10,.14,0,0).schiena(.10,0,k,.12,0,k);Q.piede('S',.18,-1.10,.05+.16*Math.sin(t*3),.2,.2,1,.2,.8).piede('D',-.18,-1.10,.05-.16*Math.sin(t*3),-.2,.2,1,-.2,.8);Q.mano('S',.24+k,-.05,.46,-.5,-.1,.8,-.7,0,-.3,.9,-.1,-.3,.7,.7,.4).mano('D',-.22,-.05,.44,.5,.1,.8,.7,0,-.3,-.9,-.1,-.3,.8,.8,.5)}
 else{const f=t*4.6,x=Math.sin(f),ki=Math.sin(f*2.6)*.16;Q.bacino(0,-.20,-.38,1.22,.12*x,.10*x).schiena(-.10,.10*x,0,-.12,.12*x,0);Q.piede('S',.13,-.36+ki,-1.16,.1,-.8,.4,.1,2.1).piede('D',-.13,-.36-ki,-1.16,-.1,-.8,.4,-.1,2.1);for(const[m,g,a]of[['S',1,f],['D',-1,f+Math.PI]]){const z=Math.sin(a),c=Math.cos(a),su=Math.max(0,c);Q.mano(m,g*(.24+.10*su),.02+.34*c,.26+.52*z,g*-.1,-.5*z-.2,1,0,-1,-.3,g*.9,.5+.4*c,-.4,.15,.15,.1)}}n.gu.set(0,.2,4);n.om=9;n.omM=12}
/* ── l'arrampicata ──
   p: pioli saliti (il bacino sale di un piolo per unita'), k: scavalco del bordo 0..1, zc: scarto lungo la barca, st quanto e' stanco. Mano e piede opposti si muovono insieme: ognuno tiene il suo piolo per mezzo giro, poi ne salta due.
   Oltre il primo piolo le mani vanno sul bordo e poi in coperta. Vale per chi viene salvato e per il marinaio che torna su dopo aver nuotato */
const RU=V3(),RV=V3(),tiene=(o,p,fa,r0,m0=.5)=>{const c=p/2+fa,k=Math.floor(c),f=c-k,i=r0-2*k,m=sstep(m0,.96,f);SCA.piolo(i,RU);SCA.piolo(i-2,RV);o.copy(RU).lerp(RV,m);const a=Math.sin(Math.PI*m);o.x+=.085*a;o.y+=.05*a;return i-2*m};
function sale(n,g,p,k,zc=0,st=0){const H=n.g.gi.bacino.y,h=H/.94,x0=XV(),y0=YV(),yp=Y0*h+p*SCA.PS,su=sstep(4.6,PM,p),k1=sstep(0,.42,k),k2=sstep(.40,.84,k),k3=sstep(.15,.75,k),tr=.012*Math.sin(time*21)*st,Q=nauP_.base(n,g*x0,0,ZV()+zc,-g*Math.PI/2),onda=Math.sin(p*Math.PI);
 const rh=Math.round((1.16-(Y0+.93)*h)/SCA.PS),rf=Math.round((1.16-(Y0-.67)*h)/SCA.PS),yF=y0+H*.95;
 Q.bacino(.035*onda*(1-k)+tr,lerp(yp,yF,sstep(0,1,k)),lerp(lerp(-.37,-.20,su),.36,k3),lerp(lerp(.14,.52,su),.05,sstep(.25,.9,k)),0,.05*onda*(1-k)).schiena(lerp(lerp(.06,.22,su),.07,k3),.06*onda*(1-k),0,lerp(lerp(.04,.10,su),.07,k3),.05*onda*(1-k),0);n.T[13]=lerp(lerp(-.22,-.38,su),.02,k3);
 // piedi: sui pioli con l'avampiede, poi uno alla volta in coperta
 for(const[m,q,fa,ar,kk,pz]of[['S',1,.5,0,k1,.30],['D',-1,0,-1,k2,.42]]){tiene(b1,p,fa,rf+(fa?1:0));const a=Math.sin(Math.PI*kk),z=x0-b1.x-.075;Q.piede(m,q*lerp(.13,.12*h,kk),lerp(b1.y+.035+n.an,y0+n.an,sstep(0,.75,kk))+.16*a,lerp(z,pz,kk),q*lerp(.62,.15,kk),lerp(.35,.1,kk),1,q*lerp(.22,.12,kk),lerp(.10,0,kk))}
 // mani: dita sopra il piolo e giu' dietro; sul bordo e in coperta a palmo aperto; alla fine le tende ai marinai
 for(const[m,q,fa]of[['S',1,0],['D',-1,.5]]){const i=tiene(b1,p,fa,rh+(fa?1:0)),w=sstep(.35,-.45,i),y=lerp(b1.y,y0+.02,w),z=x0-b1.x-lerp(.028,0,w),kk=sstep(.05,.55,k);
  Q.mano(m,q*lerp(lerp(.17,.23,w),.34*h,kk),lerp(y,y0+1.02*h,kk),lerp(z,.62,kk),0,lerp(lerp(.80,.04,w),.1,kk),lerp(.55,1,Math.max(w,kk)),q*-.35*kk,lerp(-.5,-1,Math.max(w,kk)),lerp(.85,0,Math.max(w,kk)),q*.75,lerp(-.55,-.25,w),-.5,lerp(lerp(1.42,.18,w),.5,kk),lerp(lerp(1.42,.16,w),.5,kk),lerp(.75,.15,w))}
 n.gu.set(g*(x0-1.2),lerp(y0+1.5,y0+1.35,k),ZV()+zc*.5)}
/* spalla vicina a uno dei due marinai, in misure della barca */
const spalla=(N,L,o)=>{const P=N.P,i=P.i('braS'),j=P.i('braD');b3.copy(P.mp[i]);b4.copy(P.mp[j]);for(const v of[b3,b4]){v.applyQuaternion(P.g.quaternion).add(P.g.position)}return o.copy((b3.z-b4.z)*L>0?b3:b4)};
/* in piedi in coperta, avvolto nella coperta, le mani che la tengono chiusa. v quanto cammina */
function avvolto(d,dt,v){const N=d.n,H=N.g.gi.bacino.y,h=H/.94,t=time+d.t,tr=.006*Math.sin(t*23)*sstep(.2,.8,Math.sin(t*.9)*.5+.5);if(v)andatura(N,.72,.75);else{const Q=nauP_.base(N,N.pos.x,N.pos.y,N.pos.z,N.w);Q.bacino(tr,H*.95,0,.07,0,.02*Math.sin(t*.9)).schiena(.12,0,.02*Math.sin(t*.9),.14,0,0);Q.piede('S',.12*h,N.an,-.06,.15,.1,1,.12).piede('D',-.12*h,N.an,.06,-.15,.1,1,-.12)}
 N.T[13]=.16;nauP_.mano('S',.05,H+.40*h,.21*h,-.8,.25,.3,0,-.2,-1,.8,-.7,0,.9,.9,.5).mano('D',-.05,H+.33*h,.225*h,.8,.25,.3,0,-.2,-1,-.8,-.7,0,.9,.9,.5)}
const coperta_=(d,dt,t)=>{const c=d.n.cop;if(t>.35)c.visible=true;const u=c.material.userData.u;u.apre.value=sstep(.35,1.6,t);u.ven.value=.2+.5*cur};
const aBordo_=d=>{d.st='bordo';d.posto=undefined;U.salvi=(U.salvi||0)+1;G.di('salvataggio',d);SU.ok();say(d.nome.charAt(0).toUpperCase()+d.nome.slice(1)+' a bordo','bene',3.4)};
const gocce=(o,n,r)=>{if(Math.random()<n){W(a2,o.x+rnd(r,-r),o.y,o.z+rnd(r,-r));emit(a2.x,a2.y,a2.z,B.v.x,-.5,B.v.z,.8,1)}};
/* arrivato al varco: chi ha forza sale da solo, chi no finisce nella culla */
function prendi(modo_){const d=s.d,P=d.n.P;s.f=4;s.t=0;s.u=0;s.co=0;s.att=0;s.modo=modo_;d.tirato=null;d.st='preso';d.c.fermo=1;a1.set(0,SCA.hw??0,0);W(a2,s.g*(XV()+.6),0,ZV());a2.y=SCA.hw??a2.y;boat.worldToLocal(a2);s.hl=clamp(a2.y,-1.4,.8);
 if(modo_==='scala'){d.n.cornice(boat,ZERO);d.n.om=5;d.n.omM=6.5;s.p=clamp(s.hl/SCA.PS,-2.6,1.4);s.k=0}
 else{s.p0=P.g.position.clone();boat.worldToLocal(s.p0);(s.vq??=V3());if(d.lq&&d.dq){s.vq.copy(s.p0).sub(d.lq).multiplyScalar(1/d.dq).clampLength(0,4)}else s.vq.set(0,0,0);boat.attach(P.g);s.q0=P.g.quaternion.clone();d.n.om=6;d.n.omM=7}
 G.di('agganciato',d);say(modo_==='scala'?'Ha preso la scaletta: tieni ferma la barca':'Nella culla: su, piano','sos',2.5)}
function passo(dt){if(!VED.pronta||!VED.g.visible||dt<=0||!GENTE)return;if(s.f>=2&&s.f<=6&&MZ.t==='ved'&&!MZ.pic&&modo==='uscita')dt*=mol('recupero');/* officina: il varco piu' svelto */if(!SCA.pronta)SCA.fai();s.t+=dt;s.tl=(s.tl||0)+dt;const g=s.g,mio=MZ.t==='ved'&&!MZ.pic&&modo==='uscita';
 if(mio&&(!s.d||s.d.st==='perso'||s.f<=1)){const d=DIS.vicino(B.p.x,B.p.z,110);s.d=d;if(d){a1.copy(d.c.p);boat.worldToLocal(a1);d.D_=Math.hypot(Math.max(0,Math.abs(a1.x)-XV()),Math.max(0,Math.abs(a1.z-ZV())-1));d.lx=a1.x;d.lz=a1.z;const lt=a1.x>=0?1:-1;if(s.f===0&&d.D_<85&&SCA.st!=='su'){s.f=1;chiama(lt)}else if(s.f===1&&lt!==s.g&&Math.abs(a1.x)>XV()+.35&&d.D_<60&&mz(0).st==='m'){if(SCA.st==='giu')SCA.ritira();if(SCA.st==='pacco')chiama(lt)}}else if(s.f===1&&mz(0).st==='m')s.f=0}
 VED.varco=s.f?s.g:0;const d=s.d;if(d&&d.st==='acqua'){a1.copy(d.c.p);boat.worldToLocal(a1);d.lx=a1.x;d.lz=a1.z;d.D_=Math.hypot(Math.max(0,Math.abs(a1.x)-XV()),Math.max(0,Math.abs(a1.z-ZV())-1))}
 const v=Math.abs(B.spd),A_=mz(0),B_=mz(1);if(d&&d.st==='acqua'&&s.f<3)d.lq=null;s.ind+=clamp(s.indT-s.ind,-dt/1.1,dt/1.1);
 // la scaletta: fuori bordo mentre vola la cima, dentro quando non serve piu' o la barca riparte. La butta chi ha le mani libere
 const TB=1.25,t0=s.inerte?.5:.10,kb=s.f>=2&&!s.bu0?(s.tl-t0)/TB:-1;if(s.f>=2&&s.f<4&&!s.bu&&kb>.46){s.bu=1;SCA.butta(g)}
 if(s.f<2&&SCA.st==='giu'&&(v>2.6||!d||d.D_>40))SCA.ritira();SCA.muovi(dt);
 // fasi
 if(s.f===2){if(!s.inerte){if(s.t>.95*.52+.35+d.D_*.03){s.f=3;s.t=0;s.k=0;s.co=0;s.att=0;vib(30)}}else if(s.nk>=1&&s.nuo){s.f=3;s.t=0;s.co=0;s.att=0;say('Lo tiene: tirateli verso il varco','sos',2.5)}if(d.st==='perso')perde('')}
 if(s.f===3){/* al varco, oppure un paio di metri piu' a prua se deve aspettare che il marinaio risalga */a2.set(g*(XV()+(s.att?.80:.60)),0,ZV()+(s.att?1.5:0));W(a3,a2.x,0,a2.z);a4.copy(a3).sub(d.c.p).setY(0);const D=a4.length();
  if(d.st!=='acqua')perde('');else if(v>3.0||d.D_>34){perde('Cima persa: la barca andava troppo veloce')}
  else{const f=clamp(D,.0,1);a4.divideScalar(D||1).multiplyScalar(lerp(.9,1.35,sstep(2,12,D))*f*(d.riparo?1.15:1));a4.x+=B.v.x*sstep(9,2,D);a4.z+=B.v.z*sstep(9,2,D);(d.tirato??=V3()).copy(a4);(d.lq??=V3()).copy(d.n.P.g.position);boat.worldToLocal(d.lq);d.dq=dt;
   if(s.att){if(B_.st==='m')prendi('culla')}
   else if((D<.95&&(s.co=(s.co||0)+dt)>.5||D<1.6&&s.t>22)&&SCA.st==='giu'&&SCA.t>.9){if(s.nuo){/* il marinaio risale per primo: a tirare la culla bisogna essere in due */s.att=1;s.nuo=0;s.nin=0;B_.cornice(VED.g,ZERO);B_.st='s';B_.ts=0;B_.k_=0;W(a1,g*(XV()+.6),0,ZV());a1.y=SCA.hw;boat.worldToLocal(a1);B_.p_=clamp(clamp(a1.y,-1.4,.8)/SCA.PS,-2.6,1.4)}else prendi(d.mente>.35?'scala':'culla')}}}
 if(s.f===4&&s.modo==='scala'){// a strappi: tira, riposa, tira. Chi e' piu' freddo va piu' piano
  const N=d.n,st=1-d.mente*.85;if(s.t>.8&&s.p<PM)s.p=Math.min(PM,s.p+dt*lerp(1.25,1.95,d.mente)*(1-.55*Math.cos(s.p*6.28319)));{W(a1,g*(XV()+.6),0,ZV());a1.y=SCA.hw??a1.y;boat.worldToLocal(a1);s.hl+=(clamp(a1.y,-1.4,1.1)-s.hl)*(1-Math.exp(-dt*6));const pg=s.hl/SCA.PS-.3;if(s.p<pg)s.p=Math.min(PM,s.p+Math.min(pg-s.p,dt*6))/* l'onda che sale lungo la fiancata lo solleva con se' */}
  if(s.p>PM-.2)s.k=Math.min(1,s.k+dt/1.6);if(s.p>4.4)s.indT=1;s.u=(s.p+2)/(PM+2)*.8+s.k*.2;
  sale(N,g,s.p,s.k,0,st);const kv=sstep(0,1.2,s.t);N.om=lerp(4.5,11,kv);N.omM=lerp(5.5,14,kv);N.soc=0;N.boc=.18+.12*Math.sin(time*3.1);N.lod(0);N.risolvi(dt);const ir=Math.round((1.16-(Y0+s.p*SCA.PS-.75))/SCA.PS);SCA.peso.length=0;if(s.k<.4)for(const e of[0,1])SCA.peso.push({i:clamp(ir+e,1,SCA.N-1),f:42,x:-6});
  gocce(a1.copy(N.P.rad),dt*lerp(46,12,s.u),.22);if(s.k>=1){s.f=5;s.t=0;SCA.peso.length=0;N.pos.set(g*(XV()-.36),VED.ponte(ZV()),ZV());N.w=-g*Math.PI/2;N.fa=0;aBordo_(d)}}
 if(s.f===4&&s.modo==='culla'){s.u=Math.min(1,s.u+dt/6.4);const u=s.u,P=d.n.P,k=sstep(0,.26,u),r=sstep(.22,.96,u);W(a1,g*(XV()+.6),0,ZV());a1.y=SCA.hw??a1.y;boat.worldToLocal(a1);s.hl+=(clamp(a1.y,-1.5,.9)-s.hl)*(1-Math.exp(-dt*5));
  const x=lerp(lerp(XV()+.52,XV()+.33,sstep(0,.3,r)),XV()-.40,sstep(.64,1,r)),y=lerp(lerp(s.hl-.12,YV()+.36,sstep(0,.74,r)),YV()+.14,sstep(.80,1,r));a1.set(g*x,y,ZV());P.g.position.lerpVectors(s.p0,a1,k).addScaledVector(s.vq,(1-Math.exp(-4*s.t))/4*(1-k));e1.set(0,0,g*r*Math.PI*2,'YXZ');q1.setFromEuler(e1);P.g.quaternion.slerpQuaternions(s.q0,q1,k);if(k>=1)P.g.quaternion.copy(q1);disteso(d);d.n.gu.set(0,3,0);d.n.lod(0);d.n.risolvi(dt);if(r>.42)s.indT=1;
  palmo(A_,g>0?'S':'D',b1);palmo(B_,g>0?'D':'S',b2);s.mani=[b1.clone(),b2.clone()];SCA.culla({x,y,hx:g*(b1.x+b2.x)/2,hy:(b1.y+b2.y)/2,de:sstep(.70,.94,r),mani:s.mani},dt);if(r<.7)gocce(a2.copy(P.g.position).setY(y-.2),dt*40,.5);
  if(u>=1){s.f=5;s.t=0;s.p1=P.g.position.clone();aBordo_(d)}}
 const altri=DIS.inAcqua().length>0;
 if(s.f===5&&s.modo==='scala'){avvolto(d,dt,0);d.n.om=5;d.n.omM=6;d.n.boc=0;d.n.gu.set(g*(XV()-1.4),YV()+1.4,ZV()-.8);d.n.risolvi(dt);coperta_(d,dt,s.t);if(!altri&&SCA.st==='giu'&&s.t>.9)SCA.ritira();
  if(s.t>2.3){s.f=6;s.t=0;s.indT=0;const i=s.pan.length;d.n.pas=[[g*2.22,-2.55],[g*2.02,-3.35],[g*1.30,-3.98],[VED.J.panca[0]+(i-1)*-.55,-3.92]];d.n.ip=0;d.n.om=8;d.n.omM=9;if(B_.st==='m'){alPosto(B_,g);B_.st='a'}}}
 else if(s.f===6&&s.modo==='scala'){const N=d.n,fin=va_(N,dt,.86,.6);avvolto(d,dt,1);N.gu.set(N.pos.x+Math.sin(N.w)*3,N.pos.y+1.25,N.pos.z+Math.cos(N.w)*3);N.risolvi(dt);if(fin){s.f=7;s.t=0;s.pan.push(d);s.pA=N.P.g.position.clone();s.qA=N.P.g.quaternion.clone();N.om=3.2;N.omM=3.6}}
 else if(s.f===5){const P=d.n.P;P.g.quaternion.identity();disteso(d);d.n.risolvi(dt);if(s.t>.3)coperta_(d,dt,s.t-.2);if(s.t>2.6){s.f=6;s.t=0;SCA.ritira();s.indT=0;s.tr=[[g*2.05,-3.35],[g*1.35,-3.95],[VED.J.panca[0]+(s.pan.length-1)*-.55,-3.95]];s.ti=0;s.pc=[P.g.position.x,P.g.position.z];s.wc=0;s.vc=0;for(const n of[A_,B_])if(n.st==='m')alPosto(n,g)}}
 else if(s.f===6){// portato a braccia: uno alle spalle, uno alle gambe. Prima lo alzano, poi si muovono
  const P=d.n.P,q=s.tr[s.ti],dx=q[0]-s.pc[0],dz=q[1]-s.pc[1],l=Math.hypot(dx,dz);s.vc+=((s.t<1.1?0:l<.3&&s.ti===2?.3:.85)-s.vc)*dt*2;if(l<.12){s.ti++;if(s.ti>2){s.f=7;s.t=0;s.pan.push(d);scene.updateMatrixWorld();s.pA=P.g.position.clone();s.qA=P.g.quaternion.clone();d.n.om=3.2;d.n.omM=3.6}}else{s.pc[0]+=dx/l*s.vc*dt;s.pc[1]+=dz/l*s.vc*dt;if(s.vc>.05){const w=Math.atan2(-dx,-dz);s.wc+=wrapA(w-s.wc)*(1-Math.exp(-dt*2.4))}}
  if(s.f===6){const al=sstep(0,1.1,s.t)*.78;P.g.position.set(s.pc[0],lerp(s.p1.y,VED.ponte(s.pc[1])+.12+al+.02*Math.sin(time*7)*Math.min(1,s.vc),sstep(0,1.1,s.t)),s.pc[1]);P.g.quaternion.setFromAxisAngle(SU_,s.wc);disteso(d);d.n.risolvi(dt)}}
 if(s.f===7&&d){s.f=1;s.d=null;s.modo='';if(!altri)s.f=0}
 s.pan.forEach((x,i)=>{const N=x.n,P=N.P;if(x.st!=='bordo'||x.giu)return;const k=s.pA&&i===s.pan.length-1?sstep(0,2,(x.tp=(x.tp||0)+dt)):1;if(k<1){P.g.position.lerpVectors(s.pA,a1.set(0,0,0),k);P.g.quaternion.slerpQuaternions(s.qA,q2.identity(),k)}else{P.g.position.set(0,0,0);P.g.quaternion.identity()}const cd=camera.position.distanceTo(boat.position);P.g.visible=cd<130;if(cd<70||frameN%3===0){inPanca(x,i,dt);if(x.tp>2.2){N.om=8;N.omM=9}N.u.bagno.value=Math.max(.35,N.u.bagno.value-dt*.01);N.risolvi(dt)}const lo=cd>34?1:0;if(lo!==N.l)N.lod(lo)});
 // finito tutto: rientrano quando la scaletta e' di nuovo a posto
 if(s.f===0&&SCA.st==='pacco'){s.indT=0;if(A_.st==='m'||B_.st==='m')rientra()}
 // marinai
 for(const n of VED.mozzi){if(n.rit>0){n.rit-=dt;n.P.g.visible=n.rit<=0;if(n.rit>0)continue;andatura(n);n.subito()}if(!n.P.g.visible)continue;const cd=camera.position.distanceTo(boat.position),mo=1-clamp((n.mor=Math.max(0,(n.mor||0)-dt))/1.2,0,1);n.om=lerp(3.2,9,mo);n.omM=lerp(3.8,11,mo);const at=n.i===0,L=lato(n);
  if(n.st==='c'){if(va_(n,dt,2.0,.35+cur*.5)){n.st='m';n.mor=.6}}
  else if(n.st==='r'){if(va_(n,dt,1.6,.4)){n.st='d';n.P.g.visible=false;continue}}
  else if(n.st==='t'){nuotaM(n,dt)}
  else if(n.st==='s'){// risale per la scaletta: e' allenato, va svelto; poi si mette al suo posto
   n.ts+=dt;if(n.ts>.5&&n.p_<PM)n.p_=Math.min(PM,n.p_+dt*2.9*(1-.45*Math.cos(n.p_*6.28319)));if(n.p_>PM-.3)n.k_=Math.min(1,n.k_+dt/1.1);sale(n,g,n.p_,n.k_);const kv=sstep(0,.9,n.ts);n.om=lerp(5,13,kv);n.omM=lerp(6,16,kv);if(n.p_>3)s.indT=Math.max(s.indT,0);
   if(n.k_>=1){n.st='c';n.mor=1;n.pos.set(g*(XV()-.36),YV(),ZV());n.w=-g*Math.PI/2;n.pas=[[g*(XV()-.62),zM(n)]];n.ip=0;andatura(n)}}
  else if(n.st==='a'){// accompagna: mezzo passo dietro, una mano sulla schiena e l'altra pronta al gomito
   const N=d&&d.n,q=N&&s.f===6&&s.modo==='scala'?N:null;if(q){const dx=q.pos.x-n.pos.x,dz=q.pos.z-n.pos.z,l=Math.hypot(dx,dz)||1,m=Math.max(0,l-.56),st=Math.min(m,1.5*dt);n.vv=(n.vv||0)+(st/dt-(n.vv||0))*(1-Math.exp(-dt*6));n.pos.x+=dx/l*st;n.pos.z+=dz/l*st;n.pos.y+=(VED.ponte(n.pos.z)-n.pos.y)*(1-Math.exp(-dt*9));n.w+=wrapA(Math.atan2(dx,dz)-n.w)*(1-Math.exp(-dt*6));n.fa+=st/.58*Math.PI;andatura(n,clamp(n.vv*1.2,.12,.8),.5);const i=q.P.i('torace');b3.copy(q.P.mp[i]).applyQuaternion(q.P.g.quaternion).add(q.P.g.position);const c=Math.cos(n.w),e=Math.sin(n.w),Q=nauP_.base(n,0,0,0,0);Q.mano('D',b3.x-e*.17-c*.04,b3.y+.10,b3.z-c*.17+e*.04,e*.35,.75,c*.35,e,-.1,c,-c*.8-e*.3,-.7,e*.8-c*.3,.25,.25,.2).mano('S',b3.x-e*.05+c*.25,b3.y-.16,b3.z-c*.05-e*.25,e,.1,c,-c,.05,e,c*.8,-.7,-e*.8,.7,.7,.4)}
   else{n.st=s.f&&altri?'c':'r';n.pas=n.st==='c'?giro(s.g,n.i):[[s.g*1.0,-4.02],PORTA];n.ip=0}}
  else if(n.st==='m'){const vv=d?1-sstep(15,70,d.D_??99):0,cu=s.modo==='culla',Mp=o=>spalla(d.n,L,o);
   if(s.f===6&&cu){// con le mani sotto la barella umana
    const z=s.pc[1]+Math.cos(s.wc)*L*.95,x=s.pc[0]+Math.sin(s.wc)*L*.95,e=1-Math.exp(-dt*lerp(1.5,5,sstep(0,1.4,s.t)));n.pos.x+=(x-n.pos.x)*e;n.pos.z+=(z-n.pos.z)*e;n.pos.y=VED.ponte(n.pos.z);const w=Math.atan2(s.pc[0]-n.pos.x,s.pc[1]-n.pos.z);n.w+=wrapA(w-n.w)*(1-Math.exp(-dt*6));n.fa+=s.vc*dt/(.55)*Math.PI;andatura(n,.15+.6*Math.min(1,s.vc),.6);const Q=nauP_,y=lerp(.30,.86,sstep(.1,1.1,s.t));if(s.t<1.1){const q=1-sstep(0,1.1,s.t);Q.bacino(0,.94*(.93-.42*q),-.10*q,.10+.55*q,0,0).schiena(.10+.18*q,0,0,.12+.16*q,0,0)}Q.mano('S',.20,y,.44,0,-.3,1,0,1,.1,.6,-.2,-.8,.9,.9,.3).mano('D',-.20,y,.44,0,-.3,1,0,1,.1,-.6,-.2,-.8,.9,.9,.3);n.om=6;n.omM=8;n.portava=1}
   else{if(n.portava){n.portava=0;n.st='c';n.pas=giro(s.g,n.i);n.ip=0;if(!altri)n.pas=[PORTA],n.st='r';continue}n.w=g*Math.PI/2;alPosto(n,g);const bu=kb>0&&kb<1&&(s.inerte?at:!at);
    if(SCA.st==='su'&&at&&s.f<6){n.om=8;n.omM=11;PO.ritira(n,g,s.tl)}
    else if(bu){n.om=11;n.omM=14;PO.butta(n,g,kb)}
    else if(s.f===2&&at&&!s.inerte){n.om=15;n.omM=18;PO.lancio(n,g,s.t/.95)}
    else if(s.f===3&&at||s.f===2&&s.inerte)PO.tira(n,g,time+n.i*.6);
    else if(s.f===4&&cu){n.om=8;PO.tira(n,g,time*.85+n.i*.8)}
    else if(s.f===4&&(s.p>4.0||s.k>0)){n.om=7;n.omM=9;PO.afferra(n,g,Mp(b1),clamp((s.p-4)/4,0,1)*.6+s.k*.4)}
    else if(s.f===4&&at)PO.tira(n,g,time*.8);
    else if(s.f===5&&!cu&&(!at||s.t<.9)){n.om=6;n.omM=8;PO.afferra(n,g,Mp(b1).setY(b1.y+.09),1)}
    else if(s.f===5&&cu){n.om=5;n.omM=7;const Q=PO.base(n,g);Q.bacino(0,.50,-.02,.42,-.30*L*g,0).schiena(.20,-.1*L*g,0,.20,-.1*L*g,0);n.T[13]=.05;Q.piede('S',.15,.07,-.20,.15,-.4,1,.1,1.3).piede('D',-.16,n.an,.20,-.2,.6,1,-.1);d.n.P.g.updateWorldMatrix(true,false);const z=ZV()+L*.34,x=g*(XV()-.44),y=YV()+.30,R_=nauP_.base(n,0,0,0,0);R_.mano('S',x,y+.02,z+g*-.13,g*.8,-.35,-L*.3,0,-1,0,-g*.5,.2,-g*.6,.25,.25,.2).mano('D',x,y,z+g*.13,g*.8,-.35,-L*.3,0,-1,0,-g*.5,.2,g*.6,.25,.25,.2)}
    else if(s.f>=5||!d||d.st!=='acqua'&&s.f!==4){n.om=5;n.omM=6;PO.riposo(n,g,time)}
    else PO.attesa(n,g,time+n.i*1.3,vv*(at?1:.3))}}
  if(n.st!=='t'&&n.st!=='s'){if(d&&d.st==='acqua'){a1.copy(d.c.p);boat.worldToLocal(a1);n.gu.lerp(a1,1-Math.exp(-dt*4))}else if(d&&d.n&&s.f>=4&&s.f<7){a1.copy(d.n.P.mp[d.n.P.i('testa')]).applyQuaternion(d.n.P.g.quaternion).add(d.n.P.g.position);n.gu.lerp(a1,1-Math.exp(-dt*5))}else n.gu.lerp(a1.set(n.pos.x+Math.sin(n.w)*4,1.6+n.pos.y,n.pos.z+Math.cos(n.w)*4),1-Math.exp(-dt*3))}
  if(cd<70||cd<200&&frameN%2)n.risolvi(dt)}
 SCA.mostra();
 /* cima: in volo, poi tesa fra le mani di chi tira e chi e' in acqua; mentre sale resta come sicura, dal fianco del marinaio al petto di chi si arrampica */
 if(ZAT){const sic=s.f===4&&s.modo==='scala',su=s.f===2&&(!s.inerte&&s.t>.5||s.inerte&&s.nin)||s.f===3||sic;s.cr=Math.max(0,(s.cr||0)-dt*1.6);
  if(su){s.sic=sic?Math.min(1,(s.sic||0)+dt*.9):0;palmo(A_,'D',a1);if(sic){const P=A_.P,i=P.i('bacino');a3.set(.16,.06,.10).applyQuaternion(P.mq[i]).add(P.mp[i]);a1.lerp(a3,sstep(.35,1,s.sic))}a1.applyMatrix4(boat.matrixWorld);NAS.y=(d.hv??0)-.1;
   if(sic){const P=d.n.P,i=P.i('torace');a2.set(0,.02,.17).applyQuaternion(P.mq[i]).add(P.mp[i]).applyMatrix4(boat.matrixWorld);NAS.y=-99}else if(s.nuo&&B_.st==='t'){const nn=B_.P.g.position;a2.set(nn.x,nn.y+.05,nn.z)}else{palmo(d.n,'D',a2).applyMatrix4(d.n.P.g.matrixWorld);a2.lerp(a3.copy(d.n.P.g.position).setY(d.n.P.g.position.y+.10),1-(d.mente>.25?d.ti||0:0))}
   if(s.f===2&&!s.inerte){const T1=.35+d.D_*.03;cima(a1,a2,0,Math.min(.999,clamp((s.t-.5)/T1,0,1)))}else cima(a1,a2,sic?.05+.10*sstep(2,5,s.p):.05+a1.distanceTo(a2)*(.03+.015*Math.sin(time*3.5)))}else if(MZ.t==='ved')ZAT.cim.visible=ZAT.gal.visible=false}
 // la barca fa riparo se la persona sta sottovento
 if(d&&d.st==='acqua'){const e=boat.matrixWorld.elements;d.riparo=(e[0]*windD.x+e[2]*windD.y)*Math.sign(d.lx)>.45&&d.D_<18?1:0;
  // passare sopra qualcuno e' l'errore da non fare mai
  if(Math.abs(d.lx)<XV()+.1&&d.lz>-9&&d.lz<9&&v>1.6){d.v.x+=e[0]*Math.sign(d.lx||1)*6*dt*8;d.v.z+=e[2]*Math.sign(d.lx||1)*6*dt*8;if((s.avv=(s.avv||0)-dt)<0){s.avv=3;d.T-=.5;danno(2);say('Attento: ci sei sopra! Ferma le macchine','male',2.5)}}}
 // quanto la ripresa del varco si sposta fuori bordo per far vedere la salita (la usa VED.cam)
 if(!(s.vs>.004))s.vg=s.g;   // lato della ripresa: cambia solo quando la ripresa e' gia' rientrata, se no salterebbe da una murata all'altra
 s.vs=(s.vs||0)+(s.vg===s.g&&(s.f>=2&&s.f<6||s.f===6&&s.t<.6)?1:0)*(1-Math.exp(-dt*1.7))-(s.vs||0)*(1-Math.exp(-dt*(s.vg===s.g?1.7:3)))}
G.ogni.push(dt=>{try{passo(dt)}catch(e){if(!s.guai){s.guai=1;console.error(e)}}});
Object.assign(s,{zero,puo,lancia,sale,scalda(){SCA.fai()}});return s})();
G.dev={...G.dev,REC};
