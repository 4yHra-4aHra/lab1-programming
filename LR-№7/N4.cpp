#include <iostream>
#include <regex>
#include <string>

// Проверяет корректность email-адреса
bool validateEmail(const std::string& email) {
  // Паттерн: локальная часть (без точек в начале), @, домен, точка, зона
  std::regex pattern(R"(^[^.]+@[^@]+\.[^.-]+$)");
  return std::regex_match(email, pattern);
}

// Проверяет корректность российского номера телефона
bool validatePhone(const std::string& phone) {
  // Паттерн: необязательный +7, скобки, пробелы/дефисы, 10 цифр
  std::regex pattern(
      R"(^\+7?[\s-]?\(?\d{3}\)?[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}$)");
  return std::regex_match(phone, pattern);
}

// Проверяет корректность URL-адреса
bool validateUrl(const std::string& url) {
  // Паттерн: http(s)://, домен, зона (2+ символа), необязательный путь
  std::regex pattern(R"(^https?://[\w.-]+\.[a-z]{2,}([/\w.-]*)?$)");
  return std::regex_match(url, pattern);
}

int main() {
  // Вывод boolalpha для отображения true/false вместо 1/0
  std::cout << std::boolalpha;

  // Тесты валидации (в комментариях ожидаемый результат)
  std::cout << "Email valid: " << validateEmail("ivan@example.com") << "\n";
  std::cout << "Email invalid: " << validateEmail("invalid@") << "\n";
  std::cout << "Phone valid: " << validatePhone("+7 (999) 123-45-67") << "\n";
  std::cout << "URL valid: " << validateUrl("https://example.com") << "\n";

  return 0;
}
