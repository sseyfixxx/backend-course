#include <iostream>
#include <algorithm>
#include <iomanip>


int main() {
    int readings[5]{};
    for (int& x : readings) std::cin >> x;
    int pos, value;
    std::cin >> pos >> value;
    int* p = readings;
    if (pos >= 1 && pos <= 5) {
        p = &readings[pos - 1];
        *p = value;
    } else {
        std::cout << "Invalid\n";
    }
    for (int i = 0; i < 5; ++i) std::cout << readings[i] << (i == 4 ? '\n' : ' ');
}
