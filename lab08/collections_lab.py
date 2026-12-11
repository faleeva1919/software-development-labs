def word_counts(text):
    """Вернуть словарь частот слов после очистки текста."""
    counts = {}

    for word in text.lower().split():
        cleaned_word = word.strip(".,!?;:")
        if cleaned_word:
            counts[cleaned_word] = counts.get(cleaned_word, 0) + 1

    return counts


def sorted_word_counts(text):
    """Вернуть пары (слово, количество) в алфавитном порядке."""
    counts = word_counts(text)
    result = []

    for word in sorted(counts):
        result.append((word, counts[word]))

    return result


def common_topics(first, second):
    """Вернуть отсортированный список общих уникальных тем."""
    return sorted(set(first) & set(second))


def all_topics(first, second):
    """Вернуть отсортированный список всех уникальных тем."""
    return sorted(set(first) | set(second))


def totals_by_category(records):
    """Подсчитать сумму amount по каждой категории."""
    totals = {}

    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]

    return totals


def titles_in_category(records, category):
    """Вернуть названия книг указанной категории в исходном порядке."""
    titles = []

    for record in records:
        if record["category"] == category:
            titles.append(record["title"])

    return titles


def sorted_category_totals(records):
    """Дополнительно: пары (категория, сумма), по сумме убыванию, затем по названию."""
    totals = totals_by_category(records)
    return sorted(totals.items(), key=lambda item: (-item[1], item[0]))


def main():
    print("--- Частоты слов ---")
    text = input("Введите текст: ")
    for word, count in sorted_word_counts(text):
        print(f"{word}: {count}")
    if not word_counts(text):
        print("Нет слов")

    print("\n--- Учебные интересы ---")
    first_topics = input("Введите темы первого списка через пробел: ").lower().split()
    second_topics = input("Введите темы второго списка через пробел: ").lower().split()
    print("Общие темы:", common_topics(first_topics, second_topics))
    print("Все темы:", all_topics(first_topics, second_topics))

    print("\n--- Запись и кортеж ---")
    record = {"title": "Основы Python", "hours": 4}
    record["hours"] = 6
    record["completed"] = False
    print("Словарь записи:", record)
    pair = (record["title"], record["hours"])
    title, hours = pair
    print("Кортеж:", pair)
    print("Распакованные значения:", title, hours)

    print("\n--- Каталог книг ---")
    records = [
        {"title": "Python для начинающих", "category": "программирование", "amount": 5},
        {"title": "Алгоритмы", "category": "программирование", "amount": 3},
        {"title": "История России", "category": "история", "amount": 4},
        {"title": "Математика", "category": "учебная литература", "amount": 6},
        {"title": "История искусств", "category": "история", "amount": 2},
    ]

    totals = totals_by_category(records)
    print("Количество экземпляров по категориям:")
    for category in sorted(totals):
        print(f"{category}: {totals[category]}")

    search_category = input("Введите категорию для поиска книг: ").lower()
    print("Книги в категории:", titles_in_category(records, search_category))
    print("Дополнительная сортировка категорий:", sorted_category_totals(records))


if __name__ == "__main__":
    main()
