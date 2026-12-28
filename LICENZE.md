# Da dove viene il materiale

Tutto quello che sta nel pacchetto è libero e si può usare anche in un gioco in vendita.

- **Codice**: scritto per il gioco di pesca, dello stesso proprietario. `librerie/three.module.min.js`: three.js r170, licenza MIT (`librerie/LICENZA-three.txt`).
- **Caratteri** Barlow e Barlow Condensed: licenza OFL (`librerie/LICENZA-barlow.txt`).
- **Superfici, cielo, oggetti scansionati**: Poly Haven e ambientCG, CC0.
- **Persone**: MakeHuman e Human Base Meshes di Blender Studio, CC0; movimenti Mesh2Motion, CC0; barbe, divise, accessori fatti dai programmi in `pipeline/`.
- **Elicottero «Albatro», motovedetta «Procella», base operativa, aereo ammarato, attrezzi del soccorritore**: fatti da zero per questo gioco dai programmi `pipeline/elicottero3d.py`, `motovedetta3d.py`, `base3d.py` (con `base_sede.py`, `base_hangar.py`, `base_fuori.py`), `attrezzi3d.py`. Quadranti, etichette, insegne e schermi sono disegnati dal gioco (`src/quadri.js`). Nome, stemma e livrea del corpo di soccorso sono inventati, come le sigle sui mezzi e le targhe.
- **Gommone «Sterna», moto d'acqua «Guizzo», relitti delle chiamate (kayak, barca a vela in fiamme, peschereccio che affonda), oggetti alla deriva, albo dei soccorsi, bandierine del gran pavese, galloni ed encomi**: fatti da zero per questo gioco (`pipeline/gommone3d.py`, `pipeline/motoacqua3d.py`, `src/storie.js`, `src/indizi.js`, `src/gradi.js`). Gradi, galloni ed encomi sono inventati e non copiano quelli di nessun corpo vero.
- **Equipaggiamento dei soccorritori** (giubbotti, gilet, caschi, stivali, cinture, ginocchiere, coda e fascia per i capelli), **scaletta di recupero, pallone che raddrizza il gommone, figure e icone della lobby**: fatti da zero per questo gioco (`pipeline/equipaggio3d.py`, `src/figure.js`, `src/scaletta.js`, `src/vedetta.js`, `src/lobby.js`).
- **Navi, barche, porti, alberi, zattera**: modellati dai programmi in `pipeline/` e in `src/`.
- **Mappe di Skarvøy e Baia Coralina** (`porto_nord.json`, `porto_tropici.json`, `alb_*`, `mat_*`, `monti_nord.webp`, `vita_punti_*`, `gente/t*`): vengono dal gioco di pesca dello stesso proprietario. Superfici da fotografie Poly Haven e ambientCG, CC0, o disegnate; case, alberi e montagne fatti dai programmi `mondo_nord.py`, `mondo_tropici.py`, `verde_*.py`, `nord_monti.mjs`; persone MakeHuman, CC0. I luoghi sono inventati.
- **Rotori e turbine** (`suoni/mezzi.mp3`): due registrazioni Freesound CC0, numero 187678 di qubodup e numero 500373 di waxsocks.
- **Altri suoni**: Freesound CC0 (raccolta FSD50K) e National Park Service, pubblico dominio: elenco completo in `suoni/FONTI.txt`. Musica e altri effetti sono generati dal gioco.

Non sono incluse le voci registrate del gioco di pesca: alcune hanno una licenza non commerciale.

Per le cose nuove: solo CC0, pubblico dominio o licenze che permettono l'uso commerciale, segnando qui fonte e licenza.
