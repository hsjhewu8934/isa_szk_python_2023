print("------------------------------DAY 10 ----------------------")

class MathTools:
    @staticmethod
    def add(a,b):
        return a + b

math_tools = MathTools()
#print(math_tools.add(1,2))
#print(MathTools.add(1,2))


class Person:
    count = 0

    def __init__(self,name,age):
        Person.count += 1
        self.name = name
        self.age = age

    @classmethod
    def how_many(cls):
        return f"Utworozno {cls.count} - osob"

    @classmethod
    def from_dict(cls,d):
        return cls( d["name"],d["age"])


p1 = Person("Jan" ,15)    
p2 = Person("Kazik" , 20)

#print(Person.how_many())

p3 = Person.from_dict({"name":"Krystian","age" : 17})

#print(Person.how_many())

class User:
    def __init__(self):
        self.__password = "tajne"
        self._password = "tajne2"
    
    def set_password(self,new_password):
        if new_password is None:
            raise ValueError("Pasword none")
        self.__passsword = new_password

    def get_password(self):
        return self.__password[:10]


user = User()        
# user.__password # Blad

#print(user._User__password)

class Student:
    count = 0

    def __init__(self,anme):
        Student.count += 1 
        self._grades = []

    def add_grade(self,grade):
        self._grades.append(grade)
        
    
    def average(self):
        return sum(self._grades)/len(self._grades)

    @classmethod
    def how_many(cls):
        return f"Number of Students: {cls.count}"

    @staticmethod
    def is_valid_grade(grade):
        return 1 <= grade <=6


s1 = Student("Pawel")
s1 = Student("Kazik")

s1.add_grade(2)
s1.add_grade(3)

#print(s1.average())

#print(Student.how_many())


class Osoba():
    def __init__(self,first_name,last_name,birth_date):
        self.first_name = first_name
        self.last_name = last_name
        self.birth_date = birth_date

    def view(self):
        print(f"{self.first_name} {self.last_name} {self.birth_date}")

class Student(Osoba):
    def __init__(self,first_name,last_name,birth_date,numer_indeksu,grades = None):
        super().__init__(first_name,last_name,birth_date)
        self.numer_indeksu = numer_indeksu
        self.grades = grades or []

    def average(self):
        return sum(self.grades) / len(self.grades)
    
    def view(self):
        super().view()
        print(f"  indeks {self.numer_indeksu} average grades:{self.average()}")


class Pracownik(Osoba):
    def __init__(self,first_name,last_name,birth_date,pensja):
        super().__init__(first_name,last_name,birth_date)
        self.pensja = pensja

    def view(self):
        super().view()
        print(f"  pensja :{self.pensja}")        


#o =[Osoba("Adam","Nowak","1945-07-01"), Pracownik("Kazik","Giewont","1989-04-23",12300),
# Student("Janina","Trzask","2003-03-12",2342342,[2,3,4])]

#for p in o:
#    p.view()
    
#o1.view()
#o2.view()
#o3.view()

class Owoc:
    def __init__(self,nazwa,kolor,cena):
        self.nazwa = nazwa
        self.kolor = kolor 
        self.cena = cena

    def __str__(self):
        return f"Nazwa : {self.nazwa} ,kolor {self.kolor} , cena: {self.cena}"

    def __eq__(self,other):
        return (
                self.nazwa == other.nazwa and
                self.kolot == other.kolor and
                self.cena == other.cena
                )
    def __lt__(self,other):
        return self.cena < other.cena


jablko = Owoc("Jabłko","czerwony",2.3)
banan = Owoc("Banan","żółty",3)
drugie_jablko = Owoc("Jabłko","zielony",2.5)

#print(jablko)
#print(jablko == banan)
#print(jablko < banan)



