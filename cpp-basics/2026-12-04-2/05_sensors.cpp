#include <iostream>
#include <algorithm>
#include <iomanip>


int main() {
    int readings[5]{}, delta, sum = 0;
    for (auto& x : readings) std::cin >> x;
    std::cin >> delta;
    for (auto& x : readings) x += delta;
    for (const auto& x : readings) {
        std::cout << x << ' ';
        sum += x;
    }
    std::cout << '\n' << sum << '\n';
}
