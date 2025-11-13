class MathTools:
    @staticmethod
    def add(a, b):
        return a + b


math_tools = MathTools()
print(math_tools.add(1, 2))
print(MathTools.add(2, 3))




class Person:
    count = 0

    def __init__(self, name, age):
        Person.count += 1
        self.name = name
        self.age = age

    @classmethod
    def how_many(cls):
        return f"Utworzono {cls.count} - osob"

    @classmethod
    def from_dict(cls, d):
        return cls(
            d["name"], d["age"]
        )


p1 = Person("Jan", 15)
p2 = Person("Kazik", 20)

# print(Person.how_many())

p3 = Person.from_dict({"name": "Krystian", "age": 17})

# print(Person.how_many())



class User:
    def __init__(self):
        self.__password = "tajne"
        self._password = "tajne"
        self.name = "name"

    def set_password(self, new_password):
        if new_password is None:
            raise ValueError("Password cannot be None")
        self.__password = new_password

    def get_password(self):
        return self.__password[:10]




user = User()
# user.__password  # Blad

# print(user._User__password)


class Dog:
    species = "Canis familiaris"

    def __init__(self, name):
        self.name = name


d1 = Dog("Burek")
d2 = Dog("Azor")

print(d1.species)
print(d2.species)
print(id(d1.species))
print(id(d2.species))


d1.species = "New"
print(d1.species)
print(d2.species)
print(id(d1.species))
print(id(d2.species))
