# Работа с файлами и путями

[← Файлы и исключения](../README.md)

## Что изучаем

- Текстовые и бинарные файлы, кодировки.
- open(), режимы r, w, a, x, b и +.
- read(), readline(), readlines(), write(), writelines().
- Позиция в файле: seek(), tell(); закрытие файла.
- pathlib.Path: пути, существование файлов, обход каталогов.

## Практика

- [Практика](practice.py)

Статус: изучено. Теория разобрана, выполнены и проверены пять практических задач.

---

## Теория

### 1. Файлы и кодировки

Файлы сохраняют данные между запусками программы. На диске данные представлены байтами. В текстовом режиме Python декодирует байты в строки (str), в бинарном работает с bytes. TXT, CSV и JSON обычно обрабатываются как текст, изображения, архивы и PDF — как бинарные данные.

Кодировка определяет соответствие символов и байтов. Например, в UTF-8 символ A представлен байтом 41 (hex), Я — D0 AF, П — D0 9F. При чтении необходимо использовать кодировку исходного файла.

### 2. Открытие и закрытие

```python
file = open("data.txt", "r", encoding="utf-8")
text = file.read()
file.close()
```

open() принимает путь, режим и (для текста) кодировку, возвращает файловый объект. Через него Python взаимодействует с файловой системой ОС. close() освобождает ресурсы и сбрасывает буфер записи.

### 3. Режимы открытия

| Режим | Назначение | Существующий файл | Отсутствующий файл |
|---|---|---|---|
| r | Чтение | Открывается | FileNotFoundError |
| w | Запись | Очищается | Создаётся |
| a | Добавление | Запись в конец | Создаётся |
| x | Создание и запись | FileExistsError | Создаётся |
| r+ | Чтение и запись | Сохраняется | FileNotFoundError |
| w+ | Чтение и запись | Очищается | Создаётся |
| a+ | Чтение и добавление | Сохраняется, запись в конец | Создаётся |
| x+ | Создание, чтение и запись | FileExistsError | Создаётся |

Модификатор t — текстовый режим по умолчанию, b — бинарный. Параметр encoding применяется только в текстовом режиме. В a+ для чтения с начала используется seek(0).

```python
file = open("photo.png", "rb")
data = file.read()
file.close()
```

### 4. Чтение

Пусть sales.txt содержит четыре строки (последняя без переноса):

```text
1000
2500
1500
3000
```

- read() читает всё оставшееся содержимое. read(n) читает до n символов в текстовом режиме или байтов в бинарном.
- readline() читает одну строку, включая перенос, если он присутствует.
- readlines() возвращает список оставшихся строк.
- Цикл for позволяет обрабатывать строки последовательно, экономя память.

```python
file = open("sales.txt", "r", encoding="utf-8")
print(repr(file.read()))
file.close()
# '1000\n2500\n1500\n3000'

file = open("sales.txt", "r", encoding="utf-8")
print(file.readline())
print(file.readline())
file.close()

file = open("sales.txt", "r", encoding="utf-8")
data = file.readlines()
file.close()
sales = [int(x.strip()) for x in data]
print(sales)  # [1000, 2500, 1500, 3000]
print(sum(sales))  # 8000
```

Построчная обработка:

```python
file = open("sales.txt", "r", encoding="utf-8")
revenue = 0
for line in file:
    revenue += int(line.strip())
file.close()
print(revenue)  # 8000
```

Файловый объект является итератором. read() и readlines() загружают оставшиеся данные в память; readline() и цикл for подходят для последовательной обработки больших файлов.

### 5. Запись

write() записывает строку и возвращает количество записанных символов (в бинарном режиме — байтов). Переносы строк задаются явно. Числа преобразуются в строки, например через f-строки.

```python
file = open("report.txt", "w", encoding="utf-8")
revenue = 8000
file.write(f"Revenue: {revenue}\n")
file.write("Orders: 4\n")
file.write("Average order: 2000\n")
file.close()
```

writelines() принимает итерируемый объект со строками и записывает их последовательно, без автоматического добавления разделителей.

```python
file = open("report.txt", "w", encoding="utf-8")
file.writelines([
    "Revenue: 8000\n",
    "Orders: 4\n",
    "Average order: 2000\n"
])
file.close()

file = open("report.txt", "a", encoding="utf-8")
file.write("New orders: 10\n")
file.close()
```

### 6. Позиция в файле: seek() и tell()

При чтении и записи текущая позиция перемещается. tell() возвращает позицию: в бинарном режиме это смещение в байтах, в текстовом — специальное значение для восстановления позиции.

