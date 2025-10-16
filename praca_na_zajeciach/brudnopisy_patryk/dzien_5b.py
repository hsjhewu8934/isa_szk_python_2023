def do_nothing():
    """Opis funkcji"""
    return 1


do_nothing()
x = do_nothing


# print(x())


def add(a, b=1, c=2):
    print(f"a={a}")
    print(f"b={b}")
    print(f"c={c}")
    return a + b + c


# print(add(1, b=3))
# print(add(1, b=3, c=3))
# print(add(1, c=17, b=3))


def przywitaj(imie, greeting="Hello"):
    print(f"{greeting} {imie}")


# przywitaj("Patryk")
# przywitaj("Krol Karol", greeting="Witaj szanowny")



def append_to_list_zle(value, my_list=[]):
    my_list.append(value)
    return my_list


print(append_to_list_zle("Patryk"))

print(append_to_list_zle(1.09127891))


print(append_to_list_zle([1, 2, 4]))


def append_to_list_dobre(value, my_list=None):
    if my_list is None:
        my_list = []
    my_list.append(value)
    return my_list