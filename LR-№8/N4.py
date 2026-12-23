def sum_digits(n: int) -> int:
    """Считает сумму цифр числа рекурсивно."""
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)


def reverse_string(text: str) -> str:
    """Переворачивает строку рекурсивно."""
    if len(text) <= 1:
        return text
    return reverse_string(text[1:]) + text[0]


def is_palindrome(text: str) -> bool:
    """Проверяет, является ли строка палиндромом."""
    text = text.lower().replace(" ", "")
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
        return False
    return is_palindrome(text[1:-1])


def binary_search(arr: list, target: int, left: int = 0, right: int = None) -> int:
    """Ищет индекс элемента в отсортированном списке."""

    # При первом запуске функции правая граница не задана — устанавливаем её на последний элемент списка
    if right is None:
        right = len(arr) - 1

    # Базовый случай рекурсии: если левая граница перешла за правую, элемент не найден
    if left > right:
        return -1

    mid = (left + right) // 2
    # Если средний элемент равен искомому, возвращаем его индекс
    if arr[mid] == target:
        return mid
    # Если средний элемент меньше искомого, продолжаем поиск в правой половине списка
    if arr[mid] < target:
        return binary_search(arr, target, mid + 1, right)
    # Иначе (если средний элемент больше искомого) ищем в левой половине списка
    return binary_search(arr, target, left, mid - 1)


print(f"Сумма цифр 12725212: {sum_digits(12725212)}")
print(f"Переворот 'Hello world': {reverse_string('Hello world')}")
print(f"Палиндром 'Упала на лапу': {is_palindrome('Упала на лапу')}")
numbers = [2, 23, 62, 78, 124, 238]
print(f"Индекс 2 в списке: {binary_search(numbers, 2)}")
print(f"Индекс 124 в списке: {binary_search(numbers, 124)}")
