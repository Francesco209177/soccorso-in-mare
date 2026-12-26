/* ───────── I mondi: ognuno ha il suo porto, la sua costa, il suo cielo. Si sceglie all'avvio (PG.mondo nel salvataggio): cambiare mondo vuol dire ricaricare la pagina col viaggio in mezzo.
   Costa, moli e isole stanno in mondi_dati.json, che leggono anche i generatori dei porti (porto_crea.py): i tre conti (qui, nello shader del mare e in Python) devono dare lo stesso numero ───────── */
const MONDI_D=/*MONDI_DATI*/{};
const MONDI=[
 {id:'liguria',n:'Costa del Corvo',pa:'Mar Ligure',file:{},pal:{}},
 {id:'nord',n:'Skarvøy',pa:'Mare di Norvegia',file:{porto:'porto_nord.json',punti:'vita_punti_nord.json',riva:'riva_nord.json'},pal:{}},
 {id:'tropici',n:'Baia Coralina',ora:'day',pa:'Mar dei Caraibi',file:{porto:'porto_tropici.json',punti:'vita_punti_tropici.json',riva:'riva_tropici.json',leg:'porto_tropici_l.json',mc:'mat_tropici_c.webp',mn:'mat_tropici_n.webp',ac:'alb_tropici_c.webp',an:'alb_tropici_n.webp'},
  pal:{day:{amb:[.62,.78,.98],sun:[3.05,2.80,2.34],fog:[.44,.60,.74],zen:[.115,.31,.74],water:[.006,.050,.115],el:.86,exp:.98},
   dusk:{amb:[.20,.27,.33],sun:[1.7,1.05,.66],fog:[.140,.170,.182],zen:[.17,.28,.40],water:[.016,.062,.070],el:.16},
   night:{amb:[.017,.026,.045],sun:[.088,.114,.158],fog:[.0078,.0128,.0225],zen:[.0055,.0115,.0285],water:[.006,.040,.060]},
   sunset:{amb:[.27,.20,.34],sun:[4.6,1.92,.78],fog:[.46,.205,.225],zen:[.145,.165,.42],water:[.012,.052,.085]}},
  lab:[['Forte San Telmo',-148,-14,'right'],['Spiaggia Bianca',178,-46,'left'],['Palafitte',142,-8,'left'],['Mulino',118,-128,'left'],['Villa',-44,-158,'right'],['Cayo Pellicano',146,228,'left'],['Cayo Solitario',-128,212,'right'],['I Funghi',-238,92,'right']]}];
const RIP=/^corvo:(\d)/.exec(window.name||''),MO=(()=>{let k=cfg.mondo;if(k===undefined&&RIP)k=+RIP[1];if(k===undefined)try{k=JSON.parse(localStorage[GK]).mondo}catch(e){}return MONDI[k|0]?k|0:0})(),MND=MONDI[MO];Object.assign(MND,MONDI_D[MND.id]);
/* costa: z del filo dell'acqua lungo la banchina, in coordinate del porto */
const coastZ=(()=>{const c=MND.coast;return x=>{const a=Math.abs(x),s=(p,q)=>{const t=Math.min(1,Math.max(0,(a-p)/(q-p)));return t*t*(3-2*t)};let r=0,z=c.b;for(const[k,f,p]of c.sin)r+=k*Math.sin(x*f+p);z+=s(...c.s)*r;for(const[k,o,w]of c.g)z+=k*Math.exp(-(((x-o)/w)**2));return z+c.t[0]*s(c.t[1],c.t[2])}})();
const coastGL=(()=>{const c=MND.coast,f=v=>{const s=String(v);return/[.e]/.test(s)?s:s+'.'};return`float coastZ(float x){float a=abs(x);return ${f(c.b)}+smoothstep(${f(c.s[0])},${f(c.s[1])},a)*(${c.sin.map(([k,w,p])=>`${f(k)}*sin(x*${f(w)}+${f(p)})`).join('+')})${c.g.map(([k,o,w])=>`+${f(k)}*exp(-pow(abs(x-(${f(o)}))/${f(w)},2.))`).join('')}+(${f(c.t[0])})*smoothstep(${f(c.t[1])},${f(c.t[2])},a);}`})();
/* Skarvøy: foglio dei materiali, alberi, carta dei monti, nomi per la carta nautica e luce suoi (sta qui in fondo per non incrociarsi con gli altri mondi) */
Object.assign(MONDI[1],{file:{porto:'porto_nord.json',punti:'vita_punti_nord.json',riva:'riva_nord.json',mc:'mat_nord_c.webp',mn:'mat_nord_n.webp',ac:'alb_nord_c.webp',an:'alb_nord_n.webp',monti:'monti_nord.webp',leg:'porto_nord_l.json'},
  lab:[['Skarvøy',-6,-96],['Chiesa',10,-140],['Ponte',174,20,'left'],['Rorbuer',-117,-58]],
  /* sole basso e radente, cielo freddo e limpido, mare blu-nero; tramonto rosa e viola */
  pal:{day:{amb:[.50,.66,.88],sun:[2.85,2.30,1.74],fog:[.36,.46,.57],zen:[.22,.38,.66],water:[.010,.044,.052],el:.235,exp:1.0,env:1},dusk:{amb:[.19,.26,.40],sun:[1.5,.90,.80],fog:[.135,.165,.225],zen:[.17,.26,.48],water:[.009,.036,.046],el:.075,exp:1.9,env:1},
   night:{amb:[.017,.027,.045],sun:[.080,.105,.15],fog:[.0085,.0145,.024],zen:[.008,.017,.036],water:[.007,.030,.038],el:.42,exp:8.2,env:1},sunset:{amb:[.25,.24,.40],sun:[4.3,1.72,1.02],fog:[.40,.26,.33],zen:[.13,.20,.50],water:[.009,.036,.052],el:.060,exp:.98,env:1}}});
/* immagine d'apertura della mappa scelta; cambiaMappa ricarica la pagina e torna dritta alla base */
if(MO){const e=document.getElementById('poster');if(e)e.src=['','poster_nord.jpg','poster_tropici.jpg'][MO]}
const MAPPE=[{n:'Costa del Corvo',b:'Base del Corvo',d:'Riviera. Scogliere, mare fondo, onde lunghe da ponente.',f:1},{n:'Skarvøy',b:'Base di Skarvøy',d:'Norvegia. Neve e aurora. Acqua a quattro gradi: il freddo corre di più.',f:1.28},{n:'Baia Coralina',b:'Base di Baia Coralina',d:'Caraibi. Acqua tiepida, si resiste più a lungo. Il vento è quello dell\'uragano.',f:.68}];   // f: quanto in fretta si raffredda chi e' in acqua
const cambiaMappa=k=>{window.name='corvo:'+k+':base';location.reload()};
