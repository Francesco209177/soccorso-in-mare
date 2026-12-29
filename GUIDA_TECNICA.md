# Guida tecnica

> Aggiornata alla versione 3. Le parti nate per il soccorso stanno nelle sezioni 5 bis (mezzi), 5 ter (base) e 5 quater (persone vere, chiamate composte, officina, ritorno, voci, nebbia, mappe).

Per chi scrive il codice. La base è un gioco 3D in una sola pagina web (WebGL2, three.js r170, nessun framework) ricavato da un gioco di pesca già pubblicato e molto rifinito. Tolta la pesca, resta quello che costa di più rifare: mare, cielo, tempeste, un porto intero, navi che galleggiano, persone animate, suono. Tutto quello che c'è scritto qui è stato provato sulla base così com'è.

## 1. Cosa c'è nella cartella

| Cartella o file | Cosa contiene |
|---|---|
| `src/` | i sorgenti: il motore (`index.src.html`) e i moduli. È qui che si lavora |
| `index.html` | la pagina costruita da `src/build.py`. Non si modifica a mano |
| `*.json`, `*.webp`, `gente/`, `suoni/` | dati pesanti: si scaricano con `strumenti/prendi_dati.py` |
| `librerie/` | three.js r170 e i caratteri Barlow, in locale: la pagina non chiama nessun servizio esterno |
| `strumenti/` | prove automatiche, fotografie, controllo dei nomi, preparazione del sito |
| `riferimento/` | moduli del gioco di pesca **non montati**: esempi pronti da cui prendere idee e pezzi (vedi `riferimento/LEGGIMI.md`) |
| `pipeline/` | i programmi Python e Blender con cui sono stati fatti modelli, persone, porti, stanze e suoni |

Si parte così:

```bash
python3 strumenti/prendi_dati.py          # le tre mappe, circa 56 MB, pochi secondi
python3 src/build.py                      # scrive index.html
(cd strumenti && npm install)             # solo la prima volta, per il controllo dei nomi
bash strumenti/controlla.sh               # costruisce, controlla sintassi e nomi
node strumenti/partita.cjs                # una partita intera da sola, circa mezzo minuto: deve finire con TUTTO BENE
python3 -m http.server 8000               # per giocarci in un browser vero: http://localhost:8000
```

## 2. Come è fatto il codice

