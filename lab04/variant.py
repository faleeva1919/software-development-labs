n = int(input("Сколько чисел вы будете вводить? "))

negative_count = 0
negative_sum = 0

for index in range(n):
    number = int(input(f"Введите число {index + 1}: "))

    if number < 0:
        negative_count += 1
        negative_sum += number

print("Количество отрицательных чисел:", negative_count)
print("Сумма отрицательных чисел:", negative_sum)
