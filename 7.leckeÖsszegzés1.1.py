import random

lista = []
for _ in range(5):
    szam = random.randint(1, 10)
    lista.append(szam)

osszeg = sum(lista)

print(f"A lista elemei: {lista}")
print(f"A számok összege: {osszeg}")