- `src/build.py` incolla CSS, HTML e moduli dentro `index.src.html`, nei segnaposto `/*MONDI*/`, `/*GIOCOCSS*/`, `<!--GIOCO-->`, `/*GIOCO*/`. **Tutti i moduli finiscono nello stesso `<script type="module">`**: niente `import`/`export` fra loro, niente nomi doppi a livello alto (chiudi i moduli nuovi in una funzione che restituisce solo l'interfaccia, come `CORPI`, `PIC`, `FLOTTA`). Un modulo nuovo va aggiunto alla lista `MODULI`.
- L'ordine conta solo per il codice che gira al caricamento; dentro le funzioni si può usare tutto.
- Lo stile è compatto, con nomi e commenti in italiano. Il codice nuovo può essere più arioso (vedi `gioco.js` e `corpi.js`), basta che resti coerente.

### I moduli montati

| File | Cosa fa |
|---|---|
| `index.src.html` | motore: renderer, mare FFT, cielo, scafo grande, scia, superficie, onde vive, pioggia, spruzzi, fulmini, resa finale, fisica della barca, telecamere, meteo, comandi, ciclo principale, regolatore di qualità |
| `mondi.js`, `mondi_dati.json` | i tre mondi (Liguria, Nord, Tropici): costa, moli, isole, colori del cielo |
| `barca.js` | tutto ciò che a bordo si muove col mare, pezzi strappati dalle onde che poi galleggiano, acqua in coperta |
| `porto.js`, `tropici.js`, `vita.js`, `pescatori.js`, `flotta.js` | porto e paese, luci, gabbiani, gente, traffico di barche |
| `corpi.js` | **nuovo**: galleggiamento vero per quanti oggetti si vuole |
| `persone.js`, `umano.js`, `braccia.js` | persone con scheletro e cinematica inversa; versione realistica da vicino; braccia in prima persona |
| `naufraghi.js` | zattera con tre naufraghi, segnali, lancio della cima, recupero dalla scaletta, coperte e tazze calde |
| `plancia.js` | interno della plancia, timoniere, radar, ecoscandaglio, carta, strumenti vivi |
| `suono.js` | motore audio: mare, vento, pioggia, motori, porto, avvisi, musica leggera |
| `pezzi.js` | attrezzi per i modelli fatti in Blender: maglie compresse, materiale unico a tavolozza, cavi e tubi che si piegano |
| `quadri.js` | `QUADRI`: disegna al volo i fogli delle etichette (quadranti, tasti, targhe, insegne, bollettini) dall'elenco scritto nei modelli |
| `mezzi.js` | `MEZ`: carica i mezzi nuovi, vernici, vetri con le gocce, scritte e stemmi, schermi vivi, bandiere, oggetti appesi che dondolano, attrezzi addosso alle persone |
| `vedetta.js` | `VED`: la motovedetta autoraddrizzante «Procella», equipaggio, plancia, capovolgimento |
| `base.js` | `PIAZ`: la base operativa in tutte e tre le mappe (piazzale, hangar, sede, torre, pontile), urti, luci, radar, bandiere, schermi, personale |
| `piedi.js` | `PIEDI`: girare la base a piedi in prima persona, parlare, salire in torre e sui mezzi |
| `andatura.js` | `ANDA`: cammino e corsa calcolati, col piede d'appoggio che resta dove tocca terra |
| `leggeri.js` | `LEG`: gommone «Sterna» e moto d'acqua «Guizzo», con la fisica della barca e i loro numeri |
| `sbarco.js` | `SBARCO`: il rientro che si vede, con barellieri, coperte e il gruppo che sale fino all'ambulanza |
| `indizi.js` | gli oggetti che il mare restituisce prima delle persone e che stringono la zona da battere |
| `storie.js` | `STORIE`: i relitti delle chiamate nuove (kayak rovesciato, barca in fiamme, peschereccio che affonda) |
| `scuola.js` | l'esercitazione guidata, un passo alla volta |
| `turno.js` | `TURNO`: turno di guardia, allarme in base e corsa al mezzo |
| `gradi.js` | `GRADI`: gradi, encomi, albo dei soccorsi e base che cresce |
| `lobby.js`, `lobby.css` | `LOB`: la lobby, con la squadra in 3D davanti al mezzo scelto e le schede Gioca, Mezzi, Squadra, Carriera, Opzioni |
| `vere.js` | `VERE`: le persone vere. Corpo, volti, capelli e abiti (`vp_*`), pelle, occhi, ciglia, espressioni, stoffa bagnata, freddo, vento nei capelli |
| `figure.js` | `FIG`: chi è chi. Ruoli già vestiti, naufraghi coi loro abiti, equipaggiamento (`equipaggio_u.json`, `equipaggio_d.json`: giubbotti, gilet, caschi, cinture), soccorritore di chi gioca |
| `boschi.js` | mescola gli alberi del porto a chiazze, apre i campi coltivati e semina le piante che mancano |
| `chiamate.js` | `CHIAMATE`: compone ogni chiamata (ora, nebbia, persone, nomi, imprevisti) e fa succedere gli imprevisti in mare |
| `carriera.js` | `OFFICINA`: punti di ogni uscita e lavori sui mezzi, con i loro effetti |
| `ritorno.js` | `RITORNO`: la condizione di chi è a bordo, i colpi, le cure |
| `voci.js` | `VOCI`: la radio che parla (`voci.bin`, `voci.json`) |
| `scaletta.js` | `SCA`: la scaletta di recupero della motovedetta, una catena di undici pioli che cade, si srotola e segue lo scafo e l'acqua |
| `soccorso.js` | `DIS` le persone in acqua, `VER` il verricello e il soccorritore |
| `elicottero.js` | `ELI`: volo, rotori, vento delle pale, faro, piloti, operatore al portellone |
| `recupero.js` | `REC`: recupero dal fianco della motovedetta (cima, scaletta, marinaio in acqua, coperta, accompagnamento alla panca) |
| `suono_mezzi.js` | rotore da fuori e da dentro, turbine, acqua sotto le pale, verricello |
| `gioco.js` | la partita: base, scelta di chiamata, mezzo e mare, ricerca, avvisi, radio, carta, esito, HUD, gamepad |
| `prova.js` | il pannello dei comandi della pagina `/prova/` (tasto F2) |

`barchetta.js` ora sta in `riferimento/`: esempio di secondo mezzo guidabile piccolo.

File della base di partenza ritoccati per il soccorso (da ricordare se si confronta con il gioco di pesca): `andatura.js` (corsa in salita, accelerazioni), `vita.js` e `persone.js` (due livelli per pezzo, persone che corrono), `suono.js` (al chiuso il mare e il vento arrivano attutiti: `G.chiuso`), `index.src.html` (il bagliore scarta i valori impossibili, vedi la trappola 9).

## 3. Il fotogramma

`frame(dt)` in fondo a `index.src.html`, in quest'ordine:

1. se c'è `G.sott(dt,sync,muto)` prende il posto di tutto (serviva per il mondo sott'acqua);
2. tasti, poi `weather(dt)`, `stepOcean(dt)`, `physics(dt)` (la barca), **`G.step(dt)`** (la regola della scena in corso);
3. onde vive `OV.passo`, scia `stepWake`, poi tutte le funzioni in **`G.ogni`**;
4. spruzzi, fulmini, `camStep(dt)` (o **`G.cam(dt)`** se c'è), lettura delle sonde dell'acqua, cielo;
5. disegno: `present()`, oppure `G.altra(dt)` se una scena 3D separata prende il posto del mare (una stanza, un hangar: esempi in `riferimento/bottega.js`, `lobby.js`);
6. suono e cruscotto.

### Lo stato

- `S` comandi e meteo: `storm` 0..1, `rain` 0..1, `tod` `'day'|'dusk'|'night'|'sunset'`, `thr` motore -.5..1, `rud` timone -1..1, `cam`, `lights`, `vol`, `mus`, `res`.
- `cur` intensità vera della tempesta (insegue `S.storm` con calma), `time` e `uT`, `nkS` luce del giorno (.9 giorno, .075 notte), `windD`/`windA` direzione del vento, `uWind.value` vento in m/s.
- `B` la barca del giocatore: `p` posizione, `q` assetto, `v` velocità, `w` rotazione, `spd` m/s, `hd` prua, `hit`/`slam` colpi di prua. `boat` è il suo gruppo three: z+ prua, x+ sinistra, y+ alto; dentro ci sono `nave` (scafo grande) e il gruppo della barchetta.
- `G` i ganci: `step`, `cam`, `ogni[]`, `tasti[]`, `key`, `punta` (mouse sulla scena prima della telecamera), `radar[]`, `mete[]`, `mol[]`, `att` (attività che occupa il giocatore), `centro`, `verr`, `tempo` (rallentatore), `shake`, `dev` (maniglie per le prove).
- `G.su('nome',f)` ascolta, `G.di('nome',...)` avvisa. Eventi emessi: `entra`, `porto`, `prepara`(u), `salpa`(u), `scalda`(1/0), `sos`(s), `salvataggio`(i), `salvi`(n), `onda`(R), `colpo`(R,c,s,h), `danno`(x), `attracca`(u), `pausa`, `libero`, `barca`(modello), `corpo`(c,cosa,forza), `razzo`(p), `tonfo`, `sbatte`, `dentro`.
- `U` l'uscita in corso, `PG` il salvataggio (`salva()`), `modo` la scena (`''`, `porto`, `uscita`, `esito`, `libero`).

**Salvataggi.** Il gioco di pesca sta sullo stesso dominio (`francesco209177.github.io`), quindi i due giochi condividono `localStorage`. Le chiavi qui sono `soccorso_gioco` e `soccorso_mare`: non usare mai quelle che cominciano per `tempesta`.

## 4. Il mare

- Spettro JONSWAP con mare di vento e onda lunga incrociata, tre cascate FFT sulla scheda grafica (`LS` = 560, 83, 13 metri), 256×256. L'altezza significativa va da 0,9 a 11,5 m con `cur` (`weather()`), la lunghezza d'onda da 48 a 158 m.
- **Altezza dell'acqua sulla CPU**: si scrive un punto del mondo in `probeD[i*4]`, `probeD[i*4+1]` (x, z) e il fotogramma dopo `waterAt(i)` dice la quota; `pV[i]` la velocità verticale, `pDx[i]`, `pDz[i]` lo spostamento orizzontale. Le sonde sono 256, lette tutte insieme senza fermare la scheda: 0-20 scafo, 21-22 telecamera, 29 e 31 zattera, 32-43 pezzi in mare, 72-119 barche del porto, 120-127 pescatori, **128-255 `CORPI`**. Per una sonda propria usa un numero libero (44-71) e riscrivi la posizione a ogni fotogramma.
- `quiet(p)` spegne le onde vicino al porto (`SEA.hb`, `SEA.hs`). Lo stesso trucco serve per il **mare ridossato** dietro una nave grande.
- **Onda anomala**: `SEA.rw` (direzione x, z, altezza, 0) e `SEA.rx` (x, z del fronte, larghezza, lunghezza). Esempio completo in `gioco.js`, `anomala()`. `SEA.vo` è un gorgo (centro, profondità, raggio).
- **Onde vive** `OV`: una vasca di 128 m, 512×512, dove l'acqua reagisce davvero a scafi e colpi. `OV.colpo(x,z,raggio,forza)` fino a 12 per fotogramma. Le barche in `FLOTTA.mossi` ci fanno la loro scia.
- **Schiuma e scia**: texture di 170 m; `G.schiuma(x,z,raggio,forza)` fino a 8 macchie per fotogramma (forza 0,3 leggera, 3-6 forte).
- **`G.centro`** (nuovo): vasca, scia e ombra del sole stanno attorno alla barca; mettendo qui un `Vector3` si spostano dove serve, per esempio sotto l'elicottero. Provato a 140 m dalla barca: l'acqua si increspa sotto le pale. Per il cerchio di acqua schiacciata e polverizzata conviene aggiungere un termine apposta negli shader `mIn` (in `OV`) e `mWake`, invece di molti colpi a caso.
- **Buco nell'acqua**: dentro lo scafo del giocatore il mare si scarta con la formula dello scafo (`hullD`, `HULL`). Per le altre barche aperte si usa un coperchio invisibile che scrive solo la profondità (`CORPI.coperchio(orlo)`); il mare si disegna dopo (`renderOrder` 1). La zattera usa l'uniform `zat` (cerchio).
- La griglia del mare è tonda e segue la telecamera. **Dall'alto**: provato da 60 a 500 m. Salendo, la griglia si allarga (`uQuo`), la foschia si dirada con la quota e il piano lontano della telecamera si allontana da solo. Il paese visto dall'alto (70, 120, 260 m) è già bello così; i monti lontani sono solo fondali, pensati per chi sta in basso: se si vola sopra l'entroterra vanno arricchiti.

## 5. Mezzi

### La barca del giocatore
`physics(dt)` spinge 21 punti dello scafo sull'onda vera. I numeri di ogni scafo stanno in `FB` (pescaggio, smorzamenti, inerzie, spinta, resistenza, planata); `FBM` per i tre scafi grandi, `FBP` in `barchetta.js` per la barchetta. Un mezzo nuovo che galleggia ed è guidato dal giocatore può seguire la strada della barchetta: modello in un gruppo dentro `boat`, numeri suoi in `FB`, punti di galleggiamento suoi in `pts`, maschera dello scafo riscalata.

### Tutti gli altri corpi: `CORPI`
Leggi l'intestazione di `corpi.js`. In breve:

```js
const c=CORPI.barca('sloop',{t:'bianco',n:3,gr:['cose']});   // una barca di barche.json, con la sua fisica
c.metti(x,z,prua); c.acqua=.6; c.sb=.25;                      // mezza allagata e sbandata; oltre 1 affonda
const s=CORPI.nuovo({g:mioModello,L:18,B:5.4,dr:1.5,sp:2.2}); // un mezzo a motore: s.thr, s.rud
```

Tipi già modellati, con tre livelli di dettaglio: `gozzetto` 4,6 m, `gozzo` 5,9, `lancia` 4,7, `gommone` 5,6, `latina` 7,4 (vela), `sloop` 9,8 (vela), `lampara` 10,6, `pesca` 13, `traghetto` 32. Tinte in `FLOTTA.PAL_`, pezzi in `FLOTTA.TT[tipo].l[0].gr`.

## 5 bis. I mezzi e il soccorso (Tappa 1)

**Il mezzo in uso** è `MZ` (in `gioco.js`): `MZ.t` vale `'eli'` o `'ved'`, `MZ.pos()` e `MZ.hd()` dicono dov'è e dove guarda. Radar, segnali, carta, faro e fine missione passano tutti di lì: un mezzo nuovo va aggiunto a `MEZZI` e a `MZ`.

**Elicottero `ELI`.** Stato: `p q v hd h hm` (quota sul mare, quota media) `giri ac terra c{av,la,gi,su} aiuto carb porT`. I comandi `c` chiedono una velocità, il mezzo ci arriva inclinandosi: per questo si impara subito ma va fermato in anticipo. L'aiuto a stare fermi (`aiuto`) insegue il punto sorvolato e lascia uno scarto di uno o due metri; spento, il vento lo porta via. `metti(x,y,z,prua,velocità,acceso)` lo posa dove serve. `gancio(v)` è il punto da cui scende il cavo. Con mare di tempesta: 57 m/s di massima, 30 m/s in 12 s, si ferma in circa 470 m.
**Vento delle pale.** `ROT.rot` (posizione, forza) e `ROT.eli` sono uniform letti dal mare e dalle onde vive: cerchio schiacciato, increspature che scappano, acqua polverizzata.
**Faro stretto.** `LGT.lk` è il cono di ogni faro: `spot.userData.lk=[interno,esterno]`. La forza cresce con la distanza, se no da vicino brucia tutto.
**Cabine asciutte.** `CAB_` è la scatola dove non piove quando la vista è dentro.
**Termocamera.** `mPost` ha `ter` da 0 a 1; il calore lo danno sprite apposta, la vista è `camTermo` (torretta sotto il muso).
**Verricello `VER`.** `on` 0 riposto, 1 in uso, 2 da riporre; `st` `dentro bordo giu su dentro_ pronto`. Il cavo è un pendolo vero con la sua lunghezza `L`: quando l'onda scende e il cavo è corto, tira (`ten`, `k`). `cala(±1)`, `chiudi()`, `zero()`.
**Persone in acqua `DIS`.** `DIS.nuovo(k,x,z,{T,vest,nome})`. Stati `acqua preso bordo perso`. La temperatura decide cosa sa fare: sopra 33 saluta e aiuta, sotto 30,2 non risponde più, sotto 26,8 è tardi.
**Recupero dal fianco `REC`.** `f` da 0 a 7: accosta, cima al volo, tira, sale, a bordo, panca con coperta. Due modi (`modo`): `'scala'` chi ha ancora forza (`mente>.35`) si arrampica sulla scaletta con mani e piedi sui pioli veri (`sale()`); `'culla'` chi non risponde viene agganciato da un marinaio in acqua e rotolato a bordo dentro la scaletta, tirata su dai due capi. Le pose dell'equipaggio stanno in `PO`. `u` e `vs` guidano la ripresa di `VED.cam` (vista 2).
**Scaletta `SCA`.** Undici stecche su quattro cinghie. Stati `pacco giu culla su`; `butta(lato)`, `ritira()`, `culla({...},dt)`, `piolo(i,quale)` dà il punto da afferrare. In ogni stato calcola per prima cosa la quota dell'acqua al fianco (`hw`): serve anche a chi galleggia lì accanto.
**Recupero sul gommone.** `scavalca()` in `leggeri.js`: il naufrago passa sopra il tubolare lungo le fermate di `SCAV` (bacino, inclinazione, caviglie, nella sezione del tubo), interpolate senza angoli da `filo()`. Se cambia il tubolare vanno rifatte le fermate, se no le gambe tornano a passarci dentro.
**Motovedetta `VED`.** Stessa fisica dello scafo grande (`HUL[3]`, numeri in `FBV`). `capovolgi(verso)`: il giro completo e il raddrizzamento, una volta per uscita se un'onda anomala la prende di fianco. Vale per tutte e tre le barche: torna 0 se il giro non si può fare (mezzo leggero con persone a bordo).
**Barche che si raddrizzano sempre.** Nella fisica della barca (`physics` in `index.src.html`) oltre i cinquanta gradi circa il galleggiamento a zattera si spegne (`rib`) e lascia il posto a una coppia che riporta dritti (`FB.ra`). Prima mancava: la formula di sicurezza spingeva dalla parte sbagliata e una barca capovolta da un'onda restava così per sempre. `VED.rb` sorveglia il ribaltamento vero: motori fermi, schiuma, avviso, pallone arancione sul gommone. Prova: le tre barche messe in sette posizioni rovesciate, con due mari, devono tornare dritte in pochi secondi.
**La base `PIAZ`.** Un modello solo, `base.json`, posato sul molo di ogni mappa (`POS` in `base.js`, tinte in `TINTE`). Misure in coordinate sue: x verso il largo, z lungo il molo verso la bocca, y zero al livello del mare, piano a 3,6 m, origine sotto la H. `mondo(x,y,z)` porta nel mondo, `loc(x,z)` riporta indietro, `suolo` e `urto` servono all'elicottero, `riva` alla motovedetta, `orm` è il posto barca. `gente` è il personale: segnalatore con le palette (guarda l'elicottero e fa i segni), due meccanici, marinaio, due operatori in torre, chi beve il caffè, e dentro la sede soccorritore, cuoco e medico; quando si gira a piedi si voltano a guardare. Il modello è diviso in file: `base3d.py` (terrapieno, hangar, palazzina, torre, pontile), `base_sede.py` (piano terra con le stanze), `base_hangar.py`, `base_fuori.py`. Pezzi: `bas` struttura, `arr` arredi grandi, `cor` dettagli da vicino, `hin` hangar, `tor` torre, `sed` stanze, `vet` vetri veri, `an1 an2` ante scorrevoli, `ven cop tut pas` quelli che si muovono. L'elicottero di riserva A-05 lo monta il gioco con i pezzi dell'altro (`riserva()`). `luci.ris` e `luci.amb` in `scrivi()` servono agli interni: il primo dà luce ai vertici finiti sotto cornici e battiscopa, il secondo aggiunge la luce rimbalzata.
**A piedi `PIEDI`** (`piedi.js`). Prima persona, dal bottone «A piedi nella base». Il pavimento lo dice `quota(u,v,y)`: zone (piazzale e piano terra, rampa, molo, passerella, pontile, torre) meno le celle occupate, che `base3d.py` ricava da solo dalla geometria (`gri`, funzione `impronta`): se si sposta un mobile non c'è altro da aggiornare. Le cose da fare stanno in `cose()`, le frasi del personale in `DICE`.
**Le tre mappe.** Si scelgono alla base. Cambiare mappa ricarica la pagina, perché mare e paese si compilano per un mondo solo (`#define MONDO`); la scelta viaggia in `window.name` (`corvo:1`) e nel salvataggio, così regge anche dove i salvataggi sono vietati. Nomi, descrizioni e freddo dell'acqua in `MAPPE` (`mondi.js`). File di ogni mappa: `porto_*.json`, `alb_*`, `mat_*`, `monti_nord.webp`, `vita_punti_*.json`, `poster_*.jpg`. Nelle prove: `cfg.mondo`, oppure `MONDO=1 node strumenti/partita.cjs`.
**Interni.** I pezzi `inp` e `int` usano `MEZ.matI`: la luce delle lampade è già cotta nei vertici in due gruppi (`tin.b` e `tin.a`), il gioco ne cambia solo colore e forza (`userData.lu`). Etichette e quadranti sono un foglio opaco disegnato all'avvio (`fo`), quelle da fuori un foglio trasparente (`fe`). Gli schermi vivi sono piccole tele (`MEZ.schermi`), aggiornate a turno. Oltre quindici metri gli interni passano alla versione leggera.
**Animazioni senza scatti.** Una figura `Naufrago` insegue la posa con molle, quindi si muove sempre bene finché non cambia il punto a cui è appoggiata: quando passa da pavimento a cavo, da mare a barella, si usa `n.cornice(padre,posizione,rotazione)`, che la lascia dov'è e poi la fa scivolare nella posa nuova (mai `position.set` e `subito()` su qualcuno che si vede). Per le pose calcolate a mano (`Persona`) c'è `P.sfuma(secondi)` prima del cambio. Il cavo del verricello ha un allungamento disegnato (`VER.el`) che assorbe gli strappi.
**Mano ferma.** Vicino a chi è in acqua `ELI` passa da solo al volo di precisione; tenendo premuto un comando per più di un secondo si torna al volo normale (`mano()` in `elicottero.js`).
**Modelli.** `pipeline/mezzi_kit.py` è la cassetta degli attrezzi: `Pelle` è un guscio che si taglia, si dipinge e si buca con funzioni di distanza, così finestrini, portelli e righe di vernice sono precisi. Poi `elicottero3d.py`, `motovedetta3d.py`, `base3d.py`, `attrezzi3d.py` (attrezzi, aereo). Comando: `python pipeline/elicottero3d.py CARTELLA_GIOCO LAVORO PYTHON_CON_BPY CARTELLA_MESHOPTIMIZER [veloce]`; `veloce` serve per le prove, senza ci vogliono uno o due minuti. Dentro ogni mezzo: `elicottero_interni.py`, `elicottero_esterni.py` e gli stessi due per la motovedetta. `interni_kit.py` ha i pezzi minuti (tasti, leve, manopole, strumenti, viti, cinghie, estintori, etichette): si lavora su un `Piano`, cioè un pannello con la sua inclinazione. `raggi_luce.py` cuoce occlusione e luce delle lampade.

