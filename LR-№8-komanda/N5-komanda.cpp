#include <windows.h>

#include <iostream>
#include <vector>

#include "numbers.h"

// Сбрасывает fail-state и выкидывает остаток введённой строки.
void clearInput() {
  std::cin.clear();
  while (std::cin.get() != '\n' && !std::cin.eof()) {
  }
}

bool warning(int n) {
  if (!(std::cin)) {
    clearInput();
    std::cout << "Некорректный ввод\n\n";
    return true;
  }
  return false;
}

int main() {
  SetConsoleOutputCP(CP_UTF8);

  std::cout << "\n";
  bool proverka = false;
  while (!proverka) {  // Главное меню
    std::cout << "=== МЕНЮ ===\n";
    std::cout << "1. Проверка на простоту числа\n";
    std::cout << "2. Проверка на совершенство\n";
    std::cout << "3. Разложение на множители\n";
    std::cout << "4. Выход\n";

    int ch;
    std::cout << "Введите ваш выбор: ";
    std::cin >> ch;
    if (warning(ch)) {
      continue;
    }

    if (ch == 1) {  // Проверка на простоту
      int n;
      std::cout << "Введите ваше число: ";
      std::cin >> n;
      if (warning(ch)) {
        continue;
      }
      if (prime(n)) {
        std::cout << "Число простое\n";
      } else {
        std::cout << "Число не простое\n";
      }
    } else if (ch == 2) {  // Проверка на совершнество
      int n;
      std::cout << "Введите ваше число: ";
      std::cin >> n;
      if (warning(ch)) {
        continue;
      }
      if (cov(n)) {
        std::cout << "Число совершенное\n";
      } else {
        std::cout << "Число не совершенное\n";
      }
    } else if (ch == 3) {  // Разложение на множители
      int n;
      std::cout << "Введите ваше число: ";
      std::cin >> n;
      if (warning(ch)) {
        continue;
      }
      std::vector<int> raz = mn(n);
      std::cout << n << " = ";
      for (int i = 0; i < raz.size(); ++i) {
        std::cout << raz[i];
        if (i < raz.size() - 1) std::cout << " × ";
      }
      std::cout << "\n";
    } else if (ch == 4) {  // Выход
      proverka = true;
    }
  }

  std::cout << "\nНажмите Enter, чтобы выйти...";
  std::cin.get();
  return 0;
}
