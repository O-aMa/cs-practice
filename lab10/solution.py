import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    """Таблица (rows, columns), заполненная числами от 0 по порядку."""
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]:
    """Прямоугольный срез таблицы."""
    return np.array(matrix)[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    """Копия таблицы, в которой прямоугольный срез заменён на value."""
    result = np.array(matrix).copy()
    result[row_start:row_stop, column_start:column_stop] = value
    return result.tolist()


def matrix_vector_product(
    matrix: list[list[float]],
    vector: list[float],
) -> list[float]:
    """Умножение матрицы на вектор через @."""
    return (np.array(matrix) @ np.array(vector)).tolist()


def matrix_multiply(
    left: list[list[float]],
    right: list[list[float]],
) -> list[list[float]]:
    """Матричное произведение left @ right."""
    return (np.array(left) @ np.array(right)).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    """Транспонирование: строки становятся столбцами."""
    return np.array(matrix).T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    """Решение квадратной системы matrix @ x = vector."""
    return np.linalg.solve(np.array(matrix), np.array(vector)).round(6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    """Усреднение по последней оси (например, по RGB-каналам)."""
    return np.mean(np.array(tensor), axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    """Евклидово расстояние между двумя точками."""
    return round(float(np.linalg.norm(np.array(first) - np.array(second))), 6)
