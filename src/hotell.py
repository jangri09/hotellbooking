class Hotell:
    def __init__(self, navn, adresse, rom_liste=None, booking_liste=None):
        self.navn = navn
        self.adresse = adresse
        self.rom_liste = rom_liste
        self.booking_liste = booking_liste

    def legg_til_rom(self, rom):
        self.rom_liste.append(rom)

    def legg_til_booking(self, booking):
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

    def avbestill_booking(self, booking_id):
        booking = self.finn_booking(booking_id)
        if booking:
            booking.avbestill()
            return True
        return False