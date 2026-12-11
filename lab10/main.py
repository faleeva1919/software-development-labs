from pathlib import Path

from files_lab import export_matrix_csv, read_matrix, selected_sum
from table import column_sums, row_sums


def read_positive_integer():
    """Повторять ввод, пока пользователь не введёт целое число больше нуля."""
    while True:
        value = input("Введите положительное целое число: ")

        try:
            number = int(value)
        except ValueError:
            print("Ошибка: нужно ввести целое число")
            continue

        if number <= 0:
            print("Ошибка: число должно быть больше нуля")
            continue

        return number


def main():
    folder = Path(__file__).resolve().parent
    matrix_path = folder / "matrix.txt"
    report_path = folder / "report.txt"
    temporary_report_path = folder / "report.tmp"
    csv_path = folder / "matrix.csv"

    # Задание 1
    print("--- Надёжный ввод ---")
    positive_number = read_positive_integer()
    print("Получено число:", positive_number)


    try:
        matrix = read_matrix(matrix_path)
        rows = row_sums(matrix)
        columns = column_sums(matrix)
        variant_result = selected_sum(matrix)

        report_text = (
            f"Суммы строк: {' '.join(map(str, rows))}\n"
            f"Суммы столбцов: {' '.join(map(str, columns))}\n"
            f"Результат варианта: {variant_result}\n"
        )


        with open(temporary_report_path, "w", encoding="utf-8") as file:
            file.write(report_text)
        temporary_report_path.replace(report_path)

        # Дополнительное задание: экспорт таблицы в CSV.
        export_matrix_csv(matrix, csv_path)

        print("\nМатрица успешно прочитана:")
        for row in matrix:
            print(*row)
        print("Отчёт сохранён:", report_path.name)
        print("CSV сохранён:", csv_path.name)

    except FileNotFoundError:
        print(f"Ошибка: входной файл не найден: {matrix_path.name}")
    except UnicodeError:
        print("Ошибка: входной файл имеет неверную кодировку; требуется UTF-8")
    except ValueError as error:
        print("Ошибка формата матрицы:", error)
    except OSError as error:
        print("Ошибка доступа или работы с файлом:", error)


if __name__ == "__main__":
    main()
