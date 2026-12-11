text = input("Введите строку: ")

matching_words = []

for word in text.split():
    cleaned_word = word.strip(".,!?;:").lower()

    if cleaned_word and cleaned_word.endswith("я"):
        matching_words.append(cleaned_word)

if matching_words:
    for word in matching_words:
        print(word)
else:
    print("Нет совпадений")

print("Количество:", len(matching_words))
