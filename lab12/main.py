"""Консольное приложение «Список книг для чтения» (вариант 2)."""

import json
from pathlib import Path

from logic import add_record, delete_record, find_records, set_completed, statistics
from storage import load_records, save_records

DATA_FILE = Path(__file__).with_name("data.json")
UNIT = "стр."


def read_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Поле не должно быть пустым. Повторите ввод.")


def read_nonnegative_integer(prompt):
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
        except ValueError:
            print("Введите целое число.")
            continue
        if number < 0:
            print("Число не должно быть отрицательным.")
            continue
        return number


def read_record_id(prompt="Введите ID: "):
    while True:
        value = input(prompt).strip()
        try:
            record_id = int(value)
        except ValueError:
            print("ID должен быть целым числом.")
            continue
        if record_id <= 0:
            print("ID должен быть положительным.")
            continue
        return record_id


def print_records(records):
    if not records:
        print("Нет записей")
        return
    print("\n--- Список книг ---")
    for record in sorted(records, key=lambda item: item["id"]):
        status = "прочитана" if record["completed"] else "не прочитана"
        print(
            f'ID: {record["id"]} | {record["title"]} | '
            f'Категория: {record["category"]} | '
            f'{record["amount"]} {UNIT} | Статус: {status}'
        )


def add_book(records):
    print("\n--- Добавление книги ---")
    title = read_nonempty("Название книги: ")
    category = read_nonempty("Категория: ")
    amount = read_nonnegative_integer("Количество страниц: ")
    record = add_record(records, title, category, amount)
    print(f'Книга добавлена. ID: {record["id"]}')


def search_books(records):
    print("\n--- Поиск книг ---")
    query = read_nonempty("Введите часть названия: ")
    matches = find_records(records, query)
    if matches:
        print_records(matches)
    else:
        print("Ничего не найдено.")


def change_status(records):
    print("\n--- Изменение статуса ---")
    record_id = read_record_id()
    status = input("Установить статус (1 — прочитана, 0 — не прочитана): ").strip()
    if status not in ("1", "0"):
        print("Введите 1 или 0. Статус не изменён.")
        return
    success = set_completed(records, record_id, status == "1")
    if success:
        print("Статус изменён.")
    else:
        print("Запись с таким ID не найдена.")


def remove_book(records):
    print("\n--- Удаление книги ---")
    record_id = read_record_id()
    if not any(record["id"] == record_id for record in records):
        print("Запись с таким ID не найдена.")
        return
    confirmation = input("Подтвердите удаление (да): ").strip().casefold()
    if confirmation == "да":
        delete_record(records, record_id)
        print("Запись удалена.")
    else:
        print("Удаление отменено.")


def show_statistics(records):
    result = statistics(records)
    print("\n--- Статистика ---")
    print("Всего книг:", result["total"])
    print("Прочитано:", result["completed"])
    print("Не прочитано:", result["not_completed"])
    print(f'Всего страниц: {result["amount"]}')
    print("Страницы по категориям:")
    if not result["by_category"]:
        print("Нет данных")
    else:
        for category, amount in result["by_category"].items():
            print(f"{category}: {amount} {UNIT}")


def save_with_message(records):
    try:
        save_records(DATA_FILE, records)
    except (OSError, ValueError, TypeError) as error:
        print(f"Не удалось сохранить данные: {error}")
        return False
    print("Данные успешно сохранены.")
    return True


def print_menu():
    print(
        "\n===== СПИСОК КНИГ ДЛЯ ЧТЕНИЯ =====\n"
        "1. Показать записи\n"
        "2. Добавить запись\n"
        "3. Найти записи\n"
        "4. Изменить статус\n"
        "5. Удалить запись\n"
        "6. Показать статистику\n"
        "7. Сохранить данные\n"
        "8. Выйти"
    )


def main():
    try:
        records = load_records(DATA_FILE)
        print(f"Загружено записей: {len(records)}")
    except FileNotFoundError:
        records = []
        print("Файл data.json не найден. Начинаем с пустого списка.")
    except (json.JSONDecodeError, UnicodeError, ValueError, OSError) as error:
        print(f"Не удалось загрузить data.json: {error}")
        print("Запуск прекращён. Исходный файл не изменён.")
        return

    while True:
        print_menu()
        command = input("Выберите пункт меню: ").strip()

        if command == "1":
            print_records(records)
        elif command == "2":
            add_book(records)
        elif command == "3":
            search_books(records)
        elif command == "4":
            change_status(records)
        elif command == "5":
            remove_book(records)
        elif command == "6":
            show_statistics(records)
        elif command == "7":
            save_with_message(records)
        elif command == "8":
            while True:
                answer = input("Сохранить текущие данные перед выходом? (да/нет): ").strip().casefold()
                if answer == "да":
                    if save_with_message(records):
                        print("До свидания!")
                        return
                    break
                if answer == "нет":
                    print("Выход без сохранения. До свидания!")
                    return
                print("Введите «да» или «нет».")
        else:
            print("Неверная команда. Выберите пункт от 1 до 8.")


if __name__ == "__main__":
    main()
