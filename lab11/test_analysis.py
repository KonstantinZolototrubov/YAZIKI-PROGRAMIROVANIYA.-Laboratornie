import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analysis import validate_todos, completion_counts, top_users, select_tasks

todos = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]

validate_todos(todos)
assert completion_counts(todos) == {5: 2, 10: 2}
assert top_users({5: 2, 10: 2}) == [5, 10]
assert select_tasks(todos, 5, 5) == [
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]

assert top_users({}) == []
assert top_users({5: 0, 10: 0}) == []
assert completion_counts([{"id": 1, "userId": 1, "title": "A", "completed": False}]) == {1: 0}

assert top_users({1: 3, 2: 3, 3: 1}) == [1, 2]
assert top_users({1: 5, 2: 2}) == [1]

assert select_tasks(todos, 99, 5) == []
assert select_tasks(todos, 5, 99) == []
assert select_tasks(todos, 10, 5) == [
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True}
]

def expect_error(data):
    try:
        validate_todos(data)
    except ValueError:
        return
    assert False, "Ошибка не обнаружена"

expect_error({}) 
expect_error([{"id": 1, "userId": 5, "title": "A", "completed": True}, {"id": 1, "userId": 5, "title": "B", "completed": True}]) # Повторный id
expect_error([{"id": 1, "title": "A", "completed": True}])
expect_error([{"id": 1, "userId": 5, "title": "A", "completed": "false"}]) 
expect_error([{"id": True, "userId": 5, "title": "A", "completed": True}])

with TemporaryDirectory() as d:
    path = Path(d) / "test.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(select_tasks(todos, 5, 5), f, ensure_ascii=False)
    with open(path, "r", encoding="utf-8") as f:
        loaded = json.load(f)
    assert loaded == select_tasks(todos, 5, 5)

print("Все проверки пройдены!")
