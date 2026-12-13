
import pytest
from src.products import get_most_liked_products, get_least_liked_products


# Test 1: Most liked products (parameterized)
@pytest.mark.parametrize("products, expected", [
    ([{"name": "Lipstick", "likes": 50}], "Lipstick"),
    ([{"name": "Blush", "likes": 20}], "Blush"),
])
def test_most_liked(products, expected):
    result = get_most_liked_products(products)
    assert result[0]["name"] == expected


# Test 2: Least liked product
def test_least_liked():
    products = [
        {"name": "Lipstick", "likes": 50},
        {"name": "Blush", "likes": 10}
    ]
    result = get_least_liked_products(products)
    assert result[0]["name"] == "Blush"


# Test 3: Zero likes
def test_zero_likes():
    products = [
        {"name": "Lipstick", "likes": 10},
        {"name": "Blush", "likes": 0}
    ]
    result = get_least_liked_products(products)
    assert result[0]["name"] == "Blush"


# Test 4: Empty products
def test_empty_products():
    assert get_most_liked_products([]) == []
    assert get_least_liked_products([]) == []


# Test 5: Error test
def test_missing_likes():
    products = [{"name": "Lipstick"}]

    with pytest.raises(KeyError):
        get_most_liked_products(products)
