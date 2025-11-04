class WtryskPaliwa:
    def podaj_paliwo(self):
        print("Wtryskuje")


class Silnik:
    def __init__(self, wtrysk):
        self.wtrysk = wtrysk
    
    def uruchom(self):
        print("Uruchamianie silnika")
        self.wtrysk.podaj_paliwo()
        print("Silnik pracuje")
    

class Samochod:
    def __init__(self, marka, silnik):
        self.marka = marka
        self.silnik = silnik
    
    def jedz(self):
        print("Probuje jechac")
        self.silnik.uruchom()
        print("Jade")


wtrysk = WtryskPaliwa()
silnik = Silnik(wtrysk)
samochod = Samochod("BMW", silnik)
samochod.jedz()
