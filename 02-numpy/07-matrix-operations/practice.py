import numpy as np
from numpy import linalg as la


# 1. Математические функции: модуль, корни из модулей, квадраты, ограничение диапазона и логарифмы положительных элементов.
a = np.array([-25, -9, 0, 4, 16, 100])

print(np.abs(a))
print(np.sqrt(np.abs(a)))
print(np.square(a))
print(np.clip(a, 0, 20))
print(np.log(a[a > 0]))

# Вывод:
# [ 25   9   0   4  16 100]
# [ 5.  3.  0.  2.  4. 10.]
# [  625    81     0    16   256 10000]
# [ 0  0  0  4 16 20]
# [1.38629436 2.77258872 4.60517019]

###########################################################################

# 2. Сложение, поэлементное и матричное умножение; сравнение результатов и проверка коммутативности.
a = np.array([
    [2, 3],
    [4, 5]
])

b = np.array([
    [1, 4],
    [2, 3]
])

print(a + b)
print(a * b)
print(a @ b, np.matmul(a, b), np.dot(a, b))
print(np.allclose((a @ b), np.matmul(a, b)))
print(np.allclose(np.matmul(a, b), np.dot(a, b)))
print(np.allclose(np.matmul(a, b), (a @ b)))
print((a @ b) == (b @ a))

# Вывод:
# [[3 7]
#  [6 8]]
# [[ 2 12]
#  [ 8 15]]
# [[ 8 17]
#  [14 31]] [[ 8 17]
#  [14 31]] [[ 8 17]
#  [14 31]]
# True
# True
# True
# [[False False]
#  [False False]]

###########################################################################

# 3. Скалярное, внешнее и векторное произведения, нормы и косинус угла.
a = np.array([2, 3, 4])
b = np.array([5, 1, 2])

print(np.dot(a, b), np.inner(a, b))
print(np.outer(a, b))
print(np.cross(a, b))
print(np.linalg.norm(a), np.linalg.norm(b))
print(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

# Вывод:
# 21 21
# [[10  2  4]
#  [15  3  6]
#  [20  4  8]]
# [  2  16 -13]
# 5.385164807134504 5.477225575051661
# 0.7119666788018509

###########################################################################

# 4. Определитель, ранг, обратная матрица, проверка единичной матрицы, собственные значения и векторы.
A = np.array([
    [2, 1, 0],
    [1, 3, 1],
    [0, 1, 2]
])

print(la.det(A))
print(la.matrix_rank(A))
print(la.inv(A))
print(np.round(A @ la.inv(A)))
print(np.allclose(np.round(A @ la.inv(A)), np.eye(3)))
print(la.eig(A))

# Вывод:
# 8.000000000000002
# 3
# [[ 0.625 -0.25   0.125]
#  [-0.25   0.5   -0.25 ]
#  [ 0.125 -0.25   0.625]]
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]]
# True
# EigResult(eigenvalues=array([4., 2., 1.]), eigenvectors=array([[-4.08248290e-01,  7.07106781e-01,  5.77350269e-01],
#        [-8.16496581e-01, -3.45742585e-16, -5.77350269e-01],
#        [-4.08248290e-01, -7.07106781e-01,  5.77350269e-01]]))

###########################################################################

# 5. Решить систему 2x+y+z=9, x+3y+2z=13, 3x+y+2z=14 через solve и обратную матрицу; проверить решения.
A = np.array([
    [2, 1, 1],
    [1, 3, 2],
    [3, 1, 2]
])

b = np.array([
    [9],
    [13],
    [14]
])

print(la.solve(A, b))
print(la.inv(A) @ b)
print(np.allclose(la.solve(A, b), la.inv(A) @ b))

x = la.solve(A, b)
print(np.allclose(A @ x, b))

# Вывод:
# [[2.25]
#  [1.75]
#  [2.75]]
# [[2.25]
#  [1.75]
#  [2.75]]
# True
# True

###########################################################################

# 6. Продажи: выручка, себестоимость, прибыль по магазинам, общая прибыль, номер лучшего магазина и рентабельность продаж.
sales = np.array([
    [10, 5, 8],
    [20, 7, 3],
    [15, 10, 12],
    [8, 4, 6]
])

prices = np.array([100, 250, 400])
costs = np.array([60, 150, 280])

revenue = sales @ prices
print(revenue)

selfy_prices = sales @ costs
print(selfy_prices)

print(revenue - selfy_prices)
print(np.sum(revenue - selfy_prices))
print(np.argmax(revenue - selfy_prices) + 1)
print((revenue - selfy_prices) / revenue * 100)

# Вывод:
# [5450 4950 8800 4200]
# [3590 3090 5760 2760]
# [1860 1860 3040 1440]
# 8200
# 3
# [34.12844037 37.57575758 34.54545455 34.28571429]
