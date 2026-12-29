# 1. Строковое представление товара.
# Создать Product с name, price и quantity. Реализовать __str__ для
# пользователя и __repr__ для разработчика. Проверить вывод объекта и списка.

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"{self.name}: {self.price} RUB, quantity: {self.quantity}"

    def __repr__(self):
        return f"Product({self.name!r}, {self.price}, {self.quantity})"


product = Product("Phone", 30000, 12)
print(product)
print(repr(product))
print([product])


# 2. Коллекция продаж.
# Создать Sales, поддерживающий len(), индексы, срезы,
# изменение элементов и проверку принадлежности через in.

class Sales:
    def __init__(self, array):
        self.array = array

    def __len__(self):
        return len(self.array)

    def __getitem__(self, index):
        return self.array[index]

    def __setitem__(self, index, item):
        self.array[index] = item

    def __contains__(self, item):
        return item in self.array


sales = Sales([1000, 2500, 1500, 3000, 500])
print(len(sales))
print(sales[1])
print(sales[-1])
print(sales[1:3])
sales[0] = 2000
print(sales[0])
print(3000 in sales)
print(7000 in sales)


# 3. Векторы.
# Реализовать сложение и вычитание двух векторов, умножение на число
# с обеих сторон, += и строковое представление. Обычные операции
# возвращают новый вектор, += изменяет текущий объект.

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        if not isinstance(other, (int, float)):
            return NotImplemented
        return Vector(self.x * other, self.y * other)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __iadd__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        self.x += other.x
        self.y += other.y
        return self

    def __str__(self):
        return f"({self.x}, {self.y})"


v1 = Vector(2, 3)
v2 = Vector(4, 5)
print(v1 + v2)
print(v1 - v2)
print(v1 * 3)
print(3 * v1)
v3 = v1
v1 += v2
print(v1)
print(v2)
print(v1 is v3)


# 4. Уникальные пользователи.
# Создать User с user_id, name и revenue. Равенство и хеш вычислять
# по постоянному user_id, сравнения порядка — по revenue.
# Проверить количество уникальных объектов в множестве.

class User:
    def __init__(self, user_id, name, revenue):
        self.user_id = user_id
        self.name = name
        self.revenue = revenue

    def __eq__(self, other):
        if not isinstance(other, User):
            return NotImplemented
        return self.user_id == other.user_id

    def __hash__(self):
        return hash(self.user_id)

    def __lt__(self, other):
        if not isinstance(other, User):
            return NotImplemented
        return self.revenue < other.revenue

    def __le__(self, other):
        if not isinstance(other, User):
            return NotImplemented
        return self.revenue <= other.revenue


u1 = User(101, "Ivan", 5000)
u2 = User(101, "Ivan", 7000)
u3 = User(102, "Alex", 10000)
u4 = User(103, "Maria", 3000)
print(u1 == u2)
print(u1 == u3)
print(u1 < u3)
print(u3 > u4)
print(hash(u1) == hash(u2))
users = {u1, u2, u3, u4}
print(len(users))


# 5. Калькулятор скидок.
# Создать DiscountCalculator, принимающий процент скидки от 0 до 100.
# Реализовать __call__ для вычисления цены со скидкой. При недопустимом
# проценте вызвать ValueError. Проверить вызовы и применение через map.

class DiscountCalculator:
    def __init__(self, percent):
        if not (0 <= percent <= 100):
            raise ValueError("Процент должен быть от 0 до 100")
        self.percent = percent

    def __call__(self, price):
        return price * (1 - self.percent / 100)


discount_10 = DiscountCalculator(10)
discount_25 = DiscountCalculator(25)
print(discount_10(1000))
print(discount_25(1000))
print(discount_25(4000))
prices = [1000, 2000, 3000, 4000]
print(list(map(discount_10, prices)))
# DiscountCalculator(101)  # ValueError


# 6. Покупки пользователей.
# Создать dataclass Customer с положительным целым ID, непустым именем
# и независимым списком покупок по умолчанию. Все суммы положительные.
# Проверять начальные данные и новые покупки. Реализовать добавление,
# выручку, количество покупок и среднюю сумму (None для пустого списка).
# Проверить автоматически сгенерированные __repr__ и __eq__.

from dataclasses import dataclass, field


@dataclass
class Customer:
    customer_id: int
    name: str
    purchases: list = field(default_factory=list)

    def __post_init__(self):
        if type(self.customer_id) is not int or self.customer_id <= 0:
            raise ValueError("ID должен быть положительным целым числом")
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Имя не должно быть пустым")
        for amount in self.purchases:
            self._validate_amount(amount)

    @staticmethod
    def _validate_amount(amount):
        if type(amount) not in (int, float) or not amount > 0:
            raise ValueError("Сумма покупки должна быть положительным числом")

    def add_purchase(self, amount):
        self._validate_amount(amount)
        self.purchases.append(amount)

    def get_revenue(self):
        return sum(self.purchases)

    def get_purchase_count(self):
        return len(self.purchases)

    def get_average_purchase(self):
        if not self.purchases:
            return None
        return self.get_revenue() / len(self.purchases)


c1 = Customer(101, "Ivan")
c2 = Customer(102, "Alex")
c1.add_purchase(1000)
c1.add_purchase(2500)
c1.add_purchase(1500)
print(c1.get_revenue())
print(c1.get_purchase_count())
print(c1.get_average_purchase())
print(c2.purchases)
print(c2.get_revenue())
print(c2.get_purchase_count())
print(c2.get_average_purchase())
print(repr(c1))
print(c1 == Customer(101, "Ivan", [1000, 2500, 1500]))
# Customer(0, "Ivan")  # ValueError
# Customer(103, " ", [1000])  # ValueError
# Customer(103, "Maria", [1000, -500])  # ValueError
# c1.add_purchase(0)  # ValueError


# 7. Результаты A/B-тестирования.
# Создать dataclass ExperimentResult с полями conversion, visitors, name
# (в указанном порядке). Использовать frozen, slots и order.
# Проверить конверсию от 0 до 1 и положительное целое число посетителей.
# Рассчитать округлённое количество покупателей, сравнить и отсортировать
# результаты. Проверить ограничения на изменение и добавление атрибутов.

@dataclass(frozen=True, slots=True, order=True)
class ExperimentResult:
    conversion: float
    visitors: int
    name: str

    def __post_init__(self):
        if type(self.conversion) not in (int, float) or not (0 <= self.conversion <= 1):
            raise ValueError("Конверсия должна находиться в пределах от 0 до 1")
        if type(self.visitors) is not int or self.visitors <= 0:
            raise ValueError("Количество посетителей должно быть положительным целым числом")

    def get_buyers(self):
        return round(self.conversion * self.visitors)


a = ExperimentResult(0.10, 1000, "A")
b = ExperimentResult(0.15, 1000, "B")
c = ExperimentResult(0.12, 2000, "C")
results = [a, b, c]
print(a.get_buyers())
print(b.get_buyers())
print(c.get_buyers())
print(a < b)
print(b > c)
for result in sorted(results, reverse=True):
    print(result.name, result.conversion)

# Каждую строку с исключением можно проверить отдельно.
# a.conversion = 0.2
# a.extra = "test"
# ExperimentResult(1.1, 1000, "D")  # ValueError
# ExperimentResult(0.1, 0, "D")  # ValueError
