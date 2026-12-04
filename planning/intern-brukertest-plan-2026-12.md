# Intern brukertest – Frantz-portalen

Laget 03.12.2026. Utkast til Sona.

## Bakgrunn (fra e-posten)
- Tore sa ja 03.12: «dere kan begynne med den interne testen». Han vil ha en **foreløpig rapport før ferien**.
- Testen er intern hos Vokser og faktureres ikke.
- To kolleger som ikke kjenner Frantz-portalen. Funnet sammen med Barbro.
- Konkrete oppgaver, ikke «hva synes du om designet».
- Fokus: **Ny kampanje** og **kampanjesidene**. Resten av portalen er utenfor.
- Kundetestene (2 kunder + 1 sluttvalidering, ca. 45 min) kommer i januar. Denne testen er en tidlig sjekk før dem.

## Mål
Finne ut om en ny bruker klarer å:
1. lage og bestille en kampanje på egen hånd,
2. forstå hva som skjer etter bestilling,
3. se når en kampanje venter på dem, og hva de må gjøre,
4. lese hvordan en aktiv kampanje går.

## Praktisk
| | |
|---|---|
| Deltakere | 2 kolleger, én om gangen |
| Lengde | 40 min per test (5 intro, 25 oppgaver, 10 avslutning) |
| Hvor | Fysisk eller Teams med skjermdeling. Kamera på hvis mulig. |
| Roller | Sona leder. Barbro tar notater, hvis hun kan. |
| Opptak | Spør om lov. Bruk Teams-opptak eller Jamie. |
| Lenke | https://frantz-design-system.vercel.app/portal/dashboard.html (main, commit 8a40740) |
| Nettleser | Nytt privat vindu for hver deltaker. Da er kladder fra forrige test borte. |
| Passord | Logg inn for dem før testen starter. |

## Før testen (sjekkliste)
- [ ] Book 2 tider. Gjerne ikke rett etter hverandre (15 min pause til notater).
- [ ] Gå gjennom alle oppgavene selv én gang i et privat vindu. Sjekk at demodatene stemmer.
- [ ] Skriv ut eller del stillingsteksten (vedlegg A).
- [ ] Ha notatarket klart (vedlegg B).

## Manus

### Intro (5 min) – les høyt
> Takk for at du stiller opp. Vi tester portalen, ikke deg. Du kan ikke gjøre feil.
> Tenk høyt mens du jobber. Si hva du ser, hva du leter etter og hva du lurer på.
> Jeg svarer ikke på spørsmål underveis, for jeg vil se hva du gjør alene. Du kan alltid si «jeg gir opp».
> Det er en prototype. Noe virker ikke helt. Ingenting blir sendt eller bestilt på ordentlig.
> Er det greit at vi tar opp skjermen?

**Rolle:** Du jobber med HR i en bedrift. Dere bruker Frantz til å lage rekrutteringskampanjer i sosiale medier. Du er logget inn i portalen.

### Oppgaver (ca. 25 min)
Les én oppgave om gangen. Etter hver oppgave: «Hvor lett var det, fra 1 (veldig vanskelig) til 7 (veldig lett)?»

