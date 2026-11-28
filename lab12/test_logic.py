from logic import validate_records, add_record, find_records, set_completed, delete_record, statistics

def test_logic():

    valid_data = [
        {"id": 1, "title": "А", "category": "Б", "amount": 10, "completed": False}
    ]
    validate_records(valid_data)
    validate_records([])
    
    invalid_cases = [
        {},
        [{"id": True, "title": "А", "category": "Б", "amount": 10, "completed": False}], # bool вместо int
        [{"id": 1, "title": "", "category": "Б", "amount": 10, "completed": False}], # пустой title
        [{"id": 1, "title": "А", "category": "Б", "amount": -1, "completed": False}], # отрицательный amount
        [{"id": 1, "title": "А", "category": "Б", "amount": 10, "completed": "false"}], # строка вместо bool
        [{"id": 1, "title": "А", "category": "Б", "amount": 10, "completed": False}, {"id": 1, "title": "В", "category": "Г", "amount": 5, "completed": True}] # дубликат ID
    ]
    
    for case in invalid_cases:
        try:
            validate_records(case)
            assert False, f"Ошибка не поймана для: {case}"
        except ValueError:
            pass


    records = []
    id1 = add_record(records, "  Тест  ", "  Категория  ", 5)
    assert id1 == 1
    assert records[0]["title"] == "Тест"
    assert records[0]["category"] == "Категория"
    assert records[0]["completed"] is False
    
    id2 = add_record(records, "Другой", "Категория", 10)
    assert id2 == 2

    assert delete_record(records, 1) is True
    assert delete_record(records, 1) is False
    id3 = add_record(records, "Новый", "Другое", 3)
    assert id3 == 3

    assert len(find_records(records, "ДРУГ")) == 1
    assert len(find_records(records, "нет")) == 0

    assert set_completed(records, 2, True) is True
    assert records[0]["completed"] is True
    assert set_completed(records, 99, True) is False

    stats = statistics(records)
    assert stats["total"] == 2
    assert stats["completed"] == 1
    assert stats["uncompleted"] == 1
    assert stats["total_amount"] == 13
    assert stats["by_category"] == {"Другое": 3, "Категория": 10}

    print("Все тесты логики пройдены!")

if __name__ == "__main__":
    test_logic()
