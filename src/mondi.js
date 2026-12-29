/* ───────── I mondi: ognuno ha il suo porto, la sua costa, il suo cielo. Si sceglie all'avvio (PG.mondo nel salvataggio): cambiare mondo vuol dire ricaricare la pagina col viaggio in mezzo.
   Costa, moli e isole stanno in mondi_dati.json, che leggono anche i generatori dei porti (porto_crea.py): i tre conti (qui, nello shader del mare e in Python) devono dare lo stesso numero ───────── */
const MONDI_D=/*MONDI_DATI*/{};
const MONDI=[
 {id:'liguria',n:'Costa del Corvo',pa:'Mar Ligure',file:{},pal:{day:{amb:[.66,.80,.96],sun:[3.25,2.84,2.28],fog:[.40,.49,.57],zen:[.24,.43,.74],water:[.012,.054,.086],el:.54,exp:1.10}}},
 {id:'nord',n:'Skarvøy',pa:'Mare di Norvegia',file:{porto:'porto_nord.json',punti:'vita_punti_nord.json',riva:'riva_nord.json'},pal:{}},
 {id:'tropici',n:'Baia Coralina',ora:'day',pa:'Mar dei Caraibi',file:{porto:'porto_tropici.json',punti:'vita_punti_tropici.json',riva:'riva_tropici.json',leg:'porto_tropici_l.json',mc:'mat_tropici_c.webp',mn:'mat_tropici_n.webp',ac:'alb_tropici_c.webp',an:'alb_tropici_n.webp'},
  pal:{day:{amb:[.62,.78,.98],sun:[3.05,2.80,2.34],fog:[.44,.60,.74],zen:[.115,.31,.74],water:[.006,.050,.115],el:.86,exp:.98},
   dusk:{amb:[.090,.124,.200],sun:[.84,.36,.24],fog:[.074,.088,.134],zen:[.060,.110,.250],water:[.010,.052,.068],el:.040},
   night:{amb:[.0120,.0190,.0330],sun:[.066,.086,.122],fog:[.0080,.0126,.0212],zen:[.0084,.0165,.0370],water:[.007,.044,.066]},
   sunset:{amb:[.190,.195,.345],sun:[4.5,1.95,.80],fog:[.40,.205,.225],zen:[.13,.18,.45],water:[.012,.052,.085]}},
  lab:[['Forte San Telmo',-148,-14,'right'],['Spiaggia Bianca',178,-46,'left'],['Palafitte',142,-8,'left'],['Mulino',118,-128,'left'],['Villa',-44,-158,'right'],['Cayo Pellicano',146,228,'left'],['Cayo Solitario',-128,212,'right'],['I Funghi',-238,92,'right']]}];
