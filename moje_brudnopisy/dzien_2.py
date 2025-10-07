moja_zmienna = 123

# if (moja_zmienna < 2):
#     print(True)

# print(moja_zmienna)
moja_zmienna = "asd"



anna = "Anna"
kamil = "Kamil"

# print(f"Cześć {anna}")
# print("Dzień dobry Panie  " + anna)
# print(f"Dzień dobry Panie {kamil}")
# print("Cześć Patryk")



def powitaj(name, wiek):
    print(f"Czesc {name} masz {wiek} lat")


def wyprodukuj_litere():
    b = 1 + 2
    return str(b)


wyprodukowana_litera = wyprodukuj_litere()
print(wyprodukowana_litera)


wartosc_zwrocona_przez_powitaj = powitaj("niewazne co", 0)

print(wartosc_zwrocona_przez_powitaj)


powitaj("Mariusz", 30)
powitaj("Anna", 20)
powitaj("Patryk", "70")

powitaj(70, "Patryk")
        
print('Dzialasz?')

print(len("Patryk"))
print(type(123))
print(type("123"))
print(round(1.2))

print('Print ""')


# user_input = input("Podaj liczbę całkowitą: ")

# print(type(user_input))

# user_input_int = int(user_input)

# print(f"Po castowaniu, typ: {type(user_input_int)}")


# print(f"User podał {user_input}")
# print(f"User podał {user_input_int}")


imie = "   Janek  "

print(imie.upper())
print(imie.lower())
print(imie.strip().lower())
print(imie.replace("Ja", "ty"))

zdanie = "Jakies zdanie, z kilkoma slowami"
print(type(zdanie))
podzielone_zdanie = zdanie.split(sep=",")

print(type(podzielone_zdanie))
print(podzielone_zdanie)
