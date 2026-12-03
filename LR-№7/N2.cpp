#include <algorithm>
#include <iostream>
#include <string>

bool palin(std::string s) {
  std::string clean;
  for (char c : s) {
    if (std::isalnum(static_cast<unsigned char>(c))) {
      clean += std::tolower(static_cast<unsigned char>(c));
    }
  }

  std::string rever = clean;
  std::reverse(rever.begin(), rever.end());
  return (rever == clean);
}

int main() {
  std::string str;
  std::cout << "Ваше предложение: ";
  std::getline(std::cin, str);

  std::cout << "Ваше предложение - "
            << (palin(str) ? "палиндром" : "не палиндром");
  return 0;
}
