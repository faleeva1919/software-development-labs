import json
from pathlib import Path
from tempfile import TemporaryDirectory

from analysis import (
    completion_counts,
    select_tasks,
    top_users,
    validate_todos,
)

sample = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]

# Проверка учебного набора
assert validate_todos(sample) == sample
counts = completion_counts(sample)
assert counts == {5: 2, 10: 2}
assert top_users(counts) == [5, 10]
leader_tasks = [
    todo for todo in sample
    if todo["userId"] in top_users(counts) and todo["completed"]
]
assert [todo["id"] for todo in leader_tasks] == [1, 3, 4, 5]

# Пустой набор и отсутствие завершённых задач
assert validate_todos([]) == []
assert completion_counts([]) == {}
assert top_users({}) == []
only_incomplete = [
    {"id": 1, "userId": 7, "title": "Задача", "completed": False},
    {"id": 2, "userId": 8, "title": "Другая", "completed": False},
]
assert completion_counts(only_incomplete) == {7: 0, 8: 0}
assert top_users(completion_counts(only_incomplete)) == []

# Один лидер и несколько лидеров с одинаковым результатом
assert top_users({4: 3, 2: 1}) == [4]
assert top_users({4: 2, 2: 2, 9: 1}) == [2, 4]

# Индивидуальный вариант 2: завершённые задачи пользователя
assert [task["id"] for task in select_tasks(sample, 5)] == [1, 5]
assert select_tasks(sample, 999) == []
assert select_tasks([], 5) == []
assert select_tasks(only_incomplete, 7) == []

# Проверка, что исходные данные не изменяются
saved_sample = [record.copy() for record in sample]
select_tasks(sample, 5)
assert sample == saved_sample

# Невалидные структуры
invalid_cases = [
    {},
    [1],
    [{"userId": 5, "title": "X", "completed": True}],
    [{"id": 0, "userId": 5, "title": "X", "completed": True}],
    [{"id": True, "userId": 5, "title": "X", "completed": True}],
    [{"id": 1, "userId": False, "title": "X", "completed": True}],
    [{"id": 1, "userId": 5, "title": "   ", "completed": True}],
    [{"id": 1, "userId": 5, "title": "X", "completed": "false"}],
    [
        {"id": 1, "userId": 5, "title": "X", "completed": True},
        {"id": 1, "userId": 6, "title": "Y", "completed": False},
    ],
]
for invalid_data in invalid_cases:
    try:
        validate_todos(invalid_data)
    except ValueError:
        pass
    else:
        assert False, f"Ожидался ValueError для {invalid_data!r}"

# JSON round-trip
with TemporaryDirectory() as directory:
    path = Path(directory) / "todos.json"
    path.write_text(json.dumps(sample, ensure_ascii=False), encoding="utf-8")
    restored = json.loads(path.read_text(encoding="utf-8"))
    assert restored == sample
    assert validate_todos(restored) == sample

print("Все автоматические проверки пройдены")
