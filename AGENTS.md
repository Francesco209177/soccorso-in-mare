# Regole del progetto (per Codex e per ogni altro agente)

«Soccorso in mare»: gioco 3D di soccorso nel browser. Una pagina sola, WebGL2, three.js r170 in locale.
Leggi `PROMPT.md` (cosa vuole il proprietario) e `GUIDA_TECNICA.md` (come funziona il motore) prima di toccare qualcosa.
`CLAUDE.md` contiene le stesse regole: se ne cambi una, cambiala in tutti e due i file.

## Con il proprietario
- È italiano e non è un programmatore: scrivigli sempre in italiano, con parole semplici e brevi.
- Lavora in autonomia. Fermati solo per quello che può decidere soltanto lui: soldi, account, pubblicazione, cambi importanti dell'idea.
- Consegna solo versioni complete e giocabili. Se una prova non passa o una cosa non sei riuscito a provarla, dillo chiaramente.
- Risultato iper realistico, ricco di dettagli, bello anche da vicino e da dentro, animazioni fluide senza scatti. Guarda davvero le fotografie prima di dire che una cosa è fatta.

## Cose vietate
- Il deposito `Francesco209177/peschereccio` è di un altro gioco: si può solo leggere. Mai scriverci, mai aprirci richieste, mai usare i suoi salvataggi (chiavi che cominciano con `tempesta`).
- Solo materiale libero (CC0, pubblico dominio, licenze che permettono anche la vendita), segnato in `LICENZE.md`. Niente servizi a pagamento o a crediti senza chiedere prima.
- La pagina non deve chiamare servizi esterni mentre si gioca.
- Nomi, stemmi, colori dei corpi di soccorso e marche dei mezzi sono inventati: niente Guardia Costiera vera, niente marchi veri.
- Niente scene crude.
- Testi del gioco in italiano corretto, senza trattini lunghi e senza emoji al posto delle icone.
- Non pubblicare e non creare depositi: lo decide il proprietario.

## Avvio (la prima volta)
```bash
python3 strumenti/prendi_dati.py     # dati pesanti delle tre mappe, circa 56 MB, scaricati in sola lettura
(cd strumenti && npm install)        # controllo dei nomi
bash strumenti/controlla.sh          # costruisce index.html; deve dire "sintassi ok" e "nomi ok"
node strumenti/partita.cjs           # dodici uscite giocate da sole: deve finire con TUTTO BENE
python3 -m http.server 8000          # per giocare in un browser vero: http://localhost:8000
```
Le prove usano Playwright con Chromium e la grafica software. Se `require('playwright')` non si trova:
`(cd strumenti && npm install --no-save playwright && npx playwright install chromium)`.
Se la rete è chiusa mentre lavori, metti questi comandi nella preparazione dell'ambiente.
Su Windows adatta i percorsi (`env\Scripts\python.exe`) e gli apici dei comandi.

## Come è fatto il codice
- Si lavora in `src/`. `index.html` e `prova/index.html` li scrive `src/build.py`: non si modificano a mano.
- `build.py` incolla i moduli in un solo script: niente `import`/`export`, niente nomi doppi al primo livello, mai un commento `//` in mezzo a una riga con più istruzioni (usa `/* */`).
- I dati dei modelli stanno nella cartella principale (`*.json`, `*.webp`); `strumenti/sito.py` prepara la cartella `sito/` da pubblicare.

## Modelli 3D dei mezzi
I modelli non sono disegnati a mano: li scrivono programmi Python, tutti per formule. Si cambia il programma e si rigenera il file; i `.json` non si toccano a mano.

| Mezzo | File caricato dal gioco | Programmi |
|---|---|---|
| Elicottero «Albatro» A-04 | `elicottero.json` | `pipeline/elicottero3d.py` + `elicottero_esterni.py` + `elicottero_interni.py` |
| Motovedetta «Procella» S-17 | `motovedetta.json` | `pipeline/motovedetta3d.py` + `motovedetta_esterni.py` + `motovedetta_interni.py` |
| Gommone «Sterna» G-02 | `gommone.json` | `pipeline/gommone3d.py` |
| Moto d'acqua «Guizzo» M-03 | `motoacqua.json` | `pipeline/motoacqua3d.py` |
| Base, aereo, attrezzi | `base.json`, `aereo.json`, `attrezzi.json` | `pipeline/base3d.py` (+ `base_sede.py`, `base_hangar.py`, `base_fuori.py`), `attrezzi3d.py` |

