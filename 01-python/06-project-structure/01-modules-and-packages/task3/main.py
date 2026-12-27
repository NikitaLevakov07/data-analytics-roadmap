# Задание 3. Создать пакет analytics: удалить неположительные продажи,
# вычислить сумму, среднее (сумма / количество), количество записей.
from analytics import generate_report

sales = [1000, -500, 3000, 0, 2500, 4000, -100]

print(generate_report(sales))
