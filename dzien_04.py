print('--------------------START DZINE 4 -------------------')

z1 =1
z2 =1

lista1 = [1,2,3]
lista2 = lista1

lista3 = [1,2,3]
lista3 = ["kwiatek", "doniczka", "ziemia"]

lista5 = []
lista6 = [1, "dwie" , 3, 4]

lista7 = list("dwa")

print(lista7)
#print(list(1))

lista8 = [i for i in range(11) if i % 2 == 0]
print(lista8)

lista9 = []
for i in range(11):
    if i % 2 == 0:
        lista9.append(i)

print(lista9)

lista10 = [1,2,7]
lista10.append(3)
print(lista10)
print(f"Na pozycji 2 w liscie jest liczba{lista10[2]}")

print(lista10[2:])
print(lista10[:3])

nested_list = [[1,2,3],[4,5,6],[7,8,9]]
print(nested_list[2])

lista11 = [1,2,3,4,5,6,7,8,9]
print(f"lista11:{lista11}")
print(lista11[1:6:5])

for element in lista11:
    print(element +1)

for ind in range(len(lista11)):
    print(lista11[ind])

print('---------------------def function------------')

def zadanie_4_01():
    z1 = [i for i in range(1,11)]
    z1 = []
    for i in range(10):
        z1.append(i)
#    print(z1)
    print("zadanie 4 01")
    print(z1[2])
    print(z1[3:6])
    print(z1[len(z1) - 1])
    print(z1[-1])
    for i in z1:
        print(i)
    for i in range(len(z1)):
        print(i)
#    third_list = [x for x in z1 if x['name'] != (y for y in second_list)] 
    third_list = [z1[i] ** 2 for i in z1 ]
    print(third_list)

#krotka = (1,[2,3],4)
#krotka[1].append(3)

#print(f"krotka:{krotka}")
def zadanie_4_02():
    liczba = [i for i in range(10,101,10)]
    print(f"Lista liczba:{liczba}")
    print(f"fist:{liczba[1]} last:{liczba[-1]}")
    print(f"third:{liczba[3]}")
    print(f"last 3:{liczba[-3:]}")
    print(f"every 2: {liczba[::2]}")
    print(f"4_7:{liczba[4:8]}")
    print(f"fun reverse:{liczba[::-1]}")

def zadanie_4_03():
    print("------------zadanie 4 03 -----------")
    pilkarze = {"Adam":[43,"Klub 1"],"Bernard":[24,"Klub 2"],"Cezary":[63,"Klub 3"]}
    print(f"pilkarze:{pilkarze}")
    for key,value in pilkarze.items():
        print(value[1])
    lista1 = [key for key,value in pilkarze.items() if value[0] < 25]
    print(lista1)
    tup = tuple(key for key,val in pilkarze.items() )
    print(tup)




print('---------------------call function ----------')
#zadanie_4_01()
#zadanie_4_02()
zadanie_4_03()
print('--------------------END   DZINE 4 -------------------')
