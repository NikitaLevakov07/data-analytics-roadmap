import copy

# Задание 1. Определить результат присваивания и поверхностного копирования.
a = [1, 2, 3]
b = a
c = a.copy()
b.append(4)
c[0] = 100
print(a, b, c, a is b, a == c, sep="\n")

# Задание 2. Сравнить поверхностное и глубокое копирование вложенных списков.
a = [[1, 2], [3, 4]]
b = a.copy()
c = copy.deepcopy(a)
b[0].append(5)
c[1][0] = 100
print(a, b, c, sep="\n")

# Задание 3. Получить срезы [20, 30, 40], [10, 30, 50, 70],
# обратный список и [60, 40, 20].
a = [10, 20, 30, 40, 50, 60, 70]
print(a[1:4], a[::2], a[::-1], a[5:0:-2], sep="\n")

# Задание 4. Создать список квадратов чётных чисел, множество
# уникальных элементов и словарь кубов с помощью comprehensions.
a = [1, 5, 2, 8, 3, 10, 5, 2]
squares = [x**2 for x in a if x % 2 == 0]
unique = {x for x in a}
cubes = {x: x**3 for x in a}
print(squares, unique, cubes, sep="\n")

# Задание 5. Найти пользователей, активных в оба дня, только во вторник,
# хотя бы в один день и ровно в один день.
monday = {101, 102, 103, 104, 105}
tuesday = {103, 104, 105, 106, 107}
print(monday & tuesday)
print(tuesday - monday)
print(monday | tuesday)
print(monday ^ tuesday)

# Задание 6. Подсчитать продажи каждого товара и найти лидера.
products = ["phone", "laptop", "phone", "tablet", "laptop", "phone"]
counts = {}
for product in products:
    counts[product] = counts.get(product, 0) + 1
print(counts)
print(max(counts, key=counts.get))

# Задание 7. Найти выручку, средний чек, число уникальных покупателей,
# суммарные покупки каждого пользователя и покупателя с максимальной суммой.
orders = [
    {"user": 101, "amount": 1500},
    {"user": 102, "amount": 800},
    {"user": 101, "amount": 2000},
    {"user": 103, "amount": 500},
    {"user": 102, "amount": 1200},
]
revenue = sum(order["amount"] for order in orders)
average = revenue / len(orders)
unique_users = {order["user"] for order in orders}
user_totals = {}
for order in orders:
    user = order["user"]
    user_totals[user] = user_totals.get(user, 0) + order["amount"]
best_user = max(user_totals, key=user_totals.get)
print(revenue, average, len(unique_users), user_totals, best_user, sep="\n")
