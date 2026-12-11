from table import column_sums, diagonal_pattern, row_sums, transform

# Суммы для прямоугольной матрицы 2 x 3
matrix = [[1, 2, 3], [4, 5, 6]]
saved_matrix = [row.copy() for row in matrix]
assert row_sums(matrix) == [6, 15]
assert column_sums(matrix) == [5, 7, 9]
assert matrix == saved_matrix

# Матрица 1 x 1
assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]

# Матрица из одного столбца
one_column = [[1], [-1], [0]]
assert row_sums(one_column) == [1, -1, 0]
assert column_sums(one_column) == [0]

# Пустая матрица
assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

# Диагональный узор
assert diagonal_pattern(3) == [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0],
]

#вариант 2: положительные заменить единицами
source = [[-2, 0, 3], [4, -5, 6]]
saved_source = [row.copy() for row in source]
result = transform(source)
assert result == [[-2, 0, 1], [1, -5, 1]]
assert source == saved_source

# Копия независима от исходной матрицы
result[0][0] = 100
assert source[0][0] == -2

print("Все автоматические проверки пройдены")
