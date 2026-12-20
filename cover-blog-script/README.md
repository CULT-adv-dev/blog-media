# Cover del blog CULT adv (modello chiaro, approvato da Antonio il 20/12/2026)
Sostituisce il vecchio stile scuro 1200x675, da non usare più. Formato 1536x1024 JPG.

## Creare una cover
Da questa cartella (servono Python, Pillow e Playwright con Chromium):

    python3 nuova.py --cat ST --titolo "Agenzia marketing/*digitale" --sotto "Come funziona la collaborazione nei primi 90 giorni." --motivo calen --icona users --chip1 "Primi 90 giorni" --chip2 "Ruoli chiari" --out /tmp/<nome-file>.jpg

- `--cat`: ST Strategia, NO Novità, DA Dati e misurazione, VE Vendite, AD Advertising, TO Strumenti, AI Intelligenza artificiale, LG Lead generation, PS Psicologia, BR Brand, SO Social media, CS Casi di successo, CU CULT adv, CO Contenuti, SEO.
- `--titolo`: `/` va a capo, ciò che segue `*` è verde, `¦` scrive una barra. 2-5 parole, con la frase chiave o il suo nucleo.
- `--sotto`: una frase sola, massimo 12 parole, fedele all'articolo. Niente numeri che non siano nell'articolo.
- `--motivo`: illustrazione (nome errato = elenco dei valori validi). Cambiarla rispetto alle ultime cover: vedi la quinta colonna di `dati.txt`.
- `--icona`: icona o sigla fino a 8 caratteri dentro l'illustrazione.
- `--chip1`, `--chip2`: 1-3 parole; `x:` davanti a chip1 o chip2 mette una croce al posto della spunta.

Guardare sempre il risultato: niente testo tagliato, etichette che coprono il titolo, refusi.
Colori solo #2CB466, #8EC641, nero, bianco e grigi. Logo originale `logo.png`, mai ridisegnato. Niente foto o immagini AI.

## Dopo il caricamento su WordPress
Se l'articolo ha già un'altra immagine in evidenza, salvare `featured_media` due volte: con un solo salvataggio l'immagine per i social resta quella vecchia. Se Upload Media va in timeout, cercare il file in libreria media prima di riprovare: spesso il caricamento è riuscito.

## Altri file
- `tutte.py` e `dati.txt`: generazione in blocco (richiede `posts.json` con `id` e `slug`).
- `vecchie-cover.json`: copertina precedente di ogni articolo, per un ripristino.
- `vecchie-immagini-social-yoast.json`: immagini social precedenti di 13 articoli del 2019 (percorso in uploads | id media).
- `doppioni-cancellati-2026-12-20.json`: copie doppie tolte dalla libreria media.
