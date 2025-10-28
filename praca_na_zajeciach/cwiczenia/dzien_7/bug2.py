from typing import Iterable, Dict

Order = Dict[str, float]

def compute_average_price(orders: Iterable[Order], min_qty: int) -> float:
    # wybieramy zamówienia o qty >= min_qty
    items = filter(lambda o: o["qty"] >= min_qty, orders)

    # (1) sumujemy wartość
    total_value = sum(o["price"] * o["qty"] for o in items)

    # (2) liczymy ile ich jest
    count = sum(1 for _ in items)

    # (3) wyliczamy średnią
    return total_value / count

def main():
    sample = [
        {"price": 10.0, "qty": 1},
        {"price": 12.0, "qty": 3},
        {"price": 8.0,  "qty": 5},
        {"price": 7.5,  "qty": 2},
    ]
    avg = compute_average_price(sample, min_qty=2)
    print(f"Average price for qty>=2: {avg:.2f}")

if __name__ == "__main__":
    main()
