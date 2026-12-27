# Задание 4. Загрузить CSV, очистить записи, вычислить выручку (цена *
# количество), число проданных единиц и товар с максимальной выручкой.
# Использовать пакет, относительные импорты и контекстный менеджер.
from pathlib import Path
from analytics import generate_report

if __name__ == "__main__":
    path = Path(__file__).resolve().parent / "data" / "sales.csv"
    print(generate_report(path))
