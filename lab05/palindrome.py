text = input("Введите текст: ")

cleaned = text.lower().replace(" ", "")

if cleaned == "":
    print("Нет текста")
elif cleaned == cleaned[::-1]:
    print("Палиндром")
else:
    print("Не палиндром")

# Дополнительное решение без обратного среза
if cleaned == "":
    print("Проверка циклом: Нет текста")
else:
    is_palindrome = True
    for index in range(len(cleaned) // 2):
        if cleaned[index] != cleaned[len(cleaned) - 1 - index]:
            is_palindrome = False
            break

    if is_palindrome:
        print("Проверка циклом: Палиндром")
    else:
        print("Проверка циклом: Не палиндром")
