moja_zmienna = 123
if (moja_zmienna <2 ):
    print(True)

print(moja_zmienna)    
moja_zmienna = "asd"
anna ="Anna"
kamil="Kamil"

print(f'hej {anna}')
print('Dzien dobry' + anna)
print(f'Dzien dobry Panie {kamil}')
print('cześć d')

def powitaj(name):
    print(f'Cześć {name}')

powitaj('Darek')

a = int(input('a:'))
b = int(input('b:'))
c = a +b
print(f'Wynik :{c}')


def process_name(name):
    print(name.upper())
    print(name.lower())
    print(len(name))

process_name(input('Podaj name:'))

