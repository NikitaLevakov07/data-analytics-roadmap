# Встроенные инструменты итерирования

# Задание 1. Рассчитать выручку товаров, отсортировать по убыванию
# и вывести три лучших товара с нумерацией через enumerate.

sales = [
    {"product": "Laptop", "price": 80000, "quantity": 2},
    {"product": "Mouse", "price": 1500, "quantity": 10},
    {"product": "Keyboard", "price": 5000, "quantity": 4},
    {"product": "Monitor", "price": 25000, "quantity": 3},
    {"product": "Headphones", "price": 4000, "quantity": 5}
]

for sale in sales:
    sale["revenue"] = sale["price"] * sale["quantity"]

new_sales = sorted(sales, key=lambda sale: sale["revenue"], reverse=True)[:3]

for number, sale in enumerate(new_sales, 1):
    print(f"{number}. {sale['product']} - {sale['revenue']}")


# Задание 2. Преобразовать цены и количества через map, объединить
# данные и сформировать список словарей через dict и zip.

products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
prices = ["80000", "1500", "5000", "25000"]
quantities = ["2", "10", "4", "3"]
fields = ["product", "price", "quantity", "revenue"]

prices, quantities = map(int, prices), map(int, quantities)
result = []
for product, price, quantity in zip(products, prices, quantities):
    revenue = price * quantity
    values = (product, price, quantity, revenue)
    result.append(dict(zip(fields, values)))

print(result)


# Задание 3. Преобразовать платежи в int через map, оставить
# положительные числа через filter, вычислить сумму и средний платёж.

payments = ["1500", "2300", "error", "-500", "700", "", "4200", "none", "0"]


def convert_payment(value):
    try:
        value = int(value)
    except ValueError:
        value = None
    return value


payments = map(convert_payment, payments)
payments = list(filter(lambda x: x is not None and x > 0, payments))

revenue = sum(payments)
orders = len(payments)
average = revenue / orders if orders else 0

print(f"Valid payments: {payments}")
print(f"Revenue: {revenue}")
print(f"Payments: {orders}")
print(f"Average: {average:.2f}")


# Задание 4. Через any и all проверить оплату, отрицательные цены,
# положительное количество, дорогие оплаченные заказы (> 5000).
# Вывести идентификаторы заказов с неположительной ценой или количеством.

orders = [
    {"id": 1, "price": 1500, "quantity": 2, "paid": True},
    {"id": 2, "price": 2300, "quantity": 1, "paid": False},
    {"id": 3, "price": -500, "quantity": 3, "paid": True},
    {"id": 4, "price": 700, "quantity": 0, "paid": True},
    {"id": 5, "price": 4200, "quantity": 2, "paid": True}
]

all_paid = all(order["paid"] for order in orders)
negative_price = any(order["price"] < 0 for order in orders)
valid_quantities = all(order["quantity"] > 0 for order in orders)
expensive_paid = any(
    order["paid"] and order["price"] * order["quantity"] > 5000
    for order in orders
)
invalid_orders = [
    order["id"] for order in orders
    if order["price"] <= 0 or order["quantity"] <= 0
]

print(f"All paid: {all_paid}")
print(f"Negative price: {negative_price}")
print(f"Valid quantities: {valid_quantities}")
print(f"Expensive paid order: {expensive_paid}")
print(f"Invalid orders: {invalid_orders}")


# Задание 5. Вывести три последние успешные транзакции с нумерацией
# и общей суммой через reversed, filter и enumerate.
# Исходный список сохранить, промежуточный список не создавать.

transactions = [
    {"id": 1, "amount": 1000, "status": "success"},
    {"id": 2, "amount": 2500, "status": "success"},
    {"id": 3, "amount": 700, "status": "failed"},
    {"id": 4, "amount": 3000, "status": "success"},
    {"id": 5, "amount": 1200, "status": "failed"},
    {"id": 6, "amount": 4500, "status": "success"},
    {"id": 7, "amount": 800, "status": "success"}
]

total = 0
successful = filter(lambda x: x["status"] == "success", reversed(transactions))

for number, transaction in enumerate(successful, 1):
    total += transaction["amount"]
    print(f"{number}. Transaction {transaction['id']} - {transaction['amount']}")
    if number == 3:
        break

print(f"Total: {total}")


# Задание 6. Преобразовать числовые поля, проверить их через all,
# объединить данные через zip, отобрать покупателей через filter.
# Рассчитать средний чек, построить рейтинг, найти общую выручку,
# количество заказов и проверить наличие выручки выше 20000.

names = ["Ivan", "Anna", "Petr", "Maria", "Alex"]
orders = ["3", "0", "5", "2", "8"]
revenues = ["4500", "0", "12500", "3000", "24000"]

orders, revenues = list(map(int, orders)), list(map(int, revenues))
print(all(order >= 0 for order in orders))
print(all(revenue >= 0 for revenue in revenues))

ziped = zip(names, orders, revenues)
ziped = filter(lambda order: order[1] > 0, ziped)
fields = ["name", "orders", "revenue", "average_order"]
zipped = []

for value in ziped:
    aver = value[2] / value[1]
    zipped.append(dict(zip(fields, (*value, aver))))

sorted_zipped = sorted(zipped, key=lambda value: value["average_order"], reverse=True)
revenue = 0
orders = 0

for number, value in enumerate(sorted_zipped, 1):
    revenue += value["revenue"]
    orders += value["orders"]
    print(f"{number}. {value['name']} - {value['average_order']:.2f}")

print(f"Total revenue: {revenue}")
print(f"Total orders: {orders}")
print(f"Revenue above 20000: {any(order['revenue'] > 20000 for order in sorted_zipped)}")
