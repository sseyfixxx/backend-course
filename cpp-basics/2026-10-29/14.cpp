#include <iostream>
#include <string>
#include <cmath>

int main() {
    int x;
    std::cin >> x;
    if (x==0) std::cout << "ноль";
    else std::cout << (x>0 ? (x%2==0?"положительное чётное":"положительное нечётное") : (x%2==0?"отрицательное чётное":"отрицательное нечётное"));
    std::cout << '\n';
}
