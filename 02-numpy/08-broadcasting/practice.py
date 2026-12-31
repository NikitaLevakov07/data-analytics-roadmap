import numpy as np


# 1. Согласование форм: прибавить вектор к строкам, столбец через reshape и newaxis, сложить векторы в матрицу; вывести формы.
a = np.arange(1, 13).reshape(3, 4)
b = np.array([10, 20, 30, 40])
c = np.array([100, 200, 300])

print(b + a, (b + a).shape)
print(a + np.reshape(c, (3, 1)), (a + np.reshape(c, (3, 1))).shape)
print(a + c[:, np.newaxis])
print((a + c[:, np.newaxis]).shape)  # Добавлен вывод формы.
print(np.reshape(b, (1, 4)) + np.reshape(c, (3, 1)), (np.reshape(b, (1, 4)) + np.reshape(c, (3, 1))).shape)

# Вывод:
# [[11 22 33 44]
#  [15 26 37 48]
#  [19 30 41 52]] (3, 4)
# [[101 102 103 104]
#  [205 206 207 208]
#  [309 310 311 312]] (3, 4)
# [[101 102 103 104]
#  [205 206 207 208]
#  [309 310 311 312]]
# (3, 4)
# [[110 120 130 140]
#  [210 220 230 240]
#  [310 320 330 340]] (3, 4)

###########################################################################

# 2. Анализ продаж: цены со скидкой, матрица выручки, суммы по магазинам и товарам, общая выручка до и после скидки и её уменьшение.
sales = np.array([
    [10, 20, 5, 8],
    [15, 10, 7, 12],
    [8, 25, 10, 5]
])

prices = np.array([100, 200, 500, 300])
discounts = np.array([0.1, 0.2, 0.05, 0.15])

print(prices - prices * discounts)
print(sales * prices)
print(np.sum(sales * prices, axis=1))
print(np.sum(sales * prices, axis=0))
print(np.sum(sales * prices))
print(np.sum(sales * (prices - prices * discounts)))
print(np.sum(sales * prices) - np.sum(sales * (prices - prices * discounts)))

# Дополнение: если в пунктах 2–4 требуется выручка уже после скидки:
print(sales * (prices - prices * discounts))
print(np.sum(sales * (prices - prices * discounts), axis=1))
print(np.sum(sales * (prices - prices * discounts), axis=0))

# Вывод:
# [ 90. 160. 475. 255.]
# [[1000 4000 2500 2400]
#  [1500 2000 3500 3600]
#  [ 800 5000 5000 1500]]
# [ 9900 10600 12300]
# [ 3300 11000 11000  7500]
# 32800
# 28595.0
# 4205.0
# [[ 900. 3200. 2375. 2040.]
#  [1350. 1600. 3325. 3060.]
#  [ 720. 4000. 4750. 1275.]]
# [ 8515.  9335. 10745.]
# [ 2970.  8800. 10450.  6375.]

###########################################################################

# 3. Стандартизировать столбцы, проверить среднее и стандартное отклонение, вычесть среднее каждой строки.
a = np.array([
    [10, 100, 1000],
    [20, 200, 2000],
    [30, 300, 3000],
    [40, 400, 4000]
])

mean = np.mean(a, axis=0)
std = np.std(a, axis=0)
print(mean, std)

standard = (a - np.mean(a, axis=0)) / np.std(a, axis=0)
print(standard)
print(np.mean(standard, axis=0))
print(np.std(standard, axis=0))

print(np.allclose(np.mean(standard, axis=0), 0))
print(np.allclose(np.std(standard, axis=0), 1))

print(a - np.mean(a, axis=1, keepdims=True))

# Вывод:
# [  25.  250. 2500.] [  11.18033989  111.80339887 1118.03398875]
# [[-1.34164079 -1.34164079 -1.34164079]
#  [-0.4472136  -0.4472136  -0.4472136 ]
#  [ 0.4472136   0.4472136   0.4472136 ]
#  [ 1.34164079  1.34164079  1.34164079]]
# [0. 0. 0.]
# [1. 1. 1.]
# True
# True
# [[ -360.  -270.   630.]
#  [ -720.  -540.  1260.]
#  [-1080.  -810.  1890.]
#  [-1440. -1080.  2520.]]

###########################################################################

# 4. Приведение типов, операция на месте, vectorize и обычное арифметическое выражение.
a = np.array([10, 20, 30], dtype=np.int16)
b = np.array([0.5, 1.5, 2.5])

print(a + b)
print((a + b).dtype)  # Добавлен вывод типа.
# a += b  # Ошибка: float64 нельзя записать в int16 при таком приведении.
a = a.astype(np.float64)
a += b
print(a)

def f(x):
    return x ** 2 + 2 * x + 5

print(np.vectorize(f)(a))
print(np.square(a) + 2 * a + 5)

# Вывод:
# [10.5 21.5 32.5]
# float64
# [10.5 21.5 32.5]
# [ 136.25  510.25 1126.25]
# [ 136.25  510.25 1126.25]

###########################################################################

# 5. Уникальные пользователи, количество покупок каждого, пользователи с тремя и более или одной покупкой, среднее количество покупок.
users_ids = np.array([
    101, 102, 101, 103, 104,
    102, 101, 105, 104, 104
])

uniq, values = np.unique(users_ids, return_counts=True)
print(uniq)
print(uniq.size)
print(values)
print(uniq[values >= 3])
print(uniq[values == 1])
print(np.mean(values))

# Вывод:
# [101 102 103 104 105]
# 5
# [3 2 1 3 1]
# [101 104]
# [103 105]
# 2.0

###########################################################################

# 6. Аудитория января и февраля: объединение, пересечение, ушедшие и новые пользователи, симметрическая разность, маска и retention.
january = np.array([101, 102, 103, 104, 105, 106])
february = np.array([103, 104, 105, 107, 108])

print(np.union1d(january, february))
print(np.intersect1d(january, february))
print(np.setdiff1d(january, february))
print(np.setdiff1d(february, january))
print(np.setxor1d(january, february))
print(np.isin(january, february))

retained = np.intersect1d(january, february)
print(retained)
print(retained.size / january.size * 100)

# Вывод:
# [101 102 103 104 105 106 107 108]
# [103 104 105]
# [101 102 106]
# [107 108]
# [101 102 106 107 108]
# [False False  True  True  True False]
# [103 104 105]
# 50.0
