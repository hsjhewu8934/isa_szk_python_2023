class Owoc:
    def __init__(self, nazwa, kolor, cena):
        self.nazwa = nazwa
        self.kolor = kolor
        self.cena = cena
    
    def __str__(self):
        return f"Nazwa: {self.nazwa}, kolor: {self.kolor}, cena: {self.cena} zl/kg"

    def __eq__(self, other):
        return (
            self.nazwa == other.nazwa and
            self.kolor == other.kolor and
            self.cena == other.cena
        )
    
    def __lt__(self, other):
        return self.cena < other.cena


jablko =  Owoc("Jablko", "czerwony", 4.5)
banan = Owoc("Banan", "zolty", 6)
drugie_jablko = Owoc("Jablko", "czerwony", 4.5)

print(jablko)
print(jablko == banan)
print(jablko < banan)

