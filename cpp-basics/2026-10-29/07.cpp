#include <iostream>
#include <string>
#include <cmath>

int main() {
    int x;
    std::cin >> x;
    std::cout << std::boolalpha << ((x%4==0 && x%100!=0) || x%400==0);
    std::cout << '\n';
}
