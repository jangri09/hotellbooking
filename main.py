from src.hotell import Hotell
from src.rom import EnkeltRom, DobbeltRom, Suite
from src.gjest import Gjest
from src.booking import Booking
import json

h = Hotell("Grand Hotel", "Storgata 1", [], [])

for nummer in range(101, 121):
    if nummer <= 110:
        h.legg_til_rom(EnkeltRom(nummer, 800))
    elif nummer <= 118:
        h.legg_til_rom(DobbeltRom(nummer, 1200))
    else:
        h.legg_til_rom(Suite(nummer, 2500))


main_input = input("Skriv 'b' for å opprette en booking eller 'a' for å avbestille: ").lower()

if main_input == 'b':
    booking1 = Booking(("Ola Nordmann"), 101, (2024, 6, 1), (2024, 6, 5), Booking.lag_booking_id(1))
    h.legg_til_booking(booking1)
    h.lagre_booking()
elif main_input == 'a':
    print("Avbestilling er ikke implementert ennå.")
else:
    print("Ugyldig valg.")





