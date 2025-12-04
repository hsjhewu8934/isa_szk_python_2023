from src.models import engine_factory, Customer
from sqlalchemy.orm import Session


def create_customer():
    engine = engine_factory()
    with Session(engine) as session:
        customer = Customer(name="Kamil")
        session.add(customer)
        session.commit()


