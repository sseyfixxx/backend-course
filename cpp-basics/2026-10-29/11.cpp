#include <iostream>
#include <string>
#include <cmath>

int main() {
    int x;
    std::cin >> x;
    switch (x) {
    case 1: case 2: case 3: case 4: case 5: std::cout << "рабочий"; break;
    case 6: case 7: std::cout << "выходной"; break;
    default: std::cout << "неверный день";
    }
    std::cout << '\n';
}
