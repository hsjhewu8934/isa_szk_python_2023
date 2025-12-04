from src.models import Customer, Order
from src.app import create_customer


def test_customer_order_relationshp(db_session):
    create_customer()

    db_customer = db_session.query(Customer).first()
    assert db_customer
