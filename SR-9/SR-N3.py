def batch_generator(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]


data = list(input('Введите любой текст: ').split())
size = int(input('Длина подстроки: '))
if 0 < size <= len(data):
    for batch in batch_generator(data, size):
        print(batch)
else:
    print('Издеваешься?!')