### Il cavo e i fari della base
I tre fari veri sono in `spots` e illuminano anche il mare attraverso `LGT`.
Cavo del verricello: `SBQ.cima({mat,mi,r,n}).tendi(a,b,molle)` è un cavo che si piega e si tende; il materiale viene da `SBQ.mate(...)` del modello a cui è attaccato. Il suono del verricello lo comanda `G.verr={s:3,k:.3,kg:90,ten:.4}` con `SU.verricello(1)`.

## 5 ter. La base viva (Tappa 2)

**Turno di guardia `TURNO`** (`turno.js`). Dal bottone «Turno di guardia»: `TURNO.vai({mis,mez,t})` sceglie a caso chiamata e mezzo (mai l'esercitazione, mai la chiamata dell'ultima volta; i mezzi hanno pesi diversi e contano solo quelli ammessi da `mezzoNo`), mette fuori dalle finestre il tempo di quella chiamata e fa entrare chi gioca a piedi in sala pronti. `st` vale `'attesa'` e dopo una ventina di secondi `'allarme'` (`suona()`): cartello rosso, bordo che lampeggia (`#turL`), lampeggiante sulla facciata e sirena (`G.allarme`), la sala operativa che chiama, la freccia con i metri che mancano (`guida()`).
La strada la trova `macchia()`: una macchia che si allarga dal punto d'imbarco (`meta(mezzo)`) su celle di dieci centimetri, con le stesse regole di chi gioca (`PIEDI.suolo`); da ogni cella si sa quindi dove andare e quanto manca. `strada()` la risale dal divano, toglie i punti inutili e arrotonda gli spigoli solo dove si può camminare; `liscio()` ne fa la media su sessanta centimetri, così ogni spigolo diventa una curva.
Il collega del divano (`PIAZ.gente`, ruolo `divano`) corre con `corri()` e `ANDA.posa`: rallenta in curva, scarta di lato se chi gioca gli sta davanti, aspetta se la porta è occupata, arriva e fa segno. Chi gioca non lo attraversa: `PIEDI.corpi` dà i corpi presenti, `PIEDI.sposta(du,dv)` ci scivola intorno. `PIEDI.fretta` è il mezzo assegnato: la sua azione compare anche senza guardarlo. Prima dell'allarme non si esce (`PIEDI.prima`). Alla partenza l'uscita porta `U.all={t,mez,scelto}` e nel rapporto compare «Dall'allarme alla partenza». `Esc` passa da `zero()`, che rimette tempo, collega e luci com'erano.
**Gradi `GRADI`** (`gradi.js`). Il grado viene da `PG.salvati` (soglie in `L`), gli encomi stanno in `PG.enc` e si prendono una volta sola (`dopo(u,salvati,totale,esito,gradoPrima)` è chiamata da `esito()` e restituisce le righe da mostrare: promozione, novità in base, encomi). `PG.mezOk` ricorda con quali mezzi si è salvato qualcuno. `scheda()` riempie grado ed encomi nel pannello della base. `base()` aggiorna quello che in base si vede: l'albo dei soccorsi (una tela ridisegnata a ogni rientro, appesa nel corridoio d'ingresso di fronte alla sala pronti), la seconda moto d'acqua sulla pedana dal terzo grado, il gran pavese fra la torre e la torre faro dal quarto. Nomi, galloni ed encomi sono inventati.
**Lobby `LOB`** (`lobby.js`, `lobby.css`, il pannello `#porto` in `gioco.html`). È la schermata fra un'uscita e l'altra e sta dentro la base vera. `SC` dice, per ogni mezzo e in misure della base, dove sta la squadra, da dove si guarda in ogni scheda, il giro intorno al mezzo (`giro`) e da dove arriva la luce. La scelta di mappa, chiamata, mezzo e mare la scrive come prima `scheda()` in `gioco.js` (stessi identificatori: `mapL misL mezL marL marD dati salpa`); `LOB.scheda()` ci mette figure e icone. Le schede sono i pezzi con `data-in`; `LOB.apri(nome)` cambia scheda. Le opzioni sono le stesse della pausa: il blocco `.corpo` passa da un pannello all'altro. Quando si cambia mezzo, o si entra in Mezzi, c'è uno stacco di un attimo (`#lobV`) invece di un volo della ripresa. La luce sulla squadra è `spots[2]`, che in porto sta spento: non aggiungere luci nuove, farebbe ricompilare tutti i materiali.
**Il soccorritore di chi gioca.** Le scelte stanno in `PG.av` (nome, corpo, pelle, capelli, barba, tuta, giubbotto, casco); le possibilità in `FIG.SCELTE`. `FIG.tuo(ruolo)` ne fa una figura, `FIG.mio(naufrago,ruolo,dopo)` la iscrive nell'elenco di quelle da aggiornare, `FIG.aggiorna()` cambia i colori al volo e rifà il corpo solo se cambia fra uomo e donna o la barba. È il primo marinaio della motovedetta, chi guida gommone e moto, chi si cala dall'elicottero, e in lobby il primo della fila.
**Guardaroba `FIG`.** `FIG.crea(ruolo,i)` dà una persona già vestita, `FIG.veste(P,{capi},{squadra,donna})` veste una `Persona`. I capi nascono da `pipeline/equipaggio3d.py`, misurati sul corpo dell'uomo e stretti per la donna (`DO`); coda e fascia sono già su misura. Tuta, collo, cerniera, bande e rinforzi li disegna il materiale della persona (`genteM`, voci `equ` e `fil`); sotto il giubbotto il corpo rientra di un dito (`equ.w`), così nelle torsioni non lo buca. I capi seguono il livello di dettaglio del corpo; nelle ombre usano quasi sempre quello leggero.
**Luce delle stanze di notte.** Di notte l'occhio del gioco è molto aperto (`pal.exp` arriva a 10): una lampada che di giorno va bene brucerebbe tutta la stanza. In `base.js` la forza delle luci interne segue quindi l'apertura: `ni` vale 0 di giorno e 1 dal crepuscolo in poi, e le lampade si abbassano di conseguenza (`in_`). L'albo dei soccorsi è una tela senza luce propria: prende la luminosità dal colore della lampada del corridoio (`PIAZ.md.userData.lu[0]`), se no di notte sarebbe un rettangolo bianco. Chi aggiunge un oggetto con materiale senza luci (`MeshBasicMaterial`) dentro la base deve fare lo stesso.
**Mezzi leggeri `LEG`** (`leggeri.js`), **rientro `SBARCO`** (`sbarco.js`), **indizi** (`indizi.js`), **relitti `STORIE`** (`storie.js`), **esercitazione** (`scuola.js`): ognuno ha in testa al file come funziona e cosa espone. Una chiamata nuova si aggiunge a `MIS` in `gioco.js` (ora del giorno, persone, indizi) e, se ha un relitto, a `STORIE`.

