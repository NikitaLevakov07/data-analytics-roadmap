import numpy as np


# 1. Ссылки, представления и копии: изменить элементы, сопоставить id и общую память
a = np.array([10, 20, 30, 40])

b = a
c = a.view()
d = a.copy()

b[0] = 100
c[1] = 200
d[2] = 300

print(a)
print(b)
print(c)
print(d)

print(id(a) == id(b))
print(id(a) == id(c))
print(id(a) == id(d))
print(id(b) == id(c))
print(id(b) == id(d))
print(id(c) == id(d))

print(np.shares_memory(a, b))
print(np.shares_memory(a, c))
print(np.shares_memory(a, d))
print(np.shares_memory(b, c))
print(np.shares_memory(b, d))
print(np.shares_memory(c, d))

# Вывод:
# [100 200  30  40]
# [100 200  30  40]
# [100 200  30  40]
# [ 10  20 300  40]
# True
# False
# False
# False
# False
# False
# True
# True
# False
# True
# False
# False

# Первые шесть булевых значений — сравнения id, следующие шесть — общая память.

###########################################################################

# 2. Сравнить обычный срез, fancy indexing и булеву индексацию
a = np.arange(1, 10)

b = a[1:5]
c = a[[1, 2, 3, 4]]
d = a[a % 2 == 0]

b[0] = 100
c[0] = 200
d[0] = 300

print(a)
print(b)
print(c)
print(d)

print(np.shares_memory(a, b))
print(np.shares_memory(a, c))
print(np.shares_memory(a, d))
print(np.shares_memory(b, c))
print(np.shares_memory(b, d))
print(np.shares_memory(c, d))

# Вывод:
# [  1 100   3   4   5   6   7   8   9]
# [100   3   4   5]
# [200   3   4   5]
# [300   4   6   8]
# True
# False
# False
# False
# False
# False

# b — представление; c и d — независимые копии.

###########################################################################

# 3. Сравнить reshape, транспонирование, flatten и ravel транспонированного массива
a = np.arange(1, 13).reshape(3, 4)

b = a.reshape(2, 6)
c = a.T
d = a.flatten()
e = c.ravel()

print(a)
print(b)
print(c)
print(d)
print(e)

print(np.shares_memory(a, b))
print(np.shares_memory(a, c))
print(np.shares_memory(a, d))
print(np.shares_memory(a, e))

# Вывод:
# [[ 1  2  3  4]
#  [ 5  6  7  8]
#  [ 9 10 11 12]]
# [[ 1  2  3  4  5  6]
#  [ 7  8  9 10 11 12]]
# [[ 1  5  9]
#  [ 2  6 10]
#  [ 3  7 11]
#  [ 4  8 12]]
# [ 1  2  3  4  5  6  7  8  9 10 11 12]
# [ 1  5  9  2  6 10  3  7 11  4  8 12]
# True
# True
# False
# False

# b и c используют общую память с a. d и e — копии.

###########################################################################

# 4. Сравнить изменение данных на месте и создание нового массива
a = np.array([100, 200, 300])
b = a.view()
c = a.copy()

a += 50

print(a)
print(b)
print(c)

a = a * 2

print(a)
print(b)
print(c)

# Вывод:
# [150 250 350]
# [150 250 350]
# [100 200 300]
# [300 500 700]
# [150 250 350]
# [100 200 300]

# После += меняются a и b. После a = a * 2 переменная a ссылается на новый массив, b сохраняет прежние данные.
