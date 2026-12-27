# Compito: rifinire i modelli 3D dei quattro mezzi di soccorso

Lavori dentro un progetto che funziona già: «Soccorso in mare», un gioco 3D nel browser. Il proprietario è italiano e non è un programmatore: scrivigli sempre in italiano semplice, lavora in autonomia, consegna solo cose complete e provate, e di' chiaramente quello che non sei riuscito a provare.

Prima di toccare qualcosa leggi, in quest'ordine: `AGENTS.md` (regole, comandi, cose da non rompere), `PROMPT.md` (cosa vuole il proprietario), `GUIDA_TECNICA.md` capitoli «5 bis» e «6» (mezzi e modelli).

## Lo scopo
Il proprietario vuole mezzi di soccorso iper realistici, belli anche da vicino e da dentro. I quattro mezzi ci sono e funzionano: adesso vanno arricchiti di particolari, senza cambiare come si gioca.

| Mezzo | Triangoli oggi (vicino / lontano) | Dove si lavora |
|---|---|---|
| Gommone «Sterna» G-02, 6,8 m | circa 55.000 / 14.000 | `pipeline/gommone3d.py` |
| Moto d'acqua «Guizzo» M-03, con barella galleggiante a rimorchio | circa 21.000 / 5.500 | `pipeline/motoacqua3d.py` |
| Motovedetta «Procella» S-17, 17 m | circa 339.000 / 89.000 | `pipeline/motovedetta3d.py`, `motovedetta_esterni.py`, `motovedetta_interni.py` |
| Elicottero «Albatro» A-04, 13 m | circa 336.000 / 92.000 | `pipeline/elicottero3d.py`, `elicottero_esterni.py`, `elicottero_interni.py` |

I modelli non sono file disegnati a mano: li scrivono quei programmi Python, tutti per formule, con gli attrezzi di `pipeline/mezzi_kit.py` e `pipeline/interni_kit.py`. Si lavora nei programmi e poi si rigenera il file `.json` che il gioco carica. Non modificare i `.json` a mano e non sostituirli con modelli scaricati: perderebbero la luce cotta, le trame e l'usura che hanno tutti gli altri.

## Ordine di lavoro
1. Prepara l'ambiente come dice `AGENTS.md` e controlla che il progetto, così com'è, passi le prove (`bash strumenti/controlla.sh`, `node strumenti/partita.cjs`). Se qualcosa non parte, fermati e dillo.
2. Fai l'inventario. Per ogni mezzo fotografa il modello da solo con `node strumenti/vetrina.cjs`: fuori dai quattro lati e dall'alto, da vicino i posti di chi guida e i punti dove si lavora (verricello, varco di recupero, consolle, barella), e per elicottero e motovedetta anche dentro. Leggi il programma del mezzo. Scrivi l'elenco di quello che c'è già e di quello che manca o è povero. Tieni le fotografie «prima»: servono per il confronto.
3. Lavora un mezzo alla volta, in quest'ordine: gommone, moto d'acqua, motovedetta, elicottero. I primi due sono i più semplici ed è lì che il lavoro rende di più. Motovedetta ed elicottero sono già ricchi, fuori e dentro: lì servono rifiniture, non rifacimenti.
4. Dopo ogni mezzo: rigenera il file definitivo (senza `veloce`), rifai le fotografie dalle stesse viste, guardale con occhio severo, fai le prove, salva il lavoro (un salvataggio per mezzo, così si può tornare indietro) e scrivi al proprietario due righe su cosa è cambiato.

Apri e guarda davvero le fotografie. Se in questo ambiente non puoi vedere le immagini, dillo subito al proprietario: senza guardarle questo lavoro non si può fare bene.

## Che cosa vuol dire «più particolari»
Sono idee da confrontare con l'inventario: non rifare quello che c'è già, scegli quello che manca e si vede.

