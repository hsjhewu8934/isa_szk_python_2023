def pokaz_dane(*args, **kwargs):
    print(f"args: {args}")
    print(f"arg 1: {args[0]}")
    print(f"kwargs {kwargs}")
    print(f"kwarg wiek {kwargs['wiek']}")


pokaz_dane(1, 2, 3 ,3,3,3,3,3,3)

pokaz_dane(wiek=4, imie="Janek", klucze=[])

pokaz_dane(1, 2, 3 ,3,3,3,3,3,3, wiek=4, imie="Janek", klucze=[])


zmienna_globalna = 1

flaga = True
# if flaga:
#     print(zmienna_globalna)

# zmienna = 10
# def f1():
#     zmienna = 20
#     print(zmienna)


# f1()
# print(zmienna)


# zmienna = 10
# def f1():
#     global zmienna
#     zmienna = 20
#     print(zmienna)


# f1()
# print(zmienna)

# zmienna_globalna = 100

# def zewnetrzna_funckja():
#     zmienna_lokalna = 50

#     def wewnetrzna_funkcja():
#         nonlocal zmienna_lokalna
#         zmienna_lokalna = 1000        
#         print(zmienna_lokalna)
    
#     wewnetrzna_funkcja()
#     print(zmienna_lokalna)

# zewnetrzna_funckja()


def przywitaj(imie):
    return f"Czesc {imie}"


powitanie = przywitaj

# print(powitanie("Ania"))



def wykonaj_funkcje(funkcja, imie):
    print(funkcja(imie))

# wykonaj_funkcje(przywitaj, "Patryk")



def mnoznik(n):
    def pomnoz(x):
        return x * n
    
    return pomnoz

podwoj = mnoznik(2)
potroj = mnoznik(3)

# print(podwoj(10))
# print(potroj(4))


kwadrat = lambda x: x**2


def kwadrat(x):
    return x ** 2

# print(kwadrat(4))


# Biblioteka (nie nasz kod)
def odczytaj_z_bazy(postprocess):

    # Symulacja czytania z bazy
    a = 123

    return postprocess(a)



# print(odczytaj_z_bazy(lambda x: x * 2))


def pomnoz_razy_dwa(x):
    return x * 2

liczby = [1, 2, 3, 8]
zmodyfikowane_liczby = list(map(lambda x: x * 2, liczby))  # Eleganckie
zmodyfikowane_liczby2 = list(map(pomnoz_razy_dwa, liczby))  # Nieeleganckie
zmodyfikowane_liczby4 = [element * 2 for element in liczby]
print(zmodyfikowane_liczby)
print(zmodyfikowane_liczby2)
print(zmodyfikowane_liczby4)
zmodyfikowane_liczby3 = list(map(lambda x: x * 2  // 2 + 1 + 131 % 4, liczby))  # Nieeleganckie


def czy_parzyste(x):
    return x % 2 == 0
liczby_parzyste = list(filter(lambda x: x % 2 == 0, liczby))
liczby_parzyste2 = [element for element in liczby if element % 2 == 0]
liczby_parzyste3 = list(filter(czy_parzyste, liczby))
print(liczby_parzyste)
print(liczby_parzyste2)
print(liczby_parzyste3)


x = 10

def test():
    x = 5
    globals()['x'] = 20
    print(x)

test()
print(x)


