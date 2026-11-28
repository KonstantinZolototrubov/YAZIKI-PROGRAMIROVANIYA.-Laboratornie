import json
from tempfile import TemporaryDirectory
from pathlib import Path
from storage import load_records, save_records

def test_storage():
    with TemporaryDirectory() as d:
        path = Path(d) / "test_data.json"

        assert load_records(path) == []

        data = [{"id": 1, "title": "А", "category": "Б", "amount": 1, "completed": True}]
        save_records(path, data)
        
        loaded = load_records(path)
        assert loaded == data

        with open(path, "w", encoding="utf-8") as f:
            f.write("[{")
        
        try:
            load_records(path)
            assert False, "JSONDecodeError не пойман"
        except json.JSONDecodeError:
            pass

        with open(path, "w", encoding="utf-8") as f:
            json.dump([{"id": "abc"}], f)
        
        try:
            load_records(path)
            assert False, "ValueError не пойман"
        except ValueError:
            pass

    print("Все тесты хранения пройдены!")

if __name__ == "__main__":
    test_storage()
