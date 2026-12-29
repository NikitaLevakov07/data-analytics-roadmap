# Работа с CSV и JSON
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent / "csv_json_data"
root.mkdir(exist_ok=True)


# Задание 1. Записать список товаров в sales.csv с заголовками
# product, price, quantity через csv.writer.

products = [
    ["Laptop", 80000, 2],
    ["Mouse", 1500, 10],
    ["Keyboard", 5000, 4],
    ["Monitor", 25000, 3],
    ["Headphones", 4000, 5]
]

with open(root / "sales.csv", "w", encoding="utf-8", newline="") as sales:
    writer = csv.writer(sales)
    writer.writerow(["product", "price", "quantity"])
    writer.writerows(products)


# Задание 2. Прочитать sales.csv через csv.reader, пропустить заголовок,
# найти выручку, количество проданных единиц и товар с наибольшей выручкой.

with open(root / "sales.csv", "r", encoding="utf-8", newline="") as sales:
    data = csv.reader(sales)
    header = next(data)
    revenue = 0
    orders = 0
    mx_price = 0
    mx_item = ""
    for line in data:
        item_revenue = int(line[1]) * int(line[2])
        revenue += item_revenue
        orders += int(line[2])
        if mx_price < item_revenue:
            mx_item = line[0]
            mx_price = item_revenue

print(revenue)
print(orders)
print(mx_item)


# Задание 3. Прочитать dirty_sales.csv через DictReader.
# Пропустить строки с некорректными числами, посчитать выручку
# и количество корректных и некорректных записей.

(root / "dirty_sales.csv").write_text(
    "product,price,quantity\n"
    "Laptop,80000,2\nMouse,error,10\nKeyboard,5000,4\n"
    "Monitor,25000,none\nHeadphones,4000,5\n",
    encoding="utf-8"
)

with open(root / "dirty_sales.csv", "r", encoding="utf-8", newline="") as dirty_sales:
    reader = csv.DictReader(dirty_sales)
    correct_struct = 0
    incorrect_struct = 0
    revenue = 0
    for line in reader:
        try:
            revenue += int(line["price"]) * int(line["quantity"])
            correct_struct += 1
        except ValueError as e:
            print(f"Ошибка: {e}")
            incorrect_struct += 1

print(f"Revenue: {revenue}")
print(f"Correct: {correct_struct}")
print(f"Incorrect: {incorrect_struct}")


# Задание 4. Прочитать sales.csv, добавить выручку каждого товара,
# отсортировать по убыванию выручки и записать report.csv через DictWriter.

with open(root / "sales.csv", "r", encoding="utf-8", newline="") as sales:
    reader = csv.DictReader(sales)
    data = list(reader)
    for line in data:
        line["revenue"] = int(line["price"]) * int(line["quantity"])
    data = sorted(data, key=lambda x: x["revenue"], reverse=True)

with open(root / "report.csv", "w", encoding="utf-8", newline="") as report:
    writer = csv.DictWriter(report, fieldnames=["product", "price", "quantity", "revenue"])
    writer.writeheader()
    writer.writerows(data)


# Задание 5. Прочитать customers.csv с разделителем ';' и пробелами,
# посчитать количество клиентов в каждом городе и записать cities.csv.

(root / "customers.csv").write_text(
    "id; name; city\n1; Ivan; Moscow\n2; Alex; Kazan\n"
    "3; Maria; Moscow\n4; Anna; Samara\n5; Petr; Kazan\n",
    encoding="utf-8"
)

with open(root / "customers.csv", "r", encoding="utf-8", newline="") as customers:
    reader = csv.DictReader(customers, skipinitialspace=True, delimiter=";")
    data = list(reader)
    cities = {}
    for customer in data:
        city = customer["city"]
        if city in cities:
            cities[city] += 1
        else:
            cities[city] = 1