## 5 quater. La versione 3

**Persone vere `VERE`** (`vere.js`; programmi in `pipeline/vere/`). `await VERE.serve(['u1','mossi','tuta_u'])` carica volti, capelli e abiti; `VERE.fai({v,cap,ccap,barba,ab,tin,guanti})` ne fa una `Persona` con le stesse ossa e le stesse pose di prima, ma corpo, volto, occhi, denti e abiti sono di MakeHuman portati nella nostra posa di riposo. `P.u` tiene i valori comuni ai suoi materiali (`bagno`, `freddo`, `lucP` luce del posto, `guC` guanti, `capC` capelli), `P.viso` le espressioni (`ride bocca pena sforzo palpebre`), `P.quanto()` sceglie il livello di dettaglio dalla distanza. `VERE.luce(elenco,colore,forza)` illumina chi sta in cabina o in coperta, `VERE.coperta()` dice quanto valgono le luci di coperta, `PIAZ.fuoriL` è la luce dei fari del piazzale per chi sta all'aperto nella base. Gli abiti hanno un foglio dove rosso, verde e blu dicono quale tinta usare (tutte e tre insieme: nastro rifrangente) e la trasparenza è il chiaroscuro.
Per rifare i dati (servono i pacchetti di makehumancommunity.org e MPFB, cartella `mh/`): `genera_teste.py base`, poi `genera_teste.py volti`, `genera_capelli.py`, `genera_abiti.py tuta,...`, `misure.py`, `equipaggio_vero.py u|d`. Se cambia `base` vanno rifatti **tutti** i volti: devono avere gli stessi vertici.
**Stature diverse.** Il ragazzo è la figura adulta in scala (`P.taglia`, messa in `P.g.scale`). Le pose di `nauP_` si scrivono sempre in metri veri del posto (panca, scaletta, barella): `nauP_.pt` divide lui per la scala, altrimenti la persona scivola verso l'origine della barca.
**Vestiti di chi si salva.** Li decide la chiamata: `CHI` in `chiamate.js`, chiave `ab` (`mare terra viaggio muta`), che `FIG.naufrago` traduce in abiti e colori a caso.

