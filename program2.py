from urllib.parse import unquote # функція для декодування URL
import pyperclip #для роботи з буфером обміну

def main():
    url_encoded = input("Введіть URL (закодований):\n")

    decoded_url = unquote(url_encoded)

    print("\n🔹 Декодований URL:")
    print(decoded_url)
    pyperclip.copy(decoded_url)
    print("\n Скопійовано в буфер обміну!")

if __name__ == "__main__":
    main()