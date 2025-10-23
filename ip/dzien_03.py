def calculator(a,b):
    print(a + b)
    print(a - b)
    print(a * b)
    print(a / b)

calculator(1,2) 

def add_numbers():
    pierwsza = input('pierwsza:')
    druga =  input('druga:')
    pierwsza = int(pierwsza)
    druga = int(druga)
    suma = pierwsza + druga
    print(suma)

#add_numbers()

z1 = None
z1 = "test"

if z1:
    print(f"{z1} ma wartosc true")

stanowisko = 123

if stanowisko == "menedzer":
    print("Lipton")
elif stanowisko == "pomagier":
    print("Tekane")
else:
    print("Saga")


if stanowisko != "menedzer" and stanowisko != "pomagier":
    print("Saga")
elif stanowisko == "menedzer":
    print("Lipton")
else:
    print("Tekane")

is_regular_user = True
print(is_regular_user)
print(not is_regular_user)
#print(!is_regular_user)

has_access_to_db = not is_regular_user
print(has_access_to_db)
if has_access_to_db:
    print("Tajne dane")
  

def check_bd():
    year = int(input("Year of birth:"))
    if (not year % 2):
        print("Parity")
    if (year % 4 == 0) and ((not year  % 100 == 0) or (year % 400 ==0)):
        print("przestepny")
print("check_bd---------------------------")
#check_bd()

def check_password():
    i = 1
    zalogowano = False
    while i < 4 and not zalogowano:
        i += 1 
        passw = input("Password:")
        if passw == "python":
            zalogowano = True
            print("Zalogowano")
    if not zalogowano:
        print("nie zalogowano - przekroczono liczbe powtórzen")

#check_password()

print("for each -----------------------------")
def feach():
    fruits = ["apple","banana","cherry"]
    for fruit in fruits:
        print(fruit)

#feach()

def feachi():
    names = ["Ala","Ola","Tomek"]
    for name in names:
        print(f'Cześć {name}')

#feachi()

def z_parzy():
    for i in range(2,21):
        if not i % 2:
            print(f'{i} - parzysta')

#z_parzy()

print("zakupy ---------------------------------------------")

def zakupy():
    shopping = ["milk","bread","eggs","chocolate","water","coffee"]
    for index,item in enumerate(shopping, start = 1):
        print(index,item)
        if (item == "chocolate"):
            print("Omine czekolade")
            continue
        if (item =="coffee"):
            print("Mama czekolade koncze zakupy")
            break

#zakupy()        

def check_zn_pass():
    digit = False
    lower = False
    upper = False
    passw = input("Password:")
    for c in passw:
        if c.islower() and not lower:
            lower = True
            print("lower ok")
        if c.isupper() and not upper:
            upper = True
            print("upper ok")
        if c.isdigit() and not digit:
            digit = True
            print("digit ok")

#check_zn_pass()     

def exercise(n,d1,d2,fizz,buzz):
    for i in range(1,n+1,1):
        if i % d1 == 0:
            print(f"{fizz}")
        elif i % d2 == 0:
            print(f"{buzz}")
        elif i % d1 == 0 and i % d2 ==0:
            print(f"{fizz}{buzz}")
        else:
            print(i)

exercise(100,3,5,"Fizz","Buzz")
exercise(20,3,7,"A","B")

