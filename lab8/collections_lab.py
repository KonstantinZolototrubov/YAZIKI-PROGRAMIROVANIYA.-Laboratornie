"""Практическая работа: коллекции Python.

Задачи 1–3 + индивидуальный вариант 10 (Печатные заказы,
amount — количество страниц).
"""

PUNCT = ".,!?;:"


def word_counts(text: str) -> dict[str, int]:
    """Словарь «слово → количество».

    Нижний регистр, разбиение по пробельным символам,
    удаление .,!?;: с краёв каждого слова, пустые результаты
    пропускаются. Пустой текст даёт {}.
    """
    counts: dict[str, int] = {}         
    for raw in text.lower().split():
        word = raw.strip(PUNCT)
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def sorted_word_pairs(counts: dict[str, int]) -> list[tuple[str, int]]:
    """Пары (слово, количество), отсортированные по алфавиту.

    Возвращает список, потому что dict/set не имеют гарантированного
    порядка; sorted(...) делает результат воспроизводимым.
    """
    return sorted(counts.items())


def print_word_pairs(counts: dict[str, int]) -> None:
    """Вывод пар «слово: количество» по алфавиту."""
    for word, count in sorted_word_pairs(counts):
        print(f"{word}: {count}")



def common_topics(first: list[str], second: list[str]) -> list[str]:
    """Отсортированный список общих тем (пересечение)."""
    return sorted(set(first) & set(second))


def all_topics(first: list[str], second: list[str]) -> list[str]:
    """Отсортированный список всех уникальных тем (объединение)."""
    return sorted(set(first) | set(second))



def demo_record() -> None:
    """Словарь-запись: изменение поля, добавление поля, кортеж, распаковка."""
    record = {"title": "Python", "hours": 40}
    record["hours"] = 60              
    record["completed"] = False       

    pair = (record["title"], record["hours"])   
    title, hours = pair                          
    print(f"Пара: {title!r}, {hours}")

    for key, value in record.items():
        print(f"  {key}: {value!r}")



def totals_by_category(records: list[dict]) -> dict[str, int]:
    """Сумма amount по категориям. Исходный список не меняется."""
    totals: dict[str, int] = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals


def titles_in_category(records: list[dict], category: str) -> list[str]:
    """Названия записей указанной категории в исходном порядке."""
    return [r["title"] for r in records if r["category"] == category]


def sorted_totals(records: list[dict]) -> list[tuple[str, int]]:
    """Пары (category, total): по убыванию суммы, затем по названию."""
    totals = totals_by_category(records)
    return sorted(totals.items(), key=lambda item: (-item[1], item[0]))



EXAMPLE_RECORDS = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]

VARIANT_RECORDS = [
    {"title": "Брошюра «Весна»",  "category": "брошюры", "amount": 12},
    {"title": "Каталог «Техника»", "category": "каталоги", "amount": 48},
    {"title": "Брошюра «Лето»",   "category": "брошюры", "amount": 8},
    {"title": "Визитки менеджера", "category": "визитки", "amount": 1},
    {"title": "Каталог «Мебель»",  "category": "каталоги", "amount": 36},
    {"title": "Брошюра «Осень»",  "category": "брошюры", "amount": 16},
    {"title": "Визитки директора", "category": "визитки", "amount": 1},
]



def _print_summary(records: list[dict]) -> None:
    totals = totals_by_category(records)
    if not totals:
        print("  (нет записей)")
        return
    for category in sorted(totals):     
        print(f"  {category}: {totals[category]}")


def interactive() -> None:
    print("== Задача 3: запись и пара ==")
    demo_record()

    print("\n== Вариант 10: сводка по категориям (по алфавиту) ==")
    _print_summary(VARIANT_RECORDS)

    print("\n== То же по убыванию суммы, затем по названию ==")
    for category, total in sorted_totals(VARIANT_RECORDS):
        print(f"  {category}: {total}")

    print("\n== Поиск по категории ==")
    query = input("Введите категорию: ").strip()
    print(f"«{query}» → {titles_in_category(VARIANT_RECORDS, query)}")


if __name__ == "__main__":
    interactive()
