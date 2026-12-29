# 1. Класс пользователя: независимые списки покупок, счётчик
# экземпляров, выручка, средняя покупка и количество покупок.

class User:
    total_users = 0

    def __init__(self, user_id=0, name="user"):
        self.user_id = user_id
        self.name = name
        self.purchases = []
        User.total_users += 1

    def add_purchase(self, amount):
        self.purchases.append(amount)

    def get_revenue(self):
        return sum(self.purchases)

    def get_average_purchase(self):
        if len(self.purchases) == 0:
            return None
        return sum(self.purchases) / len(self.purchases)

    def get_purchase_count(self):
        return len(self.purchases)


user1 = User(101, "Ivan")
user2 = User(102, "Alex")
user3 = User(103, "Maria")
user1.add_purchase(1000)
user1.add_purchase(2500)
user1.add_purchase(1500)
user2.add_purchase(3000)
user2.add_purchase(2000)
print(user1.purchases, user1.get_revenue(), user1.get_average_purchase(), user1.get_purchase_count(), sep=', ')
print(user2.purchases, user2.get_revenue(), user2.get_average_purchase(), user2.get_purchase_count(), sep=', ')
print(user3.purchases, user3.get_revenue(), user3.get_average_purchase(), user3.get_purchase_count(), sep=', ')
print(User.total_users)


# 2. Виды методов: выручка, изменение валюты класса,
# проверка цены и альтернативный конструктор из словаря.

class Product:
    currency = "RUB"

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_revenue(self):
        return self.price * self.quantity

    @classmethod
    def change_currency(cls, currency):
        cls.currency = currency

    @staticmethod
    def is_valid_price(price):
        return price >= 0

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


data = {"name": "Laptop", "price": 70000, "quantity": 8}
p1 = Product("Phone", 30000, 12)
p2 = Product.from_dict(data)
print(p1.get_revenue())
print(p2.get_revenue())
Product.change_currency("USD")
print(p1.currency)
print(p2.currency)
print(Product.is_valid_price(100))
print(Product.is_valid_price(-50))


# 3. Инкапсуляция: приватные имя и баланс, геттеры,
# setter имени, пополнение и снятие с проверками.

class BankAccount:
    def __init__(self, account_id, owner):
        self.account_id = account_id
        if not self.set_owner(owner):
            raise ValueError("Имя не может быть пустым")
        self.__balance = 0

    def get_owner(self):
        return self.__owner

    def set_owner(self, name):
        if not name.strip():
            return False
        self.__owner = name
        return True

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False

    def withdraw(self, amount):
        if amount <= self.__balance and amount > 0:
            self.__balance -= amount
            return True
        return False


account = BankAccount(101, "Ivan")
account.deposit(5000)
account.withdraw(1500)
print(account.get_balance())
print(account.withdraw(4000))
print(account.deposit(-1000))
account.set_owner("Alex")
print(account.get_owner())
print(account.get_balance())
print(account.__dict__)


# 4. Property: проверяемые цена и количество, вычисляемая
# выручка только для чтения. Проверки действуют и в __init__.

class Order:
    def __init__(self, order_id, price, quantity):
        self.order_id = order_id
        self.price = price
        self.quantity = quantity

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, price):
        if price < 0:
            raise ValueError("Цена не может быть отрицательной")
        self.__price = price

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, quantity):
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Количество должно быть положительным целым числом")
        self.__quantity = quantity

    @property
    def revenue(self):
        return self.__price * self.__quantity


order = Order(101, 1500, 3)
print(order.price)
print(order.quantity)
print(order.revenue)
order.price = 2000
print(order.revenue)
order.quantity = 5
print(order.revenue)

# Проверять по отдельности:
# order.price = -500
# order.quantity = 0
# order.quantity = 2.5
# order.revenue = 100
