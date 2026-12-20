#include <iostream>
#include <algorithm>
#include <iomanip>


int main() {
    int data[5]{}, delta;
    for (int& x : data) std::cin >> x;
    std::cin >> delta;
    for (auto& x : data) x += delta;
    int sum = 0, maximum = data[0];
    for (int i = 0; i < 5; ++i) {
        const int* p = &data[i];
        sum += *p;
        maximum = std::max(maximum, *p);
        std::cout << *p << (i == 4 ? '\n' : ' ');
    }
    std::cout << sum << ' ' << maximum << '\n';
}
