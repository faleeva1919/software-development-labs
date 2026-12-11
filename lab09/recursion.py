def factorial_recursive(number):
    """Вычислить факториал рекурсивно для числа от 0 до 20."""
    if number == 0:
        return 1
    return number * factorial_recursive(number - 1)


def factorial_iterative(number):
    """Вычислить факториал циклом для числа от 0 до 20."""
    result = 1

    for value in range(1, number + 1):
        result *= value

    return result


if __name__ == "__main__":
    for number in range(21):
        recursive_result = factorial_recursive(number)
        iterative_result = factorial_iterative(number)
        print(f"{number}! = {recursive_result}; цикл = {iterative_result}")
        assert recursive_result == iterative_result

    print("Рекурсивная и итеративная версии совпадают для чисел 0–20")
