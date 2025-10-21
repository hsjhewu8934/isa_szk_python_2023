def add_new_elements(cnt, numbers=None):
    if numbers is None:
        numbers = []
    for i in range(cnt):
        numbers.append("nowy_element_" + str(i+1))

    return numbers


lista1 = add_new_elements(3)
print(lista1)

lista2 = add_new_elements(4)

print(lista2)


lista3 = [1, 2, 3]
lista4 = add_new_elements(2, numbers=lista3)
print(lista3)

