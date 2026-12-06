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