const RIP=/^corvo:(\d)/.exec(window.name||''),MO=(()=>{let k=cfg.mondo;if(k===undefined&&RIP)k=+RIP[1];if(k===undefined)try{k=JSON.parse(localStorage[GK]).mondo}catch(e){}return MONDI[k|0]?k|0:0})(),MND=MONDI[MO];Object.assign(MND,MONDI_D[MND.id]);
/* costa: z del filo dell'acqua lungo la banchina, in coordinate del porto */
const coastZ=(()=>{const c=MND.coast;return x=>{const a=Math.abs(x),s=(p,q)=>{const t=Math.min(1,Math.max(0,(a-p)/(q-p)));return t*t*(3-2*t)};let r=0,z=c.b;for(const[k,f,p]of c.sin)r+=k*Math.sin(x*f+p);z+=s(...c.s)*r;for(const[k,o,w]of c.g)z+=k*Math.exp(-(((x-o)/w)**2));return z+c.t[0]*s(c.t[1],c.t[2])}})();
const coastGL=(()=>{const c=MND.coast,f=v=>{const s=String(v);return/[.e]/.test(s)?s:s+'.'};return`float coastZ(float x){float a=abs(x);return ${f(c.b)}+smoothstep(${f(c.s[0])},${f(c.s[1])},a)*(${c.sin.map(([k,w,p])=>`${f(k)}*sin(x*${f(w)}+${f(p)})`).join('+')})${c.g.map(([k,o,w])=>`+${f(k)}*exp(-pow(abs(x-(${f(o)}))/${f(w)},2.))`).join('')}+(${f(c.t[0])})*smoothstep(${f(c.t[1])},${f(c.t[2])},a);}`})();
/* Skarvøy: foglio dei materiali, alberi, carta dei monti, nomi per la carta nautica e luce suoi (sta qui in fondo per non incrociarsi con gli altri mondi) */
Object.assign(MONDI[1],{file:{porto:'porto_nord.json',punti:'vita_punti_nord.json',riva:'riva_nord.json',mc:'mat_nord_c.webp',mn:'mat_nord_n.webp',ac:'alb_nord_c.webp',an:'alb_nord_n.webp',monti:'monti_nord.webp',leg:'porto_nord_l.json'},
  lab:[['Skarvøy',-6,-96],['Chiesa',10,-140],['Ponte',174,20,'left'],['Rorbuer',-117,-58]],
  /* sole basso e radente, cielo freddo e limpido, mare blu-nero; tramonto rosa e viola */
  pal:{day:{amb:[.50,.66,.88],sun:[2.85,2.30,1.74],fog:[.36,.46,.57],zen:[.22,.38,.66],water:[.010,.044,.052],el:.235,exp:1.0,env:1},dusk:{amb:[.080,.120,.215],sun:[.70,.34,.30],fog:[.066,.090,.150],zen:[.052,.105,.270],water:[.007,.028,.042],el:.030,exp:2.6,env:1},
   night:{amb:[.0112,.0186,.0335],sun:[.056,.076,.114],fog:[.0074,.0122,.0216],zen:[.0086,.0176,.0390],water:[.007,.029,.040],el:.42,exp:8.2,env:1},sunset:{amb:[.185,.220,.400],sun:[4.2,1.75,1.02],fog:[.35,.245,.325],zen:[.13,.20,.50],water:[.009,.036,.052],el:.060,exp:.98,env:1}}});
/* campi coltivati sui pendii (Costa del Corvo: fasce coi muretti a secco, viti e ulivi; Baia Coralina: canna da zucchero e banani): [x, z, mezza larghezza, mezza profondita'] nel riferimento del porto.
   Lo stesso conto serve agli alberi, che li' si diradano (boschi.js), e allo shader del terreno (porto.js) */
MONDI[0].campi=[[235,-135,62,34],[420,-165,80,36],[-255,-155,60,34],[-415,-165,75,34],[115,-205,55,30],[640,-215,90,40],[-640,-190,90,38]];
MONDI[2].campi=[[-230,-190,75,40],[195,-215,70,40],[60,-285,60,36],[380,-260,70,42],[-430,-300,80,45]];
const campo=(x,z)=>{let m=0;for(const[a,b,c,d]of MND.campi||[])m=Math.max(m,sstep(1.06,.90,Math.hypot((x-a)/c,(z-b)/d)+.16*Math.sin(x*.061+z*.02)*Math.cos(z*.053)));return m};
const campoGL=(()=>{const l=MND.campi||[[0,9e5,1,1]];return`float campo(vec2 p){const vec4 F[${l.length}]=vec4[](${l.map(q=>`vec4(${q.map(v=>v.toFixed(1)).join()})`).join()});float m=0.,o=.16*sin(p.x*.061+p.y*.02)*cos(p.y*.053);for(int i=0;i<${l.length};i++)m=max(m,smoothstep(1.06,.90,length((p-F[i].xy)/F[i].zw)+o));return m;}`})();
/* immagine d'apertura della mappa scelta; cambiaMappa ricarica la pagina e torna dritta alla base */
if(MO){const e=document.getElementById('poster');if(e)e.src=['','poster_nord.jpg','poster_tropici.jpg'][MO]}
const MAPPE=[{n:'Costa del Corvo',b:'Base del Corvo',d:'Riviera. Scogliere, mare fondo, onde lunghe da ponente.',f:1},{n:'Skarvøy',b:'Base di Skarvøy',d:'Norvegia. Neve e aurora. Acqua a quattro gradi: il freddo corre di più.',f:1.28},{n:'Baia Coralina',b:'Base di Baia Coralina',d:'Caraibi. Acqua tiepida, si resiste più a lungo. Il vento è quello dell\'uragano.',f:.68}];   // f: quanto in fretta si raffredda chi e' in acqua
const cambiaMappa=k=>{window.name='corvo:'+k+':base';location.reload()};
