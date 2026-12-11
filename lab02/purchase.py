# Расчёт стоимости покупки и сдачи

price = int(input("Введите цену одной тетради в целых рублях: "))
count = int(input("Введите количество тетрадей: "))
paid = int(input("Введите переданную сумму в рублях: "))

total = price * count
change = paid - total

print("Стоимость покупки:", total, "руб.")
print("Сдача:", change, "руб.")
