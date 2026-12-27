# Задание 1. Создать модуль метрик и импортировать его функции.
# Выручка = цена * количество; прибыль = выручка - затраты.
# AOV = выручка / число заказов; конверсия = покупатели / посетители * 100.
from metrics import revenue, profit, aov, conversion

price = 1500
quantity = 20
costs = 18000
orders = 15
visitors = 200
buyers = 15

reven = revenue(price, quantity)
print(f"Revenue: {reven}")
print(f"Profit: {profit(reven, costs)}")
print(f"AOV: {aov(reven, orders)}")
print(f"Conversion: {conversion(visitors, buyers)}%")
