import pytest
from multiply import multuply


@pytest.mark.parametrize(
    "a, b, result",
    [
        (2, 3, 6),
        (0, 3, 0),
        (-2, 1, -8),
        (-2, -4, 8)
    ],
    ids=[
        "positive_numbers",
        "zero",
        "negative_and_postive",
        "negatives"
    ]
)
def test_multiply(a, b, result):
    assert multuply(a, b) == result