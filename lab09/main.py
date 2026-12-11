from table import column_sums, diagonal_pattern, row_sums, transform


def read_matrix():
    rows_count = int(input("Количество строк: "))
    while rows_count <= 0:
        print("Количество строк должно быть положительным")
        rows_count = int(input("Количество строк: "))

    columns_count = int(input("Количество столбцов: "))
    while columns_count <= 0:
        print("Количество столбцов должно быть положительным")
        columns_count = int(input("Количество столбцов: "))

    matrix = []

    for row_index in range(rows_count):
        row = [int(part) for part in input(
            f"Введите {columns_count} чисел для строки {row_index + 1}: "
        ).split()]

        while len(row) != columns_count:
            print(f"Нужно ввести ровно {columns_count} чисел")
            row = [int(part) for part in input(
                f"Повторите строку {row_index + 1}: "
            ).split()]

        matrix.append(row)

    return matrix


def print_matrix(matrix):
    for row in matrix:
        print(*row)


def main():
    matrix = read_matrix()

    print("\nИсходная матрица:")
    print_matrix(matrix)

    print("Суммы строк:", row_sums(matrix))
    print("Суммы столбцов:", column_sums(matrix))

    transformed = transform(matrix)
    print("\nПреобразованная матрица (положительные числа заменены единицами):")
    print_matrix(transformed)

    size = int(input("\nВведите положительный размер диагонального узора: "))
    while size <= 0:
        print("Размер должен быть положительным")
        size = int(input("Введите положительный размер диагонального узора: "))

    pattern = diagonal_pattern(size)
    print("Диагональный узор:")
    print_matrix(pattern)


if __name__ == "__main__":
    main()
