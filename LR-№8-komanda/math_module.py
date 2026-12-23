"""Модуль для работы с числами (простота, совершенство, разложение на простые множители)"""

def is_simple(number):
    """определяет число простое или нет"""

    if type(number) is not int: # проверяем тип данных
        return False

    if number < 2: # отрицательные числа, ноль и один - не простые
        return False

    divisors = [] # список со всеми делителями

    for i in range(1, number+1): # ищем все делители числа
        if number % i == 0:
            divisors.append(i)

    if len(divisors) == 2: # простое число имеет только 2 делителя
        return True
    else:
        return False


def is_perfect(number):
    """определяет является ли число совершенным"""

    if type(number) is not int: # проверяем тип данных
        return False

    factors = [] # список со всеми делителями

    if number <= 0:
        return False

    for i in range(1,number):
        if number % i == 0:
            factors.append(i)

    if sum(factors) == number:
        return True
    else:
        return False


def factorising(number):
    """раскладывает число на множители"""

    if type(number) is not int: # Проверка корректного ввода
        return False

    if number == 0:
        return False

    factors = [] # список со всеми простыми множителями

    if number < 0: # работа с числами меньше нуля
        factors.append(-1)
        number = abs(number)

    if number == 1: #
        return factors

    divisor = 2

    # раскладываем число на множители
    while divisor**2 <= number: # проверяем пока квадрат делителя меньше или равен текущему числу
        # до конца вытаскиваем один и тот же множитель
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        divisor += 1 # переходим к следующему делителю

    if number > 1: # здесь number уже остаток и тоже является простым множителем
        factors.append(number)

    return factors
