class Kalkluator:
    def __init__(self):
        self.liczby = []
        self.rezultat = 0
    
    def dodaj(self, liczba):
        self.liczby.append(liczba)
        self.policz_sume()

    def odejmij(self, liczba):
        self.liczby.remove(liczba)
        self.policz_sume()

    def pomonoz(self, liczba):
        self.liczby = [x * liczba for x in self.liczby]
        self.policz_sume()
    
    def policz_sume(self):
        self.rezultat = sum(self.liczby)
    
    def wypisz_resultat(self):
        print(f"Rezultat: {self.rezultat}")


k = Kalkluator()
k.dodaj(10)
k.dodaj(5)
k.dodaj(20)
k.odejmij(20)
k.wypisz_resultat()
k.pomonoz(2)
k.wypisz_resultat()


## Nie implementuje "atybutu klasy" oraz "atrybutu prywatnego" (4 podpukt)
todo_app/
├─ app.py    aplikacja konsolowa (petla while)
├─ manager.py   (posiada lite obiektow Task i przeprowadza na nich operacje)
├─ models.py  (klasa Task)
├─ storage.py  (zapisz do pliku, odczytaj z pliku) (dla chetnych)
