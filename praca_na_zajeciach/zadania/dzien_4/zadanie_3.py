pilkarze = {"Robert": [34, "FC Barcelona"], "Leo": [36, "Inter Miami"], "Jacek": [40, "Real Madryt"]}


for imie, dane in pilkarze.items():
    print(f"{imie}: {dane[0]} lat, klub: {dane[1]}")


kluby = []
for imie, dane in pilkarze.items():
    kluby.append(dane[1])

print(kluby)

mlodzi = []
for imie, dane in pilkarze.items():
    if dane[0] < 25:
        mlodzi.append(imie)

print(mlodzi)


imiona = []
for imie, dane in pilkarze.items():
    imiona.append(imie)

krotka = tuple(imiona)

print(krotka)

krotka2 = tuple(pilkarze.keys())
print(krotka)

