from calculator import add, divide

def process_numbers(a, b):
    return {
        "sum": add(a, b),
        "ratio": divide(a, b)
    }
