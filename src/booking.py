from datetime import date

class Booking:
    def __init__(self, gjest, rom_nummer, innsjekk_dato, utsjekk_dato, booking_id, total_pris):
        self.gjest = gjest
        self.rom = rom_nummer
        self.innsjekk_dato = innsjekk_dato
        self.utsjekk_dato = utsjekk_dato
        self.booking_id = booking_id
        self.total_pris = total_pris
        self.avbestilt = False
        self.avbestillingsdato = None

    def avbestill(self):
        self.avbestillingsdato = date.today()
        self.avbestilt = True
    #ai
    @staticmethod
    def lag_booking_id():
        import time
        return str(int(time.time()))

    def til_dict(self):
        return {
            "gjest": self.gjest,
            "rom": self.rom,
            "innsjekk_dato": self.innsjekk_dato.isoformat(),
            "utsjekk_dato": self.utsjekk_dato.isoformat(),
            "booking_id": self.booking_id,
            "total_pris": self.total_pris,
            "avbestilt": self.avbestilt,
            "avbestillingsdato": self.avbestillingsdato.isoformat() if self.avbestillingsdato else None,
        }

    def total_pris(self, rom):
        antall_netter = (self.utsjekk_dato - self.innsjekk_dato).days
        return rom.beregn_pris(antall_netter)

