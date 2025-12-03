from src.models import Customer, Order, Product, engine_factory
from sqlalchemy.orm import Session


def create_client_and_products():
    engine = engine_factory()
    with Session(engine) as session:
        customer = Customer(name="Patryk")
        prod1 = Product(name="Banan", price=2)
        prod2 = Product(name="Jablko", price=3)
        order = Order()
        session.add(order)
        order.products.append(prod1)
        customer.orders.append(order)
        session.add(customer)
        session.commit()
