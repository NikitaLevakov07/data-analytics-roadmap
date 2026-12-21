# 1. Чтение и запись файла.
# Записать пользователей в users.txt по одному на строку, добавить Dmitry,
# прочитать список без переносов строк и вывести его длину.

from pathlib import Path

users = ["Nikita", "Ivan", "Maria", "Alex"]

file = open("users.txt", "w", encoding="utf-8")
for line in users:
    file.write(line + "\n")
file.close()

file = open("users.txt", "a", encoding="utf-8")
file.write("Dmitry\n")
file.close()

file = open("users.txt", "r", encoding="utf-8")
data = file.readlines()
result = [line.strip() for line in data]
file.close()

print(result)
print(len(result))


# 2. Анализ продаж.
# Записать суммы заказов в sales.txt. Прочитать файл и рассчитать выручку,
# количество заказов, средний, максимальный и минимальный чек,
# количество заказов выше среднего. Сохранить метрики в report.txt.

sales = [1200, 3500, 800, 2400, 5100, 1500]

file = open("sales.txt", "w", encoding="utf-8")
for sale in sales:
    file.write(str(sale) + "\n")
file.close()

file = open("sales.txt", "r", encoding="utf-8")
data_read = file.readlines()
data = [int(line.strip()) for line in data_read]
file.close()

revenue = sum(data)
quantity = len(data)
average = revenue / quantity
max_bill = max(data)
min_bill = min(data)
above_average = len([i for i in data if i > average])

file1 = open("report.txt", "w", encoding="utf-8")
file1.write(f"Revenue: {revenue}\n")
file1.write(f"Orders: {quantity}\n")
file1.write(f"AOV: {average:.2f}\n")
file1.write(f"Max order: {max_bill}\n")
file1.write(f"Min order: {min_bill}\n")
file1.write(f"Above average: {above_average}\n")
file1.close()


# 3. Файловый указатель.
# Создать numbers.txt с содержимым 1234567890. Открыть для чтения один раз:
# вывести начальную позицию, прочитать 4 символа, вывести позицию,
# прочитать 3 символа, перейти на позицию 2 и прочитать 4 символа.
# Вернуться в начало, прочитать файл полностью и повторить чтение через repr().

file = open("numbers.txt", "w", encoding="utf-8")
file.write("1234567890")
file.close()

file = open("numbers.txt", "r", encoding="utf-8")
print(file.tell())
print(file.read(4))
print(file.tell())
print(file.read(3))
file.seek(2)
print(file.read(4))
file.seek(0)
print(file.read())
print(repr(file.read()))
file.close()


# 4. Работа с pathlib.
# Создать analytics/data с файлами sales.txt, users.txt, events.txt
# и analytics/reports с report.txt. Заполнить их текстом.
# Вывести абсолютный путь analytics, проверить существование sales.txt,
# вывести имена файлов data без расширений. Рекурсивно найти все TXT-файлы
# в analytics и вывести их количество.

Path("analytics/data").mkdir(exist_ok=True, parents=True)
Path("analytics/reports").mkdir(exist_ok=True)

Path("analytics/data/sales.txt").write_text("It's sales file", encoding="utf-8")
Path("analytics/data/users.txt").write_text("It's users file", encoding="utf-8")
Path("analytics/data/events.txt").write_text("It's events file", encoding="utf-8")
Path("analytics/reports/report.txt").write_text("It's report file", encoding="utf-8")

print(Path("analytics").resolve())
print(Path("analytics/data/sales.txt").is_file())

folder = Path("analytics")
path = folder / "data"
for file in path.iterdir():
    if file.is_file():
        print(file.stem)

files = []
for file in folder.rglob("*.txt"):
    if file.is_file():
        files.append(file.name)
print(files)
print(len(files))


# 5. Аналитический отчёт по нескольким файлам.
# Создать sales_project/data и sales_project/reports. Записать продажи
# каждого дня в отдельный TXT-файл. Найти входные файлы автоматически,
# прочитать данные и рассчитать выручку, количество заказов и средний чек
# за каждый день и за весь период. Определить день с максимальной выручкой.
# Сохранить результаты в sales_project/reports/summary.txt.
# Все метрики вычисляются по данным, прочитанным из файлов.

daily_sales = {
    "monday": [1000, 2500, 3000],
    "tuesday": [1500, 4000, 2000],
    "wednesday": [500, 3500, 6000]
}

root = Path("sales_project")

for folder in ["data", "reports"]:
    (root / folder).mkdir(exist_ok=True, parents=True)

for day, sales in daily_sales.items():
    path = root / "data" / f"{day}.txt"
    text = "\n".join([str(sale) for sale in sales])
    path.write_text(text, encoding="utf-8")

full_revenue = 0
full_quantity = 0
max_revenue = 0
day_of_max_revenue = ""
report = ""

for file in sorted((root / "data").glob("*.txt")):
    day = file.stem
    text = file.read_text(encoding="utf-8")
    sales = [int(sale) for sale in text.splitlines()]

    revenue = sum(sales)
    quantity = len(sales)
    aov = revenue / quantity

    full_revenue += revenue
    full_quantity += quantity

    if revenue > max_revenue:
        max_revenue = revenue
        day_of_max_revenue = day

    report += f"{day.capitalize()}:\nRevenue: {revenue}\nOrders: {quantity}\nAOV: {aov:.2f}\n\n"

report += (
    f"Total:\nRevenue: {full_revenue}\nOrders: {full_quantity}\n"
    f"AOV: {full_revenue / full_quantity:.2f}\n"
)
report += f"Best day: {day_of_max_revenue}\n"
(root / "reports" / "summary.txt").write_text(report, encoding="utf-8")
