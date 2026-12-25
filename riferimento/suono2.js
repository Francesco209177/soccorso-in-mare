/* Suoni dell'aggiornamento: sott'acqua, bestie, canna, guai, tensione e fanfare. Usa il banco di suono.js (SNB) e aggiunge funzioni a SU.
   Ogni suono ha la sua registrazione libera (strisce in suoni/, preparate da src/suoni2.py) e una sintesi di riserva finche' non arriva. Fuori non resta nessun nome. */
(()=>{const N=SNB,{A,FS,FAM,FETTE,RIS,RIT,chieste,canale,va,panno,finita,via,soffio,ascolta,dove,lonta,aria,tappeto,stendi,gira,suona,corda,ancia,velo,zitto,avviso,mus,stato,T0,M0,EL,VE,wv}=N,PI2=6.2832;
/*FETTE2*/
const FETTE2={sotto:{xi1:[0.25,1.17],xi2:[1.5,1.07],xi3:[2.65,1.27],xi4:[4,0.64],xi5:[4.72,0.57],xe1:[5.37,1.9],xe2:[7.35,1.7],xe3:[9.13,2.1],xe4:[11.31,0.95],xe5:[12.34,0.85],xb1:[13.27,1.1],xb2:[14.45,1],xb3:[15.53,0.95],xb4:[16.56,0.9],xb5:[17.54,1.15],xb6:[18.77,1.1],xg1:[19.95,2.9333],xg2:[22.9633,2.8571],xs1:[25.9004,0.4364],xs2:[26.4167,0.6444],xr1:[27.1412,0.26],xr2:[27.4812,0.6],xr3:[28.1612,0.24],xc1:[28.4812,0.7],xc2:[29.2611,0.8363],xc3:[30.1775,0.6266],xo1:[30.8841,0.95],xo2:[31.9141,0.31],xo3:[32.3041,0.8],xh1:[33.1841,0.94],xh2:[34.2041,1.875],xh3:[36.1591,0.31],xm1:[36.5491,0.99],xm2:[37.6191,0.3],xm3:[37.9991,0.24],xm4:[38.3191,0.45],xl1:[38.8491,8.3871],xl2:[47.3161,3.3333],xk1:[50.7294,0.55],xk2:[51.3595,0.6],xk3:[52.0395,0.7]},
 bestie:{yr1:[0.25,2.85],yr2:[3.18,3.2],yr3:[6.46,2.3],yr4:[8.84,1.625],yr5:[10.545,1.5294],ys1:[12.1544,2.25],ys2:[14.4844,1.1666],yc1:[15.731,4.5],yc2:[20.311,1.8],yc3:[22.191,2.1],yc4:[24.371,2.1],yc5:[26.551,4.1],yk1:[30.731,0.83],yk2:[31.641,1],yb1:[32.721,1.65],yf1:[34.451,1.35],yv1:[35.881,0.7818],yv2:[36.7428,0.7],yv3:[37.5227,0.7166]},
 guai:{ze1:[0.25,0.8],ze2:[1.13,0.6],ze3:[1.81,0.7],ze4:[2.59,0.12],zh:[2.91002,2.10065,1],zb1:[5.2107,1.7584],zb2:[7.0491,3.25],zb3:[10.3791,1.3571],zb4:[11.8162,3.4],zv:[15.2962,10],zg:[25.3762,5.6],zf:[31.0562,8],zq:[39.1362,4.3],zt:[43.5162,7],zi1:[50.5962,0.6],zc1:[51.2762,2],zu1:[53.3562,0.37],zu2:[53.8062,0.53],zp1:[54.4162,0.4857],zp2:[54.9819,0.5484],zl1:[55.6102,0.67],zl2:[56.3602,0.38],zl3:[56.8202,1.95],zs1:[58.8502,2.4286],zs2:[61.3588,2.4615],zs3:[63.9003,2.3611],zw1:[66.3415,1.2],zw2:[67.6215,0.55],zw3:[68.2515,0.28],zr1:[68.6115,0.43],zr2:[69.1215,1.1],zm:[70.42146,1,1],zn:[71.74146,1.50906,1]},
 orchestra:{vc36:[0.25,3.6],vc47:[3.93,3.4],vc50:[7.41,3.6],vc53:[11.09,3.4],vc65:[14.57,3.2],vc74:[17.85,3.2],vs36:[21.13,0.99],vs50:[22.2,0.69],vt40:[22.97,3],vt60:[26.05,3],co50:[29.13,3.4],co57:[32.61,3.4],tu34:[36.09,3],tu50:[39.17,3],ar38:[42.25,2.4],ar45:[44.73,2.4],ar62:[47.21,2.3],ar69:[49.5899,2],ar76:[51.6699,1.8],ar86:[53.5499,1.5],ti34:[55.1299,1.7],tr42:[56.9099,3.2],gg:[60.1899,4.2],cy:[64.4699,5.6],gl96:[70.1499,1.4],bt:[71.6299,2.2]}};
/*FINE FETTE2*/
Object.assign(FETTE,FETTE2);N.FR.bestie=24000;
const F2={inspira:'xi1 xi2 xi3',inspiraF:'xi4 xi5',espira:'xe1 xe2 xe3',espiraF:'xe4 xe5',bolle:'xb1 xb2 xb3 xb4 xb5 xb6',getto:'xg1 xg2',sparo:'xs1',sparoG:'xs2',carica:'xr1 xr3',molla:'xr2',carne:'xc1 xc2 xc3',osso:'xo1 xo2 xo3',cardine:'xh1 xh2',coperchio:'xh3',monete:'xm1 xm4',moneta:'xm2 xm3',lamiera:'xl1 xl2',pesciolini:'xk1 xk2 xk3',
 foca:'yr1 yr2',ruggito:'yr3 yr4 yr5',sibilo:'ys1 ys2',canto:'yc1 yc2 yc3 yc4',cantoG:'yc5',clic:'yk1 yk2',sfiato:'yb1',cupo:'yf1',viscido:'yv1 yv2 yv3',scarica:'ze1 ze2 ze3',scatto:'ze4',scoppio:'zb1',scoppioG:'zb2',scoppioS:'zb3',scoppioL:'zb4',vampa:'zi1',crepita:'zc1',glu:'zu1 zu2',pompa:'zp1 zp2',rottura:'zl1 zl2 zl3',scale:'zs1 zs2 zs3',fruscio:'zw1 zw2',ventata:'zw3',frustata:'zr1',filo:'zr2'};
for(const k in F2)FAM[k]=F2[k].split(' ');
/* riserve: rumore filtrato (da, a, durata, forza) oppure due note */
Object.assign(RIS,{inspira:[2100,2900,1.1,.7],inspiraF:[2400,3200,.55,.7],espira:[620,260,1.7,1.5],espiraF:[760,320,.8,1.5],bolle:[900,1500,.7,.6],getto:[500,900,1.8,1.2],sparo:[1900,260,.16,2],sparoG:[1500,180,.24,2.2],carica:[3200,2600,.09,.8],molla:[2400,1700,.2,.6],carne:[700,130,.24,2.2],osso:[2600,900,.22,1],coperchio:[500,120,.25,2],monete:[6500,5200,.4,.5],pesciolini:[420,300,.1,.8],foca:[190,110,1.6,3],ruggito:[260,120,1.2,2.6],sibilo:[1500,2600,1.1,.6],sfiato:[420,260,1.1,1.8],viscido:[520,260,.35,1.5],
 scarica:[4200,2600,.4,1],scatto:[3600,2400,.06,1],scoppio:[900,60,1.3,4],scoppioG:[400,45,2,4],scoppioS:[500,50,.7,4],scoppioL:[700,55,2.6,3.4],vampa:[300,900,.5,1.8],crepita:[2600,3600,.4,.4],glu:[420,700,.3,1.2],pompa:[900,300,.4,1],rottura:[2400,500,.3,1.4],scale:[380,240,.7,.8],fruscio:[500,1300,.6,.9],ventata:[600,900,.25,.9],frustata:[3000,700,.12,1.6]});
Object.assign(RIT,{moneta:[3150,5230,.25],cardine:[640,980,.6],lamiera:[196,311,2.6],canto:[165,330,2.4],cantoG:[98,196,2.2],clic:[2400,3900,.03],cupo:[46,92,.7],filo:[392,1180,.7]});

/* ── Banco: vicino all'orecchio (sot), nell'acqua attorno (amb), riverbero lungo e torbido (riv), fanfare (fan) ── */
let imm=0,lento=0,o2=0,o2T=0,resT=0,svi=0,zona=0,tC=0,Lp=2.4;
function banco(){if(!AC||!A.sop||!A.ok||AC.state!=='running')return 0;if(A.sot)return 1;const sr=AC.sampleRate,R=()=>Math.random()*2-1;
 A.dal=AC.createBiquadFilter();A.dal.Q.value=.3;A.dal.frequency.value=6500;A.dal.connect(A.duc);A.sot=canale(1,A.duc);A.amb=canale(1,A.dal);A.fan=canale(1.45,A.out);A.bum=canale(.9,A.out);
 const ing=canale(1,A.dal);ing.disconnect();if(!mobile){const n=sr*2|0,b=AC.createBuffer(2,n,sr),c=AC.createConvolver();for(let h=0;h<2;h++){const d=b.getChannelData(h);let l=0,m=0;for(let i=0;i<n;i++){const t=i/sr;l+=(R()-l)*(.03+.30*Math.exp(-t*3.2));m+=(l-m)*.5;d[i]=m*Math.exp(-t*2.6)*Math.min(1,t*30)}}c.normalize=true;c.buffer=b;ing.connect(c).connect(canale(1.5,A.dal))}
 else{const d=AC.createDelay(1),f=AC.createBiquadFilter(),g=AC.createGain();d.delayTime.value=.27;f.frequency.value=900;f.Q.value=.2;g.gain.value=.52;ing.connect(d).connect(f).connect(g).connect(d);g.connect(A.dal)}
 A.rv1=canale(.28,ing);A.rv2=canale(.95,ing);
 // il tempo che rallenta: una tensione unica piega l'intonazione di tutto quello che sta suonando
 if(AC.createConstantSource){const c=AC.createConstantSource();c.offset.value=0;c.start();A.tono=c;for(const k of['createBufferSource','createOscillator']){const f=AC[k].bind(AC);AC[k]=()=>{const s=f();if((imm||G.att)&&s.detune&&s.addEventListener){try{c.connect(s.detune);s.addEventListener('ended',()=>{try{c.disconnect(s.detune)}catch(e){}})}catch(e){}}return s}}}
 const mk=(s,f)=>{const b=AC.createBuffer(1,sr*s|0,sr);f(b.getChannelData(0));b.giro=s;return b};
 // gamberetti schioccatori: migliaia di scatti piccolissimi, pochi vicini, sparsi a grappoli
 A.gam=mk(mobile?5:8,d=>{const n=d.length;let p=0;while(p<n){p+=sr*.0045*-Math.log(1-Math.random())*(1+.7*Math.sin(p/n*PI2*3));const a=Math.min(1,.05/Math.pow(Math.random()+.02,.62)),f=rnd(7600,2600)/sr*PI2,k=rnd(3400,1500)/sr;for(let i=0;i<sr*.0022;i++)d[(p+i|0)%n]+=a*Math.sin(f*i)*Math.exp(-i*k)}});
 // battito: due tonfi sordi dentro il petto, con un po' di armoniche per gli altoparlanti piccoli
 A.cuo=mk(.55,d=>{for(const[w,f0,f1,g,v]of[[0,78,44,1,15],[.2,96,58,.62,21]]){let f=0;for(let i=0;i<sr*.3;i++){const t=i/sr,j=i+w*sr|0;if(j>=d.length)break;f+=(f1+(f0-f1)*Math.exp(-t*24))/sr;d[j]+=g*.7*Math.tanh(1.8*Math.sin(f*PI2))*Math.exp(-t*v)*Math.min(1,t*140)*Math.min(1,(d.length-j)/400)}}});
 // lenza tesa: corda grossa che vibra, giro di un secondo esatto
 A.cor=mk(1,d=>{for(let h=1;h<9;h++)for(const q of[0,h>3?2:1]){const f=110*h+q,p=Math.random()*PI2;for(let i=0;i<d.length;i++)d[i]+=.16/h**1.15*Math.sin(PI2*f*i/sr+p)}});
 // allarme del computer da polso
 if(cfg.manual)window.__suono2={N,tieni,TV,stato:()=>({imm,lento,te,zona,resT,svi}),serve};return 1}
/* una striscia si chiede quando serve; sul telefono quelle dell'immersione si liberano dopo la risalita */
const serve=n=>N.striscia(n),libera=n=>{for(const k in FETTE2[n])delete FS[k];chieste[n]=null};let car=0;
function carica(){const p=Object.keys(chieste);if(!car&&p.length>=6){car=1;(async()=>{for(const n of p)await chieste[n];await serve('orchestra')})()}if(car===1&&modo==='uscita'&&U&&!U.fine){car=2;(async()=>{await serve('orchestra');for(const n of['guai','sotto','bestie'])await serve(n)})()}}
/* suono nell'acqua: attutito dalla distanza, con la coda lunga; fuori dall'acqua esce dal canale normale */
function qui(fam,g,pan=0,o={},r=1){const s=via(fam,g,pan,{dst:imm?A.amb:A.eff,...o});if(imm&&s?.x)s.x.connect(r>1?A.rv2:A.rv1);return s}
const punto=(p,r=12)=>{if(!p||p.x===undefined)return[0,1,imm?5200:16000];ascolta(p.x,p.y||0,p.z);const[a,d]=dove();return[a,lonta(r),imm?clamp(9000/(1+d/9),420,7000):aria()]};
/* bolle a una a una: note che salgono mentre la bolla si stacca */
const boll=(n,dur,g,f=520,dst)=>{for(let i=0;i<n;i++){const q=f*Math.pow(2,rnd(1.5,-.9)),d=rnd(.085,.03)*Math.sqrt(520/q);nota(q,d,g*rnd(1,.35),dur*Math.random(),'sine',q*rnd(1.7,1.15),dst||A.sot)}};
/* valori continui (tensione, frizione, falla...): chi chiama ogni fotogramma smette e il suono si spegne da solo; chi chiama una volta tiene fino al prossimo valore */
const TV={},tieni=(n,v)=>{if(!AC)return;const t=AC.currentTime,q=TV[n]??={v:0,t:-9,m:1.5},d=t-q.t;if(d>.004)q.m+=(Math.min(d,2)-q.m)*.4;q.t=t;q.v=+v||0},val=(n,t,l=90)=>{const q=TV[n];if(!q||!q.v)return 0;if(t-q.t>(q.m<.6?Math.max(.7,q.m*3.5):l))return q.v=0;return q.v};
const vuoi=(k,d)=>{const t=AC.currentTime;if(t<(ult[k]||0))return 0;ult[k]=t+d;return 1},ult={};

/* ── Sott'acqua ── */
const SO=tappeto(['zq'],'amb',0),GA={b:'gam',ca:'amb'},FO={b:'br',ca:'amb'},FO2={b:'ro',ca:'amb'},mo={};
const occhio=()=>typeof FON!=='undefined'&&FON.cam?FON.cam:null;
function sottAcqua(si,o={}){si=si?1:0;if(si===imm)return;if(!banco()){if(!si)imm=0;return}const t=AC.currentTime;
 if(si){serve('sotto').then(()=>serve('bestie'));imm=1;svi=0;o2=0;N.occhio=occhio();zona=o.zona??(typeof FON!=='undefined'&&FON.zona)??(U?.k|0);if(typeof zona!=='number')zona=U?.k|0;resT=t+2.2;for(const k in mo)mo[k]=t+rnd(6,2);
  for(const k in T0)if(k!=='mare')stendi(T0[k],0);for(const l of[...M0,EL,...VE])if(l.v)gira(l,0,1);if(A.vg){va(A.vg.gain||A.vg,0,.2);for(const b of wv.bp)va(b.g,0,.15)}
  // il tuffo: l'aria sparisce di colpo e restano le bolle
  va(A.sop.frequency,900,.06);qui('getto',.42,0,{dst:A.sot,r:.85});soffio(A.br,t,'lowpass',900,70,1.5,.8,0,A.sot);boll(9,1.6,.05);
  zitto(1);mus.m='sotto';MS.t=t+4.5;MS.i=0}
 else{imm=0;lento=0;svi=0;o2=0;N.occhio=null;A.tono?.offset.setTargetAtTime(0,t,.05);va(A.sop.frequency,AC.sampleRate/2,.09);
  gira(GA,0,1);gira(FO,0,1);gira(FO2,0,1);stendi(SO,0);
  via('onda',.34,0,{r:1.25,d:1.6,fo:.7});via('secchio',.34,0,{t:.05,r:1.05});via('goccia',.14,.3,{t:.9});via('goccia',.12,-.3,{t:1.25});via('inspiraF',.10,0,{t:.55,r:.8,lp:2600,dst:A.duc});
  zitto(1.4);mus.m='';mus.t=t+9;if(mobile)setTimeout(()=>{if(!imm)libera('sotto')},40000)}}
/* un ciclo di erogatore: prima l'aria che esce (le bolle si vedono in quel momento), poi il fiato metallico che entra */
function respiro(a=.2){if(!banco())return;const t=AC.currentTime;a=clamp(+a||0,0,1);if(t<resT)return;const f=a>.6,v=imm?1.35:.7,te_=f?.72-.12*a:2.3-1.1*a,di=f?1.12-.1*a:rnd(1.06,.95)+.12*a;resT=t+(f?1.02:2.6-a);
 qui(f?'espiraF':'espira',(.30+.10*a)*v,rnd(.12,-.12),{dst:A.sot,r:(f?.95+.2*a:.94+.2*a)*rnd(1.05,.96),lp:3400});boll(f?6:4,f?.7:1.5,.018+.012*a,430);
 via(f?'inspiraF':'inspira',(.085+.10*a)*v,rnd(.05,-.05),{t:te_,r:di,dst:A.sot,lp:7000,fo:.08});if(FS.xi1)via('molla',.012+.012*a,0,{t:te_-.02,r:1.6,dst:A.sot,d:.12})}
function cuore(f=.5){if(!banco())return;const t=AC.currentTime;f=clamp(+f||0,0,1);const b=(g,w,r)=>{const s=AC.createBufferSource(),a=canale(g,A.sot);s.buffer=A.cuo;s.playbackRate.value=r;s.connect(a);s.x=a;s.onended=finita;s.start(t+w)};
 // zero mentre si e' sotto: il sub sviene, il battito si allontana e il mondo si chiude
 if(!f){if(imm&&!svi){svi=1;[[.34,.1,.92],[.26,.95,.84],[.17,2.05,.76],[.09,3.3,.7]].forEach(q=>b(...q));soffio(A.br,t,'lowpass',500,40,3.4,.5,0,A.sot)}return}
 if(!vuoi('cuore',.9*60/(62+95*f)))return;b(.16+.26*f,0,.9+.16*f)}
const bip=(n,f,p,g=.05)=>{for(let i=0;i<n;i++){nota(f,.075,g,i*p,'square',0,A.sot);nota(f*2.01,.06,g*.3,i*p,'sine',0,A.sot)}};
/* 1 pensa a risalire, 2 quasi finita, 3 finita (si ripete finche' non si torna su) */
function allarmeO2(k=1){if(!banco())return;k=k>0?k<1?Math.ceil(k*3):Math.min(3,k|0):0;o2=k;if(!k)return;if(!vuoi('o2'+k,1.2))return;o2T=AC.currentTime+(k>2?2.6:5);if(k===1)bip(2,1760,.2,.035);else if(k===2)bip(4,1976,.14,.042);else bip(7,2093,.105,.05)}
/* tempo rallentato: in 0,15 s scende di un'ottava tutto quello che suona, poi torna su */
function rallenta(si){if(!banco())return;si=si?1:0;if(si===lento)return;lento=si;const t=AC.currentTime,p=A.tono?.offset;if(p){p.cancelScheduledValues(t);p.setTargetAtTime(si?-1150:0,t,si?.05:.08)}
 if(si){soffio(A.wh,t,'lowpass',2400,80,.6,.26,0,A.sot);nota(88,1.3,.20,0,'sine',33,A.sot);nota(176,.7,.05,0,'triangle',66,A.sot);if(!imm)va(A.sop.frequency,1100,.06)}
 else{soffio(A.wh,t,'bandpass',260,2600,.34,.16,0,A.sot);nota(48,.34,.10,0,'sine',130,A.sot);if(!imm)va(A.sop.frequency,AC.sampleRate/2,.1)}}
/* fucile ad arbalete: schiocco secco degli elastici, colpo di petto, sibilo dell'asta */
function sparo(a=0){if(!banco())return;a=clamp(+a||0,0,4);const t=AC.currentTime,g=.5+.06*a;qui(a>1?'sparoG':'sparo',g,0,{dst:A.sot,r:rnd(1.05,.97)-.03*a});soffio(A.wh,t+.03,'bandpass',5200,900,.42+.05*a,.13,0,A.sot);nota(120-10*a,.16,.18,0,'sine',46,A.sot);if(a>3)qui('scoppioS',.3,0,{dst:A.sot,r:1.7,d:.5});qui('bolle',.14,.1,{t:.08,dst:A.sot,r:1.3})}
function colpito(f=.5,deb){if(!banco())return;f=clamp(+f||0,0,1.4);const g=.28+.34*f;if(!deb&&f<=.2){qui('passoF',.3,0,{r:.7,lp:1500});qui('spruzzo',.10,0,{r:.45,lp:1200});return}
 qui('carne',g*(deb?1.15:.9),0,{r:(deb?.82:1.12)*rnd(1.08,.94)-.14*f});nota(deb?74:98,.2+.1*f,.12+.12*f,0,'sine',38,A.sot);qui('bolle',.10+.06*f,rnd(.2,-.2),{t:.05,r:1.1});
 if(deb){qui('scoppioS',.22+.12*f,0,{r:1.25,d:.6});qui('osso',.12,0,{r:.7,t:.02});nota(587,.34,.045,.04,'triangle',0,A.sot);nota(880,.5,.04,.11,'triangle',0,A.sot)}}
const ricarica=(a=0)=>{if(!banco())return;const r=1.05-.05*(+a||0);qui('carica',.24,-.1,{dst:A.sot,r,lp:5200});qui('molla',.16,.1,{t:.34,dst:A.sot,r:r*.9,lp:4200});qui('carica',.18,.1,{t:.62,dst:A.sot,r:r*.85,lp:4200})};
const bolle=(f=.5)=>{if(!banco())return;f=clamp(+f||0,.1,1.5);qui(f>.8?'getto':'bolle',.12+.16*f,rnd(.3,-.3),{r:rnd(1.15,.85)});boll(2+f*6|0,.4+.8*f,.022+.02*f,480)};
function morso(f=.6){if(!banco())return;f=clamp(+f||0,.1,1.3);qui('osso',.22+.24*f,rnd(.15,-.15),{dst:imm?A.sot:A.eff,r:rnd(.95,.78)});qui('carne',.26+.26*f,0,{t:.02,r:.8});qui('ruggito',.10+.16*f,0,{r:.6,lp:imm?900:2600,d:.9,fo:.4});nota(66,.5,.18+.12*f,0,'sine',30,A.sot);if(imm)qui('getto',.2+.14*f,0,{t:.06,r:1.1});else via('spruzzo',.3,0,{r:.7});ult.morso=AC.currentTime+1}
function scossa(){if(!banco())return;for(let i=0;i<3;i++)qui('scarica',.30-.06*i,rnd(.4,-.4),{t:i*.13,r:rnd(1.05,.8),lp:imm?3600:9000,dst:A.sot});nota(100,.5,.10,0,'sawtooth',88,A.sot);nota(50,.6,.26,0,'triangle',44,A.sot);if(imm)boll(6,.8,.03)}
/* boato sordo: lo scafo di sopra che batte, una bestia che scatta */
function boa(){if(!banco())return;const t=AC.currentTime;qui('scoppioS',.34,rnd(.3,-.3),{r:.72,lp:700},2);qui('legno',.16,rnd(.4,-.4),{t:.12,r:.34,lp:700},2);nota(58,1.1,.16,0,'sine',29,A.sot);soffio(A.br,t,'lowpass',240,60,1,.5,0,imm?A.amb:A.bar)}
function cassa2(){if(!banco())return;qui('ferro',.16,0,{r:.7,lp:3000});qui('cardine',.17,-.1,{t:.12,r:.8,lp:3800},2);qui('coperchio',.32,0,{t:.62,r:.8,lp:2400});qui('getto',.24,0,{t:.5,r:1.05});for(let i=0;i<7;i++)arpa([62,66,69,74,78,81,86][i],AC.currentTime+.7+i*.075,.10+.012*i,{ec:.5});qui('monete',.10,.1,{t:.95,lp:5200})}
/* un ritrovamento: piu' e' raro, piu' note salgono e piu' monete cadono */
function tesoro(r=0){if(!banco())return;r=clamp(r|0,0,5);const t=AC.currentTime+.02;serve('orchestra');if(!r){qui('coperchio',.10,0,{r:1.7,lp:3000});arpa(74,t,.16,{ec:.3});arpa(81,t+.1,.14,{ec:.3});return}qui('moneta',.10,rnd(.2,-.2),{r:rnd(1.1,.9),lp:7000});if(r>1)qui('monete',.07+.025*r,0,{t:.12,lp:7000});[74,78,81,86,90,93].slice(0,2+r).forEach((m,i)=>{arpa(m,t+i*.085,.15,{ec:.45,pan:-.2+i*.08});if(i>=3)glock(m+(m<88?12:0),t+i*.085,.05)})}

/* ── Bestie ── */
const RAZZA={verdesca:'s',mako:'s',martello:'s',bianco:'s',squalo:'s',megalodonte:'s',cernia:'c',celacanto:'c',murena:'m',polpo:'v',calamaro:'v',kraken:'v',piovra:'v',tentacoli:'v',torpedine:'t',capodoglio:'b',balena:'b',orca:'b',regaleco:'b',tonno:'f',spada:'f',marlin:'f',barracuda:'f',ricciola:'f',lampuga:'f',dentice:'f',smeriglio:'s',groenlandia:'s',spinarolo:'s',tigre:'s',nutrice:'s',toro:'s',lupo:'m',molva:'m',nassau:'c',cubera:'c',ippoglosso:'c',tarpon:'f',wahoo:'f',pinnagialla:'f',vela:'f',salmone:'f',foca:'b'};
function ringhio(m,p){if(!banco())return;const n=String(m?.m??m?.id??m??'').toLowerCase();let k=n?'x':'b';for(const q in RAZZA)if(n.includes(q)){k=RAZZA[q];break}if(!vuoi('ring'+k,k==='s'?2.6:1))return;const[pa,l]=punto(p,14),g=l*1.55,t=AC.currentTime,lp=imm?700:2200,j=rnd(1.06,.94);
 if(k==='s'){nota(44,1.9,.20*g,0,'sine',32,A.sot);soffio(A.br,t,'lowpass',70,260,1.5,.7*g,pa,imm?A.amb:A.eff);qui('foca',.34*g,pa,{r:.44*j,lp:420,fi:.4,d:1.2,fo:.5},2);
  // due note di violoncello, re e la bemolle: l'intervallo che non sta fermo
  cello(38,t+.05,.34,.30,{lp:1500});cello(32,t+.48,1.5,.42,{lp:1500})}
 else if(k==='c'){for(let i=0;i<3;i++)qui('cupo',(.34-.07*i)*g,pa,{t:i*.27+rnd(.04),r:.95*j+.05*i,lp:600},2);qui('foca',.2*g,pa,{t:.1,r:.5,lp:380,d:1})}
 else if(k==='m'){qui('sibilo',.24*g,pa,{r:.85*j,lp:imm?3200:9000,fi:.05});qui('osso',.09*g,pa,{t:.5,r:1.15,lp:3000})}
 else if(k==='v')tentacoli(.7,p);
 else if(k==='t'){for(let i=0;i<4;i++)qui('scatto',.14*g,pa,{t:i*.11,r:rnd(1.1,.8),lp:3200});nota(100,.5,.05*g,0,'sawtooth',112,imm?A.amb:A.eff)}
 else if(k==='b'){clic(p);qui('cantoG',.3*g,pa,{t:.5,r:.62*j,lp:900,fi:.2,fo:.8},2);nota(38,2,.14*g,.4,'sine',30,A.sot)}
 else if(k==='f'){qui('fruscio',.26*g,pa,{r:.5*j,lp:lp*1.6},1);nota(70,.6,.12*g,0,'sine',38,A.sot);qui('bolle',.12*g,pa,{t:.1,r:1.2})}
 else{qui(Math.random()<.5?'ruggito':'foca',.3*g,pa,{r:.68*j,lp,fo:.5},2);nota(55,1,.12*g,0,'sine',34,A.sot)}}
const clic=p=>{if(!banco())return;const[a,g,lp]=punto(p,30);qui('clic',.13*g,a,{r:.62,lp,fo:.1},2);qui('clic',.09*g,a,{r:.62,lp,t:1.3,fo:.1},2)},canto=(p,v=1)=>{if(!banco())return;const[a,g]=punto(p,60);qui('canto',.16*g*v,p?a:rnd(.7,-.7),{r:rnd(.62,.42),lp:900,fi:.5,fo:.9},2);if(Math.random()<.5)qui('canto',.08*g*v,p?a:rnd(.7,-.7),{t:rnd(4.5,3),r:rnd(.7,.5),lp:600,fi:.5,fo:.9},2)};
/* il soffio del capodoglio in superficie: getto d'aria, poi goccioline che ricadono */
const sfiato=p=>{if(!banco())return;const[a,g,lp]=punto(p,34);via('sfiato',.5*g,a,{lp});soffio(A.wh,AC.currentTime+.02,'bandpass',900,420,1.5,.30*g,a,A.met);via('spruzzo',.16*g,a,{t:.8,r:.7,lp});via('goccia',.10*g,a,{t:1.3})};
function tentacoli(k=.6,p){if(!banco())return;const[a,g,lp]=punto(p,12);for(let i=0;i<2+k*3;i++)qui('viscido',(.16+.16*k)*g,clamp(a+rnd(.3,-.3),-1,1),{t:i*rnd(.34,.2),r:rnd(1.05,.62),lp:Math.min(lp,4200)});qui('foca',.16*k*g,a,{r:.4,lp:360,d:1.1,fo:.4},2)}

/* ── Canna ── */
const RUL={n:'zm',ca:'eff'},ING={n:'zn',ca:'eff'},LEN={b:'cor',ca:'bar'};
/* un dente della frizione: scatto secco, piu' acuto quando e' stretta */
const dente=(x=.5)=>{if(!banco())return;via('clic',.17,.16,{r:1.5+.7*x,dst:A.eff,fo:.03});nota(1500+900*x,.02,.012,0,'triangle',900,A.eff)};
const mulinello=(v=0,f=0)=>{tieni('mul',clamp(Math.abs(+v||0),0,1.5));tieni('fri',clamp(+f||0,0,1.5))},lenza=t=>tieni('len',clamp(+t||0,0,1.3));
function lancio(){if(!banco())return;qui('fruscio',.30,-.1,{r:1.25,lp:7000});qui('ventata',.16,.1,{t:.06,r:1.1});if(imm){qui('bolle',.1,0,{t:.2});return}if(G.att==='canna')ult.lan=AC.currentTime+1.25;via('spruzzo',.13,0,{t:1.35,r:1.2,lp:3800});via('goccia',.12,0,{t:1.42,r:.8})}
/* abbocca: strappi sordi sulla cima, il campanellino in punta alla canna */
function abbocca(){if(!banco())return;const d=imm?A.sot:A.eff;for(const[w,g]of[[0,.2],[.13,.16],[.34,.26]]){qui('passo',g,0,{t:w,r:.8,lp:1300,dst:d});nota(118,.12,g*.6,w,'sine',70,d)}for(let i=0;i<3;i++){nota(2637,.32,.026,i*.12,'sine',0,d);nota(4190,.2,.012,i*.12,'sine',0,d)}corda(69,AC.currentTime+.02,.22,{ec:.2,dst:A.fan});corda(76,AC.currentTime+.14,.24,{ec:.2,dst:A.fan})}
function strappo(){if(!banco())return;tieni('len',0);tieni('mul',0);tieni('fri',0);const d=imm?A.sot:A.eff;qui('filo',.62,0,{dst:d,r:1.1});qui('frustata',.55,.1,{dst:d,t:.01});nota(300,.35,.10,.02,'triangle',70,d);if(!imm)via('legno',.24,0,{t:.05,r:1.2})}
/* salto(p, kg): kg negativi quando esce dall'acqua, positivi quando ricade */
function salto(p,kg=200){if(!banco())return;const su=kg<0,m=clamp(Math.pow(Math.abs(kg)/500,.4),.22,1.35),[a,g,lp]=punto(p,16+14*m),t=AC.currentTime;
 if(su){via('onda',.55*m*g,a,{r:1.35-.2*m,d:1.5,fo:.7,lp,su:1});via('spruzzo',.5*m*g,a,{r:1-.25*m,lp});via('spruzzo',.2*g*m,a,{t:.16,r:.8,lp});return}
 via('scoppioS',.6*m*g,a,{r:1.35-.42*m,lp:Math.min(lp,2600),su:1});via('onda',.95*m*g,a,{t:.03,r:1.02-.26*m,o:.2,fi:.02,lp,su:1});via('secchio',.8*m*g,clamp(a-.15,-1,1),{t:.02,r:1.05-.35*m,lp,su:1});nota(70,.5,.22*m*g,0,'sine',30,A.eff);for(let i=0;i<4;i++)via('spruzzo',.34*m*g,clamp(a+rnd(.35,-.35),-1,1),{t:.35+i*rnd(.3,.16),r:rnd(1.1,.7),lp})}

/* ── Guai ── */
const TRO=tappeto(['zv'],'met',0,['ro','bandpass',260]),TRO2={b:'br',ca:'met'},TRO3=tappeto(['zt'],'met',0),GOR=tappeto(['zg'],'mare',0,['ro','bandpass',500]),GOR2=tappeto(['gorgo'],'mare',0),FAL=tappeto(['zq'],'bar',0,['wh','bandpass',1700]),FUO=tappeto(['zf'],'eff',0,['ro','lowpass',700]),ELM={n:'zh',ca:'eff'};let morto=0,tos=0,tosN=0;
const lontano=d=>d===undefined||d===null||d===false||!isFinite(d)||d>900?0:Math.max(1,+d);
const tromba=d=>tieni('tro',d===0?0:lontano(d)),gorgo=d=>tieni('gor',d===0?0:lontano(d)),falla=k=>tieni('fal',clamp(+k||0,0,1)),fuoco=k=>{if(k>0&&banco()&&!val('fuo',AC.currentTime)&&vuoi('vampa',3))via('vampa',.34,0,{r:.8});tieni('fuo',clamp(+k||0,0,1))};
function fulmine(p){if(!banco())return;const[a]=punto(p),t=AC.currentTime;avviso(.4,.7);via('scarica',.5,a,{r:1.25,dst:A.bum,su:1});soffio(A.wh,t,'highpass',5200,1500,.13,.8,a,A.bum);via('tuonoV',.75,a,{t:.02,r:1.28,o:.05,dst:A.bum,su:1});via('scoppio',.62,0,{t:.03,r:.9,dst:A.bum,su:1});for(let i=0;i<4;i++)via('scatto',.16,rnd(.6,-.6),{t:.25+i*rnd(.22,.1),r:rnd(1.2,.8)});via('ferro',.14,.2,{t:.1,r:.6,dst:A.bar})}
/* corto: scintille, poi la corrente che cade e i ventilatori che si fermano */
function corto(){if(!banco()||!vuoi('corto',.6))return;const t=AC.currentTime;via('scatto',.26,.1);via('scarica',.24,.15,{t:.05,r:1.1});via('scarica',.16,-.2,{t:.32,r:.9});nota(240,.9,.045,.1,'sawtooth',38,A.bar);nota(120,1.1,.05,.1,'triangle',26,A.bar);soffio(A.wh,t+.1,'bandpass',1600,180,.9,.06,0,A.bar)}
const ronzio=()=>{if(!banco())return;if(!FS.zh)nota(rnd(150,100),.17,.03,0,'sawtooth',0,A.eff);tieni('elm',1);if(!ult.elm0||AC.currentTime-(ult.elmU||0)>1)ult.elm0=AC.currentTime;ult.elmU=AC.currentTime;if(Math.random()<.22)via('scatto',.05,rnd(.5,-.5),{r:rnd(1.6,1.1)})};
function mina(){if(!banco())return;avviso(.3,1.6);SU.urto?.(1);via('scoppio',.85,0,{r:.8,dst:A.bum,su:1});via('scoppioG',.5,0,{t:.02,r:.9,d:1.7,fo:1.3,dst:A.bum,su:1});soffio(A.wh,AC.currentTime,'lowpass',9000,500,.4,.75,0,A.bum);nota(62,1.4,.42,0,'sine',24,A.bum);
 // il mare alzato dalla mina ricade in coperta, le orecchie fischiano un momento
 for(let i=0;i<6;i++)via(i%2?'spruzzo':'secchio',rnd(.34,.18),rnd(.7,-.7),{t:.9+i*rnd(.24,.12),r:rnd(1,.6)});via('lamento',.2,0,{t:.35,r:.42,lp:1000,dst:A.bar});nota(4186,3.4,.010,.12,'sine',0,A.out);nota(5274,2.4,.005,.12,'sine',0,A.out)}
const pompa=()=>{if(!banco()||!vuoi('pompa',.12))return;via('pompa',.26,rnd(.1,-.1),{r:rnd(1.06,.95),dst:A.bar});via('glu',.24,rnd(.2,-.2),{t:.16,r:rnd(1.05,.85)});via('legno',.07,0,{r:.9,dst:A.bar})};
/* avaria: .4 spia del motore caldo, .6 qualcosa si inceppa, 1 il motore tossisce e muore */
function avaria(k=1){if(!banco())return;k=clamp(+k||0,0,1);const t=AC.currentTime;if(!k){tos=0;return}if(k<.5){for(let i=0;i<2;i++){nota(740,.13,.045,i*.24,'square',0,A.eff);nota(1480,.1,.012,i*.24,'sine',0,A.eff)}tos=t+1.4;tosN=.35;return}
 via('ferro',.2+.16*k,rnd(.2,-.2),{r:.5,dst:A.bar});via('lamento',.14*k,0,{t:.1,r:.5,lp:1200,dst:A.bar});if(k<.8)return;tos=t+2.2;tosN=.9;for(let i=0;i<4;i++)via('scoppioS',.22-.03*i,0,{t:.12+i*rnd(.36,.24),r:rnd(1.7,1.3),d:.35,lp:900,dst:A.bar});soffio(A.wh,t+1.5,'bandpass',900,300,1.6,.10,0,A.bar)}
const avviamento=()=>{if(!banco()||!vuoi('avv',.28))return;if(FS.avvio)via('avvio',.42*stato.vic,0,{o:rnd(.3,.05),d:.34,fi:.02,fo:.06,dst:A.bar,lp:3200});else nota(62,.2,.12,0,'sawtooth',50,A.bar)},estintore=()=>{if(!banco())return;soffio(A.wh,AC.currentTime,'highpass',2600,1500,.5,.16);soffio(A.ro,AC.currentTime,'bandpass',700,420,.5,.4)},raffica=()=>{if(!banco())return;via('ventata',.2,rnd(.5,-.5),{r:.5,dst:A.met});soffio(A.ro,AC.currentTime,'bandpass',300,760,1.9,1.1,rnd(.5,-.5),A.met)},
 allarme2=()=>{if(!banco())return;nota(392,.5,.05,0,'triangle');nota(311,.8,.055,.22,'triangle');via('tuonoL',.2,rnd(.6,-.6),{t:.3,dst:A.met})};
/* la nave fantasma: fasciame che geme lontano, una campana senza vento, voci di fisarmonica stonate */
function fantasma(p){if(!banco())return;const t=AC.currentTime,[a,g]=p?punto(p,40):[rnd(.6,-.6),.7];for(let i=0;i<4;i++)via('scale',.16*g,clamp(a+rnd(.3,-.3),-1,1),{t:i*rnd(2.4,1.5),r:rnd(.75,.55),lp:1500,fi:.1});via('campanella',.09*g,a,{t:1.2,r:.52,lp:1500});via('campanella',.05*g,a,{t:4.4,r:.52,lp:1100});[[50,0],[57,.5],[56,1.9],[62,2.6]].forEach(([m,w])=>velo(m,t+w,1.4,1.6,2.8,.10,{ec:.5}))}

/* continui: il valore arriva da fuori, qui il suono lo insegue */
let tur=0;
function continui(t,h){let v=val('tro',t),k=v?Math.pow(clamp(1-(v-14)/330,0,1),1.7):0;tur+=(k-tur)*Math.min(1,h*2.2);k=tur<.004?0:tur;stendi(TRO,.85*k,.72+.75*k+.05*Math.sin(t*2.1));gira(TRO2,.75*k*k,.7+.5*k,.2);stendi(TRO3,.22*k*k,.55+.35*k);if(k>.45&&Math.random()<h*2.4*k)via(Math.random()<.5?'ventata':'spruzzo',.2*k,rnd(.9,-.9),{r:rnd(.9,.55),dst:A.met});
 v=val('gor',t);k=v?Math.pow(clamp(1-(v-8)/200,0,1),1.5):0;stendi(GOR,.95*k,.62+.25*k);stendi(GOR2,.9*k,.5+.2*k);if(k>.3&&Math.random()<h*2*k)via('glu',.42*k,rnd(.7,-.7),{r:rnd(.55,.35)});
 k=val('fal',t);const in_=stato.den?1:.6;stendi(FAL,k?(.05+.17*k)*in_:0,.8+.3*k);if(k&&Math.random()<h*(.5+1.6*k))via('glu',.13*in_*(.5+k),rnd(.4,-.4),{r:rnd(1,.7),dst:A.bar});
 k=val('fuo',t);stendi(FUO,k?.14+.5*k:0,.82+.2*k);if(k&&Math.random()<h*(1+3*k)){via('crepita',.18+.22*k,rnd(.5,-.5),{o:rnd(1.4),d:rnd(.4,.12),r:rnd(1.1,.7),fo:.05})}
 k=val('elm',t);gira(ELM,k?.05+.13*clamp((t-(ult.elm0||t))/2.4,0,1):0,1+.25*clamp((t-(ult.elm0||t))/2.4,0,1));
 // mulinello: gli ingranaggi quando si recupera, la frizione che canta quando la bestia porta via lenza
 const lan=t<(ult.lan||0)?(ult.lan-t)/1.25:0,mu=val('mul',t,1.1),fr=Math.max(val('fri',t,1.1),lan*.9),c=imm?'sot':'eff';if(!RUL.v)RUL.ca=c;if(!ING.v)ING.ca=c;gira(RUL,fr>.02?.08+.34*Math.min(1,fr):0,.48+fr*(.42+.8*Math.max(mu,lan))+.02*Math.sin(t*9),.05);gira(ING,mu>.02?(.08+.18*Math.min(1,mu))*(1-.75*Math.min(1,fr)):0,.6+.65*mu,.06);
 // lenza: sotto sforzo vibra e sale di tono, poi scricchiola
 k=val('len',t,1.4);if(!LEN.v)LEN.ca=imm?'sot':'bar';gira(LEN,k>.25?.16*(k-.25)*(.8+.2*Math.sin(t*(14+22*k))):0,.8+1.15*k*k,.05);if(k>.62&&Math.random()<h*3.2*(k-.4))via('cigolio',.10*k,rnd(.3,-.3),{r:rnd(1.6,1.2)+.5*k,d:.35,fo:.12,dst:imm?A.sot:A.eff});
 // motore che tossisce o che e' spento
 N.scoppi+=((morto?0:t<tos&&Math.random()<tosN?rnd(.7,.1):1)-N.scoppi)*Math.min(1,h*(morto?3:16));N.giri=t<tos?rnd(1,.55):1;
 if(o2>1&&imm&&t>o2T){o2T=t+(o2>2?2.6:6);bip(o2>2?5:3,o2>2?2093:1976,.12,.03)}}

/* quello che si sente laggiu': superficie lontana, scafo e motore sopra la testa, vita, relitto, abisso */
function ambiente(t,h){N.occhio??=occhio();const y=-(N.occhio?.position.y??-7),pr=clamp(y,0,60),su=Math.exp(-pr/11),cu=cur,z=zona,at=(k,a,b)=>t>(mo[k]??=t+rnd(a,b)*.5)?(mo[k]=t+rnd(a,b),1):0;
 va(A.sop.frequency,(svi?120:lento?200:170+820*Math.exp(-pr/9)),.1);va(A.fuo.frequency,20000);va(A.dal.frequency,svi?260:lento?1300:z>1?4200:6500,.1);
 stendi(T0.mare,(.20+.42*cu)*(.25+.75*su),.72);if(A.sca)gira(M0[0],.34*(.15+.85*su)*(morto?0:1),.92);
 const on=.5+.5*Math.sin(t*(.55+.4*cu));gira(FO,(.030+.0011*pr)*(.6+.4*Math.sin(t*.23))+.07*cu*su*on,.62+.12*on,.5);gira(FO2,(.010+.026*cu*su*on)*(z>1?.45:1)*(1+.5*Math.sin(t*.17)),.34+.08*Math.sin(t*.13),.5);stendi(SO,.02*cu*su+(z?0:.004),.8);
 gira(GA,[.5,.13,0][z]*(.8+.2*Math.sin(t*.31))*(.75+.25*Math.sin(t*1.7)),1+.08*Math.sin(t*.19),.4);
 // la barca all'ancora: legno, catena, onde contro la chiglia, tutto da sopra
 if(at('sc',11-5*cu,4))qui('legno',.34*(.3+su),rnd(.3,-.3),{r:rnd(.5,.34),lp:520},2);if(at('ct',15,6))qui('catena',.16*(.3+su),rnd(.4,-.4),{r:rnd(.62,.45),lp:900,d:1.2,fo:.4},2);if(at('on',5-2.5*cu,1.8))qui('banchina',.24*(.2+su),rnd(.5,-.5),{r:rnd(.6,.42),lp:420,fi:.2},1);
 if(at('bo',9,4))qui('bolle',rnd(.07,.03),rnd(.7,-.7),{r:rnd(1.2,.8),lp:3000},2);
 if(z===0){if(at('pe',5,1.6))qui('pesciolini',rnd(.10,.04),rnd(.8,-.8),{r:rnd(1.25,.8)})}
 // relitto: la lamiera e il fasciame lavorano piano, con lunghe pause
 else if(z===1){if(at('la',22,10))qui('lamiera',rnd(.13,.07),rnd(.7,-.7),{r:rnd(.8,.5),lp:1500,d:rnd(5,2.6),fi:.5,fo:1.2},2);if(at('ge',17,8))qui('lamento',rnd(.20,.12),rnd(.7,-.7),{r:rnd(.40,.26),lp:1000,fi:.3,fo:.7},2);if(at('co',26,11)){const p=rnd(.6,-.6);qui('ferro',.15,p,{r:.38,lp:900},2);qui('ferro',.08,p,{t:rnd(.8,.5),r:.34,lp:700},2)}if(at('sq',19,9))qui('scale',.12,rnd(.6,-.6),{r:rnd(.55,.42),lp:900,fi:.1},2)}
 // baratro: quasi silenzio, una pulsazione che si sente con la pancia, qualcosa che canta lontanissimo
 else{if(at('pu',7.2,5.4)){for(const[f,g]of[[31,.07],[62,.06],[93,.034]]){const o=AC.createOscillator(),a=canale(0,A.amb);o.frequency.value=f*rnd(1.01,.99);a.gain.setValueAtTime(0,t);a.gain.linearRampToValueAtTime(g,t+1.1);a.gain.setTargetAtTime(0,t+1.2,.7);o.connect(a);o.x=a;o.onended=finita;o.start(t);o.stop(t+5)}}if(at('ca',44,24))canto(null,.8);if(at('cl',38,20))qui('clic',.035,rnd(.8,-.8),{r:.5,lp:1500},2);if(at('ab',52,28))qui('lamento',.12,rnd(.8,-.8),{r:.16,lp:420,fi:.8,fo:1.4},2)}
 if(t>resT+6.5&&!svi)respiro(.2)}

/* ── Musica ── */
const vic=(l,m)=>l.reduce((a,b)=>Math.abs(b-m)<Math.abs(a-m)?b:a),ARP=[38,45,62,69,76,86],CEL=[36,47,50,53,65,74];
const arpa=(m,T,g,o={})=>{const b=vic(ARP,m);if(FS['ar'+b])return suona('ar'+b,b-.08,m,T,g*1.25,{dst:A.fan,...o});return corda(m,T,g*.9,{dst:A.fan,...o})},glock=(m,T,g,o={})=>{if(FS.gl96)return suona('gl96',96.15,m,T,g,{dst:A.fan,ec:.4,...o});const f=440*2**((m-69)/12);nota(f,.9,g*.5,T-AC.currentTime,'sine',0,o.dst||A.fan)};
const cello=(m,T,d,g,o={})=>{const b=vic(CEL,m);if(FS['vc'+b])return suona('vc'+b,b,m,T,g,{a:Math.min(.18,d*.3),d,k:.16,...o});return ancia(m,T,d,g*.5,{lp:900,...o})},corno=(m,T,d,g,o={})=>{const b=m<54?50:57;if(FS['co'+b])return suona('co'+b,b,m,T,g,{a:.03,d,k:.12,dst:A.fan,...o});return ancia(m,T,d,g*.55,{lp:1500,dst:A.fan,...o})},tuba=(m,T,d,g,o={})=>{const b=m<43?34:50;if(FS['tu'+b])return suona('tu'+b,b,m,T,g,{a:.03,d,k:.14,dst:A.fan,...o});return ancia(m,T,d,g*.6,{lp:700,dst:A.fan,...o})};
const colpo=(n,b,m,T,g,o={})=>FS[n]?suona(n,b,m,T,g,{dst:A.fan,...o}):n==='ti34'||n==='vs36'?nota(440*2**((m-69)/12),n==='ti34'?.9:.28,g*.8,T-AC.currentTime,n==='ti34'?'sine':'triangle',0,o.dst||A.fan):null;
/* immersione: accordi larghi di re minore, arpa rada, un canto di viola ogni tanto. Abisso: pedale, semitoni, gong, silenzio */
const MS={t:0,i:0},GIRI=[[[38,53,57,64],[46,53,57,62],[41,52,57,60],[43,50,58,65]],[[38,45,53,64],[46,53,57,64],[43,50,58,62],[45,52,55,62]],[[26,38,45],[38,44,50],[26,38,51],[38,45,46]]],ARPE=[[74,69,76,81],[74,72,69,65],[72,76,79,74],[74,77,70,69]],CANTI=[[[69,2],[67,1],[65,1],[64,3.6]],[[62,1.5],[65,1.5],[64,1],[57,3.6]],[[60,1],[62,2],[65,1],[62,3.6]]];
function tema(t){if(S.mus<.01||te>.5||svi){if(MS.t<t+3)MS.t=t+3;return}if(t<MS.t-.4)return;if(MS.t<t)MS.t=t+.1;const z=zona,T=MS.t,c=GIRI[z][MS.i%4],q=60/52,p=s=>{if(s)mus.cr.push(s)};if(mus.cr.length>40)mus.cr.splice(0,20);
 if(z<2){c.forEach((m,i)=>p(velo(m,T+i*rnd(.5,.2),3,3.4,4.6,(i?.115:.16)*(z?.92:1),{ec:i>1?.3:0})));
  if(MS.i%4!==2||!z)ARPE[MS.i%4].slice(0,z?2:3+(Math.random()*2|0)).forEach((m,i)=>arpa(m-(z?12:0),T+1.2+i*q*(i%2?1:1.5),rnd(.13,.09),{dst:A.mus,ec:.7,pan:rnd(.3,-.3),lp:3600}));arpa(c[0]+(c[0]<40?0:-12)+(c[0]<40?0:12),T+.05,.15,{dst:A.mus,ec:.4,lp:1800});
  if(MS.i%4===(z?2:1)){let w=T+q*2;for(const[m,d]of CANTI[Math.random()*3|0]){p(cello(m-(z?12:0),w,d*q*1.05,.085,{lp:2100,ec:.55,pan:-.15}));w+=d*q}}
  MS.i++;MS.t=T+q*8*rnd(1.12,.98);if(MS.i%4===0)MS.t+=rnd(16,7)}
 else{c.forEach((m,i)=>p(velo(m,T+i*1.6,4.5,3,6,i?.12:.2,{ec:.3})));if(MS.i%2===0&&FS.gg)p(suona('gg',49.3,37,T+2,.12,{lp:700,ec:.4}));if(MS.i%3===1){arpa(38,T+3,.16,{dst:A.mus,ec:.6,lp:1500});arpa(44,T+3+q*1.5,.13,{dst:A.mus,ec:.7,lp:1500})}if(MS.i%4===3){p(cello(50,T+4,4,.07,{lp:900,ec:.6,pan:-.3}));p(cello(51,T+6,4.5,.06,{lp:900,ec:.6,pan:.3}))}MS.i++;MS.t=T+rnd(26,17)}}
/* tensione: re e la bemolle dei violoncelli in 3+3+2, sopra la musica che c'e'; sale in fretta e se ne va piano */
let te=0,teP=0,teB=0,teU=0;
const tensione=k=>{tieni('ten',clamp(+k||0,0,1))};
function tens(t,h){const k=Math.max(val('ten',t,14),0);te+=(k-te)*Math.min(1,h*(k>te?1.6:.26));if(te<.05||S.mus<.01){teP=0;teB=0;return}if(te>.45&&mus.m==='mare')mus.t=Math.max(mus.t,t+5);if(!teP||teP<t){teP=t+.08}
 const p=60/(88+58*te)/2;while(teP<t+.26){const i=teB++%16,j=i%8,T=teP,D={dst:A.mus},a=j===0||j===3||j===6,basso=i<12||j<3?38:32;
  if(a)colpo('vs36',36.1,basso,T,(.13+.34*te)*(j===0?1:.78),{...D,pan:-.12,lp:1000+3800*te});else if(te>.5&&(j===2||j===5||te>.8))colpo('vs50',50,basso+12,T,.05+.20*te*te,{...D,pan:.15,lp:900+3000*te});
  if(te>.42&&(j===0||te>.82&&j===6))colpo('ti34',34.65,j?33:38,T,.10+.30*te*te,{...D,ec:.12});
  if(te>.55&&i===0&&FS.vt40){const d=p*15.5;suona('vt40',40,38,T,.10*te,{...D,a:.5,d:Math.min(2.6,d),k:.3,lp:1700});suona('vt60',60,te>.8?63:62,T,.05*te,{...D,a:.8,d:Math.min(2.6,d),k:.3,lp:2400,pan:.3})}
  teP+=p}}
/* sei fanfare in re, dalla spalla data alla cattura leggendaria: chitarra, arpa e fisarmonica del gioco, poi corni, violoncelli, timpani */
let raT=-9,raR=-1;
function rarita(r=0){if(!banco())return;r=clamp(Math.round(+r||0),0,5);const t=AC.currentTime,T=t+.04,D=[.5,.8,1.8,3,4.6,8][r];if(t-raT<1.2||t-raT<4&&r<=raR)return;raT=t;raR=r;serve('orchestra');if(r>1)avviso([0,0,.7,.6,.5,.38][r],D*.7);const F={dst:A.fan};
 if(r===0){corda(69,T,.24,{...F,ec:.2});corda(74,T+.15,.28,{...F,ec:.25})}
 else if(r===1){[62,69,74].forEach((m,i)=>corda(m,T+i*.13,.26,{...F,ec:.25}));arpa(78,T+.39,.17,{ec:.4})}
 else if(r===2){[62,66,69,74,78,81].forEach((m,i)=>arpa(m,T+i*.085,.17+.01*i,{ec:.35,pan:-.2+.07*i}));glock(86,T+.5,.07);[62,66,69].forEach(m=>ancia(m,T+.42,1.2,.055,{...F,lp:2600,ec:.25}));corda(50,T+.42,.3,F)}
 else if(r===3){[62,66,69,74,78,81,86,90].forEach((m,i)=>arpa(m,T+i*.055,.17,{ec:.35,pan:-.25+.07*i}));const q=T+.46;[38,50,57,62].forEach((m,i)=>cello(m,q,2.1,i?.085:.13,F));corno(57,T,.4,.13);corno(62,q,1.9,.17);corno(66,q+.3,1.6,.10);glock(90,q,.06);glock(93,q+.17,.06);glock(98,q+.34,.05);colpo('ti34',34.65,38,q,.26)}
 else if(r===4){if(FS.tr42)suona('tr42',42.4,38,T,.20,{...F,a:.55,d:.72,k:.06,ec:.1});if(FS.cy)suona('cy',60,62,T-.0,.15,{...F,o:1,a:.4,d:3.4,k:.6});const q=T+.84;[[57,0,.22],[62,.26,.22],[66,.52,.22]].forEach(([m,w,d])=>corno(m,T+.02+w,d,.17));corno(69,q,1,.19);corno(66,q+1.05,.34,.14);corno(74-5,q+1.4,1.9,.18);corno(62,q+1.4,1.9,.13);[38,50,57,66].forEach((m,i)=>cello(m,q,3,i?.08:.13,F));tuba(38,q,1.3,.14);tuba(38,q+1.4,1.9,.15);colpo('ti34',34.65,38,q,.4);colpo('ti34',34.65,33,q+1.05,.24);colpo('ti34',34.65,38,q+1.4,.4);[86,90,93,98].forEach((m,i)=>glock(m,q+.1+i*.11,.06));[62,66,69,74,78,81,86].forEach((m,i)=>arpa(m,q+1.4+i*.07,.16,{ec:.4,pan:-.2+.07*i}))}
 else{if(FS.gg)suona('gg',49.3,38,T,.30,{...F,ec:.15});colpo('ti34',34.65,26,T,.36);
  // corale: re, si bemolle, do, re maggiore pieno
  const w=[.12,1.42,2.72,4.1],C=[[38,57,62,66],[34,58,62,65],[36,55,60,64],[38,57,62,66,69]];C.forEach((c,j)=>{const a=T+w[j],d=j<3?1.22:3;tuba(c[0],a,d,.17);c.slice(1).forEach((m,i)=>corno(m,a+i*.012,d,(j===3?.135:.115)-(i===1?.02:0),{pan:-.3+.22*i}));cello(c[0]+12,a,d,.12,F);cello(c[2],a,d,.08,F);colpo('ti34',34.65,c[0],a,j===3?.46:.26);const s=c.slice(1).flatMap(m=>[m,m+12]).sort((x,y)=>x-y);for(let i=0;i<(j<3?6:0);i++)arpa(s[i%s.length]+(i>5?12:0),a+.2+i*.16,.13,{ec:.4,pan:-.3+.1*i})});
  if(FS.cy)suona('cy',60,60,T+1.1,.17,{...F,a:.8,d:4.9,k:.5});const z=T+w[3];[62,66,69,74,78,81,86,90].forEach((m,i)=>arpa(m,z+i*.06,.17,{ec:.4,pan:-.3+.08*i}));[86,90,93,98,102].forEach((m,i)=>{glock(m,z+.5+i*.13,.06);glock(m,z+1.8+i*.13,.028)});if(FS.gg)suona('gg',49.3,38,z,.2,{...F})}}

/* tuffo2: la vestizione e il salto dal bordo mentre lo schermo e' buio; nota2: due echi pieni dello scandaglio */
function tuffo2(){if(!banco())return;serve('sotto');via('ferro',.12,.2,{r:1.3});N.passi(2,.15);via('coperchio',.10,0,{t:.3,r:1.6});via('onda',.5,0,{t:.78,r:.9,o:.15,fi:.02});via('secchio',.5,0,{t:.76,r:.72});nota(80,.4,.2,.78,'sine',34,A.eff)}
const nota2=()=>{if(!banco())return;for(const[w,g]of[[0,.06],[.42,.035],[.84,.016]]){nota(1244,.34,g,w,'sine',1238,A.sot);nota(622,.3,g*.5,w,'sine',0,A.sot)}};
/* qualcosa di pesante che cade: in coperta un corpo, fuori un tentacolo o l'esca sull'acqua */
function tonfo(f=.6){if(!banco())return;f=clamp(+f||.6,.1,1.4);via('corpo',.5*f,0,{r:rnd(.95,.8),dst:A.bar});via('secchio',.34*f,rnd(.3,-.3),{t:.02,r:1.1-.3*f});via('spruzzo',.22*f,rnd(.4,-.4),{t:.12,r:rnd(1,.8)});via('legno',.16*f,0,{t:.05,r:.7,lp:1400,dst:A.bar})}
/* mano o piede bagnato su un piolo di ferro */
const gradino=(p,k=.5)=>{if(!banco())return;const[a,g,lp]=punto(p,14);via('passo',.20*g*k,a,{r:rnd(1.2,.95),lp:Math.min(lp,2400)});via('clic',.045*g*k,a,{r:rnd(.62,.5),lp});via('goccia',.09*g*k,a,{t:.12,r:rnd(1.1,.8)})};
/* il relitto che esce dal blu: un respiro basso e il lamento del ferro */
function relitto2(){if(!banco()||!vuoi('relitto',20))return;const t=AC.currentTime;for(const[f,f2,w,d,g]of[[52,47,0,6,.11],[78.5,70,.5,5,.055],[318,262,1.3,2.3,.030],[236,204,3,2.6,.026]]){const o=AC.createOscillator(),q=AC.createGain(),l=AC.createBiquadFilter(),al=f>200;o.type=al?'sawtooth':'sine';l.type=al?'bandpass':'lowpass';l.frequency.value=al?f*2.1:220;l.Q.value=al?8:.5;o.frequency.setValueAtTime(f,t+w);o.frequency.linearRampToValueAtTime(f2,t+w+d);q.gain.setValueAtTime(0,t+w);q.gain.linearRampToValueAtTime(g,t+w+d*.4);q.gain.linearRampToValueAtTime(0,t+w+d);o.connect(l).connect(q).connect(A.sot);o.start(t+w);o.stop(t+w+d+.05)}}
Object.assign(SU,{relitto:relitto2,gradino,tonfo,soffio:sfiato,sottAcqua,respiro,bolle,sparo,colpito,ricarica,rallenta,cuore,ringhio,morso,scossa,cassa2,tesoro,allarmeO2,boa,mulinello,dente,lancio,abbocca,lenza,strappo,salto,fulmine,corto,tromba,mina,falla,pompa,avaria,gorgo,fuoco,tensione,rarita,
 clic,canto,sfiato,tentacoli,ronzio,avviamento,estintore,raffica,allarme2,fantasma,tuffo2,nota2,ferro(){if(banco()){via('ferro',.2,.1,{r:.8});via('legno',.12,0,{t:.1})}},passo(){if(banco())N.passi(2)}});
N.passo=t=>{if(!banco())return 0;if(t-tC>=.07||t<tC){const h=clamp(t-tC,0,.25);tC=t;carica();continui(t,h);tens(t,h);if(imm){ambiente(t,h);tema(t)}}return imm};

/* ── Eventi del gioco ── */
const via0=()=>{for(const k in TV)TV[k].v=0;morto=0;tos=0;N.scoppi=N.giri=1;o2=0;if(imm)sottAcqua(0);if(lento)rallenta(0)};for(const e of['porto','salpa','libero'])G.su(e,via0);
// sul telefono, tornati in porto, si restituisce la memoria delle strisce che servono solo fuori
if(mobile)G.su('porto',()=>{for(const n of['sotto','bestie','guai'])if(chieste[n])libera(n);car=Math.min(car,1)});
G.su('giu',()=>sottAcqua(1));G.su('su',()=>{sottAcqua(0);tensione(0)});
// quella del sub ha gia' avuto la sua fanfara quando e' stata colpita
G.su('preda',(p,da)=>{if(AC&&p&&da!=='sub')rarita(p.r)});G.su('reliquia',()=>{if(AC)rarita(5)});
G.su('attacco',(chi,f)=>{if(!AC||!banco())return;const q=TV.ten;if(!q||AC.currentTime-q.t>1||q.v<.8)tensione(.8);ringhio(chi);if(AC.currentTime>(ult.morso||0))via('scoppioS',.2+.2*clamp(+f||.5,0,1),0,{r:.9,dst:A.bar})});
G.su('malus',(id,fase)=>{if(!AC||!banco())return;const v=fase==='via';if(!v&&fase!=='fine')return;
 if(id==='falla')falla(v?.5:0);else if(id==='incendio'||id==='fuoco')fuoco(v?.7:0);else if(id==='motore'){if(v)setTimeout(()=>morto=1,1500);else if(morto){morto=0;N.scoppi=0;via('avvio',.5*stato.vic,0,{dst:A.bar,lp:3200})}}
 else if(id==='tromba'||id==='gorgo'){if(!v)(id==='gorgo'?gorgo:tromba)(999)}if(v&&/^(fronte|tromba|gorgo|kraken|balena|orche|squali)$/.test(id)&&!val('ten',AC.currentTime))tensione(.4)})
})();
