# Da dove viene il materiale

Tutto quello che sta nel pacchetto è libero e si può usare anche in un gioco in vendita.

- **Codice**: scritto per il gioco di pesca, dello stesso proprietario. `librerie/three.module.min.js`: three.js r170, licenza MIT (`librerie/LICENZA-three.txt`).
- **Caratteri** Barlow e Barlow Condensed: licenza OFL (`librerie/LICENZA-barlow.txt`).
- **Superfici, cielo, oggetti scansionati**: Poly Haven e ambientCG, CC0.
- **Persone** (equipaggi, soccorritori, naufraghi, personale della base: file `vp_*`): corpo, volti, espressioni e scheletro di MakeHuman e del suo strumento MPFB, CC0. Pelli, occhi, denti, ciglia e sopracciglia della raccolta di base di MakeHuman, CC0; pelle con le lentiggini di Toigo, CC0. Tutto rielaborato dai programmi in `pipeline/vere/`: misure, volti mescolati, tinte, strappi e cuciture, stemmi veri tolti e sostituiti con quello inventato del gioco.
  - Capelli: raccolta di base di MakeHuman (corti, coda, treccia, lunghi), CC0; caschetto di Toigo (MRT), CC0; mossi e spettinati di Culturalibre, CC0; raccolti con treccia di Elvaerwyn, CC BY.
  - Vestiti, tutti dal sito della comunità MakeHuman (makehumancommunity.org): tuta da lavoro, felpa col cappuccio, camicia con cravatta di **Elvaerwyn**, CC BY; giacca e calzoni da soccorso di **Elvaerwyn e punkduck**, CC BY 4.0; stivali, scarpe basse, maglioni, calzoni da uomo e da donna di **Mindfront**, CC BY 4.0; jeans da uomo di **punkduck**, CC BY 4.0; jeans da donna, scarpe da ginnastica e muta (dalla tuta di Freehunter) di **punkduck**, CC BY 3.0. Sono stati modificati: taglie, colori, disegni, chiusure.
- **Folla dei paesi**: MakeHuman e Human Base Meshes di Blender Studio, CC0; movimenti Mesh2Motion, CC0.
- **Voci della radio** (`voci.bin`, `voci.json`): frasi scritte per il gioco e dette da voci sintetiche, preparate prima e chiuse nel file (`pipeline/voci.py`): il gioco non chiama nessun servizio. Modello Kokoro-82M di hexgrad, licenza Apache 2.0, con `kokoro-onnx`, MIT. Nessuna voce imita una persona vera.
- **Elicottero «Albatro», motovedetta «Procella», base operativa, aereo ammarato, attrezzi del soccorritore**: fatti da zero per questo gioco dai programmi `pipeline/elicottero3d.py`, `motovedetta3d.py`, `base3d.py` (con `base_sede.py`, `base_hangar.py`, `base_fuori.py`), `attrezzi3d.py`. Quadranti, etichette, insegne e schermi sono disegnati dal gioco (`src/quadri.js`). Nome, stemma e livrea del corpo di soccorso sono inventati, come le sigle sui mezzi e le targhe.
- **Gommone «Sterna», moto d'acqua «Guizzo», relitti delle chiamate (kayak, barca a vela in fiamme, peschereccio che affonda), oggetti alla deriva, albo dei soccorsi, bandierine del gran pavese, galloni ed encomi**: fatti da zero per questo gioco (`pipeline/gommone3d.py`, `pipeline/motoacqua3d.py`, `src/storie.js`, `src/indizi.js`, `src/gradi.js`). Gradi, galloni ed encomi sono inventati e non copiano quelli di nessun corpo vero.
- **Equipaggiamento dei soccorritori** (giubbotti, gilet, caschi, stivali, cinture, ginocchiere, coda e fascia per i capelli), **scaletta di recupero, pallone che raddrizza il gommone, figure e icone della lobby**: fatti da zero per questo gioco (`pipeline/equipaggio3d.py`, `src/figure.js`, `src/scaletta.js`, `src/vedetta.js`, `src/lobby.js`).
- **Navi, barche, porti, alberi, zattera**: modellati dai programmi in `pipeline/` e in `src/`.
- **Boschi mescolati, terrazze coltivate, campi di canna, nuvole basse, acqua di riva, nebbia, chiamate composte, officina**: fatti per questo gioco (`src/boschi.js`, `src/porto.js`, `src/chiamate.js`, `src/carriera.js`, `src/ritorno.js`).
- **Mappe di Skarvøy e Baia Coralina** (`porto_nord.json`, `porto_tropici.json`, `alb_*`, `mat_*`, `monti_nord.webp`, `vita_punti_*`, `gente/t*`): vengono dal gioco di pesca dello stesso proprietario. Superfici da fotografie Poly Haven e ambientCG, CC0, o disegnate; case, alberi e montagne fatti dai programmi `mondo_nord.py`, `mondo_tropici.py`, `verde_*.py`, `nord_monti.mjs`; persone MakeHuman, CC0. I luoghi sono inventati.
- **Rotori e turbine** (`suoni/mezzi.mp3`): due registrazioni Freesound CC0, numero 187678 di qubodup e numero 500373 di waxsocks.
- **Altri suoni**: Freesound CC0 (raccolta FSD50K) e National Park Service, pubblico dominio: elenco completo in `suoni/FONTI.txt`. Musica e altri effetti sono generati dal gioco.

Non sono incluse le voci registrate del gioco di pesca: alcune hanno una licenza non commerciale.

Per le cose nuove: solo CC0, pubblico dominio o licenze che permettono l'uso commerciale, segnando qui fonte e licenza.
