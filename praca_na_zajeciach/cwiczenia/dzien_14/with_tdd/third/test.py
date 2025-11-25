# KROK 4 — TEST INTEGRACYJNY wymusza parse_orders()

from implementation import parse_orders


def test_parse_orders_czyta_csv(tmp_path):
    p = tmp_path / "orders.csv"
    p.write_text(
        "order_id,value\n"
        "1,10\n"
        "2,20\n"
        "3,30\n"
    )

    result = parse_orders(str(p))

    assert result["total_orders"] == 3
    assert result["total_value"] == 60.0
    assert result["avg_order"] == 20.0
    assert result["currency"] == "PLN"
