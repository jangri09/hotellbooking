import pytest
from src.hotell import Hotell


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