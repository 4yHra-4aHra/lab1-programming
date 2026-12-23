text = input('Введите любой текст: ')

# буквы в тексте все делаем нижним регистром и делим по пробелам
words = text.lower().split()
cleaned = []

# Проходимся циклом по списку слов и убираем оттуда лишние символы
for parts in words:
    for i in parts:
        if i in "!@#$%^&*)(-_=+}{]['\"|/?:;.,><":
            parts = parts.replace(i, '')
    cleaned.append(parts)     # добавляем уже очищенное слово в новый список

res = set(cleaned)
print(len(res))
