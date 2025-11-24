# test_orders_no_tdd.py
# KROK 4 — TEST PISANY PO FAKCIE, DO GOTOWEJ IMPLEMENTACJI

from orders_no_tdd import parse_orders


def test_parse_orders_zwra_ca_poprawne_statystyki(tmp_path):
    # KROK 4.1: Przygotowuję plik CSV w katalogu tymczasowym.
    p = tmp_path / "orders.csv"
    p.write_text(
        "order_id,value\n"
        "1,10\n"
        "2,20\n"
        "3,30\n"
    )

    # KROK 4.2: Wywołuję parse_orders — gotowa implementacja już istnieje.
    result = parse_orders(str(p))

    # KROK 4.3: Asercje piszę "pod to, co już zrobiłem":
    #           Test opisuje aktualne zachowanie,
    #           zamiast projektować API od początku.
    assert result["total_orders"] == 3
    assert result["total_value"] == 60.0
    assert result["avg_order"] == 20.0
    assert result["currency"] == "PLN"
