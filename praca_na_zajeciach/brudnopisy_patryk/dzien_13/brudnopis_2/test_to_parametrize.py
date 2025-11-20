import pytest

from to_parametrize import add


def test_add():
    test_cases = [
        (1, 2, 3),
        (5, 3, 10),
        (-1, 1, 0),
    ]
    for test_case in test_cases:
        a, b, result = test_case

        assert add(a, b) == result



@pytest.mark.parametrize(
    "a, b, result", [
        (1, 2, 3),
        (5, 3, 10),
        (-1, 1, 0),
        (6, 7, 13),
    ]
)
def test_add_paramtrized(a, b, result):
    assert add(a, b) == result
