# Индивидуальное задание, вариант 2
# Расчёт количества коробок для размещения книг

total = int(input("Введите общее количество книг: "))
capacity = int(input("Введите количество книг в одной коробке: "))

full_boxes = total // capacity
remainder = total % capacity
minimum_boxes = (total + capacity - 1) // capacity

print("Полностью заполненных коробок:", full_boxes)
print("Книг, оставшихся после заполнения полных коробок:", remainder)
print("Минимальное количество коробок для всех книг:", minimum_boxes)
