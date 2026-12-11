order_name = input("Введите название заказа: ")
customer = input("Введите имя заказчика: ")


book_name = input("Введите название первой позиции: ")
book_quantity = int(input("Введите количество учебников: "))
book_price = float(input("Введите цену одного учебника: "))


collection_name = input("Введите название второй позиции: ")
collection_quantity = int(input("Введите количество сборников задач: "))
collection_price = float(input("Введите цену одного сборника задач: "))


delivery = float(input("Введите стоимость доставки: "))
payment = float(input("Введите внесённую сумму: "))


book_total = book_quantity * book_price
collection_total = collection_quantity * collection_price

goods_total = book_total + collection_total
order_total = goods_total + delivery


total_quantity = book_quantity + collection_quantity
change = payment - order_total


print("\n---", order_name, "---")
print("Заказчик:", customer)

print("\nНазвание | Количество | Цена | Стоимость")
print(book_name, book_quantity, f"{book_price:.2f}", f"{book_total:.2f}", sep=" | ")
print(collection_name, collection_quantity, f"{collection_price:.2f}", f"{collection_total:.2f}", sep=" | ")

print("\n--- Итоги заказа ---")
print(f"Стоимость товаров: {goods_total:.2f} руб.")
print(f"Стоимость доставки: {delivery:.2f} руб.")
print(f"Итоговая сумма: {order_total:.2f} руб.")
print("Общее количество единиц:", total_quantity)
print(f"Внесённая сумма: {payment:.2f} руб.")
print(f"Сдача: {change:.2f} руб.")
