#include <windows.h>

#include <cctype>
#include <iostream>
#include <sstream>
#include <string>
#include <unordered_set>

// Функция для того, чтобы понижать регистр и для русских и для английских букв
std::string toLowerUTF8(const std::string& str) {
  std::string res = str;
  for (size_t i = 0; i < res.length(); ++i) {
    unsigned char c = static_cast<unsigned char>(res[i]);

    // Английские буквы
    if (c >= 'A' && c <= 'Z') {
      res[i] = static_cast<char>(c + ('a' - 'A'));
    }
    // Русские буквы (UTF-8, 2 байта: первый D0 или D1)
    else if (c == 0xD0 && i + 1 < res.length()) {
      unsigned char next = static_cast<unsigned char>(res[i + 1]);

      // А-П (D0 90 - D0 9F) -> а-п (D0 B0 - D0 BF)
      if (next >= 0x90 && next <= 0x9F) {
        res[i + 1] = static_cast<char>(next + 0x20);
      }
      // Р-Я (D0 A0 - D0 AF) -> р-я (D1 80 - D1 8F)
      else if (next >= 0xA0 && next <= 0xAF) {
        res[i] = static_cast<char>(0xD1);
        res[i + 1] = static_cast<char>(next - 0x20);
      }
      // Ё (D0 81) -> ё (D1 91)
      else if (next == 0x81) {
        res[i] = static_cast<char>(0xD1);
        res[i + 1] = static_cast<char>(0x91);
      }
    }
  }
  return res;
}

int main() {
  SetConsoleOutputCP(CP_UTF8);
  SetConsoleCP(CP_UTF8);

  std::string text, w;
  const std::string punct = "!@#$%^&*()_-=+{}[]\"|/?:;,><'.";
  std::unordered_set<std::string> res;

  std::cout << "Введите любой текст: ";
  std::getline(std::cin, text);

  // Создаем поток строки
  std::stringstream ss(text);
  // Этот цикл читает каждое слово отдельно
  while (ss >> w) {
    std::string clean;

    // Убираем знаки препинания побайтово (это безопасно для UTF-8)
    for (unsigned char c : w) {
      if (punct.find(static_cast<char>(c)) == std::string::npos) {
        clean += static_cast<char>(c);
      }
    }

    // Понижаем регистр уже всего очищенного слова целиком
    clean = toLowerUTF8(clean);

    // Чтобы слово из одних знаков препинания не добавляло пустую строку в set
    if (!clean.empty()) {
      res.insert(clean);
    }
  }

  std::cout << res.size() << '\n';

  std::cout << "\nНажмите Enter, чтобы выйти...";
  std::cin.get();
  return 0;
}
