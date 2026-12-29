"""Функции для расчёта основных метрик продаж."""


def revenue(price: float, quantity: int) -> float:
    """Вычисляет выручку от продажи товара."""
    return price * quantity


def profit(revenue: float, costs: float) -> float:
    """Вычисляет прибыль как разницу выручки и затрат."""
    return revenue - costs


def aov(revenue: float, orders: int) -> float:
    """Вычисляет средний чек (Average Order Value)."""
    return revenue / orders


def conversion(visitors: int, buyers: int) -> float:
    """Вычисляет конверсию посетителей в покупателей, в процентах."""
    return (buyers / visitors) * 100
