#include <iostream>
#include <sstream>
#include <string>

int num_of_words(std::string text) {
  std::istringstream iss(text);
  std::string word;
  int count = 0;

  while (iss >> word) {
    ++count;
  }
  return count;
}

int main() {
  std::string str;
  std::cout << "Введите предложение: ";
  std::getline(std::cin, str);

  std::cout << "Количество слов: " << num_of_words(str);
  return 0;
}
