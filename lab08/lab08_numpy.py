import numpy as np

# 1

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("hours.shape:", hours.shape)
print("hours.ndim:", hours.ndim)
print("hours.size:", hours.size)
print("hours.dtype:", hours.dtype)

# 2

print("Третий элемент (индекс 2):", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2–5:", hours[2:6])      # правая граница не входит
print("Каждый второй элемент:", hours[::2])
print("Массив в обратном порядке:", hours[::-1])

# 3

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)

print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:")
print(temperatures[:2, 1:])
print("Центральный фрагмент 2x2 (строки 0–1, столбцы 1–2):")
print(temperatures[:2, 1:3])

# 4

matrix = np.arange(1, 26).reshape(5, 5)

print("Исходная матрица:")
print(matrix)

print("Первые три строки:")
print(matrix[:3])
print("shape:", matrix[:3].shape)

print("Последние две строки:")
print(matrix[-2:])
print("shape:", matrix[-2:].shape)

print("Первые два столбца:")
print(matrix[:, :2])
print("shape:", matrix[:, :2].shape)

print("Строки с индексами 1–3, столбцы с индексами 2–4:")
print(matrix[1:4, 2:5])
print("shape:", matrix[1:4, 2:5].shape)

print("Угловой блок 2x2 в правом нижнем углу:")
print(matrix[-2:, -2:])
print("shape:", matrix[-2:, -2:].shape)

# 5

vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
print("vector после vector[1:4] = 0:", vector)

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
print("small_matrix после замен:")
print(small_matrix)

changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[1::2] = -1
print("changed_hours:", changed_hours)
print("Исходный hours (не изменился):", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print("Итоговая changed_matrix:")
print(changed_matrix)
print("Исходная matrix (не изменилась):")
print(matrix)

# 6

numbers = np.arange(0, 12)
table = numbers.reshape(3, 4)
transposed = table.T

print("numbers shape:", numbers.shape)
print("table shape:", table.shape)
print("transposed shape:", transposed.shape)

print("table:")
print(table)
print("transposed:")
print(transposed)
