// Pilota automatico per le prove: gira nella pagina, dopo mare_cpu.js. PIL.corri(secondi, finche?) fa scorrere la partita senza disegnare e governa da solo il mezzo in uso,
// usando gli stessi comandi del giocatore (ELI.c, VER.c, S.thr, S.rud e i bottoni d'azione). Torna il tempo passato.
window.PIL=(()=>{const s=__sim,d=s.G.dev,wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),cl=(x,a,b)=>Math.min(b,Math.max(a,x));let t=0;const log=[];
const premi=id=>{const a=d.AZI.find(a=>a.id===id);if(a&&a.quando()){a.fai();return 1}return 0};
/* ── elicottero ── */
const vola=(x,z,q,vmax=60,giu=0)=>{const E=d.ELI,c=E.c,dx=x-E.p.x,dz=z-E.p.z,D=Math.hypot(dx,dz),e=wrap(Math.atan2(dx,dz)-E.hd),co=Math.cos(E.hd),si=Math.sin(E.hd),vf=E.v.x*si+E.v.z*co,vl=E.v.x*co-E.v.z*si;c.av=c.la=c.gi=0;
 if(D>26){c.gi=cl(e*1.6,-1,1);const vm=Math.min(vmax,Math.max(2.5,(D-10)*.16+Math.max(0,4-Math.abs(e)*4)));c.av=Math.abs(e)<.6?(vf<vm?1:vf>vm+4?-.5:0):0}
 else{const f=dx*si+dz*co,l=dx*co-dz*si,K=d.VER.on?.30:.16;c.av=Math.abs(f)>1.1?cl(f*K-vf*.25,-1,1):0;c.la=Math.abs(l)>1.1?cl(l*K-vl*.25,-1,1):0;if(Math.abs(c.av)<.06)c.av=0;if(Math.abs(c.la)<.06)c.la=0}
 const dq=q-E.hm;c.su=Math.abs(dq)>2?cl(dq*.12-E.v.y*.12,-1,1):0;return D};
const eli=()=>{const u=d.U(),E=d.ELI,V=d.VER,P=d.PIAZ;V.c=0;const n=d.DIS.vicino(E.p.x,E.p.z);
 if(E.giri<.98&&E.ac){for(const k in E.c)E.c[k]=0;return}
 if(V.on===1&&V.st!=='pronto'){// il gancio sta a dritta: si porta il gancio sopra la persona
  const a=V.d&&V.st==='su'?null:n;if(a){const co=Math.cos(E.hd),si=Math.sin(E.hd),gx=-1.52*co+.6*si,gz=1.52*si+.6*co;vola(a.c.p.x-gx,a.c.p.z-gz,17,3)}else{for(const k in E.c)E.c[k]=0}
  if(V.st==='su')V.c=-1;else if(V.st==='giu'){const h=E.h+2;if(V.sub>.5)V.c=V.L<V.p.distanceTo(E.gancio(E._g??=s.V()))*1.12+1.2?1:V.L>V.p.distanceTo(E._g)*1.35+4?-1:0;else V.c=V.L<h+3?1:0}return}
 if(n&&!u.fine){const D=vola(n.c.p.x+1.2,n.c.p.z,D_(n,E)>260?70:17,60);if(!n.visto&&D<120)n.visto=1;if(D<4.5&&Math.hypot(E.v.x,E.v.z)<1.6&&E.hm<24&&E.hm>10){premi('cala')}return}
 // rientro: alto fino alla piazzola, poi giu' piano
 const D=P.dist(E.p.x,E.p.z),q=D>45?60:D>3.2?16:-2;vola(P.w.x,P.w.z,q+(D<=45?P.y:0),D<200?16:60);if(D<3.2&&Math.hypot(E.v.x,E.v.z)<1.4)E.c.su=E.p.y-P.y>6?-.45:-.22;else if(D<3.2)E.c.su=0};
const D_=(n,E)=>Math.hypot(n.c.p.x-E.p.x,n.c.p.z-E.p.z);
/* ── motovedetta ── */
const versoP=(x,z,v)=>{const B=s.B,dx=x-B.p.x,dz=z-B.p.z,D=Math.hypot(dx,dz),e=wrap(Math.atan2(dx,dz)-(B.hd||0));s.S.rud=cl(-e*1.6,-1,1);const vv=v??99;s.S.thr=B.spd<vv?Math.min(1,.35+(vv-B.spd)*.25):-.35;if(Math.abs(e)>1.2)s.S.thr=Math.min(s.S.thr,.5);return D};
const ved=()=>{const u=d.U(),B=s.B,R=u.onda,X=d.REC,p=(X_,Z)=>d.toW(X_,Z);
 if(R.on&&!R.hit&&R.eta<6){const e=wrap(Math.atan2(-R.dx,-R.dz)-(B.hd||0));s.S.rud=cl(-e*1.8,-1,1);s.S.thr=.7;return}
 const n=d.DIS.vicino(B.p.x,B.p.z);if(X.f>=2&&X.f<=7&&X.d){s.S.rud*=.9;s.S.thr=B.spd>.35?-.4:B.spd<-.35?.35:0;return}
 if(u.far<150&&u.Z<70){// lascia il pontile: prima in mezzo al porto, poi dritto fra i fanali
  versoP(...(u.Z<40&&u.X>14?p(3,46):p(0,u.Z<45?70:260)),u.Z<40&&u.X>14?5:99);return}
 if(n&&!u.fine){const D=Math.hypot(n.c.p.x-B.p.x,n.c.p.z-B.p.z);if(!n.visto&&D<130)n.visto=1;if(D<17||PIL.fermo&&D<23){PIL.fermo=1;s.S.rud*=.9;s.S.thr=B.spd>.4?-.5:B.spd<-.4?.4:0;premi('cima')}else{PIL.fermo=0;const e=Math.abs(wrap(Math.atan2(n.c.p.x-B.p.x,n.c.p.z-B.p.z)-(B.hd||0)));
   // si passa di fianco, a otto metri, non addosso
   const w=Math.atan2(n.c.p.x-B.p.x,n.c.p.z-B.p.z),o=D<90?7.5:0;versoP(n.c.p.x+Math.cos(w)*o,n.c.p.z-Math.sin(w)*o,D>140?99:D<60&&e>.5?.6:D>60?5.5:D>32?3:1.8)}return}
 if(u.Z>75)versoP(...p(0,60),u.dP>240?99:4.5);else if(u.Z>47&&u.X<30)versoP(...p(0,34),4);else versoP(...p(d.MOOR.x-3,d.MOOR.z),Math.hypot(u.X-d.MOOR.x,u.Z-d.MOOR.z)>40?4:2.4)};
/* ── gommone e moto d'acqua: ci si ferma col naufrago accanto alla zona di recupero (a sinistra), poi si afferra ── */
const pic=()=>{const u=d.U(),B=s.B,L=d.LEG,Z=L.mio().cf.Z,p=(X_,Z_)=>d.toW(X_,Z_),ferma=()=>{s.S.rud*=.9;s.S.thr=B.spd>.3?-.4:B.spd<-.3?.3:0};
 if(L.f>=2){ferma();return}
 if(u.far<150&&u.Z<70){versoP(...(u.Z<40&&u.X>14?p(3,46):p(0,u.Z<45?70:260)),u.Z<40&&u.X>14?5:99);return}
 const n=L.libero()?d.DIS.vicino(B.p.x,B.p.z):null;
 if(n&&!u.fine){const dx=n.c.p.x-B.p.x,dz=n.c.p.z-B.p.z,D=Math.hypot(dx,dz),q=L.d===n&&n.D_!=null?n:null;if(!n.visto&&D<130)n.visto=1;
  if(q&&(q.D_<1.5||PIL.fermo&&q.D_<2.5)&&Math.abs(B.spd)<3){PIL.fermo=1;ferma();premi('prendi');return}
  PIL.fermo=0;if(D>45||PIL.wn!==n){PIL.wn=n;PIL.w0=Math.atan2(dx,dz)}
  const w=PIL.w0,off=Z.x+Z.o+.3,tx=n.c.p.x-Math.cos(w)*off-Math.sin(w)*Z.z,tz=n.c.p.z+Math.sin(w)*off-Math.cos(w)*Z.z,Dt=Math.hypot(tx-B.p.x,tz-B.p.z),e=Math.abs(wrap(Math.atan2(tx-B.p.x,tz-B.p.z)-(B.hd||0)));
  if(Dt<1.1){ferma();premi('prendi');return}if(Dt<9&&e>1.9)PIL.w0=Math.atan2(dx,dz);   // passato oltre: si riparte da qui
  versoP(tx,tz,D>140?99:e>.7&&Dt<50?1.2:Dt>60?8:Dt>25?4:Dt>8?2.2:1.1);return}
 // rientro: fuori dal porto, in mezzo, poi al proprio posto dal lato del mare
 if(u.Z>75)versoP(...p(0,60),u.dP>240?99:6);else if(u.Z>47&&u.X<30)versoP(...p(0,34),5);else{const t=d.PIAZ.porto(...(d.MZ.pic==='gom'?[-38.8,18]:[-33.8,27.5])),D=Math.hypot(u.X-t[0],u.Z-t[1]);if(D<2)ferma();else versoP(...p(t[0],t[1]),D>40?5:D>12?2.6:1.5)}};
const giro=()=>{const u=d.U();if(!u||u.fine>1)return;d.MZ.t==='eli'?eli():d.MZ.pic?pic():ved()};
return{log,guida:1,fermo:0,giro,premi,vola,get t(){return t},corri(sec,fin,dt=.033){__cfg.sea=window._sea??=mkSea();const n=Math.round(sec/dt);let i=0;for(;i<n;i++){giro();s.tick(dt);t+=dt;if(fin&&fin(d.U(),i))break}__cfg.sea=undefined;return i*dt}}})();
