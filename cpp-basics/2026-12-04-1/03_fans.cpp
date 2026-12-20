#include <iostream>
#include <algorithm>
#include <iomanip>


int main() {
    int a, b, mode, delta;
    std::cin >> a >> b >> mode >> delta;
    int* p = nullptr;
    if (mode == 1) p = &a;
    if (mode == 2) p = &b;
    if (p != nullptr) *p += delta;
    else std::cout << "Invalid\n";
    std::cout << a << ' ' << b << '\n';
}
