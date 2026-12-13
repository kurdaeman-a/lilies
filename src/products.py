
def get_most_liked_products(products):
    if not products:
        return []

    highest = max(product["likes"] for product in products)

    return [product for product in products if product["likes"] == highest]


def get_least_liked_products(products):
    if not products:
        return []

    lowest = min(product["likes"] for product in products)

    return [product for product in products if product["likes"] == lowest]
