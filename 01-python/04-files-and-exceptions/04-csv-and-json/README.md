# Работа с CSV и JSON

[← Файлы и исключения](../README.md)

## Изученные темы

- Чтение и запись CSV через csv.reader и csv.writer.
- csv.DictReader и csv.DictWriter.
- Сериализация и десериализация JSON: dump(), load(), dumps(), loads().
- Настройки разделителей и кодировок, обработка некорректных данных.
- Практика преобразования данных между форматами.

## Практика

- [Практика](practice.py)

Статус: изучено, выполнены десять практических задач.

Для запуска `practice.py` используется папка `csv_json_data`, которая создаётся автоматически вместе с учебными файлами.

---

## Теория

CSV и JSON — текстовые форматы обмена данными. Для работы с ними в стандартной библиотеке Python есть модули `csv` и `json`.

### 1. CSV (Comma-Separated Values)

CSV хранит табличные данные: каждая запись содержит поля с заданным разделителем. По умолчанию разделитель — запятая. Первая запись часто содержит заголовки.

```csv
product,price,quantity
Laptop,80000,2
Mouse,1500,10
```

Разделителем также может быть точка с запятой или табуляция. Поле с разделителем или переносом строки можно заключить в двойные кавычки; кавычка внутри такого поля удваивается.

#### Открытие файла

```python
import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
```

- `encoding="utf-8"` задаёт кодировку.
- `newline=""` передаёт обработку переносов строк модулю csv. При записи это также предотвращает лишние пустые строки на Windows.
- `delimiter=";"` задаёт разделитель.
- `skipinitialspace=True` позволяет пропустить пробелы сразу после разделителя.

Функция `open()` возвращает файловый объект. Функции `csv.reader()` и `csv.writer()` работают с этим объектом и разбирают или формируют записи согласно правилам CSV.

### 2. Чтение: csv.reader

`csv.reader(file)` возвращает итератор, выдающий по одному списку полей. По умолчанию поля имеют тип `str`.

```python
with open("sales.csv", encoding="utf-8", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)

    for row in reader:
        product = row[0]
        price = int(row[1])
        quantity = int(row[2])
        print(product, price * quantity)
```

`next(reader)` получает следующую запись, поэтому его можно использовать для чтения заголовка. `list(reader)` сохраняет оставшиеся записи в список для повторного обхода или сортировки. После полного обхода итератор исчерпан.

### 3. Запись: csv.writer

```python
products = [
    ["Laptop", 80000, 2],
    ["Mouse", 1500, 10]
]

with open("sales.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["product", "price", "quantity"])
    writer.writerows(products)
```

- `writerow(row)` записывает одну строку.
- `writerows(rows)` записывает последовательность строк.
- Режим `w` создаёт файл или очищает существующий; `a` позволяет дополнять файл.

### 4. Чтение: csv.DictReader

При наличии заголовков удобно обращаться к полям по имени. `DictReader` по умолчанию берёт имена полей из первой записи и выдаёт словарь для каждой последующей записи.

```python
with open("sales.csv", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["product"], int(row["price"]))
```

Для файла с другим разделителем:

```python
reader = csv.DictReader(file, delimiter=";", skipinitialspace=True)
```

### 5. Запись: csv.DictWriter

```python
rows = [
    {"product": "Laptop", "price": 80000, "quantity": 2},
    {"product": "Mouse", "price": 1500, "quantity": 10}
]

with open("sales.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["product", "price", "quantity"])
    writer.writeheader()
    writer.writerows(rows)
```

- `fieldnames` определяет имена и порядок столбцов.
- `writeheader()` записывает заголовки.
- `writerow(dictionary)` записывает один словарь.
- `writerows(rows)` принимает последовательность словарей.

### 6. Обработка табличных данных

Типичный порядок обработки: чтение, преобразование типов, проверка, вычисление новых полей, сортировка и запись.

```python
with open("sales.csv", encoding="utf-8", newline="") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["revenue"] = int(row["price"]) * int(row["quantity"])

data.sort(key=lambda row: row["revenue"], reverse=True)
```

Для группировки можно использовать словарь, где ключ — значение группы, а значение — накопленный результат.

```python
cities = {}
for customer in customers:
    city = customer["city"]
    cities[city] = cities.get(city, 0) + 1
```

