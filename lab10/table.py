def row_sums(matrix):
    return [sum(row) for row in matrix]

def column_sums(matrix):
    if not matrix:
        return []
    cols = len(matrix[0])
    return [sum(matrix[r][c] for r in range(len(matrix))) for c in range(cols)]

def diagonal_pattern(size):
    matrix = []
    for r in range(size):
        row = []
        for c in range(size):
            if r == c: row.append(0)
            elif r < c: row.append(1)
            else: row.append(2)
        matrix.append(row)
    return matrix

def transform(matrix):
    new_matrix = []
    for row in matrix:
        new_row = []
        for val in row:
            new_row.append(0 if abs(val) > 4 else val)
        new_matrix.append(new_row)
    return new_matrix
