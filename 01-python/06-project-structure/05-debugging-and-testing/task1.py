def revenue(price: float, quantity: int) -> float:
    return price * quantity


def profit(revenue: float, costs: float) -> float:
    return revenue - costs


def average(data: list[float]) -> float:
    return sum(data) / len(data)


if __name__ == "__main__":
    assert revenue(1500, 20) == 30000
    assert revenue(1000, 0) == 0
    assert profit(10000, 3000) == 7000
    assert profit(3000, 5000) == -2000
    assert average([100, 200, 300]) == 200
    assert average([500]) == 500
    assert average([-100, 100]) == 0
    print("All tests passed")
