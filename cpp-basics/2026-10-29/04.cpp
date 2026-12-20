#include <iostream>
#include <string>
#include <cmath>

int main() {
    int x;
    std::cin >> x;
    if (x<0 || x>100) std::cout << "ошибка";
    else if (x>=90) std::cout << "A";
    else if (x>=80) std::cout << "B";
    else if (x>=70) std::cout << "C";
    else if (x>=60) std::cout << "D";
    else std::cout << "F";
    std::cout << '\n';
}
