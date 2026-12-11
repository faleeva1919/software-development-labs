
numbers_text = input("Введите целые числа через пробел: ")
numbers = []

for part in numbers_text.split():
    numbers.append(int(part))

unique_numbers = []

for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print("Исходный список:", numbers)
print("Без повторов:", unique_numbers)
