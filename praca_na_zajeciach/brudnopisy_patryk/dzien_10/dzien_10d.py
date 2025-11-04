
# Opcja nr 1 - 3 klasy
class SamochodBenzyna:
    def jedz(self):
        print("Samochodz jedzie na paliwo")
    

class SamochodElektryczny:
    def jedz(self):
        print("Samochod jedzie na prad")


samochody = [SamochodBenzyna(), SamochodElektryczny()]

for samochod in samochody:
    samochod.jedz()



# Opcja nr 2 - jedna klasa
class Samochod:

    def __init__(self, naped):
        self.naped = naped

    def jedz_na_paliwo(self):
        print("Samochodz jedzie na paliwo")
    
    def jedz_na_prad(self):
        print("Samochodz jedzie na paliwo")


samochody = [Samochod("Benzyna"), Samochod("Prad")]

for samochod in samochody:
    if samochod.naped == "Benzyna":
        samochod.jedz_na_paliwo()
    elif samochod.named == "Prad":
        samochod.jedz_na_prad()
    else:
        raise ValueError()
