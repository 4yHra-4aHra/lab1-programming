def cleaning(text):
    res = []
    for parts in text:
        for i in parts:
            if i in "!@#$%^&*)(-_=+}{]['\"|/?:;.,><":
                parts = parts.replace(i, '')
        res.append(parts)     # добавляем уже очищенное слово в новый список
    return res


text1 = input('Введите любой текст: ')
text2 = input('Введите любой текст: ')

# буквы в тексте все делаем нижним регистром и делим по пробелам
words1 = text1.lower().split()
cleaned1 = cleaning(words1)
words2 = text2.lower().split()
cleaned2 = cleaning(words2)

st1 = list(set(cleaned1))
st2 = list(set(cleaned2))

lst = sorted(st1 + st2)

res = []
for i in range(len(lst) - 1):
    if lst[i] == lst[i - 1]:
        res += [lst[i]]

print(set(res))
