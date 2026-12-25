#include <windows.h>

#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

int main() {
  // Эти строчки для того, чтобы при выводе и вводе данных они записывались без
  // проблем
  SetConsoleOutputCP(CP_UTF8);
  SetConsoleCP(CP_UTF8);

  // Запрос имени файла у пользователя
  std::string name;
  std::cout << "Введите имя файла: ";
  std::getline(std::cin, name);
  std::ifstream file(name);
  // Проверка, удалось ли открыть файл
  if (!file.is_open()) {
    std::cout << "Файл " << name << " не найден!\n";
    return 1;
  }
  // Векторы для хранения всех оценок и ФИО отличников
  std::vector<double> grades;
  std::vector<std::string> otl;
  std::string line;
  // Чтение файла построчно до конца файла
  while (std::getline(file, line)) {
    // Поиск позиции последней запятой в строке
    size_t pos = line.rfind(',');
    // Если запятая не найдена, пропуск строки
    if (pos == std::string::npos) continue;
    // Вырезает подстроку до запятой — это ФИО студента
    std::string student = line.substr(0, pos);
    try {
      // Вырезает подстроку после запятой и переводит её в число double
      double grade = stod(line.substr(pos + 1));
      grades.push_back(grade);
      // Если оценка равна 5, добавляем студента в список отличников
      if (grade == 5) {
        otl.push_back(student);
      }
    } catch (...) {
      // Если перевести оценку в число не удалось, просто пропускаем строку
      continue;
    }
  }
  // Если ни одной корректной оценки не найдено, завершаем программу с кодом
  // ошибки
  if (grades.empty()) return 1;
  // Вычисление баллов, отображения списка отличников и вывод результатов
  double s = accumulate(grades.begin(), grades.end(), 0.0);
  double sr = s / grades.size();
  std::cout << "Средний балл группы: " << sr << "\n";
  std::cout << "Отличники:\n";
  for (const auto& st : otl) {
    std::cout << st << "\n";
  }

  // Это для того, чтобы программа закрывалась не сразу
  std::cout << "\nНажмите Enter, чтобы выйти...";
  std::cin.get();
  return 0;
}
