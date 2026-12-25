# Soccorso in mare: cosa voglio che costruisci

Voglio un gioco 3D che si gioca nel browser, in cui si salvano persone in mezzo al mare. Lo costruisci tu, partendo dalla cartella in cui sta questo file.

Ho già un gioco di pesca fatto con Claude, bellissimo, a cui tengo molto (https://francesco209177.github.io/peschereccio/). Da lì ho fatto prendere l'acqua, le tempeste e un po' dell'ambientazione. Tutto il resto cambia: questo è un altro gioco.

## 1. L'idea

- Siamo sempre in mare, ma non si pesca: si salvano persone in difficoltà, spesso dentro una tempesta.
- Servono **diversi tipi di navi, elicotteri, aerei e molti altri mezzi e oggetti** di soccorso.
- Deve essere **iper realistico**: mare, mezzi, persone, luci, suoni. È la cosa a cui tengo di più.
- La tempesta, che nel gioco di pesca era il pericolo da evitare, qui è il motivo per uscire.

## 2. Da dove parti

La cartella contiene una base che funziona già. Per farla partire:

```bash
python3 strumenti/prendi_dati.py      # scarica i dati pesanti (36 MB) dal deposito pubblico del gioco di pesca, in sola lettura
python3 src/build.py                  # costruisce index.html
node strumenti/partita.cjs            # gioca da sola una missione intera: deve finire con TUTTO BENE
```

Se i dati non si scaricano, chiedimi il file `soccorso-dati.zip` e scompattalo dentro la cartella.

Leggi `GUIDA_TECNICA.md` prima di toccare il codice: spiega il motore, i ganci, le prove e le trappole già incontrate. In `riferimento/` ci sono i moduli del gioco di pesca da cui copiare idee e pezzi; in `pipeline/` i programmi con cui sono stati fatti modelli, persone e porti.

**Cosa c'è già e funziona**

- Il mare: onde fino a più di dieci metri, schiuma, scie, onde anomale, trasparenza, riflessi. Provato anche visto dall'alto, da 60 a 500 metri.
- Cielo, pioggia, fulmini, foschia, giorno, sera, notte, tramonto.
- Un porto ligure intero con paese, castello, fari, gente e barche che si muovono. Altri due porti (fiordo norvegese e isola tropicale) si scaricano quando servono.
- Una nave di 22 metri con plancia arredata e una motobarca di 6 metri, tutte e due guidabili. Sono **segnaposto**: vanno sostituite con mezzi di soccorso veri.
- Altre barche che galleggiano davvero sulle onde, vanno alla deriva, si sbandano, affondano: dal gommone al traghetto di 32 metri, fino a una dozzina insieme.
- Zattera con tre naufraghi, razzi, fumo, lancio della cima, recupero dalla scaletta, coperte.
- Persone realistiche con scheletro, mani che afferrano, viso che si muove.
- Suoni del mare, del vento, dei motori, del porto, della radio.
- Un piccolo gioco di partenza: porto, chiamata, ricerca, recupero, rientro, esito.

**Cosa manca**: tutto quello che vola, il verricello, le persone in acqua una per una, i mezzi di soccorso veri, la base operativa, le missioni.

## 3. Regole da non rompere

1. **Non toccare il gioco di pesca.** Il deposito `Francesco209177/peschereccio` si può solo leggere: niente modifiche, niente caricamenti, niente richieste. I due giochi avranno indirizzi e salvataggi diversi.
2. Il gioco nuovo sta in un deposito GitHub **suo**. Quando sei pronto a pubblicare chiedimi di crearlo e spiegami con parole semplici cosa devo premere, anche per accendere GitHub Pages. Poi a ogni versione nuova aggiorna quello e dammi sempre lo stesso link.
3. Solo materiale libero: CC0, pubblico dominio o licenze che permettono anche la vendita, segnato in `LICENZE.md`. Niente servizi a pagamento o a crediti senza chiedermelo prima.
4. La pagina non deve chiamare servizi esterni mentre si gioca.
5. Nomi, stemmi, colori dei corpi di soccorso e marche dei mezzi sono **inventati**: niente Guardia Costiera vera, niente marchi veri.
6. Niente scene crude. Se si arriva tardi lo raccontano la radio e il diario di bordo.
7. Per ora solo computer. Telefono e app ci pensiamo dopo.

## 4. Come si gioca

Questa è una proposta nata parlando con la chat del gioco di pesca. Usala come punto di partenza; se hai un'idea migliore, dimmela.

**Una missione tipica**

1. Arriva una **chiamata** alla radio, con un punto approssimativo e poche informazioni.
2. Si sceglie **con cosa uscire**: ogni mezzo ha velocità, autonomia, limiti di vento e di onda.
3. **Ricerca**: vento e corrente spostano chi è in acqua, quindi il punto va ragionato. Aiutano radar, faro, termocamera, fischietto, lucetta sul giubbotto, razzi. Fra onde di sette metri una testa si vede solo per un attimo.
4. **Avvicinamento**: la parte da brividi. Stare fermi con l'elicottero sopra le onde mentre il vento spinge, oppure mettere la nave di traverso per fare riparo.
5. **Recupero**: si sceglie chi prendere per primo e come (verricello, cestello, scaletta, cima, gommone).
6. **Cure e rientro**: coperta termica, ossigeno, e via verso la piazzola o il molo.

**Il tempo è il freddo.** Niente cronometro finto: ogni persona ha una temperatura che scende secondo acqua, onde, vestiti e giubbotto. Prima è lucida e si aggrappa, poi è confusa, poi non risponde e deve andarla a prendere il soccorritore.

**Mezzi** (in ordine di importanza): motovedetta che si raddrizza da sola; elicottero con verricello; gommone veloce e moto d'acqua per scogli e bassi fondali; aereo che cerca dall'alto e lancia zattere, fumogeni e boe luminose; nave d'altura con piazzola, gru, rimorchio e cannoni ad acqua; droni; più avanti idrovolante e hovercraft.

**Oggetti**: imbracatura, cestello, barella, salvagente a cima, lanciasagole, zattera autogonfiabile, boa luminosa, fumogeni, razzi, faro, termocamera, visore notturno, megafono, pompa, cavo da rimorchio, schiuma, coperte termiche, defibrillatore.

**Storie**: uomo a mare di notte; barca a vela disalberata; peschereccio che affonda; bagnante portato al largo da un materassino; ragazzi bloccati sugli scogli; traghetto con incendio a bordo; aereo da turismo ammarato; mercantile alla deriva verso la costa.

## 5. In che ordine

Il rischio più grande è fare tanti mezzi tutti mediocri. Preferisco **pochi, fatti benissimo**. Ogni tappa deve essere una versione completa e giocabile.

### Tappa 1: una missione di prova perfetta

«Uomo a mare, di notte, in burrasca», da giocare **con l'elicottero oppure con la motovedetta**.

- **Elicottero nuovo**, modellato con la stessa cura delle barche: esterno, cabina vista da dentro, pale che girano e si sfocano, luci, faro di ricerca, portellone con il verricellista.
- **Volo** che si impara in un minuto ma resta impegnativo: peso, inerzia, raffiche, effetto suolo. Un aiuto per stare fermi, che si può spegnere. Tastiera e mouse; il gamepad è gradito.
- **Verricello**: il soccorritore scende appeso a un cavo che dondola davvero, entra in acqua, nuota fino alla persona, la aggancia e risalgono insieme. Se l'onda scende il cavo tira, se sale si allenta.
- **Vento delle pale** sull'acqua: cerchio schiacciato, spruzzi, pioggia che turbina nel faro.
- **Persona in acqua** realistica: galleggia col giubbotto, sale e scende con le onde, si sbraccia, chiama, si stanca.
- **Motovedetta di soccorso** nuova al posto della nave segnaposto, con il recupero dal bordo rifatto sulle sue misure.
- **Piazzola** nel porto da cui si parte e su cui si atterra.
- **Una seconda pagina di prova** (`/prova/`) con salvataggio a parte, dove posso far succedere tutto a comando: mare, ora, mezzo, situazione.

È finita quando la gioco dall'inizio alla fine con tutti e due i mezzi, senza scatti e senza errori, da un link.

### Tappa 2: la base e le prime storie
Sala operativa con le chiamate, hangar e pontile dove si vedono i mezzi, equipaggio, avanzamento, quattro o cinque missioni diverse, gommone e moto d'acqua.

### Tappa 3: l'aereo
Ricerca dall'alto con un percorso da disegnare sulla carta, lancio di zattere e segnali, più mezzi che collaborano.

### Tappa 4: la nave grande
Piazzola in mezzo al mare, rimorchio, incendi, evacuazione di un traghetto.

### Tappa 5
Droni, altri mezzi, gli altri due porti, voci, prima uscita guidata.

Dopo la Tappa 1 ne parliamo insieme.

## 6. La qualità che mi aspetto

Nel gioco di pesca ho dovuto far rifare più volte queste cose. Falle bene subito:

- **Animazioni** fluide, senza scatti né salti fra una e l'altra. Niente di statico: a bordo tutto si muove col mare e col vento.
- **Mani** che stringono davvero le cose, polsi non storti, persone che camminano in modo naturale, visi vivi.
- **Mezzi diversi davvero** fra loro: forma, dimensioni, suono, comportamento. Belli anche da vicino e dentro.
- **Menu chiari**: si deve capire subito cosa fa ogni cosa.
- **Difficoltà** vera: non deve essere troppo facile.
- **Fluidità**: gioco su PC Windows con il browser Brave, schermo largo circa 2090×990. Il gioco di pesca mi gira intorno ai 140 fotogrammi al secondo: non scendere mai sotto i 60.

## 7. Come lavorare con me

- Parlami in italiano, con parole semplici: non sono un programmatore.
- Decidi tu e vai avanti in autonomia. Fermati solo per quello che posso decidere soltanto io: soldi, account, pubblicazione, cambi importanti dell'idea.
- Dammi solo versioni complete, con il link per provarle. Mentre lavori bastano due righe ogni tanto.
- Prova quello che fai e **guarda le fotografie con occhio severo**, come farei io, prima di dirmi che è pronto. Se qualcosa non sei riuscito a provarlo, dimmelo chiaramente.

Comincia dal punto 2: fai partire la base, leggi la guida, poi lavora alla Tappa 1.