**Chiamate `CHIAMATE`** (`chiamate.js`). `MIS` in `gioco.js` è la traccia; `componi(k)` ci scrive sopra ora, nebbia, persone, minuti passati, nome della barca, frasi della radio e imprevisti (`imp`). Tutto dipende da `PG.seme`: resta uguale finché non si torna da un'uscita, non suona un allarme o non si preme «Altre chiamate» (`nuove()`). Gli imprevisti: `pos` prima posizione sbagliata, `motore` avaria per un minuto, `tempo` mare che cresce, `banco` nebbia che arriva, `nave` un mercantile che ha visto qualcosa, `piu` una persona in più che nessuno aveva segnalato (è già pronta in `DIS.att`, `DIS.compare` la mette in mare), `grave` una persona che sta molto peggio, `buia` una lucetta rotta. Prove: `cfg.fisse=1` tiene le chiamate di partenza.
**Nebbia.** `G.neb` è quella voluta (0-1), `nebV` quella che c'è: allunga la foschia di tutti i materiali (`uFog`), copre il cielo (`neb` nel cielo comune `SKY`), spegne il sole, accorcia la vista della vedetta.

**Officina `OFFICINA`** (`carriera.js`). `conto(u,persone)` calcola i punti di un'uscita, `incassa` li aggiunge a `PG.punti`. I lavori stanno in `PG.off[mezzo][lavoro]` (0-3) e agiscono da `mol(chiave)`, il prodotto di tutti i moltiplicatori iscritti in `G.mol`: `spinta aero faro vista visore recupero cura morbido danno serbatoio`. Un effetto nuovo si aggiunge a `L` e si chiede con `mol('chiave')` dove serve.

