from N3_math_utils import *

print(f"Сложение: 10 + 5 = {add(10, 5)}")
print(f"Вычитание: 10 - 5 = {subtract(10, 5)}")
print(f"Умножение: 10 * 5 = {multiply(10, 5)}")
print(f"Деление: 10 / 2 = {divide(10, 2)}")
print(f"Степень: 2 ** 10 = {power(2, 10)}")

# Обработка деления на ноль
try:
    print(divide(10, 2))
except ZeroDivisionError as e:
    print(f"Ошибка: {e}")
