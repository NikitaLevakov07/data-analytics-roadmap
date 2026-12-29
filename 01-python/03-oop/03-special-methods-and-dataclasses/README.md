# Специальные методы и dataclass

Темы: __str__, __repr__, __len__, __eq__, __getitem__, __call__, dataclass.

- [Практика](practice.py) — выполнено задач: 7.

Статус: Изучено — теория и практика завершены.

---

## Теория

### 1. Назначение магических методов

Специальные методы (dunder methods) определяют поведение объектов при использовании операторов, встроенных функций и конструкций Python. Их имена начинаются и заканчиваются двумя подчёркиваниями.

### 2. Жизненный цикл объекта

- `__new__(cls, ...)` создаёт и возвращает объект.
- `__init__(self, ...)` инициализирует объект, возвращает None.
- `__del__(self)` — финализатор объекта. Момент вызова не гарантирован.
- `del obj` удаляет привязку имени; другие ссылки могут сохранять объект.
- Singleton можно реализовать через __new__, но повторный вызов класса может снова вызвать __init__.

### 3. Строковое представление

`__str__` — удобное представление для человека, используется str() и print().
`__repr__` — информативное представление для разработчика, используется repr() и при отображении элементов списка. Оба возвращают строку. Если __str__ не определён и используется стандартная реализация object, она обращается к __repr__.

```python
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, возраст: {self.age}"

    def __repr__(self):
        return f"User({self.name!r}, {self.age})"

user = User("Ivan", 20)
print(user)
print(repr(user))
print([user])
```

!r использует repr значения.

### 4. Контейнерные операции

| Операция | Метод |
|---|---|
| len(obj) | __len__ |
| obj[i] | __getitem__ |
| obj[i] = value | __setitem__ |
| del obj[i] | __delitem__ |
| value in obj | __contains__ |
| iter(obj) | __iter__ |
| next(iterator) | __next__ |

__len__ возвращает неотрицательное целое число. __getitem__ может принимать индекс, ключ или срез.

```python
class Sales:
    def __init__(self, data):
        self.data = data

    def __len__(self):
        return len(self.data)

    def __getitem__(self, index):
        return self.data[index]

    def __setitem__(self, index, value):
        self.data[index] = value

sales = Sales([1000, 2000, 3000])
print(len(sales))  # 3
print(sales[-1])   # 3000
print(sales[:2])   # [1000, 2000]
sales[0] = 1500
```

Итераторы подробно рассматриваются в следующем соответствующем разделе.

### 5. Арифметические операторы

| Операция | Обычный | Обратный | С присваиванием |
|---|---|---|---|
| + | __add__ | __radd__ | __iadd__ |
| - | __sub__ | __rsub__ | __isub__ |
| * | __mul__ | __rmul__ | __imul__ |
| / | __truediv__ | __rtruediv__ | __itruediv__ |

Обратные методы полезны при взаимодействии разных типов. Если операция не поддерживается для другого типа, следует возвращать NotImplemented, чтобы Python мог попробовать альтернативную реализацию. Для некоторых сочетаний типов приоритет имеет метод подкласса. При отсутствии метода операции с присваиванием Python может использовать обычную операцию и присвоить результат.

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, number):
        if not isinstance(number, (int, float)):
            return NotImplemented
        return Vector(self.x * number, self.y * number)

    def __rmul__(self, number):
        return self.__mul__(number)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(4, 5)
print(v1 + v2)  # Vector(6, 8)
print(v2 + v1)  # Vector(6, 8)
print(v1 * 3)
print(3 * v1)
```

Для операций между двумя объектами одного класса достаточно обычного метода, поддерживающего оба объекта.

### 6. Сравнение

| Оператор | Метод |
|---|---|
| == | __eq__ |
| != | __ne__ |
| < | __lt__ |
| <= | __le__ |
| > | __gt__ |
| >= | __ge__ |

```python
class Product:
    def __init__(self, price):
        self.price = price

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price == other.price

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

p1 = Product(1000)
p2 = Product(2000)
print(p1 == p2)  # False
print(p1 < p2)   # True
print(p1 > p2)   # False
```

Python может использовать отражённое сравнение: a > b через b.__lt__(a). Но <= и >= автоматически из < и == не выводятся. functools.total_ordering может дополнить методы порядка; пока не требуется.

### 7. Хеширование

__hash__ возвращает целое число. Равные объекты обязаны иметь одинаковые хеши, но одинаковые хеши не гарантируют равенство (коллизия). При определении __eq__ без __hash__ класс обычно становится нехешируемым.

```python
class User:
    def __init__(self, user_id):
        self.user_id = user_id

    def __eq__(self, other):
        if not isinstance(other, User):
            return NotImplemented
        return self.user_id == other.user_id

    def __hash__(self):
        return hash(self.user_id)

