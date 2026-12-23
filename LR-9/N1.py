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

# Сортируем
s_w = sorted(cleaned)
ma = ""
ma_num = 0

perem = 0
# Циклом проходимся по списку и находим самый частый
for i in range(len(s_w)):
    if s_w[i] == s_w[i - 1]:
        perem += 1
    else:
        perem += 1
        if perem > ma_num:
            ma_num = perem
            ma = s_w[i - 1]
        perem = 0
print(ma)
