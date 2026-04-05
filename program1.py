import re

ukrainian_alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"

def sort_key(word):
    """
    Функція визначає ключ сортування для кожного слова.
    Спочатку йдуть українські слова, потім латиниця, потім інші символи.
    """
    first_char = word[0].lower() # беремо першу літеру слова у нижньому регістрі
    # якщо українська літера
    if first_char in ukrainian_alphabet:
        return (0, ukrainian_alphabet.index(first_char))
    # якщо латиниця
    elif first_char.isalpha():
        return (1, first_char)
    else:
        return (2, first_char)

def main():
    with open("text.txt", "r", encoding="utf-8") as file:
        text = file.read()
    
    # вивід початкового тексту
    print("🔹 Оригінальний текст:\n")
    print(text)
    # розбиваємо на слова
    words = re.findall(r'\b\w+\b', text)
    sorted_words = sorted(words, key=sort_key)
    print("\n🔹 Відсортовані слова:\n")
    print(sorted_words)

if __name__ == "__main__":
    main()