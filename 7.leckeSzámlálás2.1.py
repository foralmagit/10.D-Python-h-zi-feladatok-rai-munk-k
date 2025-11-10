szavak = ["Alma", "Körte", "autó", "Barack", "asztal", "narancs", "Ananász"]
talalatok = []
db = 0

for szo in szavak:
    if szo.startswith("a") or szo.startswith("A"):
        db += 1
        talalatok.append(szo)

print(f"A listában {db} darab 'a' vagy 'A' betűvel kezdődő szó van.")
print("Ezek a következők:")
for szo in talalatok:
    print(szo)