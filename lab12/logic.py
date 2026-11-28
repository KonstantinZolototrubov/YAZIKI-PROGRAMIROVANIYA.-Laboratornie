def validate_records(records):
    """Строгая проверка списка записей. Бросает ValueError при нарушении."""
    if type(records) is not list:
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()
    for idx, r in enumerate(records):
        if type(r) is not dict:
            raise ValueError(f"Запись {idx} должна быть словарём")

        required = ["id", "title", "category", "amount", "completed"]
        for key in required:
            if key not in r:
                raise ValueError(f"Запись {idx}: отсутствует обязательный ключ '{key}'")

        if type(r["id"]) is not int or r["id"] <= 0:
            raise ValueError(f"Запись {idx}: id должен быть положительным целым")
        if r["id"] in seen_ids:
            raise ValueError(f"Запись {idx}: дублирующийся id {r['id']}")
        seen_ids.add(r["id"])

        if type(r["title"]) is not str or not r["title"].strip():
            raise ValueError(f"Запись {idx}: title должен быть непустой строкой")
        
        if type(r["category"]) is not str or not r["category"].strip():
            raise ValueError(f"Запись {idx}: category должна быть непустой строкой")
        
        if type(r["amount"]) is not int or r["amount"] < 0:
            raise ValueError(f"Запись {idx}: amount должен быть целым числом >= 0")
        
        if type(r["completed"]) is not bool:
            raise ValueError(f"Запись {idx}: completed должен быть логическим (bool)")


def add_record(records, title, category, amount):
    """Добавляет новую запись, возвращает её ID."""
    new_id = max([r["id"] for r in records], default=0) + 1
    records.append({
        "id": new_id,
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False
    })
    return new_id


def find_records(records, query):
    """Поиск по подстроке названия без учёта регистра."""
    q = query.lower()
    return [r for r in records if q in r["title"].lower()]


def set_completed(records, record_id, completed):
    """Меняет статус. Возвращает True, если найдено, иначе False."""
    for r in records:
        if r["id"] == record_id:
            r["completed"] = completed
            return True
    return False


def delete_record(records, record_id):
    """Удаляет запись по ID. Возвращает True, если удалено, иначе False."""
    for i, r in enumerate(records):
        if r["id"] == record_id:
            del records[i]
            return True
    return False


def statistics(records):
    """Считает статистику. Не меняет исходный список."""
    total = len(records)
    completed = sum(1 for r in records if r["completed"])
    uncompleted = total - completed
    total_amount = sum(r["amount"] for r in records)

    by_category = {}
    for r in records:
        cat = r["category"].strip()
        by_category[cat] = by_category.get(cat, 0) + r["amount"]

    return {
        "total": total,
        "completed": completed,
        "uncompleted": uncompleted,
        "total_amount": total_amount,
        "by_category": dict(sorted(by_category.items()))
    }
