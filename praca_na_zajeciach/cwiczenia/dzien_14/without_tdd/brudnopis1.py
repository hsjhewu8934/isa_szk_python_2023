import csv


def _read_rows(path):
    with open(path, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)


def _calculate_stats(rows):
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


def parse_orders(path):
    rows = _read_rows(path)
    total_orders, total_value, avg_order = _calculate_stats(rows)

    return {
        "total_orders": total_orders,
        "total_value": total_value,
        "avg_order": avg_order,
        "currency": "PLN",
    }