| # | Oppgave (les høyt) | Hva vi ser etter | Ferdig når |
|---|---|---|---|
| 1 | «Dere skal ansette en sykepleier. Lag en ny kampanje for stillingen. Bruk stillingsteksten.» | Finner de «Ny kampanje»? Limer de inn tekst, eller bruker de «Bruk utfyllingsmal»? Hvor stopper de? | Har fylt ut stillingen og gått videre |
| 2 | «Du vil ha annonser på Meta og LinkedIn, og kampanjen skal gå til søknadsfristen. Du vil bruke kr 10 000. Sørg for at kampanjen er satt opp slik.» | Finner de kanalvalget? Skjønner de hvordan periode og søknadsfrist henger sammen? Forstår de budsjettforslaget fra Frantz, og klarer de å endre det? | Kanaler, periode og budsjett stemmer |
| 3 | «Du vil lage annonsen selv, med et bilde og en kort tekst. Velg bilde fra mediebiblioteket, og bruk teksten under. Lag annonsen, og bestill kampanjen.» (Annonsetekst: «Bli sykepleier i hjemmetjenesten i Lillestrøm. Fast stilling, godt team og fri parkering. Søk innen 15. januar!») | Velger de «Lag annonsen selv»? Finner de mediebiblioteket og tekstfeltet? Forstår de forhåndsvisningen? Forstår de oppsummeringen («Se over kampanjen»), «Endre» og prisen? Blir de forvirret av godkjenningsvalget? (Godkjenning av leder testes ikke denne gangen.) | Ser «Takk, kampanjen er bestilt» |
| 4 | «Gå til Kampanjer. Er det noe du må gjøre der nå?» | Ser de «venter på deg» / den røde oppgaven? Finner de «Annonsene mangler» på Barnehagelærer Drammen? | Har funnet oppgaven og sagt hva de må gjøre |
| 5 | «Hvordan går det med kampanjen Sykepleier Oslo? Går det bra eller dårlig?» | Forstår de «Søk», kr per «Søk» og tid igjen? Kan de si om det er bra? | Har gitt et svar med tall |

Etter oppgave 3, spør muntlig: «Hva skjer nå? Hvem må gjøre noe, du eller Frantz?»

**Format:** Deltakeren har prototypen i fullskjerm og oppgavesiden (Claude-artifact) ved siden av. Oppgavesiden viser én oppgave om gangen, så de ikke leser videre.

### Avslutning (10 min)
1. Hva var lettest? Hva var vanskeligst?
2. Var det noe du ikke skjønte, et ord eller en knapp?
3. Var det noe du savnet?
4. Hvis du skulle bestille en kampanje i morgen, ville du gjort det her eller ringt Frantz? Hvorfor?
5. Beskriv portalen med tre ord.

## Hva vi måler
- **Fullført:** ja / med hjelp / nei, per oppgave.
- **Vanskelighet:** 1–7 per oppgave.
- **Stopp:** der de nølte mer enn ca. 10 sekunder, eller gikk feil vei.
- **Sitater:** korte, ordrett.
- **Alvor per funn:** Kritisk (kom ikke videre) / Alvorlig (kom videre med strev) / Liten (irritasjon eller ordvalg).

## Foreløpig rapport til Tore (før ferien)
Kort, 1–2 sider. Samme dag som siste test, eller dagen etter.
1. Hva vi testet, med hvem (ingen navn), og hvordan.
2. Tabell: oppgave, fullført, snittscore 1–7.
3. Topp 5 funn, med alvor og et forslag til endring.
4. Det som fungerte godt.
5. Begrensninger: bare 2 interne deltakere, ikke ekte kunder.
6. Neste steg: justeringer, så kundetestene i januar.

Husk: Tore ba også om «second opinion» fra en annen UX-ressurs etter brukertestene. Den gjelder kundetestene i januar, ikke denne.

---

## Vedlegg A – stillingstekst til deltakeren
> **Sykepleier, 100 % fast stilling – Hjemmetjenesten, Lillestrøm**
> Vi søker en sykepleier som liker å jobbe selvstendig og trives med varierte dager. Du får ansvar for pasienter i eget hjem, i et team på 14. Vi tilbyr turnus med hver tredje helg, fri parkering og gode faglige muligheter.
> Krav: norsk autorisasjon som sykepleier og førerkort klasse B.
> Søknadsfrist: 15. januar. Kontakt: avdelingsleder Kari Nilsen.

(Oppdiktet tekst. Lillestrøm er valgt så den ikke blandes med demokampanjen «Sykepleier Oslo».)

## Vedlegg B – notatark (ett per deltaker)
| # | Fullført (ja / hjelp / nei) | Score 1–7 | Hvor de stoppet | Sitat |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |


