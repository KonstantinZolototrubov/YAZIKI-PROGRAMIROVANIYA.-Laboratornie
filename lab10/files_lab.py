import csv

def read_matrix(path):
    """
    Читает матрицу из файла. 
    Бросает ValueError при ошибках формата и FileNotFoundError, если файла нет.
    """
    with open(path, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    if not lines:
        raise ValueError("Файл пуст")

    # 1. Разбор заголовка
    header = lines[0].split()
    if len(header) != 2:
        raise ValueError("Неверный заголовок: ожидалось ровно два числа (строки и столбцы)")
    
    try:
        rows, cols = map(int, header)
    except ValueError:
        raise ValueError("Неверный заголовок: размеры должны быть целыми числами")

    if rows <= 0 or cols <= 0:
        raise ValueError("Неверный заголовок: размеры должны быть больше нуля")

    # 2. Проверка количества строк
    if len(lines) - 1 != rows:
        raise ValueError(f"Неверное количество строк: ожидалось {rows}, получено {len(lines) - 1}")

    # 3. Разбор самой матрицы
    matrix = []
    for i in range(1, rows + 1):
        parts = lines[i].split()
        if len(parts) != cols:
            raise ValueError(f"Строка {i + 1}: ожидалось {cols} чисел, получено {len(parts)}")
        
        try:
            row = [int(x) for x in parts]
        except ValueError:
            raise ValueError(f"Строка {i + 1}: содержит не целое число")
        
        matrix.append(row)

    return matrix


def selected_sum(matrix):
    """Вариант 10: сумма элементов первого столбца (индекс 0)."""
    if not matrix:
        return 0
    return sum(row[0] for row in matrix)


def export_to_csv(matrix, path):
    """Дополнительно: экспорт матрицы в CSV стандартным модулем."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(matrix)
