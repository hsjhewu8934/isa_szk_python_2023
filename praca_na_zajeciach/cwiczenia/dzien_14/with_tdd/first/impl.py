# KROK 2 — DODAJEMY total_orders(), AKTUALIZUJEMY to_dict()

from dataclasses import dataclass
from typing import List


@dataclass
class Order:
    order_id: str
    value: float


class OrderStatsCalculator:
    def __init__(self, orders: List[Order]):
        self._orders = orders

    def total_orders(self) -> int:   # DODANE w kroku 2
        """
        KROK 2:
        - metoda wymuszona testem test_total_orders_liczy_poprawnie
        """
        return len(self._orders)

    def to_dict(self, currency: str = "PLN") -> dict:
        """
        KROK 2:
        - total_orders() zastępuje wcześniejsze 0
        - pozostałe pola zostają statyczne na razie
        """
        return {
            "total_orders": self.total_orders(),   # ZMIENIONE w kroku 2
            "total_value": 0.0,
            "avg_order": 0.0,
            "currency": currency,
        }
