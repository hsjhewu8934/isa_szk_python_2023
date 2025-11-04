class Zwierze:
    def __init__(self, imie):
        self.imie = imie
    
    def ruch(self):
        print(f"{self.imie} porusza się")


class Ptak(Zwierze):
    def ruch(self):
        super().ruch()
        print(f"{self.imie} lata")


class Latajacy:
    def ruch(self):
        print("Unosi się w powietrzu")


class Pelikan(Ptak, Latajacy):
    pass


#p = Pelikan("Piotrek")
#p.ruch()

# print(Pelikan.mro())



class Budget:
    def __init__(self, saldo):
        self.saldo = saldo
        self.dluznicy = ["Patryk"]
    
    def __add__(self, other):
        return self.saldo + other.saldo

    def __len__(self):
        return len(self.dluznicy)

    def __str__(self):
        return f"Budget: {self.saldo}"



b1 = Budget(4)
b2 = Budget(7)

print(b1 + b2)
print(len(b1))

print(b1)
