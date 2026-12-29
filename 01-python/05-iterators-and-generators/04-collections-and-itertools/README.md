# collections и itertools

[← Итераторы и генераторы](../README.md)

## Изученные темы

- Counter, defaultdict, deque.
- chain, islice, groupby, accumulate, product, permutations, combinations, combinations_with_replacement, zip_longest.
- работа с последовательностями без лишних промежуточных коллекций.

## Практика

- [Практика](practice.py)

Статус: изучено, выполнены восемь практических задач.

---

## Теория

Оба модуля входят в стандартную библиотеку Python. collections предоставляет дополнительные структуры данных, itertools — инструменты последовательного обхода и вычислений над итерируемыми объектами.

### 1. Counter

Counter — подкласс dict для подсчёта частот хешируемых элементов.

```python
from collections import Counter

cities = ["Moscow", "Kazan", "Moscow", "Samara", "Kazan"]
counts = Counter(cities)
print(dict(counts))  # {'Moscow': 2, 'Kazan': 2, 'Samara': 1}
print(counts["London"])  # 0
```

| Инструмент | Назначение |
|---|---|
| Counter(data) | Подсчитать частоты |
| counter[key] | Получить частоту; для отсутствующего ключа — 0 |
| most_common(n) | Получить n наиболее частых элементов в виде списка пар |
| total() | Сумма всех частот (Python 3.10+) |
| update(data) | Добавить частоты |
| subtract(data) | Вычесть частоты |

При равной частоте most_common сохраняет порядок первого появления. Метод get() работает как у dict, поэтому для отсутствующего ключа возвращает None или переданное значение по умолчанию. Частоты могут быть нулевыми и отрицательными.

### 2. defaultdict

defaultdict — подкласс dict с фабрикой значения по умолчанию. При обращении через квадратные скобки к отсутствующему ключу вызывается фабрика без аргументов, полученное значение сохраняется в словаре.

```python
from collections import defaultdict

groups = defaultdict(list)
groups["Moscow"].append(5000)
groups["Moscow"].append(7000)
groups["Kazan"].append(3000)
```

| Фабрика | Начальное значение |
|---|---|
| int | 0 |
| float | 0.0 |
| list | [] |
| set | set() |
| str | "" |
| lambda: 100 | 100 |

Для каждого нового ключа фабрика вызывается отдельно. Метод get() не вызывает фабрику.

Группировка с агрегацией:

```python
sales = [
    {"city": "Moscow", "revenue": 5000},
    {"city": "Kazan", "revenue": 3000},
    {"city": "Moscow", "revenue": 7000}
]
summary = defaultdict(int)

for sale in sales:
    summary[sale["city"]] += sale["revenue"]

print(dict(summary))  # {'Moscow': 12000, 'Kazan': 3000}
```

### 3. deque

deque — двусторонняя очередь с эффективным добавлением и удалением элементов с обоих концов.

```python
from collections import deque

queue = deque([10, 20, 30])
queue.append(40)
queue.appendleft(5)
queue.pop()      # 40
queue.popleft()  # 5
```

| Метод | Назначение |
|---|---|
| append(x) | Добавить справа |
| appendleft(x) | Добавить слева |
| pop() | Удалить и вернуть справа |
| popleft() | Удалить и вернуть слева |
| extend(data) | Добавить элементы справа |
| extendleft(data) | Добавить элементы по одному слева (порядок обращается) |
| rotate(n) | Циклический сдвиг вправо при n > 0, влево при n < 0 |

Удаление из пустой очереди вызывает IndexError.

| Операция | list | deque |
|---|---|---|
| Добавление справа | O(1) амортизированно | O(1) |
| Добавление слева | O(n) | O(1) |
| Удаление слева | O(n) | O(1) |
| Удаление справа | O(1) амортизированно | O(1) |
| Индексирование | O(1) | O(n) в худшем случае |

#### Ограничение размера и скользящее среднее

При append в заполненный deque(maxlen=k) автоматически удаляется элемент с противоположного конца.

```python
revenues = [1000, 2000, 3000, 4000, 5000, 6000]
window = deque(maxlen=3)

for value in revenues:
    window.append(value)
    if len(window) == 3:
        print(sum(window) / len(window))
```

Результат: 2000.0, 3000.0, 4000.0, 5000.0. Для окна переменного размера k можно поддерживать сумму окна отдельно, чтобы избежать повторного суммирования.

### 4. chain

chain(*iterables) последовательно выдаёт элементы нескольких итерируемых объектов, не создавая общий список. Источники могут иметь разные типы.

```python
from itertools import chain

print(list(chain([1, 2], (3, 4), "AB")))
# [1, 2, 3, 4, 'A', 'B']

print(list(chain.from_iterable([[1, 2], [3, 4]])))
# [1, 2, 3, 4]
```

chain.from_iterable(iterable) принимает один итерируемый объект, содержащий другие итерируемые объекты, и раскрывает один уровень вложенности.

### 5. islice

islice позволяет получить часть последовательности при обходе без индексирования исходного итератора.

```python
from itertools import islice

gen = (x ** 2 for x in range(10))
print(list(islice(gen, 3)))  # [0, 1, 4]
print(list(islice(range(10), 2, 8, 2)))  # [2, 4, 6]
```

Формы: islice(iterable, stop) и islice(iterable, start, stop, step).
Границы неотрицательные, шаг положительный; stop=None разрешает обход до конца. Пропущенные элементы исходного итератора также потребляются.

