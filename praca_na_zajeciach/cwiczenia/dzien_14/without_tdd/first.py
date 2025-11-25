# KROK 1 — PISZEMY WSZYSTKO "NA RAZ" W JEDNEJ FUNKCJI

import csv


def parse_orders(path: str) -> dict:
    # KROK 1.1: Wymyślam sobie API:
    #   - funkcja parse_orders(path)
    #   - zwraca słownik ze statystykami
    # Nie mam jeszcze żadnych testów — wszystko jest w głowie.

    total_orders = 0
    total_value = 0.0

    # KROK 1.2: Od razu piszę kod wczytywania CSV.
    with open(path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # KROK 1.3: W pętli od razu liczę liczbę zamówień.
            total_orders += 1

            # KROK 1.4: I sumuję wartości zamówień.
            total_value += float(row["value"])

    # KROK 1.5: Na końcu dorzucam średnią — "na szybko" ogarniam przypadek 0.
    if total_orders > 0:
        avg_order = total_value / total_orders
    else:
        avg_order = 0.0

    # KROK 1.6: Zwracam słownik — klucze i nazwy też wymyślam "z głowy".
    return {
        "total_orders": total_orders,
        "total_value": total_value,
        "avg_order": avg_order,
        "currency": "PLN",
    }


# UWAGA:
# - Nie ma żadnej klasy.
# - Nie ma oddzielenia logiki od I/O.
# - Nie ma testów — liczę, że "zadziała".

# parse_orders("iSA-pythonpodstawy4-ErgoHestia/praca_na_zajeciach/cwiczenia/dzien_14/orders.csv")