Attrezzi comuni: `pipeline/mezzi_kit.py` (forme, la `Pelle` che si taglia con funzioni di distanza, `scrivi()`), `interni_kit.py` (tasti, leve, strumenti, etichette), `raggi_luce.py` (ombra e luce delle lampade cotte nei vertici), `sub_kit.py`, `sub_esporta.py`.
Nel gioco li caricano e li muovono `src/mezzi.js`, `src/elicottero.js`, `src/vedetta.js`, `src/leggeri.js`, `src/plancia.js`; scritte e quadranti li disegna `src/quadri.js`, le trame `src/pezzi.js`.

Ambiente per rigenerare (una volta sola; le cartelle `env/`, `meshopt/` e `lavoro/` sono ignorate da git):
```bash
uv venv --python 3.13 env && uv pip install --python env/bin/python bpy==5.3.1 numpy scipy   # Blender come modulo Python
mkdir -p meshopt && (cd meshopt && npm init -y >/dev/null && npm install meshoptimizer@1.3.0)
```
Rigenerare e guardare:
```bash
# prova: scrive in lavoro/out senza toccare il gioco ("veloce" = ombre grossolane, solo per provare)
mkdir -p lavoro/out          # la cartella di uscita deve esistere già
env/bin/python pipeline/gommone3d.py lavoro/out lavoro/gom env/bin/python meshopt veloce
ALT=lavoro/out node strumenti/vetrina.cjs gommone '[["gom_prova",[-5.2,2.9,6.2],[0,0.7,-0.3],38]]' 1100 620
# definitivo: scrive gommone.json nella cartella del gioco (qualche minuto)
env/bin/python pipeline/gommone3d.py . lavoro/gom env/bin/python meshopt
```
Argomenti: cartella di uscita, cartella di lavoro, Python che ha `bpy`, cartella dove è installato `meshoptimizer`.
Alla fine il programma stampa peso del file, vertici e triangoli pezzo per pezzo, e i triangoli del livello lontano: sono i numeri da tenere d'occhio.
`vetrina.cjs` fotografa un modello da solo (nome, occhio, punto guardato, apertura): le immagini vanno in `strumenti/foto/`. `foto.cjs` fotografa la scena vera, `vivo.cjs` tiene una pagina aperta per provare in fretta. Assi dei modelli: x a sinistra, y in alto, z in avanti, misure in metri.

Da non rompere:
- La carena di motovedetta, gommone e moto d'acqua segue la stessa formula del mare (`hu`, `k` nel file): se cambi quei numeri la barca non galleggia più giusta.
- Ogni file porta anche punti e misure che il gioco legge (per esempio `ver` verricello, `far` faro, `moz` mozzo, `vol` volante, `man` manette, `sch` schermi, `fo` e `fe` fogli delle scritte) e pezzi con un nome: prima di spostare, rinominare o togliere, cerca il nome in `src/`.
- I pezzi hanno due livelli di dettaglio: i particolari minuti vanno nel livello vicino. Il gioco deve restare a 60 fotogrammi al secondo sul computer del proprietario.
- L'elicottero di riserva nell'hangar e la seconda moto d'acqua alla base usano gli stessi modelli.
- I fari stanno nel codice (`LUCI` in `src/vedetta.js`, `LU` in `src/leggeri.js`), la forma nei file `.json`: se alzi o allunghi un pezzo, una luce può restare dietro una parete e accenderla da vicinissimo. Dopo ogni modifica alla forma di un mezzo fai una fotografia di notte dal posto di guida e una da fuori: chi guida non deve restare abbagliato.

## Dopo ogni modifica
`bash strumenti/controlla.sh` e `node strumenti/partita.cjs` (con `MONDO=1` e `MONDO=2` davanti le altre due mappe).
Se hai toccato personaggi o vestiti guarda i ritratti di `node strumenti/gente.cjs`. Se hai aggiunto o cambiato una frase della radio `node strumenti/frasi.cjs` dice se le manca la voce (si registra con `pipeline/voci.py`, vedi la guida). Se hai toccato animazioni o telecamere anche `node strumenti/fluido.cjs`; i comandi a schermo `node strumenti/tremolii.cjs`; la base, il turno di guardia o il cammino a piedi `node strumenti/piedi.cjs` e `node strumenti/turno.cjs`.
Prima di pubblicare `python3 strumenti/sito.py` e `node strumenti/vero.cjs eli`.
Pubblicare: `git push origin main` per i sorgenti, `bash strumenti/pubblica.sh` per il sito (ramo `gh-pages`, quello che GitHub Pages mostra). Deposito `Francesco209177/soccorso-in-mare`; mai `peschereccio`.
