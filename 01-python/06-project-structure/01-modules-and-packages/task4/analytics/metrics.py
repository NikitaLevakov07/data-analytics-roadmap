def total_revenue(data):
    total = 0
    for sale in data:
        total += sale["price"] * sale["quantity"]
    return total


def total_units(data):
    total = 0
    for sale in data:
        total += sale["quantity"]
    return total


def top_product(data):
    top_price = 0
    top_product = None

    for sale in data:
        if top_price < sale["price"] * sale["quantity"]:
            top_price = sale["price"] * sale["quantity"]
            top_product = sale["product"]

    return top_product, top_price
