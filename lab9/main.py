from table import row_sums, column_sums, diagonal_pattern, transform


def input_matrix():
    """Ввод прямоугольной матрицы с проверкой длины строк."""
    try:
        rows = int(input("Введите количество строк: "))
    except ValueError:
        print("Ошибка: нужно целое число.")
        return []

    matrix = []
    expected_cols = None

    for i in range(rows):
        row_str = input(f"Строка {i + 1} (числа через пробел): ")
        try:
            row = [int(x) for x in row_str.split()]
        except ValueError:
            print("Ошибка: вводите только целые числа.")
            return []

        if expected_cols is None:
            expected_cols = len(row)
        elif len(row) != expected_cols:
            print(f"Ошибка: длина строки должна быть {expected_cols}.")
            return []

        matrix.append(row)
    return matrix


def main():
    print("--- Часть 1: Матрица ---")
    matrix = input_matrix()

    if matrix:
        print(f"Суммы строк: {row_sums(matrix)}")
        print(f"Суммы столбцов: {column_sums(matrix)}")

        print("\n--- Часть 2: Узор ---")
        try:
            size = int(input("Введите размер узора (>= 1): "))
            if size >= 1:
                pattern = diagonal_pattern(size)
                for row in pattern:
                    print(" ".join(map(str, row)))
            else:
                print("Размер должен быть положительным.")
        except ValueError:
            print("Ошибка: нужно целое число.")

        print("\n--- Часть 3: Преобразование (Вариант 10) ---")
        transformed = transform(matrix)
        print("Исходная матрица:")
        for row in matrix:
            print(row)
        
        print("Новая матрица:")
        for row in transformed:
            print(row)


if __name__ == "__main__":
    main()
