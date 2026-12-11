from functions import (
    average,
    is_palindrome,
    normalize_text,
    select_numbers,
    sum_digits,
)

# Проверки sum_digits()
assert sum_digits(0) == 0
assert sum_digits(507) == 12
assert sum_digits(-507) == 12
assert sum_digits(9) == 9

# Проверки average()
assert average([]) is None
assert average([2, 4, 6]) == 4
assert abs(average([1, 2]) - 1.5) < 1e-9
original_for_average = [2, 4, 6]
average(original_for_average)
assert original_for_average == [2, 4, 6]

# Проверки normalize_text()
assert normalize_text("  ПРИВЕТ   Мир  ") == "привет мир"
assert normalize_text("   ") == ""
assert normalize_text("Python") == "python"

# Проверки select_numbers() — вариант 2: меньше порога
source = [-5, 0, 2, 5]
saved_source = source.copy()
assert select_numbers(source, 2) == [-5, 0]
assert source == saved_source

# Пустой список и отсутствие совпадений
assert select_numbers([], 2) == []
assert select_numbers([2, 5, 8], 2) == []

# Граница условия: число, равное порогу, не выбирается
assert select_numbers([-1, 1, 2, 3], 2) == [-1, 1]

# Повторы сохраняются, исходный порядок сохраняется
assert select_numbers([3, -2, -2, 1, -2], 2) == [-2, -2, 1, -2]

# Дополнительная функция is_palindrome()
assert is_palindrome("А роза упала на лапу Азора") is True
assert is_palindrome("а    ") is True
assert is_palindrome("   ") is False
assert is_palindrome("А!") is False

print("Все автоматические проверки пройдены")
