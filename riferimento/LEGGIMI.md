# Moduli di riferimento

Sono i moduli del gioco di pesca così come funzionano lì. **Non sono montati** e da soli non girano: usano nomi del loro gioco (`U.net`, `ZONE`, `PG.eur`...). Servono per copiare idee, animazioni, pezzi di codice già rodati. Prima di portarne uno nella base, tieni solo quello che serve e chiudilo in una funzione sua. Il gioco completo si può provare qui: https://francesco209177.github.io/peschereccio/ (versione con tutto sbloccato: aggiungi `prova/`).

| File | A cosa può servire nel gioco di soccorso |
|---|---|
| `gioco.js`, `.css`, `.html` | partita completa: uscita, onde anomale, danni, conto finale, classifica, pannelli del porto |
| `lobby.js`, `.css` | menu iniziale con scena 3D viva, scelta del mondo e della partita: modello per la **sala operativa** |
| `missioni.js`, `.css` | missioni a capitoli con obiettivi, premi, avanzamento |
| `tutorial.js`, `.css`, `berto.js` | prima uscita guidata passo per passo; `berto.js` è un personaggio realistico seduto a bordo che parla e guarda |
| `mappa.js`, `.css`, `.html` | carta nautica apribile con posizione, rotta, scia, segni: modello per la **carta delle ricerche** |
| `malus.js`, `.css` | nebbia, fulmini a bordo, trombe marine, falle con pompa, avarie, incendio, tronchi e container alla deriva: i guai del mare |
| `equipaggio.js`, `.css` | otto marinai realistici da assumere, che lavorano in coperta, ricevono ordini, salgono di esperienza |
| `voci.js` | voci registrate, labbra che si muovono, sottotitoli, volume a parte (registrazioni non incluse) |
| `suono2.js` | suoni per situazioni nuove costruiti sopra `suono.js` (sott'acqua, allarmi, tensione) |
| `negozio.js`, `.css`, `bottega.js` | acquisti con anteprima 3D dentro una stanza vera, con il bottegaio che si muove: modello per l'**hangar dei mezzi** e l'equipaggiamento |
| `cantiere.js` | scelta e acquisto delle barche con confronto dei numeri |
| `viaggi.js`, `.css` | passaggio da un mondo all'altro |
| `riva.js`, `.css`, `.html`, `andatura.js` | camminare e correre in terza persona sul porto, urti con muri e gente, cammino naturale |
| `sub.js`, `manovre.js`, `abissi.js`, `.css`, `.html` | sommozzatore completo (nuoto, muta, bombole), ingresso in acqua all'indietro, risalita dalla scaletta, gioco sott'acqua: base per il **soccorritore in acqua** |
| `fondale.js` | mondo sott'acqua con relitti, luce, alghe |
| `mostri.js`, `bestie.js` | delfini, foche, capodogli, tartarughe, squali animati |
| `prova.js`, `prova.css`, `prova_avvio.js` | pannello per far succedere a comando qualsiasi cosa, usato nella pagina di prova con tutto sbloccato |

Dati per questi moduli: `python3 strumenti/prendi_dati.py elenco`.
