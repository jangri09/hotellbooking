class Rom:
    def __init__(self, nummer, pris_per_natt):
        self.nummer = nummer
        self.pris_per_natt = pris_per_natt

    def beregn_pris(self, antall_netter):
        return self.pris_per_natt * antall_netter

    def __str__(self):
        return f"Rom {self.nummer} - Pris per natt: {self.pris_per_natt} kr"

class EnkeltRom(Rom):
    pass

class DobbeltRom(Rom):
    def beregn_pris(self, antall_netter):
        return super().beregn_pris(antall_netter)

class Suite(Rom):
    def beregn_pris(self, antall_netter):
        return super().beregn_pris(antall_netter)