При преобразовании некорректного числа возникает `ValueError`; при отсутствующем значении, переданном в `int()`, возможен `TypeError`. Обрабатываются ожидаемые исключения согласно требованиям задачи.

### 7. JSON (JavaScript Object Notation)

JSON — текстовый формат представления структурированных данных. Поддерживает вложенные объекты и массивы. Часто используется в API, конфигурациях и при обмене данными.

```json
{
    "id": 1,
    "name": "Иван",
    "active": true,
    "orders": [
        {"product": "Mouse", "quantity": 2}
    ]
}
```

#### Соответствие типов

| JSON | Python |
|---|---|
| object | dict |
| array | list |
| string | str |
| number | int, float |
| true, false | True, False |
| null | None |

При сериализации Python также преобразует кортежи в массивы JSON. Массив может содержать значения разных типов. Корневым значением документа может быть объект, массив, строка, число, логическое значение или null.

Объекты заключаются в фигурные скобки, массивы — в квадратные. Ключи объектов являются строками в двойных кавычках. Строковые значения также заключаются в двойные кавычки. Поля и элементы разделяются запятыми. Пробелы и переносы строк между элементами служат форматированию.

### 8. Сериализация и десериализация

- Сериализация: преобразование структуры Python в текст JSON.
- Десериализация: преобразование текста JSON в соответствующий объект Python.

| Функция | Назначение |
|---|---|
| json.dump(obj, file) | Записать объект в файл |
| json.load(file) | Прочитать объект из файла |
| json.dumps(obj) | Получить JSON-строку |
| json.loads(text) | Преобразовать JSON-строку в объект |

Буква s в dumps и loads обозначает строку (string). Строка может содержать много строк текста.

### 9. Работа с файлами JSON

```python
import json

users = [{"id": 1, "name": "Иван", "active": True}]

with open("users.json", "w", encoding="utf-8") as file:
    json.dump(users, file, indent=4, ensure_ascii=False)

with open("users.json", encoding="utf-8") as file:
    users = json.load(file)
```

- `indent=4` форматирует JSON с отступами в четыре пробела.
- `ensure_ascii=False` сохраняет не-ASCII символы в читаемом виде.
- `encoding="utf-8"` определяет кодировку файла.

### 10. Работа с JSON-строками

```python
response = '{"product": "Laptop", "price": 80000, "quantity": 3}'
data = json.loads(response)

data["revenue"] = data["price"] * data["quantity"]

text = json.dumps(data, ensure_ascii=False)
print(type(text))  # str
```

### 11. Вложенные структуры

Каждый заказ может содержать собственный список товаров. Стоимость заказа вычисляется во внутреннем цикле, общая выручка накапливается во внешнем.

```python
revenue = 0

for order in orders:
    total = 0
    for product in order["products"]:
        total += product["price"] * product["quantity"]

    order["total"] = total
    revenue += total
```

### 12. Обработка исключений

```python
try:
    with open("data.json", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError:
    print("Файл не найден")
except json.JSONDecodeError as e:
    print(f"Некорректный JSON: {e}")
```

`JSONDecodeError` возникает при синтаксически некорректном или пустом JSON-документе. Дополнительная проверка структуры и типов данных выполняется логикой программы. При сериализации неподдерживаемого объекта возможен `TypeError`.

### 13. Преобразование CSV в JSON

```python
import csv
import json

products = []

with open("sales.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        try:
            row["price"] = int(row["price"])
            row["quantity"] = int(row["quantity"])
            row["revenue"] = row["price"] * row["quantity"]
            products.append(row)
        except (ValueError, TypeError):
            continue

with open("products.json", "w", encoding="utf-8") as file:
    json.dump(products, file, indent=4, ensure_ascii=False)
```

### 14. Выбор формата

| CSV | JSON |
|---|---|
| Табличные данные | Структурированные и вложенные данные |
| Поля обычно читаются как строки | Поддерживает собственные типы значений |
| Выгрузки из таблиц, базы данных | API, конфигурации, обмен структурированными данными |

Оба формата подходят для аналитики и обмена данными. CSV удобен для прямоугольных таблиц, JSON — для списков объектов и иерархических структур.
