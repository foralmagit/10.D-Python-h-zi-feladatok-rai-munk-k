szamok = []
print("Adjon meg számokat. A bekérés leáll, ha csak ENTER-t üt.")

while True:
    be = input("Kérek egy számot: ")
    
    if not be:
        break
        
    try:
        szam = int(be)
        szamok.append(szam)
    except ValueError:
        print("Ez nem volt érvényes szám.")

if szamok:
    print(f"\nA megadott számok: {szamok}"
   f"A legkisebb szám: {min(szamok)}"
    f"A legnagyobb szám: {max(szamok)}")
else:
    print("\nNem adott meg egy számot sem.")