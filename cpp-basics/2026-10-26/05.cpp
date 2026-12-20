#include <iostream>
#include <string>
#include <cmath>

int main() {
    long long a, b;
    std::cin >> a >> b;
    if (b==0) return 1;
    std::cout << a/b << ' ' << static_cast<double>(a)/b;
    std::cout << '\n';
}
