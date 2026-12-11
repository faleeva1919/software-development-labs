surname = input("Введите фамилию: ")
name = input("Введите имя: ")
group = input("Введите группу: ")
city = input("Введите город: ")
age = int(input("Введите возраст: "))
subject = input("Введите любимый предмет: ")
hours = float(input("Сколько часов в неделю вы готовитесь? "))


full_name = name + " " + surname
future_age = age + 4
hours_month = hours * 4
hours_day = hours / 7

print("\n Карточка студента ")
print("ФИО:", full_name)
print("Группа:", group)
print("Город:", city)
print("Возраст:", age)
print("Любимый предмет:", subject)
print("Возраст через 4 года:", future_age)
print(f"Часы подготовки за 4 недели: {hours_month:.2f}")
print(f"Среднее время подготовки в день: {hours_day:.2f}")
