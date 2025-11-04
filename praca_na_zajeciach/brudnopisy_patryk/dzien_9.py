def zaszczekaj():
    print("Hau")


# zaszczekaj()
# zaszczekaj()


class Samochod:
    def __init__(self, marka, model):
        self.marka = marka
        self.model = model

    def daj_gazu(self):
        print(f"robi brum")


samochod1 = Samochod("Ferrari", "Clio")
# print(samochod1)
# print(samochod1.marka)


# samochod1.daj_gazu()



class BankAccount:
    def __init__(self):
        self.balance = 0
    
    def deposit(self, amount):
        self.balance += amount


pko_acount = BankAccount()
print(pko_acount.balance)
pko_acount.deposit(10)
pko_acount.deposit(-5)

pko_acount.deposit(10000000)


alior_acount = BankAccount()
alior_acount.deposit(10)


print(pko_acount.balance)
print(alior_acount.balance)
