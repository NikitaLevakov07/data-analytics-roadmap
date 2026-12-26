# Генераторы
import csv
from pathlib import Path


# Задание 1. Генератор чётных чисел от 2 до n включительно.

def even_numbers(n):
    for i in range(2, n + 1, 2):
        yield i


print(list(even_numbers(10)))


# Задание 2. Найти сумму квадратов положительных чисел
# через генераторное выражение без промежуточного списка.

numbers = [2, -5, 10, -3, 8, 0, 7]
print(sum(i ** 2 for i in numbers if i > 0))


# Задание 3. Последовательно выдавать выручку каждого товара.
# Найти общую и максимальную выручку с помощью генераторов.

sales = [
    {"product": "Laptop", "price": 80000, "quantity": 2},
    {"product": "Mouse", "price": 1500, "quantity": 10},
    {"product": "Keyboard", "price": 5000, "quantity": 4}
]


def get_revenues(sales):
    for sale in sales:
        revenue = sale["price"] * sale["quantity"]
        yield revenue


print(sum(get_revenues(sales)))
print(max(get_revenues(sales)))


# Задание 4. Последовательно выдать числа из вложенных списков,
# используя yield from.

data = [
    [10, 20, 30],
    [40, 50],
    [60, 70, 80]
]


def flatten(data):
    for row in data:
        yield from row


print(list(flatten(data)))


# Задание 5. Генератор для чтения CSV: пропустить некорректные записи,
# преобразовать price и quantity в int, добавить revenue и выдать словарь.
# Вывести корректные записи и отдельно посчитать общую выручку.

root = Path(__file__).resolve().parent / "generators_data"
root.mkdir(exist_ok=True)
path = root / "sales.csv"
path.write_text(
    "product,price,quantity\n"
    "Laptop,80000,2\nMouse,error,10\nKeyboard,5000,4\n"
    "Monitor,25000,none\nHeadphones,4000,5\n",
    encoding="utf-8"
)


def read_sales(path):
    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for line in reader:
            try:
                line["price"] = int(line["price"])
                line["quantity"] = int(line["quantity"])
                line["revenue"] = line["price"] * line["quantity"]
            except ValueError:
                continue

            yield line


for sale in read_sales(path):
    print(sale)

revenue = sum(sale["revenue"] for sale in read_sales(path))
print(revenue)
