first = "2"
second = "3"

print("Фрагмент А")
print("Тип до преобразования:", type(first))

first = int(first)
second = int(second)

print("Тип после преобразования:", type(first))
print("Сумма чисел:", first + second)


print("\nФрагмент Б")

age = input("Введите возраст: ")

print("Тип до преобразования:", type(age))

age = int(age)

print("Тип после преобразования:", type(age))
print("Возраст через год:", age + 1)



print("\nФрагмент В")

first = 4
second = 7
third = 10

average = (first + second + third) / 3

print("Среднее арифметическое:", average)