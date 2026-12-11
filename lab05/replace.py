text = input("Введите текст: ")

replacement_count = text.count(":")
new_text = text.replace(":", "-")

print("Количество замен:", replacement_count)
print("Новая строка:", new_text)
