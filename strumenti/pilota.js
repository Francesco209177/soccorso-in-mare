// Pilota automatico per le prove: gira nella pagina, dopo mare_cpu.js. PIL.corri(secondi, finche?) fa scorrere la partita senza disegnare e governa da solo:
// esce dal porto, va alla zattera, si ferma accanto, aspetta il recupero, rientra. Torna il tempo passato.
window.PIL=(()=>{const s=__sim,d=s.G.dev,G=s.G,wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));let t=0;const log=[];
const versoP=(x,z,v)=>{const B=s.B,dx=x-B.p.x,dz=z-B.p.z,D=Math.hypot(dx,dz),e=wrap(Math.atan2(dx,dz)-(B.hd||0));s.S.rud=Math.max(-1,Math.min(1,-e*1.6));const vv=v??99;s.S.thr=B.spd<vv?Math.min(1,.35+(vv-B.spd)*.25):-.35;if(Math.abs(e)>1.2)s.S.thr=Math.min(s.S.thr,.5);return D};
const giro=()=>{const u=d.U();if(!u||u.fine>1)return;const B=s.B,R=u.onda;
 if(R.on&&!R.hit&&R.eta<6&&u.sos.k<.05){const e=wrap(Math.atan2(-R.dx,-R.dz)-(B.hd||0));s.S.rud=Math.max(-1,Math.min(1,-e*1.8));s.S.thr=.7;return}
 const p=(X,Z)=>d.toW(X,Z);
 if(u.sos.s<1||u.dP<130&&u.sos.s===1&&u.Z<70){versoP(...p(0,u.Z<45?70:260));return}
 if(u.sos.s===1){const q=u.sos,D=Math.hypot(q.x-B.p.x,q.z-B.p.z);if(D<19||PIL.fermo&&D<24){PIL.fermo=1;s.S.rud*=.9;s.S.thr=B.spd>.4?-.5:B.spd<-.4?.4:0}else{PIL.fermo=0;
   // vicino alla zattera: se la prua non punta li' si rallenta quasi a zero e si gira sul posto, se no le si gira intorno senza mai arrivare
   const e=Math.abs(wrap(Math.atan2(q.x-B.p.x,q.z-B.p.z)-(B.hd||0)));versoP(q.x,q.z,D>120?99:D<60&&e>.45?.5:D>60?5:D>35?3:1.9)}return}
 // rientro: prima la bocca del porto, poi la banchina
 if(u.Z>75)versoP(...p(0,60),u.dP>220?99:4);else versoP(...p(0,-26),u.Z>20?3.6:2.4)};
return{log,fermo:0,giro,get t(){return t},corri(sec,fin){__cfg.sea=window._sea??=mkSea();const n=Math.round(sec/.033);let i=0;for(;i<n;i++){giro();s.tick(.033);t+=.033;if(fin&&fin(d.U(),i))break}__cfg.sea=undefined;return i*.033}}})();
