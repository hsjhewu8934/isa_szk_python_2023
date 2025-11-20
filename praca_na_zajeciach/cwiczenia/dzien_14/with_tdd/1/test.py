# KROK 2 — NOWY TEST WYMUSZA METODĘ total_orders()

from impl import OrderStatsCalculator, Order


def test_to_dict_ma_oczekiwane_klucze():
    calc = OrderStatsCalculator([])
    result = calc.to_dict()
    assert set(result.keys()) == {
        "total_orders", "total_value", "avg_order", "currency"
    }


def test_total_orders_liczy_poprawnie():   # DODANE w kroku 2
    calc = OrderStatsCalculator([
        Order("1", 10),
        Order("2", 20),
        Order("3", 30),
    ])

    assert calc.total_orders() == 3
