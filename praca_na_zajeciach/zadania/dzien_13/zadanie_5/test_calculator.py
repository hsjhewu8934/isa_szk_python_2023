import pytest
from calculator import add, divide

@pytest.mark.unit
def test_add_basic():
    assert add(2, 3) == 5

@pytest.mark.unit
@pytest.mark.skip(reason="Not ready")
def test_divide_basic():
    assert divide(10, 2) == 5


@pytest.mark.xfail(reason="Known bug")
@pytest.mark.unit
def test_divide_known_bug():
    assert divide(5, 4) == 2
