file = open("praca_na_zajeciach/brudnopisy_patryk/data.txt", "r")

content = file.read()

#print(content)
file.close()



# with open("praca_na_zajeciach/brudnopisy_patryk/data.txt", "r") as file:
#     content = file.read()
#     print(content)


# with open("praca_na_zajeciach/brudnopisy_patryk/nowy_plik.txt", "w") as file:
#     file.write("Linia1 \nLinia2\n")


from pathlib import Path
path = Path("praca_na_zajeciach/brudnopisy_patryk/nowy_plik.txt")
path.exists()
with open("praca_na_zajeciach/brudnopisy_patryk/nowy_plik.txt", "r+") as file:
    # a = file.read()
    #  print(a)
    file.write("88")
    # print(file.read())
