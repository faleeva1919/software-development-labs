"""Логика проекта «Список книг для чтения» (вариант 2).

Функции этого модуля не взаимодействуют с пользователем и файлами.
"""

REQUIRED_KEYS = ("id", "title", "category", "amount", "completed")


def validate_records(records):
    """Проверяет весь список записей; возвращает True или возбуждает ValueError.

    Проверяются обязательные поля и их строгие типы. Дополнительные поля
    разрешены и сохраняются без обработки.
    """
    if not isinstance(records, list):
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"Запись №{index} должна быть объектом")

        missing = [key for key in REQUIRED_KEYS if key not in record]
        if missing:
            raise ValueError(
                f"Запись №{index}: отсутствуют обязательные поля: {', '.join(missing)}"
            )

        record_id = record["id"]
        if type(record_id) is not int or record_id <= 0:
            raise ValueError(f"Запись №{index}: id должен быть положительным целым числом")
        if record_id in seen_ids:
            raise ValueError(f"Повторяется ID {record_id}")
        seen_ids.add(record_id)

        for key in ("title", "category"):
            value = record[key]
            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"Запись №{index}: поле {key} должно быть непустой строкой"
                )

        amount = record["amount"]
        if type(amount) is not int or amount < 0:
            raise ValueError(
                f"Запись №{index}: amount должен быть целым числом не меньше нуля"
            )

        if type(record["completed"]) is not bool:
            raise ValueError(f"Запись №{index}: completed должен быть bool")

    return True


def add_record(records, title, category, amount):
    """Добавляет книгу, изменяя исходный список; возвращает созданную запись.

    Название и категория обрезаются по краям. ID равен max существующих ID + 1,
    а для пустого списка равен 1.
    """
    title = title.strip() if isinstance(title, str) else ""
    category = category.strip() if isinstance(category, str) else ""
    if not title:
        raise ValueError("Название не должно быть пустым")
    if not category:
        raise ValueError("Категория не должна быть пустой")
    if type(amount) is not int or amount < 0:
        raise ValueError("Количество страниц должно быть целым числом не меньше нуля")

    new_id = max((record["id"] for record in records), default=0) + 1
    record = {
        "id": new_id,
        "title": title,
        "category": category,
        "amount": amount,
        "completed": False,
    }
    records.append(record)
    return record


def find_records(records, query):
    """Возвращает новый список совпадений по подстроке названия без учёта регистра.

    Исходный список не изменяется.
    """
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Поисковый запрос не должен быть пустым")
    normalized_query = query.strip().casefold()
    return [
        record for record in records
        if normalized_query in record["title"].casefold()
    ]


def set_completed(records, record_id, completed):
    """Устанавливает статус по ID; True при успехе, False при неизвестном ID."""
    if type(completed) is not bool:
        raise ValueError("Статус должен быть True или False")
    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True
    return False


def delete_record(records, record_id):
    """Удаляет запись по ID; True при успехе, False если ID не найден."""
    for index, record in enumerate(records):
        if record["id"] == record_id:
            del records[index]
            return True
    return False


def statistics(records):
    """Возвращает статистику, не изменяя исходный список."""
    category_totals = {}
    completed_count = 0
    total_amount = 0

    for record in records:
        category = record["category"].strip()
        category_totals[category] = category_totals.get(category, 0) + record["amount"]
        total_amount += record["amount"]
        if record["completed"]:
            completed_count += 1

    return {
        "total": len(records),
        "completed": completed_count,
        "not_completed": len(records) - completed_count,
        "amount": total_amount,
        "by_category": dict(sorted(category_totals.items(), key=lambda item: item[0].casefold())),
    }