users = {User(101), User(101), User(102)}
print(len(users))  # 2
```

Это учебный пример: нельзя менять user_id, пока объект находится в множестве или служит ключом словаря. Для надёжного хеширования предпочтительны неизменяемые поля.

### 8. Вызываемые объекты

__call__ позволяет вызывать экземпляр как функцию.

```python
class Discount:
    def __init__(self, percent):
        self.percent = percent

    def __call__(self, price):
        return price * (1 - self.percent / 100)

discount = Discount(20)
print(discount(1000))  # 800.0
```

### 9. __slots__

__slots__ — специальный атрибут класса. В простом классе ограничивает набор атрибутов и устраняет обычный __dict__ экземпляра. Значения существующих атрибутов менять можно. При наследовании возможны исключения из ограничения.

```python
class User:
    __slots__ = ("name", "age")

    def __init__(self, name, age):
        self.name = name
        self.age = age

user = User("Ivan", 20)
user.age = 21
# user.salary = 100000  # AttributeError
```

### 10. Dataclass

Декоратор dataclass из стандартной библиотеки генерирует однотипные методы на основе аннотированных полей класса. По умолчанию генерируются __init__, __repr__, __eq__, если соответствующие методы не определены самостоятельно. Dataclass остаётся обычным классом с возможностью добавлять методы и наследоваться.

```python
from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0

    def get_revenue(self):
        return self.price * self.quantity

p = Product("Phone", 30000, 12)
print(p)
print(p.get_revenue())  # 360000
print(p == Product("Phone", 30000, 12))  # True
```

Аннотации не проверяют типы автоматически. Обычные обязательные поля располагаются перед полями со значениями по умолчанию.

### 11. Проверка данных: __post_init__

Вызывается после автоматически сгенерированного __init__. При последующем присваивании полям автоматически не вызывается.

```python
@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0

    def __post_init__(self):
        if self.price < 0:
            raise ValueError("Отрицательная цена")
        if type(self.quantity) is not int or self.quantity < 0:
            raise ValueError("Некорректное количество")
```

Dataclass подходит и для данных, требующих валидации. Для проверки при каждом изменении можно использовать другие механизмы класса.

### 12. field и default_factory

Изменяемые значения по умолчанию (например, list, dict, set) нельзя задавать напрямую. Фабрика создаёт отдельную коллекцию для каждого экземпляра, если значение не передано явно.

```python
from dataclasses import dataclass, field

@dataclass
class User:
    name: str
    purchases: list = field(default_factory=list)
    settings: dict = field(default_factory=dict)
    tags: set = field(default_factory=set)
    coordinates: tuple = ()

u1 = User("Ivan")
u2 = User("Alex")
u1.purchases.append(1000)
print(u2.purchases)  # []
```

В default_factory передаётся вызываемый объект, например list. Пустой неизменяемый кортеж можно указать непосредственно как ().

### 13. Параметры dataclass

| Параметр | По умолчанию | Назначение |
|---|---|---|
| init | True | Генерация __init__ |
| repr | True | Генерация __repr__ |
| eq | True | Генерация __eq__ |
| order | False | Генерация сравнений порядка |
| frozen | False | Запрет обычного присваивания и удаления полей |
| slots | False | Генерация __slots__ (Python 3.10+) |

```python
@dataclass(frozen=True)
class Point:
    x: float
    y: float

p = Point(2, 3)
# p.x = 10  # FrozenInstanceError
```

frozen не делает вложенные изменяемые коллекции неизменяемыми. При eq=True и frozen=True обычно автоматически генерируется __hash__, если поля хешируемы при вычислении хеша.

```python
@dataclass(order=True, slots=True)
class Product:
    price: float
    quantity: int

print(Product(1000, 5) < Product(1000, 10))  # True
```

order сравнивает поля последовательно в порядке объявления. Для order=True требуется eq=True.

### 14. Выбор класса

Dataclass удобен для структурированных данных: товаров, конфигураций, результатов экспериментов, параметров моделей. Обычный класс удобен, когда требуется особая логика создания и поведения. Выбор зависит от требований задачи.

Главное: __slots__ ограничивает набор атрибутов, frozen ограничивает их изменение; default_factory создаёт независимые значения; __post_init__ проверяет данные после инициализации.
