def validate_todos(data):
    """Строгая валидация структуры данных."""
    if type(data) is not list:
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()
    for idx, item in enumerate(data):
        if type(item) is not dict:
            raise ValueError(f"Элемент {idx} должен быть словарём")

        if "id" not in item or type(item["id"]) is not int or item["id"] <= 0:
            raise ValueError(f"Элемент {idx}: id должен быть положительным целым (не bool)")
        if item["id"] in seen_ids:
            raise ValueError(f"Элемент {idx}: дублирующийся id {item['id']}")
        seen_ids.add(item["id"])

        if "userId" not in item or type(item["userId"]) is not int or item["userId"] <= 0:
            raise ValueError(f"Элемент {idx}: userId должен быть положительным целым")

        if "title" not in item or type(item["title"]) is not str or not item["title"].strip():
            raise ValueError(f"Элемент {idx}: title должен быть непустой строкой")

        if "completed" not in item or type(item["completed"]) is not bool:
            raise ValueError(f"Элемент {idx}: completed должен быть логическим (bool)")


def completion_counts(todos):
    """Словарь {userId: количество выполненных задач}."""
    counts = {}
    for item in todos:
        counts[item["userId"]] = 0
    for item in todos:
        if item["completed"]:
            counts[item["userId"]] += 1
    return counts


def top_users(counts):
    """Список ID лидеров по выполненным задачам."""
    if not counts:
        return []
    max_val = max(counts.values())
    if max_val == 0:
        return []
    return sorted([user_id for user_id, val in counts.items() if val == max_val])


def select_tasks(todos, user_id, parameter=None):
    """Вариант 10: выбор задач пользователя (длина названия >= parameter)."""
    result = []
    for item in todos:
        if item["userId"] == user_id:
            if parameter is None:
                result.append(item)
            elif len(item["title"]) >= parameter:
                result.append(item)
    return result
