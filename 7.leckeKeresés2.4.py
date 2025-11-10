import random

szavak = ["alma", "körte", "szilva", "barack", "banán"]
szo = random.choice(szavak)
jo_tippek = []
rossz_tippek = []

print(f"Gondoltam egy gyümölcsre. Találd ki, milyen betűk vannak benne!"
"A kilépéshez üssön ENTER-t.")

while True:
    print("-" * 20)
    
    aktualis_allas = ""
    for betu in szo:
        if betu in jo_tippek:
            aktualis_allas += betu
        else:
            aktualis_allas += "_"
    
    print(f"A szó: {aktualis_allas}"
    f"Jó tippek: {jo_tippek}"
    f"Rossz tippek: {rossz_tippek}")
    
    tipp = input("Mi a következő tipp (egy betű)? ").lower()
    
    if not tipp:
        print("Kilépés.")
        break
        
    if len(tipp) > 1:
        print("Kérem, csak egy betűt adjon meg!")
        continue

    if tipp in szo:
        if tipp not in jo_tippek:
            print("Eltalálta!")
            jo_tippek.append(tipp)
        else:
            print("Ezt már tippelte, és jó volt.")
    else:
        if tipp not in rossz_tippek:
            print("Sajnos nem találta el.")
            rossz_tippek.append(tipp)
        else:
            print("Ezt már tippelte, és rossz volt.")
            
    if all(betu in jo_tippek for betu in szo):
        print(f"\nGratulálok, kitalálta a szót: {szo}")
        break

if not all(betu in jo_tippek for betu in szo):
    print(f"\nA játék véget ért."
    f"A kitalálandó szó a '{szo}' volt.")