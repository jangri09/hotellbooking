class Rom:
    def __init__(self, nummer, pris_per_natt, type_rom="Standard"):
        self.nummer = nummer
        self.pris_per_natt = pris_per_natt

    def beregn_pris(self, antall_netter):
        return self.pris_per_natt * antall_netter

    #AI-HJELP:
    #Claude foreslår å legge til en metode for å konvertere romobjektet til en ordbok, som kan være nyttig for lagring eller serialisering.
    def til_dict(self):
        return {"type": type(self).__name__, "nummer": self.nummer,
                "pris_per_natt": self.pris_per_natt,
                "type_rom": getattr(self, "type_rom", "Standard")}

class EnkeltRom(Rom):
    type_rom = "Enkeltrom"
    pass

class DobbeltRom(Rom):
    type_rom = "Dobbeltrom"
    def beregn_pris(self, antall_netter):
        return super().beregn_pris(antall_netter) + 200  # Ekstra kostnad for dobbeltrom

class Suite(Rom):
    type_rom = "Suite"
    def beregn_pris(self, antall_netter):
        return super().beregn_pris(antall_netter) + 500  # Ekstra kostnad for suite


