def get_product_brand_label(prod_name: str, brand: str | None) -> str:
    """Return the brand label shown under a product card."""
    if not isinstance(prod_name, str) or not prod_name.strip():
        raise ValueError("Product name is required")

    if brand is None:
        raise ValueError("Brand cannot be None")

    if not isinstance(brand, str) or not brand.strip():
        raise ValueError("Brand cannot be empty")

    return f"Brand: {brand}"
#```[cite: 56]