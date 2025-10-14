liczba = int(input("Podaj liczbe: "))

if 1 <= liczba <= 100:
    print("W zakresie")
else:
    print("Poza zakresem")


if liczba > 0 and liczba % 2 == 0:
    print("OK")
else:
    print("NIE")


parzyste_licznik = 0
for i in range(1, liczba + 1):
    if i % 2 == 0:
        parzyste_licznik += 1


print(f"Liczba parzystych od 1 do {liczba}: {parzyste_licznik}")


x = liczba 

while x >= 0:
    print(x)
    x -= 1

slowo1 = input("Podaj pierwsze slowo: ")
slowo2 = input("Podaj drugie slowo: ")

if slowo1 == slowo2:
    print("Slowa sa takie same (uwzgledniajac wielkosc liter)")
else:
    print("Slowo roznia sie")

if slowo1.lower() == slowo2.lower():
    print("Slowa sa takie same (nieuwzgledniajac wielkosci liter)")
else:
    print("Slowa roznia sie")

