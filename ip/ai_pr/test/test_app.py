#from src.app import create_client_and_products
from ..models import ChatSession,ChatMessage


def test_create_client_and_products(db_session):
#    create_client_and_products()

    assert db_session.query(ChatSession).first()
    assert db_session.query(ChatMessage).first()
