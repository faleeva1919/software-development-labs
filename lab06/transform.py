numbers_text = input("Введите целые числа через пробел: ")
numbers = []

for part in numbers_text.split():
    numbers.append(int(part))

transformed = []

for number in numbers:
    if number < 0:
        transformed.append(abs(number))
    else:
        transformed.append(number)

print("Исходный список:", numbers)
print("Новый список:", transformed)
