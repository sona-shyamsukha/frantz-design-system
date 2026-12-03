# Utviklernotater

Prototypen er en designsimulering, ikke en ferdig app. Den viser hvordan portalen skal se ut og oppføre seg. Alt under må bygges på ordentlig i det ekte produktet.

## Prototypen er designet, ikke koden

- Bruk sidene som fasit for utseende, tekst og flyt.
- Designsystemet (`frantz-ds.css`, `tokens/`, `components/`) kan gjenbrukes direkte.
- JavaScript-koden i `portal/` og `components/js/` er skrevet for å vise flyten. Den er ikke laget for produksjon.

## Dette er bare demo

**Fast dato.** Hele demoen lever på 30.09.2026, slik at datoene stemmer med eksempeldataene. Det styres av `window.FZ_I_DAG` øverst i `components/js/interactions.js`. Klokkeslettet er ekte.

**Demo-bruker.** Innlogget bruker er Kari Hansen, Nordlys Rekruttering AS. Alle personer, e-poster og telefonnumre er oppdiktet. Innlogging sjekker ikke passord.

**Eksempeldata.** Kampanjer, pakker, rapporter og stillinger ligger i `portal/data/`:
- `kampanjer.js` – alle kampanjer, status og «hvem har ballen» (`FZ_KAMPANJER`)
- `pakker.js` – kanaler med minste og største budsjett (`FZ_PAKKER`)
- `rapporter.js` – rapporttall
- `connect.js`, `frantz-data.js` – stillinger og kategorier

**Lagring i nettleseren.** Alt brukeren gjør, lagres bare i egen nettleser:
- IndexedDB: `frantzApprovalsV1` (godkjenninger), `frantzBrandV1` (firmaprofil, logo, farger), `frantzCampaignMaterialV1` (bestillinger og materiell)
- localStorage: `fzOrdre`, `fzSlettetKladd`, `fzKampanjeVisning2` (liste eller tavle), `fzApprovalChanged`, `frantz-std-bg`, `frantz-std-chip`, `frantz-std-logo`

Tøm nettleserdataene for å starte demoen på nytt.

**E-post og varsler er simulert.** Godkjenningslenker, e-poster og varsler virker bare i samme nettleser. Bruk «Se e-posten» for å teste flyten. Ingen e-post blir sendt.

**Tall i kalkulatoren** er illustrasjoner fra en demomodell (`components/js/reach-model.js`), ikke ekte prognoser.

## Dette må bygges på ordentlig

1. **Innlogging og tilganger.** Ekte brukere, roller og firmaer.
2. **Lagring på server.** Kampanjer, kladder, materiell, firmaprofil og godkjenninger.
3. **Godkjenning.** I dag sjekker ingen hvem som godkjenner. Ekte versjon trenger sikre lenker, utløpstid og sporing av hvem som svarte.
4. **E-post og varsler.** Sending av godkjenningsforespørsler, svar og påminnelser.
5. **Delte rapporter.** Lenker som virker på tvers av enheter, og som kan trekkes tilbake. Den lokale lagringen er ikke tilgangskontroll.
6. **Opplasting av filer.** Grense i prototypen er 10 MB per fil. Filer må lagres på server.
7. **Ekte tall.** Kampanjetall, «Søk», interessenter og sammenligning med kundens tidligere kampanjer.
8. **Arkiv.** Avsluttede kampanjer flyttes til arkivet 14 dager etter siste dag.

## Plassholdere som Frantz må bekrefte

- **Passordregler** på «Nytt passord»: de fire reglene er plassholdere.
- **Snittall** for å vise om et resultat er bra eller dårlig («vanlig for dere er …»).
- **Kanalen «Nettsteder og aviser»** er antatt å være BidTheatre i Frantz sitt system.

## Ikke en del av første versjon (MVP)

- Innboks for rådgiver (`portal/admin-innboks.html`) og AI-assistenten (`portal/assistent.html`). De viser en idé, men filtrene og saklisten virker ikke.
- Språkvalg løses i det ekte produktet, ikke i prototypen.
- Målgruppekategori og ISCO-kode hører bare til adminversjonen.

## Universell utforming

Designet er laget for WCAG 2.2 AA: kontrast, tastatur, fokus, skjermleser og mobil. Det må testes på nytt i det ekte produktet.
