import sys
import json
from logic import add_record, find_records, set_completed, delete_record, statistics
from storage import load_records, save_records

DATA_FILE = "data.json"

def read_int(prompt, min_value=0):
    """Надёжный ввод целого числа."""
    while True:
        try:
            val = int(input(prompt))
            if val < min_value:
                print(f"Число должно быть >= {min_value}.")
                continue
            return val
        except ValueError:
            print("Ошибка: введите целое число.")

def read_str(prompt):
    """Ввод непустой строки."""
    while True:
        val = input(prompt).strip()
        if val:
            return val
        print("Ошибка: строка не должна быть пустой.")

def show_records(records):
    if not records:
        print("Нет записей.")
        return
    print(f"{'ID':<4} | {'Название':<20} | {'Категория':<15} | {'Страниц':<8} | {'Статус'}")
    print("-" * 65)
    for r in sorted(records, key=lambda x: x["id"]):
        status = "Напечатан" if r["completed"] else "В работе"
        print(f"{r['id']:<4} | {r['title']:<20} | {r['category']:<15} | {r['amount']:<8} | {status}")

def main():
    try:
        records = load_records(DATA_FILE)
    except FileNotFoundError:
        records = []
        print("Файл data.json не найден. Начинаем с пустого списка.")
    except json.JSONDecodeError as e:
        print(f"Ошибка: поврежденный JSON в data.json ({e}). Запуск прерван.")
        sys.exit(1)
    except UnicodeDecodeError:
        print("Ошибка: неверная кодировка data.json (ожидается UTF-8). Запуск прерван.")
        sys.exit(1)
    except ValueError as e:
        print(f"Ошибка структуры данных: {e}. Запуск прерван.")
        sys.exit(1)
    except OSError as e:
        print(f"Ошибка доступа к файлу: {e}. Запуск прерван.")
        sys.exit(1)

    while True:
        print("\n--- МЕНЮ (Учёт печатных заказов) ---")
        print("1. Показать записи")
        print("2. Добавить заказ")
        print("3. Найти по названию")
        print("4. Изменить статус (напечатан/в работе)")
        print("5. Удалить запись")
        print("6. Показать статистику")
        print("7. Сохранить данные")
        print("8. Выйти")
        
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            show_records(records)
        
        elif choice == "2":
            title = read_str("Название заказа: ")
            category = read_str("Категория (например, брошюры, визитки): ")
            amount = read_int("Количество страниц: ", 0)
            new_id = add_record(records, title, category, amount)
            print(f"Заказ добавлен. Присвоен ID: {new_id}")

        elif choice == "3":
            query = read_str("Введите строку для поиска: ")
            found = find_records(records, query)
            if found:
                show_records(found)
            else:
                print("Ничего не найдено.")

        elif choice == "4":
            if not records:
                print("Список пуст.")
                continue
            rec_id = read_int("Введите ID заказа: ", 1)
            print("1 - Напечатан (True)\n2 - В работе (False)")
            st_choice = input("Выберите статус: ").strip()
            if st_choice == "1":
                if set_completed(records, rec_id, True):
                    print("Статус обновлён.")
                else:
                    print("ID не найден.")
            elif st_choice == "2":
                if set_completed(records, rec_id, False):
                    print("Статус обновлён.")
                else:
                    print("ID не найден.")
            else:
                print("Неверный выбор. Отмена.")

        elif choice == "5":
            if not records:
                print("Список пуст.")
                continue
            rec_id = read_int("Введите ID для удаления: ", 1)
            if not any(r["id"] == rec_id for r in records):
                print("Запись с таким ID не найдена.")
                continue
            
            confirm = input(f"Удалить заказ ID {rec_id}? (да/нет): ").strip().lower()
            if confirm == "да":
                delete_record(records, rec_id)
                print("Запись удалена.")
            else:
                print("Удаление отменено.")

        elif choice == "6":
            stats = statistics(records)
            print("\n--- СТАТИСТИКА ---")
            print(f"Всего заказов: {stats['total']}")
            print(f"Напечатано: {stats['completed']}")
            print(f"В работе: {stats['uncompleted']}")
            print(f"Общее количество страниц: {stats['total_amount']}")
            print("Страниц по категориям:")
            if not stats['by_category']:
                print("  (нет данных)")
            for cat, amt in stats['by_category'].items():
                print(f"  {cat}: {amt}")

        elif choice == "7":
            try:
                save_records(DATA_FILE, records)
                print("Данные успешно сохранены.")
            except OSError as e:
                print(f"Ошибка сохранения: {e}")

        elif choice == "8":
            while True:
                ans = input("Сохранить данные перед выходом? (да/нет): ").strip().lower()
                if ans == "да":
                    try:
                        save_records(DATA_FILE, records)
                        print("Данные сохранены. Выход.")
                        sys.exit(0)
                    except OSError as e:
                        print(f"Ошибка сохранения: {e}. Вы остались в меню.")
                        break
                elif ans == "нет":
                    print("Выход без сохранения.")
                    sys.exit(0)
                else:
                    print("Пожалуйста, ответьте 'да' или 'нет'.")

        else:
            print("Неизвестная команда. Повторите ввод.")

if __name__ == "__main__":
    main()
