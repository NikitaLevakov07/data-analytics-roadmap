def revenue(price: float, quantity: int) -> float:
    return price * quantity


def profit(revenue: float, costs: float) -> float:
    return revenue - costs


def conversion(visitors: int, buyers: int) -> float:
    return (buyers / visitors) * 100
