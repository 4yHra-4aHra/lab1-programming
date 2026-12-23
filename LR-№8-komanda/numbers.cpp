#include "numbers.h"

#include <cmath>

bool prime(int n) {  // Простота
  for (int i = 2; i < std::sqrt(n) + 1; ++i) {
    if (n % i == 0) return false;
  }
  return true;
}

bool cov(int n) {  // Совершенство
  if (n <= 1) return false;
  int s = 1;
  for (int i = 2; i < n; ++i) {
    if (n % i == 0) {
      s += i;
    }
  }
  return s == n;
}

std::vector<int> mn(int n) {  // Разложение на множители
  std::vector<int> mn;
  int i = 2;
  while (i * i <= n) {
    while (n % i == 0) {
      mn.push_back(i);
      n /= i;
    }
    i++;
  }
  if (n > 1) {
    mn.push_back(n);
  }
  return mn;
}
