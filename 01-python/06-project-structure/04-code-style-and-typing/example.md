# Пример: стиль и типизация существующего кода

Источник: [metrics.py из задания 1 по модулям](../01-modules-and-packages/task1/metrics.py). Исходный файл не изменён. Его имена, пробелы и разделение функций уже соответствовали основным рекомендациям PEP 8.

## До

```python
def revenue(price, quantity):
    return price * quantity


def profit(revenue, costs):
    return revenue - costs


def aov(revenue, orders):
    return revenue / orders


def conversion(visitors, buyers):
    return (buyers / visitors) * 100
```

## После

```python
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
```

Добавили аннотации параметров и возвращаемых значений, документацию модуля и функций. Названия функций сохранены, чтобы не ломать существующие импорты; формулы и поведение не изменились. Обработку деления на ноль не добавляли: это отдельное изменение логики, а не форматирования.

Пример проверки для обеих версий:

```python
print(revenue(1500, 20))  # 30000
print(profit(30000, 12000))  # 18000
print(aov(30000, 20))  # 1500.0
print(conversion(200, 30))  # 15.0
```

Готовая версия для запуска: [example.py](example.py).
