n = int(input("Сколько чисел вы будете вводить? "))

total = 0
positive_count = 0

first_number = int(input("Введите число 1: "))
total += first_number

if first_number > 0:
    positive_count += 1

maximum = first_number

for index in range(1, n):
    number = int(input(f"Введите число {index + 1}: "))
    total += number

    if number > 0:
        positive_count += 1

    if number > maximum:
        maximum = number

print("Сумма:", total)
print("Количество положительных чисел:", positive_count)
print("Максимум:", maximum)
