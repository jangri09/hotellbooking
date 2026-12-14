import pytest
from src.rom import Rom, EnkeltRom, DobbeltRom, Suite

def test_til_dict():
    rom = Rom(101, 800)
    rom_dict = rom.til_dict()
    assert rom_dict == {"type": "Rom", "nummer": 101, "pris_per_natt": 800, "type_rom": "Standard"}

def test_enkeltrom_til_dict():
    enkeltrom = EnkeltRom(102, 900)
    rom_dict = enkeltrom.til_dict()
    assert rom_dict == {"type": "EnkeltRom", "nummer": 102, "pris_per_natt": 900, "type_rom": "Enkeltrom"}

def test_dobbeltrom_til_dict():
    dobbeltrom = DobbeltRom(103, 1000)
    rom_dict = dobbeltrom.til_dict()
    assert rom_dict == {"type": "DobbeltRom", "nummer": 103, "pris_per_natt": 1000, "type_rom": "Dobbeltrom"}

def test_suite_til_dict():
    suite = Suite(104, 1500)
    rom_dict = suite.til_dict()
    assert rom_dict == {"type": "Suite", "nummer": 104, "pris_per_natt": 1500, "type_rom": "Suite"}

def test_beregn_pris():
    rom = Rom(101, 800)
    assert rom.beregn_pris(3) == 2400

def test_enkeltrom_beregn_pris():
    enkeltrom = EnkeltRom(102, 900)
    assert enkeltrom.beregn_pris(2) == 1800  # 900 * 2

def test_dobbeltrom_beregn_pris():
    dobbeltrom = DobbeltRom(103, 1000)
    assert dobbeltrom.beregn_pris(2) == 2200  # 1000 * 2 + 200

def test_suite_beregn_pris():
    suite = Suite(104, 1500)
    assert suite.beregn_pris(1) == 2000  # 1500 * 1 + 500

def test_rom_inheritance():
    rom = Rom(101, 800)
    enkeltrom = EnkeltRom(102, 900)
    dobbeltrom = DobbeltRom(103, 1000)
    suite = Suite(104, 1500)

    assert isinstance(enkeltrom, Rom)
    assert isinstance(dobbeltrom, Rom)
    assert isinstance(suite, Rom)
