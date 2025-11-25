# KROK 4 — DODAJEMY parse_orders() oraz helper do wczytywania CSV

from dataclasses import dataclass
from typing import List
import csv   # DODANE w kroku 4


@dataclass
class Order:
    order_id: str
    value: float


class OrderStatsCalculator:
    def __init__(self, orders: List[Order]):
        self._orders = orders

    def total_orders(self) -> int:
        return len(self._orders)

    def total_value(self) -> float:
        return sum(o.value for o in self._orders)

    def avg_order(self) -> float:
        if not self._orders:
            return 0.0
        return self.total_value() / self.total_orders()

    def to_dict(self, currency: str = "PLN") -> dict:
        return {
            "total_orders": self.total_orders(),
            "total_value": self.total_value(),
            "avg_order": self.avg_order(),
            "currency": currency,
        }


def _load_orders_from_csv(path: str) -> List[Order]:   # DODANE w kroku 4
    """
    KROK 4:
    - Osobna funkcja do wczytywania pliku CSV
    - Oddzielamy I/O od logiki biznesowej
    """
    orders: List[Order] = []
    with open(path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            orders.append(
                Order(order_id=row["order_id"], value=float(row["value"]))
            )
    return orders


def parse_orders(path: str) -> dict:   # DODANE w kroku 4
    """
    KROK 4:
    - Funkcja integracyjna, wymuszona testem.
    - Czyta CSV -> tworzy Order -> używa kalkulatora.
    """
    orders = _load_orders_from_csv(path)
    calc = OrderStatsCalculator(orders)
    return calc.to_dict()