- **Gommone**: fuoribordo completi (calandra, gambo, piastra, elica, staffe, tubi del carburante e dei comandi), consolle con strumenti veri (bussola, schermo, radio, interruttori, cordino di sicurezza), manette e volante rifiniti, tubolari con valvole, maniglie, rinforzi e toppe antiusura, bitta di rimorchio, golfare di prua, ombrinali, pagliolo antiscivolo, luci di via, lampeggiante, faro, antenna, ancora e cime in ordine, mezzo marinaio, pagaie, estintore, borsa di primo soccorso, barella.
- **Moto d'acqua**: sella con cuciture e cinghia, manubrio con leve, comandi e cordino di sicurezza, cruscotto, tappetini antiscivolo, bottazzo di gomma, golfare e gancio di traino, ugello dell'idrogetto con la paratia per la retromarcia, griglia di aspirazione, tappi, sfiati, chiusure del cofano; barella a rimorchio con maniglie, cinghie e cime di traino.
- **Motovedetta**: ancora e verricello di prua, bitte e passacavi, parabordi, gancio e cavo di rimorchio, rete di recupero al varco, mezzi marinai, salvagenti con boetta luminosa, fari, tromba, antenne, luci di via, porte stagne con leve, sfiati, scarichi, ombrinali, anodi, timoni e flap; dentro: sedili ammortizzati con cinture, corrimano, tavolo di carteggio, radio, dotazioni di soccorso.
- **Elicottero**: linee dei pannelli e rivetti, antenne, tubi di Pitot, luci di navigazione e anticollisione, maniglie, gradini, sportelli di manutenzione con chiusure, prese d'aria con griglie e scarichi, carrello con ammortizzatori, tubi dei freni e battistrada, verricello completo (tamburo, guida del cavo, gancio), testa del rotore con piatto oscillante, bielle e smorzatori, pale con puntali; dentro: cinture a quattro punti, pedaliere, pannello sopra la testa, consolle centrale, barella, zaini medici, postazione del verricellista.
- **Per tutti**: spigoli smussati, niente pezzi che si compenetrano, galleggiano in aria o tremolano perché sovrapposti; misure vere (un bullone è uno o due centimetri, una maniglia è fatta per una mano); materiali coerenti con le trame del gioco (gomma, metallo verniciato, acciaio, vetro); usura moderata; scritte in italiano corretto, fatte con il sistema delle etichette (`interni_kit.py`, disegnate da `src/quadri.js`).

I particolari fermi vanno nei pezzi che ci sono già (`det` fuori, `int` dentro); un pezzo nuovo con un nome suo serve solo se si deve muovere.

## Cosa non deve cambiare, e perché
- **La forma delle carene e i numeri `hu` e `k`** di motovedetta, gommone e moto d'acqua: il mare bagna e buca lo scafo con la stessa formula, se cambiano la barca non galleggia più giusta.
- **I nomi dei pezzi e i punti che il gioco legge dal file** (rotori, portelloni, verricello, fari, ciclico e collettivo, volante, manette, schermi, fogli delle scritte): prima di spostare, rinominare o togliere qualcosa cerca il nome in `src/`. Se sposti l'oggetto, aggiorna il suo punto.
- **Gli spazi delle persone**: sedili, comandi, portellone e verricello dell'elicottero, varco di recupero della motovedetta, barella della moto d'acqua. Le mani dei piloti seguono i comandi e il soccorritore esce dal portellone senza attraversare la fusoliera: un particolare nuovo non deve finire dentro una persona o sul suo percorso. Controllalo con fotografie nel gioco vero (`strumenti/foto.cjs`), con l'equipaggio a bordo.
- **La velocità**: il gioco deve restare a 60 fotogrammi al secondo sul computer del proprietario (Windows, finestra di circa 2090 × 990). Con la grafica software delle prove i fotogrammi non si misurano: tieni d'occhio i triangoli che il programma stampa alla fine. Limiti indicativi: gommone fino a 150.000 vicino e 30.000 lontano, moto d'acqua fino a 70.000 e 15.000, motovedetta ed elicottero non più del 15% sopra i numeri di oggi. I particolari minuti stanno solo nel livello vicino.
- **Nomi, stemmi e livree**: tutto inventato (Soccorso del Corvo, Albatro, Procella, Sterna, Guizzo). Niente corpi di soccorso veri, niente marche vere, nemmeno sui motori o sugli strumenti.
- **Il resto del gioco**: missioni, comandi, base, mare e salvataggi non fanno parte di questo compito.

Se un particolare non si può fare senza rompere una di queste cose, lascialo perdere e scrivilo nel riepilogo.

## Prove
Le prove automatiche controllano che il gioco funzioni, non che sia bello: la bellezza la controlli tu sulle fotografie.
Dopo ogni mezzo: `bash strumenti/controlla.sh`, `node strumenti/partita.cjs` (anche con `MONDO=1` e `MONDO=2` davanti), `node strumenti/fluido.cjs`, e `node strumenti/piedi.cjs` e `node strumenti/turno.cjs` perché alla base si vedono gli stessi modelli. Devono finire con TUTTO BENE, TUTTO FLUIDO. Se una prova non passa, sistemala o dillo: non consegnare con una prova rotta.

## Consegna
Alla fine prepara la cartella da pubblicare con `python3 strumenti/sito.py`, controllala con `node strumenti/vero.cjs eli`, e scrivi al proprietario, in italiano semplice:
- che cosa hai aggiunto a ogni mezzo, con le fotografie prima e dopo (digli il percorso completo dei file);
- i triangoli prima e dopo di ogni mezzo;
- che cosa non hai potuto provare, a partire dai fotogrammi al secondo sul suo computer: chiedigli di guardare il contatore in basso mentre gioca;
- come provarlo: nella cartella del gioco `python3 -m http.server 8000`, poi aprire `http://localhost:8000` nel browser.

Non pubblicare niente e non toccare il deposito `Francesco209177/peschereccio`: la pubblicazione la decide il proprietario.
