import pytest
from shopping import ShoppingCard


@pytest.fixture
def shopping_card():
    return ShoppingCard()


def test_add_product(shopping_card):
    shopping_card.add_product("apple", 3.0)

    assert shopping_card.count() == 1


def test_remove_product(shopping_card):
    shopping_card.add_product("apple", 3.0)
    shopping_card.remove_product("apple")
    
    assert shopping_card.count() == 0


def test_total_sum(shopping_card):
    shopping_card.add_product("apple", 3.0)
    shopping_card.add_product("banana", 5.0)

    assert shopping_card.total() == pytest.approx(8.0)


def test_count_products(shopping_card):
    shopping_card.add_product("apple", 3.0)
    shopping_card.add_product("banana", 5.0)

    assert shopping_card.count() == 2


def test_average_price(shopping_card):
    shopping_card.add_product("apple", 3.0)
    shopping_card.add_product("banana", 5.0)

    assert shopping_card.average_price() == pytest.approx(4.0)


def test_to_dict(shopping_card):
    shopping_card.add_product("apple", 3.0)

    result = shopping_card.to_dict()

    assert result == {
        "products": [{"name": "apple", "price": 3.0}],
        "total": 3.0,
        "count": 1,
        "average_price": 3.0
    }


def test_add_product_with_negative_price(shopping_card):
    with pytest.raises(ValueError):
        shopping_card.add_product("apple", -1)
