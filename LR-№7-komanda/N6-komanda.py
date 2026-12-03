import re

text = input("Введите текст: ")
allNum = 0

numbers = re.findall(r"\d+", text)

for num in numbers:
    allNum += int(num)

print(f"Сумма: {allNum}")
