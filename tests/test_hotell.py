import pytest
from src.hotell import Hotell

def test_lagg_til_rom():
    hotell = Hotell("Test Hotell", "Test Adresse", [], [])
    rom = "Rom 101"
    hotell.legg_til_rom(rom)
    assert rom in hotell.rom_liste

def test_lagg_til_booking():
    hotell = Hotell("Test Hotell", "Test Adresse", [], [])
    booking = "Booking 1"
    hotell.legg_til_booking(booking)
    assert booking in hotell.booking_liste

def test_finn_rom():
    hotell = Hotell("Test Hotell", "Test Adresse", [], [])
    rom = "Rom 101"
    hotell.legg_til_rom(rom, 500)
    assert hotell.finn_rom("Rom 101") == rom
    assert hotell.finn_rom("Rom 102") is None

def test_finn_booking():
    hotell = Hotell("Test Hotell", "Test Adresse", [], [])
    booking = "Booking 1"
    hotell.legg_til_booking(booking)
    assert hotell.finn_booking("Booking 1") == booking
    assert hotell.finn_booking("Booking 2") is None

def test_avbestill_booking():
    hotell = Hotell("Test Hotell", "Test Adresse", [], [])
    booking = "Booking 1"
    hotell.legg_til_booking(booking)
    assert hotell.avbestill_booking("Booking 1") is True
    assert hotell.avbestill_booking("Booking 2") is False

def test_lagre_booking(tmp_path):
    hotell = Hotell("Test Hotell", "Test Adresse", [], [])
    booking = "Booking 1"
    hotell.legg_til_booking(booking)
    
    # Lagre til en midlertidig fil
    filnavn = tmp_path / "booking.json"
    hotell.lagre_booking()
    
    # Sjekk at filen eksisterer
    assert filnavn.exists()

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