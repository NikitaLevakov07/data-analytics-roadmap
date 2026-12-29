import numpy as np


# 1. Формы и автоматический расчёт размера оси
a = np.arange(1, 25)
a1 = a.reshape(4, -1)
a2 = a.reshape(2, 3, -1)
a3 = a.reshape(2, -1, 2, 3)
a4 = a.reshape(-1, 4)

for array in (a, a1, a2, a3, a4):
    print(array, array.shape, array.ndim, array.size)
assert [x.shape for x in (a1, a2, a3, a4)] == [
    (4, 6), (2, 3, 4), (2, 2, 2, 3), (6, 4)
]

# 2. Сравнение функции и метода resize
a = np.array([10, 20, 30, 40])
b = np.resize(a, (3, 3))
a.resize((3, 3))
print(b)
print(a)
assert np.array_equal(b, [[10, 20, 30], [40, 10, 20], [30, 40, 10]])
assert np.array_equal(a, [[10, 20, 30], [40, 0, 0], [0, 0, 0]])
a.resize((2, 2))
print(a)
assert np.array_equal(a, [[10, 20], [30, 40]])

# 3. Перестановка осей
a = np.arange(1, 25).reshape(2, 3, 4)
for axes in ((2, 1, 0), (1, 2, 0), (0, 2, 1), (2, 0, 1)):
    result = a.transpose(*axes)
    print(result, result.shape)
assert [a.transpose(*axes).shape for axes in (
    (2, 1, 0), (1, 2, 0), (0, 2, 1), (2, 0, 1)
)] == [(4, 3, 2), (3, 4, 2), (2, 4, 3), (4, 2, 3)]

# 4. Добавление и удаление осей
a = np.array([100, 200, 300, 400, 500])
a1 = a[np.newaxis, :]
a2 = np.expand_dims(a, axis=1)
a3 = np.expand_dims(a, axis=(0, 2))
a4 = a[np.newaxis, np.newaxis, :, np.newaxis]
b1 = np.squeeze(a4)
b2 = np.squeeze(a4, axis=1)
b3 = np.squeeze(a4, axis=(0, 1))
b4 = np.squeeze(a4, axis=(0, 3))
for array in (a1, a2, a3, a4, b1, b2, b3, b4):
    print(array, array.shape)
assert [x.shape for x in (a1, a2, a3, a4, b1, b2, b3, b4)] == [
    (1, 5), (5, 1), (1, 5, 1), (1, 1, 5, 1),
    (5,), (1, 5, 1), (5, 1), (1, 5)
]

# 5. ravel, flatten, reshape и общая память
a = np.arange(1, 10).reshape(3, 3)
b = np.ravel(a)
c = a.flatten()
d = np.reshape(a, -1)
b[0] = 100
print(a)
print(b)
c[0] = 200
d[0] = 300
for array in (a, b, c, d):
    print(array)
print(np.shares_memory(a, b))
print(np.shares_memory(a, c))
print(np.shares_memory(a, d))
assert a[0, 0] == b[0] == d[0] == 300
assert c[0] == 200
assert np.shares_memory(a, b)
assert not np.shares_memory(a, c)
assert np.shares_memory(a, d)

# 6. Продажи по магазинам и дням
sales = np.array([
    120, 150, 130, 170,
    200, 210, 190, 220,
    80, 90, 100, 110,
])
a1 = np.reshape(sales, (3, 4))
# Переставляем оси, сохраняя соответствие магазина и дня.
a2 = a1.T
a3 = np.reshape(sales, (1, 3, 4))
b3 = np.squeeze(a3, axis=0)
c3 = np.reshape(b3, -1)
for array in (sales, a1, a2, a3, b3, c3):
    print(array)
assert np.array_equal(a2, [
    [120, 200, 80],
    [150, 210, 90],
    [130, 190, 100],
    [170, 220, 110],
])
assert np.array_equal(c3, sales)
