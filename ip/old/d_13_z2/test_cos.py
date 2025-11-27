import pytest
from pipeline import process_numbers
from calculator import add, divide

@pytest.mark.unit
def test_1():
    assert add(1,2) == 3

@pytest.mark.unit
@pytest.mark.skip(reason="Not ready")
def test_2():
    assert add(1,-1) == 0

@pytest.mark.unit
@pytest.mark.xfail(reason="Known bug")
def test_3():
    assert add(1,0.1) == 1.1

@pytest.mark.unit
def test_4():
    assert divide(4,2) == 2 

@pytest.mark.e2e
def test_p_1():
    assert process_numbers(1,1).get("sum") == 2
