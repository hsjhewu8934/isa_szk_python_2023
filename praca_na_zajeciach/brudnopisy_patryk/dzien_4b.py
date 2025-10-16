
my_dict = {"name": "Patryk", "age": 105, "city": "Akapulko"}


for key, value in my_dict.items():
    print(key, value)


# t = 1, 2

# print(type(t))


pilkarze = {"Robert": [34, "FC Barcelona"]}


numbers = [4, 1, 10, 7]
numbers.sort()
print(numbers)


numbers2 = [100, 8, 1]

# print(sorted(numbers2))


# print(list(reversed(numbers2)))

numbers.extend(numbers2)
print(numbers)

numbers.insert(1, "nowy_elemnt")
# print(numbers)

# print(numbers.count(1))

# print(numbers.index("nowy_elemnt"))

pilkarze["Robert"]

pilkarze.get("Robert")