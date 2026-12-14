from src.hotell import Hotell
from src.lagring import lagre_rom, last_rom, last_bookinger
from src.meny import meny, opprett_booking, avbestill_booking, vis_bookinger

h = Hotell("The Grand Budapest Hotel", "Storgata 1", last_rom(), last_bookinger())

#AI-HJELP:
#Claude foreslår å legge til en sjekk for å fylle standardrom hvis romlisten er tom, 
#og deretter lagre romlisten. Dette sikrer at hotellet alltid har rom tilgjengelig ved oppstart.
if not h.rom_liste:
    h.fyll_standardrom()
    lagre_rom(h.rom_liste)

while True:
    meny_valg = meny()
    if meny_valg == 0:
        opprett_booking(h)
    elif meny_valg == 1:
        avbestill_booking(h)
    elif meny_valg == 2:
        vis_bookinger(h)
    elif meny_valg == 3:
        print("Avslutter programmet.")
        break
    elif meny_valg == 4:
        print("Avslutter programmet.")
        break
    else:
        print("Ugyldig valg. Prøv igjen.")
