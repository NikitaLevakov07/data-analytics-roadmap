import numpy as np


# 1. Атрибуты
a = np.array([100, 200, 300, 400, 500], dtype=np.int16)
print(a.dtype, a.shape, a.ndim, a.size, a.itemsize, a.nbytes, sep="\n")

# 2. Последовательности
print(np.arange(0, 51, 5))
print(np.linspace(0, 1, 6))
print(np.linspace(0, 1, 5, endpoint=False))

# 3. Преобразование типов
a = np.array([12.7, -5.9, 8.3, -2.1])
b = a.astype(np.int32)
c = b.astype(np.float32)
print(a, a.dtype)
print(b, b.dtype)
print(c, c.dtype)

# 4. Переполнение
a = np.array([125, 126, 127], dtype=np.int8)
a += 1
print(a, a.dtype)  # [126 127 -128] int8

# 5. Специальные массивы
a = np.zeros((3, 4), dtype=int)
b = np.ones((2, 5), dtype=int)
c = np.full((3, 3), 150, dtype=int)
d = np.eye(4, dtype=int)
e = np.diag([10, 20, 30, 40])
for matrix in (a, b, c, d, e):
    print(matrix)

# 6. Диагональ
a = np.array([
    [100, 200, 300],
    [400, 500, 600],
    [700, 800, 900],
])
diagonal = np.diag(a)
c = np.diag(diagonal)
print(diagonal)
print(c)
