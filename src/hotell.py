
from src.rom import EnkeltRom, DobbeltRom, Suite

class Hotell:
    def __init__(self, navn, adresse, rom_liste=None, booking_liste=None):
        self.navn = navn
        self.adresse = adresse
        self.rom_liste = rom_liste
        self.booking_liste = booking_liste

    #AI-HJELP:
    #Jeg fikk hjelp fra Claude til å lage en metode som fyller hotellet med standardrom. Dette gjør det enklere å sette opp et hotell med et forhåndsdefinert sett av rom.
    def fyll_standardrom(self):
        for nummer in range(101, 121):
            if nummer <= 110:
                self.legg_til_rom(EnkeltRom(nummer, 800))
            elif nummer <= 118:
                self.legg_til_rom(DobbeltRom(nummer, 800))
            else:
                self.legg_til_rom(Suite(nummer, 800))
    #AI-HJELP:
    #Jeg fikk hjelp fra Claude til å lage metoder for å legge til rom og bookinger, samt finne rom og bookinger basert på nummer eller ID. Dette gjør det enklere å håndtere hotellrom og bookinger i programmet.
    def legg_til_rom(self, rom):
        if self.finn_rom(rom.nummer) is not None:
            raise ValueError(f"Rom {rom.nummer} finnes allerede")
        self.rom_liste.append(rom)

    #AI-HJELP:
    #Jeg fikk hjelp fra Claude til å lage metoder for å legge til rom og bookinger, samt finne rom og bookinger basert på nummer eller ID. Dette gjør det enklere å håndtere hotellrom og bookinger i programmet.
    def legg_til_booking(self, booking):
        if self.finn_booking(booking.booking_id) is not None:
            raise ValueError(f"Booking {booking.booking_id} finnes allerede")
        self.booking_liste.append(booking)

    def finn_rom(self, rom_nummer):
        for rom in self.rom_liste:
            if rom.nummer == rom_nummer:
                return rom
        return None

    def finn_booking(self, booking_id):
        for booking in self.booking_liste:
            if booking.booking_id == booking_id:
                return booking
        return None

    def bookinger_for_gjest(self, gjest_navn):
        return [b for b in self.booking_liste if b.gjest.lower() == gjest_navn.lower()]

    def avbestill_booking(self, booking_id):
        booking = self.finn_booking(booking_id)
        if booking:
            booking.avbestill()
            return True
        return False

    def bookinger_i_periode(self, start_dato, slutt_dato):
        return [b for b in self.booking_liste if not b.avbestilt and b.innsjekk_dato < slutt_dato and b.utsjekk_dato > start_dato]

