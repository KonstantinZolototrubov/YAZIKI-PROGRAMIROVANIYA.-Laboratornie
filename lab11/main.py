import json
from analysis import validate_todos, completion_counts, top_users, select_tasks


def main():
    try:
        with open("todos.json", "r", encoding="utf-8") as f:
            todos = json.load(f)
        validate_todos(todos)
    except FileNotFoundError:
        print("Ошибка: файл todos.json не найден.")
        return
    except json.JSONDecodeError as e:
        print(f"Ошибка синтаксиса JSON: {e}")
        return
    except UnicodeDecodeError:
        print("Ошибка: неверная кодировка файла (ожидается UTF-8).")
        return
    except ValueError as e:
        print(f"Ошибка структуры данных: {e}")
        return
    except OSError as e:
        print(f"Ошибка доступа к файлу: {e}")
        return

    counts = completion_counts(todos)
    leaders = top_users(counts)

    print(f"Количество завершённых задач: {counts}")
    print(f"Лидеры: {leaders}")

    leader_tasks = [t for t in todos if t["userId"] in leaders and t["completed"]]
    with open("leaders.json", "w", encoding="utf-8") as f:
        json.dump(leader_tasks, f, ensure_ascii=False, indent=2)
    print("Задачи лидеров сохранены в leaders.json")

    print("\n--- Индивидуальный вариант ---")
    
    while True:
        try:
            user_id = int(input("Введите ID пользователя (положительное целое): "))
            if user_id > 0:
                break
            print("ID должен быть больше нуля.")
        except ValueError:
            print("Ошибка: введите целое число.")

    while True:
        try:
            param = int(input("Введите порог длины названия (целое >= 0): "))
            if param >= 0:
                break
            print("Порог должен быть неотрицательным.")
        except ValueError:
            print("Ошибка: введите целое число.")

    selected = select_tasks(todos, user_id, param)
    with open("selected.json", "w", encoding="utf-8") as f:
        json.dump(selected, f, ensure_ascii=False, indent=2)
    
    print(f"Найдено задач: {len(selected)}. Сохранено в selected.json")


if __name__ == "__main__":
    main()
