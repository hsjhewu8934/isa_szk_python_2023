rok_urodzenia = 100

if rok_urodzenia % 2 == 0:
    print("Parzysta")
else:
    print("Nieparzysta")


if (rok_urodzenia % 4 == 0 and rok_urodzenia % 100 != 0) or rok_urodzenia % 400 == 0:
    print("Przestepny")
else:
    print("Nieprzestepny")
