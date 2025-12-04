from sqlalchemy.orm import Session
from models import engine, Customer, Product, Order


def add_customer():
    name = input("Podaj imię i nazwisko klienta: ").strip()
    if not name:
        print("Nazwa klienta nie może być pusta.")
        return

    with Session(engine) as session:
        customer = Customer(name=name)
        session.add(customer)
        session.commit()
        print(f"[OK] Dodano klienta: {customer.id} - {customer.name}")


def add_product():
    name = input("Podaj nazwę produktu: ").strip()
    if not name:
        print("Nazwa produktu nie może być pusta.")
        return

    price_str = input("Podaj cenę (PLN): ").strip()
    try:
        price = float(price_str)
    except ValueError:
        print("Nieprawidłowa cena.")
        return

    with Session(engine) as session:
        product = Product(name=name, price=price)
        session.add(product)
        session.commit()
        print(f"[OK] Dodano produkt: {product.id} - {product.name} ({product.price} PLN)")


def list_customers(show_empty_info=True):
    with Session(engine) as session:
        customers = session.query(Customer).all()
        if not customers:
            if show_empty_info:
                print("Brak klientów.")
            return []

        print("\nLista klientów:")
        for c in customers:
            print(f"  {c.id}: {c.name}")
        print()
        return customers


def list_products(show_empty_info=True):
    with Session(engine) as session:
        products = session.query(Product).all()
        if not products:
            if show_empty_info:
                print("Brak produktów.")
            return []

        print("\nLista produktów:")
        for p in products:
            print(f"  {p.id}: {p.name} ({p.price} PLN)")
        print()
        return products


def list_orders():
    with Session(engine) as session:
        orders = session.query(Order).all()
        if not orders:
            print("Brak zamówień.")
            return

        print("\nLista zamówień:")
        for o in orders:
            print(f"Zamówienie {o.id} - klient: {o.customer.name}")
            if o.products:
                for p in o.products:
                    print(f"   - {p.id}: {p.name} ({p.price} PLN)")
            else:
                print("   (brak produktów)")
        print()


def add_order():
    print("\n--- Tworzenie zamówienia ---")
    customers = list_customers(show_empty_info=False)
    if not customers:
        print("Najpierw dodaj klientów.")
        return

    products = list_products(show_empty_info=False)
    if not products:
        print("Najpierw dodaj produkty.")
        return

    cust_str = input("Podaj ID klienta: ").strip()
    try:
        customer_id = int(cust_str)
    except ValueError:
        print("Nieprawidłowe ID klienta.")
        return

    prod_ids_str = input(
        "Podaj ID produktów (oddzielone przecinkami, np. 1,2,3): "
    ).strip()
    if not prod_ids_str:
        print("Nie podano żadnych produktów.")
        return

    try:
        product_ids = [int(x.strip()) for x in prod_ids_str.split(",")]
    except ValueError:
        print("Nieprawidłowa lista ID produktów.")
        return

    with Session(engine) as session:
        customer = session.get(Customer, customer_id)
        if not customer:
            print(f"Nie znaleziono klienta o ID={customer_id}.")
            return

        products = []
        for pid in product_ids:
            p = session.get(Product, pid)
            if not p:
                print(f"UWAGA: Produkt o ID={pid} nie istnieje – pomijam.")
                continue
            products.append(p)

        if not products:
            print("Żaden z podanych produktów nie istnieje.")
            return

        order = Order(customer=customer)
        order.products.extend(products)
        session.add(order)
        session.commit()

        print(f"[OK] Utworzono zamówienie {order.id} dla klienta {customer.name}")
        print("Produkty w zamówieniu:")
        for p in products:
            print(f"  - {p.id}: {p.name} ({p.price} PLN)")
        print()


def main_menu():
    while True:
        print("===================================")
        print("  PROSTY SYSTEM SKLEPOWY (SQLite)")
        print("===================================")
        print("1. Dodaj klienta")
        print("2. Dodaj produkt")
        print("3. Złóż zamówienie")
        print("4. Lista klientów")
        print("5. Lista produktów")
        print("6. Lista zamówień")
        print("0. Wyjście")
        print("===================================")

        choice = input("Wybierz opcję: ").strip()

        if choice == "1":
            add_customer()
        elif choice == "2":
            add_product()
        elif choice == "3":
            add_order()
        elif choice == "4":
            list_customers()
        elif choice == "5":
            list_products()
        elif choice == "6":
            list_orders()
        elif choice == "0":
            print("Do zobaczenia!")
            break
        else:
            print("Nieprawidłowy wybór, spróbuj ponownie.\n")


if __name__ == "__main__":
    main_menu()
