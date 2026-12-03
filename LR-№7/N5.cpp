#include <iomanip>
#include <iostream>
#include <numeric>
#include <string>
#include <tuple>
#include <vector>

int main() {
  std::vector<std::tuple<std::string, int, double>> students = {
      {"Иван", 25, 4.5},
      {"Мария", 22, 4.85},
      {"Пётр", 30, 4.2},
      {"Анна", 20, 4.95}};

  // Заголовок
  std::cout << std::left << std::setw(10)
            << "Имя"  // Выравнивание по левому краю, ширина 10
            << std::right << std::setw(8)
            << "Возраст"  // Выравнивание по правому краю, ширина 8
            << std::setw(16) << "Балл" << "\n";
  std::cout << std::string(28, '-')
            << "\n";  // Разделительная линия из 28 дефисов

  // Данные
  std::cout << std::fixed
            << std::setprecision(
                   2);  // Фиксированная точность: 2 знака после запятой
  double totalGpa = 0;

  for (const auto& [name, age, gpa] : students) {
    std::cout << std::left << std::setw(10) << name << std::right
              << std::setw(8) << age << std::setw(13) << gpa << "\n";
    totalGpa += gpa;
  }

  // Итого
  std::cout << std::string(28, '-') << "\n";
  double avgGpa = totalGpa / students.size();
  std::cout << std::left << std::setw(10) << "Средний балл" << std::right
            << std::setw(8) << "" << std::setw(7) << avgGpa << "\n";

  return 0;
}
