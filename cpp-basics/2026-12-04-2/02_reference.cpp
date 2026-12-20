#include <iostream>
#include <algorithm>
#include <iomanip>

void increase(int& x) {
    x += 10;
    std::cout << x << '\n';
}

int main() {
    int a;
    std::cin >> a;
    int& alias = a;
    increase(alias);
    std::cout << a << '\n';
}
