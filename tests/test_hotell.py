import pytest
from src.hotell import Hotell
from datetime import date
from src.rom import EnkeltRom, DobbeltRom
from src.booking import Booking
from src.lagring import ledige_rom

def test_bookinger_i_periode():
    hotell = Hotell("Test Hotell", "Test Adresse", [], [])
    booking1 = type('Booking', (object,), {
        'gjest': 'Alice',
        'rom': 101,
        'innsjekk_dato': '2024-06-01',
        'utsjekk_dato': '2024-06-05',
        'avbestilt': False
    })()
    booking2 = type('Booking', (object,), {
        'gjest': 'Bob',
        'rom': 102,
        'innsjekk_dato': '2024-06-03',
        'utsjekk_dato': '2024-06-07',
        'avbestilt': False
    })()
    booking3 = type('Booking', (object,), {
        'gjest': 'Charlie',
        'rom': 103,
        'innsjekk_dato': '2024-06-10',
        'utsjekk_dato': '2024-06-15',
        'avbestilt': True
    })()

    hotell.booking_liste.extend([booking1, booking2, booking3])

    result = hotell.bookinger_i_periode('2024-06-02', '2024-06-04')
    assert len(result) == 2
    assert booking1 in result
    assert booking2 in result
    assert booking3 not in result

#AI-HJELP:
#Jeg fikk hjelp av Claude til å lage tester for Normaltilfeller, grenseverdier og ugyldig input for funksjonene i Hotell-klassen. 
#Dette sikrer at metodene fungerer som forventet under ulike scenarier.
@pytest.fixture
def hotell():
    h = Hotell("Testhotellet", "Testgata 1", [], [])
    h.legg_til_rom(EnkeltRom(101, 800))
    h.legg_til_rom(DobbeltRom(102, 1200))
    return h


def lag_booking(rom=101, inn=date(2026, 12, 10), ut=date(2026, 12, 12), id="1"):
    return Booking("Ola", rom, inn, ut, id, 1600)


def ledige_nummer(h, inn, ut):
    return [r.nummer for r in ledige_rom(h, inn, ut)]


# ---------- Normaltilfeller ----------
def test_alle_rom_er_ledige_uten_bookinger(hotell):
    assert ledige_nummer(hotell, date(2026, 12, 10), date(2026, 12, 12)) == [101, 102]


def test_rom_er_opptatt_ved_overlappende_booking(hotell):
    hotell.legg_til_booking(lag_booking())
    assert ledige_nummer(hotell, date(2026, 12, 11), date(2026, 12, 13)) == [102]


def test_avbestilt_booking_blokkerer_ikke_rommet(hotell):
    hotell.legg_til_booking(lag_booking())
    assert hotell.avbestill_booking("1") is True
    assert ledige_nummer(hotell, date(2026, 12, 10), date(2026, 12, 12)) == [101, 102]


def test_finn_bookinger_for_gjest_ignorerer_store_og_sma_bokstaver(hotell):
    hotell.legg_til_booking(lag_booking())
    assert len(hotell.bookinger_for_gjest("ola")) == 1


# ---------- Grenseverdier ----------
def test_utsjekk_og_innsjekk_samme_dag_er_ledig(hotell):
    hotell.legg_til_booking(lag_booking())          # 10.-12.
    assert 101 in ledige_nummer(hotell, date(2026, 12, 12), date(2026, 12, 14))


def test_ett_dogns_overlapp_gir_opptatt_rom(hotell):
    hotell.legg_til_booking(lag_booking())          # 10.-12.
    assert 101 not in ledige_nummer(hotell, date(2026, 12, 11), date(2026, 12, 12))


def test_finn_rom_som_ikke_finnes_gir_none(hotell):
    assert hotell.finn_rom(999) is None


# ---------- Ugyldig input ----------
def test_legg_til_rom_med_eksisterende_nummer_gir_valueerror(hotell):
    with pytest.raises(ValueError):
        hotell.legg_til_rom(EnkeltRom(101, 800))


def test_legg_til_booking_med_eksisterende_id_gir_valueerror(hotell):
    hotell.legg_til_booking(lag_booking())
    with pytest.raises(ValueError):
        hotell.legg_til_booking(lag_booking(rom=102))     # samme id "1"


def test_avbestill_booking_som_ikke_finnes_gir_false(hotell):
    assert hotell.avbestill_booking("999") is False
