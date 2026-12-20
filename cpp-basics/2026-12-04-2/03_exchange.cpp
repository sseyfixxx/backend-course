#include <iostream>
#include <algorithm>
#include <iomanip>

void exchange(int& a, int& b) {
    int old = a;
    a = b;
    b = old;
}
int main() {
    int left, right;
    std::cin >> left >> right;
    exchange(left, right);
    std::cout << left << ' ' << right << '\n';
}
