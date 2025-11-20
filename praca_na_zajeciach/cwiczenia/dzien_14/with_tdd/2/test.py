# KROK 3 — DODAJEMY KOLEJNE TESTY

from impl import OrderStatsCalculator, Order


def test_to_dict_ma_oczekiwane_klucze():
    calc = OrderStatsCalculator([])
    assert set(calc.to_dict().keys()) == {
        "total_orders", "total_value", "avg_order", "currency"
    }


def test_total_orders_liczy_poprawnie():
    calc = OrderStatsCalculator([
        Order("1", 10),
        Order("2", 20),
        Order("3", 30),
    ])
    assert calc.total_orders() == 3


def test_total_value_summuje_poprawnie():   # DODANE krok 3
    calc = OrderStatsCalculator([
        Order("1", 10.5),
        Order("2", 20.5),
    ])
    assert calc.total_value() == 31.0


def test_avg_order_oblicza_srednia():        # DODANE krok 3
    calc = OrderStatsCalculator([
        Order("1", 10),
        Order("2", 20),
        Order("3", 30),
    ])
    assert calc.avg_order() == 20.0


def test_avg_order_przy_pustej_liscie_zero():  # DODANE krok 3
    calc = OrderStatsCalculator([])
    assert calc.avg_order() == 0.0
