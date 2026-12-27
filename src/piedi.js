/* ───────── PIEDI: girare la base a piedi, in prima persona. Dal menu «A piedi nella base»; si entra in hangar, sede e torre, si scende al pontile, si sale sui mezzi e si parte.
   Posizione in misure della base (u verso il largo, v lungo il molo). Dove si puo' stare lo dice base.json: gri (celle occupate, gia' allargate del raggio di chi cammina), rampa, passo (passerella), ost (ostacoli di una mappa sola).
   PIEDI.on si cammina; PIEDI.vai() comincia, PIEDI.esci() torna al menu ───────── */
const PIEDI=(()=>{const s={on:0,liv:0,u:0,v:0,y:0,ya:0,pi:0},TS=new Set(),occhi=1.67;let J=null,gz=0,lock=0,dr=null,tP=0,fase=0,vel=0,vx=0,vz=0,yo=0,fr_=0;
const gri=n=>{const q=J.gri[n];if(!q.a){const b=atob(q.b);q.a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)q.a[i]=b.charCodeAt(i)}return q};
const pieno=(n,u,v)=>{const q=gri(n),i=Math.floor((u-q.x)/q.p),j=Math.floor((v-q.z)/q.p);if(i<0||j<0||i>=q.nx||j>=q.nz)return 1;const k=i*q.nz+j;return q.a[k>>3]>>(7-(k&7))&1};
/* quota del pavimento in quel punto, la piu' vicina a y; null se non si puo' stare. dov: dove si e' (per il rumore dei passi) */
let dov='';
function quota(u,v,y){let m=null,e=.80;const c=(h,n)=>{const d=Math.abs(h-y);if(d<e){e=d;m=h;dov=n}};
 if(s.liv===1){if(!pieno('torre',u,v))c(J.torre[1]+.012,'torre');return m}
 const Y=J.y;if(u>-18.32&&u<17.25&&v>-43.7&&v<15.75&&u+v<30.7&&u-v<58.7&&!pieno('piano',u,v)&&!J.ost[MO].some(([a,b,r])=>Math.hypot(u-a,v-b)<r+.24))c(Y+(u>-17.4&&u<-6.2&&v<-25.05||u>-2.9&&u<15.9&&v<-20.6&&v>-40.9?.02:0),v<-25.05&&u<-6?'casa':v<-20.6&&u>-3?'hangar':'piazzale');
 {const[xr,yr,a,b]=J.rampa;if(u<-18.15&&u>-27.5&&v>a+.36&&v<b-.36){let i=0;while(i<xr.length-2&&u<xr[i+1])i++;c(yr[i]+(yr[i+1]-yr[i])*clamp((u-xr[i])/(xr[i+1]-xr[i]),0,1),'rampa')}}
 if(u<-25.4&&u>-28.75&&v>-9.8&&v<-2.2)c(2.09,'molo');
 {const[a,b]=J.passo,dx=b[0]-a[0],dz=b[2]-a[2],l=dx*dx+dz*dz,t=((u-a[0])*dx+(v-a[2])*dz)/l,h=Math.abs((u-a[0])*dz-(v-a[2])*dx)/Math.sqrt(l);if(t>-.20&&t<1.08&&h<.42+Math.max(0,.24-t)*1.6)c(a[1]+(b[1]-a[1])*clamp(t,0,1),'passerella')}
 if(u>-33.62&&u<-30.80&&v>-9.35&&v<15.95&&!pieno('pont',u,v))c(J.pon[1]+PIAZ.pon.position.y,'pontile');return m}
/* ── cose da fare: si guarda quella piu' vicina e davanti agli occhi. n scritta, p punto (misure della base), r raggio, l livello, f azione ── */
const DICE={segnalatore:['Quando gira il rotore stai fuori dal cerchio giallo.','Vento da ponente. Ti faccio segno io quando puoi posarti.'],meccanico:['Questo cuscinetto ha finito. Meglio saperlo qui che in mare.','La A-04 è a posto, l’ho guardata io due volte.'],meccanico2:['La A-05 è senza pale. Fra tre giorni torna a volare.','Passami la chiave da diciannove. No, quell’altra.'],marinaio:['La Procella è pronta. Serbatoi pieni e cime nuove.','Con onde sopra i sei metri tieni la prua al mare. Sempre.'],operatore:['Silenzio sul sedici. Non dura mai molto.','Ho tre barche fuori. Appena cambia il tempo le richiamo.'],riposo:['Il caffè buono è in sala, quello della moka.','Turno di notte. La parte difficile è aspettare.'],divano:['Ho appena lavato la muta. Scommetto che adesso chiamano.','Siediti finché puoi.'],cuoco:['Pasta al forno alle otto. Se il mare è d’accordo.','Chi vince a calcio balilla lava i piatti. No, chi perde.'],medico:['Chi esce dall’acqua va scaldato piano. Mai di corsa.','Lettino pronto, coperte pronte. Speriamo di non usarli.']};
const NOMI={segnalatore:'Segnalatore',meccanico:'Meccanico',meccanico2:'Meccanico',marinaio:'Marinaio',operatore:'Sala operativa',riposo:'Collega',divano:'Soccorritore',cuoco:'In cucina',medico:'Infermeria'};
const dire=(chi,t,d=5.2)=>{tx('pieC',chi);tx('pieT',t);$('pieD').classList.add('on');tP=d};
function cose(){const L=[],w=(u,v)=>[u,v],T=J.torre;
 if(s.liv===0){const[eu,ev]=PIAZ.loc(ELI.p.x,ELI.p.z);
  L.push({n:'Sali sull’elicottero e decolla',k:'eli',u:eu,v:ev,r:4.3,f:()=>parti('eli')},{n:'Sali a bordo e molla gli ormeggi',k:'ved',u:-33.4,v:2.2,r:1.9,f:()=>parti('ved')},{n:'Sali sul gommone e molla gli ormeggi',k:'gom',u:-33.4,v:13.4,r:1.4,f:()=>parti('gom')},{n:'Metti in acqua la moto e parti',k:'moto',u:-31.7,v:15.5,r:1.2,f:()=>parti('moto')},{n:'Sali in torre',u:-12.65,v:-36.9,r:1.7,f:()=>piano_(1)},{n:'Registro delle uscite',u:-11.9,v:-31.1,r:1.3,f:()=>dire('Registro',PG.n?`Uscite: ${PG.n}. Persone riportate a casa: ${PG.salvati}.`:'Ancora nessuna uscita. La prima riga la scrivi tu.')},
   {n:'Bevi un caffè',u:-10.9,v:-32.0,r:1.25,f:()=>{SU.ok?.();dire('Caffè','Forte e senza zucchero. Pronto a uscire.')}},{n:'Leggi la targa',u:-16.4,v:-16.4,r:1.3,f:()=>dire('Targa','A chi esce quando gli altri rientrano.')},{n:'Guarda l’elicottero di riserva',u:8.2,v:-26.4,r:1.6,f:()=>dire('A-05 Gabbiano','Revisione delle seicento ore: pale smontate, mozzo sotto controllo.')})}
 else L.push({n:'Scendi',u:T[0]-1.9,v:T[2]-1.55,r:1.5,f:()=>piano_(0)},{n:'Guarda le chiamate',u:T[0]+.2,v:T[2]+1.9,r:1.5,f:()=>esci()});
 for(const P of PIAZ.gente){if(!P.g.visible||P.corsa)continue;const p=P.g.getWorldPosition(pA_),[u,v]=PIAZ.loc(p.x,p.z);if(Math.abs(p.y-s.y)>1.6)continue;L.push({n:'Parla',u,v,r:2.1,P,f:()=>{const d=DICE[P.ruo]||DICE.riposo;P.dt_=((P.dt_??-1)+1)%d.length;dire(NOMI[P.ruo]||'Collega',d[P.dt_]);P.guarda=6}})}return L}
const pA_=V3(),fW=V3();let scelta=null;
function scegli(){let m=null,e=1e9;const c=Math.sin(s.ya),d=Math.cos(s.ya);for(const q of cose()){const p=PIAZ.mondo(q.u,0,q.v),a=PIAZ.mondo(s.u,0,s.v),x=p.x-a.x,z=p.z-a.z,l=Math.hypot(x,z);if(l>q.r)continue;const f=l<.5?1:(x*c+z*d)/l,fr_=s.fretta&&q.k===s.fretta;if(f<(fr_?-2:.35))continue;const k=l*(q.P?.7:1)-f-(fr_?3:0);if(k<e){e=k;m=q}}scelta=m}
async function piano_(n){if(occupatoP)return;occupatoP=1;await buio(1,n?'Su per le scale…':'Giù per le scale…');s.liv=n;const T=J.torre;if(n){s.u=T[0]-1.75;s.v=T[2]-1.1;s.y=T[1];s.ya=Math.atan2(PIAZ.ax.x*.5+PIAZ.az.x,PIAZ.ax.z*.5+PIAZ.az.z)}else{s.u=-12.65;s.v=-35.6;s.y=J.y+.02;s.ya=Math.atan2(PIAZ.az.x,PIAZ.az.z)}yo=s.y;s.pi=-.05;for(let i=0;i<4;i++)await attesa(60);await buio(0);occupatoP=0}
let occupatoP=0;
const parti=async m=>{if(occupatoP)return;if(s.prima&&!s.prima(m))return;const no=mezzoNo(m);if(no){dire(MEZZI[m].n,no);return}PG.mez=m;salva();esci(1);salpa()};
/* ── si comincia fra la sede e l'hangar, guardando la piazzola: la porta e' alle spalle a sinistra, il portone a destra ── */
function vai(o){if(!o||o.u===undefined)o=null;if(s.on||!PIAZ.pronta||modo!=='porto'||occupato&&!o)return;J=PIAZ.J;s.on=1;s.liv=0;s.u=o?o.u:-4.9;s.v=o?o.v:-22.1;s.y=yo=J.y+(o?.02:0);s.ya=o?o.ya:Math.atan2(PIAZ.az.x+PIAZ.ax.x*.24,PIAZ.az.z+PIAZ.ax.z*.24);s.pi=-.04;vel=vx=vz=0;TS.clear();G.cam=cam;G.centro=ceP.copy(PIAZ.g.position);document.body.classList.add('apiedi');$('pie').hidden=false;$('pieA').hidden=false;gz=9;document.activeElement?.blur?.();pan.k=pan.v=0;chiedi();aggancia()}
const ceP=V3(),niente=()=>{noLock=1;tx('pieM','guarda (tieni premuto e trascina)')},aggancia=()=>{if(noLock)return;if(!canvas.requestPointerLock)return niente();try{const q=canvas.requestPointerLock();q?.catch?.(e=>{if(e?.name!=='AbortError')niente()})}catch(_){niente()}};let noLock=0;   // dove la pagina non puo' agganciare il mouse si trascina
document.addEventListener('pointerlockerror',()=>{if(!lock&&s.on)niente()});
function esci(muto){if(!s.on)return;if(!muto&&s.esce){s.esce();return}s.on=0;TS.clear();document.body.classList.remove('apiedi');$('pie').hidden=true;$('pieD').classList.remove('on');if(document.pointerLockElement)document.exitPointerLock?.();G.punta=puntaPrima;if(muto)return;G.cam=camPorto;ripT=0;pan.v=.375;scheda()}
let puntaPrima=null;
function chiedi(){puntaPrima=G.punta;G.punta=(t,e)=>{if(!s.on)return puntaPrima?.(t,e);if(t==='giu'){if(!lock)aggancia();dr=[e.clientX,e.clientY];return 1}if(t==='muovi'){if(!lock&&dr&&e.buttons){gira(e.clientX-dr[0],e.clientY-dr[1]);dr=[e.clientX,e.clientY]}return 1}dr=null;return 1}}
const gira=(x,y)=>{s.ya-=x*.0026;s.pi=clamp(s.pi-y*.0024,-1.35,1.30)};
document.addEventListener('pointerlockchange',()=>{lock=document.pointerLockElement===canvas});document.addEventListener('mousemove',e=>{if(s.on&&lock)gira(e.movementX,e.movementY)});
addEventListener('pointerup',()=>{dr=null});addEventListener('keyup',e=>TS.delete(e.code));addEventListener('blur',()=>TS.clear());
G.tasti.push(e=>{if(!s.on)return false;if(e.code==='Escape'){if(!e.repeat)esci();return true}if(e.code==='KeyE'||e.code==='Enter'){if(!e.repeat&&scelta&&!occupatoP){const f=scelta.f;f()}e.preventDefault();return true}if(e.code==='KeyT'){if(!e.repeat&&!occupatoP&&!s.prima)ora_p();return true}if(/^(Key[WASDQ]|Arrow|Shift|Space)/.test(e.code)){TS.add(e.code);e.preventDefault();return true}return true});
/* cambia l'ora del giorno, per vedere la base con tutte le luci */
const ORE=[['day','Giorno'],['sunset','Tramonto'],['dusk','Sera'],['night','Notte']];async function ora_p(){occupatoP=1;const i=(ORE.findIndex(o=>o[0]===S.tod)+1)%4;await buio(1,ORE[i][1]);S.tod=ORE[i][0];scatto(4);await quadri(2);await buio(0);occupatoP=0}
/* ── un passo ── */
const T_=c=>TS.has(c)?1:0,gpS=()=>{try{return gp_()}catch(e){return null}};
const urta=(u,v)=>{if(!s.corpi)return 0;for(const c of s.corpi()){if(Math.abs(s.y-c.y)>1.4)continue;const a=Math.hypot(u-c.u,v-c.v);if(a<c.r&&a<Math.hypot(s.u-c.u,s.v-c.v))return 1}return 0},qv=(u,v)=>urta(u,v)?null:quota(u,v,s.y);
const SL=[0,0];
/* un corpo davanti (il collega che corre): al passo si toglie la parte che gli entra dentro, cosi' gli si gira intorno come a una colonna */
const scansa=(a,b)=>{SL[0]=a;SL[1]=b;if(s.corpi)for(const c of s.corpi()){if(Math.abs(s.y-c.y)>1.4)continue;const x=s.u-c.u,z=s.v-c.v,l=Math.hypot(x,z);if(l<1e-3||Math.hypot(x+SL[0],z+SL[1])>=c.r)continue;const k=(SL[0]*x+SL[1]*z)/l;if(k<0){SL[0]-=k*x/l;SL[1]-=k*z/l}}return SL};
/* piccoli passi: se davanti e' chiuso si scivola lungo il muro. Rende quanta parte del passo e' riuscita */
function sposta(du,dv){const n=Math.max(1,Math.ceil(Math.hypot(du,dv)/.06));let m=0;
 for(let i=0;i<n;i++){const[a,b]=scansa(du/n,dv/n),q=qv(s.u+a,s.v+b);if(q!==null){s.u+=a;s.v+=b;s.y=q;m+=1/n;continue}const q1=qv(s.u+a,s.v);if(q1!==null&&Math.abs(a)>1e-6){s.u+=a;s.y=q1;m+=.6/n;continue}const q2=qv(s.u,s.v+b);if(q2!==null&&Math.abs(b)>1e-6){s.v+=b;s.y=q2;m+=.6/n}}
 if(s.corpi)for(const c of s.corpi()){const a=s.u-c.u,b=s.v-c.v,l=Math.hypot(a,b);if(l<c.r&&l>1e-3&&Math.abs(s.y-c.y)<1.4){const k=Math.min(c.r-l,.12)/l,q=quota(s.u+a*k,s.v+b*k,s.y);if(q!==null){s.u+=a*k;s.v+=b*k;s.y=q}}}return m}
function muovi(dt){if(occupatoP){vel*=.8;return}const P=gpS();let a=T_('KeyW')+T_('ArrowUp')-T_('KeyS')-T_('ArrowDown'),b=T_('KeyD')-T_('KeyA');const g=T_('ArrowRight')-T_('ArrowLeft');s.ya-=g*dt*1.9;if(P){a-=P[1];b+=P[0];s.ya-=P[2]*dt*2.4;s.pi=clamp(s.pi-P[3]*dt*1.8,-1.35,1.3)}const l=Math.hypot(a,b);if(l>1){a/=l;b/=l}
 const corre=T_('ShiftLeft')||T_('ShiftRight')||P?.[4]?1:0,V=(corre?4.6:2.05)*(a<0?.7:1),si=Math.sin(s.ya),co=Math.cos(s.ya),tx_=(si*a-co*b)*V,tz_=(co*a+si*b)*V,k=1-Math.exp(-dt*9);vx+=(tx_-vx)*k;vz+=(tz_-vz)*k;
 const du=(vx*PIAZ.ax.x+vz*PIAZ.ax.z)*dt,dv=(vx*PIAZ.az.x+vz*PIAZ.az.z)*dt,m=sposta(du,dv);
 quota(s.u,s.v,s.y);const w=Math.hypot(vx,vz)*Math.min(1,m*1.2);vel+=(w-vel)*(1-Math.exp(-dt*10));yo+=(s.y-yo)*(1-Math.exp(-dt*13));
 const f0=fase;fase+=dt*vel/(corre?1.18:.74)*Math.PI;if(vel>.4&&Math.floor(fase/Math.PI)!==Math.floor(f0/Math.PI))SU.passo?.(dov==='passerella'||dov==='pontile'?2:1,corre?.34:.20)}
const gp_=()=>{const g=[...(navigator.getGamepads?.()||[])].find(q=>q&&q.connected&&q.axes.length>3);if(!g)return null;const z=v=>Math.abs(v)<.16?0:v,B_=g.buttons;if(B_[0]?.pressed&&!fr_&&scelta&&!occupatoP)scelta.f();fr_=B_[0]?.pressed?1:0;if(B_[1]?.pressed){esci();return null}return[z(g.axes[0]),z(g.axes[1]),z(g.axes[2]),z(g.axes[3]),B_[10]?.pressed||B_[7]?.pressed]};
function cam(dt){dt=Math.min(dt,.05);muovi(dt);if((gz-=dt)<0)$('pieA').hidden=true;if((tP-=dt)<0)$('pieD').classList.remove('on');scegli();$('pieP').hidden=!scelta||occupatoP;if(scelta)tx('pieN',scelta.n);
 const am=Math.min(1,vel/2)*.020,p=PIAZ.mondo(s.u,yo+occhi+Math.abs(Math.sin(fase))*am*1.5-am+.004*Math.sin(time*1.1),s.v),l=Math.sin(fase)*am*.55;p.x+=-Math.cos(s.ya)*l;p.z+=Math.sin(s.ya)*l;camP.copy(p);ceP.set(p.x,PIAZ.y,p.z);const c=Math.cos(s.pi);camT.set(p.x+Math.sin(s.ya)*c*4,p.y+Math.sin(s.pi)*4,p.z+Math.cos(s.ya)*c*4);fovT=62;camera.up.set(0,1,0)}
s.urta=urta;s.sposta=sposta;const suolo=(u,v,y)=>{const l=s.liv,d=dov;s.liv=0;const q=quota(u,v,y);s.liv=l;dov=d;return q};
Object.assign(s,{vai,esci,cam,quota,suolo,dire,cose,scegli,gira,TS,muovi,scelta:()=>scelta,mio:()=>({vel,dov,lock})});return s})();
$('aPie').onclick=()=>PIEDI.vai();$('pieE').onclick=()=>PIEDI.esci();
G.dev={...G.dev,PIEDI};
