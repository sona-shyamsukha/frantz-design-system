# Frantz kampanjeportal – prototype og designsystem

Ingen installasjon. Ingen byggesteg. Bare HTML, CSS og JavaScript.

## Slik åpner du den

Åpne et terminalvindu i denne mappen og kjør:

```
python3 -m http.server 8080
```

Gå så til http://127.0.0.1:8080/

Bruk en lokal server, ikke dobbeltklikk på filene. Noen sider leser data med `fetch`, og det virker ikke fra `file://`.

## Hva ligger her

| Fil eller mappe | Hva |
|---|---|
| `index.html` | Startside med lenker til alt |
| `portal/login.html` | Start på portalen (demo-bruker Kari Hansen, Nordlys Rekruttering AS) |
| `portal-redesign.html` | Oversikt over alle sidene i portalen |
| `style-guide.html` | Tokens: farger, typografi, ikoner, avstand, regler |
| `component-library.html` | Alle komponenter med forhåndsvisning og kode |
| `kom-i-gang.html` | Slik tar du designsystemet i bruk i et eget prosjekt |
| `losninger.html` | Alle funn fra intervjuene, med status og hvor de er løst |
| `frantz-ds.css` | Én fil som henter inn hele designsystemet |
| `tokens/`, `styles/` | Farger, typografi, layout |
| `components/` | CSS per komponent, og felles JavaScript i `components/js/` |
| `portal/` | Alle sidene i portalen |
| `portal/data/` | Demo-data (kampanjer, pakker, rapporter, stillinger) |
| `assets/` | Logo, kanalikoner og eksempelbilder |

## Ta i bruk designsystemet

```html
<link rel="stylesheet" href="frantz-ds.css">
<script src="components/js/interactions.js" defer></script>
```

Ikoner er Lucide (MIT-lisens), lagt inn som CSS-masker:

```html
<span class="icon-lucide icon-lucide--house" aria-hidden="true"></span>
```

## Faste regler

- Marineblå er hovedfargen. Oransje (amber) brukes til én hovedhandling per skjerm. Aldri hvit tekst på oransje.
- Knapper er helt runde. Felt har 8 px hjørner, paneler 12 px, kort 16 px.
- Sidetitler: Montserrat 700. Overskrifter og etiketter: 600. Brødtekst: 400.

Se `../utviklernotater.md` for hva som bare er demo, og hva som må bygges på ordentlig.
