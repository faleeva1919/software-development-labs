"""Чтение и запись JSON для проекта «Список книг для чтения»."""

import json
from pathlib import Path

from logic import validate_records


def load_records(path):
    """Загружает и проверяет JSON; отсутствующий файл создаёт логически пустой список.

    FileNotFoundError возвращается вызывающему коду для отдельной обработки.
    Повреждённые JSON, кодировка и структура не исправляются автоматически.
    """
    path = Path(path)
    with path.open("r", encoding="utf-8") as file:
        records = json.load(file)
    validate_records(records)
    return records


def save_records(path, records):
    """Проверяет записи и безопасно сохраняет UTF-8 JSON через временный файл.

    Исходный файл заменяется только после успешной записи временного файла.
    """
    validate_records(records)
    path = Path(path)
    temporary_path = path.with_name(path.name + ".tmp")
    try:
        with temporary_path.open("w", encoding="utf-8") as file:
            json.dump(records, file, ensure_ascii=False, indent=4)
            file.write("\n")
        temporary_path.replace(path)
    except Exception:
        try:
            if temporary_path.exists():
                temporary_path.unlink()
        except OSError:
            pass
        raise
