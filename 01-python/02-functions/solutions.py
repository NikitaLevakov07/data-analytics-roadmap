# Задания 1–5: самостоятельная практика с небольшими исправлениями.
# Задания 6–8: дополнительные учебные примеры от ассистента.

# 1. Вернуть выручку, количество заказов, средний чек и максимальный заказ.
# Для пустого списка выручка и количество равны 0, средний чек и максимум — None.
order = [1200, 800, 2500, 450, 3200, 1500]

def calculate_metrics(orders):
    if len(orders) == 0:
        return 0, 0, None, None
    revenue = sum(orders)
    quantity = len(orders)
    mid_bill = revenue / quantity
    max_item = max(orders)
    return revenue, quantity, mid_bill, max_item

print(calculate_metrics(order))

# 2. Найти конверсию уникальных посетителей в покупателей в процентах.
# При отсутствии посетителей вернуть None; при отсутствии покупателей — 0%.
visitors = [101, 102, 103, 104, 105, 106, 107, 108, 101, 103]
buyers = [101, 103, 105, 105]

def calculate_conversion(visitors, buyers):
    if len(visitors) == 0:
        return None
    visitors = set(visitors)
    buyers = set(buyers)
    conversion = (len(buyers & visitors) / len(visitors)) * 100
    return conversion

print(calculate_conversion(visitors, buyers))

# 3. Рассчитать ARPU и ARPPU, переиспользуя функцию расчёта выручки.
# Каждая запись соответствует одному пользователю; выручка неотрицательна.
# При нулевом знаменателе вернуть None.
users = [
    {"id": 101, "revenue": 1500},
    {"id": 102, "revenue": 0},
    {"id": 103, "revenue": 2500},
    {"id": 104, "revenue": 0},
    {"id": 105, "revenue": 500},
    {"id": 106, "revenue": 1000}
]

def calculate_revenue(users):
    revenue = 0
    for user in users:
        revenue += user["revenue"]
    return revenue

def calculate_arpu(users):
    if len(users) == 0:
        return None
    revenue = calculate_revenue(users)
    return revenue / len(users)

def calculate_arppu(users):
    revenue = calculate_revenue(users)
    quantity_users = len([user["id"] for user in users if user["revenue"] > 0])
    if quantity_users == 0:
        return None
    return revenue / quantity_users

print(calculate_arpu(users))
print(calculate_arppu(users))

# 4. Разделить пользователей на сегменты и вернуть словарь списков ID.
# Non-paying: 0; Low: 0 < revenue < low; Medium: low <= revenue <= high;
# High: revenue > high. Границы задаются параметрами.
users = [
    {"id": 101, "revenue": 1500},
    {"id": 102, "revenue": 0},
    {"id": 103, "revenue": 7500},
    {"id": 104, "revenue": 300},
    {"id": 105, "revenue": 12000},
    {"id": 106, "revenue": 0},
    {"id": 107, "revenue": 4200}
]

def segment_users(users, low=1000, high=5000):
    segment = {"non_paying": [], "low": [], "medium": [], "high": []}
    for user in users:
        if user["revenue"] == 0:
            segment["non_paying"].append(user["id"])
        elif 0 < user["revenue"] < low:
            segment["low"].append(user["id"])
        elif low <= user["revenue"] <= high:
            segment["medium"].append(user["id"])
        else:
            segment["high"].append(user["id"])
    return segment

print(segment_users(users))

# 5. Универсальная функция топ-N товаров по переданному критерию.
# Получить топ-3 по выручке, топ-2 по количеству и топ-3 по цене.
products = [
    {"name": "phone", "price": 30000, "quantity": 12},
    {"name": "laptop", "price": 70000, "quantity": 8},
    {"name": "tablet", "price": 20000, "quantity": 15},
    {"name": "watch", "price": 10000, "quantity": 20},
    {"name": "headphones", "price": 5000, "quantity": 35}
]

def top_products(products, key, n=3):
    return sorted(products, key=key, reverse=True)[:n]

print(top_products(products, lambda x: x["price"] * x["quantity"]))
print(top_products(products, lambda x: x["quantity"], 2))
print(top_products(products, lambda x: x["price"]))

# 6. Учебный пример: замыкание. Создать функцию с запоминаемой скидкой.
def create_discount(percent):
    def apply_discount(price):
        return price * (1 - percent / 100)
    return apply_discount

discount_10 = create_discount(10)
discount_20 = create_discount(20)
print(discount_10(1000))
print(discount_20(1000))

# 7. Учебный пример: декоратор. Добавить сообщения до и после вычисления.
from functools import wraps

def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Начало вычислений")
        result = func(*args, **kwargs)
        print("Вычисления завершены")
        return result
    return wrapper

@logger
def total(orders):
    return sum(orders)

print(total([100, 200, 300]))

# 8. Учебный пример: сбор и распаковка позиционных и именованных аргументов.
def show_arguments(*args, **kwargs):
    return args, kwargs

amounts = [100, 200, 300]
details = {"user": 101, "currency": "RUB"}
print(show_arguments(*amounts, **details))
