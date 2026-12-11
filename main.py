from src.hotell import Hotell
from src.lagring import lagre_rom, last_rom, last_bookinger
from src.meny import meny, opprett_booking, avbestill_booking, vis_bookinger

h = Hotell("The Grand Budapest Hotel", "Storgata 1", last_rom(), last_bookinger())

#ai
if not h.rom_liste:
    h.fyll_standardrom()
    lagre_rom(h.rom_liste)

meny_valg = meny
while meny_valg != "4":
    meny_valg = meny()
    if meny_valg == "1":
        opprett_booking(h)
    elif meny_valg == "2":
        avbestill_booking(h)
    elif meny_valg == "3":
        vis_bookinger(h)
    elif meny_valg == "4":
        print("Avslutter programmet.")
    else:
        print("Ugyldig valg. Prøv igjen.")
