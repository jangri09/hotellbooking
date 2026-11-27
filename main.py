from src.hotell import Hotell
from src.rom import EnkeltRom, DobbeltRom, Suite
from src.gjest import Gjest
from src.booking import Booking

h = Hotell("Grand Hotel", "Storgata 1", [], [])

for nummer in range(101, 121):
    if nummer <= 110:
        h.legg_til_rom(EnkeltRom(nummer, 800))
    elif nummer <= 118:
        h.legg_til_rom(DobbeltRom(nummer, 1200))
    else:
        h.legg_til_rom(Suite(nummer, 2500))

input_booking_id = input("Skriv inn booking-ID for avbestilling: ")
if h.avbestill_booking(input_booking_id):
    print(f"Booking med ID {input_booking_id} er avbestilt.")

input_innsjekk_dato = input("Skriv inn innsjekkingsdato (YYYY-MM-DD): ")
input_utsjekk_dato = input("Skriv inn utsjekkingsdato (YYYY-MM-DD): ")

Booking1 = Booking(Gjest("Ola Nordmann", h.finn_rom(101)), 101, input_innsjekk_dato, input_utsjekk_dato, "B001")


