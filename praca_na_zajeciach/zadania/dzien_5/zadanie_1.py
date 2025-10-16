oceny = [1, 3, 5, 1.5]


print(f"Suma: {sum(oceny)}")

print(f"Min: {min(oceny)}")
print(f"Max: {max(oceny)}")

print(f"Wszystkie sa dodatnie?: {all(oceny[ind] > 0 for ind in range(len(oceny)))}")
print(f"Choc jeden ujemny?: {any([element < 0 for element in oceny])}")

