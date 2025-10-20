def count_vowels(text):
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

if __name__ == "__main__":
    # Примеры использования функции
    print(count_vowels("aeiou"))  # 5
    print(count_vowels("xyz"))    # 0
    print(count_vowels("Hello World"))  # 3

    