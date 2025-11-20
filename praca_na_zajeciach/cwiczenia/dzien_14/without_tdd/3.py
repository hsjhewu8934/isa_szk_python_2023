# KROK 3 — PRZEKSZTAŁCAMY KOD W KLASĘ, NADAL BEZ TESTÓW

import csv
from dataclasses import dataclass    # DODANE w kroku 3
from typing import List              # DODANE w kroku 3


@dataclass
class Order:                          # DODANE w kroku 3
    """
    KROK 3.1:
    - Wprowadzam klasę Order, żeby dane były bardziej uporządkowane.
    - Zmienia się struktura danych, ale nie mam testów,
      które by mnie ochroniły.
    """
    order_id: str
    value: float


class OrderStatsCalculator:          # DODANE w kroku 3
    """
    KROK 3.2:
    - Tworzę klasę, która "schowa" logikę liczenia statystyk.
    - Refaktor jest spory, wykonany bez żadnej siatki bezpieczeństwa.
    """
    def __init__(self, orders: List[Order]):
        self._orders = orders

    def total_orders(self) -> int:   # DODANE w kroku 3
        return len(self._orders)

    def total_value(self) -> float:  # DODANE w kroku 3
        return sum(o.value for o in self._orders)

    def avg_order(self) -> float:    # DODANE w kroku 3
        if not self._orders:
            return 0.0
        return self.total_value() / self.total_orders()

    def to_dict(self, currency: str = "PLN") -> dict:  # DODANE w kroku 3
        return {
            "total_orders": self.total_orders(),
            "total_value": self.total_value(),
            "avg_order": self.avg_order(),
            "currency": currency,
        }


def _read_rows(path: str):
    """
    KROK 3.3:
    - Funkcja wczytująca wiersze CSV zostaje.
    """
    with open(path, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)


def parse_orders(path: str) -> dict:
    """
    KROK 3.4:
    - Teraz parse_orders:
      * wczytuje wiersze,
      * tworzy obiekty Order,
      * przekazuje je do OrderStatsCalculator,
      * zwraca słownik ze statystykami.
    - Dalej bez testów — jeśli coś rozwaliłem przy tym refaktorze,
      dowiem się dopiero w runtime.
    """
    rows = _read_rows(path)

    orders: List[Order] = []        # DODANE w kroku 3
    for row in rows:                # DODANE w kroku 3
        orders.append(
            Order(
                order_id=row["order_id"],
                value=float(row["value"]),
            )
        )

    calc = OrderStatsCalculator(orders)   # DODANE w kroku 3
    return calc.to_dict()                # ZMIENIONE w kroku 3
