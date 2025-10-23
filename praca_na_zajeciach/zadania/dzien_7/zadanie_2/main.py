import sys
from kalkulator import dodaj, odejmij, podziel, pomnoz


a = float(input("Podaj pierwsza liczbe: "))
b = float(input("Podaj druga liczbe: "))
operacja = input("Wybierz operacje [+ - * /]")
if operacja == "+":
    wynik = dodaj(a, b)
elif operacja == "-":
    wynik = odejmij(a, b)
elif operacja == "*":
    wynik = pomnoz(a, b)
elif operacja == "/":
    wynik = podziel(a, b)
    if isinstance(wynik, str):
        print(wynik)
        sys.exit(1)


print(f"Wynik: {wynik}")
