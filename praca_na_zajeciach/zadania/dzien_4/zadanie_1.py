lista1 = [i for i in range(1, 11)]
print(lista1)


print(lista1[2])
print(lista1[3:6])

print(lista1[9])
print(lista1[len(lista1) - 1])

print(lista1[-1])


for element in lista1:
    print(element)


for ind in range(len(lista1)):
    print(lista1[ind])


lista_kwadratow = [value**2 for value in lista1]
print(lista_kwadratow)
