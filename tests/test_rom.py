import pytest
from rom import Rom, EnkeltRom, DobbeltRom, Suite

@pytest.mark.parametrize("nummer,pris, forventet",
                         [
                             (102, 500, 2500)
                         ]
                         )
def test_beregn_pris_enkeltrom(nummer, pris, forventet):
    rom = EnkeltRom(nummer, pris)
    assert rom.beregn_pris(5) == forventet