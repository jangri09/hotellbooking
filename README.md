# Hotellbooking

Et terminalbasert bookingsystem for et hotell, skrevet i Python som skoleoppgave. Programmet lar en bruker opprette og avbestille rombookinger, og se oversikt over bookinger. Alt lagres i JSON-filer, slik at ingenting forsvinner når programmet avsluttes.

## Hva programmet gjør

Programmet startes med en meny som styres med piltaster og Enter. Menyen har tre valg:

- **Opprett booking:** Brukeren skriver inn navn, velger innsjekk- og utsjekk-dato i en kalender (med piltaster) og velger romtype (enkeltrom, dobbeltrom eller suite). Programmet finner det første ledige rommet av den typen i perioden, beregner prisen for oppholdet og lagrer bookingen.
- **Avbestill booking:** Brukeren skriver inn booking-ID. Bookingen markeres som avbestilt, og rommet blir ledig igjen i perioden.
- **Vis bookinger:** Brukeren kan vise alle bookinger, bookinger for en bestemt gjest, eller bookinger i en valgt periode.
- **Avslutt:** Brukeren kan avslutte programet

Hotellet har 20 rom: 10 enkeltrom (101-110), 8 dobbeltrom (111-118) og 2 suiter (119-120). Rommene lages første gang programmet kjøres, og leses fra fil etter det.

## Slik starter du programmet

Krav:

- Python 3.10 eller nyere
- Windows (se _Begrensninger_ under)

Åpne en terminal i prosjektmappen (der `main.py` ligger) og kjør:

```
python main.py
```

Bruk piltaster opp og ned for å velge i menyene, venstre og høyre for å flytte i kalenderen, Enter for å velge og Esc for å avbryte.

## Slik kjører du testene

Installer pytest én gang:

```
pip install pytest
```

Kjør så fra prosjektmappen (ikke fra inne i `tests/`):

```
pytest
```

Testene dekker logikken i klassene og funksjonene (prisberegning, ledighet, avbestilling, lagring og lesing av filer), ikke menyen. De inneholder normaltilfeller, grenseverdier og ugyldig input.

## Mappestruktur

```
hotellbooking/
├── main.py             # starter programmet
├── README.md
├── data/
│   ├── rom.json        # lagrede rom
│   └── booking.json    # lagrede bookinger
├── src/
│   ├── rom.py          # Rom og subklassene EnkeltRom, DobbeltRom og Suite
│   ├── booking.py      # Booking-klassen
│   ├── hotell.py       # Hotell-klassen: holder lister over rom og bookinger
│   ├── lagring.py      # leser og skriver JSON, og finner ledige rom
│   └── meny.py         # terminalmeny, kalender og input fra brukeren
└── tests/              # pytest-tester
    ├── test_hotell.py  # Teste hotell-klassen
    ├── test_lagring.py # Teste lagring funksjoner
    └── test_rom.py     # Teste rom-klasse
```

Hver fil har ett ansvarsområde. Klassene inneholder logikken, `lagring.py` er den eneste som vet om filer, og `meny.py` er den eneste som bruker `input()` og `print()` til brukerkontakt. Det gjør at logikken kan testes uten menyen.

## Hvordan programmet er bygget

**Objektorientering.** `Rom` er hovedklassen, med tre subklasser: `EnkeltRom`, `DobbeltRom` og `Suite`. Alle overstyrer eller arver metoden `beregn_pris()`, som gir ulikt resultat avhengig av romtype: enkeltrom koster grunnprisen per natt, dobbeltrom har et tillegg på 200 kr og suite et tillegg på 500 kr. `Booking` representerer én booking, og `Hotell` holder listene over rom og bookinger.

**Ledighet.** Et rom er ledig i en periode hvis ingen aktive (ikke avbestilte) bookinger på rommet overlapper perioden. To perioder overlapper når den ene starter før den andre slutter, og omvendt. Utsjekk- og innsjekk-dag kan derfor være samme dag.

**Lagring.** Rom og bookinger lagres som JSON i `data/`. Ved oppstart leses filene inn i lister i minnet. Når en booking opprettes eller avbestilles, skrives endringen til fil. Datoer lagres som tekst (`ÅÅÅÅ-MM-DD`) og gjøres om til `date`-objekter ved innlesing.

**Inputvalidering og feilhåndtering.** All input fra brukeren og fra filer sjekkes før den brukes:

- Navn kan ikke være tomt, må ha minst to tegn og kan bare inneholde bokstaver og mellomrom.
- Innsjekk kan ikke være i fortiden, og utsjekk må være etter innsjekk.
- Hvis en datafil mangler (`FileNotFoundError`) eller er ødelagt (`json.JSONDecodeError`), starter programmet med en tom liste og skriver en melding i stedet for å krasje.
- Ugyldige oppføringer i filene (manglende felt eller feil format, `KeyError`/`ValueError`/`TypeError`) hoppes over med en melding.

## Begrensninger

- Menyen bruker `msvcrt` og `os.system("cls")`, så programmet fungerer bare på Windows.
- Romvalget skjer automatisk: programmet velger det første ledige rommet av ønsket type.
- Booking-ID lages ut fra klokken (sekunder), så to bookinger i samme sekund ville fått samme ID.

## Bruk av KI

KI (Claude) er brukt som veileder og hjelp under utviklingen. Deler av koden er skrevet med hjelp fra KI, og disse stedene er merket med kommentarene `#ai` eller `#ai hjelp` i koden:

- `src/lagring.py`: hjelpefunksjonene for å lese og skrive JSON, og funksjonene for å finne ledige rom
- `src/meny.py`: kalendervisningen med piltaster, listevalget i menyen og deler av validering av input
- `src/hotell.py`: deler av metodene for å legge til rom og bookinger

KI er også brukt til å forklare feilmeldinger og konsepter (for eksempel JSON, scope og unntakshåndtering), og til å lage struktur for denne README-filen. Ideen til programmet, designvalgene og feilretting har jeg gjort selv.

```
Merknad: Størstedelen av koden ble ved en feil committet direkte til main, selv om jeg hadde opprettet branchen dev1. De siste endringene er gjort på dev1 og merget med pull request.
```
