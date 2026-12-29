def average(data: list[float]) -> float:
    if not data:
        raise ValueError("Empty data")
    return sum(data) / len(data)


def conversion(visitors: int, buyers: int) -> float:
    if visitors <= 0:
        raise ValueError("Visitors must be positive")
    return (buyers / visitors) * 100


def profit(revenue: float, costs: float) -> float:
    return revenue - costs