seek(0) возвращает позицию в начало. seek(file.tell()) позволяет восстановить ранее сохранённую позицию, если передать сохранённое значение. В текстовом режиме произвольные смещения ограничены.

```python
file = open("sales.txt", "r", encoding="utf-8")
print(file.tell())  # 0
print(file.read(3))  # 100
print(file.tell())  # 3 для данного ASCII-текста
file.seek(0)
text1 = file.read()
text2 = file.read()  # ''
file.seek(0)
text3 = file.read()  # совпадает с text1
file.close()
```

### 7. Абсолютные и относительные пути

Абсолютный путь задаёт полное расположение файла, например C:/Users/User/project/data.txt в Windows. Относительный путь определяется текущей рабочей директорией процесса, которая может отличаться от каталога скрипта.

```text
analytics_project/
├── data/
│   └── sales.txt
├── reports/
│   └── report.txt
└── main.py
```

При рабочей директории analytics_project путь data/sales.txt указывает на исходный файл. Точка обозначает текущую директорию, две точки — родительскую.

### 8. pathlib

pathlib — стандартный модуль для объектно-ориентированной работы с путями.

```python
from pathlib import Path

path = Path("data/sales.txt")
print(path.name)    # sales.txt
print(path.stem)    # sales
print(path.suffix)  # .txt
print(path.parent)  # data

print(path.exists())
print(path.is_file())
print(path.is_dir())
```

| Атрибут или метод | Назначение |
|---|---|
| name | Последний компонент пути |
| stem | Имя без последнего расширения |
| suffix | Последнее расширение |
| parent | Родительский путь |
| exists() | Проверка существования |
| is_file() | Проверка обычного файла |
| is_dir() | Проверка директории |
| cwd() | Текущая рабочая директория (метод класса Path) |
| resolve() | Абсолютный путь с разрешением символических ссылок |

Объединение путей через перегруженный оператор / (__truediv__):

```python
folder = Path("data")
path = folder / "sales.txt"
print(Path.cwd())
print(path.resolve())
```

Создание директорий:

```python
Path("reports").mkdir(exist_ok=True)
Path("reports/2026/december").mkdir(parents=True, exist_ok=True)
```

parents=True создаёт отсутствующие родительские директории. exist_ok=True разрешает существующую директорию.

Обход и поиск:

```python
folder = Path("data")
for path in folder.iterdir():
    print(path.name)

for path in folder.glob("*.csv"):
    print(path.name)

for path in folder.rglob("*.csv"):
    print(path.name)
```

iterdir() перебирает непосредственное содержимое директории, glob() ищет по шаблону, rglob() ищет рекурсивно. Это удобно для обработки множества файлов с ежедневными продажами.

Чтение и запись через Path:

```python
text = Path("data.txt").read_text(encoding="utf-8")
Path("report.txt").write_text("Revenue: 8000", encoding="utf-8")
```

read_text() и write_text() самостоятельно открывают и закрывают файл. write_text() перезаписывает содержимое. Для бинарных данных существуют read_bytes() и write_bytes().

### 9. Пример для аналитики

Чтение сумм заказов, расчёт выручки, количества заказов и среднего чека, сохранение отчёта. Предполагается существующий файл с корректными числами и хотя бы одним заказом.

```python
from pathlib import Path

path = Path("data/sales.txt")
file = open(path, "r", encoding="utf-8")
sales = []
for line in file:
    sales.append(float(line.strip()))
file.close()

revenue = sum(sales)
orders = len(sales)
average = revenue / orders

folder = Path("reports")
folder.mkdir(exist_ok=True)

file = open(folder / "report.txt", "w", encoding="utf-8")
file.write(f"Revenue: {revenue}\n")
file.write(f"Orders: {orders}\n")
file.write(f"AOV: {average:.2f}\n")
file.close()
```

### 10. Основные инструменты

| Инструмент | Назначение |
|---|---|
| open(), close() | Открытие и закрытие |
| read(), readline(), readlines() | Чтение |
| write(), writelines() | Запись |
| seek(), tell() | Управление позицией |
| Path(), cwd(), resolve() | Работа с путями |
| exists(), is_file(), is_dir() | Проверки |
| mkdir() | Создание директорий |
| iterdir(), glob(), rglob() | Обход и поиск |
| read_text(), write_text() | Чтение и запись текста |

Контекстные менеджеры, исключения, CSV и JSON рассматриваются в отдельных топиках.
