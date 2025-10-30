import math

class NegativeNumberError(Exception):
    """Raised when negative number given."""



def sqrt_check(number):
    if number < 0:
        raise NegativeNumberError()
    return math.sqrt(number)



print(sqrt_check(-1))
