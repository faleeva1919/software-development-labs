from collections_lab import (
    all_topics,
    common_topics,
    sorted_category_totals,
    sorted_word_counts,
    titles_in_category,
    totals_by_category,
    word_counts,
)

# Частоты слов
assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert word_counts("") == {}
assert sorted_word_counts("SQL Python python") == [
    ("python", 2),
    ("sql", 1),
]

# Учебные интересы
first = ["python", "sql", "python"]
second = ["sql", "git"]
assert common_topics(first, second) == ["sql"]
assert all_topics(first, second) == ["git", "python", "sql"]
assert common_topics([], second) == []
assert all_topics([], second) == ["git", "sql"]

# Каталог книг - индивидуальный вариант 2
records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]
saved_records = [record.copy() for record in records]

assert totals_by_category(records) == {
    "основное": 7,
    "дополнительное": 2,
}
assert titles_in_category(records, "основное") == ["A", "C"]
assert titles_in_category(records, "нет") == []
assert totals_by_category([]) == {}
assert records == saved_records

# Дополнительная сортировка: сумма по убыванию, затем название
assert sorted_category_totals(records) == [
    ("основное", 7),
    ("дополнительное", 2),
]

print("Все автоматические проверки пройдены")
