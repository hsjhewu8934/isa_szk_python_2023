# KROK 3 — DODAJEMY total_value(), avg_order() I AKTUALIZUJEMY to_dict()

from dataclasses import dataclass
from typing import List


@dataclass
class Order:
    order_id: str
    value: float


class OrderStatsCalculator:
    def __init__(self, orders: List[Order]):
        self._orders = orders

    def total_orders(self) -> int:
        return len(self._orders)

    def total_value(self) -> float:    # DODANE w kroku 3
        """
        KROK 3:
        - metoda wymuszona testem test_total_value_summuje_poprawnie
        """
        return sum(o.value for o in self._orders)

    def avg_order(self) -> float:      # DODANE w kroku 3
        """
        KROK 3:
        - metoda wymuszona testami średniej
        - obsługujemy przypadek pusty
        """
        if not self._orders:
            return 0.0
        return self.total_value() / self.total_orders()

    def to_dict(self, currency: str = "PLN") -> dict:
        """
        KROK 3:
        - używamy już prawdziwej logiki
        """
        return {
            "total_orders": self.total_orders(),   # ZMIENIONE w kroku 3
            "total_value": self.total_value(),     # ZMIENIONE w kroku 3
            "avg_order": self.avg_order(),         # ZMIENIONE w kroku 3
            "currency": currency,
        }
