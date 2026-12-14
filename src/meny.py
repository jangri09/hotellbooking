import os
from datetime import date
from src.booking import Booking
import calendar
from src.lagring import lagre_bookinger, finn_ledige_rom
import msvcrt

def meny():
    tom_skjerm()
    print("Velkommen til hotellbooking-systemet!")
    valg = velg_fra_liste(["Opprett booking", "Avbestill booking", "Vis bookinger", "Avslutt programmet"])
    return valg

#AI-HJELP:
#Jeg fikk hjelp fra Claude til å lage kode som bruker piltaster for å navigere i menyen og Enter for å velge et alternativ.
def velg_fra_liste(elementer):
    valgt = 0
    while True:
        tom_skjerm()
        print("Bruk piltastene for å navigere og Enter for å velge.")
        print("Trykk Esc for å avbryte.")
        for i, element in enumerate(elementer):
            if i == valgt:
                print(f"> {element}")
            else:
                print(f"  {element}")
        tast = msvcrt.getwch()
        if tast in ("\x00", "\xe0"):
            pil = msvcrt.getwch()
            if pil == "H":               # opp
                valgt -= 1
                if valgt < 0:
                    valgt = len(elementer) - 1
            elif pil == "P":             # ned
                valgt += 1
                if valgt >= len(elementer):
                    valgt = 0
        elif tast == "\r":
            return valgt                   # hva vil du gi tilbake, indeksen eller elementet?
        elif tast == "\x1b":
            return 4
#AI-HJELP:
#Jeg fikk hjelp fra Claude oppsettet for datovalg, med sjekk av innsjekk/utsjekk
# via sjekk_sjekking(innsjekk, utsjekk) og tidligste-parameteren i velg_dato.
def opprett_booking(hotell):
    tom_skjerm()
    while True:
        gjest_navn = input("Skriv inn gjestens navn: ").strip().title()
        if not gjest_navn:
            print("Navnet kan ikke være tomt.")
            input("Trykk Enter for å prøve igjen.")
            continue
        elif len(gjest_navn) < 2:
            print("Navnet må være minst 2 tegn langt.")
            input("Trykk Enter for å prøve igjen.")
            continue
        elif not all(x.isalpha() or x.isspace() for x in gjest_navn):
            print("Navnet kan kun inneholde bokstaver og mellomrom.")
            input("Trykk Enter for å prøve igjen.")
            continue
        else:
            break
    input("Trykk Enter for å velge innsjekk-dato")
    while True:
        innsjekk_dato = velg_dato(None, "Velg innsjekk-dato.")
        if innsjekk_dato is None:
            print("Avbrutt.")
            input("Trykk Enter for å gå tilbake til menyen.")
            return
        elif sjekk_sjekking(innsjekk_dato) is False:
            input("Trykk Enter for å velge en ny dato.")
            continue
        else:
            break

    while True:
        utsjekk_dato = velg_dato(innsjekk_dato, "velg utsjekk-dato:")
        if utsjekk_dato is None:
            print("Avbrutt.")
            input("Trykk Enter for å gå tilbake til menyen.")
            return
        elif sjekk_sjekking(innsjekk_dato, utsjekk_dato) is False:
            input("Trykk Enter for å velge en ny dato.")
            continue
        else:
            break
    print(f"Dato til innsjekk: {innsjekk_dato}")
    print(f"Dato til utsjekk: {utsjekk_dato}")
    input("Trykk Enter for å velge type rom.")
    typer = ["EnkeltRom", "DobbeltRom", "Suite"]
    ledige_typer = [t for t in typer
                    if finn_ledige_rom(hotell, innsjekk_dato, utsjekk_dato, t)]

    if not ledige_typer:
        print("Beklager, ingen ledige rom i valgt periode.")
        input("Trykk Enter for å gå tilbake til menyen.")
        return

    valg = velg_fra_liste(ledige_typer)
    if valg >= len(ledige_typer):
        print("Avbrutt.")
        input("Trykk Enter for å gå tilbake til menyen.")
        return
    type_rom = ledige_typer[valg]
    ledige = finn_ledige_rom(hotell, innsjekk_dato, utsjekk_dato, type_rom)
    rom_nummer = ledige[0].nummer 
    print(f"Rom {rom_nummer} er valgt for booking.")
    booking_id = Booking.lag_booking_id()
    ny_booking = Booking(gjest_navn, rom_nummer, innsjekk_dato, utsjekk_dato, booking_id, total_pris=ledige[0].beregn_pris((utsjekk_dato - innsjekk_dato).days))
    hotell.legg_til_booking(ny_booking)
    lagre_bookinger(hotell.booking_liste)
    print(f"Booking opprettet med ID: {booking_id}")
    print(f"Pris for oppholdet: {ny_booking.total_pris} kr")
    input("Trykk Enter for å gå tilbake til menyen.")

