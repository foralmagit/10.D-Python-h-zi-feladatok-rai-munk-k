szo = "informatika"

tipp = input("Adjon meg egy betűt: ")

if tipp in szo:
    print(f"A '{tipp}' betű előfordul a szóban.")
else:
    print(f"A '{tipp}' betű nem fordul elő a szóban.")

print(f"A tárolt szó: {szo}")