def sum_digits(number):
    """Вернуть сумму цифр модуля целого числа."""
    number = abs(number)
    total = 0

    while number > 0:
        total += number % 10
        number //= 10

    return total


def average(numbers):
    """Вернуть среднее значение списка или None для пустого списка."""
    if len(numbers) == 0:
        return None

    return sum(numbers) / len(numbers)


def normalize_text(text):
    """Привести текст к нижнему регистру и нормализовать пробелы."""
    return " ".join(text.lower().split())


def select_numbers(numbers, threshold):
    """Выбрать числа меньше порога (индивидуальный вариант 2)."""
    selected = []

    for number in numbers:
        if number < threshold:
            selected.append(number)

    return selected


def is_palindrome(text):
    """Дополнительно: проверить палиндром по правилам лабораторной №5."""
    normalized = normalize_text(text).replace(" ", "")

    if normalized == "":
        return False

    return normalized == normalized[::-1]
