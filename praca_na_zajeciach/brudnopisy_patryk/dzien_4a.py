zmienna1 = 1
zmienna2 = 1



lista1 = [1, 2, 3]
lista2 = lista1



lista3 = [1, 2, 3]
lista4 = ["kwiatek", "doniczka", "ziemia"]

lista5 = []
lista6 = [1, "dwie", 3, 4]


lista7 = list("dwa")

# print(lista7)
# print(list(1))

lista8 = [i for i in range(11) if i % 2 == 0]
# print(lista8)


lista9 = []
for i in range(11):
    if i % 2 == 0:
        lista9.append(i)


# print(lista9)


lista10 = [1, 2, 7]
lista10.append(3)
# print(lista10)

# print(f"Na pozycji 2, w liscie jest liczba {lista10[2]}")
#print(f"Na pozycji 4, w liscie jest liczba {lista10[4]}")

lista11 = [2, 6, 10, 11, 7]
# print(lista11[1:4:2])

# for element in lista11:
#     print(element + 1)


# for ind in range(len(lista11)):
#     print(lista11[ind])

# nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]


a = 2 ** 3  # 2 do potegi 3

b = pow(2, 3, 3)  # (2 ** 3) % 3

# print(a, b)


krotki1 = (1, 2, 3)

krotka2 = 1, 2, 3

krotka3 = ()

krotka4 = (1, "dwa", 3, 5)

krotka5 = tuple([1, 2, 3])
#print(krotka5)

lista1 = list((1, 4, 5))
#print(lista1)

# krotka6 = tuple(1)

krotka6 = tuple(range(2, 5))
#print(krotka6)

krotka8 = tuple(i for i in range(11))

#print(krotka8)

lista1[1] = "nowy"
# print(lista1)
# krotka8[1] = 2

krotka = (1, [2, 3], 10)

krotka[1].append(3)

#print(krotka)


wynagrodzenia = [("kowalski", 1000000), ("nowak", 20000000)]  # O(n)
wynagrodzenia[0]  # kowalski
wynagrodzenia = {"kowalski": 1000000, "nowak": 2000000}

wynagrodzenia["kowalski"]  # O(1)

slownik2 = dict(klucz="wartosc1", klucz2="wartosc2")


slownik4 = {i: i**2 for i in range(3)}


# slownik_z_lista = {[1, 2, 3]: 1}
# slownik_z_krotka = {(1, 2, 3): 1}

# print(slownik_z_krotka)


fruits = ["banana", "apple", "cherry"]
#fruits.remove("apple")
fruits.pop(1)
print(fruits)
slownik4["nowy_klucz"] = 1098721
# print(slownik4)
slownik4 = {"klucz5": 123, "klucz10": 321, "klucz1": 98}


del slownik4["klucz10"]
print(slownik4)
