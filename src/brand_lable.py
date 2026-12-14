def get_product_brand_label(prod_name: str, brand: str | None) -> str:
    """Return the brand label shown under a product card."""
    if not isinstance(prod_name, str) or not prod_name.strip():
        raise ValueError("Product name is required")

    if brand is None:
        raise ValueError("Brand cannot be None")

    # Intentional bug for testing/defect reporting:
    # Allows empty/whitespace-only brand strings (like "" or "   ") instead of raising ValueError.
    return f"Brand: {brand}"