# collections и itertools
from collections import Counter, defaultdict, deque
from itertools import (
    chain, islice, groupby, accumulate, product,
    permutations, combinations, combinations_with_replacement, zip_longest
)


# Задание 1. Подсчитать частоты событий, найти три самых частых,
# общее количество событий и частоты purchase и logout.

events = [
    "view", "click", "view", "purchase",
    "view", "click", "view", "purchase",
    "click", "view", "search", "search"
]

data = Counter(events)
purchase = data["purchase"]
logout = data["logout"]
print(data)
print(data.most_common(3))
print(data.total())
print(purchase)
print(logout)


# Задание 2. Сгруппировать продажи по городам через defaultdict(list)
# и вычислить суммарную выручку через defaultdict(int).

sales = [
    {"city": "Moscow", "revenue": 5000},
    {"city": "Kazan", "revenue": 3000},
    {"city": "Moscow", "revenue": 7000},
    {"city": "Samara", "revenue": 2000},
    {"city": "Kazan", "revenue": 4000},
    {"city": "Moscow", "revenue": 3000}
]

data = defaultdict(list)
for sale in sales:
    data[sale["city"]].append(sale["revenue"])

summary = defaultdict(int)
for sale in sales:
    summary[sale["city"]] += sale["revenue"]

print(dict(data))
print(dict(summary))


# Задание 3. Рассчитать скользящее среднее за три дня через deque(maxlen=3).
# Вычислять среднее только для полностью заполненного окна.

revenues = [1000, 2000, 3000, 4000, 5000, 6000]
deq = deque(maxlen=3)
result = []

for item in revenues:
    deq.append(item)
    if len(deq) == 3:
        revenue = sum(deq) / len(deq)
        result.append(revenue)

print(result)


# Задание 4. Объединить продажи за три дня, отобрать положительные
# значения и получить первые четыре через islice. Найти их сумму.
# Не создавать промежуточные списки, кроме итогового.

monday = [1000, -500, 3000]
tuesday = [0, 2500, 1500]
wednesday = [4000, -100, 5000]

sales = chain(monday, tuesday, wednesday)
sales = filter(lambda x: x > 0, sales)
sales = list(islice(sales, 4))

print(sales)
print(sum(sales))


# Задание 5. Отсортировать заказы по категории, сгруппировать через
# groupby и вычислить количество, суммарную выручку и средний чек.

orders = [
    {"category": "Electronics", "revenue": 8000},
    {"category": "Clothes", "revenue": 3000},
    {"category": "Food", "revenue": 1500},
    {"category": "Electronics", "revenue": 12000},
    {"category": "Food", "revenue": 2500},
    {"category": "Clothes", "revenue": 5000}
]

orders = sorted(orders, key=lambda order: order["category"])
grouped = {}

for key, group in groupby(orders, key=lambda order: order["category"]):
    grouped[key] = [order["revenue"] for order in group]

for key, value in grouped.items():
    orders_len = len(value)
    orders_sum = sum(value)
    aov = orders_sum / orders_len
    print(f"{key}: revenue - {orders_sum}, orders count - {orders_len}, aov - {aov:.0f}")


# Задание 6. Рассчитать накопительную выручку через accumulate,
# вывести дневные значения, найти первый день достижения 7000
# и вычислить накопительный максимум дневной выручки.

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
revenues = [1000, 2500, 1500, 4000, 3000]
fir_day = None

for day, revenue, ac_rev in zip(days, revenues, accumulate(revenues)):
    print(f"{day}: revenue - {revenue}, accumulate revenue - {ac_rev}")
    if ac_rev >= 7000 and fir_day is None:
        fir_day = day

day_max_list = list(accumulate(revenues, max))

print(fir_day)
print(day_max_list)


# Задание 7. Получить декартово произведение товаров и цветов,
# перестановки товаров, сочетания пар без повторений и с повторениями.
# Вывести варианты и их количество.

products = ["Laptop", "Mouse", "Keyboard"]
colors = ["Black", "White"]

prod = list(product(products, colors))
perm = list(permutations(products))
comb = list(combinations(products, 2))
comb_wr = list(combinations_with_replacement(products, 2))

print(f"{prod}, len: {len(prod)}")
print(f"{perm}, len: {len(perm)}")
print(f"{comb}, len: {len(comb)}")
print(f"{comb_wr}, len: {len(comb_wr)}")


# Задание 8. Через zip_longest объединить данные пользователей
# разной длины, заполнив недостающие числа нулями.
# Сформировать список словарей и посчитать выручку и количество заказов.

names = ["Ivan", "Anna", "Petr", "Maria"]
orders = [3, 5, 2]
revenues = [4500, 12500]

fields = ["name", "orders", "revenue"]
dct = []

for name, order, revenue in zip_longest(names, orders, revenues, fillvalue=0):
    value = name, order, revenue
    dct.append(dict(zip(fields, value)))

total_revenue = sum(order["revenue"] for order in dct)
total_orders = sum(order["orders"] for order in dct)

print(dct)
print(f"Total revenue: {total_revenue}")
print(f"Total orders: {total_orders}")
