from typing import Iterable
zmienna = 1


zmienna = [[[[11, 2], {"123"}]]]


def dodaj(a: int, b: int) -> int:
    return a + b


def pomnoz_razy_2(l: Iterable[int]):
    return [elem * 2 for elem in l]


# print(dodaj(1.2, 5.6))


def licz_od_zera(n):
    for i in range(n):
        yield i


generator = licz_od_zera(5)

for liczba in generator:
    print(liczba)
