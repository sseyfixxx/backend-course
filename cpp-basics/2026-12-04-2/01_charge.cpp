#include <iostream>
#include <algorithm>
#include <iomanip>


int main() {
    int energy, delta;
    std::cin >> energy >> delta;
    int& service = energy;
    const int& display = energy;
    service += delta;
    std::cout << energy << ' ' << display << '\n';
}
