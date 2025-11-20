import pytest

@pytest.fixture
def sample_user():
    return {"name": "Alice", "role": "admin"}