**Ritorno `RITORNO`** (`ritorno.js`). Ogni persona a bordo ha `d.cond` (1 bene, 0 gravissima): la abbassano il freddo e i colpi oltre la soglia del mezzo (`SO`), la rialzano il calore e le cure. `sc` è quanto è duro il viaggio adesso (1 = al limite) e si legge a schermo in «Viaggio». Le richieste (`bis`) si esaudiscono con Spazio.

**Voci `VOCI`** (`voci.js`, `pipeline/voci.py`). `radioDi(testo,chi)` cerca la frase registrata: la chiave è la voce di chi parla più il testo ripulito. Tutte le frasi della radio sono contate: chi ne aggiunge una la mette nella funzione `frasi()` del suo modulo, poi `node strumenti/frasi.cjs voci/frasi.json` e `pipeline/voci.py` (registra solo quelle nuove, poi `pacco`). `node strumenti/frasi.cjs` senza argomenti dice se ne manca qualcuna. Senza voce resta la scritta.

**Mappe.** `boschi.js` cambia specie, grandezza e posto degli alberi con conti ripetibili; `MND.campi` in `mondi.js` elenca i campi coltivati (lo stesso conto serve agli alberi e allo shader del terreno). In `porto.js`, `VELO` sono le nuvole basse impigliate ai monti. In `index.src.html` l'acqua di Costa del Corvo e Skarvøy vicino a riva mostra il fondale (`shR`). Le tavolozze delle ore stanno in `PAL` e, per mondo, in `mondi.js`; `faK` abbassa i fari dei mezzi di giorno e al tramonto.

## 6. Modelli

