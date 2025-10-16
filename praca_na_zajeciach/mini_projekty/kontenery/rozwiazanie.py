menu = {
    "KAP": ("Kawa czarna", 8.0),
    "LAT": ("Latte", 12.0),
    "HER": ("Herbata", 7.5),
    "CIA": ("Ciastko", 6.0)
}

user_interface = """[1] Pokaz menu
[2] Dodaj do koszyka
[3] Pokaz koszyk
[4] Usun z koszyka
[5] Zaplac i zakoncz
[0] Wyjscie"""


koszyk = []


# break, koszyk.append, menu[klucz][0], sum, koszyk.pop


def pokaz_menu(menu):
    print("--- MENU ---")
    for key, data in menu.items():
        name, price = data
        print(f"[{key}] {name} kosztuje {price}zl")
    print()


def dodaj_do_koszyka(menu, koszyk, skrot):
    if skrot in menu:
        koszyk.append(skrot)
        print(f"Dodane: {menu[skrot][0]} {menu[skrot][1]}zl")
    else:
        print("Nie ma takiej pozycji w menu")


def pokaz_koszyk(koszyk):
    if not koszyk:
        print("\n Koszyk jest pusty")
        return
    print("\n--- ZAWARTOSC KOSZYKA ---")
    for ind in range(len(koszyk)):
        skrot = koszyk[ind]
        nazwa = menu[skrot][0]
        cena = menu[skrot][1]
        print(f"{ind}. {nazwa} - {cena}zl")


def usun_z_koszyka(koszyk, index):
    if 0 <= index < len(koszyk):
        usuniety = koszyk.pop(index)
    else:
        print("Nieprawidlowy numer")


def podsumuj(koszyk):
    ceny = []
    for key in koszyk:
        ceny.append(menu[key][1])
    return sum(ceny)

while True:
    print(user_interface)
    akcja = input("Wybierz akcje [0-5]: ")
    if akcja == "1":
        pokaz_menu(menu)
    elif akcja == "2":
        pokaz_menu(menu)
        skrot = input("Podaj skrot produktu: ").strip().upper()
        dodaj_do_koszyka(menu, koszyk, skrot)
    elif akcja == "3":
        pokaz_koszyk(koszyk)
    elif akcja == "4":
        pokaz_koszyk(koszyk)
        if koszyk:
            nr = int(input("Podaj numer pozycji do usuniecia: "))
            usun_z_koszyka(koszyk, nr)
    elif akcja == "5":
        suma = podsumuj(koszyk)
        pokaz_koszyk(koszyk)
        print(f"\nDo zpłaty: {suma}")
        break
    elif akcja == "0":
        print("Do zobaczenia")
        break
    else:
        print("Nieprawidlowy wybor")
