def validate_todos(data):
    """Проверить структуру списка задач; при ошибке выбросить ValueError."""
    if type(data) is not list:
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()

    for index, todo in enumerate(data):
        record_number = index + 1

        if type(todo) is not dict:
            raise ValueError(f"Запись {record_number}: ожидался объект")

        for field in ("id", "userId", "title", "completed"):
            if field not in todo:
                raise ValueError(f"Запись {record_number}: отсутствует поле {field!r}")

        if type(todo["id"]) is not int or todo["id"] <= 0:
            raise ValueError(f"Запись {record_number}: id должен быть положительным целым числом")

        if type(todo["userId"]) is not int or todo["userId"] <= 0:
            raise ValueError(f"Запись {record_number}: userId должен быть положительным целым числом")

        if todo["id"] in seen_ids:
            raise ValueError(f"Запись {record_number}: id {todo['id']} повторяется")
        seen_ids.add(todo["id"])

        if not isinstance(todo["title"], str) or not todo["title"].strip():
            raise ValueError(f"Запись {record_number}: title должен быть непустой строкой")

        if type(todo["completed"]) is not bool:
            raise ValueError(f"Запись {record_number}: completed должен быть логическим значением")

    return data


def completion_counts(todos):
    """Подсчитать выполненные задачи для каждого встречающегося пользователя."""
    counts = {}

    for todo in todos:
        user_id = todo["userId"]
        if user_id not in counts:
            counts[user_id] = 0
        if todo["completed"]:
            counts[user_id] += 1

    return counts


def top_users(counts):
    """Вернуть всех лидеров; при пустом словаре или нулевом максимуме — []."""
    if not counts:
        return []

    maximum = max(counts.values())
    if maximum == 0:
        return []

    return sorted(user_id for user_id, count in counts.items() if count == maximum)


def select_tasks(todos, user_id, parameter=None):
    """Вариант 2: выбрать завершённые задачи указанного пользователя."""
    selected = []

    for todo in todos:
        if todo["userId"] == user_id and todo["completed"] is True:
            selected.append(todo)

    return selected
