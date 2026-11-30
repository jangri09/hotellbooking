from datetime import date

class Booking:
    def __init__(self, gjest, rom_nummer, innsjekk_dato, utsjekk_dato, booking_id):
        self.gjest = gjest
        self.rom = rom_nummer
        self.innsjekk_dato = innsjekk_dato
        self.utsjekk_dato = utsjekk_dato
        self.booking_id = booking_id
        self.avbestilt = False
        self.avbestillingsdato = None

    def write_to_file(self, filename):
        with open(filename, 'a') as file:
            file.write(f"{self.gjest.name},{self.rom},{self.innsjekk_dato},{self.utsjekk_dato},{self.booking_id},{self.avbestilt},{self.avbestillingsdato}\n")

    def avbestill(self):
        self.avbestillingsdato = date.today()
        self.avbestilt = True

    def lag_booking_id(self):
        import time
        return str(int(time.time()))

