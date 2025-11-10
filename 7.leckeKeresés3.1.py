import random

oszlopok = ["A", "B", "C"]
sorok = ["1", "2", "3"]

hajo_oszlop = random.choice(oszlopok)
hajo_sor = random.choice(sorok)
cel = hajo_oszlop + hajo_sor

probalkozasok = 0
talalt = False

print("Torpedó játék (3x3)")
print("A pozíciók: A1, A2, A3, B1, B2, B3, C1, C2, C3")
print("Találja el a hajót!")

while not talalt:
    tipp = input("Kérem a tippet (pl. B2): ").upper()
    probalkozasok += 1
    
    if len(tipp) != 2 or tipp[0] not in oszlopok or tipp[1] not in sorok:
        print("Érvénytelen koordináta! Próbálja újra.")
        probalkozasok -= 1
        continue

    if tipp == cel:
        print(f"Eltalálta! A hajó a(z) {cel} pozíción volt.")
        talalt = True
    else:
        print("Nem talált, próbálja újra!")

print(f"Gratulálok! {probalkozasok} próbálkozásból sikerült.")