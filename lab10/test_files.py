from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, selected_sum

def test_read_matrix_ok():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"
        path.write_text("1 2\n7 -1\n", encoding="utf-8")
        assert read_matrix(path) == [[7, -1]]

        path.write_text("1 1\n0\n", encoding="utf-8")
        assert read_matrix(path) == [[0]]
    print("Успешное чтение: OK")

def test_read_matrix_errors():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "matrix.txt"

        path.write_text("", encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError as e:
            assert "пуст" in str(e).lower()
        else:
            assert False, "Ошибка пустого файла не обнаружена"

        path.write_text("0 3\n", encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError as e:
            assert "больше нуля" in str(e)
        else:
            assert False, "Ошибка неверного заголовка не обнаружена"

        path.write_text("1 2\n1\n", encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError as e:
            assert "Строка 2" in str(e) and "ожидалось 2 чисел" in str(e)
        else:
            assert False, "Ошибка недостатка чисел не обнаружена"

        path.write_text("1 2\n1 x\n", encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError as e:
            assert "Строка 2" in str(e) and "не целое" in str(e)
        else:
            assert False, "Ошибка нечисловой ячейки не обнаружена"

        path.write_text("1 1\n5\n6\n", encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError as e:
            assert "Неверное количество строк" in str(e)
        else:
            assert False, "Ошибка лишних строк не обнаружена"

        try:
            read_matrix(Path(directory) / "no_such_file.txt")
        except FileNotFoundError:
            pass
        else:
            assert False, "FileNotFoundError не обнаружен"

    print("Обработка ошибок чтения: OK")

def test_variant_sum():
    assert selected_sum([]) == 0
    assert selected_sum([[10, 20], [30, 40]]) == 40
    assert selected_sum([[7]]) == 7
    assert selected_sum([[-2, 0, 3], [4, -5, 6]]) == 2
    print("Вариант 10 (selected_sum): OK")

if __name__ == "__main__":
    test_read_matrix_ok()
    test_read_matrix_errors()
    test_variant_sum()
    print("\nВсе проверки пройдены!")
