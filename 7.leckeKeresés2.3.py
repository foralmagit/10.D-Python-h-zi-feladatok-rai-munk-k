szo = "felhasználóbarát"
jo_tippek = []
rossz_tippek = []

print("Találd ki, milyen betűk vannak a szóban!")
print("A kilépéshez üssön ENTER-t.")

while True:
    print("-" * 20)
    print(f"Jó tippek: {jo_tippek}")
    print(f"Rossz tippek: {rossz_tippek}")
    
    tipp = input("Mi a következő tipp (egy betű)? ")
    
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

print("\nA játék véget ért.")
print(f"A kitalálandó szó a '{szo}' volt.")