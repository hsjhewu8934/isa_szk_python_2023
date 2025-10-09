
zmienna1 = None
zmienna1 = "Niepusty string"

# if zmienna1:
#     print(f"{zmienna1} ma wartosc True")


stanowisko = "menadzer"

# if stanowisko == "menadzer":
#     print("Lipton")
# elif stanowisko == "pomagier":
#     print("Tekane")
# else:
#     print("Saga")


# if stanowisko != "menadzer" and stanowisko != "pomagier" and isinstance(stanowisko, str):
#     print("Saga")
# elif stanowisko == "menadzer":
#     print("Lipton")
# else:
#     print("Tekane")

# if stanowisko == "menadzer" or stanowisko == "pomagier":
#     print("Lipton")
# else:
#     print("Tekane")


is_regular_user = False

has_access_to_db = not is_regular_user
access_rejected = is_regular_user


# print(has_access_to_db)

# if not access_rejected:
#     print("Tajne dane")


# print(3 % 2 == 1)



# liczba = input("Podaj liczbe: ")

# if int(liczba) < 5:
#     print("Jest mniejsza")



zmienna = None

# if zmienna is None:
#     print("Jest None")

# if not zmienna:
#     print("Jest None?")



end = False
i = 5

# while not end:
#     print(i)
#     i += 1   # i = i + 1
#     if i == 6:
#         end = True

# print("Wyszedlem z petli")

# fruits = ["apple", "banana", "cherry"]
# for fruit in fruits:
#     print(fruit)


# for i in range(1, 6):
#     print(i)


# names = ["Ala", "Ola", "Tomek"]
# for name in names:
#     print(f"Czesc, {name}")


# for i in range(5):
#     print(i)


# for i in range(1, 10, 2):
#     print(i)

# for i in range(5, 1):
#     # brak elementów
#     print(i, end=" ")


# end = 21
# for i in range(2, end):
#     if i % 2 == 0:
#         if i != end and i != end - 1:
#             print(i, end=",")
#         else:
#             print(i)


# tajna_liczba = 10
# while True:
#     zgadnij = int(input("Zgadnij liczbe od 1 do 10: "))
#     if zgadnij == tajna_liczba:
#         print("Brawo zgadles")
#         break
#     else:
#         print("Sprobuj jeszcze raz")



for i in range(1, 6):
    if i == 3:
        continue
    print(i)


fruits = ["apple", "banana", "cherry"]
prices = [10, 12, 100]


# for i in range(len(fruits)):
#     print(f"Owoc: {fruits[i]} w cenie {prices[i]}")


# for ind, fruit in enumerate(fruits):
#     print(f"Owoc: {fruit} w cenie {prices[ind]}")


# if "kot" not in "kot w butach":
#     print("Znalazlem")


def fizzbuzz(n, dzielnik1, dzielnik2, slowo1, slowo2):
    for i in range(1, n):
        if i % dzielnik1 != 0 or i % dzielnik2 != 0:
            print(i)
        if i % dzielnik1 == 0 and i % dzielnik2 == 0:
            print(f"{slowo1}{slowo2}")
        if i % dzielnik1 == 0:
            print(slowo1)
        if i % dzielnik1 == 0:
            print(slowo2)


fizzbuzz(101, 3, 5, "pies", "kot")
