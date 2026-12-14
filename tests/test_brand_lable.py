import pytest
from src.brand_lable import get_product_brand_label


@pytest.mark.parametrize(
    "prod_name, brand, expected",
    [
        ("Jeans", "Zara", "Brand: Zara"),          # Normal / midpoint
        ("Shirt", "K", "Brand: K"),                # Short boundary (1 char)
        ("Shoe", "A" * 50, f"Brand: {'A' * 50}"), # Long boundary (50 chars)
        ("Bag", "H&M", "Brand: H&M"),              # Special characters
    ],
)
def test_valid_brand_labels(prod_name, brand, expected):
    assert get_product_brand_label(prod_name, brand) == expected


def test_none_brand_raises_error():
    with pytest.raises(ValueError):
        get_product_brand_label("Coat", None)


def test_empty_brand_raises_error():
    # Expected to fail against the buggy code above (TC-05 / BUG-001)
    with pytest.raises(ValueError):
        get_product_brand_label("Hat", "")


def test_missing_product_name_raises_error():
    with pytest.raises(ValueError):
        get_product_brand_label("", "Zara")