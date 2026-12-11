import csv
from pathlib import Path


def read_matrix(path):
    """Прочитать прямоугольную целочисленную матрицу из UTF-8 файла."""
    path = Path(path)

    with open(path, "r", encoding="utf-8") as file:
        content = file.read()

    lines = content.splitlines()

    if not lines:
        raise ValueError("Строка 1: файл пуст, отсутствует заголовок")

    header = lines[0].split()
    if len(header) != 2:
        raise ValueError("Строка 1: заголовок должен содержать два целых числа")

    try:
        rows_count = int(header[0])
        columns_count = int(header[1])
    except ValueError:
        raise ValueError("Строка 1: размеры таблицы должны быть целыми числами")

    if rows_count <= 0 or columns_count <= 0:
        raise ValueError("Строка 1: количество строк и столбцов должно быть положительным")

    expected_line_count = rows_count + 1

    if len(lines) < expected_line_count:
        missing_line = len(lines) + 1
        raise ValueError(
            f"Строка {missing_line}: отсутствует строка данных; "
            f"ожидалось строк данных: {rows_count}"
        )

    if len(lines) > expected_line_count:
        extra_line = expected_line_count + 1
        raise ValueError(f"Строка {extra_line}: обнаружена лишняя строка")

    matrix = []

    for line_index in range(1, expected_line_count):
        line_number = line_index + 1
        parts = lines[line_index].split()

        if len(parts) != columns_count:
            raise ValueError(
                f"Строка {line_number}: ожидалось {columns_count} чисел, "
                f"получено {len(parts)}"
            )

        row = []
        for part in parts:
            try:
                row.append(int(part))
            except ValueError:
                raise ValueError(
                    f"Строка {line_number}: значение {part!r} не является целым числом"
                )

        matrix.append(row)

    return matrix


def selected_sum(matrix):
    """Вариант 2: вернуть сумму отрицательных элементов матрицы."""
    total = 0

    for row in matrix:
        for number in row:
            if number < 0:
                total += number

    return total


def export_matrix_csv(matrix, path):
    """Дополнительно: сохранить матрицу в CSV стандартным модулем csv."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(matrix)
