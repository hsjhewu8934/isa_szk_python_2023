
flag = False
if flag:
    b = a + 1

# float("czesc")  # ValueError

# "a" + 1.2  # TypeError


# d = {}
# d["key"]


# l = []
# l[1]


def divide(a, b):
    return a / b


# print(divide(10, 1))


# try:
#     value = float(input("Podaj liczbe: "))
#     print("Jestem tutaj")
#     print(10 / value)
#     # Bardzo wazna operacja
# except ZeroDivisionError:
#     print("Nie dziel przez zero!")
# except ValueError:
#     print("To nie byla liczba")
# else:
#     print("Udało się bez błędów!")
# finally:
#     print("Koniec programu")



def funkcja_z_bledem():
    raise ValueError()


# try:
#     funkcja_z_bledem()
# except ValueError:
#     print("Obsluguje ValueError")
# except IndexError:
#     print("Obsluguje IndexError")
# except Exception as e:
#     print("Łapię wszystko")
#     print("Sprzatam")
#     raise e
    


class InvalidAgeError(Exception):
    """This exception is raised, when user passes invalid age."""


def register_usage(age: int):
    if age < 18:
        raise InvalidAgeError("Exception message")


try:
    register_usage(16)
except InvalidAgeError as e:
    print(f"Za malo lat {e}")

