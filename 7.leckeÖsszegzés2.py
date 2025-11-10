szamok = []
osszeg = 0

print("Adjon meg egész számokat [-5;5] intervallumban.")
print("A program leáll, ha intervallumon kívüli számot ad meg.")

while True:
    try:
        be = input("Kérek egy számot: ")
        szam = int(be)
        
        if -5 <= szam <= 5:
            szamok.append(szam)
            osszeg += szam
        else:
            print("Ez a szám intervallumon kívüli, a bekérés leáll.")
            break
            
    except ValueError:
        print("Ez nem volt érvényes egész szám, próbálja újra.")

print(f"\nA megadott intervallumba eső számok: {szamok}")
print(f"Ezek összege: {osszeg}")