
/* ───────── Suono ─────────
   Strati che seguono la fisica (mare, scafo, vento, pioggia, motore), colpi singoli mai uguali (onde, tonfi, scricchiolii, pesci, porto) e una musica scritta nota per nota.
   Le registrazioni libere stanno in suoni/ (indirizzi in suoni/FONTI.txt, preparate da src/suoni.py): arrivano con calma dopo l'avvio e finche' mancano suona la sintesi.
   Percorso: mare, meteo, effetti -> filtro «fuori» (si chiude quando si sta in plancia) -> riduzione per gli avvisi -> A.out (muto) -> compressore -> limitatore -> volume.
   Barca, interni e musica saltano il filtro; gli avvisi saltano anche la riduzione.
   Ascolta: salpa, libero, attracca, porto, onda, colpo, danno, salvi, salvataggio, rete(fase), pescetto(p,forza), dentro(1/0), sbatte(pezzo,forza,punto della barca), tonfo(p,forza), cane(p), gatto(p), piccioni(p), motorino(p), treno(p,secondi), campane(rintocchi). p = posizione nel mondo. */
S.vol??=.8;S.mus??=.5;
const{audioInit,audioStep,burst,thunder,horn,nota,SU,SNB}=(()=>{
/*FETTE*/
const FETTE={mare:{largo:[0.25,9],mosso:[9.33,10],scia:[19.41,10],gorgo:[29.49,9.5],pioggia:[39.07,8],tetto:[47.15,9],vetro:[56.23,6],fi1:[62.31,4.5],fi2:[66.89,3.55],fi3:[70.52,4.5]},
 acqua:{fr1:[0.25,4],fr2:[4.33,3.6],fr3:[8.01,3.8],bq1:[11.89,2.4],bq2:[14.37,2.4],bq3:[16.85,2.8],se1:[19.73,3.5],se2:[23.31,2.95],se3:[26.34,2.5],re1:[28.92,1.85],re2:[30.85,1.65],re3:[32.58,1.2],sp1:[33.86,0.45],sp2:[34.39,0.42],sp3:[34.89,0.51],sp4:[35.48,0.73],sp5:[36.29,0.8],sp6:[37.17,0.85],sp7:[38.1,1.04],go1:[39.22,0.28],go2:[39.58,0.43],go3:[40.09,0.23],go4:[40.4001,0.45],go5:[40.9301,0.53],go6:[41.5401,0.31],go7:[41.9301,0.24],go8:[42.2501,0.24],sc1:[42.5701,0.42],sc2:[43.0701,0.46],sc3:[43.6101,0.32],sc4:[44.0101,0.37],sc5:[44.4601,0.36],sc6:[44.9001,0.38],sc7:[45.3601,0.42]},
 barca:{mo0:[0.37,3.24448,1],mo1:[3.93448,5.6909,1],mo2:[9.94538,4.78931,1],avvio:[14.9347,2.65],spegne:[17.6647,2.5],la1:[20.2447,0.95],la2:[21.2747,0.65],la3:[22.0047,1.95],la4:[24.0347,1.55],la5:[25.6647,2.45],la6:[28.1947,2.05],le1:[30.3247,0.41],le2:[30.8147,0.41],le3:[31.3047,0.28],le4:[31.6647,0.44],le5:[32.1847,0.38],le6:[32.6447,0.4],le7:[33.1247,1.9],le8:[35.1047,1.4],le9:[36.5847,1.2],ct1:[37.8647,0.64],ct2:[38.5847,0.54],ct3:[39.2047,0.39],ct4:[39.6747,1.3],fe1:[41.0547,0.24],fe2:[41.3747,0.28],fe3:[41.7347,0.38],fe4:[42.1947,0.38],fe5:[42.6547,0.46],fe6:[43.1947,0.36],cs1:[43.6347,1.36],cs2:[45.0747,1.26],cs3:[46.4147,1.4],ve0:[48.01471,3.28748,1],ve1:[51.62219,2.34165,1],ve2:[54.28383,2.15129,1],te1:[56.6351,1.08],te2:[57.7951,1.06],te3:[58.9351,1.07],pa1:[60.0851,0.34],pa2:[60.5051,0.39],pa3:[60.9751,0.39],pa4:[61.4451,0.35],pa5:[61.8751,0.3],ca1:[62.2551,0.3],ca2:[62.6351,0.49],ca3:[63.2051,0.75],tromba:[64.0351,3]},
 porto:{ga1:[0.25,3],ga2:[3.33,4.6],ga3:[8.01,4.3],ga4:[12.39,0.9],ga5:[13.37,1.3],ga6:[14.75,1.1],ga7:[15.93,1.3],ga8:[17.31,3.1],cp1:[20.49,6.03],cp2:[26.6,2.09],cn1:[28.77,1.23],cn2:[30.08,2],cn3:[32.16,1],mt:[33.24,7.5],voci:[40.82,10],riso:[50.9,2.423],risacca:[53.403,12],dri:[65.483,8.2]},
 tuoni:{tv1:[0.25,5.15],tv2:[5.48,7.5],tv3:[13.06,7],tm1:[20.14,7],tm2:[27.22,7.1],tl1:[34.4,2.8],tl2:[37.28,4.4],tl3:[41.76,3.5],tl4:[45.34,4.3]},
 note:{fa60:[0.25,2.3],fa64:[2.63,2.3],fa68:[5.01,2.3],fa72:[7.3899,2.3],fa76:[9.7699,2.3],fa79:[12.1499,2.2],fb48:[14.4299,1.5],fb52:[16.0099,1.5],fb55:[17.5899,1.4],ch36:[19.0699,0.97],ch43:[20.1199,0.97],ch50:[21.1699,0.97],ch60:[22.2199,0.97],ch67:[23.2699,0.97],ch74:[24.3199,0.97]}};
/*FINE FETTE*/
const FS={},FR={tuoni:24000},chieste={};let pronte=0;
/* famiglie: varianti dello stesso suono, mai due volte di fila la stessa */
const FAM={onda:'fr1 fr2 fr3',banchina:'bq1 bq2 bq3',secchio:'se1 se2 se3',remo:'re1 re2 re3',spruzzo:'sp1 sp2 sp3 sp4 sp5 sp6 sp7',goccia:'go1 go2 go3 go4 go5 go6 go7 go8',schiaffo:'sc1 sc2 sc3 sc4 sc5 sc6 sc7',
 lamento:'la1 la2 la3 la4 la5 la6',legno:'le1 le2 le3 le4 le5 le6',cigolio:'le7 le8 le9',catena:'ct1 ct2 ct3 ct4',ferro:'fe1 fe2 fe3 fe4 fe5 fe6',cassetto:'cs1 cs2 cs3',tergi:'te3 te1 te3 te2',passo:'pa1 pa2 pa3 pa4',passoF:'pa5',cassa:'ca1 ca2 ca3',fischio:'fi1 fi2 fi3',
 gabV:'ga1 ga3 ga8',gabL:'ga2 ga4 ga5 ga6 ga7',cane:'cn1 cn2 cn3',moto:'mt',riso:'riso',campana:'cp1',campanella:'cp2',tuonoV:'tv1 tv2 tv3',tuonoM:'tm1 tm2',tuonoL:'tl1 tl2 tl3 tl4',tromba:'tromba',avvio:'avvio',spegne:'spegne',vetro:'vt1 vt2',coccio:'cr1 cr2',tic:'ti1',tac:'ti2',gomma:'gmo',corpo:'ton'};
for(const k in FAM)FAM[k]=FAM[k].split(' ');
const scegliF=n=>{const l=FAM[n];let i=Math.random()*l.length|0;if(l.length>1&&l[i]===l.u)i=(i+1)%l.length;l.u=l[i];return FS[l[i]]};
/* Una striscia: lo schiocco a 0,1 s dice di quanto l'ha spostata il decodificatore. Sul telefono si apre a 24 kHz: meta' memoria */
const apri=(c,a)=>new Promise((ok,no)=>{const p=c.decodeAudioData(a,ok,no);p?.then?.(ok,no)});
const striscia=(n,volte=2)=>chieste[n]??=(async()=>{try{const r=await fetch('suoni/'+n+'.mp3');if(!r.ok)throw 0;const a=await r.arrayBuffer(),O=window.OfflineAudioContext||window.webkitOfflineAudioContext;let b;
  try{b=await apri(new O(1,1,mobile?24000:FR[n]||32000),a.slice(0))}catch(e){b=await apri(AC,a)}
  const d=b.getChannelData(0),m=b.sampleRate*.24|0;let k=0;for(let i=1;i<m;i++)if(Math.abs(d[i])>Math.abs(d[k]))k=i;const s=k/b.sampleRate-.1;
  for(const q in FETTE[n]){const[o,l,g]=FETTE[n][q];FS[q]={b,o:o+s,d:l,g:!!g}}pronte++}
 catch(e){if(volte>1){await new Promise(f=>setTimeout(f,9000));chieste[n]=null;return striscia(n,volte-1)}}})();
/* prima quello che si sente subito, una striscia alla volta per non strattonare il gioco */
async function rifornisci(){const p=modo==='porto'||modo==='esito',l=p?['porto','note','acqua','mare','barca','tuoni']:['mare','barca','acqua','note','tuoni','porto'];for(const n of l)await striscia(n)}

/* ── Banco ── */
const canale=(v,d)=>{const g=AC.createGain();g.gain.value=v;g.connect(d);return g};
/* parametri mossi al massimo 14 volte al secondo e solo se cambiano davvero */
const va=(p,v,k=.12)=>{const u=p.u;if(u!==undefined&&Math.abs(v-u)<=Math.abs(u)*.015+1e-4)return;p.u=v;p.setTargetAtTime(v,AC.currentTime,k)};
const panno=p=>{if(!AC.createStereoPanner)return AC.createGain();const n=AC.createStereoPanner();n.pan.value=clamp(p,-1,1);return n};
function finita(){this.x.disconnect()}
function audioInit(){if(AC)return;const C=window.AudioContext||window.webkitAudioContext;if(!C)return;try{AC=new C({latencyHint:mobile?'playback':'balanced'})}catch(e){AC=new C()}
 const sr=AC.sampleRate,mk=(s,f,u=0)=>{const b=AC.createBuffer(1,sr*s|0,sr),d=b.getChannelData(0),n=sr*u|0;f(d);for(let i=0;i<n;i++){const k=i/n;d[i]=d[i]*Math.sqrt(k)+d[d.length-n+i]*Math.sqrt(1-k)}b.giro=s-u;return b},R=()=>Math.random()*2-1;
 A.wh=mk(2,d=>{for(let i=0;i<d.length;i++)d[i]=R()});A.br=mk(3,d=>{let l=0;for(let i=0;i<d.length;i++){l=(l+.02*R())/1.02;d[i]=l*3.5}});
 // corpo dei tonfi
 A.ton=mk(1.2,d=>{let f=0,l=0;for(let i=0;i<d.length;i++){const t=i/sr;f+=(33+58*Math.exp(-t*10))/sr;l+=(R()-l)*.035;d[i]=(Math.sin(f*6.2832)*Math.exp(-t*4.6)*.8+l*3*Math.exp(-t*8))*Math.min(1,t*260)}});
 // il resto si prepara un pezzo alla volta subito dopo, per non inchiodare il primo fotogramma
 const poi=[()=>A.ro=mk(mobile?5:9,d=>{let a=0,b=0,c=0;for(let i=0;i<d.length;i++){const w=R();a=.99765*a+w*.099046;b=.963*b+w*.2965164;c=.57*c+w*1.0526913;d[i]=(a+b+c+w*.1848)*.16}},.5),
 // colpi dei cilindri, elica che frulla l'aria
 ()=>A.mot=mk(2,d=>{const P=[1,.8,.94,.72];let l=0;for(let k=0;k<16;k++){const a=P[k%4]*rnd(1.08,.9),o=(k/8+rnd(.003,-.003)+.004)*sr|0,f=rnd(62,55);for(let i=0;i<sr*.17;i++){const t=i/sr,j=(o+i)%d.length;l+=(R()-l)*.09;d[j]+=a*(Math.sin(6.2832*(f*t+.55*(1-Math.exp(-t*34))))*Math.exp(-t*21)*.62+l*1.5*Math.exp(-t*38))*Math.min(1,t*500)}}}),
 ()=>A.eli=mk(1.6,d=>{let l=0;for(let i=0;i<d.length;i++){const t=i/sr*10,k=t|0;l+=(R()-l)*.3;d[i]=l*(.18+(.55+.45*Math.sin(k*2.4))*Math.exp(-(t-k)*3.4))}})];
 // vetro e ceramica: modi alti che si spengono presto; orologio: scatto dell'ancora dentro una cassetta di legno
 const modi=(s,l,k)=>mk(s,d=>{for(const[f,g,v]of l)for(let i=0;i<d.length;i++){const t=i/sr;d[i]+=g*Math.sin(6.2832*f*t)*Math.exp(-t*v)}for(let i=0;i<sr*.004;i++)d[i]+=R()*k*Math.exp(-i/sr*900);for(let i=0;i<24;i++)d[i]*=i/24});
 const pre=(n,f)=>poi.push(()=>{const b=f();FS[n]={b,o:0,d:b.duration,g:false}});pre('vt1',()=>modi(.7,[[2317,.34,11],[3893,.26,15],[5477,.17,21],[7761,.10,30],[2344,.15,10]],.25));pre('vt2',()=>modi(.5,[[2740,.32,17],[4410,.28,19],[6630,.16,28],[9120,.08,40]],.32));pre('cr1',()=>modi(.3,[[1190,.42,34],[2080,.30,42],[3310,.20,60],[4870,.10,80]],.4));pre('cr2',()=>modi(.3,[[1420,.40,38],[2630,.28,46],[3950,.16,66]],.45));
 pre('ti1',()=>modi(.12,[[1840,.22,210],[3150,.30,260],[4720,.18,330],[430,.22,75]],.3));pre('ti2',()=>modi(.12,[[1620,.24,200],[2790,.30,250],[4380,.14,330],[390,.24,70]],.26));pre('gmo',()=>mk(.5,d=>{let f=0,l=0;for(let i=0;i<d.length;i++){const t=i/sr;f+=(88+70*Math.exp(-t*40))/sr;l+=(R()-l)*.06;d[i]=(Math.sin(f*6.2832)*Math.exp(-t*17)*.7+l*1.6*Math.exp(-t*30))*Math.min(1,t*300)}}));pre('ton',()=>A.ton);
 // uscita: compressore dolce, limitatore, poi una curva che piega i picchi invece di tagliarli
 const vol=canale(0,AC.destination),sh=AC.createWaveShaper(),li=AC.createDynamicsCompressor(),co=AC.createDynamicsCompressor(),set=(n,t,k,r,a,l)=>{n.threshold.value=t;n.knee.value=k;n.ratio.value=r;n.attack.value=a;n.release.value=l};
 sh.curve=Float32Array.from({length:2049},(_,i)=>{const x=i/1024-1,a=Math.abs(x);return Math.sign(x)*(a<.75?a:.75+.21*Math.tanh((a-.75)/.21))});set(co,-16,10,1.8,.04,.3);set(li,-6,3,18,.002,.14);co.connect(li).connect(sh).connect(vol);A.vol=vol.gain;
 A.out=canale(sound?.8:0,co);A.duc=canale(1,A.out);A.sop=AC.createBiquadFilter();A.sop.Q.value=.2;A.sop.frequency.value=sr/2;A.sop.connect(A.duc);A.mus=canale(0,A.duc);A.bar=canale(1,A.sop);A.den=canale(1,A.sop);
 A.fuo=AC.createBiquadFilter();A.fuo.type='lowpass';A.fuo.Q.value=.35;A.fuo.frequency.value=20000;A.fuo.connect(A.sop);A.mare=canale(1,A.fuo);A.met=canale(1,A.fuo);A.eff=canale(1,A.fuo);
 // eco lunga per musica e porto; piccola stanza per la plancia (non sul telefono)
 A.eco=canale(1,A.duc);const de=AC.createDelay(1),df=AC.createBiquadFilter(),dg=AC.createGain();de.delayTime.value=.41;df.frequency.value=1500;df.Q.value=.2;dg.gain.value=.34;A.eco.disconnect();A.eco.connect(de).connect(df).connect(dg).connect(de);dg.connect(A.duc);
 if(!mobile){const c=AC.createConvolver(),b=AC.createBuffer(2,sr*.26|0,sr);for(let h=0;h<2;h++){const d=b.getChannelData(h);let l=0;for(let i=0;i<d.length;i++){const t=i/sr;l+=(R()-l)*(.5-1.2*t);d[i]=l*Math.exp(-t*26)*(t<.003?0:1)}for(const[t,g]of[[.0061,.5],[.0093,-.42],[.0142,.33],[.0217,-.24]])d[(t+h*.0011)*sr|0]+=g}c.normalize=true;c.buffer=b;const w=canale(.5,A.sop);A.den.connect(c).connect(w)}
 volumi();(async()=>{for(const f of poi){await new Promise(r=>setTimeout(r,25));f()}A.ok=1;pad()})();setTimeout(rifornisci,700);
 if(modo==='libero')avviamento();
 if(cfg.manual)window.__suono={A,FS,FAM,S0,SU,via,mus,stato,info,pronto:()=>pronte>=6}}
const volumi=()=>{if(!AC)return;A.vol.setTargetAtTime(Math.pow(clamp(S.vol,0,1),1.5),AC.currentTime,.05);va(A.mus.gain,2.1*Math.pow(clamp(S.mus,0,1),1.5),.1)};
/* se il browser ha fermato l'audio (telefonata, scheda in secondo piano) riparte al primo tocco, mai durante la pausa */
for(const k of['pointerdown','keydown','touchend'])addEventListener(k,()=>{if(!started||G.pause||document.hidden)return;if(!AC)audioInit();else if(AC.state==='suspended')AC.resume()},{passive:true});
/* avvisi: per un attimo il resto si abbassa */
function avviso(q=.45,d=1.1){if(!AC)return;const p=A.duc.gain,t=AC.currentTime;p.cancelScheduledValues(t);p.setTargetAtTime(q,t,.04);p.setTargetAtTime(1,t+d,.45)}

/* ── Colpi singoli ── */
const NV=mobile?12:28,vF=new Float64Array(NV);
/* fam famiglia, g volume, pan; t ritardo, r velocita', lp/hp filtri, dst canale, o/d parte della fetta, fi/fo sfumature, su suona anche a voci finite */
function via(fam,g,pan=0,{t=0,r=1,lp=0,hp=0,dst=A.eff,o=0,d=0,fi=0,fo=0,su=0}={}){if(!FAM[fam]){console.warn('suono sconosciuto: '+fam);return}if(!AC||g<.004)return null;const T=AC.currentTime+Math.max(0,t);let i=0;while(i<NV&&vF[i]>T)i++;if(i===NV&&!su)return null;
 const f=scegliF(fam);if(!f)return riserva(fam,g,pan,T,r,dst);const s=AC.createBufferSource(),a=AC.createGain(),D=Math.min(d||9e9,f.d-o);let x=s;s.buffer=f.b;s.playbackRate.value=r;
 if(hp){const q=AC.createBiquadFilter();q.type='highpass';q.frequency.value=hp;x=x.connect(q)}if(lp){const q=AC.createBiquadFilter();q.frequency.value=lp;q.Q.value=.4;x=x.connect(q)}x=x.connect(a);if(pan)x=x.connect(panno(pan));x.connect(dst);
 const e=T+D/r;if(fi){a.gain.setValueAtTime(0,T);a.gain.linearRampToValueAtTime(g,T+fi)}else a.gain.setValueAtTime(g,T);if(fo||d){const k=Math.min(fo||.06,D/r*.6);a.gain.setValueAtTime(g,Math.max(T+fi,e-k));a.gain.linearRampToValueAtTime(0,e)}
 s.x=x;s.onended=finita;s.start(T,f.o+o,D);if(i<NV)vF[i]=e;s.a=a;return s}
/* soffio di rumore filtrato: la riserva quando mancano le registrazioni */
function soffio(buf,T,ty,f0,f1,dur,g,pan=0,dst=A.eff){if(!AC)return;const s=AC.createBufferSource(),f=AC.createBiquadFilter(),a=AC.createGain();s.buffer=buf;f.type=ty;f.frequency.setValueAtTime(f0,T);f.frequency.exponentialRampToValueAtTime(f1,T+dur);a.gain.setValueAtTime(.0001,T);a.gain.exponentialRampToValueAtTime(g,T+.008+dur*.07);a.gain.exponentialRampToValueAtTime(.0001,T+dur);
 let x=s.connect(f).connect(a);if(pan)x=x.connect(panno(pan));x.connect(dst);s.x=x;s.onended=finita;s.start(T,Math.random(),dur+.05);return s}
const RIS={onda:[1100,380,2.6,.9],banchina:[1300,450,1.6,.9],secchio:[2600,1300,1.7,.5],remo:[900,520,.8,.5],spruzzo:[1300,420,.4,.8],goccia:[2600,1400,.05,.6],schiaffo:[1200,320,.08,.9],cassa:[700,240,.16,.9],passo:[420,120,.12,.8],passoF:[900,300,.1,.6],tergi:[1300,900,.7,.3],legno:[420,200,.12,.6],cassetto:[2600,1800,.3,.3],
 tuonoV:[2200,90,3.6,2.2],tuonoM:[420,60,4.6,2],tuonoL:[190,45,4.4,2]},RIT={ferro:[1900,3120,.18],catena:[2600,4100,.12],campana:[440,1108,3],campanella:[815,2010,1.5],gabV:[1500,1950,.3],gabL:[1400,1800,.3],lamento:[310,520,.7]};
function riserva(fam,g,pan,T,r,dst){const n=RIS[fam];if(n)return soffio(fam.startsWith('tuono')?A.br:A.wh,T,fam.startsWith('tuono')?'lowpass':'bandpass',n[0]*r,n[1]*r,n[2]/r,g*n[3],pan,dst);const q=RIT[fam];if(q)for(let i=0;i<(fam[0]==='g'?3:1);i++){nota(q[0]*r,q[2],g*.22,T-AC.currentTime+i*.36,'triangle',fam[0]==='g'?q[0]*.72:0,dst);nota(q[1]*r,q[2]*.6,g*.1,T-AC.currentTime+i*.36,'sine',0,dst)}return null}
/* le firme che usano gli altri moduli: schiaffi e tonfi della rete diventano registrazioni vere, il resto resta soffio */
let evP=-9;
function burst(buf,when,ty,f0,f1,dur,g){if(!AC)return;const w=when-AC.currentTime;if(ty==='bandpass'&&dur<.08){if(AC.currentTime-evP>1)via('schiaffo',g*1.5,rnd(.35,-.35),{t:w,r:rnd(1.25,.8),lp:5200});return}if(dur===.09&&ty==='lowpass')return;
 // una bracciata di rete: il cavo scorre sul bordo e cola
 if(ty==='bandpass'&&dur===.2){via('remo',.26,rnd(.3,-.3),{r:rnd(1.45,1.1),d:rnd(.75,.5),o:rnd(.2),fi:.03,fo:.25});via('legno',.10,rnd(.3,-.3),{t:.04,r:rnd(.75,.55),lp:1500,dst:A.bar});via('goccia',.12,rnd(.4,-.4),{t:rnd(.35,.15),r:rnd(1.4,.8)});return}if(ty==='bandpass'&&dur===.1)return;
 if(ty==='bandpass'&&dur===.55){via('spruzzo',g*1.6,rnd(.4,-.4),{t:w,r:rnd(1,.6)});via('secchio',g*1.1,rnd(.4,-.4),{t:w,r:rnd(1.2,.9),o:rnd(.5),d:rnd(1.6,1),fi:.03,fo:.5});return}
 soffio(buf,when,ty,f0,f1,dur,g)}
const nota=(f,d=.16,g=.1,w=0,ty='sine',f2,dst)=>{if(!AC||AC.state!=='running')return;const t=AC.currentTime+Math.max(0,w),o=AC.createOscillator(),a=AC.createGain();o.type=ty;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);a.gain.setValueAtTime(.0001,t);a.gain.exponentialRampToValueAtTime(g,t+.012);a.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(a).connect(dst||A.out);o.x=a;o.onended=finita;o.start(t);o.stop(t+d+.03)};
/* da un punto del mondo a dove si sente: pan e distanza */
let oP=0,oD=1;const ascolta=(x,y,z)=>{const K=SNB.occhio||camera,c=K.matrixWorld.elements,q=K.position,a=x-q.x,b=y-q.y,d=z-q.z;oD=Math.hypot(a,b,d)||1;oP=clamp((a*c[0]+b*c[1]+d*c[2])/oD,-1,1)*.85*Math.min(1,oD/4);return oD};
const lonta=(r=12)=>r/(r+Math.max(0,oD-r)),aria=()=>clamp(16000/(1+oD/38),700,16000);

/* ── Tappeti: tratti a caso di una registrazione cuciti uno nell'altro, cosi' non torna mai lo stesso giro ── */
const tappeto=(nomi,ca,pan,sint)=>({nomi,ca,pan,sint,v:null,fin:0});
const molla=(v,T,k)=>{v.g.gain.setTargetAtTime(0,T,k);v.s.stop(T+k*6)};
function stendi(l,liv,r=1,k=.2,q=0){const t=AC.currentTime,f=FS[l.nomi[q]];if(!f)liv*=.5;if(liv<.004){if(l.v){molla(l.v,t,.5);l.v=null}return}
 if(!l.v||t>l.fin||f&&!l.v.c){if(!f&&!l.sint)return;if(l.v)molla(l.v,t+.3,.55);const s=AC.createBufferSource(),g=AC.createGain();let x=s,j=1;g.gain.value=0;
  if(f){j=rnd(1.05,.95);const o=rnd(Math.max(0,f.d-6.5)),d=Math.min(f.d-o,rnd(9.5,6.2));s.buffer=f.b;s.start(t,f.o+o,d);l.fin=t+d/(r*j)-3.6}
  else{const[b,ty,f0]=l.sint,q=AC.createBiquadFilter();s.buffer=A[b];s.loop=true;s.loopEnd=A[b].giro;q.type=ty;q.frequency.value=f0;x=x.connect(q);s.start(t,rnd(2));l.fin=t+1e6}
  s.playbackRate.value=r*j;x=x.connect(g);if(l.pan&&!mobile)x=x.connect(l.p=panno(l.pan*lat));x.connect(A[l.ca]);s.x=x;s.onended=finita;l.v={s,g,j,c:!!f};g.gain.u=liv;g.gain.setTargetAtTime(liv,t,.6)}
 else{va(l.v.g.gain,liv,k);va(l.v.s.playbackRate,r*l.v.j,.35);if(l.p?.pan)va(l.p.pan,l.pan*lat,.15)}}
/* giri: pezzi ad anello (motore, verricello) */
function gira(l,liv,r,k=.12){const t=AC.currentTime,f=l.b?l:FS[l.n];if(liv<.004||!f){if(l.v){molla(l.v,t,.12);l.v=null}return}
 if(!l.v){const s=AC.createBufferSource(),g=AC.createGain();g.gain.value=0;s.buffer=l.b?A[l.b]:f.b;s.loop=true;s.loopStart=l.b?0:f.o;s.loopEnd=l.b?s.buffer.giro:f.o+f.d;s.playbackRate.value=r;s.connect(g).connect(l.ca==='sca'?A.sca:A[l.ca]);s.x=g;s.onended=finita;s.start(t,s.loopStart+rnd(s.loopEnd-s.loopStart));l.v={s,g};g.gain.u=liv;g.gain.setTargetAtTime(liv,t,k)}
 else{va(l.v.g.gain,liv,k);va(l.v.s.playbackRate,r,.07)}}

const T0={mare:tappeto(['largo','mosso'],'mare',0,['ro','lowpass',420]),sx:tappeto(['scia'],'mare',.8,['wh','bandpass',850]),dx:tappeto(['scia'],'mare',-.8,['wh','bandpass',980]),gorgo:tappeto(['gorgo'],'mare',0),pio:tappeto(['pioggia'],'met',0,['wh','highpass',3200]),tetto:tappeto(['tetto'],'den',0,['wh','bandpass',1500]),vetro:tappeto(['vetro'],'den',0),
 risacca:tappeto(['risacca'],'mare',0,['ro','lowpass',600]),voci:tappeto(['voci'],'eff',0),dri:tappeto(['dri'],'eff',0)},
M0=[{n:'mo0',ca:'sca'},{n:'mo1',ca:'sca'},{n:'mo2',ca:'sca'},{b:'mot',ca:'sca'}],EL={b:'eli',ca:'mare'},VE=[{n:'ve1',ca:'bar'},{n:'ve0',ca:'bar'},{n:'ve2',ca:'bar'}],S0={T0,M0,EL,VE};

/* ── Stato, riletto a ogni fotogramma ── */
const stato={dt:0,den:0,vic:1,dist:20,raf:1,rafT:1,rafF:0,vU:5,giri:1,car:.3,acc:0,casa:0,paese:0,av:0,gr:1,ym:0,cre:0};let tG=0,tP=0,lat=-1;
const casaP=()=>modo==='porto'||modo==='esito'||!!(U&&U.fine>1);
/* un guaio nel suono non deve mai fermare il gioco: si segnala una volta e si va avanti */
let guai=0;function audioStep(){try{passo()}catch(e){if(guai++<3)console.error('suono',e)}}
function passo(){if(!AC||!A.ok||AC.state!=='running')return;const t=AC.currentTime,Z=stato;Z.dt=clamp(time-tG,0,.1);tG=time;if(!Z.dt)return;
 const e=boat.matrixWorld.elements,c=camera.matrixWorld.elements,q=camera.position;lat=e[0]*c[0]+e[1]*c[1]+e[2]*c[2];Z.dist=Math.hypot(q.x-e[12],q.y-e[13]-2,q.z-e[14]);const sopra=!G.cam&&(S.cam===1||S.cam===2||S.cam===5);const vo_=MZ.t==='eli'&&modo==='uscita';if(vo_)Z.dist=q.distanceTo(ELI.p);Z.den=evD!==null?evD:!G.cam&&S.cam===1?1:0;Z.vic=vo_?(ELI.dentro()?1:1/(1+Math.max(0,Z.dist-14)/30)):sopra?1:1/(1+Math.max(0,Z.dist-12)/26);Z.casa=casaP();Z.av=B.spd;if(SNB.passo?.(t,Z.dt))return;
 onde(t);scricchiola(t);
 if(t-tP<.07)return;const h=Math.min(.25,t-tP);tP=t;strati(t,h);vita(t,h);musica(t)}

/* ── Strati ── */
const wv={bp:[],w:0};
function vento(){const s=AC.createBufferSource();s.buffer=A.ro;s.loop=true;s.loopEnd=A.ro.giro;const f=AC.createBiquadFilter(),g=canale(0,A.met);f.type='bandpass';f.Q.value=.32;s.connect(f).connect(g);A.vf=f.frequency;A.vg=g.gain;
 // due sartie che fischiano e una fessura che ulula: la nota sale con la velocita' dell'aria sul cavo
 for(const[p,Q]of mobile?[[0,13]]:[[.55,19],[-.5,13]]){const b=AC.createBiquadFilter(),a=AC.createGain();b.type='bandpass';b.Q.value=Q;a.gain.value=0;s.connect(b).connect(a);if(p){const n=panno(p);a.connect(n).connect(A.met)}else a.connect(A.met);wv.bp.push({f:b.frequency,g:a.gain,c:rnd(1),d:1})}
 s.start();A.sca=AC.createBiquadFilter();A.sca.Q.value=.5;A.sca.frequency.value=900;A.sca.connect(A.bar)}
function strati(t,h){const Z=stato,cu=cur,de=Z.den,cop=de?.58:1,q=(a,b,x)=>sstep(a,b,x);if(!A.vg)vento();va(A.fuo.frequency,de?780:G.chiuso?1050:!G.cam&&S.cam===4?9000:20000,G.chiuso?.16:.07);
 // raffiche: arrivano di colpo, muoiono piano, e muovono insieme vento, pioggia e sartie
 if((Z.rafF-=h)<0){const s=.18+.5*cu;Z.rafT=1+rnd(s*1.5,-s);Z.rafF=Z.rafT>1?rnd(3.2,1):rnd(6.5,2)}Z.raf+=(Z.rafT-Z.raf)*(1-Math.exp(-h/(Z.rafT>Z.raf?.45:1.7)));
 {const R=mus.R;if(mus.m==='minaccia'&&R.on){if(R.hit){if(!R.sc){R.sc=1;Z.raf=1.75;Z.rafT=1.2;Z.rafF=2.5}}else{R.sc=0;if(R.eta<2.4){Z.raf+=(.3-Z.raf)*h*2.6;Z.rafT=.3;Z.rafF=.5}}}} // il muro d'acqua toglie il vento un attimo prima di arrivare, poi lo ridà tutto insieme
 Z.gr+=(1-Z.gr)*h*.25+rnd(1,-1)*Math.sqrt(h)*.16;Z.gr=clamp(Z.gr,.6,1.5);
 // sulla cresta si prende tutto il vento, nel cavo la barca e' al riparo: e' questo che fa respirare la tempesta
 Z.ym+=(B.p.y-Z.ym)*Math.min(1,h*.25);Z.cre+=(clamp((B.p.y-Z.ym)/(.7+1.6*cu),-1.2,1.2)-Z.cre)*Math.min(1,h*4);const es=Z.casa?0:Z.cre*q(.08,.6,cu);
 const w=uWind.value,ap=Math.hypot(w.x-B.v.x,w.z-B.v.z),v=Z.vU=37*(1-Math.exp(-ap*Z.raf*(Z.casa?.5:1)*(1+.24*es)/30)),k=v/27;
 va(A.vg,.42*Math.pow(k,1.75)*(de?.55:1)*(1+.38*es),.18);va(A.vf,170+25*v,.2);va(A.mare.gain,Z.casa?1.7:1,.4);va(A.eff.gain,Z.casa?1.55:1,.4);
 wv.bp.forEach((b,i)=>{b.c+=h*(.23+i*.11);const n=Math.sin(b.c*2.1+i*2)+.6*Math.sin(b.c*5.3+i),fr=v*(i?20:34)*(1+.05*n),g=q(i?12:9,i?28:25,v)*(.62+.38*Math.sin(b.c*3.7+i*4))*(i?2.1:1.5);va(b.f,clamp(fr,120,1700),.22);va(b.g,g*(de?.65:1),.2)});
 if(v>13&&Z.rafT>1.12&&t>wv.w){wv.w=t+rnd(9,3.5);via('fischio',(de?.10:.13)*q(12,26,v)*Z.raf,rnd(.7,-.7),{r:clamp(v/19,.6,1.7)*rnd(1.1,.85),dst:de?A.den:A.met,lp:de?1500:0,fi:.35,fo:1.1})}
 // mare
 const mo=Math.min(1.6,Math.abs(pV[10])/(1.2+2*cu)),nM=Z.casa?0:1;stendi(T0.mare,nM*(.06+.48*Math.pow(cu,.95))*(.30+.46*mo+.38*(Z.gr-.6))*(1-.18*es)*(S.cam===4&&!G.cam?1.25:1)*cop,.92+.14*cu,.22,Math.random()<q(.18,.5,cu)?1:0);
 const sp=Math.abs(B.spd),sc=(p,m)=>nM*Z.vic*cop*(.015+.52*Math.pow(Math.min(1.2,sp/8),1.35)*(.4+.62*Math.min(1.7,Math.abs(p.v)/(.7+1.5*cu)))+(.05+.28*cu)*Math.min(1.5,Math.abs(p.v)/2.4))*m;stendi(T0.sx,sc(PU[0],mobile?1.5:1),.74+.045*sp+.05*Math.min(2,Math.abs(PU[0].v)),.14);if(!mobile)stendi(T0.dx,sc(PU[1],1),.70+.045*sp+.05*Math.min(2,Math.abs(PU[1].v)),.14);
 stendi(T0.gorgo,Z.vic*cop*(Z.casa?.10:.13*(1-q(.6,2.6,sp))*(1-.6*cu)),rnd(1.04,.96),.5);
 // pioggia: sul mare e sul ponte; da dentro sul tetto e sui vetri
 const pi=SKU.rain.value;stendi(T0.pio,.44*Math.pow(pi,.85)*(.38+.62*Z.raf)*(1+.25*es)*(de?.5:1),.94+.1*pi);stendi(T0.tetto,de*.42*Math.pow(pi,.8)*(.8+.25*Z.raf),.95+.1*pi);stendi(T0.vetro,de*.26*pi*(.35+.7*Z.raf*(.4+cu)),1);
 motore(t,h)}
/* Motore: giri e carico sono due cose. In salita i giri calano e lo scarico si apre; con l'elica fuori scappa via */
function motore(t,h){const Z=stato,e=boat.matrixWorld.elements,th=Math.min(1,Math.abs(S.thr)*(G.en||0))*SNB.giri,su=e[9],fu=sstep(.45,-.35,waterAt(1)-(e[13]-1.0*e[5]-7.0*e[9]))*(Z.casa?0:1);if(Z.casa&&modo!=='uscita')Z.acc=0;
 const gT=1+2.2*Math.pow(th,.85)-.5*th*clamp(su*3.2,-.35,1)-.25*th*G.ld+1.15*th*fu;Z.giri+=(gT*(1+.012*Math.sin(t*1.7)+.009*Math.sin(t*4.1))-Z.giri)*(1-Math.exp(-h/(fu>.3?.16:gT>Z.giri?.8:.5)));Z.car+=(clamp(th*(.62+clamp(su*2.8,-.35,.8)+.25*G.ld)+Math.max(0,th-(B.lt??th))*1.3-fu*.5,0,1.35)-Z.car)*(1-Math.exp(-h/.35));
 const g=Z.giri*1.08*(1+.03*0),c=Z.car,L=Z.acc*SNB.scoppi*(.24+.42*c+.08*(g-1))*(Z.den?.44:.47*Math.pow(Z.vic,.9)),q=sstep;va(A.sca.frequency,(Z.den?190+130*c+60*(g-1):620+2300*c+520*(g-1))*(.4+.6*Z.vic),.1);
 gira(M0[0],L*(1-q(1.5,2.2,g))*.95,g);gira(M0[1],L*q(1.35,2,g)*(1-q(2.7,3.4,g)),g/2.1);gira(M0[2],L*q(2.5,3.2,g)*.8,g/3.54);gira(M0[3],L*(FS.mo0?.62-.4*q(1.6,3,g):1.3),g);
 // l'elica che esce dall'acqua frulla aria e schiuma
 gira(EL,Z.vic*th*fu*.6*Z.acc*(Z.den?.7:1),.8+.35*g,.08);if(fu>.5&&th>.2&&t>(Z.tE||0)){Z.tE=t+2.4;via('remo',.3*Z.vic,0,{r:.7,lp:2200});via('lamento',.10,0,{r:.42,lp:500,dst:A.bar,d:1.2,fo:.4})}}
function avviamento(){const Z=stato;if(!AC)return;via('avvio',.55*Z.vic,0,{dst:A.bar,lp:3200});Z.acc=0;Z.tA=AC.currentTime+(FS.avvio?1.35:.1)}
function spegnimento(){if(stato.acc)via('spegne',.5*stato.vic,0,{dst:A.bar,lp:2600});stato.acc=0;stato.tA=0}

/* ── Onde vere: tre punti attorno allo scafo (sinistra, dritta, prua). Quando l'acqua ci sale contro, l'onda si sente da quel lato ── */
const PU=[{i:11,x:2.3,z:.2,s:1},{i:9,x:-2.3,z:.2,s:-1},{i:19,x:0,z:9.4,s:0}];for(const q of PU)Object.assign(q,{h:0,v:0,mn:0,su:0,fa:0,t:0});let tH=0,tF=2;
function onde(t){const Z=stato;if(Z.casa)return;const e=boat.matrixWorld.elements,dt=Z.dt;for(const q of PU){const h=waterAt(q.i)-(e[13]+(e[1]*q.x+e[9]*q.z)*.78),v=(h-q.h)/dt;q.h=h;if(Math.abs(v)>16){q.v=0;continue}q.v+=(v-q.v)*Math.min(1,dt*9);
  if(q.v>.22){if(!q.su){q.su=1;q.mn=h;q.fa=0}if(!q.fa&&h-q.mn>.26&&q.v>.55&&t>q.t){q.fa=1;arriva(q,clamp((q.v-.35)/2.9,0,1.25),t)}}else if(q.v<-.22&&q.su){q.su=0;if(q.fa&&q.s&&Math.random()<.35)via('remo',.10*Z.vic,q.s*lat*.7,{r:rnd(.95,.7),lp:1800,o:.3,fi:.15})}}
 if(B.hit>.07&&t>tH)prua(.5+.62*Math.min(1.3,B.hit),t);
 // creste che frangono: arrivano da sopravento, passano sottovento
 const cu=cur;if((tF-=dt*sstep(.16,.9,cu)*(.55+.9*Z.raf)*(1+Math.max(0,pV[10])*.25))<0){tF=rnd(4.6,1.3);frange()}}
function arriva(q,k,t){const Z=stato,p=q.s*lat*.75,co=(Z.den?.6:1)*Z.vic*(1.4-.4*Math.min(1,cur));if(!q.s){if(t>tH&&k>.12)prua(.12+.5*k,t);return}q.t=t+rnd(1.5,.75);
 if(k<.42||Math.random()<.25)via('remo',(.36+1.55*k)*co,p,{r:rnd(1.2,.82)-.25*k,lp:2600+5200*k});else via('onda',(.32+2.4*k*k+.7*k)*co,p,{r:rnd(1.16,.84)-.12*k,lp:Z.den?0:4200+8000*k,o:rnd(.25),fi:.08});
 if(k>.5)via('spruzzo',.30*k*co,p*1.1,{t:rnd(.3,.05),r:rnd(1.1,.7)});if(q.h>1.35&&k>.3)ponte(.35+.4*k,p,rnd(.7,.3))}
/* acqua in coperta: cade, scorre, esce dagli ombrinali */
function ponte(k,p,w){const Z=stato;via('secchio',.34*k*Z.vic,p,{t:w,r:rnd(1.12,.82)});if(Z.den)via('secchio',.17*k,p*.6,{t:w+.05,r:rnd(1.3,1),dst:A.den,hp:500,lp:5200,d:1.7,fo:.7});via('remo',.13*k*Z.vic,-p*.6,{t:w+rnd(2,1.1),r:rnd(.8,.6),lp:1900})}
/* la prua batte: colpo grave nello scafo, acqua ai lati, roba che salta */
function prua(k,t){const Z=stato,co=Z.den?.72:1;tH=t+(k>.5?1.05:.8);if(k>.2){const s=AC.createBufferSource(),g=canale((.16+1.15*k*k)*(.35+.65*Z.vic),A.bar);s.buffer=A.ton;s.playbackRate.value=rnd(1.2,.92)-.25*k;s.x=g;s.onended=finita;s.start(t)}
 const p=rnd(.45,-.45);via('onda',(.18+.85*k*k)*Z.vic*co,p,{r:rnd(1.1,.85)-.15*k,o:rnd(.35,.1),fi:.04,su:k>.6});if(k>.3)via('spruzzo',.3*k*Z.vic*co,-p,{t:.04,r:rnd(.95,.6)});
 if(k>.42)ponte(k,rnd(.6,-.6),rnd(.8,.38));if(k>.55){via(Z.den?'cassetto':'catena',(Z.den?.2:.12)*k,rnd(.7,-.7),{t:rnd(.16,.03),dst:Z.den?A.den:A.bar,r:rnd(1.1,.85)});via('lamento',.10*k*Z.vic,rnd(.5,-.5),{t:rnd(.4,.1),r:rnd(.62,.42),lp:900,dst:A.bar})}if(k>.8)via('ferro',.16*k*Z.vic,rnd(.6,-.6),{t:rnd(.3,.05),r:rnd(1,.7),dst:A.bar})}
function frange(){const Z=stato,c=camera.matrixWorld.elements,w=uWind.value,n=Math.hypot(w.x,w.z)||1,s=-(w.x*c[0]+w.z*c[2])/n,a=clamp(s+rnd(.5,-.5),-1,1),v=via('onda',(.14+.75*cur)*rnd(1.2,.4)*(Z.den?.7:1),a*.9||.1,{r:rnd(1.05,.72),lp:rnd(7000,1500)*(.5+.6*cur),fi:rnd(.6,.2),dst:A.mare});
 if(v&&v.x.pan)v.x.pan.linearRampToValueAtTime(clamp(-a*.5,-1,1),AC.currentTime+3)}

/* ── Rollio: legno e lamiera agli estremi, catene e bozzelli a meta' corsa, roba che scivola quando sbanda ── */
const RO={r:0,v:0,u:0,t:0,b:0,s:0};
function scricchiola(t){const Z=stato,r=boat.matrixWorld.elements[1],v=(r-RO.r)/Z.dt;RO.r=r;if(Math.abs(v)>4)return;const o=RO.v;RO.v+=(v-RO.v)*Math.min(1,Z.dt*8);if(Z.casa)return;
 if(o*RO.v<0){const a=Math.abs(r-RO.u);RO.u=r;if(a>.05&&t>RO.t){const k=clamp(a*2.1,0,1);RO.t=t+rnd(2.4,1);if(Math.random()<.45+.5*k){const p=rnd(.7,-.7);if(Z.den)via(Math.random()<.55?'legno':'cigolio',.09+.17*k,p,{dst:A.den,r:rnd(1.1,.68),lp:3600});else via('legno',(.05+.12*k)*Z.vic,p,{dst:A.bar,r:rnd(1,.65),lp:2400});if(Math.random()<.3+.4*k)via('lamento',(.02+.07*k)*(Z.den?1:Z.vic),-p,{t:rnd(.5),dst:A.bar,r:rnd(.75,.42),lp:Z.den?800:1300,fi:.12,fo:.4})}}}
 const w=Math.abs(RO.v);if(w>.11&&t>RO.b){RO.b=t+rnd(4.5,1.4)/(1+2*w);if(!Z.den||Math.random()<.3)via(Math.random()<.6?'catena':'ferro',(.03+.16*Math.min(.5,w))*Z.vic,rnd(.6,-.6),{r:rnd(1.15,.75),dst:A.eff,lp:7000})}
 if(Math.abs(r)>.25&&t>RO.s){RO.s=t+rnd(6,2.8);const p=-Math.sign(r)*lat*.6;if(Z.den)via('cassetto',.15+.3*Math.abs(r),p,{dst:A.den,r:rnd(1.1,.85)});else{via('cassa',.20*Z.vic,p,{r:rnd(1.1,.8)});via('catena',.12*Z.vic,p,{t:rnd(.3,.1)})}}}

/* ── Plancia: tergicristallo, ecoscandaglio, radio ── */
const PL={te:0,d:1,es:0,ec:0,ra:0,go:0,fa:0,oo:0,k:0};let evD=null;const pB=V3();
/* punto della barca (Vector3 o terna) -> pan e distanza */
const aBordo=p=>{if(!p)return ascolta(boat.position.x,boat.position.y+2,boat.position.z);Array.isArray(p)?pB.fromArray(p):pB.copy(p);pB.applyMatrix4(boat.matrixWorld);return ascolta(pB.x,pB.y,pB.z)};
function plancia(t){const Z=stato,pi=SKU.rain.value;if(!Z.den||!started)return;
 // l'orologio di bordo: si sente nelle pause del mare
 if(t>PL.oo-.09){PL.oo=t>PL.oo+.5?t+.1:PL.oo;aBordo(PZ.dato('lanO')?.c);via((PL.k^=1)?'tic':'tac',.085*rnd(1.08,.9)*clamp(1.4/oD,.35,1.2),oP*.8,{t:PL.oo-t,dst:A.den});PL.oo+=1}
 {const w=uTw.value,d=Math.cos(w.x)<0?-1:1;if(d!==PL.d){PL.d=d;if(t>PL.te&&t>PL.es){PL.te=t+.3;SU.tergi(d,1,clamp(w.z/3.3,.8,1.7))}}}
 if(pi>.05&&t>PL.go){PL.go=t+rnd(.5,.08)/(.3+pi);via('goccia',rnd(.07,.02),rnd(.8,-.8),{dst:A.den,r:rnd(1.8,.9)})}
 if(!Z.casa&&t>PL.ec){PL.ec=t+1.7;nota(1720,.03,.010,0,'sine',0,A.den);nota(1720,.05,.004,.16+.05*Math.sin(time*.07),'sine',0,A.den)}
 if(!Z.casa&&t>PL.ra){if(PL.ra)radio();PL.ra=t+(PL.ra?rnd(75,38):rnd(16,7))}}
/* una voce alla radio che non dice niente: vocali a caso con tre risonanze, passate in un altoparlante da poco. Ogni bollettino e' nuovo */
const VOC=[[730,1090,2440],[530,1840,2480],[400,1990,2550],[570,840,2410],[440,1020,2240]];
async function radio(sos){const O=window.OfflineAudioContext||window.webkitOfflineAudioContext;if(!O||!AC)return;try{const sr=16000,D=sos?4:rnd(6.5,3.4),c=new O(1,D*sr|0,Math.max(sr,8000)),o=c.createOscillator(),v=c.createGain(),m=c.createGain(),F=[0,1,2].map(i=>{const b=c.createBiquadFilter(),g=c.createGain();b.type='bandpass';b.Q.value=[6,9,10][i];g.gain.value=[1,.62,.3][i];v.connect(b).connect(g).connect(m);return b.frequency});
  o.type='sawtooth';v.gain.value=0;const f0=rnd(132,98),nb=c.createBuffer(1,D*sr|0,sr),nd=nb.getChannelData(0);for(let i=0;i<nd.length;i++)nd[i]=(Math.random()*2-1);const n=c.createBufferSource(),nh=c.createBiquadFilter(),ng=c.createGain(),nf=c.createGain();n.buffer=nb;nh.type='bandpass';nh.frequency.value=2500;nh.Q.value=.7;ng.gain.value=0;nf.gain.value=.05;n.connect(nh).connect(ng).connect(m);n.connect(nf).connect(m);n.start();
  let t=.16,p=0;const mot=[0,1,2].map(()=>Math.random()*5|0);while(t<D-.4){const S1=sos?3:1+Math.random()*3|0;for(let i=0;i<S1&&t<D-.35;i++){const d=rnd(.2,.1)*(i===S1-1?1.25:1),q=VOC[sos?mot[i]:Math.random()*5|0],a=rnd(1,.7),h=f0*(1.12-.18*(t/D))*(i===0?1.1:1)*rnd(1.06,.95);o.frequency.setTargetAtTime(h,t,.04);F.forEach((f,j)=>f.setTargetAtTime(q[j]*rnd(1.06,.94),t,.022));if(Math.random()<.6){ng.gain.setTargetAtTime(rnd(.5,.2),t-.05,.008);ng.gain.setTargetAtTime(0,t-.01,.012)}v.gain.setTargetAtTime(a,t,.014);v.gain.setTargetAtTime(.02,t+d*.72,.022);t+=d}t+=sos?.22:Math.random()<.22?rnd(.55,.3):rnd(.12,.04);if(++p>40)break}
  o.connect(v);o.start();const w=c.createWaveShaper(),h=c.createBiquadFilter(),l=c.createBiquadFilter();w.curve=Float32Array.from({length:257},(_,i)=>Math.tanh((i/128-1)*3.2));h.type='highpass';h.frequency.value=480;l.frequency.value=2700;m.connect(h).connect(w).connect(l).connect(c.destination);
  const b=await new Promise((ok,no)=>{c.oncomplete=e=>ok(e.renderedBuffer);c.startRendering()?.catch?.(no)});if(!AC||AC.state!=='running')return;const T=AC.currentTime+.05,s=AC.createBufferSource(),g=AC.createGain(),k=stato.den?.055:.018*stato.vic;s.buffer=b;g.gain.setValueAtTime(0,T);g.gain.setTargetAtTime(k*(sos?1.5:1),T+.02,.01);g.gain.setValueAtTime(k*(sos?1.5:1),T+D-.12);g.gain.linearRampToValueAtTime(0,T+D-.06);const x=s.connect(g).connect(panno(.45));x.connect(A.den);s.x=x;s.onended=finita;s.start(T);nota(1240,.09,k*.5,D+.05,'sine',0,A.den)}catch(e){}}

/* ── Roba di bordo che urta: il nome dice di che cosa e' fatta. Al massimo una decina di colpi al secondo, i piu' forti passano avanti ── */
const FATTA=[[/^(batac|campa|corda)$/,'campana'],[/^chiav/,'chiavi'],[/^(tazz|psocc)/,'coccio'],[/^(term|occh|lant|foto|frut|lum|vetr)/,'vetro'],[/^(gom|bat[PM]|boa|sal|zat|gall|stiv|pupo)/,'gomma'],[/^(cerata|giu|guan|ten\d|tenda|telo|muc|cima|strof|cusc|cappe|manich|tamN|aglio)/,'panno'],[/^(libr|matit|penne|calen|proie)/,'carta'],[/^(cas\d|cest|secl|sgab|qua|clin|icona|boom|binoc|busol|colt|mic|timo)/,'legno'],[/^(secc|bid|tan)/,'latta'],[/^(div|gas|est|boz|attr|gaffa|torci|fornel|rin|mot|fum|ven|scat|tam|rad|ant|dom|far|ter|sca|sti)/,'ferro']],fatta={};
const SB={t:0,g:5,u:{}};
function sbatte(n,f=.5,p){if(!AC||AC.state!=='running'||!started)return;f=clamp(+f||0,0,1);if(f<.03)return;n=String(n);const t=AC.currentTime,Z=stato;SB.g=Math.min(5,SB.g+(t-SB.t)*9);SB.t=t;if(t<(SB.u[n]||0)||SB.g<(f>.6?.2:1))return;SB.g--;SB.u[n]=t+rnd(.24,.13);
 const m=fatta[n]??=(FATTA.find(q=>q[0].test(n))||[0,'legno'])[1],q=PZ.dato(n),in_=!!q?.d||n==='vetro'&&!!Z.den,ins=in_===!!Z.den;aBordo(p||q?.c);
 // stesso ambiente: suono pieno; dall'altra parte della lamiera passa solo il grave
 const g=(.035+.40*Math.pow(f,1.35))*(ins?in_?clamp(2.2/oD,.4,1.15):lonta(9):Z.den?.45:.10*Z.vic),lp=ins?1800+9000*f:Z.den?900:700,dst=Z.den?in_?A.den:A.bar:A.eff,o={dst,lp},r=(a,b)=>rnd(a,b),P=oP;
 if(n==='vetro'){via('vetro',g*1.3,P,{...o,r:.8});via('vetro',g*.7,P,{...o,t:.05,r:1.25});via('vetro',g*.5,P,{...o,t:.12,r:1.05});via('legno',g*.9,P,{...o,r:1.1})}else if(m==='campana')via('campanella',g*.75,P,{dst,r:r(1.94,1.86),lp:ins?0:900});else if(m==='chiavi')via('catena',g*.55,P,{...o,r:r(2.3,1.8),hp:1500,lp:0,d:.5,fo:.2});else if(m==='coccio'){via('coccio',g*.7,P,{...o,r:r(1.12,.88)});if(f>.4)via('coccio',g*.35,P,{...o,t:r(.09,.05),r:r(1.2,.95)})}else if(m==='vetro'){via('vetro',g*.55,P,{...o,r:r(1.1,.8)});via('legno',g*.35,P,{...o,r:1.4})}
 else if(m==='gomma'){via('gomma',g*1.2,P,{...o,r:r(1.25,.8)});if(n[0]==='p')nota(r(1500,1200),.13,g*.12,.01,'triangle',900,dst)}else if(m==='panno')soffio(A.ro,t,'lowpass',900,260,.16,g*.5,P,dst);else if(m==='carta')soffio(A.wh,t,'bandpass',2600,1500,.09,g*.22,P,dst);
 else if(m==='legno'){via(f>.45&&/^(cas|cest|sgab)/.test(n)?'cassa':'legno',g*.8,P,{...o,r:r(1.35,.9)});if(f>.5)via('gomma',g*.6,P,{...o,r:1.6})}else if(m==='latta'){via('ferro',g*.45,P,{...o,r:r(.72,.55),lp:Math.min(lp,3200)});via('gomma',g*.7,P,{...o,r:1.9})}
 else{const gr=/^(div|gas|tam|mot)/.test(n);via('ferro',g*(gr?.9:.6),P,{...o,r:gr?r(.8,.6):r(1.35,.95)});if(gr&&f>.3)via('catena',g*.6,P,{...o,t:.05,r:r(1,.8)})}}
/* un pezzo cade in acqua: lo schiaffo, il corpo che affonda, gli spruzzi che ricadono */
let tTo=0;function cadeInMare(p,f=.5){if(!AC||AC.state!=='running'||!p||!started)return;const t=AC.currentTime;if(t<tTo)return;tTo=t+.07;f=clamp(+f||.5,.05,1);Array.isArray(p)?ascolta(...p):ascolta(p.x,p.y,p.z);const Z=stato,g=lonta(16)*(Z.den?.6:1),P=oP,w=Math.min(1,oD/340),l=aria();
 via('banchina',g*(.10+.5*f),P,{t:w,r:rnd(1.25,.95)-.3*f,lp:l,o:.05,d:rnd(1.9,1.3),fo:.6});via('secchio',g*(.08+.32*f),P,{t:w+.03,r:rnd(1.2,.9)-.15*f,lp:l});if(f>.3)via('corpo',g*.5*f,P,{t:w,r:1.5-.5*f,dst:A.eff});via('spruzzo',g*.3*f,P,{t:w+rnd(.7,.35),r:rnd(1,.7),lp:l});for(let i=0;i<3;i++)via('goccia',g*.14*f,P,{t:w+rnd(1.5,.5),r:rnd(1.2,.7)})}

/* ── Verricello, cavi in tiro, carico che gocciola: lo comanda G.verr={s:1 fila,2 in tiro,3 recupera; k:0..1 quanto e' salito; kg:carico; ten:0..1} ── */
const KB_=.78,RE={s:0,k:0,on:0,t:0,go:0,ca:0,ev:0,bo:0,ul:0};
function rete(t,h){const Z=stato,n=G.verr,v=Z.vic*(Z.den?.6:1);if(!n||modo!=='uscita'){RE.s=0;for(const l of VE)if(l.v)gira(l,0,1);return}
 // le fasi si leggono dallo stato; se il modulo della pesca le annuncia con G.di('rete'), comandano quelle
 if(!RE.ev&&n.s!==RE.s){if(n.s===1)fase('cala');else if(n.s===2)fase('fondo');else if(n.s===3)fase('tira');else fase('fine')}if(!RE.ev&&n.s===3&&n.k>=KB_&&RE.k<KB_)fase('bordo');RE.s=n.s;RE.k=n.k;
 const kg=(n.kg||0)/500,ten=n.s===2?n.ten||0:0,ca=n.s===3?(n.k<KB_?.45+.55*Math.min(1,kg*1.3):.75):.25,on=RE.on;
 gira(VE[0],on*v*(.10+.16*ca),1.25-.35*ca+(n.s===1?.3:0));gira(VE[1],on*v*(.05+.10*ca),(n.s===1?1.7:1.15-.3*ca)*(1+.05*Math.sin(t*2.3)));gira(VE[2],n.s===1?on*v*.06:0,1.3);
 // cavo teso: canta e geme, piu' acuto quando tira forte
 if((ten>.45||n.s===3&&n.k<KB_)&&t>RE.ca){const q=Math.max(ten,ca*.8);RE.ca=t+rnd(4,1.6)/(.5+q);via('lamento',(.03+.09*q)*v,rnd(.35,-.35),{r:.55+.45*q+rnd(.12),lp:1500+1500*q,fi:.15,fo:.35,d:rnd(1.6,.8),dst:A.bar});if(Math.random()<.4)via('legno',.12*q*v,0,{r:rnd(.9,.6),dst:A.bar})}
 // sacco sospeso: scroscia, poi gocciola
 if(n.s===3&&n.k>=KB_){RE.bo+=h;const q=Math.exp(-RE.bo*.55)*(.35+kg);if(t>RE.go){RE.go=t+rnd(.16,.03)/(.25+q);via('goccia',rnd(.16,.05)*v,rnd(.3,-.3),{r:rnd(1.4,.7)});if(Math.random()<.35*q)via('spruzzo',.10*v,rnd(.3,-.3),{r:rnd(1.5,1)})}}}
function fase(f){const v=stato.vic*(stato.den?.7:1);if(!AC)return;RE.k=0;
 if(f==='cala'){passi(3,.1);via('ferro',.3*v,.1,{t:.5,r:.8});via('catena',.3*v,0,{t:.55,r:.9});via('catena',.24*v,.2,{t:1.1,r:.8});via('secchio',.3*v,0,{t:1.5,r:.85});via('onda',.2*v,0,{t:1.45,r:1.1});via('ferro',.22*v,-.2,{t:2.2,r:.6})}
 else if(f==='fondo'){via('ferro',.3*v,0,{r:.7,dst:A.bar});via('lamento',.10*v,0,{t:.15,r:.5,lp:1100,dst:A.bar});via('catena',.16*v,0,{t:.3})}
 else if(f==='tira'){RE.bo=0;via('ferro',.24*v,0,{r:.85,dst:A.bar});via('catena',.2*v,0,{t:.2});passi(2,.5)}
 else if(f==='bordo'){RE.bo=0;via('onda',.3*v,0,{r:1.05,o:.3,fi:.05});via('secchio',.34*v,rnd(.3,-.3),{t:.1,r:.9});via('secchio',.22*v,rnd(.3,-.3),{t:1.2,r:1.1});via('lamento',.10*v,0,{t:.4,r:.45,lp:1000,dst:A.bar})}
 else if(f==='sacco')via('lamento',.08*v,0,{r:.6,lp:1300,dst:A.bar});
 else if(f==='fine'){via('ferro',.26*v,0,{r:.75});via('catena',.2*v,0,{t:.12})}}
const passi=(n,w=0,f='passo',g=.3)=>{for(let i=0;i<n;i++)via(f,g*rnd(1,.7)*stato.vic,rnd(.25,-.25),{t:w+i*rnd(.5,.42),r:rnd(1.12,.9)})};
function pescetto(p,f=.5){if(!AC)return;evP=AC.currentTime;if(evP<(RE.ul||0))return;RE.ul=evP+.035;ascolta(p.x,p.y,p.z);const g=(.08+.34*f)*lonta(7)*(stato.den?.6:1);via('schiaffo',g,oP,{r:rnd(1.3,.95)-.28*f,lp:3200+4500*f});if(f>.55&&Math.random()<.4)via('remo',g*.4,oP,{r:1.5,d:.4,fo:.2})}

/* ── Porto e costa ── */
const PO={ca:0,mo:0,ri:0,ba:0,dr:[],or:0,gr:0,fi:0,og:-1,f:0,nk:0};
/* distanza dalla terra e punto da cui torna l'eco; 0 se siamo in mare aperto senza costa */
function costa(){if(!G.on||!land.visible&&modo!=='uscita')return 0;const[X,Z]=toH(B.p.x,B.p.z);return clamp(shoreD(X,Z),25,2600)}
function eco(fam,g,o){const d=costa();if(!d||d>1500)return;const q=HB(0,-60);ascolta(q.x,10,q.z);const p=oP;for(let i=0;i<(mobile?1:3);i++){const w=2*d*(1+i*.38)/340+.05*i;via(fam,g*[.42,.27,.17][i]*clamp(260/(d+160),.12,1),clamp(p+[0,.6,-.6][i],-.9,.9),{...o,t:(o.t||0)+w,lp:[1300,900,650][i],fi:.06})}}
function gabbiano(){let g=null,n=0;for(const q of GU)if(q.st>0&&q.p.distanceTo(camera.position)<240&&Math.random()<1/++n)g=q;const k=stato.casa||modo==='uscita';if(!g&&!k)return;const nott=S.tod==='night'?.4:1;if(g)ascolta(g.p.x,g.p.y,g.p.z);else{oD=rnd(150,60);oP=rnd(.8,-.8)}
 const vi=oD<38;via(vi?'gabV':'gabL',(vi?.24:.30)*lonta(16)*nott*(stato.den?.6:1),oP,{r:rnd(1.1,.9),lp:aria(),d:Math.random()<.45?rnd(2.2,1):0,fo:.25});if(oD>45&&stato.casa)via('gabL',.05*nott,-oP,{t:rnd(.7,.3),r:rnd(1.05,.92),lp:1500})}
const ORE={day:11,sunset:19,dusk:20,night:22};
function campane(n,mezza){const q=HB(-22,-78,22);ascolta(q.x,q.y,q.z);const g=.34*lonta(34)*(stato.casa?1:.8);for(let i=0;i<n;i++){via('campana',g*rnd(1,.88),oP,{t:.1+i*2.35,lp:2300,su:1});if(stato.casa)via('campana',g*.22,-oP*.6,{t:.44+i*2.35,lp:900})}if(mezza)via('campanella',g*.8,oP,{t:.1+n*2.35,lp:2600})}
function vita(t,h){const Z=stato;if(Z.tA&&t>Z.tA){Z.tA=0;Z.acc=1}if(!Z.acc&&!Z.tA&&!Z.casa&&started)Z.acc=1;plancia(t);fischietto(t);
 // quanto e' vicino il paese: 1 all'ormeggio, 0 oltre mezzo miglio
 const pa=Z.casa?1:modo==='uscita'&&U?clamp(1-(U.dP-40)/420,0,1):0,no=S.tod==='night',se=S.tod==='sunset'||S.tod==='dusk';Z.paese=pa;const co=Z.den?.7:1;
 stendi(T0.risacca,.20*pa*pa*(.75+.25*Math.sin(t*.37)+.1*Math.sin(t*.93))*co,.95);stendi(T0.voci,pa>.5?(se?.055:no?.022:.034)*pa*(.8+.2*Math.sin(t*.21))*co:0,.98);stendi(T0.dri,pa>.3?.045*pa*Z.raf*co:0,1);
 if(!pa||!started)return;const at=(k,a,b)=>t>PO[k]?(PO[k]=t+(PO[k]?rnd(a,b):rnd(a,b)*.45),1):0,qui=(X,Z,y=3)=>{const q=HB(X,Z,y);ascolta(q.x,q.y,q.z)};
 if(Z.casa){
  // l'acqua contro la banchina e i parabordi che stringono
  if(at('ba',3.4,1.2)){qui(rnd(24,-24),-37,0);const k=rnd(1,.35);via(Math.random()<.5?'banchina':'remo',.17*k*lonta(20),oP,{r:rnd(1,.72),lp:2600+3000*k,o:rnd(.3),d:rnd(1.8,.9),fi:.12,fo:.5})}
  if(at('ri',9,4)){via('legno',.10,rnd(.4,-.4),{r:rnd(.8,.55),lp:1500});if(Math.random()<.6)via('lamento',.022,rnd(.5,-.5),{t:.2,r:rnd(.9,.6),lp:1700,fi:.2,fo:.4,d:1.2})}
  // drizze contro gli alberi delle vele, ognuna col suo ritmo
  if(!PO.dr.length)for(const g of gozzi)if(g.userData.k===.62)PO.dr.push({g,t:t+rnd(3),n:0,f:rnd(1.25,.85)});for(const d of PO.dr)if(t>d.t){if(d.n<1){d.n=1+Math.random()*4|0}d.n--;d.t=t+(d.n?rnd(.62,.4):rnd(7,2)/Z.raf);const q=d.g.position;qui(q.x,q.z,7);const g=.05*lonta(22)*rnd(1.1,.5);nota(2150*d.f,.32,g,0,'sine',0,A.eff);nota(3470*d.f,.17,g*.6,0,'sine',0,A.eff);nota(5320*d.f,.07,g*.35,0,'sine',0,A.eff)}
  if(at('ca',75,30)){qui(rnd(50,-50),-85);via('cane',.24*lonta(24)*(no?.6:1),oP,{lp:2400,r:rnd(1.05,.9)});via('cane',.03,-oP,{t:.4,lp:900})}
  if(at('mo',120,55)&&!no){const a=Math.random()<.5?1:-1,s=via('moto',.10,-.7*a,{lp:1700,r:rnd(1.1,.95)});if(s&&s.x.pan)s.x.pan.linearRampToValueAtTime(.7*a,t+8)}
  // grilli nei giardini, di notte
  if(no&&at('gr',2.6,1.1)){qui(rnd(60,-60),-95,8);const f=rnd(4450,4100),g=.03*lonta(40);for(let i=0;i<3;i++)nota(f,.05,g,i*.062,'sine',f*.985,A.eff)}
  if(se&&at('nk',60,25))via('riso',.05,rnd(.6,-.6),{lp:2000})}
 // le ore: al rientro suonano quelle giuste per la luce che c'e', poi una ogni quattro minuti con la mezza in mezzo
 if(pa>.2){PO.f+=h;if(PO.og!==S.tod){PO.og=S.tod;PO.or=ORE[S.tod]||12;PO.f=228}if(PO.f>240){PO.f=0;PO.m=0;campane((PO.or-1)%12+1);PO.or++}else if(PO.f>132&&!PO.m&&PO.f<200){PO.m=1;campane(0,1)}}}

/* naufraghi: il fischietto del salvagente, due o tre soffi col trillo della pallina. Arriva dalla parte giusta: si puo' andare a orecchio */
function fischietto(t){const q=U?.sos;if(modo!=='uscita'||!q||q.s!==1||U.fine||t<PO.fi)return;PO.fi=t+rnd(8,4.5);ascolta(q.x,1,q.z);if(oD>520)return;const g=.085*lonta(55)*(stato.den?.45:1),n=2+(Math.random()*2|0),w=oD/340;for(let i=0;i<n;i++){const d=i===n-1?rnd(.75,.5):rnd(.34,.24),s=AC.createOscillator(),m=AC.createOscillator(),k=AC.createGain(),a=canale(0,A.eff),p=panno(oP),T=t+w+i*.46;a.disconnect();s.frequency.value=rnd(2950,2800);m.frequency.value=rnd(46,38);k.gain.value=70;m.connect(k).connect(s.frequency);s.connect(a).connect(p).connect(A.eff);a.gain.setValueAtTime(0,T);a.gain.linearRampToValueAtTime(g,T+.03);a.gain.setValueAtTime(g*.9,T+d-.06);a.gain.linearRampToValueAtTime(0,T+d);s.x=p;s.onended=finita;m.x=k;m.onended=finita;for(const o of[s,m]){o.start(T);o.stop(T+d+.02)}}}
/* bestie del porto, quando le annuncia il paese: il gatto e i piccioni che si alzano */
function gatto(p){if(!AC||AC.state!=='running'||!p||t0G(12))return;ascolta(p.x,p.y,p.z);const t=AC.currentTime,g=.16*lonta(16),d=rnd(.75,.5),f=rnd(560,470),s=AC.createOscillator(),b=AC.createBiquadFilter(),a=AC.createGain(),q=panno(oP);if(g<.02)return;s.type='sawtooth';b.type='bandpass';b.Q.value=3;s.frequency.setValueAtTime(f*.85,t);s.frequency.linearRampToValueAtTime(f*1.25,t+d*.35);s.frequency.linearRampToValueAtTime(f*.8,t+d);b.frequency.setValueAtTime(700,t);b.frequency.linearRampToValueAtTime(1750,t+d*.4);b.frequency.linearRampToValueAtTime(800,t+d);a.gain.setValueAtTime(0,t);a.gain.linearRampToValueAtTime(g,t+.09);a.gain.setValueAtTime(g,t+d*.55);a.gain.linearRampToValueAtTime(0,t+d);s.connect(b).connect(a).connect(q).connect(A.eff);s.x=q;s.onended=finita;s.start(t);s.stop(t+d+.02)}
function cane(p){if(!AC||!p||!stato.paese)return;PO.ca=AC.currentTime+rnd(75,35);ascolta(p.x,p.y,p.z);via('cane',.27*lonta(22),oP,{lp:aria(),r:rnd(1.08,.95)})}
function motorino(p){if(!AC||!p||!stato.paese)return;PO.mo=AC.currentTime+rnd(120,60);ascolta(p.x,p.y,p.z);via('moto',.16*lonta(26),oP,{lp:aria(),r:rnd(1.12,.94)})}
/* il treno della costa: rombo che cresce e passa, coi colpi doppi sulle giunte dei binari */
function treno(p,sec=14){if(!AC||AC.state!=='running'||!A.ok||!p||!stato.paese)return;const t=AC.currentTime,D=clamp(+sec||14,5,30);ascolta(p.x,p.y,p.z);const g=.30*lonta(70),P=oP,s=AC.createBufferSource(),f=AC.createBiquadFilter(),a=AC.createGain(),q=panno(P);s.buffer=A.ro;s.loop=true;s.loopEnd=A.ro.giro;f.frequency.value=420;f.Q.value=.3;a.gain.setValueAtTime(0,t);a.gain.linearRampToValueAtTime(g,t+D*.35);a.gain.setValueAtTime(g,t+D*.6);a.gain.linearRampToValueAtTime(0,t+D);s.connect(f).connect(a).connect(q).connect(A.eff);s.x=q;s.onended=finita;s.start(t);s.stop(t+D+.05);
 const c=rnd(.66,.56);for(let w=.4,i=0;w<D-.6&&i<30;w+=c,i++){const k=Math.sin(w/D*Math.PI);for(const j of[0,.13])via('legno',g*1.3*k,P,{t:w+j,r:j?.62:.55,lp:900})}}
let tG0=-99;const t0G=n=>{const t=AC.currentTime;if(t-tG0<n)return 1;tG0=t;return 0};
function piccioni(p){if(!AC||AC.state!=='running'||!p||AC.currentTime<(PO.pi||0))return;PO.pi=AC.currentTime+2;ascolta(p.x,p.y,p.z);const g=.3*lonta(18);if(g>.02)for(let i=0;i<13;i++)soffio(A.wh,AC.currentTime+i*.075+rnd(.03),'bandpass',rnd(1500,900),rnd(700,500),.05,g*Math.exp(-i*.17),clamp(oP+rnd(.2,-.2),-1,1))}

/* ── Tuoni e tromba ── */
/* ogni tuono e' montato al momento: schiocco se e' vicino, poi due o tre rotolii presi a caso che attraversano il cielo */
function thunder(d){if(!AC)return;const c=camera.matrixWorld.elements,f=SKU.flash.value,p=clamp(f.x*c[0]+f.z*c[2],-1,1)*.7,w=Math.min(d/340,6.2),n=clamp(1550/d,.7,1.7),L=clamp(5.2e6/(d*d),420,12000),o={dst:A.met,su:1};
 if(d<1050){via('tuonoV',.95*n,p,{...o,t:w,r:rnd(1.12,.86),lp:L});via('tuonoL',.8*n,-p*.4,{...o,t:w+rnd(.5,.15),r:rnd(1.05,.75)});via('tuonoM',.5*n,p*.3+rnd(.5,-.5),{...o,t:w+rnd(3.6,2),r:rnd(1,.75),lp:1500,fi:.4})}
 else if(d<1750){via('tuonoM',.9*n,p,{...o,t:w,r:rnd(1.1,.8),lp:L,fi:.05});via('tuonoL',.8*n,rnd(.7,-.7),{...o,t:w+rnd(2.4,.8),r:rnd(1.1,.75)});if(Math.random()<.6)via('tuonoL',.55*n,rnd(.8,-.8),{...o,t:w+rnd(6.5,4),r:rnd(1.1,.75)})}
 else{let k=w;for(let i=0;i<2+Math.random()*2;i++){via('tuonoL',(.95-.2*i)*n*1.25,p*(1-i*.7)+rnd(.3,-.3),{...o,t:k,r:rnd(1.15,.72),lp:500,fi:.3});k+=rnd(3.4,1.4)}}
 if(d<1400)eco('tuonoL',.6*n,{dst:A.met,t:w+.4,r:rnd(1,.8)})}
function horn(){audioInit();if(!AC)return;AC.resume();if(AC.currentTime<(PL.fa||0))return;PL.fa=AC.currentTime+1.2;const Z=stato,g=.42*(Z.den?.8:.3+.7*Z.vic);if(FS.tromba){via('tromba',g,0,{r:.94,su:1});eco('tromba',g,{o:.6,r:.94});return}
 const t=AC.currentTime,a=AC.createGain(),f=AC.createBiquadFilter();f.frequency.value=900;a.gain.setValueAtTime(.0001,t);a.gain.exponentialRampToValueAtTime(g*.6,t+.1);a.gain.setValueAtTime(g*.6,t+2);a.gain.exponentialRampToValueAtTime(.0001,t+2.7);f.connect(a).connect(A.eff);for(const h of[250,314,375]){const o=AC.createOscillator();o.type='sawtooth';o.frequency.setValueAtTime(h*.97,t);o.frequency.linearRampToValueAtTime(h,t+.18);o.connect(f);o.start(t);o.stop(t+2.8)}}

/* ── Musica: scritta nota per nota mentre suona ──
   In porto un valzer lento (chitarra pizzicata; la sera la melodia passa a una fisarmonica lontana), in mare poche note lunghe che cambiano con l'ora e la tempesta, con lunghi silenzi. */
const mus={t:0,m:'',b:0,gi:0,riga:[],tr:0,bpm:86,chi:0,zitta:0,cr:[],ac:0,fr:0},NCH=[36,43,50,60,67,74],NFA=[60,64,68,72,76,79],NFB=[48,52,55];
const vicino=(l,m)=>l.reduce((a,b)=>Math.abs(b-m)<Math.abs(a-m)?b:a);
/* due ance della fisarmonica registrata sono crescenti: qui quanto togliere, in centesimi */
const STON={fa68:17,fa72:16};
function suona(n,b,m,T,g,{pan=0,dst=A.mus,lp=0,a=0,d=0,k=.12,ec=0}={}){const f=FS[n];if(!f)return null;const s=AC.createBufferSource(),v=AC.createGain(),r=Math.pow(2,(m-b-(STON[n]||0)/100)/12);let x=s;s.buffer=f.b;s.playbackRate.value=r;if(lp){const q=AC.createBiquadFilter();q.frequency.value=lp;q.Q.value=.3;x=x.connect(q)}x=x.connect(v);if(pan)x=x.connect(panno(pan));x.connect(dst);if(ec){const e=canale(ec,A.eco);v.connect(e);s.y=e}
 const D=f.d/r;if(a){v.gain.setValueAtTime(0,T);v.gain.linearRampToValueAtTime(g,T+a)}else v.gain.setValueAtTime(g,T);const fi=d&&d<D?T+d:T+D;if(d&&d<D)v.gain.setTargetAtTime(0,T+d,k);s.x=x;s.onended=finita;s.start(T,f.o,Math.min(f.d,d?(d+k*6)*r:f.d));return s}
const corda=(m,T,g,o)=>{const b=vicino(NCH,m);if(FS['ch'+b])suona('ch'+b,b,m,T,g*1.15,{lp:1500+5200*g*2,...o});else pizzico(m,T,g*.8,o)};
const ancia=(m,T,d,g,o)=>{const b=m<57?vicino(NFB,m):vicino(NFA,m),n=(m<57?'fb':'fa')+b;suona(n,b,m,T,g,{a:.035,d,k:.09,...o})};
/* corda pizzicata di riserva: un ritardo che si consuma */
const COR={};function pizzico(m,T,g,o={}){const b=vicino([43,55,67],m);if(!COR[b]){const sr=AC.sampleRate,n=sr*1.8|0,bu=AC.createBuffer(1,n,sr),d=bu.getChannelData(0),N=Math.round(sr/(440*Math.pow(2,(b-69)/12)));let l=0;for(let i=0;i<N;i++){l+=(Math.random()*2-1-l)*.45;d[i]=l}for(let i=N;i<n;i++)d[i]=(d[i-N]+d[i-N+1])*.4985;COR[b]=bu}
 const s=AC.createBufferSource(),v=canale(g,o.dst||A.mus);s.buffer=COR[b];s.playbackRate.value=Math.pow(2,(m-b)/12);s.connect(v);s.x=v;s.onended=finita;s.start(T)}
/* tappeto: due note calde preparate una volta sola, poi intonate */
const VE0={};async function pad(){const O=window.OfflineAudioContext||window.webkitOfflineAudioContext;if(!O)return;for(const m of[43,57])try{const sr=22050,D=12,c=new O(1,D*sr,sr),f=440*Math.pow(2,(m-69)/12),l=c.createBiquadFilter(),im=new Float32Array(15),re=new Float32Array(15);for(let i=1;i<15;i++)im[i]=Math.pow(i,-1.55)*(i%2?1:.72);const w=c.createPeriodicWave(re,im);l.frequency.value=1500;l.Q.value=.3;l.connect(c.destination);
  for(const[ce,a,v]of[[-8,.5,.11],[-3,.8,.17],[2,1,.07],[7,.6,.13],[1204,.13,.21]]){const o=c.createOscillator(),g=c.createGain(),q=c.createOscillator(),qg=c.createGain();o.setPeriodicWave(w);o.frequency.value=f;o.detune.value=ce;g.gain.value=a*.11;q.frequency.value=v;qg.gain.value=a*.045;q.connect(qg).connect(g.gain);o.connect(g).connect(l);o.start();q.start()}
  VE0[m]=await new Promise((ok,no)=>{c.oncomplete=e=>ok(e.renderedBuffer);c.startRendering()?.catch?.(no)})}catch(e){}}
function velo(m,T,su,te,giu,g,o={}){const b=m<51?43:57,bu=VE0[b];if(!bu)return null;const s=AC.createBufferSource(),v=canale(0,o.dst||A.mus),r=Math.pow(2,(m-b)/12);s.buffer=bu;s.playbackRate.value=r;s.connect(v);if(o.ec){s.y=canale(o.ec,A.eco);v.connect(s.y)}const mx=12/r-.3,to=su+te+giu,q=to>mx?mx/to:1;su*=q;te*=q;giu*=q;v.gain.setValueAtTime(0,T);v.gain.linearRampToValueAtTime(g,T+su);v.gain.setValueAtTime(g,T+su+te);v.gain.linearRampToValueAtTime(0,T+su+te+giu);s.x=v;s.onended=finita;s.start(T);s.stop(T+su+te+giu+.05);s.v=v;return s}
/* il tema: accordo, poi nota e durata in quarti */
const AC0={C:[48,55,60,64],Am:[45,57,60,64],F:[41,57,60,65],G:[43,55,59,62],G7:[43,53,59,65],Dm:[50,57,62,65],Em:[40,55,59,64],D7:[50,54,60,62]};
const leggi=s=>s.split('|').map(b=>{const[a,...n]=b.trim().split(' ');return{a,n:n.map(q=>q.split('.').map(Number))}});
const TEMA={A:leggi('C 67.2 64.1|Am 69.2 64.1|F 69.1 72.1 69.1|G 67.3|Dm 65.2 69.1|G7 71.1 69.1 67.1|C 64.2 67.1|G7 62.2 67.1'),Z:leggi('C 67.2 64.1|Am 69.2 72.1|F 74.1 72.1 69.1|G 67.2 71.1|Am 72.2 71.1|Dm 69.1 65.1 69.1|G7 67.1 65.1 62.1|C 60.3'),B:leggi('Am 76.2 74.1|Em 71.2 67.1|F 72.2 69.1|C 67.3|Dm 74.2 72.1|Am 69.2 64.1|D7 66.1 69.1 72.1|G7 71.2 67.1')};
function battuta(T){const M=mus,b=M.riga[M.b],q=60/M.bpm*(M.b%8===7?1.07:1),tr=M.tr,n=AC0[b.a],fr=M.b%8,for0=.55+.45*Math.sin((fr+1)/9*Math.PI),u=()=>rnd(.014,-.010),fis=M.chi===1&&FS.fa60,o={ec:.22};
 // accompagnamento: basso sul primo quarto, accordo appena sfiorato sugli altri due
 corda(n[0]+tr+(fr%4===2&&n[0]>44?-5:0),T+u(),.30*for0+.10,{...o,pan:-.12});for(const k of[1,2])if(Math.random()<.93)n.slice(1).forEach((m,i)=>corda(m+tr,T+q*(k+.02*k)+u()+i*rnd(.022,.012),(.10+.05*for0)*rnd(1.1,.8)*(k===2?.85:1),{pan:.1}));
 // melodia
 let w=0;const PO1={dst:A.eff,lp:2100,ec:.35};if(fis){const c=HB(18,-70,4);ascolta(c.x,c.y,c.z)}for(let i=0;i<b.n.length;i++){const[m,d]=b.n[i],a=T+q*w*1.01+u(),g=(.34+.12*for0)*rnd(1.06,.94);if(fis){const v=g*.30*S.mus*1.5;ancia(m+tr,a+.02,q*d*.93,v,{...PO1,pan:oP*.8+.12});if(Math.random()<.28&&d>1)ancia(m+tr-(b.a==='Am'||b.a==='Dm'?3:4),a+.03,q*d*.9,v*.5,{...PO1,pan:oP*.8+.12})}
  else{corda(m+tr,a,g,{...o,pan:.06});if(d>=2&&Math.random()<.34){const z=n[1+(Math.random()*3|0)]+tr;corda(z+(z<m+tr-14?12:0),a+q*(d-.5),g*.42,{...o,pan:.06})}else if(d===3&&Math.random()<.6)[1,2,3].forEach((k,j)=>corda(n[k]+12+tr,a+q*(1.5+j*.5),g*.34,{...o,pan:.14}))}w+=d}
 M.b++;return q*3}
function valzer(t){const M=mus;if(M.m!=='valzer'){M.m='valzer';M.t=t+(M.zitta?5:rnd(6,3.4));M.b=0;M.riga=[];M.zitta=0}if(t<M.t-1.1)return;if(M.t<t)M.t=t+.1;
 if(M.b>=M.riga.length){if(M.riga.length){M.t+=rnd(19,8);M.riga=[];M.b=0;return}const l=Math.random();M.riga=[...TEMA.A,...TEMA.Z,...(l<.62?[...TEMA.B,...TEMA.Z]:[])];M.b=0;M.gi++;M.tr=[0,-2,2,-3][Math.random()*4|0];M.bpm=rnd(92,83);const se=S.tod!=='day';M.chi=se&&M.gi%2===0?1:0}
 M.t+=battuta(M.t)}
/* il mare: accordi larghi, una nota alla volta */
const LARGO={sereno:[[48,55,62,64],[45,52,60,67],[41,53,60,64],[43,50,60,62]],sera:[[45,52,59,60],[41,48,57,64],[38,50,57,65],[40,47,55,62]],notte:[[40,47,54,59],[36,48,55,59],[45,52,59,60],[47,54,57,62]],buio:[[38,45,50,53],[38,46,50,57],[43,50,55,58],[45,50,52,57]]};
function mare(t){const M=mus;if(M.m!=='mare'){M.m='mare';M.t=Math.max(t+rnd(9,4),M.t);M.ac=0;M.fr=2+Math.random()*2|0}if(t<M.t-.5)return;if(M.t<t)M.t=t+.1;const cu=cur,l=LARGO[cu>.42?'buio':S.tod==='day'?'sereno':S.tod==='night'?'notte':'sera'];
 if(M.fr--<=0){M.fr=3+Math.random()*3|0;M.t+=rnd(42,18);return}
 M.ac=(M.ac+1+(Math.random()*2|0))%l.length;const c=l[M.ac],g=.20*(1+.7*cu);let w=0;c.forEach((m,i)=>{if(i&&Math.random()<.22)return;velo(m,M.t+w,rnd(3.6,2.2),rnd(3.4,1.4),rnd(5.5,3.6),g*(i?.62:.85)*rnd(1.1,.8),{ec:i>1?.25:0});w+=rnd(1.9,.6)});
 // ogni tanto la chitarra ricorda il tema del porto, piano, da lontano
 if(Math.random()<(cu>.42?.22:.42)){const s=cu>.42?[69,65,62,64]:[67,64,69,64,60].slice(0,3+Math.random()*3|0),q=rnd(1,.78),z=l===LARGO.sereno?0:l===LARGO.notte?-1:0;let e=M.t+rnd(3.4,1.6);s.forEach((m,i)=>{corda(m+z,e+rnd(.03),.17*rnd(1.1,.8),{ec:.6,lp:1700,pan:.18});e+=q*(i%2?1:2)*(i===s.length-2?1.2:1)})}
 M.t+=rnd(13,8.5)}
/* onda anomala: sale dal fondo fino al colpo, poi il vuoto; dopo un soccorso o all'ormeggio si scioglie in una cadenza */
function minaccia(R){if(!AC)return;const t=AC.currentTime,e=clamp(R.eta||6.5,3,10),M=mus;zitto(.5);M.m='minaccia';M.fin=t+e+7;M.R=R;[[26,.55],[33,.42],[38,.36],[39,.30],[45,.2]].forEach(([m,g],i)=>{const s=velo(m,t+i*.5,1,1,1,0);if(!s)return;const p=s.v.gain;p.cancelScheduledValues(0);p.setValueAtTime(.0001,t+i*.5);p.exponentialRampToValueAtTime(g*.9,t+e);p.setTargetAtTime(0,t+e+.15,.25);M.cr.push(s)});
 let w=.3;for(let i=0;i<24&&w<e;i++){const k=w/e,s=AC.createBufferSource(),v=canale(0,A.mus);s.buffer=A.ton;s.playbackRate.value=1.15;v.gain.value=.10+.5*k*k;s.connect(v);s.x=v;s.onended=finita;s.start(t+w);M.cr.push(s);w+=lerp(1.15,.42,k)}}
function zitto(k=.4){const t=AC.currentTime;for(const s of mus.cr){try{(s.v||s.x).gain.cancelScheduledValues(t);(s.v||s.x).gain.setTargetAtTime(0,t,k*.4);s.stop(t+k*3)}catch(e){}}mus.cr.length=0}
function sollievo(gr){if(!AC)return;const t=AC.currentTime+.5,M=mus,q=.62;M.m='sollievo';M.fin=t+(gr?9:7);M.t=0;[[[41,57,60,65,69],0],[[43,59,62,67,71],3],[[48,60,64,67,72],6]].forEach(([c,w],j)=>{const a=t+w*q*(j===2?1.05:1);c.forEach((m,i)=>corda(m,a+i*(j===2?.13:.09),(i?.26:.36),{ec:.35,pan:-.1+i*.06}));velo(c[0],a,.8,j===2?3:1.4,j===2?3.4:.8,.24,{});c.slice(1,4).forEach(m=>ancia(m,a+.05,q*(j===2?4.6:2.8),.085,{lp:2400,ec:.2,pan:.15}))})}
function musica(t){const M=mus;if(!started)return;if(S.mus<.01){if(M.cr.length)zitto();return}
 if(M.m==='minaccia'){if(M.R.hit||!M.R.on||t>M.fin){if(M.cr.length)zitto(.3);if(t>M.fin-1||!M.R.on){M.m='';M.t=t+rnd(14,8)}}return}
 if(M.m==='sollievo'){if(t<M.fin)return;M.m='';M.zitta=1;M.t=t+(stato.casa?2:rnd(16,8))}
 if(stato.casa)valzer(t);else if(stato.paese<.35||M.m==='mare')mare(t)}

/* ── Avvisi e gesti che gli altri moduli chiamano per nome ── */
const SU={ok(){avviso(.6,.6);nota(660,.22,.075);nota(990,.42,.075,.13);nota(1980,.3,.014,.13)},cassa(){avviso(.65,.7);[784,988,1175,1568].forEach((f,i)=>nota(f,.42,.05,i*.08,'triangle'))},
 allarme(){avviso(.6,1.3);for(let i=0;i<3;i++){nota(1240,.14,.045,i*.32,'square');nota(930,.14,.045,i*.32+.16,'square')}},
 sos(){avviso(.4,2.6);[1,1,1,3,3,3,1,1,1].reduce((w,k)=>{nota(820,.07*k,.07,w);return w+.07*k+.08},0);setTimeout(()=>radio(1),2300)},
 pesce(){const v=stato.vic*(stato.den?.6:1);if(!AC)return;via('secchio',.5*v,0,{r:.72,lp:3600});via('secchio',.35*v,.2,{t:.35,r:.85,lp:5000});if(!RE.ev)for(let i=0;i<(mobile?8:18);i++)via('schiaffo',rnd(.34,.10)*v,rnd(.5,-.5),{t:.15+Math.pow(Math.random(),1.6)*2.4,r:rnd(1.3,.7),lp:rnd(6500,2600)})},
 campana(){for(const j of[0,1])via('campanella',.34,.1,{t:j*1.25,r:1,su:1})},gabbiano,verricello(v){if(AC)RE.on=v?1:0},
 passo(k=1,g=.3){via(k===2?'passoF':'passo',g*stato.vic,0,{r:rnd(1.12,.9)})},
 /* tergicristallo: lato della corsa. Se lo chiama la plancia, il ritmo interno si ferma */
 tergi(d=1,mio=0,r=1){if(!AC)return;if(!mio)PL.es=AC.currentTime+4;via('tergi',.12*(.5+.5*Math.min(1,SKU.rain.value*3)),d*.3,{dst:A.den,r:r*rnd(1.05,.96)})},
 radio,sbatte,tonfo:cadeInMare,urto(k=1){if(!AC)return;const v=stato.vic,s=AC.createBufferSource(),g=canale(clamp(.35+.3*k,0,1.1),A.bar);s.buffer=A.ton;s.playbackRate.value=1.25;s.connect(g);s.x=g;s.onended=finita;s.start();via('ferro',.45*v,0,{r:.6,dst:A.bar});via('lamento',.34*v,rnd(.4,-.4),{t:.06,r:.55,lp:2600,dst:A.bar});via('cassa',.3*v,rnd(.4,-.4),{t:.12,r:.8});via('onda',.25*v,0,{t:.1})},
 avviso,volumi};

/* ── Eventi del gioco ── */
G.su('salpa',()=>{if(MZ.t==='ved')avviamento()});G.su('libero',()=>{if(AC&&!stato.acc)avviamento()});G.su('attracca',()=>{setTimeout(spegnimento,1500);if(AC)sollievo(1)});G.su('porto',()=>{stato.acc=0;stato.tA=0;PO.f=226;PO.og=S.tod;PO.or=ORE[S.tod]||12});
// lo schianto: due frangenti larghi ai lati, il colpo che cala di tono, la coda d'acqua che si ritira
function v2(g,p){via('onda',2.1*g,p,{r:.72,su:1});via('banchina',1.7*g,-p,{t:.05,r:.7,su:1});via('onda',1.2*g,-p*1.8,{t:.22,r:.9,su:1});via('corpo',1.1*g,0,{t:.04,r:.6,dst:A.bar,su:1});via('secchio',.9*g,p*1.6,{t:.6,r:.7,su:1})}
G.su('onda',R=>{minaccia(R)});G.su('colpo',(R,c,s=1)=>{if(!AC)return;const t=AC.currentTime,v=stato.vic,p=rnd(.4,-.4);tH=0;prua(.75+.45*s,t);v2(s*v*(stato.den?.8:1),p);ponte(1.3*s,p,.5);ponte(s,-p,1.1);via('cassetto',.35,.3,{t:.15,dst:A.den});via('cassa',.35*v,-.3,{t:.25});via('ferro',.3*v,.4,{t:.35})});
G.su('salvi',()=>{passi(6,.2,'passo',.34);sollievo()});G.su('pescetto',pescetto);G.su('dentro',v=>{evD=v?1:0});G.su('sbatte',sbatte);G.su('tonfo',cadeInMare);G.su('gatto',gatto);G.su('cane',cane);G.su('motorino',motorino);G.su('treno',treno);G.su('campane',(n=0)=>{if(AC&&stato.paese){PO.f=0;PO.m=0;campane(clamp(n|0,0,12),!n)}});G.su('piccioni',piccioni);G.su('salvataggio',()=>{passi(3,.1,'passo',.32);via('secchio',.3*stato.vic,rnd(.4,-.4),{r:1.1});via('goccia',.14*stato.vic,0,{t:.5})});G.su('rete',f=>{RE.ev=1;fase(f)});G.su('danno',x=>{if(AC&&x>2)via('lamento',.2*stato.vic,rnd(.4,-.4),{r:.5,lp:1500,dst:A.bar})});
/* cursori: nel pannello del mare libero e nella pausa */
for(const[i,k]of[['rVo','vol'],['pVo','vol'],['rMu','mus'],['pMu','mus']]){const e=$(i);if(e)e.oninput=()=>{S[k]=e.value/100;volumi();cursori();save()}}
function cursori(){for(const[i,k]of[['rVo','vol'],['pVo','vol'],['rMu','mus'],['pMu','mus']]){const e=$(i),o=$('o'+i);if(e)e.value=Math.round(S[k]*100);if(o)o.textContent=Math.round(S[k]*100)+'%'}}cursori();
const info=()=>{let v=0;for(let i=0;i<NV;i++)if(vF[i]>AC.currentTime)v++;return{pronte,voci:v,stato:{...stato},mus:mus.m}};
/* quello che serve a suono2.js (sott'acqua, canna, guai): strumenti di qui, e tre leve: occhio (camera da cui si ascolta), giri e scoppi del motore */
const SNB={occhio:null,giri:1,scoppi:1,passo:null,A,FS,FR,FAM,FETTE,RIS,RIT,chieste,striscia,canale,va,panno,finita,via,soffio,ascolta,dove:()=>[oP,oD],lonta,aria,eco,tappeto,stendi,gira,suona,corda,ancia,velo,zitto,avviso,passi,mus,stato,T0,M0,EL,VE,wv,avviamento,spegnimento};
return{audioInit,audioStep,burst,thunder,horn,nota,SU,SNB}})();
