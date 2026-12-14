import json
import os
from datetime import date
from src.rom import EnkeltRom, DobbeltRom, Suite
from src.booking import Booking

ROM_TYPER = {"EnkeltRom": EnkeltRom, "DobbeltRom": DobbeltRom, "Suite": Suite}

def _skriv(filnavn, data):
    os.makedirs(os.path.dirname(filnavn), exist_ok=True)
    with open(filnavn, "w", encoding="utf-8") as fil:
        json.dump(data, fil, indent=4, ensure_ascii=False)

def _les(filnavn):
    try:
        with open(filnavn, "r", encoding="utf-8") as fil:
            return json.load(fil)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(f"{filnavn} er ødelagt. Starter med tom liste.")
        return []

#AI-HJELP:
#Jeg fikk hjelp fra Claude til å lage funksjoner for å lagre og laste romdata, samt finne ledige rom basert på innsjekk- og utsjekk-datoer. Dette gjør det enklere å håndtere hotellrom i programmet.
def lagre_rom(rom_liste, filnavn="data/rom.json"):
    _skriv(filnavn, [r.til_dict() for r in rom_liste])

def last_rom(filnavn="data/rom.json"):
    resultat = []
    for d in _les(filnavn):
        try:
            resultat.append(ROM_TYPER[d["type"]](d["nummer"], d["pris_per_natt"]))
        except (KeyError, TypeError):
            print(f"Hoppet over ugyldig rom i filen: {d}")
    return resultat

#AI-HJELP:
#Jeg fikk hjelp fra Claude til å lage funksjoner for å lagre og laste bookingdata, samt finne ledige rom basert på innsjekk- og utsjekk-datoer. Dette gjør det enklere å håndtere hotellbookinger i programmet.
def lagre_bookinger(booking_liste, filnavn="data/booking.json"):
    lagret = {d["booking_id"]: d for d in _les(filnavn)}   # alt som ligger i filen
    for b in booking_liste:
        lagret[b.booking_id] = b.til_dict()                # ny legges til, eksisterende oppdateres
    _skriv(filnavn, list(lagret.values()))

def last_bookinger(filnavn="data/booking.json"):
    resultat = []
    for d in _les(filnavn):
        try:
            b = Booking(d["gjest"], d["rom"],
                        date.fromisoformat(d["innsjekk_dato"]),
                        date.fromisoformat(d["utsjekk_dato"]),
                        d["booking_id"],
                        d["total_pris"])
            b.avbestilt = d["avbestilt"]
            if d["avbestillingsdato"]:
                b.avbestillingsdato = date.fromisoformat(d["avbestillingsdato"])
            resultat.append(b)
        except (KeyError, ValueError, TypeError):
            print(f"Hoppet over ugyldig booking i filen: {d}")
    return resultat

def ledige_rom(hotell, innsjekk_dato, utsjekk_dato):
    ledige = []
    for rom in hotell.rom_liste:
        if all(not (b.innsjekk_dato < utsjekk_dato and 
                    b.utsjekk_dato > innsjekk_dato) 
                    for b in hotell.booking_liste 
                    if b.rom == rom.nummer and 
                    not b.avbestilt):
            ledige.append(rom)
    return ledige

#AI-HJELP:
#Jeg fikk hjelp fra Claude til å forstå hva jeg skulle returnere i funksjonen ledige_rom. Den returnerer en liste over rom som er ledige i den gitte perioden, basert på innsjekk- og utsjekk-datoene.
def finn_ledige_rom(hotell, innsjekk_dato, utsjekk_dato, type_rom):
    ledige = ledige_rom(hotell, innsjekk_dato, utsjekk_dato)
    return [
        rom for rom in ledige
        if type(rom).__name__.lower() == type_rom.lower()
    ]