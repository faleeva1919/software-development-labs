import json
from pathlib import Path

from analysis import completion_counts, select_tasks, top_users, validate_todos


def read_positive_integer():
    """Повторять ввод, пока не будет введено положительное целое число."""
    while True:
        value = input("Введите положительный целый user_id: ")

        try:
            number = int(value)
        except ValueError:
            print("Ошибка: нужно ввести целое число")
            continue

        if number <= 0:
            print("Ошибка: user_id должен быть больше нуля")
            continue

        return number


def load_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(data, path):
    temporary_path = path.with_name(path.stem + ".tmp" + path.suffix)
    with open(temporary_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.write("\n")
    temporary_path.replace(path)


def main():
    folder = Path(__file__).resolve().parent
    input_path = folder / "todos.json"
    leaders_path = folder / "leaders.json"
    selected_path = folder / "selected.json"

    try:
        todos = validate_todos(load_json(input_path))

        counts = completion_counts(todos)
        leaders = top_users(counts)
        leader_tasks = [
            todo for todo in todos
            if todo["userId"] in leaders and todo["completed"] is True
        ]

        user_id = read_positive_integer()
        selected_tasks = select_tasks(todos, user_id)

        # Записываем результаты только после успешного чтения и проверки входа.
        save_json(leader_tasks, leaders_path)
        save_json(selected_tasks, selected_path)

        print("\nКоличество выполненных задач:", counts)
        print("Лидеры:", leaders)
        print("ID завершённых задач лидеров:", [todo["id"] for todo in leader_tasks])
        print(f"Завершённые задачи пользователя {user_id}:",
              [todo["id"] for todo in selected_tasks])
        print("Результаты сохранены в leaders.json и selected.json")

    except FileNotFoundError:
        print(f"Ошибка: файл не найден: {input_path.name}")
    except UnicodeError:
        print("Ошибка: файл должен быть сохранён в кодировке UTF-8")
    except json.JSONDecodeError as error:
        print(f"Ошибка JSON: строка {error.lineno}, столбец {error.colno}: {error.msg}")
    except ValueError as error:
        print("Ошибка структуры данных:", error)
    except OSError as error:
        print("Ошибка доступа или работы с файлом:", error)


if __name__ == "__main__":
    main()
