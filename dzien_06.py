print('--------------------START DZINE 666666 -------------------')

#def dd_new_elements(cnt)

def pokaz_dane(*args, **kwargs):
    print(f"args: {args}")
    print(f"args: {args[0]}")
    print(f"args: {kwargs}")
    print(f"args: {kwargs['wiek']}")

#a = 'foo'

#print(f"main: {a}")

def my_func(a = 'bar'):
    #globals()['a'] = a
    print(f"my_func:(local) {a}")
    print(f"my_func:(global:before) {globals()['a']}")
    globals()['a'] = a
    print(f"my_func:(global:after) {globals()['a']}")
    print(f"my_func:(local) {a}")

#print(f"main: {a}")

#pokaz_dane(1,2,3,4,5,5,5,5)
#pokaz_dane(1,2,3,1,2,3,1,2,3,wiek=4, imie ="Janek",klucze = [])

#my_func("ccc")
#print(f"maina: {a}")

def mnoznik(n):
    def pomnoz(x):
        return x * n

    return pomnoz

#podwoj = mnoznik(2)
#potroj = mnoznik(3)

#print(podwoj(10))
#print(potroj(4))

def dodaj(a :int , b: int) -> int:
    return a + b


#print(dodaj(1,2))
#print(type(dodaj(1,3.4)))

def calculate(operations :str,*args,**kwargs) -> float:
    if operations == "add":
        return sum(args) + sum(kwargs.values())
    if operations == "multiply":
        return 2
    if operations == "average":
        return sum(args) / len(args)
        

#print(calculate("add",1,2,3,bonus=4,penalty=5.2))
#print(calculate("multiply",1,2,3,bonus=4,penalty=5.2))
#print(calculate("average",1,2,3,bonus=4,penalty=5.2))

users = [
       {"name" : "Ala","age":19, "active": True},
       {"name" : "Tomek","age":15, "active": True},
       {"name" : "Ola","age":25, "active": False},
       {"name" : "Jan","age":30, "active": True},
]

print(users)

def filter_active_adults(users: list[dict]) -> list[str]:
    dd = list(filter(lambda x: x["age"]>=18 and x["active"],users))
    return ([ x["name"] for x in dd ])

#print(filter_active_adults(users))

import math
import random as rd

print(math.sqrt(64))
print(math.sin(math.radians(90)))
print(math.pi)
print(round(math.pi,2))

tt = round(rd.random()*6,0)
print(tt)
if tt == 6:
    print("Gratulacje,wygrales")

zz = rd.randint(1,6)
if zz == 6:
    print("Gratulacje")

#help(math)
print('----------------------END DZINE 6 -------------------')

