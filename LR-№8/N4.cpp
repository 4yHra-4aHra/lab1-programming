#include <windows.h>

#include <cctype>
#include <iostream>
#include <string>
#include <vector>

int sum_digits(int n) {
  // Считает сумму цифр числа рекурсивно.
  if (n < 10) {
    return n;
  }
  return n % 10 + sum_digits(n / 10);
}

std::string reverse_string(std::string text) {
  // Переворачивает строку рекурсивно.
  if (text.length() <= 1) {
    return text;
  }
  return reverse_string(text.substr(1)) + text[0];
}

bool is_palindrome(std::string text) {
  // Проверяет, является ли строка палиндромом.
  std::string cleaned = "";
  for (char c : text) {
    if (c != ' ') {
      cleaned += std::tolower(static_cast<unsigned char>(c));
    }
  }
  text = cleaned;

  if (text.length() <= 1) {
    return true;
  }
  if (text[0] != text[text.length() - 1]) {
    return false;
  }
  return is_palindrome(text.substr(1, text.length() - 2));
}

int binary_search(const std::vector<int>& arr, int target, int left = 0,
                  int right = -1) {
  // Ищет индекс элемента в отсортированном списке.

  // При первом запуске функции правая граница не задана — устанавливаем её на
  // последний элемент списка
  if (right == -1) {
    right = static_cast<int>(arr.size()) - 1;
  }

  // Базовый случай рекурсии: если левая граница перешла за правую, элемент не
  // найден
  if (left > right) {
    return -1;
  }

  int mid = (left + right) / 2;
  // Если средний элемент равен искомому, возвращаем его индекс
  if (arr[mid] == target) {
    return mid;
  }
  // Если средний элемент меньше искомого, продолжаем поиск в правой половине
  // списка
  if (arr[mid] < target) {
    return binary_search(arr, target, mid + 1, right);
  }
  // Иначе (если средний элемент больше искомого) ищем в левой половине списка
  return binary_search(arr, target, left, mid - 1);
}

int main() {
  SetConsoleOutputCP(CP_UTF8);

  std::cout << "Сумма цифр 12345: " << sum_digits(12345) << std::endl;
  std::cout << "Переворот 'Hello world': " << reverse_string("Hello world")
            << std::endl;
  std::cout << "Палиндром 'А роза упала на лапу Азора': "
            << (is_palindrome("А роза упала на лапу Азора") ? "True" : "False")
            << std::endl;

  std::vector<int> numbers = {1, 3, 5, 7, 9, 11, 13};
  std::cout << "Индекс 9 в списке: " << binary_search(numbers, 9) << std::endl;
  std::cout << "Индекс 4 в списке: " << binary_search(numbers, 4) << std::endl;

  std::cout << "Введите Enter для выхода...";
  std::cin.get();

  return 0;
}