Совместное использование:

```python
sales = chain([1000, -500, 3000], [0, 2500, 1500])
valid = filter(lambda x: x > 0, sales)
print(sum(islice(valid, 4)))  # 8000
```

### 6. groupby

groupby(iterable, key=None) группирует соседние элементы с одинаковым ключом, возвращая пары (ключ, итератор группы).

```python
from itertools import groupby

for key, group in groupby([1, 1, 2, 1]):
    print(key, list(group))
# 1 [1, 1]
# 2 [2]
# 1 [1]
```

Для объединения всех записей с одинаковой категорией обычно предварительно сортируют данные по тому же ключу.

```python
sales = sorted(sales, key=lambda x: x["city"])

for city, group in groupby(sales, key=lambda x: x["city"]):
    values = [sale["revenue"] for sale in group]
    print(city, len(values), sum(values), sum(values) / len(values))
```

Группы используют общий исходный итератор. Каждую группу надо обработать или сохранить до перехода к следующей.

### 7. accumulate

accumulate(iterable, func=operator.add, *, initial=None) выдаёт накопительные результаты. По умолчанию используется сложение.

```python
from itertools import accumulate

print(list(accumulate([10, 20, 30])))  # [10, 30, 60]
print(list(accumulate([3, 1, 5, 2, 8], max)))  # [3, 3, 5, 5, 8]
print(list(accumulate([10, 20, 30], initial=0)))  # [0, 10, 30, 60]
print(list(accumulate(["a", "b", "c"])))  # ['a', 'ab', 'abc']
```

Функция получает предыдущий накопленный результат и очередной элемент. initial задаёт начальное значение и добавляет его в последовательность результатов.

Накопительные значения можно обходить параллельно с исходными данными:

```python
days = ["Mon", "Tue", "Wed"]
revenues = [1000, 2000, 3000]

for day, daily, total in zip(days, revenues, accumulate(revenues)):
    print(day, daily, total)
```

### 8. product

product(*iterables, repeat=1) возвращает итератор кортежей декартова произведения. Для конечных источников размеров n и m результат содержит n * m вариантов.

```python
from itertools import product

print(list(product(["Red", "Blue"], ["S", "M"])))
# [('Red', 'S'), ('Red', 'M'), ('Blue', 'S'), ('Blue', 'M')]

print(list(product([0, 1], repeat=2)))
# [(0, 0), (0, 1), (1, 0), (1, 1)]
```

repeat задаёт число повторений набора входных коллекций. Например, product("ABC", repeat=2) перечисляет размещения с повторениями.

### 9. permutations

permutations(iterable, r=None) возвращает упорядоченные выборки длины r без повторного использования одной позиции исходной коллекции. По умолчанию r равно числу элементов.

```python
from itertools import permutations

print(list(permutations("ABC", 2)))
# [('A', 'B'), ('A', 'C'), ('B', 'A'), ('B', 'C'), ('C', 'A'), ('C', 'B')]
```

Количество полных перестановок: n!. Количество размещений длины r: n! / (n-r)! при 0 <= r <= n. При r > n результат пуст.

### 10. combinations и combinations_with_replacement

combinations(iterable, r) перечисляет сочетания длины r без повторного использования позиции; порядок выбора не образует новых вариантов. Количество: n! / (r! * (n-r)!).

```python
from itertools import combinations, combinations_with_replacement

print(list(combinations("ABC", 2)))
# [('A', 'B'), ('A', 'C'), ('B', 'C')]

print(list(combinations_with_replacement("ABC", 2)))
# [('A', 'A'), ('A', 'B'), ('A', 'C'), ('B', 'B'), ('B', 'C'), ('C', 'C')]
```

combinations_with_replacement допускает повторный выбор позиции. Для n > 0 число вариантов равно (n+r-1)! / (r! * (n-1)!).

| Инструмент | Порядок важен | Повтор позиции |
|---|---|---|
| permutations | Да | Нет |
| combinations | Нет | Нет |
| combinations_with_replacement | Нет | Да |
| product с repeat | Да | Да |

При одинаковых значениях на разных позициях возможны одинаковые выходные кортежи. Комбинаторные итераторы сохраняют входные элементы во внутренних наборах, но выдают выходные варианты по запросу; материализация всех вариантов может потребовать много памяти.

### 11. zip_longest

zip_longest(*iterables, fillvalue=None) продолжает совместный обход до исчерпания самого длинного источника. Отсутствующие элементы заменяются fillvalue.

```python
from itertools import zip_longest

names = ["Ivan", "Anna", "Petr"]
scores = [90, 85]
print(list(zip_longest(names, scores, fillvalue=0)))
# [('Ivan', 90), ('Anna', 85), ('Petr', 0)]
```

### 12. Шпаргалка

| Инструмент | Назначение |
|---|---|
| Counter | Частоты элементов |
| defaultdict | Автоматическое создание значений для ключей |
| deque | Двусторонняя очередь и скользящие окна |
| chain | Последовательное объединение источников |
| islice | Часть итератора |
| groupby | Группировка соседних элементов |
| accumulate | Накопительные вычисления |
| product | Декартово произведение |
| permutations | Перестановки и размещения |
| combinations | Сочетания |
| combinations_with_replacement | Сочетания с повторениями |
| zip_longest | Совместный обход до конца длиннейшего источника |
