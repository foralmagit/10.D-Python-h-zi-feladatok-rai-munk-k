szavak = ["Elem", "Körte", "Eper", "Barack", "egres", "szem", "dinnye"]
talalatok = []
db = 0

for szo in szavak:
    if "e" in szo or "E" in szo:
        db += 1
        talalatok.append(szo)

print(f"A listában {db} darab 'e' vagy 'E' betűt tartalmazó szó van.")
print("Ezek a következők:")
for szo in talalatok:
    print(szo)