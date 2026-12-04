from src.hotell import Hotell
from src.rom import EnkeltRom, DobbeltRom, Suite
from src.gjest import Gjest
from src.booking import Booking
from src.lagring import lagre_booking

h = Hotell("Grand Hotel", "Storgata 1", [], [])

for nummer in range(100, 121):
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
elif main_input == 'a':
    booking_id = input("Skriv inn booking-ID for avbestilling: ")
    if h.avbestill_booking(booking_id):
        print(f"Booking med ID {booking_id} er avbestilt.")
        h.lagre_booking()
    else:
        print(f"Fant ingen booking med ID {booking_id}.")
else:
    print("Ugyldig valg.")





