# Встроенные инструменты итерирования

[← Итераторы и генераторы](../README.md)

## Изученные темы

- enumerate(), zip(), map(), filter(), reversed(), any(), all().
- распаковка и совместный обход коллекций.

## Практика

- [Практика](practice.py)

Статус: изучено, выполнены шесть практических задач.

---

## Теория

### 1. enumerate()

enumerate(iterable, start=0) возвращает итератор кортежей (номер, значение). Параметр start задаёт начальное значение счётчика.

```python
products = ["Laptop", "Mouse", "Keyboard"]

for number, product in enumerate(products, start=1):
    print(number, product)
```

Счётчик обозначает порядковый номер в обходе. Для рейтинга удобно сочетать enumerate() с sorted().

### 2. zip()

zip(*iterables) возвращает итератор кортежей, объединяя соответствующие элементы нескольких итерируемых объектов.

```python
products = ["Laptop", "Mouse", "Keyboard"]
prices = [80000, 1500, 5000]
quantities = (2, 10, 4)

for product, price, quantity in zip(products, prices, quantities):
    print(product, price * quantity)
```

По умолчанию обход завершается по самому короткому источнику. В Python 3.10+ параметр strict=True позволяет проверять совпадение длин: при различной длине в процессе обхода возникает ValueError.

Создание словаря из двух коллекций:

```python
result = dict(zip(products, prices))
```

dict() принимает последовательность пар «ключ, значение». Для формирования строки таблицы можно объединить названия полей и соответствующие значения:

```python
fields = ["product", "price", "quantity", "revenue"]
values = ("Laptop", 80000, 2, 160000)
row = dict(zip(fields, values))
```

### 3. map()

map(function, iterable, ...) возвращает итератор результатов применения функции к элементам источника. Функция вызывается при получении очередного результата.

```python
numbers = ["10", "20", "30"]
result = list(map(int, numbers))
```

При нескольких источниках функция получает соответствующие элементы каждого источника. По умолчанию обход ограничен длиной самого короткого.

```python
prices = [80000, 1500, 5000]
quantities = [2, 10, 4]

revenues = map(lambda price, quantity: price * quantity, prices, quantities)
print(sum(revenues))  # 195000
```

### 4. filter()

filter(function, iterable) возвращает итератор исходных элементов, для которых результат функции является истинным. Порядок элементов сохраняется.

```python
numbers = [10, -5, 20, -3, 0]
print(list(filter(lambda x: x > 0, numbers)))  # [10, 20]
```

Если передать None вместо функции, сохранятся элементы с истинным логическим значением:

```python
print(list(filter(None, [0, 10, None, "", 20, False])))  # [10, 20]
```

Преобразование и фильтрацию удобно соединять без промежуточного списка:

```python
def convert_payment(value):
    try:
        return int(value)
    except ValueError:
        return None

payments = ["1500", "error", "-200", "700"]
converted = map(convert_payment, payments)
valid = filter(lambda x: x is not None and x > 0, converted)
print(sum(valid))  # 2200
```

#### Сравнение способов

| Конструкция | Назначение | Результат |
|---|---|---|
| map(f, data) | Преобразование | Итератор |
| filter(f, data) | Отбор | Итератор |
| [f(x) for x in data] | Преобразование | Список |
| (f(x) for x in data) | Преобразование | Генератор |

Генераторные выражения и итераторы map/filter вычисляют результаты по запросу. Список материализует все результаты сразу.

### 5. reversed()

reversed(sequence) возвращает итератор для обратного обхода объекта без изменения исходной последовательности.

```python
numbers = [10, 20, 30]
print(list(reversed(numbers)))  # [30, 20, 10]
```

| Конструкция | Результат | Изменение списка |
|---|---|---|
| numbers.reverse() | None | Да |
| reversed(numbers) | Итератор | Нет |
| numbers[::-1] | Новый список | Нет |

reversed() поддерживает объекты с __reversed__() или протокол последовательности (__len__ и __getitem__). Для списка обратный итератор не требует создания копии.

### 6. any() и all()

- any(iterable) возвращает True, если хотя бы один элемент истинен.
- all(iterable) возвращает True, если все элементы истинны.

```python
prices = [1500, 2300, -500, 700]

print(any(price < 0 for price in prices))  # True
print(all(price > 0 for price in prices))  # False
```

Обе функции используют короткое замыкание: any прекращает обход при первом истинном элементе, all — при первом ложном. Генераторные выражения позволяют выполнять проверки по запросу.

```python
print(any([]))  # False
print(all([]))  # True
```

Для пустого источника all() возвращает True, поскольку отсутствуют элементы, нарушающие условие.

### 7. Распаковка

Кортеж или другую последовательность подходящей длины можно распаковать в несколько переменных:

```python
product, price = ("Laptop", 80000)

for number, (product, price) in enumerate(zip(products, prices), 1):
    print(number, product, price)
```

Оператор * распаковывает элементы в выражении или при вызове функции:

```python
values = ("Laptop", 80000, 2)
row = (*values, values[1] * values[2])
```

При присваивании * может собирать оставшиеся элементы в список:

```python
first, *rest = [10, 20, 30]
```

### 8. Совместное использование и ленивый обход

Итераторы можно связывать в цепочки. Например, получить три последних успешных операции:

```python
successful = filter(
    lambda tx: tx["status"] == "success",
    reversed(transactions)
)

for number, tx in enumerate(successful, 1):
    print(number, tx)
    if number == 3:
        break
```

Источники enumerate, zip, map, filter и reversed предназначены для однократного обхода. Для повторного обхода создаётся новый итератор или сохраняются результаты. any и all возвращают логическое значение, sum — сумму, sorted — новый отсортированный список.

### 9. Шпаргалка

| Инструмент | Назначение | Результат |
|---|---|---|
| enumerate() | Нумерация | Итератор |
| zip() | Параллельный обход | Итератор |
| map() | Преобразование | Итератор |
| filter() | Отбор | Итератор |
| reversed() | Обратный обход | Итератор |
| any() | Проверка существования | bool |
| all() | Проверка всех элементов | bool |
