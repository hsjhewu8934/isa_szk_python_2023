string = "sad"
l = ["a", "s", "d"]
t = ("a", "s", "d")
s = {"a": "b", "s": "z", "d": "e"}


# print(len(string))
# print(len(l))
# print(len(t))

# print(len(s))


# print(min(string))

# print(min([5, 2, 7, 100]))

# print(sum([5, 2, 7, 100]))

# print(any([True, False, True, True, True]))
# print(any([False, False]))




# print(all([True, False, True, True, True]))
# print(all([False, False]))
# print(all([True, True]))


imiona = ["Patryk", "Maciek", "Jacek"]


# for imie in imiona:
#     if imie[0].isupper():
#         print("Ok")
#     else:
#         print("Nie ok")


# print([imie[0].isupper() for imie in imiona])
# print(all([imie[0].isupper() for imie in imiona]))



d = {x: x ** 2 for x in range(1, 6)}

print(d)



d1 = {}
for x in range(1, 6):
    d1[x] = x**2

print(d1)


t = (1, 4, 6, "Franek", "Kimono")
wiek = t[0]
wrost = t[1]
ubior = t[4]


wiek, wzrost, ocena, imie, ubior = t



my_tuple = [(1, 2, 3), (4, 100, "Franek")]
for a, b, c in my_tuple:
    print(a, b, c)



nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print(nested_list[0][1])

