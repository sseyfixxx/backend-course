#include <iostream>
#include <string>
#include <cmath>

int main() {
    long long a, b;
    std::cin >> a >> b;
    std::cout << (a>b ? a : b) << '\n';
    if (a>b) std::cout << a;
    else std::cout << b;
    std::cout << '\n';
}
