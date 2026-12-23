"""Модуль математических функций."""

def gcd(a: int, b: int):
    """НОД двух чисел (алгоритм Евклида)"""
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a: int, b: int):
    "НОК двух чисел"
    return abs(a * b) // gcd(a, b)

def add(a: float, b: float) -> float:
    """Складывает два числа."""
    return a + b

def subtract(a: float, b: float) -> float:
    """Вычитает b из a."""
    return a - b

def multiply(a: float, b: float) -> float:
    """Умножает два числа."""
    return a * b

def divide(a: float, b: float) -> float:
    """Делит a на b."""
    if b == 0:
        raise ZeroDivisionError("Деление на ноль")
    return a / b

def power(a: float, b: float) -> float:
    """Возводит число a в степень b."""
    return a ** b
