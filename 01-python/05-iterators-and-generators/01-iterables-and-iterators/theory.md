# Итерируемые объекты и итераторы

## 1. Основные понятия

- Итерация — один шаг повторяющегося процесса.
- Итерируемый объект (iterable) — объект, из которого можно получить итератор. Примеры: list, tuple, str, dict, set, range, файловые объекты.
- Итератор (iterator) — объект, хранящий состояние обхода и последовательно выдающий элементы.

## 2. iter() и next()

`iter(obj)` получает итератор, а `next(iterator)` возвращает очередной элемент и продвигает состояние обхода.

```python
numbers = [10, 20, 30]
iterator = iter(numbers)
print(next(iterator))  # 10
print(next(iterator))  # 20
print(next(iterator))  # 30
```

После исчерпания итератора очередной вызов next() возбуждает исключение StopIteration. Второй аргумент next() задаёт значение, которое вернётся при исчерпании.

```python
print(next(iterator, None))  # None
```

## 3. Однократный обход и повторная итерация

```python
numbers = [10, 20, 30]
iterator = iter(numbers)

print(list(iterator))  # [10, 20, 30]
print(list(iterator))  # []
print(list(iter(numbers)))  # [10, 20, 30]
```

Для списка можно создавать независимые итераторы: каждый хранит своё состояние. Вызов iter() у самого итератора возвращает его самого.

```python
first = iter(numbers)
second = iter(numbers)

print(next(first))  # 10
print(next(first))  # 20
print(next(second))  # 10
print(iter(first) is first)  # True
```

## 4. Как работает цикл for

Цикл for получает итератор и запрашивает элементы до StopIteration. Упрощённая реализация:

```python
iterator = iter(numbers)

while True:
    try:
        number = next(iterator)
    except StopIteration:
        break
    print(number)
```

## 5. Протокол итерации

| Магический метод | Назначение |
|---|---|
| __iter__() | Возвращает итератор |
| __next__() | Возвращает очередное значение или возбуждает StopIteration |

Итератор реализует оба метода, причём __iter__() возвращает self. Итерируемые коллекции обычно создают новый итератор при вызове __iter__(). Python также поддерживает получение итератора через старый протокол последовательностей с __getitem__().

## 6. Собственный итератор

```python
class Counter:
    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration

        result = self.current
        self.current += 1
        return result


for number in Counter(5):
    print(number)
```

Метод __init__ задаёт начальное состояние, __next__ вычисляет очередное значение и обновляет состояние. Исчерпанный итератор продолжает возбуждать StopIteration.

## 7. Итераторы и память

Итератор может вычислять значения по запросу, поэтому предварительное хранение всех результатов необязательно. Counter хранит только текущее число и границу; дополнительная память не зависит от числа выдаваемых элементов.

Итератор существующего списка сохраняет доступ к нему, поэтому память самого списка остаётся занятой. Обычный итератор предоставляет последовательный доступ; индексирование и длина протоколом не предусмотрены.

Для последовательной обработки списка можно хранить индекс текущего элемента. При извлечении элемента по индексу и его обработке за O(1) полный обход занимает O(n) времени и O(1) дополнительной памяти.

## 8. Применение в аналитике

Файловый объект позволяет последовательно читать строки:

```python
with open("sales.csv", encoding="utf-8") as file:
    for line in file:
        print(line)
```

Модуль csv возвращает итераторы строк или словарей. Если данные нужны для сортировки или нескольких проходов, их можно материализовать:

```python
import csv

with open("sales.csv", encoding="utf-8", newline="") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["revenue"] = int(row["price"]) * int(row["quantity"])

data.sort(key=lambda row: row["revenue"], reverse=True)
```

Последовательная обработка полезна для больших файлов и вычисления агрегатов без хранения всех промежуточных результатов.
