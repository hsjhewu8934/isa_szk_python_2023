
liczby = list(range(10, 101, 10))

print(liczby[1], liczby[-1])
print(liczby[3])
print(liczby[-3:])
print(liczby[:5:2])
print(liczby[4:8])


# Opcja nr 1
nowa_zmienna = liczby.reverse()
print(liczby)

# Opcja poręczna
#print(liczby[::-1])