#Ai-HJELP:
#Jeg fikk hjelp fra Claude til å lage en funksjon som sjekker om innsjekk og utsjekk-datoer er gyldige. Den returnerer False hvis innsjekk er i fortiden eller hvis utsjekk er før eller lik innsjekk, og True ellers.
def sjekk_sjekking(innsjekk, utsjekk=None):
    if utsjekk is None:
        if innsjekk < date.today():
            print("Innsjekk kan ikke være i fortiden")
            return False
        return True
    if utsjekk <= innsjekk:
        print("Utsjekk må være etter innsjekk")
        return False
    return True

#AI-HJELP:
#Jeg fikk hjelp fra Claude til å avbryte avbestillingsprosessen hvis brukeren trykker Esc, og til å håndtere ulike tilfeller som tom booking-ID, ugyldig input og allerede avbestilte bookinger.
def avbestill_booking(hotell):
    tom_skjerm()
    while True:
        booking_id = input("Skriv inn booking-ID for avbestilling: ")
        if hotell.finn_booking(booking_id) and hotell.finn_booking(booking_id).avbestilt:
            print(f"Booking med ID {booking_id} er allerede avbestilt.")
            input("Trykk Enter for å gå tilbake til menyen.")
            return
        elif booking_id.strip() == "":
            print("Booking-ID kan ikke være tom.")
            input("Trykk Enter for å gå tilbake til menyen.")
            return
        elif not booking_id.isdigit():
            print("Booking-ID må være et tall.")
            input("Trykk Enter for å prøve igjen.")
            continue
        elif not booking_id:
            print(f"Fant ingen booking med ID {booking_id}.")
            input("Trykk Enter for å prøve igjen.")
            continue
        elif hotell.avbestill_booking(booking_id):
            lagre_bookinger(hotell.booking_liste)
            print(f"Booking med ID {booking_id} er avbestilt.")
            input("Trykk Enter for å gå tilbake til menyen.")
            return
        else:
            print(f"Fant ingen booking med ID {booking_id}.")
            input("Trykk Enter for å prøve igjen.")
            continue

def vis_bookinger(hotell):
    tom_skjerm()
    valg = velg_fra_liste(["Vis alle bookinger ", \
    "Vis bookinger for en spesifikk gjest ", \
    "Vis bookinger i perioden ", \
    "Gå tilbake til menyen"])
    while True:
        if valg == 0:
            if not hotell.booking_liste:
                print("Ingen bookinger funnet.")
                input("Trykk Enter for å gå tilbake til menyen.")
                return
            for booking in hotell.booking_liste:
                if booking.avbestilt:
                    continue
                else:
                    print(f"Booking ID: {booking.booking_id}, Gjest: {booking.gjest}, Rom: {booking.rom}, "
                        f"Innsjekk: {booking.innsjekk_dato}, Utsjekk: {booking.utsjekk_dato}, Pris: {booking.total_pris} kr")
            input("Trykk Enter for å gå tilbake til menyen.")
            break
        elif valg == 1:
            valgt_gjest = input("Skriv inn gjestens navn for å se bookinger: ").strip()
            gjest_bookinger = hotell.bookinger_for_gjest(valgt_gjest)
            if not gjest_bookinger:
                print(f"Ingen bookinger funnet for gjesten {valgt_gjest}.")
                input("Trykk Enter for å gå tilbake til menyen.")
                return
            for booking in gjest_bookinger:
                if booking.avbestilt:
                    continue
                else:
                    print(f"Booking ID: {booking.booking_id}, Gjest: {booking.gjest}, Rom: {booking.rom}, "
                        f"Innsjekk: {booking.innsjekk_dato}, Utsjekk: {booking.utsjekk_dato}, Pris: {booking.total_pris} kr")
            input("Trykk Enter for å gå tilbake til menyen.")
            break
        elif valg == 2:
            while True:
                innsjekk_dato = velg_dato(None, "Velg innsjekk-dato for perioden:")
                if innsjekk_dato is None:
                    print("Avbrutt.")
                    input("Trykk Enter for å gå tilbake til menyen.")
                    return
                elif sjekk_sjekking(innsjekk_dato) is False:
                    input("Trykk Enter for å velge en ny dato.")
                    continue
                else:
                    break

            while True:
                utsjekk_dato = velg_dato(innsjekk_dato, "velg utsjekk-dato for perioden:")
                if utsjekk_dato is None:
                    print("Avbrutt.")
                    input("Trykk Enter for å gå tilbake til menyen.")
                    return
                elif sjekk_sjekking(innsjekk_dato, utsjekk_dato) is False:
                    input("Trykk Enter for å velge en ny dato.")
                    continue
                else:
                    break
            funnet_bookinger = hotell.bookinger_i_periode(innsjekk_dato, utsjekk_dato)
            if not funnet_bookinger:
                print(f"Ingen bookinger funnet i perioden {innsjekk_dato} til {utsjekk_dato}.")
                input("Trykk Enter for å gå tilbake til menyen.")
                return
            for booking in funnet_bookinger:
                print(f"Booking ID: {booking.booking_id}, Gjest: {booking.gjest}, Rom: {booking.rom}, "
                    f"Innsjekk: {booking.innsjekk_dato}, Utsjekk: {booking.utsjekk_dato}, Pris: {booking.total_pris} kr")
            input("Trykk Enter for å gå tilbake til menyen.")
            return
        else:
            return

