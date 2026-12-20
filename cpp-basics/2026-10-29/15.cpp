#include <iostream>
#include <string>
#include <cmath>

int main() {
    int x; unsigned int y;
    std::cin >> x >> y;
    // При x=-1 обычное сравнение переводит x в большое беззнаковое число.
    std::cout << std::boolalpha << (static_cast<long long>(x)<static_cast<long long>(y)) << ' ' << (x<y);
    std::cout << '\n';
}
