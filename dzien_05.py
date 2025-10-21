print('--------------------START DZINE 5 -------------------')

def ex_1():
    string = "asd"
    l = ["a","s","d"]
    t = ("a","s","d")
    s = {"a":"b","s":"z","d":"e"}

    print(len(string))
    print(len(l))
    print(len(t))

    print(len(s))

    print(min(string))
    print(min([5,2,7,100]))
    print(sum([5,2,7,100]))

    print(any([True,False,True,True,True]))
    print(any([False,False]))

    print(all([True,False,True,True,True]))
    print(all([False,False]))
    print(any([True,True]))

    imiona = ["Patryk","Maciek","jacek"]

    for imie in imiona:
        if imie[0].isupper():
            print("Ok")
        else:
            print("Nie ok ")

    #rint([ .isupper() for imie in imiona]) 

def zad_5_01():
    lista = [1,2,3,4,-5]

    print(sum(lista))
    print(min(lista))
    print(max(lista))
    print(all([ i > 0 for i in lista]))
    print(any([ i < 0 for i in lista]))

def zad_5_02():
    zakupy = ["Kapusta","Arbuz","Papier","Kosa"]    
    print(zakupy)
    zakupy.append("Ekierka")
    zakupy.append("Rzodkiew")
    print(zakupy)
    zakupy.sort()
    print(zakupy)
    zakupy.reverse()
    print(zakupy)
    zakupy.remove("Arbuz")
    print(zakupy)

def zad_5_03():
    dziennik = [("Adam",3),("Beata",4),("Kazik",5)]
    print(dziennik)
    names = [stu[0] for stu in dziennik]
    print(names)
    dics = {key : value for key, value in dziennik}
    print(dics)
    dziennik2 = [(stu[0],stu[1] + 2) for stu in dziennik]
    print(dziennik2)

def p_interfejs():    
    print("""[1] Pokaz menu
[2] Dodaj do koszyka
[3] Pokaz koszyk
[4] Usun z koszyka
[5[ Zaplac i zakoncz
[0] Wyjscie""")

def pokaz_menu(menu):
    for key, data in menu.items():
        name ,price = data
        print(f"Produkt:{key} {name} kosztuje {price}")

def dodaj_do_koszyka(menu,koszyk,towar):
    koszyk.append(menu.get(towar))

def pokaz_koszyk(koszyk):
    if len(koszyk) == 0:
        print("Koszyk pusty")
        return
    for item in koszyk:
        name ,price = item
        print(f"Produkt: {name} kosztuje {price}")

def usun_z_koszyka(koszyk,towar):
        koszyk.remove(towar)

def podsumuj(koszyk):
    suma =0
    if len(koszyk) == 0:
        return
    for item in koszyk:
        name ,price = item
        suma = suma + price
    print(f"Kwota do zaplaty: {suma}")
    exit(1)




def mini_pr():
    print("Mini projekt")
    koszyk = []
    #execfile("./praca_na_zajeciach/mini_projekty/kontenery/przykladowe_dane.py")
    #exec(open("./praca_na_zajeciach/mini_projekty/kontenery/przykladowe_dane.py").read())
    from praca_na_zajeciach.mini_projekty.kontenery.przykladowe_dane import menu
    while True:
        p_interfejs()
        akcja = input("Wybierz akcje [0-5]:")
        if akcja == "1":
            pokaz_menu(menu)
        elif akcja == "2":
            towar = input("Podaj symbol towaru z menu:")
            dodaj_do_koszyka(menu,koszyk,towar)
        elif akcja == "3":
            pokaz_koszyk(koszyk)            
        elif akcja == "4":
            towar = input("Podaj symbol towaru do usuniecia z koszyka:")
            usun_z_koszyka(koszyk,towar)
        elif akcja =="5":
            podsumuj(koszyk)
        elif akcja == "0":
            break

def calculate_price(price,quantity=1,discount_percent=0):
    dd = price * quantity * (100 - discount_percent)
    return dd


#    p_interfejs()
#    print(menu)
print('---------------call function')
#ex_1()
#zad_5_01()
#zad_5_02()
#zad_5_03()
#mini_pr()
print(calculate_price(5))
print(calculate_price(5,2))
print(calculate_price(5,2,50))
print('----------------------END DZINE 5 -------------------')


