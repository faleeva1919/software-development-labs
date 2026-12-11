from functions import average, normalize_text, select_numbers, sum_digits


def main():
    number = int(input("Введите целое число: "))
    print("Сумма цифр числа:", sum_digits(number))

    numbers_text = input("Введите целые числа через пробел: ")
    numbers = []

    for part in numbers_text.split():
        numbers.append(int(part))

    result_average = average(numbers)

    if result_average is None:
        print("Среднее: Нет данных")
    else:
        print(f"Среднее: {result_average:.2f}")

    text = input("Введите произвольный текст: ")
    print("Нормализованный текст:", normalize_text(text))

    threshold = int(input("Введите целый неотрицательный порог: "))
    selected = select_numbers(numbers, threshold)
    print("Числа меньше порога:", selected)


if __name__ == "__main__":
    main()
