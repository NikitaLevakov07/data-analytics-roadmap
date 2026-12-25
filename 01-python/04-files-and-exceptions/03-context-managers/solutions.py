# Контекстные менеджеры
from pathlib import Path
from contextlib import contextmanager


# Задание 1. Открыть два файла в одном with, прочитать продажи,
# пропустить некорректные строки, записать выручку, количество
# заказов и средний чек. Проверить, что оба файла закрыты.

root = Path(__file__).resolve().parent / "context_managers_data"
root.mkdir(exist_ok=True)
(root / "sales.txt").write_text("1000\n2500\nerror\n700\n1300\n", encoding="utf-8")

with open(root / "sales.txt", "r", encoding="utf-8") as sales, \
     open(root / "report.txt", "w", encoding="utf-8") as report:

    data = []
    for line in sales:
        try:
            data.append(int(line))
        except ValueError:
            continue

    report.write(f"Revenue: {sum(data)}\n")
    report.write(f"Orders: {len(data)}\n")

    if data:
        report.write(f"AOV: {sum(data) / len(data):.2f}\n")
    else:
        report.write("AOV: N/A\n")

print(report.closed)
print(sales.closed)


# Задание 2. Создать OperationManager с названием операции.
# __enter__ выводит начало и возвращает self.
# __exit__ сообщает об успехе или ошибке, подавляет ValueError,
# оставляет остальные исключения для дальнейшего распространения.

class OperationManager:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(f"Начало операции: {self.name}")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is None:
            print("Операция успешно завершена")
            return False

        print(f"Ошибка: {exc_value}")
        return isinstance(exc_value, ValueError)


with OperationManager("Обработка данных"):
    print(int("1000"))

with OperationManager("Проверка данных"):
    print(int("error"))

try:
    with OperationManager("Проверка типа"):
        int(None)
except TypeError:
    print("TypeError обработан снаружи")

print("Программа завершена")


# Задание 3. Создать managed_file через @contextmanager.
# Открыть файл, вывести сообщение, передать объект через yield,
# гарантированно закрыть файл и сообщить об этом в finally.
# Проверить обычный выход и выход при исключении.

@contextmanager
def managed_file(path, mode):
    file = open(path, mode, encoding="utf-8")
    print("Файл успешно открыт!")

    try:
        yield file
    finally:
        file.close()
        print("Файл успешно закрыт!")


with managed_file(root / "test.txt", "w") as file:
    file.write("Python is awesome")

print(file.closed)

try:
    with managed_file(root / "test.txt", "r") as file:
        raise ValueError("Проверка исключения")
except ValueError as e:
    print(e)

print(file.closed)
