class Samochod:
    def __init__(self, marka, ilosc_koni_mechanicznych):
        self.marka = marka
        self.ilosc_koni_mechanicznych = ilosc_koni_mechanicznych

    def ile_mam_koni(self):
        return self.ilosc_koni_mechanicznych

    def jedz(self):
        print("Jade na paliwo")

    def status(self):
        print(self.marka)
        print(self.ilosc_koni_mechanicznych)


class SamochodElektryczny(Samochod):

    def __init__(self, marka, ilosc_koni_mechanicznych, pojemnosc_baterii):
        super().__init__(marka, ilosc_koni_mechanicznych)
        self.pojemnosc_bateri = pojemnosc_baterii

    def rozpoznaj_przechodnia(self):
        print("Rozpoznalem trzech")

    def jedz(self):
        print("Jade na prad")

    def status(self):
        super().status()
        print(self.pojemnosc_bateri)


class SamochodBenzyne(Samochod):
    def wydziel_spaliny(self):
        print("Brum")



tesla = SamochodElektryczny("Tesla", 1000000, 123)
print(tesla.marka)

tesla.rozpoznaj_przechodnia()
print(tesla.ile_mam_koni())

tesla.jedz()
tesla.status()
