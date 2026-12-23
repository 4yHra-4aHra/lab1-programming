#include <iostream>

long long fact(int n) {
  if (n <= 1) {
    return 1;
  }
  return n * fact(n - 1);
}

int main() {
  int num;
  std::cout << "Введите число: ";
  std::cin >> num;

  if (!std::cin) {
    std::cout << "Вы ввели не число!";
    return 0;
  }

  std::cout << fact(num);
  return 0;
}
