try:
    with open("data.txt", "r") as file:
        content = file.read()
        if len(content) == 0:
            print("Plik jest pusty")
        else:
            print("Zawartosc:")
            print(content)
except FileNotFoundError:
    print("Plik nie zostal znaleziony")
except Exception as e:
    print(f"Wystapil inny blad: {e}")
finally:
    print("Operacja zakonczona")



