studenci = [
    ("Anna", 3),
    ("Bartek", 3),
    ("Kasia", 3)
]

# Opcja 1
imiona = [imie for imie, ocena in studenci]

# Opcja 2
imiona = [student[0] for student in studenci]

# Opcja 3
imiona = [studenci[ind][0] for ind in range(len(studenci))]


# Opcja 1
oceny_dict = {imie: ocena for imie, ocena in studenci}

# Opcja 2
oceny_dict = {student[0]: student[1] for student in studenci}

# Opcja 1
podniesione_oceny = [(imie, ocena + 2) for imie, ocena in studenci]


# Opcja 2
podniesione_oceny = []
for student in studenci:
    podniesione_oceny.append((student[0], student[1] + 2))

print(podniesione_oceny)



