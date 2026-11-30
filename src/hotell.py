import json
import os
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

    #ai
    def lagre_booking(self):
        filnavn = "data/booking.json"
        os.makedirs("data", exist_ok=True)

        # 1. Les det som allerede ligger i filen
        eksisterende = []
        if os.path.exists(filnavn):
            try:
                with open(filnavn, "r", encoding="utf-8") as fil:
                    eksisterende = json.load(fil)
            except json.JSONDecodeError:
                eksisterende = []  # tom eller ødelagt fil

        # 2. Finn id-ene som allerede er lagret
        lagrede_ider = {b["booking_id"] for b in eksisterende}

        # 3. Legg til bare de som ikke finnes fra før
        for booking in self.booking_liste:
            if booking.booking_id not in lagrede_ider:
                eksisterende.append({
                    "gjest": booking.gjest,
                    "rom": booking.rom,
                    "innsjekk_dato": str(booking.innsjekk_dato),
                    "utsjekk_dato": str(booking.utsjekk_dato),
                    "booking_id": booking.booking_id,
                    "avbestilt": booking.avbestilt,
                    "avbestillingsdato": str(booking.avbestillingsdato) if booking.avbestillingsdato else None
                })

        # 4. Skriv alt tilbake
        with open(filnavn, "w", encoding="utf-8") as fil:
            json.dump(eksisterende, fil, indent=4, ensure_ascii=False)
