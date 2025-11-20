import pytest

from src.cart import calculate_total

def test_empty_list_returns_zero():
    assert calculate_total([]) == 0


def test_correct_sum_no_discount():
    assert calculate_total([10, 20, 30]) == 60


def test_correct_sum_with_discount():
    assert calculate_total([100, 100], discount=10) == 180


def test_correct_sum_raises_error_for_negative_price():
    with pytest.raises(ValueError):
        calculate_total([10, -5, 20])


def test_discount_zero_is_ok():
    assert calculate_total([50, 50], discount=0) == 100