- Tre formati, tutti JSON con blocchi compressi letti da `unpack()`: **scafo grande** (`boat.json`: ogni pezzo ha nome, perno e livelli di dettaglio, si muove con `PZ.m(nome,matrice)` e si toglie con `PZ.via` + `filtra()`), **flotta** (`barche.json`, `FLOTTA.fai`), **pezzi** (`barchetta.json`, `SBQ`). Per i mezzi nuovi il formato migliore è l'ultimo: pezzi con nome, colori e trame per vertice, occlusione cotta, due livelli, un solo materiale.
- Come si fa un mezzo nuovo: copia l'impostazione di `pipeline/barchetta3d.py` (tutto modellato per formule con `sub_kit.py`, poi occlusione e livelli con `sub_esporta.py`) e il modo in cui `barchetta.js` lo carica, lo anima e ci mette sopra chi guida. Comando: `python3 pipeline/barchetta3d.py USCITA LAVORO PYTHON_CON_BPY CARTELLA_MESHOPTIMIZER`.
- Blender come modulo Python: `uv venv --python 3.13 env && uv pip install --python env/bin/python bpy==5.3.1 numpy`. Importa `bpy` prima di `mathutils`. Per i livelli di dettaglio serve `meshoptimizer` da npm.
- Interni realistici (cabina dell'elicottero vista da dentro, sala operativa): si cuociono con Cycles in un foglio solo, come in `pipeline/bottega.py` + `bottega_stanza.py`.
- **Ombra cotta e pezzi infilati uno nell'altro.** L'occlusione si misura sui vertici. Una tavola o un corrente con i vertici solo alle teste, e le teste dentro un altro solido (le tavole del pontile nelle travi), risulterebbe tutta al buio e in ombra uscirebbe nera. `scrivi(...,sottili=('pon',))` dice in quali pezzi cercare gli elementi lunghi e sottili (`assi_sottili` in `mezzi_kit.py`): per i loro vertici sepolti `raggi_luce.py` misura poco più in dentro lungo il pezzo, al primo punto all'aria. Per vedere difetti di questo tipo: una fotografia con il sole spento (intensità della luce `keyL` a zero), dove resta solo la luce d'ambiente.
- **Tavole di legno.** Il tavolato del pontile usa il materiale `tavola` (in `TMEZ`, con una tinta per mappa in `TINTE` di `base.js`) e la trama `tavolato` di `pezzi.js`: è la trama del legno con la vena girata di novanta gradi, perché le tavole sono posate di traverso. Per assi posate nell'altro verso c'è la trama `legno` di sempre.
- Un `GLTFLoader` non c'è: se servisse un modello CC0 in glTF, convertilo con Blender nel formato dei pezzi, così prende la luce e l'usura degli altri.

## 7. Persone

- `await loadGente()`, poi `const P=new Persona({col:{giubbotto:'#e4572e'},vicino:1})`, `scene.add(P.g)`. Ogni fotogramma: `P.zero()`, pose con `P.e('torace',x,y,z)`, `P.fk(0,5)`, piedi con `P.piede('S',punto,polo)`, mani con `P.mano('D',punto,dita,palmo,polo)`, presa di un oggetto con `P.stringi('D',punto,asse,raggio,chiusura)`, infine `P.fine()`. Ossa: `bacino vita torace collo testa bra ava man dit fal pol cos gam pie`, più `S` o `D`. `inPiedi(P,{lar,gi,peso})` è la posa in piedi con i piedi piantati.
- Realistici da vicino: `const P=await creaUmano('capitano')`, stesse pose, in più il viso: `P.viso.ride`, `.palpebre`, `.bocca`, `.ciglia` da 0 a 1, applicati da `P.faccia(dt)` a ogni fotogramma (batte da sé le palpebre). Gli altri otto si scaricano con `prendi_dati.py uomini`: `moz`, `cuo`, `ved` (donna), `mot`, `gui`, `nos`, `car` (donna), `fio` (donna). `P.tinte({maglia,calzoni,berretto,stivali},1)` cambia i colori della divisa e mette la cerata.
- `naufraghi.js` ha la classe `Naufrago` con pose in zattera e in acqua, il marinaio che cammina a bordo, lancia la cima, tira e aiuta a salire: è la base per soccorritori e persone in mare. Il recupero animato è legato alle misure della nave grande (`STZ`, `NZX`, `perMurata`): con un altro scafo vanno rifatte.
- Cammino e corsa naturali: `riferimento/andatura.js` (`ANDA.posa`), esempio d'uso in `riferimento/riva.js`. Nuoto: `riferimento/sub.js` e `manovre.js`.
- Una folla lontana costa poco: `vita.js` (figure a istanze con animazioni in texture).

## 8. Interfaccia

`say(testo,tipo,secondi)` avviso in alto (`''`, `male`, `bene`, `sos`); `segna`/`segnaX` cartello che segue un punto del mare; `azione(id,{testo,sotto,tasto,lettera,quando,fai})` bottone tondo che compare quando serve; `G.mete.push(u=>testo)` riga dell'obiettivo; `G.radar.push((punto,g,pr,k,c,r)=>{})` segni sul radar; `buio(1)`/`buio(0)` dissolvenza; `cls(modo)` cambia pannello. Sul computer si gioca con tastiera e mouse; il tocco funziona ma per ora non è la priorità.

## 9. Suono

Registrazioni libere tagliate in strisce mp3 (`suoni/`, tabella `FETTE` in `suono.js`, fonti in `suoni/FONTI.txt`), più suoni e musica generati. `SU.ok() SU.allarme() SU.sos() SU.radio() SU.campana() SU.urto(k) SU.verricello(v)`, `nota(f,durata,volume)`, `burst(...)`, `horn()`. `SNB` espone gli strumenti interni per un modulo nuovo (esempio: `riferimento/suono2.js`). Per aggiungere registrazioni: `pipeline/suoni.py`. Rotori e turbine: `pipeline/suoni_mezzi.py`, `suoni/mezzi.mp3`, `suono_mezzi.js`.
Voci della radio: `voci.js`, sezione 5 quater. Le registrazioni del gioco di pesca (`riferimento/voci.js`) non sono incluse perché in parte vengono da un servizio con licenza non commerciale.

## 10. Prove

- `strumenti/partita.cjs` è la prova da rifare a ogni modifica importante: gioca da sola dodici uscite intere (le cinque chiamate e l'esercitazione, con i quattro mezzi) senza disegnare (mare calcolato in JavaScript, `mare_cpu.js`; pilota automatico, `pilota.js`). Una sola: `node strumenti/partita.cjs eli uomo 2`.
- `strumenti/vero.cjs` prova il pacchetto `sito/` come lo userebbe una persona: clicca, preme i tasti, controlla errori, file mancanti e chiamate esterne. `node strumenti/vero.cjs eli`, `node strumenti/vero.cjs ved prova/`, `MAPPA=1 node strumenti/vero.cjs ved` per il cambio di mappa.
- `strumenti/fluido.cjs` cerca gli scatti: gioca missioni intere a 60 fotogrammi al secondo e misura telecamera, mezzi, cavo, mani, piedi e testa di ognuno. Nelle fotografie uno scatto non si vede: va rifatta dopo ogni modifica alle animazioni. Una sola missione: `node strumenti/fluido.cjs gom kayak 0`. Le missioni sono sempre un po' diverse: uno scatto raro può non uscire al primo giro, meglio due o tre.
- `strumenti/tremolii.cjs` cerca numeri e scritte che cambiano e tornano indietro di continuo.
- `strumenti/piedi.cjs` cammina da sola per la base nelle tre mappe: controlla che da dove si parte si arrivi in ogni stanza, all'hangar, alla piazzola e al pontile, senza incastri. Va rifatta dopo ogni modifica al modello della base.
- `strumenti/turno.cjs` prova il turno di guardia: allarme, corsa del collega verso i quattro mezzi con chi gioca che lo segue (arrivo, scatti, distanza fra i due, blocchi), salita a bordo, tempo dall'allarme nel rapporto, uscita con Esc. Va rifatta dopo ogni modifica alla base, a `turno.js` o a `piedi.js`.
- `strumenti/gente.cjs` fa un foglio con tutti i volti, chi lavora e chi si salva, in uno studio senza mare: mezzo minuto. Da rifare dopo ogni modifica a `vere.js`, `figure.js`, `persone.js` o ai programmi di `pipeline/vere/`. `gente.cjs volti` rifà i ritratti della lobby (`volti.webp`).
- `strumenti/frasi.cjs` controlla che ogni frase della radio abbia la sua voce, nelle tre mappe.
- `strumenti/vetrina.cjs` fotografa un modello da solo, senza mare. `ALT=cartella` davanti a qualsiasi prova fa leggere da quella cartella i file che ci sono: serve a provare un modello rapido senza toccare quello buono.
- `strumenti/vivo.cjs` tiene la pagina aperta e risponde in pochi secondi a `curl`: è il modo più rapido per provare e fotografare. `strumenti/foto.cjs` fa fotografie da un file JSON. Le immagini vanno **guardate**, con occhio severo: lì si vedono i difetti che i controlli non trovano.
- Nella pagina: `__sim` (avanti con `tick`, `frame`, `settle`, `setCam`) e `G.dev` (tutto quello che i moduli espongono).
- Le prove usano Playwright con Chromium: nell'ambiente cloud di Claude Code c'è già; altrove `npm install playwright && npx playwright install chromium`.
- Con la grafica software un fotogramma costa da 1 a 7 secondi: poche pagine insieme, misure piccole, comandi lunghi sullo sfondo. I fotogrammi al secondo veri si misurano solo sul computer di chi gioca: il contatore è in basso al centro.

Trappole già incontrate:

1. Dopo `tick` (senza disegno) la telecamera e le onde vive restano indietro: prima di fotografare fai `__sim.settle(5)` e qualche `frame(.033,true)` di fila, se no la barca sembra sott'acqua o fuori campo.
2. Il mare in JavaScript e quello sulla scheda hanno onde diverse: tornando da uno all'altro le barche si riassestano in un paio di secondi.
3. Ogni materiale regge al massimo 16 texture (contando ombre e ambiente) e circa 15 varying: il mare è già vicino al limite.
4. Gli shader si compilano la prima volta che un oggetto si vede, e il gioco si blocca un attimo: all'evento `scalda`(1) rendi visibili i tuoi oggetti per tre fotogrammi, a `scalda`(0) rimettili com'erano.
5. Nessuna lettura dalla scheda grafica nel ciclo di gioco e niente oggetti nuovi a ogni fotogramma: usa vettori riusati.
6. `alPorto()` e `salpa()` non partono se un cambio di scena è in corso (`occupato`): nelle prove aspetta `!G.dev.occupato()`.
7. Non costruire la pagina mentre una prova la sta caricando.
8. Per simulare molti secondi usa `__sim.tick(dt)`, che calcola soltanto. Tanti `__sim.frame(dt,false)` di fila riempiono la coda della scheda grafica software: dopo qualche centinaio di fotogrammi ognuno costa mezzo secondo e sembra che il gioco sia lento, ma è la prova. La telecamera a piedi e `PIEDI.scegli()` si aggiornano solo con `frame`: bastano tre fotogrammi prima di leggere.
9. **Un punto impazzito diventa un anello viola.** Un triangolo lontano e sottilissimo (largo meno di un decimo di punto sullo schermo: ce ne sono nel paese) può dare per un solo fotogramma un punto con valori impossibili, enormi e con un canale molto sotto zero (visto: rosso 228, verde -258, blu 153); succede con la grafica software, e chi gioca dentro l'app su Linux usa proprio quella. Il bagliore lo allargava in un anello viola con il centro nero. Un colore con un canale molto sotto zero non è luce, quindi si scarta il punto intero: nel primo passo del bagliore (`mDown` in `index.src.html`) e nelle tre letture che fanno il colore nella resa finale (`S_` in `mPost`). La nitidezza legge i quattro vicini così come sono, ma non può cambiare un punto più del dieci per cento: un vicino impazzito non accende i punti accanto. La soglia è un quarto del bianco e almeno un quarto del canale più forte del punto, così un colore vero molto saturo non viene toccato; i piccoli valori sotto zero e i non numeri diventano zero. Il tetto del bagliore resta 60 a ogni ora: la luce a lampi dell'elicottero arriva a 40 e deve tenere il suo alone (un tetto più basso di notte la spegneva: provato e tolto). Chi tocca quei due programmi deve tenere queste difese.
10. **Cercare un punto sbagliato.** Il quadro ad alta dinamica si legge con `R.readRenderTargetPixels(bersaglio,x,y,w,h,new Uint16Array(w*h*4))` e `THREE.DataUtils.fromHalfFloat`. Attenzione: il motore lascia agganciato un buffer di lettura (`PIXEL_PACK_BUFFER`) e allora la lettura fallisce in silenzio e dà tutti zeri: va sganciato prima e riagganciato dopo (`gl.getParameter(gl.PIXEL_PACK_BUFFER_BINDING)`, `gl.bindBuffer(gl.PIXEL_PACK_BUFFER,null)`). Trovato il punto, per sapere chi lo disegna si ridisegna la scena togliendo metà degli oggetti alla volta, poi metà dei triangoli dell'oggetto rimasto. Nascondere i pezzi della base con `visible=false` non basta, il suo codice li riaccende a ogni fotogramma: vanno tolti dal gruppo.
11. **Un faro rimasto dentro il modello.** I fari dei mezzi stanno nel codice (`LUCI` in `vedetta.js`, `LU` in `leggeri.js`), la forma sta nei file `.json`. Quando un programma di `pipeline/` alza o allunga un pezzo, una luce può ritrovarsi dietro una parete e accenderla da pochi centimetri: di notte chi guida resta abbagliato. È successo con la prua rialzata della motovedetta: la luce di prua era rimasta dietro la murata nuova. Ora quella luce si posa da sola appena davanti al punto più avanzato del modello (`carica` in `vedetta.js`). Dopo ogni modifica alla forma di un mezzo: una fotografia di notte dal posto di guida e una da fuori.

12. **Fotografie con il mare fermo.** `tick` da solo non fa avanzare il mare disegnato: chi è in acqua sembra sott'acqua o sospeso. Per fotografare un recupero si va avanti con `frame(1/20,true)` e `__cfg.skip=1`, che muove tutto senza disegnare.
13. **Passare da una ripresa all'altra.** Mescolare occhio e punto guardato di due viste (`camP.lerp`, `camT.lerp`) va bene solo se guardano dalla stessa parte: se sono opposte, a metà strada il punto passa attraverso l'occhio e la ripresa si ribalta in un fotogramma. Si mescolano gli angoli (giro e altezza dello sguardo), tenendo fino in fondo il verso scelto all'inizio: esempio in `VED.cam`.
14. **Una sonda del mare spostata all'improvviso.** `waterAt(i)` dà il livello nel punto dove la sonda `i` è stata posata l'ultima volta. Se la si posa solo quando serve, per qualche fotogramma dà quello di un altro punto del mare, anche metri di differenza. Le sonde vanno tenute aggiornate sempre, e chi le usa per una ripresa o una persona le fa passare per un filtro.

## 11. Prestazioni

Livelli di qualità in `LV` (0 il massimo, 7 il minimo sul computer) con un regolatore che scende e risale da solo per tenere i 60 fotogrammi. Le cose nuove devono alleggerirsi ai livelli alti (`lv>=4`) e non costare niente quando non si vedono: livelli di dettaglio per distanza, istanze, materiali condivisi. **Due livelli per pezzo** (`G.due`, in `persone.js`): ogni pezzo caricato con `MEZ.pz` e ogni `Persona` ha una versione leggera; nel riflesso sull'acqua si disegna sempre quella, nelle ombre quando la telecamera è lontana, nel quadro secondo la distanza (`MEZ.lod(elenco,quadro,ombre)`; le persone fanno da sole in `quanto()`, a 15 metri). Per la base le distanze sono in `s.liv`. Il modello leggero si fa in `mezzi_kit.scrivi`: quota negativa = scarto massimo in metri (`-.025`), mai una percentuale troppo bassa, altrimenti ruote e gambe dei mobili spariscono e da lontano le cose restano sospese. Se cambiano solo le quote, `base3d.py` riusa le luci già calcolate e ci mette un minuto. Misure a livello 2, ombre e riflessi compresi: in mare elicottero da fuori 0,96 milioni di triangoli e 234 chiamate, da dentro 1,49 e 235; alla base da 1,7 a 3,2 milioni e 400-580 chiamate secondo l'inquadratura e la mappa (la città da sola ne vale 1,2), a piedi nelle stanze circa 2,4 e 410. Da una stanza le altre non si disegnano (`s.zona` in `base.js`). Per rifarle: `R.info` con `autoReset=false`, due fotogrammi. Riferimento, misurato sulla base a livello 2, ombre e riflessi compresi: dalla banchina 1,9 milioni di triangoli e 440 chiamate di disegno, in mare aperto 750 mila e 140; la nave grande a media distanza ne ha 135 mila. Sul computer dell'utente (Windows, schermo largo circa 2090×990) il gioco di pesca, più pesante di questa base, gira intorno ai 140 fotogrammi al secondo: c'è spazio, ma i mezzi nuovi vanno tenuti sotto i 150 mila triangoli da vicino, con almeno due livelli di dettaglio.

## 12. Pubblicare

Il gioco sta nel deposito GitHub `Francesco209177/soccorso-in-mare`. Il deposito `peschereccio` è di un altro gioco: si legge soltanto.

Due rami. `main` tiene i sorgenti. `gh-pages` tiene il sito pronto, ed è quello che GitHub Pages mostra all'indirizzo `https://francesco209177.github.io/soccorso-in-mare/`.

Per una versione nuova: `bash strumenti/controlla.sh`, le prove del capitolo 10, `python3 strumenti/sito.py` (prepara `sito/` con il solo necessario), `node strumenti/vero.cjs eli`. Poi `git push origin main` per i sorgenti e `bash strumenti/pubblica.sh` per il sito: l'indirizzo per giocare resta lo stesso. GitHub ci mette un minuto o due a mostrare la versione nuova.

Dopo il caricamento si prova il sito vero: `INDIRIZZO=https://francesco209177.github.io/soccorso-in-mare/ node strumenti/vero.cjs eli` (anche con `MAPPA=1` e `MAPPA=2` davanti, e con `ved`).

GitHub Pages si è acceso da solo al primo caricamento del ramo `gh-pages`. Se un giorno risultasse spento, dalla pagina del deposito: Settings, Pages, Branch `gh-pages`, cartella `/ (root)`, Save.
