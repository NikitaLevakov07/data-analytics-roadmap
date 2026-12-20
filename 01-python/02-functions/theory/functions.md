# Функции в Python

## Объявление, параметры и результат
```python
def revenue(price, quantity):
    return price * quantity

revenue(500, 4)
```
price и quantity — формальные параметры, 500 и 4 — фактические аргументы. def создаёт функцию, скобки вызывают её. return завершает вызов и возвращает объект; без return возвращается None. Запись return a, b возвращает кортеж, который можно распаковать: x, y = func().

## Аргументы
Позиционные сопоставляются по порядку, именованные — по имени параметра. Обычные позиционные аргументы пишутся перед именованными. Значения по умолчанию вычисляются при выполнении def.
```python
def add(x, items=None):
    if items is None:
        items = []
    items.append(x)
    return items
```
Если вместо None написать [], все вызовы без явного списка используют один общий список. Явно переданный список не заменяет значение по умолчанию.

## *args и **kwargs
```python
def example(*args, **kwargs):
    return args, kwargs

example(1, 2, user=101)  # ((1, 2), {'user': 101})
revenue(*[500, 4])
revenue(**{"price": 500, "quantity": 4})
```
При объявлении *args собирает лишние позиционные аргументы в кортеж, **kwargs — именованные в словарь. При вызове звёздочки распаковывают итерируемый объект и отображение соответственно. Для передачи списка произвольной длины достаточно одного обычного параметра.

## Передача объектов
Объекты автоматически не копируются. Параметр связывается с переданным объектом. Мутация списка видна вызывающему коду, переприсваивание локального имени — нет.
```python
def change(a):
    a.append(4)
    a = [100]

numbers = [1, 2, 3]
change(numbers)
print(numbers)  # [1, 2, 3, 4]
```

## Области видимости
LEGB: Local (текущая функция), Enclosing (внешние функции), Global (текущий модуль), Built-in (встроенные имена). Поиск идёт в этом порядке. if, for и while не создают отдельной области видимости. Ключевого слова local нет. global нужен для переприсваивания глобального имени, nonlocal — имени из внешней функции. Для чтения они не нужны.
```python
counter = 0
def increase():
    global counter
    counter += 1
```

## Lambda и функции как объекты
Функцию можно сохранить в переменной, передать аргументом и вернуть из другой функции. Lambda содержит одно выражение и возвращает его результат; её можно вызывать многократно.
```python
sales = {"phone": 150, "laptop": 210}
max(sales, key=sales.get)  # laptop
max(sales, key=lambda x: sales[x])
sorted(sales, key=sales.get, reverse=True)
```
key задаёт функцию сравнения, а результат max — исходный элемент, не значение критерия. get без скобок передаёт метод, а не вызывает его.

## map и filter
```python
orders = [100, 500, 1500]
list(map(lambda x: x * 2, orders))
list(filter(lambda x: x > 1000, orders))
```
map преобразует элементы, filter оставляет элементы с истинным результатом предиката. В Python 3 оба возвращают итераторы. Часто comprehensions читаются проще.

## Рекурсия
Функция вызывает себя, приближаясь к базовому случаю.
```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```
Пример рассчитан на целые n >= 0. Стек вызовов требует памяти. Лимит рекурсии CPython обычно около 1000, проверить можно sys.getrecursionlimit(). DFS часто рекурсивен, BFS обычно использует очередь.

## Замыкания
```python
def create_discount(percent):
    def apply_discount(price):
        return price * (1 - percent / 100)
    return apply_discount

discount = create_discount(10)
print(discount(1000))  # 900
```
Внутренняя функция сохраняет доступ к переменной внешней после завершения её вызова. Для изменения связывания такой переменной используется nonlocal.

## Декораторы
```python
from functools import wraps

def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Начало")
        result = func(*args, **kwargs)
        print("Конец")
        return result
    return wrapper

@logger
def total(orders):
    return sum(orders)
```
@logger эквивалентно total = logger(total). Обёртка добавляет поведение, передаёт аргументы и сохраняет результат. wraps сохраняет метаданные исходной функции.

## Практика
В задачах использованы выручка, средний чек, конверсия, ARPU, ARPPU и сегментация как контекст для тренировки Python. Это знакомство, а не завершённое изучение продуктовых метрик.
