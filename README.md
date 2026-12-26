# Backline Tales

Sito personale di Vincenzo Zingaro, backliner: storie di riparazioni, modifiche e progetti dai tour, in italiano e in inglese.

## Struttura

- `index.html`, `chi-sono.html`, `attrezzi.html`, `storie/…`: pagine in italiano
- `en/…`: le stesse pagine in inglese
- `assets/style.css`: tutti i colori, i caratteri e gli stili
- `assets/site.js`: i filtri (pass dei tour, cassetta degli attrezzi)
- `assets/img/`: foto (pass, ritratto, foto delle storie)
- `build.py`: genera tutte le pagine da un'unica fonte (`python3 build.py`)

## Pubblicazione

Cloudflare Pages, collegato a questo repository. Nessun comando di build, cartella di output: la radice del repository.
Le pagine hanno ancora `noindex`: in `build.py` imposta `NOINDEX = False` quando il sito è pronto.
