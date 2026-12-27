/* ───────── Suono dell'elicottero: rotore da fuori e da dentro (suoni/mezzi.mp3), turbine, acqua battuta dal vento delle pale, argano e cavo ─────────
   Usa gli strumenti di suono.js (SNB). Il rotore si sente da dove sta: lontano resta solo il battito grave, vicino copre tutto, in cabina diventa un rombo pieno ───────── */
const SUM=(()=>{const N_=SNB;N_.FETTE.mezzi={elE:[.37,5.05288,1],elI:[5.74287,7.38138,1]};let ch=0,A_=null,tu=null,tT=0,tC=0;const E={n:'elE',ca:'elE'},E2={n:'elE',ca:'elE'},I={n:'elI',ca:'elI'},W1={n:'ve0',ca:'arg'},W2={n:'ve2',ca:'arg'},H=N_.tappeto(['scia'],'elA',0,['wh','bandpass',1500]);
function banco(){const m=(f,q=.3)=>{const b=AC.createBiquadFilter();b.type='lowpass';b.frequency.value=f;b.Q.value=q;return b};A_=1;const fe=m(4000);A.elE=N_.canale(1,fe);const pa=N_.panno(.01);fe.connect(pa).connect(A.duc);A.elF=fe.frequency;A.elP=pa.pan;A.elI=N_.canale(1,A.duc);A.elA=N_.canale(1,A.eff);A.arg=N_.canale(1,A.duc);
 // turbine: due fischi che si rincorrono piu' un soffio
 const g=N_.canale(0,fe),o=[[1,.5],[1.013,.4],[2.71,.12]].map(([k,v])=>{const x=AC.createOscillator(),y=AC.createGain();x.type='sine';y.gain.value=v;x.connect(y).connect(g);x.start();return{f:x.frequency,k}}),s=AC.createBufferSource(),b=AC.createBiquadFilter(),h=AC.createGain();s.buffer=A.wh;s.loop=true;b.type='bandpass';b.Q.value=2.2;h.gain.value=.55;s.connect(b).connect(h).connect(g);s.start();tu={g:g.gain,o,b:b.frequency}}
function passo(){if(!AC||!A.ok||AC.state!=='running'||typeof ELI==='undefined'||!ELI.pronta)return;const e=ELI,vi=e.g.visible&&e.giri>.02;if(!vi&&!A_)return;if(!ch){ch=1;N_.striscia('mezzi')}if(!A_)banco();const t=AC.currentTime;if(t-tT<.05)return;tT=t;
 const den=e.dentro()?1:0,va=N_.va,D=N_.ascolta(e.p.x,e.p.y+2.5,e.p.z),P=N_.dove()[0],r=e.giri,car=clamp(e.car,0,1.5),casa=modo!=='uscita'&&!G.allarme,v=(vi?1:0)*sstep(.03,.5,r)*(casa?.35:1),lo=1/(1+Math.max(0,D-9)/22);
 va(A.elF,clamp(9000/(1+D/45),420,9000)*(den?.18:1),.1);va(A.elP,P,.1);
 // due copie appena scordate: il battito si addensa sotto carico
 const f=(.30+.70*r)*(1+.03*(car-.7)+.02*e.m.su);N_.gira(E,v*(den?.16:.62)*lo*(.75+.45*car),f*1.16);N_.gira(E2,v*(den?.10:.34)*Math.pow(lo,.6)*(.6+.7*sstep(.8,1.4,car)+.5*sstep(20,45,Math.hypot(e.v.x,e.v.z))),f*.58);N_.gira(I,v*den*(.50+.22*car),(.35+.65*r)*(1+.025*(car-.7)));
 const tf=640+1750*Math.pow(r,1.3)*(1+.05*(car-.8));for(const o of tu.o)va(o.f,tf*o.k,.12);va(tu.b,tf*1.9,.12);va(tu.g,(e.ac||r>.1?1:0)*vi*(casa?.3:1)*(den?.020:.050*Math.pow(lo,1.3))*sstep(.02,.3,r),.15);
 N_.stendi(H,(ROT.rot.value.w>.03&&!casa?1:0)*ROT.rot.value.w*(den?.10:.34)*Math.min(1,20/(D+6)),1.1,.3);
 // argano e cavo
 const V=VER,on=MZ.t==='eli'&&V.on===1&&!casa,q=on?Math.min(1,Math.abs(V.r||0)/2):0;N_.gira(W1,q*.13*(den||S.cam===2?1:.5*lo),1.25+.5*q-.25*clamp(V.ten/1700,0,1));N_.gira(W2,q*.06*(den||S.cam===2?1:.5*lo),1.6);
 if(on&&V.ten>1250&&t>tC){tC=t+rnd(3.2,1.2);N_.via('lamento',.07,rnd(.3,-.3),{r:rnd(1.3,.9),lp:2600,fi:.1,fo:.3,d:rnd(1.1,.6),dst:A.arg})}}
G.ogni.push(()=>{try{passo()}catch(e){if(!SUM_.g){SUM_.g=1;console.error(e)}}});const SUM_={};return{passo}})();
