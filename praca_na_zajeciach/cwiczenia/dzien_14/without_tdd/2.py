# „Funkcja robi się duża, podzielę ją trochę na mniejsze, ale dalej bez testów”.
# KROK 2 — DODAJEMY FUNKCJE POMOCNICZE, NADAL BEZ TESTÓW

import csv


def _read_rows(path: str):  # DODANE w kroku 2
    """
    KROK 2.1:
    - Wyciągam wczytywanie pliku do osobnej funkcji.
    - Dalej robię to "na czuja", bez testów.
    """
    with open(path, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)


def _calculate_stats(rows):  # DODANE w kroku 2
    """
    KROK 2.2:
    - Wyciągam logikę statystyk do osobnej funkcji.
    - Ułatwia to czytanie, ale wciąż wszystko robię bez testów.
    """
    total_orders = 0
    total_value = 0.0

    for row in rows:
        total_orders += 1
        total_value += float(row["value"])

    if total_orders > 0:
        avg_order = total_value / total_orders
    else:
        avg_order = 0.0

    return total_orders, total_value, avg_order


def parse_orders(path: str) -> dict:
    """
    KROK 2.3:
    - Teraz parse_orders:
      * wczytuje wiersze,
      * liczy statystyki funkcją pomocniczą,
      * składa słownik wynikowy.
    - Dalej BEZ testów.
    """
    rows = _read_rows(path)                     # ZMIENIONE w kroku 2
    total_orders, total_value, avg_order = _calculate_stats(rows)  # ZMIENIONE

    return {
        "total_orders": total_orders,
        "total_value": total_value,
        "avg_order": avg_order,
        "currency": "PLN",
    }
