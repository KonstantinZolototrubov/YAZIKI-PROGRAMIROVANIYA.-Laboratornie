import json
from pathlib import Path
from logic import validate_records

def load_records(path):
    """Загружает и валидирует JSON. Если файла нет — возвращает []."""
    file_path = Path(path)
    if not file_path.exists():
        return []

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    validate_records(data)
    return data

def save_records(path, records):
    """Сохраняет список записей в JSON."""
    file_path = Path(path)
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
