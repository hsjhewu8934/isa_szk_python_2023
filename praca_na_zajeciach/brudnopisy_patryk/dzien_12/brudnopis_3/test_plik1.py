import pytest


@pytest.fixture
def sample_data():
    return {"user": "Alice", "age": 30}


def test_user_name(sample_data):
    assert sample_data["user"] == "Alice"


@pytest.fixture
def sample_list():
    print("Setup: tworze liste")
    data = [1, 2, 3]
    yield data
    print("Czyszcze liste")
    data.clear()


def test_list(sample_data, sample_list):
    print("Wykonuje test")
    assert len(sample_list) > 2