with open(root / "cities.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["city", "customers"])
    writer.writeheader()
    for city, count in cities.items():
        writer.writerow({"city": city, "customers": count})


# Задание 6. Записать список пользователей в users.json с отступом
# в четыре пробела и сохранением кириллицы.

users = [
    {"id": 1, "name": "Иван", "age": 20, "active": True},
    {"id": 2, "name": "Анна", "age": 23, "active": False},
    {"id": 3, "name": "Мария", "age": 21, "active": True},
    {"id": 4, "name": "Алексей", "age": 25, "active": True}
]

with open(root / "users.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4, ensure_ascii=False)


# Задание 7. Прочитать users.json, посчитать общее количество пользователей,
# количество и средний возраст активных пользователей,
# записать активных пользователей в active_users.json.

with open(root / "users.json", "r", encoding="utf-8") as file:
    data = json.load(file)

quantity = 0
active_quantity = 0
age_sum = 0
new_data = []

for user in data:
    quantity += 1
    if user["active"]:
        active_quantity += 1
        age_sum += user["age"]
        new_data.append(user)

with open(root / "active_users.json", "w", encoding="utf-8") as active:
    json.dump(new_data, active, indent=4, ensure_ascii=False)

print(f"Quantity: {quantity}")
print(f"Active quantity: {active_quantity}")
if active_quantity:
    print(f"Average active users age: {age_sum / active_quantity:.2f}")
else:
    print("Average active users age: N/A")


# Задание 8. Десериализовать JSON-строку, добавить выручку,
# сериализовать словарь обратно в строку и вывести результат и его тип.

response = '{"product": "Laptop", "price": 80000, "quantity": 3}'
new_response = json.loads(response)
new_response["revenue"] = new_response["price"] * new_response["quantity"]
json_response = json.dumps(new_response)
print(json_response)
print(type(json_response))


# Задание 9. Прочитать orders.json с вложенными списками товаров.
# Рассчитать стоимость каждого заказа, общую выручку и самый дорогой заказ.
# Добавить поле total и сохранить orders_report.json.

orders_source = [
    {
        "id": 1,
        "customer": "Ivan",
        "products": [
            {"name": "Mouse", "price": 1500, "quantity": 2},
            {"name": "Keyboard", "price": 5000, "quantity": 1}
        ]
    },
    {
        "id": 2,
        "customer": "Anna",
        "products": [
            {"name": "Monitor", "price": 25000, "quantity": 1},
            {"name": "Mouse", "price": 1500, "quantity": 1}
        ]
    }
]
with open(root / "orders.json", "w", encoding="utf-8") as file:
    json.dump(orders_source, file, indent=4, ensure_ascii=False)

with open(root / "orders.json", "r", encoding="utf-8") as file:
    orders = json.load(file)

revenue = 0
mx_item = None
mx_price = 0

for order in orders:
    order_price = 0
    for product in order["products"]:
        order_price += product["price"] * product["quantity"]

    order["total"] = order_price
    revenue += order_price

    if mx_item is None or mx_price < order_price:
        mx_price = order_price
        mx_item = order["id"]

print(f"Revenue: {revenue}")
print(f"Max order: {mx_item}")
print(f"Max price: {mx_price}")

with open(root / "orders_report.json", "w", encoding="utf-8") as new_file:
    json.dump(orders, new_file, ensure_ascii=False, indent=4)


# Задание 10. Преобразовать dirty_sales.csv в summary.json:
# пропустить некорректные записи, преобразовать цену и количество в int,
# добавить выручку товара, общую выручку и счётчики записей.

with open(root / "dirty_sales.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    data = list(reader)
    total_revenue = 0
    valid = 0
    invalid = 0
    result = {}
    products = []

    for line in data:
        try:
            line["price"] = int(line["price"])
            line["quantity"] = int(line["quantity"])
            revenue = line["price"] * line["quantity"]
            line["revenue"] = revenue
            total_revenue += revenue
            valid += 1
            products.append(line)
        except ValueError:
            invalid += 1

result["total_revenue"] = total_revenue
result["valid_rows"] = valid
result["invalid_rows"] = invalid
result["products"] = products

with open(root / "summary.json", "w", encoding="utf-8") as file:
    json.dump(result, file, indent=4, ensure_ascii=False)
