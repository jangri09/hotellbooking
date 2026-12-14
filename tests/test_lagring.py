import pytest
import json
from datetime import date
from src.booking import Booking
from src.rom import Rom, EnkeltRom, DobbeltRom, Suite
from src.lagring import lagre_rom, last_rom, lagre_bookinger, last_bookinger

#AI-HJELP:
#Jeg fikk hjelp fra Claude til å lage tester for lagring og lasting av rom og bookinger, inkludert normaltilfeller, grenseverdier og ugyldig input. Dette sikrer at funksjonene fungerer som forventet under ulike scenarier.

# ---------- Normaltilfeller ----------
def test_lagre_og_last_rom(tmp_path):
    rom_liste = [EnkeltRom(101, 800), DobbeltRom(102, 1200), Suite(103, 2000)]
    filnavn = tmp_path / "rom.json"
    lagre_rom(rom_liste, filnavn)
    lastet = last_rom(filnavn)

    assert len(lastet) == len(rom_liste)
    for original, l in zip(rom_liste, lastet):
        assert type(original) == type(l)
        assert original.nummer == l.nummer
        assert original.pris_per_natt == l.pris_per_natt


def test_lagre_og_last_bookinger(tmp_path):
    booking_liste = [
        Booking("Alice", 101, date(2024, 6, 1), date(2024, 6, 5), "1", 3200),
        Booking("Bob", 102, date(2024, 6, 3), date(2024, 6, 7), "2", 4400),
        Booking("Charlie", 103, date(2024, 6, 10), date(2024, 6, 15), "3", 10000),
    ]
    filnavn = tmp_path / "booking.json"
    lagre_bookinger(booking_liste, filnavn)
    lastet = last_bookinger(filnavn)

    assert len(lastet) == len(booking_liste)
    for original, l in zip(booking_liste, lastet):
        assert original.gjest == l.gjest
        assert original.rom == l.rom
        assert original.innsjekk_dato == l.innsjekk_dato
        assert original.utsjekk_dato == l.utsjekk_dato
        assert original.booking_id == l.booking_id
        assert original.total_pris == l.total_pris
        assert l.avbestilt is False
        assert l.avbestillingsdato is None


def test_avbestilt_booking_beholdes_etter_lagring(tmp_path):
    b = Booking("Bob", 102, date(2024, 6, 3), date(2024, 6, 7), "2", 4400)
    b.avbestilt = True
    b.avbestillingsdato = date(2024, 5, 30)
    filnavn = tmp_path / "booking.json"
    lagre_bookinger([b], filnavn)
    lastet = last_bookinger(filnavn)

    assert lastet[0].avbestilt is True
    assert lastet[0].avbestillingsdato == date(2024, 5, 30)


# ---------- Grenseverdier ----------
def test_lagre_og_last_tom_liste(tmp_path):
    filnavn = tmp_path / "rom.json"
    lagre_rom([], filnavn)
    assert last_rom(filnavn) == []


def test_lagre_en_booking_oppdaterer_i_stedet_for_a_duplisere(tmp_path):
    filnavn = tmp_path / "booking.json"
    b = Booking("Alice", 101, date(2024, 6, 1), date(2024, 6, 5), "1", 3200)
    lagre_bookinger([b], filnavn)
    b.avbestill()
    lagre_bookinger([b], filnavn)          # samme id lagres på nytt
    lastet = last_bookinger(filnavn)

    assert len(lastet) == 1
    assert lastet[0].avbestilt is True


# ---------- Ugyldig input ----------
def test_last_rom_fra_fil_som_mangler(tmp_path):
    assert last_rom(tmp_path / "finnes_ikke.json") == []


def test_last_bookinger_fra_odelagt_fil(tmp_path):
    filnavn = tmp_path / "booking.json"
    filnavn.write_text("{ikke gyldig json", encoding="utf-8")
    assert last_bookinger(filnavn) == []


def test_last_bookinger_hopper_over_ugyldig_oppforing(tmp_path):
    gyldig = Booking("Alice", 101, date(2024, 6, 1), date(2024, 6, 5), "1", 3200).til_dict()
    ugyldig = {"booking_id": "2"}          # mangler alle andre felt
    filnavn = tmp_path / "booking.json"
    filnavn.write_text(json.dumps([gyldig, ugyldig]), encoding="utf-8")
    lastet = last_bookinger(filnavn)

    assert len(lastet) == 1
    assert lastet[0].gjest == "Alice"