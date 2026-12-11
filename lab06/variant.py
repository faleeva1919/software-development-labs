numbers_text = input("Введите целые числа через пробел: ")
numbers = []

for part in numbers_text.split():
    numbers.append(int(part))

selected = []

for number in numbers:
    if number < 0:
        selected.append(number)

sorted_selected = sorted(selected)

print("Исходный список:", numbers)
print("Отрицательные числа:", selected)
print("Количество:", len(selected))
print("Сумма:", sum(selected))
print("Отсортированная копия:", sorted_selected)
