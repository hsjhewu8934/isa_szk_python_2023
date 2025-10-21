def calculate(operation: str, *args: tuple[float], **kwargs: dict[str, float]):
    if operation == "add":
        # results = sum(args) + sum(kwargs.values())
        result = 0
        for arg in args:
            result += arg
        for kwarg in kwargs.values():
            result += kwarg
    elif operation == "multiply":
        result = 1.0
        for arg in args:
            result *= arg
        for kwarg in kwargs.values():
            result *= kwarg
    elif operation == "average":
        result = sum(args) / len(args)

    
    return float(result)

result = calculate("add", 1, 1.3, 5, age=5, weight=5.6)
print(result)
result = calculate("multiply", 1, 1.3, 5, age=5, weight=5.6)
print(result)
result = calculate("average", 1, 1.3, 5, age=5, weight=5.6)
print(result)

