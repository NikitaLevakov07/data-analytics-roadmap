# Задание 2. Реализовать среднее, медиану и размах; отделить демонстрацию
# от импорта с помощью __name__. Медиана — центр отсортированной выборки,
# для чётной длины — среднее двух центральных элементов; размах = max - min.
from sales_statistics import mean, median, data_range

data = [150, 300, 500, 700, 1000]

print(mean(data))
print(median(data))
print(data_range(data))
