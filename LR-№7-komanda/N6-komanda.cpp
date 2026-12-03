#include <iomanip>
#include <iostream>
#include <vector>
using namespace std;

int main() {
  string n;
  cout << "Введите текст: ";
  getline(cin, n);

  double sum = 0;
  vector<double> m;

  int i = 0;
  while (i < n.size()) {
    // Пропускаем нецифровые символы (кроме точки и запятой — они могут быть
    // частью числа)
    while (i < n.size() && !isdigit(n[i])) {
      i++;
    }
    if (i < n.size()) {
      double num = 0;
      // Целая часть
      while (i < n.size() && isdigit(n[i])) {
        num = num * 10 + (n[i] - '0');
        i++;
      }
      // Дробная часть (точка или запятая)
      if (i < n.size() && (n[i] == '.' || n[i] == ',')) {
        // Проверяем, что после точки/запятой идёт цифра
        if (i + 1 < n.size() && isdigit(n[i + 1])) {
          i++;  // пропускаем точку/запятую
          double frac = 0.1;
          while (i < n.size() && isdigit(n[i])) {
            num += (n[i] - '0') * frac;
            frac *= 0.1;
            i++;
          }
        }
      }
      m.push_back(num);
      sum += num;
    }
  }
  cout << fixed << setprecision(2);  // ← 2 знака после запятой
  if (m.empty()) {
    cout << "В тексте нет чисел!" << "\n";
    return 0;
  }
  int k = 0;
  cout << "Все числа в тексте: ";
  while (k < m.size()) {
    cout << m[k] << " ";
    k++;
  }
  cout << "\n";
  cout << "Сумма чисел: " << sum << "\n";
  return 0;
}