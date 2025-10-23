def dodaj(a, b):
    return a + b


def odejmij(a, b):
    return a - b


def pomnoz(a, b):
    return a * b


def podziel(a, b):
    if b != 0:
        return a / b
    return "Nie dziel przez zero!"
    # Jednolinijkowa wersja
    # return a / b if b != 0 else "Nie dziel przez zero!"

