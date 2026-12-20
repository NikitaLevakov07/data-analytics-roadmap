import copy

#1
# Фильтрация заказов.
# Найти средний чек, сформировать список заказов дороже среднего,
# посчитать их количество и процент общей выручки от этих заказов.
# orders = [1200, 450, 3200, 800, 1500, 300, 2100]
# mid_bill = sum(orders) / len(orders)
# new_orders = [x for x in orders if x > mid_bill]
# count_new_orders = len(new_orders)
# percent = (sum(new_orders) * 100) / sum(orders)
# print(mid_bill)
# print(new_orders)
# print(count_new_orders)
# print(percent)

#2
# Активность пользователей.
# Найти пользователей, посетивших приложение все три дня;
# хотя бы один раз; только в понедельник; во вторник или среду,
# но не в понедельник.
# monday = {1, 2, 3, 4, 5, 6}
# tuesday = {3, 4, 5, 7, 8}
# wednesday = {1, 3, 5, 8, 9}
# all_three_days = monday & tuesday & wednesday
# any_one_visit = monday | tuesday | wednesday
# only_monday = monday - tuesday - wednesday
# tues_and_wednes = (tuesday | wednesday) - monday
# print(all_three_days)
# print(any_one_visit)
# print(only_monday)
# print(tues_and_wednes)

#3
# Подсчёт событий.
# Создать словарь частот событий и отдельный словарь их процентных долей.
# Найти самое частое событие.
# events = ["view", "click", "view", "purchase", "click", "view", "purchase", "view", "click"]
# dictionary = {}
# for event in events:
#     if event in dictionary:
#         dictionary[event] += 1
#     else:
#         dictionary[event] = 1
# print(dictionary)
# all_sum = sum([i for i in dictionary.values()])
# for key in dictionary.keys():
#     dictionary[key] *= 100
#     dictionary[key] /= all_sum
# print(dictionary)
# print(max(dictionary.items()))

#4 
# Копирование и изменение данных.
# Создать независимую копию users, добавить покупку на 2000
# существующему пользователю с ID 101 и сформировать словарь
# ID -> сумма покупок в копии. Исходный список не изменять.
# users = [
#     {"id": 101, "purchases": [500, 700]},
#     {"id": 102, "purchases": [1000]},
#     {"id": 103, "purchases": [300, 400]}
# ]

# new_users = copy.deepcopy(users)
# new_users.append({"id": 101, "purchases": [2000]})
# users_dict = {}
# for user in new_users:
#     if user["id"] in users_dict:
#         users_dict[user["id"]] += sum(user["purchases"])
#     else:
#         users_dict[user["id"]] = sum(user["purchases"])
# print(users_dict)

#5
# Анализ товаров.
# Посчитать общую выручку и количество проданных единиц,
# выручку и количество по каждому товару в отдельных словарях.
# Найти название товара с максимальной выручкой и название товара
# с максимальным количеством проданных единиц.
# sales = [
#     {"product": "phone", "price": 30000, "quantity": 2},
#     {"product": "laptop", "price": 70000, "quantity": 1},
#     {"product": "phone", "price": 30000, "quantity": 3},
#     {"product": "tablet", "price": 20000, "quantity": 4},
#     {"product": "laptop", "price": 70000, "quantity": 2}
# ]

# all_revenue = sum([sale["price"] * sale["quantity"] for sale in sales])
# all_items_sales = sum([sale["quantity"] for sale in sales])

# sales_dict = {}
# for sale in sales:
#     if sale["product"] in sales_dict:
#         sales_dict[sale["product"]] += sale["price"] * sale["quantity"]
#     else:
#         sales_dict[sale["product"]] = sale["price"] * sale["quantity"]
# print(sales_dict)

# items_dict = {}
# for sale in sales:
#     if sale["product"] in items_dict:
#         items_dict[sale["product"]] += sale["quantity"]
#     else:
#         items_dict[sale["product"]] = sale["quantity"]
# print(items_dict)

# print((max(sales_dict.values())))
# print(max(items_dict.values()))