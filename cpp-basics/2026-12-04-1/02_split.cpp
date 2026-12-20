#include <iostream>
#include <algorithm>
#include <iomanip>

void splitCharge(int total, int& first, int& second) {
    first = total / 2;
    second = total - first;
}

int main() {
    int total, first = 0, second = 0;
    std::cin >> total;
    splitCharge(total, first, second);
    std::cout << total << ' ' << first << ' ' << second << '\n';
}
