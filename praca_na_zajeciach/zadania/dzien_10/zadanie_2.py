class Osoba:
    def __init__(self, imie, nazwisko, rok_urodzenia):
        self.imie = imie
        self.nazwisko = nazwisko
        self.rok_urodzenia = rok_urodzenia
    

class Student(Osoba):
    def __init__(self, imie, nazwisko, rok_urodzenia, numer_indeksu, oceny=None):
        super().__init__(imie, nazwisko, rok_urodzenia)
        self.numer_indeksu = numer_indeksu
        self.oceny = oceny or []

    def srednia_ocen(self):
        if not self.oceny:
            return 0
        return sum(self.oceny) / len(self.oceny)


class Pracownik(Osoba):
    def __init__(self, pensja, *args):
        super().__init__(*args)
        self.pensja = pensja

    def prezentacja(self):
        return f"Pracownik {self.imie} {self.nazwisko}, rok urodzenia {self.rok_urodzenia}"


student = Student("Jan", "Kowalski", 2000, "S12345", [4, 3.5, 5, 5, 5])
pracownik = Pracownik(65000, "Anna", "Nowak", 1990)

print(student.srednia_ocen())
print(pracownik.prezentacja())
