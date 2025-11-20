print('-------------------------------DAY 9 -------------------------')

class Toaster:
#    def __new__(self):
#        print("New object toaster")

    def __init__(self,level =1):
        self.level = level
        print(f"level: {level}")

    def toast(self):
        print(f"Tost gotowy na poziomie {self.level}")

    def increase_level(self):
        if self.level<=5:
            self.level = self.level + 1
        else:
            print("MAksymalny poziom")

#a = Toaster()
#a.toast()
#a.increase_level()
#a.increase_level()
#a.increase_level()
#a.increase_level()
#a.increase_level()
#a.increase_level()


class Kalk:
    def __init__(self):
        print("start klak")
        self.rezultat = 0
        self.mem = []

    def dodaj(self,d):
        self.mem.append(d)
        self.policz_sume()
    def odejmij(self,d):
        self.mem.remove(d)
        self.policz_sume()
    def pomnoz(self,d):
        self.mem = [d * k for k in self.mem]
        self.policz_sume()
        return 
    def policz_sume(self):
        self.rezultat = sum(self.mem)
    def wypisz_rezultat(self):
        print(self.rezultat)

        

#k = Kalk()
#k.dodaj(1)
#k.dodaj(2)
#k.odejmij(1)
#k.pomnoz(3)
#k.policz_sume()
#k.wypisz_rezultat()



