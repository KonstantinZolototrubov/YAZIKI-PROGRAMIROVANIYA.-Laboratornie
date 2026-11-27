"""Проверки collections_lab.py."""

from collections_lab import (
    VARIANT_RECORDS,
    all_topics,
    common_topics,
    sorted_totals,
    sorted_word_pairs,
    titles_in_category,
    totals_by_category,
    word_counts,
)


def test_word_counts() -> None:
    assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
    assert word_counts("!!!") == {}
    assert word_counts("") == {}
    assert word_counts("  .a.  b!  ") == {"a": 1, "b": 1}
    print("word_counts: OK")


def test_sorted_word_pairs() -> None:
    counts = word_counts("SQL python PYTHON")
    assert sorted_word_pairs(counts) == [("python", 2), ("sql", 1)]
    print("sorted_word_pairs: OK")


def test_topics() -> None:
    assert common_topics(["python", "sql", "python"], ["sql", "git"]) == ["sql"]
    assert all_topics(["python", "sql", "python"], ["sql", "git"]) == [
        "git", "python", "sql",
    ]
    assert common_topics([], ["sql", "git"]) == []
    assert all_topics([], ["sql", "git"]) == ["git", "sql"]
    print("topics: OK")


def test_example_totals() -> None:
    records = [
        {"title": "A", "category": "основное", "amount": 4},
        {"title": "B", "category": "дополнительное", "amount": 2},
        {"title": "C", "category": "основное", "amount": 3},
    ]
    snapshot = [r.copy() for r in records]
    assert totals_by_category(records) == {"основное": 7, "дополнительное": 2}
    assert titles_in_category(records, "основное") == ["A", "C"]
    assert titles_in_category(records, "нет") == []
    assert totals_by_category([]) == {}
    assert records == snapshot
    print("example_totals: OK")


def test_variant_records() -> None:
    snapshot = [r.copy() for r in VARIANT_RECORDS]
    assert totals_by_category(VARIANT_RECORDS) == {
        "брошюры": 36, "каталоги": 84, "визитки": 2,
    }
    assert titles_in_category(VARIANT_RECORDS, "брошюры") == [
        "Брошюра «Весна»",
        "Брошюра «Лето»",
        "Брошюра «Осень»",
    ]
    assert titles_in_category(VARIANT_RECORDS, "нет такой") == []
    assert VARIANT_RECORDS == snapshot
    print("variant_records: OK")


def test_sorted_totals() -> None:
    example = [
        {"title": "A", "category": "основное", "amount": 4},
        {"title": "B", "category": "дополнительное", "amount": 2},
        {"title": "C", "category": "основное", "amount": 3},
    ]
    assert sorted_totals(example) == [("основное", 7), ("дополнительное", 2)]
    tie = [
        {"title": "X", "category": "б", "amount": 1},
        {"title": "Y", "category": "а", "amount": 1},
    ]
    assert sorted_totals(tie) == [("а", 1), ("б", 1)]
    print("sorted_totals: OK")


def run_all() -> None:
    test_word_counts()
    test_sorted_word_pairs()
    test_topics()
    test_example_totals()
    test_variant_records()
    test_sorted_totals()
    print("\nВсе проверки пройдены.")


if __name__ == "__main__":
    run_all()
