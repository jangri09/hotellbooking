class Rom:
    def __init__(self, nummer, pris_per_natt):
        self.nummer = nummer
        self.pris = pris_per_natt

    def beregn_pris(self, antall_netter):
        return self.pris * antall_netter

    def __str__(self):
        return f"Rom {self.nummer} - Pris per natt: {self.pris_per_natt} kr"

class enkelRom(Rom):
    pass

class dobbeltRom(Rom):
    def beregn_pris(self, antall_netter):
        return super().beregn_pris(antall_netter) + 200

class Suite(Rom):
    def beregn_pris(self, antall_netter):
        return super().beregn_pris(antall_netter) + 500


