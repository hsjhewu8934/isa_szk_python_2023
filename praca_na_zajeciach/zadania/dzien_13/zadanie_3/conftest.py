import pytest


@pytest.fixture(scope="module")
def db_connection():
    print("Setting up DB connection...")
    yield "db_connection_object"
    print("Closing DB connection")
