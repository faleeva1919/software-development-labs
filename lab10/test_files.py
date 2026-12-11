from pathlib import Path
from tempfile import TemporaryDirectory

from files_lab import export_matrix_csv, read_matrix, selected_sum


def expect_value_error(path, expected_text=None):
    try:
        read_matrix(path)
    except ValueError as error:
        if expected_text is not None:
            assert expected_text in str(error)
    else:
        assert False, "Ошибка не обнаружена"


with TemporaryDirectory() as directory:
    folder = Path(directory)
    path = folder / "matrix.txt"

    # Корректная матрица из методички
    path.write_text("2 3\n1 -2 3\n4 0 -6\n", encoding="utf-8")
    matrix = read_matrix(path)
    assert matrix == [[1, -2, 3], [4, 0, -6]]
    assert selected_sum(matrix) == -8

    # Одна ячейка со значением 0
    path.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(path) == [[0]]

    # Пустой файл
    path.write_text("", encoding="utf-8")
    expect_value_error(path, "Строка 1")

    # Неверный заголовок
    path.write_text("0 3\n", encoding="utf-8")
    expect_value_error(path, "Строка 1")

    path.write_text("1 x\n1\n", encoding="utf-8")
    expect_value_error(path, "Строка 1")

    # Неверное количество чисел в строке 2
    path.write_text("1 2\n1\n", encoding="utf-8")
    expect_value_error(path, "Строка 2")

    # Нечисловая ячейка в строке 2
    path.write_text("1 2\n1 x\n", encoding="utf-8")
    expect_value_error(path, "Строка 2")

    # Недостаточно строк данных
    path.write_text("2 1\n7\n", encoding="utf-8")
    expect_value_error(path, "Строка 3")

    # Лишняя строка
    path.write_text("1 1\n7\n8\n", encoding="utf-8")
    expect_value_error(path, "Строка 3")

    # Пустая строка после корректной матрицы — лишняя строка
    path.write_text("1 1\n7\n\n", encoding="utf-8")
    expect_value_error(path, "Строка 3")

    # Отсутствующий путь сохраняет FileNotFoundError
    missing_path = folder / "missing.txt"
    try:
        read_matrix(missing_path)
    except FileNotFoundError:
        pass
    else:
        assert False, "Ожидался FileNotFoundError"

    # Дополнительный CSV-экспорт
    csv_path = folder / "matrix.csv"
    export_matrix_csv([[1, -2], [3, 4]], csv_path)
    with open(csv_path, "r", encoding="utf-8", newline="") as csv_file:
        assert csv_file.read() == "1,-2\r\n3,4\r\n"

print("Все автоматические проверки пройдены")
