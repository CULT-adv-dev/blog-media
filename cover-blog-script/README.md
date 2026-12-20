# Script delle cover del blog CULT adv (modello chiaro, 20/12/2026)
- `cover.py` impaginazione e sei cover iniziali, `lib.py` 50 illustrazioni, `tutte.py` generazione da `dati.txt`.
- Prima: `npm i @fontsource/plus-jakarta-sans` e variabile `NM=<percorso node_modules>`.
- Riga di `dati.txt`: `id|categoria|prima riga/*seconda riga|sottotitolo|motivo|icona|etichetta 1|etichetta 2`.
- `tutte.py` legge anche `posts.json`: elenco di oggetti con almeno `id` e `slug`. Uso: `python3 tutte.py <id>`; risultato in `out/<id>.jpg`.
