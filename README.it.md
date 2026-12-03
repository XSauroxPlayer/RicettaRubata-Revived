# Ricetta Rubata Revived

*[Read in English](README.md)*

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/xsauroxplayer)

![Menu principale](docs/menu.png)

**Alla ricerca della ricetta rubata** è il platform 2D che Ferrero e Ubi Soft Italia regalavano nel 2001-2002
per promuovere Kinder Fetta al Latte, Kinder Paradiso e Kinder Pinguì. Uscì in quattro episodi separati, uno
per mondo:

- *La Giungla Tenebrosa*
- *La Montagna Misteriosa*
- *La Fabbrica Spaziale*
- *Fresh Adventure, La Valle Magica*

Questo progetto riunisce i quattro episodi in **un unico gioco che gira su Windows 10 e 11**, a schermo
intero senza bordi, ingrandito sul tuo monitor mantenendo le proporzioni originali 4:3.

![I quattro mondi](docs/worlds.png)

## Come giocare

1. Scarica `RicettaRubata-Revived.zip` dalla pagina [Releases](../../releases) ed estrailo.
2. Avvia `JR_FERRERO.exe`.

Nel menu principale, i pulsanti dei boss a sinistra aprono i quattro mondi:

| Pulsante | Mondo |
|---|---|
| 1. Gorilla | La Giungla Tenebrosa |
| 2. Polpo pirata | Fresh Adventure, La Valle Magica |
| 3. Yeti | La Montagna Misteriosa |
| 4. Robot | La Fabbrica Spaziale |

| Tasto | Azione |
|---|---|
| Frecce sinistra/destra | Cammina |
| Freccia giù | Abbassati |
| `A` | Salta |
| `S` | Lancia palle di neve |
| `D` | Cambia personaggio |
| `Esc` | Torna al menu (dal menu: titoli di coda e uscita) |

`Alt+Invio` passa dallo schermo intero alla finestra e viceversa. Le opzioni grafiche sono in `ddraw.ini`,
oppure in `cnc-ddraw config.exe`.

## Come funziona

I quattro episodi sono in realtà un solo gioco venduto a pezzi. Usano tutti lo stesso motore
(`JR_FERRERO.exe`, *JR_Engine 1.018*, 2D DirectDraw a 800x600 e 16 bit) e gli stessi dati. Ogni pacchetto
contiene già sprite, suoni e pulsanti del menu di tutti i mondi; l'unica cosa che aggiunge è la propria
mappa, `GData\Maps\WeltN.*`.

Esistono due build del motore:

- **v1**, usata da Giungla e Montagna;
- **v2**, usata da Fabbrica e Valle. Il codice delle due copie v2 è identico; cambia solo l'icona.

La v2 conosce i nomi dei file di tutti e quattro i mondi e carica le mappe v1 senza modifiche. Il gioco
unificato è quindi motore e dati della Valle Magica, più le altre tre mappe. Con tutte e quattro le mappe
presenti, il menu abilita tutti i mondi. Nessun file del gioco viene modificato.

Da solo, il motore del 2001 porta il desktop a 800x600 e perde le superfici quando perde il focus.
[cnc-ddraw](https://github.com/FunkyFr3sh/cnc-ddraw) sostituisce DirectDraw e disegna il gioco, ingrandito,
dentro una finestra senza bordi. È configurato con `windowed=true`, `fullscreen=true`, `maintas=true` e
`renderer=auto` (OpenGL).

## Ricostruirlo dai pacchetti originali

Servono Python 3 e i quattro pacchetti originali nella cartella del repository: i due CD InstallShield
(`DATA1.HDR` + `DATA*.CAB`) e i due `.exe` autoestraenti ACE. Poi esegui:

```
python tools/build.py
```

Lo script trova i pacchetti da solo e li estrae senza eseguire gli installer originali:

- **archivi ACE:** [acefile](https://github.com/droe/acefile) (BSD), incluso nel repository;
- **CAB di InstallShield 6:** `tools/is6extract.py`, un piccolo estrattore scritto per questo progetto.

Scrive il gioco in `dist\Alla ricerca della ricetta rubata\` e l'archivio della release in
`dist\RicettaRubata-Revived.zip`. Scarica cnc-ddraw 7.1.0.0 da GitHub.

Durante l'estrazione compaiono quattro avvisi "MD5/size mismatch" su `Setup.exe`, `Setup.ini` e
`setup.inx`. Sono file dell'installer, non del gioco, e non vengono usati. Tutti i file del gioco superano la
verifica MD5.

## Crediti e licenze

- Gioco, personaggi, grafica, musica e marchi: © 2001-2002 Ferrero e Ubi Soft Entertainment.
- cnc-ddraw: © FunkyFr3sh, licenza MIT (inclusa nella release come `cnc-ddraw LICENSE.txt`).
- acefile: © Daniel Roethlisberger, licenza BSD a 2 clausole (`tools/third_party/acefile/LICENSE.md`).
- Gli script di build in `tools/`: licenza MIT, vedi [LICENSE](LICENSE).

## Supporto

Questo progetto è gratuito. Se ti è utile, puoi [offrirmi un caffè su Ko-fi](https://ko-fi.com/xsauroxplayer).
