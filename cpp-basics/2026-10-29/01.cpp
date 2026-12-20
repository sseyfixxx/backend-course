#include <iostream>
#include <string>
#include <cmath>

int main() {
    int x;
    std::cin >> x;
    if (x > 0) std::cout << "положительное";
    else if (x < 0) std::cout << "отрицательное";
    else std::cout << "ноль";
    std::cout << '\n';
}
