# Regole del progetto

Gioco 3D di soccorso in mare nel browser. Leggi `PROMPT.md` per cosa costruire e `GUIDA_TECNICA.md` per come funziona il motore.

- L'utente è italiano e non è un programmatore: rispondi sempre in italiano, con parole semplici e brevi. Lavora in autonomia e consegna solo versioni complete e giocabili.
- Risultato iper realistico, ricco di dettagli, animazioni fluide. Guarda davvero le fotografie prima di dire che una cosa è fatta.
- Il deposito `Francesco209177/peschereccio` è di un altro gioco: si può solo leggere. Mai scriverci, mai usare i suoi salvataggi (chiavi `tempesta*`).
- Dopo ogni modifica: `bash strumenti/controlla.sh` e `node strumenti/partita.cjs` (dodici uscite; con `MONDO=1` e `MONDO=2` davanti le altre due mappe). Se hai toccato personaggi o vestiti guarda i ritratti di `node strumenti/gente.cjs`. Se hai aggiunto o cambiato una frase della radio `node strumenti/frasi.cjs` dice se le manca la voce (si registra con `pipeline/voci.py`, vedi la guida). Se hai toccato animazioni o telecamere anche `node strumenti/fluido.cjs`, se hai toccato i comandi a schermo `node strumenti/tremolii.cjs`, se hai toccato la base `node strumenti/piedi.cjs` e `node strumenti/turno.cjs` (questa anche dopo ogni modifica al turno di guardia o al cammino a piedi). Prima di pubblicare anche `python3 strumenti/sito.py` e `node strumenti/vero.cjs eli`. Se una prova non passa, dillo.
- Solo materiale libero (CC0, pubblico dominio, licenze commerciali libere), segnato in `LICENZE.md`. Niente servizi a pagamento senza chiedere prima. Nessuna chiamata a servizi esterni dalla pagina.
- Nomi, stemmi e livree dei corpi di soccorso sono inventati.
- Testi del gioco in italiano corretto, senza trattini lunghi e senza emoji al posto delle icone.
- `AGENTS.md` ripete queste regole per Codex e per gli altri agenti: se ne cambi una, cambiala in tutti e due i file.
