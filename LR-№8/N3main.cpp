#include <windows.h>

#include <iostream>

#include "N3_MATH_UTILS.h"
int main() {
  SetConsoleOutputCP(CP_UTF8);  // Устанавливаем кодировку UTF-8
  SetConsoleCP(CP_UTF8);        // И для ввода тоже
  int a;
  int b;
  std::cout << "1 число: ";
  std::cin >> a;
  std::cout << "2 число: ";
  std::cin >> b;
  int n;
  std::cout << "число n: ";
  std::cin >> n;

  std::cout << lcm(a, b) << "\n";
  if (isPerfect(n)) {
    std::cout << "Число - совершенно!";
  } else {
    std::cout << "Число - не совершенно!";
  }

  std::cout << "\n\nНажмите Enter, чтобы выйти...";
  std::cin.ignore();
  std::cin.get();

  return 0;
}
