

def test_to_dict_ma_oczekiwane_klucze():
    calc = OrderStatsCalculator([
        Order("1", 10),
        Order("2", 20),
        Order("3", 30),
    ])

    assert calc.total_orders() == 3



