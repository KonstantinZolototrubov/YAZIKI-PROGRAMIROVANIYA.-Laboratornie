from files_lab import read_matrix, selected_sum, export_to_csv
from table import row_sums, column_sums
import os

def read_positive_integer():
    """Надёжный ввод целого числа > 0."""
    while True:
        s = input("Введите положительное целое число: ").strip()
        try:
            value = int(s)
        except ValueError:
            print("Ошибка: это не целое число. Попробуйте ещё раз.")
            continue
        
        if value <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue
            
        return value

def main():
    input_file = "matrix.txt"
    report_file = "report.txt"

    print("--- Тест функции read_positive_integer ---")
    size = read_positive_integer()
    print(f"Принято число: {size}\n")

    print("--- Чтение и обработка матрицы ---")
    try:
        matrix = read_matrix(input_file)
        
        r_sums = row_sums(matrix)
        c_sums = column_sums(matrix)
        var_sum = selected_sum(matrix)

        with open(report_file, "w", encoding="utf-8") as f:
            f.write("Суммы строк: " + " ".join(map(str, r_sums)) + "\n")
            f.write("Суммы столбцов: " + " ".join(map(str, c_sums)) + "\n")
            f.write(f"Результат варианта: {var_sum}\n")
        print(f"Отчёт успешно записан в {report_file}")

        csv_file = "matrix_export.csv"
        export_to_csv(matrix, csv_file)
        print(f"Дополнительно: матрица экспортирована в {csv_file}")

    except FileNotFoundError:
        print(f"Ошибка: файл {input_file} не найден.")
    except ValueError as e:
        print(f"Ошибка формата данных: {e}")
    except UnicodeDecodeError:
        print(f"Ошибка кодировки файла {input_file}. Ожидается UTF-8.")
    except OSError as e:
        print(f"Ошибка доступа к файлу: {e}")

if __name__ == "__main__":
    main()
