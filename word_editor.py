def toggle_layout(text: str) -> str:
    en_to_ru = {
        'q': 'й', 'w': 'ц', 'e': 'у', 'r': 'к', 't': 'е', 'y': 'н', 'u': 'г',
        'i': 'ш', 'o': 'щ', 'p': 'з', '[': 'х', ']': 'ъ',
        'a': 'ф', 's': 'ы', 'd': 'в', 'f': 'а', 'g': 'п', 'h': 'р', 'j': 'о',
        'k': 'л', 'l': 'д','z': 'я', 'x': 'ч', 'c': 'с', 'v': 'м', 'b': 'и',
        'n': 'т', 'm': 'ь',
    } # создание словаря для перевода с английской раскладки на русскую
    ru_to_en = {v: k for k, v in en_to_ru.items()} # создаем обратный словарь
    result = []
    for char in text:
        lower_char = char.lower()
        if lower_char in en_to_ru:
            new_char = en_to_ru[lower_char]
        elif lower_char in ru_to_en:
            new_char = ru_to_en[lower_char]
        else:
            result.append(char)
            continue
        if char.isupper():
            new_char = new_char.upper()
        result.append(new_char)
    return ''.join(result)
text = input("Введите текст: ")
reversed_text = text[::-1] # логика переворота текста
result = toggle_layout(text) 
print("Первозданный текст:", text) # вывод в консоль введенный текст
print("Перевёрнутый текст:", reversed_text) # вывод в консоль перевернутый текст
print("Полностью заглавные буквы:", text.upper()) # вывод в консоль текст с полностью заглавными буквами
print("Полностью строчные буквы:", text.lower()) # вывод в консоль текст с полностью строчными буквами
print("Измененная раскладка:", result) # вывод в консоль текст с измененной раскладкой
