# Итерируемые объекты и итераторы

# Задание 1. Получить итератор списка, вывести первые два элемента,
# преобразовать остаток в список дважды и создать новый итератор.

numbers = [10, 20, 30, 40, 50]
iterator = iter(numbers)
print(next(iterator))
print(next(iterator))
data1 = list(iterator)
data2 = list(iterator)
print(data1)
print(data2)
new_iterator = iter(numbers)
print(next(new_iterator))
print(numbers)


# Задание 2. Посчитать сумму продаж через iter, next, while и try-except,
# используя StopIteration для завершения обхода.

sales = [1500, 2300, 700, 4200, 1800]
sum_sales = 0
iterator = iter(sales)

while True:
    try:
        sum_sales += next(iterator)
    except StopIteration:
        break

print(sum_sales)


# Задание 3. Реализовать итератор EvenNumbers, возвращающий чётные числа
# от 2 до заданной границы включительно без создания списка.

class EvenNumbers:
    def __init__(self, limit):
        self.counter = 2
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.counter > self.limit:
            raise StopIteration

        result = self.counter
        self.counter += 2
        return result


numbers = EvenNumbers(10)

for number in numbers:
    print(number)


# Задание 4. Реализовать RevenueIterator для последовательного вычисления
# выручки каждого товара. Сохранить исходный список и посчитать общую
# выручку с помощью нового экземпляра итератора и sum().

sales = [
    {"product": "Laptop", "price": 80000, "quantity": 2},
    {"product": "Mouse", "price": 1500, "quantity": 10},
    {"product": "Keyboard", "price": 5000, "quantity": 4}
]


class RevenueIterator:
    def __init__(self, sales):
        self.sales = sales
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.sales):
            raise StopIteration

        sale = self.sales[self.index]
        revenue = sale["price"] * sale["quantity"]
        self.index += 1
        return revenue


iterator = RevenueIterator(sales)

for revenue in iterator:
    print(revenue)

print(sum(RevenueIterator(sales)))