def tom_skjerm():
    os.system("cls")

def neste_dag(dato):
    if dato.month == 12 and dato.day == 31:
        return date(dato.year + 1, 1, 1)
    elif dato.day == calendar.monthrange(dato.year, dato.month)[1]:
        return date(dato.year, dato.month + 1, 1)
    else:
        return date(dato.year, dato.month, dato.day + 1)

def forrige_dag(dato):
    if dato.month == 1 and dato.day == 1:
        return date(dato.year - 1, 12, 31)
    elif dato.day == 1:
        return date(dato.year, dato.month - 1, calendar.monthrange(dato.year, dato.month - 1)[1])
    else:
        return date(dato.year, dato.month, dato.day - 1)

#AI-HJELP:
#Jeg fikk hjelp fra Claude til å lage en kalenderfunksjon som viser en måned med ukedag og fargekoder for dagens dato, valgt dato og innsjekk-dato. Dette gjør det enklere for brukeren å velge datoer visuelt.
RØD = "\033[91m"
GULE = "\033[93m"
NULLSTILL = "\033[0m"
MAANEDER = ["Januar", "Februar", "Mars", "April", "Mai", "Juni", "Juli",
            "August", "September", "Oktober", "November", "Desember"]
def kalender(år, måned, valgt_dato=None, innsjekk=None):
    i_dag = date.today()
    print(f"{MAANEDER[måned - 1]} {år}")
    print("Ma Ti On To Fr Lø Sø")
    for uke in calendar.monthcalendar(år, måned):
        linje = ""
        for dag in uke:
            if dag == 0:
                tekst = "  "
            else:
                tekst = f"{dag:>2}"
                if date(år, måned, dag) == i_dag:
                    tekst = RØD + tekst + NULLSTILL
                if date(år, måned, dag) == valgt_dato:
                    tekst = "[" + tekst + "]" + NULLSTILL
                if date(år, måned, dag) == innsjekk:
                    tekst = GULE + tekst + NULLSTILL
            linje += tekst + " "
        print(linje)

#AI-HJELP:
#Jeg fikk hjelp av Claude til å lage en funksjon som lar brukeren velge en dato ved hjelp av piltaster og Enter.
def velg_dato(tidligste=None, tekst="Velg en dato:"):
    i_dag = date.today()
    if tidligste is None:
        tidligste = i_dag
    valgt_dato = tidligste
    os.system("")  # slår på farger i eldre Windows-terminaler

    while True:
        tom_skjerm()
        print(tekst)
        kalender(valgt_dato.year, valgt_dato.month, valgt_dato, innsjekk=tidligste)
        print("\nPil venstre/høyre: bytt dag | Enter: velg dag | Esc: avbryt")
        print("Rød: i dag | Gul: valgt dato")
        print(f"Valgt dato: {valgt_dato}")

        tast = msvcrt.getwch()
        if tast in ("\x00", "\xe0"):          # spesialtast, les tegn nr. 2
            pil = msvcrt.getwch()
            if pil == "M":              # høyre
             valgt_dato = neste_dag (valgt_dato)
            elif pil == "K":                  # venstre
             valgt_dato = forrige_dag (valgt_dato)
        elif tast == "\r":                    # Enter
            return valgt_dato
        elif tast == "\x1b":                  # Esc
            return None

