import random

lista = []
for _ in range(5):
    szam = random.randint(1, 7)
    lista.append(szam)

print(f"A generált lista: {lista}")

try:
    tipp = int(input("Adjon meg egy számot 1 és 7 között: "))
    
    if tipp in lista:
        print(f"A {tipp} szerepel a listában.")
    else:
        print(f"A {tipp} nem szerepel a listában.")
        
except ValueError:
    print("Nem számot adott meg.")