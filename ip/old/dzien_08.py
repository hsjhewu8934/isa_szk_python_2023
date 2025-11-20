print("--------------------DAY 8---------------------")

def get_list_element(lst,index):
    try: 
        return lst[index]
    except AttributeError:
        print("a")
    except TypeError:
        print("not a list ")
    except IndexError:
        print("Incorect index")

lst = [1,2,3,4,5,6]
lst =56
#get_list_element(lst,13)

#import math

class NegativeNumerError(Exception):
    """negative number"""

class EmptyFile(Exception):
    ""

def sqrt_check(number):
    if number < 0:
        raise NegativeNumerError("ereeera ")
    return number**0.5

def read_data():
    try:
        with open("data.txt","r") as f:
            content = f.read()    
            if not content:
                raise EmptyFile("asdsad")
    except FileNotFoundError:
        print("brak pliku")
    except Exception as e:
        print("Error:",e)
    finally:
        print("end")


#print(sqrt_check(4))
read_data()

