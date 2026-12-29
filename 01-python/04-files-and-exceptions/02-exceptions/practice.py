# Исключения и обработка ошибок

from pathlib import Path


# Задание 1. Очистка данных о продажах.
# Преобразовать элементы списка в целые числа.
# Пропустить некорректные значения, перехватывая ValueError и TypeError.
# Вывести очищенный список, сумму продаж и количество ошибок.

sales = ["1200", "3500", "error", "800", None, "2400", "unknown", "5100"]
new_sales = []
errors = 0

for sale in sales:
    try:
        new_sales.append(int(sale))
    except (ValueError, TypeError):
        errors += 1

print(new_sales)
print("Revenue:", sum(new_sales))
print("Errors:", errors)


# Задание 2. Расчёт конверсии по дням.
# Для каждого дня вычислить buyers / visitors * 100.
# Отдельно обработать деление на ноль и отсутствие ключа.
# В else вывести конверсию, а в finally — сообщение об окончании обработки дня.

daily_data = [
    {"visitors": 1000, "buyers": 120},
    {"visitors": 0, "buyers": 0},
    {"visitors": 800},
    {"visitors": 500, "buyers": 75},
]

day_count = 1

for day in daily_data:
    try:
        conversion = day["buyers"] / day["visitors"] * 100
    except ZeroDivisionError:
        print(f"Day {day_count}: division by zero")
    except KeyError as e:
        print(f"Day {day_count}: missing key {e}")
    else:
        print(f"Day {day_count}: conversion = {conversion:.2f}%")
    finally:
        print(f"Day {day_count}: completed\n")
        day_count += 1


# Задание 3. Проверка аргументов с помощью raise.
# Реализовать calculate_aov(revenue, orders), возвращающую средний чек.
# Выручка — неотрицательное число, количество заказов — положительное целое.
# Логические значения не считаются допустимыми числами.
# Для неправильного типа выбросить TypeError, для значения — ValueError.
# Проверить функцию на нескольких наборах данных и обработать исключения.

def calculate_aov(revenue, orders):
    if isinstance(revenue, bool) or not isinstance(revenue, (int, float)):
        raise TypeError("Выручка должна быть числом!")
    if isinstance(orders, bool) or not isinstance(orders, int):
        raise TypeError("Количество заказов должно быть целым числом!")
    if revenue < 0:
        raise ValueError("Выручка не может быть отрицательной!")
    if orders <= 0:
        raise ValueError("Количество заказов должно быть положительным!")
    return revenue / orders


test_data = [
    (15000, 10),
    (10000, 0),
    (-5000, 5),
    ("10000", 5),
    (8000, 4),
    (5000, 2.5),
    (True, 5),
    (5000, True),
]

for revenue, orders in test_data:
    try:
        print(calculate_aov(revenue, orders))
    except TypeError as e:
        print("TypeError:", e)
    except ValueError as e:
        print("ValueError:", e)


# Задание 4. Собственные исключения.
# Создать базовый класс AnalyticsError и его наследников
# EmptyDatasetError и InvalidSaleError.
# Реализовать calculate_metrics(sales), которая возвращает словарь
# с выручкой, количеством заказов и средним чеком.
# Пустой список вызывает EmptyDatasetError, некорректная продажа
# (отрицательное или нечисловое значение, включая bool) — InvalidSaleError.
# Обработать исключения сначала по отдельности, затем через общий класс.

class AnalyticsError(Exception):
    pass


class EmptyDatasetError(AnalyticsError):
    pass


class InvalidSaleError(AnalyticsError):
    pass


def calculate_metrics(sales):
    if len(sales) == 0:
        raise EmptyDatasetError("Список не должен быть пустым!")

    revenue = 0
    for sale in sales:
        if isinstance(sale, bool) or not isinstance(sale, (int, float)) or sale < 0:
            raise InvalidSaleError(f"Некорректное значение продажи: {sale}")
        revenue += sale

    orders = len(sales)
    return {"revenue": revenue, "orders": orders, "aov": revenue / orders}


datasets = [
    [1000, 2000, 3000],
    [],
    [1000, -500, 2000],
    [1000, "error", 3000],
    [500, 1500],
    [0],
    [True],
]

for dataset in datasets:
    try:
        print(calculate_metrics(dataset))
    except EmptyDatasetError as e:
        print("EmptyDatasetError:", e)
    except InvalidSaleError as e:
        print("InvalidSaleError:", e)

for dataset in datasets:
    try:
        print(calculate_metrics(dataset))
    except AnalyticsError as e:
        print("AnalyticsError:", e)


# Задание 5. Генерация отчёта по файлам продаж.
# Создать тестовые файлы с продажами за понедельник, вторник и среду.
# В файле вторника есть некорректная строка, файл среды пустой,
# а файл четверга отсутствует.
# read_sales(path): прочитать целые числа, пропуская некорректные строки,
# и гарантированно закрыть файл через finally.
# calculate_file_metrics(sales): вычислить выручку, количество заказов
# и средний чек; при пустом списке выбросить EmptyDatasetError.
# generate_report(path): вызвать обе функции и вернуть рассчитанные показатели.
# Сформировать report.txt за все четыре дня, обрабатывая отсутствие файла
# и пустые данные отдельно. Средний чек вывести с двумя знаками после точки.
# Закрыть файл отчёта через finally.

root = Path("exceptions/sales_data")
root.mkdir(parents=True, exist_ok=True)

(root / "monday.txt").write_text("1000\n2500\n3000", encoding="utf-8")
(root / "tuesday.txt").write_text("1500\nerror\n4000\n2000", encoding="utf-8")
(root / "wednesday.txt").write_text("", encoding="utf-8")


def read_sales(path):
    file = open(path, "r", encoding="utf-8")
    data = []

    try:
        for line in file:
            try:
                data.append(int(line))
            except ValueError:
                continue
    finally:
        file.close()

    return data


def calculate_file_metrics(sales):
    if len(sales) == 0:
        raise EmptyDatasetError("Empty dataset")

    revenue = sum(sales)
    orders = len(sales)
    aov = revenue / orders

    return revenue, orders, aov


def generate_report(path):
    data = read_sales(path)
    return calculate_file_metrics(data)


days = ["monday", "tuesday", "wednesday", "thursday"]
report = open(root / "report.txt", "w", encoding="utf-8")

try:
    for day in days:
        path = root / f"{day}.txt"
        try:
            revenue, orders, aov = generate_report(path)
        except EmptyDatasetError as e:
            report.write(f"{day.capitalize()}:\nError: {e}\n\n")
        except FileNotFoundError:
            report.write(f"{day.capitalize()}:\nError: File not found\n\n")
        else:
            report.write(
                f"{day.capitalize()}:\n"
                f"Revenue: {revenue}\n"
                f"Orders: {orders}\n"
                f"AOV: {aov:.2f}\n\n"
            )
finally:
    report.close()
