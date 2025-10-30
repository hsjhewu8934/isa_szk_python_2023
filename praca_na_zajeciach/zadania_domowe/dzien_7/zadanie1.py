from pathlib import Path

nazwa_pliku = "praca_na_zajeciach/zadania_domowe/dzien_6/notes.txt"

path = Path(nazwa_pliku)
if path.exists():
    with open(nazwa_pliku, "r") as f:
        for number, line in enumerate(f, start=1):
            print(f"{number}: {line.strip()}")
else:
    print("Plik nie zostal znaleziony")



