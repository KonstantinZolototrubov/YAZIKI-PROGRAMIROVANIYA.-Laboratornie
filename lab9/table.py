def row_sums(matrix):
    """Возвращает список сумм строк."""
    return [sum(row) for row in matrix]


def column_sums(matrix):
    """Возвращает список сумм столбцов."""
    if not matrix:
        return []
    cols = len(matrix[0])
    return [sum(matrix[r][c] for r in range(len(matrix))) for c in range(cols)]


def diagonal_pattern(size):
    """Создаёт квадратную матрицу с узором 0, 1, 2."""
    matrix = []
    for r in range(size):
        row = []
        for c in range(size):
            if r == c:
                row.append(0)
            elif r < c:
                row.append(1)
            else:
                row.append(2)
        matrix.append(row)
    return matrix


def transform(matrix):
    """Вариант 10: с модулем больше 4 заменить нулями. Возвращает новую матрицу."""
    new_matrix = []
    for row in matrix:
        new_row = []
        for val in row:
            if abs(val) > 4:
                new_row.append(0)
            else:
                new_row.append(val)
        new_matrix.append(new_row)
    return new_matrix
