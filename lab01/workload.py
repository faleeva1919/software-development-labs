
subject1 = input("Введите название первого предмета: ")
lessons1 = int(input("Количество занятий в неделю: "))
duration1 = int(input("Продолжительность одного занятия в минутах: "))

subject2 = input("Введите название второго предмета: ")
lessons2 = int(input("Количество занятий в неделю: "))
duration2 = int(input("Продолжительность одного занятия в минутах: "))


available_hours = float(input("Сколько часов в неделю доступно для занятий? "))


minutes1 = lessons1 * duration1
minutes2 = lessons2 * duration2

total_minutes = minutes1 + minutes2
total_hours = total_minutes / 60

free_hours = available_hours - total_hours
four_weeks = total_hours * 4


print("\n -Учебная нагрузка- ")
print(f"{subject1}: {minutes1} минут")
print(f"{subject2}: {minutes2} минут")
print(f"Общая нагрузка: {total_minutes} минут")
print(f"Общая нагрузка в часах: {total_hours:.2f}")
print(f"Свободное время: {free_hours:.2f} часов")
print(f"Нагрузка за 4 недели: {four_weeks:.2f} часов")
