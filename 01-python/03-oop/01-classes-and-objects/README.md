# Классы и объекты

Темы: class, self, __init__, атрибуты, методы, staticmethod, classmethod, инкапсуляция, property и setter.

- [Практика](practice.py) — выполнено задач: 4.

Статус: Изучено — теория и практика завершены.

---

## Теория

Конспект для быстрого повторения базового ООП.

### 1. Класс, объект, self и __init__

Класс описывает структуру и поведение объектов. Объект — экземпляр класса со своим состоянием. Сам класс в Python тоже является объектом.

```python
class Car:
    wheels = 4

    def __init__(self, speed):
        self.speed = speed

    def show_speed(self):
        return self.speed

    def show(self):
        return self.show_speed()

a = Car(240)
b = Car(180)
```

- `class` объявляет класс; имена классов обычно пишут в PascalCase.
- `__new__` создаёт объект, `__init__` инициализирует уже созданный экземпляр.
- `self` — ссылка на текущий экземпляр, имя принято по соглашению.
- `a.show_speed()` эквивалентно `Car.show_speed(a)` для данного обычного метода.
- Обычные методы хранятся в классе. Через self можно обращаться к другим методам объекта.

### 2. Атрибуты класса и экземпляра

Атрибут класса хранится в классе, атрибут экземпляра — в конкретном объекте. Для обычных атрибутов данных поиск начинается в экземпляре, затем продолжается в классе и его базовых классах. Свойства и другие дескрипторы могут менять этот порядок.

```python
a.wheels = 6
print(a.wheels)    # 6
print(b.wheels)    # 4
print(Car.wheels)  # 4
del a.wheels
print(a.wheels)    # 4
```

Присваивание через экземпляр здесь создаёт собственный атрибут, скрывающий атрибут класса.

#### Подводный камень: изменяемый атрибут класса

```python
class User:
    purchases = []

a = User()
b = User()
a.purchases.append(1000)
print(b.purchases)  # [1000]
```

Оба объекта обращаются к одному списку. append изменяет содержимое общего списка.

Если каждому пользователю нужен отдельный список:

```python
class User:
    def __init__(self):
        self.purchases = []
```

### 3. Виды методов

| Метод | Автоматический первый аргумент | Назначение |
|---|---|---|
| Обычный | self | Работа с экземпляром |
| @classmethod | cls | Работа с классом, альтернативные конструкторы |
| @staticmethod | Нет | Вспомогательная функция, логически связанная с классом |

```python
class Product:
    currency = "RUB"

    def __init__(self, price, quantity):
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

p = Product(1000, 3)
print(p.get_revenue())  # 3000
Product.change_currency("USD")
print(p.currency)  # USD
print(Product.is_valid_price(-50))  # False
```

classmethod и staticmethod можно вызывать и через класс, и через экземпляр. Обычный метод через класс требует явно передать экземпляр. cls получает класс. Статический метод работает с явно переданными аргументами. Внутри обычной функции можно вызывать методы объектов.

### 4. Инкапсуляция

Инкапсуляция объединяет состояние и методы работы с ним, предоставляет понятный интерфейс и помогает поддерживать допустимое состояние объекта.

| Имя | Значение |
|---|---|
| name | Публичный атрибут |
| _name | Непубличный по соглашению |
| __name | Преобразование имени (name mangling) |

```python
class User:
    def __init__(self, name):
        self.__name = name

u = User("Alex")
print(u.__dict__)  # {'_User__name': 'Alex'}
```

Двойное подчёркивание преобразует имя в _User__name. Преобразованное имя остаётся доступным при явном обращении. __dict__ — атрибут, содержащий словарь атрибутов у объектов, которые его поддерживают.

Getter читает значение, setter изменяет его и при необходимости проверяет ограничения.

### 5. Property и setter

Свойство позволяет использовать синтаксис обычного атрибута, сохраняя логику чтения и записи.

```python
class Product:
    def __init__(self, price):
        self.price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Цена не может быть отрицательной")
        self.__price = value

p = Product(1000)
print(p.price)  # 1000
p.price = 1500
print(p.price)  # 1500
# p.price = -500  # ValueError
```

Чтение p.price вызывает getter, присваивание p.price = 1500 вызывает setter. В __init__ присваивание self.price также вызывает setter, поэтому проверяется начальное значение. ValueError — исключение при недопустимом значении; исключения изучим отдельно.

Свойство без setter доступно только для чтения через публичный интерфейс. Свойство может быть вычисляемым:

```python
class Order:
    def __init__(self, price, quantity):
        self.price = price
        self.quantity = quantity

    @property
    def revenue(self):
        return self.price * self.quantity

order = Order(1500, 3)
print(order.revenue)  # 4500
```

### 6. Что помнить при повторении

- Экземпляр обладает собственным состоянием и использует методы класса.
- __init__ инициализирует, __new__ создаёт.
- Присваивание обычного атрибута и изменение общего списка — разные операции.
- classmethod доступен и через экземпляр.
- Одинарное подчёркивание обозначает непубличное имя по соглашению, двойное включает name mangling.
- Property вызывается без круглых скобок; setter позволяет проверять значения.
- Для аналитики классы полезны при организации данных и повторно используемой логики, а в ML — при работе с объектами моделей.
