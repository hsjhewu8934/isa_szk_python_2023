from src.app import create_client_and_products
from src.models import Customer


def test_create_client_and_products(db_session):
    create_client_and_products()

    assert db_session.query(Customer).first()
