class WtryskPaliwa:
    def podaj_paliwo(self):
        print("Wtryskuje")


class Silnik:
    def __init__(self):
        self.wtrysk = WtryskPaliwa()
    
    def uruchom(self):
        print("Uruchamianie silnika")
        self.wtrysk.podaj_paliwo()
        print("Silnik pracuje")
    

class Samochod:
    def __init__(self, marka):
        self.marka = marka
        self.silnik = Silnik()
    
    def jedz(self):
        print("Probuje jechac")
        self.silnik.uruchom()
        print("Jade")


samochod1 = Samochod("BMW")
samochod2 = Samochod("Mercedes")
samochod1.jedz()

samochod2.silnik = "cokolwiek"
