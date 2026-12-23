#include <cmath>
#include <iostream>

// Функция проверки простоты
bool prime(int ch) {
  if (ch < 2) return false;
  for (int d = 2; d <= std::sqrt(ch); ++d) {
    if (ch % d == 0) {
      return false;
    }
  }
  return true;
}

// Основная функция, где запрашиваются значиения и выводится результат
int main() {
  int num;
  std::cout << "Введите число: ";
  std::cin >> num;

  if (!std::cin) {
    std::cout << "Вы ввели не число!";
    return 0;
  }

  if (prime(num)) {
    std::cout << "Это простое число";
  } else {
    std::cout << "Это не простое число";
  }

  return 0;
}
