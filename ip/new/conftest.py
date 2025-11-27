import pytest

@pytest.fixture
def read_file():
    return {"name": "Alice", "role": "admin"}


