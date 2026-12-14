def calculate_discount(price, percent):
    if price < 0 or percent < 0:
        raise ValueError('Negative values not allowed')
    return price - (price * percent / 100)
