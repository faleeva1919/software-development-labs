def row_sums(matrix):
    """Вернуть суммы элементов каждой строки."""
    result = []

    for row in matrix:
        result.append(sum(row))

    return result


def column_sums(matrix):
    """Вернуть суммы элементов каждого столбца прямоугольной матрицы."""
    if len(matrix) == 0:
        return []

    columns = len(matrix[0])
    result = []

    for column in range(columns):
        total = 0
        for row in range(len(matrix)):
            total += matrix[row][column]
        result.append(total)

    return result


def diagonal_pattern(size):
    """Создать квадратный узор: 0 на диагонали, 1 выше, 2 ниже."""
    matrix = []

    for row in range(size):
        current_row = []
        for column in range(size):
            if row == column:
                current_row.append(0)
            elif row < column:
                current_row.append(1)
            else:
                current_row.append(2)
        matrix.append(current_row)

    return matrix


def transform(matrix):
    """Вариант 2 лабораторной №9: положительные элементы заменить единицами."""
    result = []

    for row in matrix:
        new_row = []
        for number in row:
            if number > 0:
                new_row.append(1)
            else:
                new_row.append(number)
        result.append(new_row)

    return result
