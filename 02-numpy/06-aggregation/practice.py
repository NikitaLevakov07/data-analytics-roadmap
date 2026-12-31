import numpy as np


# 1. Описательная статистика: сумма, среднее, минимум, максимум, медиана, размах, дисперсия, стандартное отклонение и количество дней выше среднего.
revenue = np.array([1200, 1800, 900, 2500, 1600, 3000, 1100])

print(np.sum(revenue))
print(np.mean(revenue))
print(np.min(revenue), np.max(revenue))
print(np.median(revenue))
print(np.ptp(revenue))  # Добавлен пропущенный размах.
print(np.var(revenue), np.std(revenue))
print(revenue[revenue > np.mean(revenue)].size)

# Вывод:
# 12100
# 1728.5714285714287
# 900 3000
# 1600.0
# 2100
# 513469.38775510207 716.5677830848259
# 3

###########################################################################

# 2. Работа с осями: общая сумма, суммы по магазинам и дням, среднее по магазинам, максимумы по дням, keepdims.
sales = np.array([
    [120, 150, 130, 170],
    [200, 210, 190, 220],
    [80, 90, 100, 110]
])

print(np.sum(sales))
print(np.sum(sales, axis=1))
print(np.sum(sales, axis=0))
print(np.mean(sales, axis=1))
print(np.max(sales, axis=0))
print(np.sum(sales, axis=1, keepdims=True))

# Вывод:
# 1770
# [570 820 380]
# [400 450 420 500]
# [142.5 205.   95. ]
# [200 210 190 220]
# [[570]
#  [820]
#  [380]]

###########################################################################

# 3. Анализ товаров: выручка каждого товара и общая, ID максимума выручки и минимума количества, средняя и взвешенная цена.
product_ids = np.array([101, 102, 103, 104, 105])
prices = np.array([1500, 800, 2000, 500, 3000])
quantity = np.array([10, 25, 8, 40, 4])

# Исходный вариант пользователя (результат правильный):
# indiv_revenue = np.array([])
# for x, y in zip(prices, quantity):
#     indiv_revenue = np.append(indiv_revenue, x * y)

# Векторный вариант без цикла, согласно условию:
indiv_revenue = prices * quantity
print(indiv_revenue)

print(np.sum(indiv_revenue))
print(product_ids[np.argmax(indiv_revenue)])
print(product_ids[np.argmin(quantity)])
print(np.mean(prices))
print(np.average(prices, weights=quantity))

# Вывод:
# [15000 20000 16000 20000 12000]
# 83000
# 102
# 105
# 1560.0
# 954.0229885057471

###########################################################################

# 4. Пропущенные значения: их количество, число остальных элементов, статистики без NaN, замена средним и проверка нового среднего.
a = np.array([100, np.nan, 300, 500, np.nan, 200, 400])

print(a[np.isnan(a)].size)
print(a[~np.isnan(a)].size)
print(np.nansum(a), np.nanmean(a), np.nanmedian(a), np.nanmin(a), np.nanmax(a))
print(np.nanstd(a))
a[np.isnan(a)] = np.nanmean(a)
print(a)
print(np.mean(a))  # Добавлена проверка среднего после замены.

# Вывод:
# 2
# 5
# 1500.0 300.0 300.0 100.0 500.0
# 141.4213562373095
# [100. 300. 300. 500. 300. 200. 400.]
# 300.0

###########################################################################

# 5. Квантили 0.25, 0.5, 0.75; процентили, IQR, заказы выше третьего квартиля и их количество.
orders = np.array([300, 500, 800, 1000, 1200, 1500, 2000, 2500, 5000])

print(np.quantile(orders, 0.25), np.quantile(orders, 0.5), np.quantile(orders, 0.75))
print(np.percentile(orders, 25), np.percentile(orders, 50), np.percentile(orders, 75))
print(np.quantile(orders, 0.75) - np.quantile(orders, 0.25))
print(orders[orders > np.quantile(orders, 0.75)])
print(orders[orders > np.quantile(orders, 0.75)].size)

# Вывод:
# 800.0 1200.0 2000.0
# 800.0 1200.0 2000.0
# 1200.0
# [2500 5000]
# 2

###########################################################################

# 6. Накопленная выручка, первый день достижения 5000 и половины общей выручки, доля каждого дня в процентах.
revenue = np.array([1000, 1500, 2000, 800, 2500, 1200, 3000])

print(np.cumsum(revenue))
print(np.where(np.cumsum(revenue) >= 5000)[0][0] + 1)
# Исправлено: половина общей суммы вместо среднего по дням.
print(np.where(np.cumsum(revenue) >= np.sum(revenue) / 2)[0][0] + 1)
print(revenue * 100 / np.sum(revenue))

# Вывод:
# [ 1000  2500  4500  5300  7800  9000 12000]
# 4
# 5
# [ 8.33333333 12.5        16.66666667  6.66666667 20.83333333 10.
#  25.        ]
